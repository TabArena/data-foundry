---
unique_name: bondora_p2p_loan_default
name: Bondora peer-to-peer loan dataset
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Dated Event Log
- Non-IID (Temporal)
original_source: Company
year: '2024'
collection_period: Feb 2009 - Aug 2024
domain: finance
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.bondora.com/en/public-reports
- https://www.kaggle.com/datasets/marcobeyer/bondora-p2p-loans
- https://ieee-dataport.org/open-access/bondora-peer-peer-lending-data
- https://doi.org/10.21227/33kz-0s65
v2_path: datasets/_dev/tabarena-v0pt2/bondora_p2p_loan_default/dataset.py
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

**Assessment (AI, 2026-11-30):** corrected at /add-dataset from the data: the definition reads Bondora's LoanData.csv as copied to Kaggle (marcobeyer/bondora-p2p-loans, uploaded 2025-09-12; 409,951 loans issued 2009-02-28 to 2024-08-22, 97 of the 112 documented fields, no `UserName`), not the IEEE DataPort snapshot (account needed, loans to January 2020). So `year` 2020 -> 2024 (PROV-9: a source that grows over time takes the year of the export we pin; the default fields end on 2024-05-23) and `collection_period` Mar 2009 - Jan 2020 -> Feb 2009 - Aug 2024; `source_links` add Bondora's Public Reports page (the first publication, now offline) and the Kaggle copy. Go & Grow's live loan_dataset_investor.xlsx (843,755 loans, 30 columns, no loan id) cannot carry the borrower fields; its `has_default_within_12_months` matches our label within 0.7 percentage points a month from 2016 to April 2023. The collection facts stand (`Entities: Recur` holds, but no borrower id ships).

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes; disputed: the Tensions row on rating factors with USE-6 and CLEAN-10 (`Gender` in an EU lender's credit decision, issue 1), USE-3 against LEAK-10 (`AppliedAmount`'s contract fee: repair or note, settled by the mediator's check as a note), USE-1 (the input gap in `fit_reason`, conceded and fixed); for the curator: issues 1-2 and H. Priority 4: gap 0, use case +, source +, shape +, risk 0 (gap: finance, binary classification and the temporal regime are not thin among the 144 accepted definitions; use case: Bondora's own default probability "within one year horizon" names the platform's decision and the target, fit direct; source: Bondora's field documentation and its archived field table, through a third-party copy of its own export; shape: 300,246 loans, 23 mixed inputs, nine monthly windows; risk: no leak left among the inputs, the fee in `AppliedAmount` is small (ROC AUC 0.505-0.541) and noted, and the open issues raise no leak or unclear target).

CC (2026-12-12, Andrej): `Gender` dropped (review issue 1, B): sex is not an input of an EU lender's credit decision (Consumer Credit Directive 2, Directive (EU) 2023/2225, Article 6, from 20 November 2026, today's law of the countries the loans come from); its code 2 "Undefined" was also a second Spain flag (93-95% of the Spanish loans of the test years). Cost: random forest 0.670 to 0.662, LightGBM 0.667 to 0.662 mean ROC AUC in the task probe. The other credit datasets that keep sex go to the cross-dataset issue on sex in credit (https://github.com/TabArena/data-foundry/issues/201).

CC (2026-12-12, Andrej): Bondora's rating, default probability, expected loss, loss given default, expected return, model version, interest, monthly payment and verification type stay out (review issue 2, A, as implemented): in the test years (2021-2023) investors chose 3-8% of the funding (manual, Portfolio Manager and API bids), against 100% in 2014-2017; Go & Grow funded the rest, so the decision is the platform's scorecard before its rating, unlike prosper_loan_data's investor at listing.

CC (2026-12-12, Andrej): the declared horizon (one month, a 12-month gap, nine windows every second month from December 2021 to April 2023; Review H, as implemented) is checked: the gap is the source's own 12-month default horizon, and every window trains on at least half the loans (51.7-75.4%).

CC (2026-12-16, Andrej): `AppliedAmount` stays as published with its `Potential leak, kept on purpose:` note (review issue 4, A, as implemented): the fee is a tariff fixed by country and period, not priced per loan, and the note names the fee, the B-D amounts and the measured sizes.

CC (2026-12-16, Andrej): the protocol note for the loans after each test window stays (review issue 5, A, as implemented): the harness serves each fold only its train rows and each test row's own features, and the note states that a borrower's next loan tells that the earlier loan was repaid.

CC (2026-12-16, Andrej): the declared split (temporal, nine one-month test windows every second month from December 2021 to April 2023, 12-month gap, on LoanDate) is checked.

CC (2026-12-16, Andrej): the declared metric (`roc_auc`, the binary fallback) is checked.

CC (2026-12-16, Andrej): verdict ship; every review issue resolved.

## Review

**Outcome:** added. 300,246 Bondora consumer loans issued February 2009 to April 2023 (Bondora's LoanData.csv, the 2024 export as copied to Kaggle in 2025), with 22 application-time inputs and the issue date. The target is default, the state in which Bondora starts collection, within 12 months of issue (20.6%; 9.8-15.3% in the test months). The split is nine one-month test windows, every second month from December 2021 to April 2023, with a 12-month gap; the metric is `roc_auc`, the binary fallback. The AI recommends shipping, with the panel's changes applied. Validity: the label agrees with Go & Grow's own 12-month default flag on 99.53% of 91,271 loans joined loan by loan (2009-2019) and within 0.17 percentage points a month in the test months; no leak among the 22 inputs (leak probe: best single input 0.597, all inputs 0.636); Bondora's rating, default probability and rate are left out for the platform's scorecard before its rating, since investors chose only 3-8% of the funding in 2021-2023; the gap removes a strong own-borrower link and unmatured labels worth +0.04 to +0.09 ROC AUC at equal training size. Value: random forest 0.662, LightGBM 0.662, linear 0.649, each above the dummy in every window; in the three windows compared, LightGBM on our inputs scores 0.02-0.03 below Bondora's own default probability (issue 2); 531-1,013 defaults per window. Quality: codes decoded from Bondora's archived field table, the kroon incomes and liabilities of 2009-2010 converted to euro, two changed category scales merged, the fee-inclusive `AppliedAmount` kept with a note. Weighed: the training sides default at 22-29% against 10-15% in the test windows (Bondora's book moved from Estonia and Spain to Finland), and the file holds the loans after each test window, which a model must not read (a protocol note). Decided by Andrej on 2026-12-12: `Gender` dropped (issue 1, B), Bondora's own assessment kept out (issue 2, A) and the windows signed off (H, A). Decided by Andrej on 2026-12-16: `AppliedAmount` kept with its note (issue 4, A) and the protocol note kept (issue 5, A); split and metric checked. Left for Andrej: nothing; verdict ship. Licence: Bondora states none; the Kaggle copy's CC0 is its uploader's; the first publication is offline (`meta_license_unknown`, a note, not a decision). Not built.

**Main points:** Nothing open; verdict ship. Decided on 2026-12-12: `Gender` dropped (issue 1), Bondora's own assessment kept out (issue 2), the horizon signed off (H). Decided on 2026-12-16: `AppliedAmount` kept with its note (issue 4, A), the protocol note for the loans after each test window kept (issue 5, A).

**Record judgment:** valid, a lending task on the platform's own export, with Bondora's field documentation and its archived field table. `year` (2024, the export we pin), `original_source` (`Company`, the schema's `Other`), `problem_type` and `domain` agree with the definition. Filled where the record was empty: `required_split` `Temporal (NON-IID)` and the tag `Non-IID (Temporal)`, the definition's regime. The collection tags hold: `Entities: Recur` (repeat borrowers, linked on a rebuilt key; no borrower id ships), `Target: Varying Delay` (the source's default date; our target fixes the 12 months). Better data stays as the screening found it: Go & Grow's live file has 843,755 loans but 30 columns, without the borrower fields.

**Horizon:**

* **Verdict:** keep one-month windows, nine of them every second month from December 2021 to April 2023, with a 12-month gap (high confidence on the gap, which the source's horizon sets; medium on the month, our assumed refit cadence).
* **Length:** one month. Bondora states no refit cadence and no test period; a month is a refit's worth of applications (4,279-7,418 loans), and the domain practitioner, who would refit quarterly, calls monthly windows a fair sample of that[^h12].
* **Gap:** 12 months, the source's label horizon: Bondora's default probability is "within one year horizon", and Go & Grow's `has_default_within_12_months` is "NULL if not measurable yet"; with the gap every training label is final when the window starts[^h10]. The gap also keeps out the borrower's own earlier loans whose default falls after the test loan's issue[^h9]. LightGBM, 2 seeds, ROC AUC (higher is better), split auditor:

  | Window | Gap 12 (implemented) | Gap 0 | Gap 0, same training size as gap 12 |
  |---|---|---|---|
  | Apr 2023 | 0.618 | 0.700 | 0.700 |
  | Oct 2022 | 0.726 | 0.761 | 0.764 |
  | Apr 2022 | 0.693 | 0.763 | 0.759 |
  | Dec 2021 | 0.635 | 0.725 | 0.726 |

  The gain of gap 0 comes from the newest labels, which resolve inside or after the test month, not from more rows. On a rebuilt borrower key (the next loan's previous-loan count one higher and its previous-loan amount higher by this loan's amount), a test loan whose earlier loan by the same borrower defaulted after the test loan's issue defaults at 89.3-98.8%, against 2.8-6.3% otherwise. Dropping the key-matched loans at gap 0 moves the score by only -0.003 to -0.005 against an equal random drop, so a key filter could not replace the gap.
* **Consistency:** departs from prosper_loan_data (no gap) for measured facts:

  | | bondora_p2p_loan_default | prosper_loan_data |
  |---|---|---|
  | Newest labels, same training size | +0.04 to +0.09 per window | +0.007 (95% CI -0.008 to +0.021) |
  | Borrower's next loan after an earlier default | defaults at 89-99%, no borrower id | filtered on `MemberKey` |
  | 12-month gap above the half floor | yes (51.7-75.4%) | no (6.7-32.5%) |

  It follows lending_club's 12-month gap (there under an exception to the floor) and is set apart from lt_vehicle_loan_default_prediction (no gap, a weak own-borrower link) by the strength of the link here, 89-99% against 3-6%, as strong as in alfa_battle_2_0_task_2.
* **Time frame:** the source's loans run 2009-02-28 to 2024-08-22, its default dates to 2024-05-23. Ours: the whole history from February 2009, since training on the 36 months before the gap gives mixed results (-0.008 to +0.016) and no case to cut it[^h11]; the newest test month is April 2023, the last whole month with a complete 12-month label; going back at a two-month step, December 2021 is the ninth window, the count aimed at for a table of this size; October 2021 would still train on 50.5% of the loans, August 2021 on 49.7%, under the floor[^h14][^h15]. The 33,559 loans of the last 12 months that fall in no window are in no split.
* **Panel:** every agent agrees on A; the shift of the default rate between training and test (22-29% against 10-15%) and the 33,559 loans in no split follow from the split and are accepted with it.
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | One month x 9, every second month, gap 12 (implemented) | Dec 2021 to Apr 2023 at a two-month step, each training on the loans issued 12 months or more before | 9: 4,279-7,418 loans (52,221 in all) and 531-1,013 defaults each; trains on 51.7-75.4% | reaches the target of 9 windows; spans two years; every window above the floor | tests six calendar months only; the month is our assumption |
  | B | Quarters x 6, gap 12 | consecutive quarters ending April 2023 | 6: 13,284-22,349 loans; trains on 51.0-71.4% (a 7th, Aug-Oct 2021, at 49.7% needs an exception) | every month tested | 6 of the 9 windows aimed at; monthly windows are not too small |
  | C | One month x 9, consecutive, gap 12 | the nine months August 2022 to April 2023 | 9: 3,914-8,310 loans; trains on 60.3-75.4% | every month of one year | one year only, where a spread over time is preferred |
  | D | One month x 9, no gap (prosper_loan_data's design) | the windows of A, each training on all earlier loans | 9: as A; trains on more rows | more training rows | trains on labels resolved in or after the test month (+0.04 to +0.09); keeps the own-borrower link (89-99% against 3-6%) |

* **Recommendation:** A: the gap is the source's own horizon and is needed here, every window keeps the floor, and the two-month step spreads nine windows over two years. **Decision:** sign off A, or change to B, C or D?

**Notes for the AI:** A is the current `SPLIT_WINDOWS`. B: `TemporalSplits(window=3, unit="months", gap=12, cutoffs=("2023-02-01", "2022-11-01", "2022-08-01", "2022-05-01", "2022-02-01", "2021-11-01"))`. C: `window=1, gap=12` with the nine cutoffs 2022-08-01 to 2023-04-01. D: `gap=0` with the cutoffs of A; rewrite the gap paragraphs of `splits_comment` (the table stays as the measured cost). On any change rewrite `splits_comment` and `task_summary.split` and re-run `dataset check`, `dataset windows` and the task probe.

[^h12]: **SPLIT-12** (Should): the horizon is a human judgment from the source (how far ahead the actor predicts, the refit cadence); the curator signs off the horizon and the test windows of every new temporal dataset.
[^h10]: **SPLIT-10** (Should; amended 2026-11-04 and 2026-11-05, Lennart, on lt_vehicle_loan_default_prediction): a label known only after a delay calls for a gap; a fixed outcome horizon removes the selection by the outcome, and the notes give what the newest labels add at equal training size.
[^h9]: **SPLIT-9** (Must; amended 2026-11-05, Lennart): a training row whose label tells a test row's outcome and was not yet known at the prediction point must not be in train; the link to the row's own entity is measured, not asserted.
[^h11]: **SPLIT-11** (Should): train on everything before the window (an expanding train side).
[^h14]: **SPLIT-14** (Must): at least 3 windows, each training on at least half of the data; a window under half is the curator's exception, down to 30%.
[^h15]: **SPLIT-15** (Must for the newest window, Should for the others): the newest complete period is a test window, and walking back needs a reason; nine windows are the count aimed at for a table of this size.

**Resolved (2026-12-12, Andrej):** A, as implemented: nine one-month windows every second month from December 2021 to April 2023, each training on the loans issued 12 months or more before it (51.7-75.4% of the loans); the record's CC line says the declared horizon is checked, and `task_summary.split` and `splits_comment` keep the reason.

**Issues for Andrej:**

1. **Drop `Gender` from an EU lender's credit decision?**

   * **Problem:**
     - The definition keeps `Gender` (decoded, with Bondora's code 2 "Undefined" and the undocumented -9 made missing), while the test the curator set for sex, today's law of the data's country, has been applied only to insurance pricing, and the credit datasets that keep sex are marked "not reviewed yet"[^g1].
     - Bondora lends in Estonia, Finland, Spain and the Netherlands, and the Consumer Credit Directive 2 (Directive (EU) 2023/2225), Article 6, bars discrimination on the grounds of Charter Article 21, sex among them, in granting credit from 20 November 2026; this reading comes from a reproduction of the EUR-Lex text and is still to verify.
     - Bondora is the first EU credit task in the benchmark, so either answer sets the stance for credit.
   * **Effect on the task:** in the test years code 2 marks 93-95% of Spanish loans and none elsewhere, so the shipped column is sex plus a second Spain flag in its missing values; dropping it cost 0.003-0.004 ROC AUC in the three windows measured.
   * **Experiments:** LightGBM, 3 seeds, ROC AUC (higher is better), domain practitioner, before code 2 was made missing:

     | Window | With `Gender` | Without `Gender` |
     |---|---|---|
     | Apr 2023 | 0.617 | 0.613 |
     | Aug 2022 | 0.660 | 0.657 |
     | Dec 2021 | 0.642 | 0.639 |

   * **Consistency:** the EU insurance tasks dropped sex under today's law (bemtpl97, frempl_french_motor_personal_line, pricing_game_2017_french_mtpl, spanish_homeowners_motor_insurance_2010_2014), and australian_vehicle_insurance_2004_2005 keeps it where the law allows; the credit datasets that keep it (home_credit_default_risk, credit_card_clients_default) are outside the EU and not reviewed (also home_credit_default_stability_1m, and credit_g, a German set, through `personal_status_sex`); keeping it here departs from the only written test without a fact that sets credit apart[^g2].
   * **Panel:** the critic: keeping is the departure, so drop until the credit question is settled; the advocate: extending the test to credit amends the rule, which is the curator's call, so the build stays until then; both agree that code 2 is missing if the column stays (done).
   * **Unknown:** whether Article 6's allowance for differences "duly justified by objective criteria" could cover a statistical sex difference; the EUR-Lex text would settle it, and the domain practitioner would not rely on it, since the EU court's Test-Achats ruling (2011) struck down the comparable actuarial exception for sex in insurance.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, decoded, Undefined missing (implemented until 2026-12-12) | `Gender` stays an input (Male, Woman, missing) | matches home_credit_default_risk and credit_card_clients_default; no rule amended | an EU lender may not use sex today; departs from the jurisdiction test without a fact |
     | B | Drop here, with a cross item on sex in credit (implemented) | `Gender` leaves the inputs; a GitHub issue asks the same question for home_credit_default_risk, home_credit_default_stability_1m, credit_card_clients_default and credit_g | today's law of the data's country, read for an EU lender; costs 0.003-0.004 ROC AUC (three windows); removes a second Spain flag | amends the rating-factor rule for credit; the legal reading is still to verify |
     | C | Keep until a cross item decides | as A now; the GitHub issue settles all five credit datasets together | one decision for the family | the dataset ships with a factor its actor may not use today |

   * **Recommendation:** B: it applies the curator's own test to the first EU credit task, the cost is negligible, and in the test years the column is mostly a country marker; the CCD2 reading is to verify before the cross item rules on the other four. **Decision:** A, B or C?

   **Notes for the AI:** on B, drop `Gender` in `_clean` (remove it from `set_missing`, `decode` and the categorical list, and remove `GENDER`), take "gender" out of `task_summary.known`, rewrite the `Gender` note of `curation_comments` as the drop and its reason; also take `Gender` out of the "Codes made missing" and "Codes decoded" bullets of `curation_comments` and out of the `set_missing` comment in `_clean` ("Gender 2 and -9") (CCD2 Art. 6 from 2026-11-20, today's law of the data's country; Andrej's decision), keep gender in the description of the rebuilt key (it is read from the raw file); write the credit amendment of the Tensions row on rating factors in principles.md as a draft for the curator; open the GitHub issue on sex in credit (the four datasets above; credit_g's `personal_status_sex` mixes sex with marital status); add the CC line; re-run `dataset check` and the leak and task probes.

   [^g1]: principles.md, Tensions, "A rating factor known at the prediction point against a factor the actor may no longer use" (USE-1, USE-6; amended 2026-11-09, Andrej): sex leaves the rating factors of an insurance pricing task when the law of the country the data come from bars it today, "as if the ban had always applied"; credit: home_credit_default_risk and credit_card_clients_default "keep it, not reviewed yet".
   [^g2]: Principles, "Consistent judgement": a dataset decided the other way from a precedent needs the fact that sets it apart, recorded by the curator. **CLEAN-10** (Should): a code that only means unknown is missing (Gender 2 "Undefined" in Bondora's field table).

   **Andrej (2026-12-12, change):** Option B: Drop here, with a cross item on sex in credit.

   **Resolved (2026-12-12, Andrej):** B: `Gender` leaves the inputs (dropped in `_clean`, out of the decoding, the codes made missing, the categoricals and `task_summary.known`; the notes give the drop and its reason); the other credit datasets that keep sex go to the cross-dataset issue on sex in credit (https://github.com/TabArena/data-foundry/issues/201). Measured on the new definition:

   | Check | Before the drop | After the drop |
   |---|---|---|
   | `dataset check` | 0 errors, 1 warning (`meta_license_unknown`) | 0 errors, 1 warning (`meta_license_unknown`), 3 infos; 23 features with the issue date |
   | Leak probe, all inputs (ROC AUC, 3 splits) | 0.641 | 0.636 |
   | Leak probe, best single input | 0.595 (`LanguageCode`, `Gender`) | 0.597 (`LanguageCode`) |
   | Task probe, random forest (mean ROC AUC, 5 of 9 windows) | 0.670 | 0.662 |
   | Task probe, LightGBM | 0.667 | 0.662 |
   | Task probe, linear | 0.655 | 0.649 |


2. **Sign off leaving Bondora's own rating, default probability, interest rate and expected loss out, while prosper_loan_data keeps Prosper's?**

   * **Problem:**
     - The definition leaves out Bondora's assessment (`Rating`, `ProbabilityOfDefault`, `ExpectedLoss`, `LossGivenDefault`, `ExpectedReturn`, `ModelVersion`, `Interest`, `MonthlyPayment`, `VerificationType`) and predicts before the platform's rating, while prosper_loan_data, built the same day, keeps Prosper's rating, estimates and rate for an investor funding a listing.
     - The fact that sets the two apart is measured: investors chose 3-8% of Bondora's funding in 2021-2023 against 100% in 2014-2017, and Go & Grow funded the rest without investors picking loans, so in the test years the decision is the platform's scorecard[^a1].
     - The fields were set at issue (the model version rises with the issue date), so keeping them would not leak; the question is which actor the task names.
   * **Effect on the task:** without the assessment the task is "score the applicant before the platform does"; with it, "improve on Bondora's own price", and adding Bondora's default probability, rating, interest rate and verification type to our inputs gains +0.03 to +0.07 ROC AUC per window (April 2023: 0.617 to 0.689).
   * **Experiments:** the investor-chosen share of the issued amount (domain practitioner, from the bid fields):

     | Year | Manual bids | Portfolio Manager | API | Investor-chosen in all |
     |---|---|---|---|---|
     | 2014-2017 | not split out | not split out | not split out | 100% |
     | 2021 | 4.8% | 0.1% | 3.1% | 8.0% |
     | 2022 | 2.5% | 0.0% | 1.9% | 4.4% |
     | 2023 | 0.8% | 0.2% | 2.4% | 3.4% |

     ROC AUC (higher is better), LightGBM, three windows (builder and domain practitioner):

     | Window | Our 23 inputs | Bondora's default probability alone |
     |---|---|---|
     | Apr 2023 | 0.617 | 0.636 |
     | Aug 2022 | 0.660 | 0.691 |
     | Dec 2021 | 0.642 | 0.674 |

   * **Consistency:** follows lending_club, which leaves LendingClub's grade and rate out (a comment of its first definition, no curator decision); departs from prosper_loan_data for the measured bid share, the fact that sets the two apart[^a2].
   * **Panel:** the advocate, the critic, the domain practitioner and the mediator all keep the drop with the bid-share fact; the precedent checker asked for that fact, and it was then measured.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep out, with a CC line (implemented) | the assessment stays out; a CC line records the actor and the bid-share fact | the actor of the test years; follows lending_club; the fact is measured | two framings of peer-to-peer default in the benchmark |
     | B | Include, as a stacking task | the nine fields join the inputs; the use case becomes improving on Bondora's price | +0.03 to +0.07 ROC AUC (measured with four of the nine fields); one framing with prosper_loan_data | investors pick only 3-8% of the funding in the test years; the model version is renumbered (0 again from 2022, 99 on 2,277 loans) |
     | C | A cross item on the platform's own score | as A now; a GitHub issue asks for one rule over lending_club, prosper_loan_data and bondora_p2p_loan_default: the score is an input when the actor sees it at the prediction point, and out when the actor is the platform before its rating | settles the family once | one more cross item; the rule could reopen lending_club, which is shipped |

   * **Recommendation:** A: the measured bid share sets Bondora's actor apart from Prosper's, and the drop follows the prediction point; C is cheap if you want the rule written down for the three. **Decision:** A, B or C?

   **Notes for the AI:** on A, add `CC (<date>, Andrej): Bondora's rating, default probability, interest and expected loss stay out (review issue 2, A): in the test years (2021-2023) investors chose 3-8% of the funding (manual, Portfolio Manager and API bids), against 100% in 2014-2017; Go & Grow funded the rest, so the decision is the platform's scorecard before its rating, unlike prosper_loan_data's investor at listing.` On B, move the nine fields from `BONDORA_ASSESSMENT` to the inputs (`ModelVersion` as a category), rewrite `use_case`, `known`, `changes`, `fit` and `fit_reason` and the assessment bullet of `curation_comments`, and re-run `dataset check` and the leak and task probes. On C, also open the GitHub issue on the three datasets, with the facts of prosper_loan_data's issue 2.

   [^a1]: **USE-3** (Must): name the prediction point, when the model is used and what is known then.
   [^a2]: **USE-6** (Must): anything known at the prediction point is a legitimate input, including a number the company itself computed; dropping it changes the task. Principles, "Consistent judgement": a pair of similar datasets decided the other way needs the fact that sets them apart, recorded by the curator.

   **Resolved (2026-12-12, Andrej):** A, as implemented: Bondora's rating, default probability, expected loss, loss given default, expected return, model version, interest, monthly payment and verification type stay out; the record's CC line records the actor and the fact that sets the case apart from prosper_loan_data (investors chose 3-8% of the funding in 2021-2023, against 100% in 2014-2017).

4. **Keep `AppliedAmount`, which from 2015-2016 on includes Bondora's contract fee, as published?**

   * **Problem:**
     - `AppliedAmount` is the amount the borrower applied for up to 2014, while from 2015-2016 on it includes Bondora's contract fee, a tariff by country and period (about 6.0-6.3% in Estonia, Spain and Finland up to 2018, 3.6-3.77% in Finland from 2019, 1% in the Netherlands), and from 2019 on it equals the funded amount, so part of the column is set by the platform's pricing, which the task otherwise leaves out[^f1].
     - Three Finnish amounts of 2021-2023 (4,150, 518 and 3,632, on bases of 4,000, 500 and 3,500; 36,569 loans) occur only with Bondora ratings B to D, so the amount also carries the platform's rating band, set after the prediction point.
     - The file holds no base amount: a country rule we infer reads back one base for 92.8-95.8% of the loans of each test window, but for only 74.6-82.2% of the loans of each year 2015-2019, and a wrong band gives a wrong base without an error.
   * **Effect on the task:** a model reads a little of Bondora's pricing and rating band through the amount, which a scorecard deciding before the rating would see only as the amount applied for; the measured gain on the label is small, and the change of definition in 2015-2016 makes the column the largest drift between training and test in every window (PSI 1.36-2.25).
   * **Experiments:** ROC AUC (higher is better), column auditor, claim auditor and mediator; the single-column AUC from the leak probe on the shipped frame:

     | What is scored | Against | Rows | ROC AUC |
     |---|---|---|---|
     | the fee part alone (amount minus its base) | the label | three test windows | 0.505-0.541 |
     | `AppliedAmount` alone | the label | three test windows | 0.499-0.540 |
     | `AppliedAmount` alone | the label | leak probe, 3 splits | 0.544 (0.562 before the `Gender` drop) |
     | the implied fee rate | the label | Finland from June 2021 | 0.493 |
     | the implied fee rate | rating C to HR | Finland from June 2021 | 0.556 |
     | `AppliedAmount` and `LoanDuration` | rating B to D | 2021-2023, 3 folds | 0.692 |
     | `AppliedAmount` and `LoanDuration` | the label | 2021-2023, 3 folds | 0.580 |

     One base amount read back by the country rule (FI 3.54-3.81%, EE and ES 6.14-6.36%, base a multiple of 50), mediator:

     | Loans | One base | No base | Several bases |
     |---|---|---|---|
     | each test window | 92.8-95.8% | 4.2-7.0% | 0-2.3% |
     | each year 2015-2019, a no-fee reading added | 74.6-82.2% | 17.8-25.4% together | |
     | the test windows, by country | ES 100%, FI 96.2%, EE 91.5%, NL 23.4% (its 1% fee outside the bands tried) | | |

   * **Consistency:** prosper_loan_data replaced its funded amount by the amount requested, computed from the source's own `PercentFunded` (a whole number before rounding for 98.3% of its loans), a repair from the source; here no source field gives the base, so option B would rest on a tariff we infer[^f2]. lending_club keeps the loan amount as published. The rule for unverifiable fields in a host's own competition data does not apply: Bondora's file is no competition, and the fee's timing is known (set at the contract)[^f3].
   * **Panel:** the critic asked to strip the fee, as pricing after the prediction point; the advocate kept the column with a note, as the measured signal is small; the mediator settled it as a note, since a repair from an inferred tariff is not a repair from the origin and keeps the B-D link, which sits in the base amounts.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the note (implemented) | `AppliedAmount` as published; a `Potential leak, kept on purpose:` note names the fee, the B-D amounts and the measured sizes | the source's field, unchanged; the fee part scores 0.505-0.541 on the label | a little of Bondora's pricing and rating band in an input; one column with two definitions over the history (PSI 1.36-2.25) |
     | B | Rebuild a base amount | where the country rule gives one base, `AppliedAmount` becomes it; otherwise missing | one definition across the history; the fee leaves the input | a tariff we infer, wrong without an error where the band is wrong; missing for 4.2-7.2% of test loans and 18-25% of the loans of 2015-2019; the B-D link stays in the bases |
     | C | Drop `AppliedAmount` | the column leaves the inputs | no pricing in the inputs | loses the loan size, the core field of the application and known at it |

   * **Recommendation:** A: the fee is a tariff fixed by country and period, not priced per loan (0.493 on the label within Finland), the rating link sits in the base amounts that B would keep, and no source gives the base, so B would be our own reconstruction; C removes the loan size for a small signal. **Decision:** A, B or C?

   **Notes for the AI:** on A, add the CC line and keep the note. On B, in `_clean` compute the base per loan issued from 2015: the bases that are multiples of 50 with the fee in the country's band (FI 3.54-3.81%, EE and ES 6.14-6.36%, NL 1%; amounts under 1,000 take the fee rounded down, e.g. 106 = 100 + 6), plus the amount itself as a no-fee reading; one base: that base; none or several: missing; rewrite the `AppliedAmount` note and `task_summary.known`, and re-run `dataset check` and the leak and task probes. On C, add `AppliedAmount` to `drop_columns` with its reason, take "the applied amount" out of `task_summary.known`, rewrite the note, and re-run the same.

   [^f1]: **USE-3** (Must): name the prediction point, when the model is used and what is known then; a value that did not exist at that point is a leak. **LEAK-10** (Must): a feature holds only what existed at the prediction point and never gives the target away; fix it in the definition the smallest way, else drop it.
   [^f2]: **PROV-13** (Must): when a release is damaged, check whether the origin has the clean data, and repair or rebuild from the origin when it has them. Principles, Tensions, "A better version against our own fix": a version the source defines replaces ours; a fix of our own invention does not.
   [^f3]: **LEAK-38** (Should; narrows LEAK-10): fields whose timing the source leaves undocumented and no test can establish, in data the owner released for its own competition, stay with a `Potential leak, kept on purpose:` note.

   **Resolved (2026-12-16, Andrej):** A, as implemented: `AppliedAmount` stays as published with its `Potential leak, kept on purpose:` note; the record's CC line records the decision.

5. **Keep the protocol note for the loans after each test window, where a borrower's next loan tells that the earlier loan was repaid?**

   * **Problem:**
     - The shipped frame holds the loans issued after each inner test window, and a test loan's next loan by the same borrower can be found on a key rebuilt from shipped columns (the previous-loan count one higher, the previous-loan amount higher by this loan's amount, the same country and language, the age 0 to 3 years higher).
     - A borrower in collection gets no new loan, so a next loan 180-365 days later marks a loan that defaults at 5.8-6.8%, against 20.6% over all loans.
     - A method that reads the later rows gains ROC AUC +0.03 to +0.06 on the three oldest windows and about 0 on the newest four, growing with the later data a window has.
   * **Background:** the benchmark guide states the protocol: "A fit and its predictions read only the train rows of the split and each test row's own features: no step may use other test rows, nor rows of the frame outside the split, which for a temporal window inside the history are the rows after it (a unit's later row can give its label away)." (docs/benchmark_integration.md); the definition's notes carry the same line[^p1].
   * **Effect on the task:** none for a method run through the harness, which serves a fold only its train rows and each test row's own features; a method that reads the whole frame scores the future (the next loan does not exist at the prediction point) and is called out.
   * **Experiments:** LightGBM, ROC AUC (higher is better), task gamer; honest baseline 0.662 over the nine windows; a random column moved single windows by -0.007 to +0.010:

     | Windows | Later data after the window | Gain from the next loan |
     |---|---|---|
     | Apr 2023 | 0 days | +0.000 |
     | Feb 2023, Dec 2022, Oct 2022 | 61-181 days | about 0 (Oct 2022: -0.004 to +0.006) |
     | Aug 2022, Jun 2022 | 242-304 days | +0.011 to +0.026 |
     | Apr 2022, Feb 2022, Dec 2021 | 365-485 days | +0.031 to +0.062 (Apr 2022: +0.039 to +0.062; Dec 2021: +0.031 to +0.060) |

     The key then also matched on gender, which the frame no longer ships (issue 1), so the key is looser now; the gain is a lower bound, as a better rebuild of the borrower would find more.
   * **Consistency:** follows the protocol lines of the temporal datasets with the same channel, among them african_credit_scoring_challenge (a later loan of the customer), mortgage and rain_in_australia; the rule as amended keeps one frame with a protocol line, not a frame per split[^p2].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the protocol note (implemented) | the frame ships whole; the notes and the benchmark guide say a fold reads only its train rows and each test row's own features | as every temporal dataset with the channel; the harness already serves a fold only those rows; honest scores unchanged | a method run outside the harness on the whole frame can read the later loans |
     | B | Cut the data per split | a frame per window, ending with its test window (no loan lies after the newest window, April 2023) | closes the channel in the data itself | nine frames instead of one; departs from the rule's one frame with a protocol line; the harness already closes it |
     | C | Nothing | the note leaves the definition | none found | a reader of the frame is not told the channel exists |

   * **Recommendation:** A: the harness serves each fold only its train rows and each test row's own features, the rule settles such channels by the protocol line, and the honest score does not move. **Decision:** A, B or C?

   **Notes for the AI:** on A, add the CC line and keep the `Protocol (LEAK-9, ...)` note. On B, the per-split frames need framework support (the rule's "no frame per split" is amended first); raise it with the curator before any change. On C, remove the `Protocol (LEAK-9, ...)` note from `curation_comments` (`splits_comment` has no such line).

   [^p1]: **LEAK-9** (Should; amended 2026-11-29, Lennart): the protocol covers every row outside a fold; a temporal test window inside the history ships with the rows after it, and the benchmark's protocol reads only the fold's train side and each test row's own features; a definition where a later row carries the label says so in its notes.
   [^p2]: **LEAK-9** Cases: "the protocol reads only the fold's train side and each test row's own features, stated in the benchmark guide and in the definition's notes; no frame per split" (rain_in_australia, bias_correction_r_bias_correction_r_2, mortgage); the sweep of 2026-11-30 added african_credit_scoring_challenge (a later loan of the customer, 0.09% default against 3.8% without).

   **Resolved (2026-12-16, Andrej):** A, as implemented: the `Protocol (LEAK-9, ...)` note stays in `curation_comments`; the harness serves each fold only its train rows and each test row's own features.


**Review panel:** ship after changes (mediator). Claim audit: 20 claims, 13 hold, 1 holds only for 2009-2018 (the funded amount below the applied amount), 4 refuted (`AppliedAmount` as the requested amount, the share of unknown education, one duplicate pair, at least 612 defaults a window), all corrected in the notes; untested: the per-loan label check after 2019 (monthly only), the licence. Column audit: no leak; four coded columns decodable from Bondora's archived field table, kroon amounts before 2011, scales changed within the history, all fixed; `AppliedAmount` kept with a note. Split audit: right, with notes; the "cannot be measured" claim on repeat borrowers replaced by the measured link. Domain practitioner: fit direct with the input gap named, `roc_auc` right; drop `Gender`. Blind review: include with changes; main concern a target and snapshot it could not verify, which the notes state, and the kroon amounts, fixed. Task gamer: no leak in the inputs or the split; one exploit through the loans after each test window (+0.03 to +0.06 on the three oldest windows), now a protocol note. Precedent check: two departures without a stated fact (the assessment drop against prosper_loan_data, `Gender` against the jurisdiction test), the gap consistent. Debate: agreed on the split, the gap, the fixes and the assessment drop with the bid-share fact; disputed: `Gender` (issue 1) and repairing `AppliedAmount`'s fee, settled by the mediator's check as a note.

<details><summary>Claim audit</summary>

**claim-auditor: bondora_p2p_loan_default (2026-11-30)**

The checks read the raw zip through `dataset.py` `_clean`. Splits were recomputed as train `LoanDate < start - 12 months` and test as the start month; the counts match the README table exactly.

**Claims**

| # | claim | source | test | result | evidence | rule |
|---|---|---|---|---|---|---|
| 1 | 300,246 loans, 20.6% default; test months 9.8-15.3% | task_summary.row/predicted | recount | holds | 300,246, 0.2057; windows 0.0979-0.1530 | - |
| 2 | Label = DefaultDate within 12 months of LoanDate; full first year observed (newest DefaultDate 2024-05-23, keep issues < 2023-05-01) | curation notes, `_clean` | assert in code; default before or on issue day; Go & Grow per loan and per month | holds | 0 defaults before or on the issue date. Loan-level join with Go & Grow `has_default_within_12_months` on (day, country, amount, rate, term): **99.53% agreement on 91,271 loans of 2009-2019** (357 ours No / G&G Yes, 68 reverse). Monthly rates differ by at most 0.70 pp (2016-10) in Jan 2016-Apr 2023 and by at most 0.17 pp in the test months | SPLIT-9, USE-3 |
| 2a | same, for the test era (2020-2023) | - | loan-level join 2020+ | untested | The join fails after 2019: G&G amounts and rates do not line up per loan (2,005 key matches of 170,114, amount ratios 0.1-10). The test-window labels rest on the monthly rates only (that agreement is tight) | EV-1 |
| 3 | Bondora's PD scores ROC AUC 0.617-0.709 in the nine windows | curation notes | AUC per window | holds | 0.6168 (Dec 2022) to 0.7091 (Apr 2022), no missing PD. In the builder's 3 windows our features score below PD alone every time (0.617/0.660/0.642 vs 0.636/0.691/0.674) | TP-11 |
| 4 | Assessment set at issue, not recomputed: ModelVersion rises with issue year, 99 on 2,277 loans of 2021-2022 | curation notes | year x ModelVersion crosstab | holds (weak evidence) | Versions step 0→1→2-4→5/6→0 by year; 99 = 1,593 + 684 = 2,277. A recomputed PD would carry the latest version on old loans | LEAK-10 |
| 5 | Stopped fields have no value in any test window | curation notes | value counts from Dec 2021 | holds | 97,618 loans: DTI, FreeCash and the 7 income items are 0, OccupationArea -1, RefinanceLiabilities 0, Equifax NA, MicroL "M" or NA | CLEAN |
| 6 | Funded `Amount` is below the applied amount for up to 39% of a year's loans | dataset.py comment, notes | share by year | holds only up to 2018 (39% is 2009) | 0.0% in 2019, 2021, 2022, 2023, 2024; 5.4% in 2020. In every test window `AppliedAmount == Amount` for 100% of loans | LEAK-10 |
| 7 | `AppliedAmount` is the application's amount, known before Bondora's pricing (implied by the prediction point) | use_case, notes | rounding by year; amount x Rating; fee-part AUC | **refuted as worded; small effect** | Multiples of 50 are 93-99.6% of 2011-2014 amounts but 1-21% from 2016 and 1% in 2023. Top test-era values are 4150, 4146, 518, 531, 2126, i.e. 4000/500/2000 plus a 3.65-3.75% or 6.2-6.3% contract fee. The fee rate differs by rating mix (4150: 83% C; 4146: C/D/E). The fee part alone gives AUC 0.505-0.541 in three windows, raw AppliedAmount 0.499-0.540. So the field is the issued principal with Bondora's fee, not the requested amount. Its definition changes over time, which explains it being the top-drift feature (PSI 1.36-2.25) | USE-6, LEAK-10, CLEAN |
| 8 | Education -1 is "3% to 12% of the loans a year from 2021 on" | curation notes | share by year | **refuted (kept rows)** | Kept rows: 3.1% (2021), 2.2% (2022), 2.3% (2023 Jan-Apr). 7.2% and 11.8% only in full-year 2023 and 2024, which are mostly dropped | - |
| 9 | Duplicate rows: one pair, same label | curation notes | duplicated on all features | **refuted (count)** | Two pairs (4 rows): Spanish loans of 530 at age 24, issued 2017-08-23 and 2017-09-01, all labelled Yes. The bundle info's "2 exact duplicate rows" counts the extras | - |
| 10 | Gender 2: 16,451 kept, 16,694 of 17,001 Spanish; default 52.9% vs 21.3%/14.7%; mostly Spain's own rate | curation notes | recount; rates within Spain | holds, and stronger | Counts exact. Within Spain: code 2 at 52.9%, code 0 at 55.6%, code 1 at 49.6%. Code 2 is 93-95% of Spanish loans in 2021-2023, so in the test era Gender≈2 almost copies Country=ES | (Gender kept: siblings) |
| 11 | 9 windows; train 51.7-75.4%; 33,559 rows in no split; a window before Dec 2021 trains on under half from Aug 2021 back | splits_comment | recompute (share = train / all kept rows) | holds | 51.70% (Dec 2021) to 75.4%; Oct 2021 would be 50.5%, Aug 2021 49.7%; unused rows 33,559 | SPLIT-15, temporal 50% floor |
| 12 | Builder report: ">=612 defaults each" test window | builder report | positives per window | **refuted** | Jun 2022 has 531 (612 is the Dec 2021 and Aug 2022 count). README and dataset.py do not repeat it | - |
| 13 | Every training label is final at the window start (gap 12 months) | splits_comment | construction plus label age | holds by construction | The label depends only on DefaultDate ≤ issue + 12 months, and the newest train loan is issued 12 months before the window. Backdated default dates cannot be tested with one snapshot; the G&G 2026 export agrees with the 2024 file, so no sign of late backfill | SPLIT-10 |
| 14 | LoanDuration and MonthlyPaymentDay are application fields | implied | vs original schedule | holds | LoanDuration = months from first payment to original maturity on 99.9% (all within ±1). `NrOfScheduledPayments` differs on 87% and was correctly dropped | LEAK-10 |
| 15 | NewCreditCustomer is consistent with the previous-loan fields | implied | crosstab | holds per Bondora's definition (untested: docs offline) | 27,402 True with previous loans > 0, 306 False with 0. This fits "no 3 months of history in Bondora"; the codebook could not be read | - |
| 16 | Withdrawn or cancelled loans: rows are credit outcomes (unwritten) | implied by row definition | loans fully repaid ≤14 days after issue | holds per the source's convention | 5,927 kept loans (1-2.5% a year in the test era), 8 labelled Yes. G&G labels the matching 1,241 as 0 (one 1), and its own `Returned` loans as 0. `LoanCancelled` is filled only in 2024 | USE-3 |
| 17 | Metric: fallback roc_auc; no source metric | metric reason | looked again (Lyócsa et al. 2022 abstract and summaries); positives per fold | holds | The paper compares default against profit scoring and reports accuracy and return differences; it fixes no threshold or cost. Each test window has 531-1,013 positives and both classes, so AUC is computable per fold; no scoring columns needed | MET-1, MET-2, MET-8 |
| 18 | Licence: Bondora states none | Source.license | - | untested | The Public Reports page is offline; not re-searched | PROV |
| 19 | No borrower id, so repeat borrowers cannot be keyed | notes | column list | holds | No `UserName` in the 97 columns | SPLIT-9 |

**Refuted and untested, ranked**

1. **`AppliedAmount` is not the requested amount (claim 7, with 6). Validity: Should. Small measured effect.**
   - **Finding:** From 2019 the field equals the funded amount on every loan. In the test era it is a base amount plus a Bondora contract fee of about 3.6-6.3%. The fee rate co-varies with the rating mix.
   - **What it changes:** The note "funded amount below applied for up to 39%" does not describe any test window. The prediction point ("before Bondora sets its rating and interest") is only roughly true for this feature: it carries Bondora's fee, a pricing output. The measured signal is small (fee part AUC ≤ 0.54). The change of definition (round amounts to fee-inclusive amounts in 2015-2016) also drives the largest drift in every window.
   - **Mildest remedy:** Say so in `curation_comments` and keep the feature (the contract amount is fixed at the decision).
   - **Stronger options for the curator:** derive the base amount (the applied amount without the fee), or raise it as a review item next to issue 1 (the assessment fields).
2. **Test-era label unverified per loan (claim 2a). Untested.** The 99.5% loan-level agreement covers only 2009-2019 training-era loans. The test months rest on the monthly rate match (≤0.17 pp). No change needed; the note should say the check is monthly for 2020-2023.
3. **Education -1 shares (claim 8).** Wording only: "2% to 3% of the kept loans a year from 2021 (7% in 2023, 12% in 2024 in the full file)".
4. **Duplicates (claim 9).** Wording: "two pairs of Spanish loans of 2017 with identical features, same label; kept".
5. **Builder's ">=612 defaults" (claim 12).** Only in the builder report; the minimum is 531 (Jun 2022). Correct it wherever the review quotes it.
6. **Licence (claim 18).** Untested; it stays with draft issue 3.

**Not a finding but worth the curator's eye**
- In the test era, Gender code 2 is close to a Spain flag (93-95% of Spanish loans). Its 52.9% default rate is Spain's rate (claim 10 holds). This supports draft issue 5 as built.
- Our features score below Bondora's PD in all three windows the builder tested. This is the size of draft issue 1's stacking gain.
- Withdrawn loans (≤14-day repayment) are kept with label No, the same as the source's own `has_default_within_12_months`. No change needed.

Sources: [Lyócsa et al. 2022, Financial Innovation](https://link.springer.com/10.1186/s40854-022-00338-5), [IDEAS record](https://ideas.repec.org/a/spr/fininn/v8y2022i1d10.1186_s40854-022-00338-5.html)

</details>

<details><summary>Column audit</summary>

**Column audit: bondora_p2p_loan_default (column-auditor, 2026-11-30)**

Read: dataset.py, record, the builder report, the final probes (leak, dtypes), knowledge files (principles, use_case, leak_checks, cleaning_features). Codebook: **Bondora's Public Reports field table, recovered from the Wayback Machine** (snapshots 2019-12-22 and 2024-03-02). Data checks on the raw LoanData.csv, loans issued before 2023-05-01, n = 300,246.

**Files.** Kaggle `marcobeyer/bondora-p2p-loans` holds one file, LoanData.csv (229.7 MB, 2025-09-12); the zip holds that file only and `_load_raw` reads it. No file left out.

**Column table (23 features + time key)**

| column | meaning (Bondora docs) | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| LoanDate | "Date when the loan was issued" | yes (time key) | datetime | fine | — |
| NewCreditCustomer | "0 Customer had at least 3 months of credit history in Bondora, 1 No prior credit history" | yes | 0/1 cat | fine (25,450 "new" loans have 1 earlier loan: <3 months of history, consistent with the definition) | — |
| ApplicationSignedHour | hour the application was signed (not in the 2019/2024 field table) | yes: equals the hour of LoanApplicationStartedDate for 79.2% | numeric hour | fine | CLEAN-12 table (cycle hour = number) |
| ApplicationSignedWeekday | weekday of signing; 1 = Sunday ... 7 = Saturday (92.1% match to the start date under that coding) | yes | numeric 1-7 | fine; the coding (1 = Sunday) could go in a comment | — |
| LanguageCode | "1 Estonian 2 English 3 Russian 4 Finnish 5 German 6 Spanish 9 Slovakian" | yes | integer codes as category, **not decoded** | cleaning: decode 1-6, 9 into the words; 7, 8, 10, 13, 15, 19 (670 loans, NL only), 21, 22 undocumented, stay codes | CLEAN-12 |
| Age | "The age of the borrower when signing the loan application" | yes | numeric; <18 to missing | fine | CLEAN-11 |
| Gender | "0 Male 1 Woman 2 Undefined" | yes | integer codes, **not decoded** | cleaning: decode; 2 "Undefined" is a code that only means unknown, so missing by the rule (its signal stays as the missing pattern) or kept as a level "Undefined" (curator) | CLEAN-12, CLEAN-10 |
| Country | residency | yes | category | fine | — |
| AppliedAmount | "The amount borrower applied for originally" | yes as documented; **question**: see problem 3 | numeric, EUR (2009-2010 converted from EEK: 319.56 = 5,000 EEK) | question for the curator | USE-6, LEAK-10 |
| LoanDuration | "Current loan duration in months" | yes in fact: equals the original schedule (FirstPaymentDate to MaturityDate_Original) for 99.91%, and for 99.99% of the 101,867 rescheduled loans; equals the current schedule for only 0.01% of loans whose maturity moved. Mismatches (279, mostly 2009-2012) have the base default rate (20.8% vs 20.6%) | numeric | fine (the word "Current" is not borne out) | LEAK-10 |
| Education | "1 Primary 2 Basic 3 Vocational 4 Secondary 5 Higher education" | yes | integer codes as unordered category, **not decoded**; -1/0 to missing | cleaning: decode; code 2 Basic vanishes (925 loans in 2015, 4 in 2021, 0 from 2022) while 1 Primary rises (96 to 8,348): the form merged them, so merge 1 and 2 into one level (one scale, CLEAN-21); order: the codebook order is ordinal except vocational vs secondary (partial order: unordered with a note, as marketing_campaign) | CLEAN-12, CLEAN-21, CLEAN-14 |
| EmploymentDurationCurrentEmployer | "Employment time with the current employer" (bands) | yes | unordered category | cleaning: the band scale changed: UpTo2/3/4Years stop in 2019-2020 (0 in the test period) and UpTo5Years jumps (927 in 2016 to 14,740 in 2019), so from 2017 UpTo5Years means 1-5 years; Retiree and Other start in 2017, TrialPeriod ends 2020. Merge UpTo2-5Years into one "1-5 years" level; with Retiree/Other off the scale it stays unordered with a note. Missing (3,332 loans 2021+) coincides 100% with Education -1: one form variant, label 17-18% vs 12.3%, known at application | CLEAN-21, CLEAN-12 |
| HomeOwnershipType | "0 Homeless 1 Owner 2 Living with parents 3 Tenant, pre-furnished 4 Tenant, unfurnished 5 Council house 6 Joint tenant 7 Joint ownership 8 Mortgage 9 Owner with encumbrance 10 Other" | yes | integer codes, **not decoded** | cleaning: decode. Scale change: 4, 6, 7, 9 fall to ~0 from 2020 and 10 Other starts 2017 (note; merging needs a mapping the docs do not give). Code 0 "Homeless": 39 loans 2009-2010, none 2011-2021, then 73 Estonian loans in 2022-2023 defaulting at 9.6% (below the period's 12-14%): likely a reused or default code, question (missing vs keep) | CLEAN-12, CLEAN-21, CLEAN-11 |
| IncomeTotal | "Borrower's total income" (monthly) | yes | numeric | **cleaning**: in Estonian kroon before 2011-01-01: median 10,100-12,200 a month in Jun-Dec 2010, 720-865 from Jan 2011 (EEK/EUR 15.6466; AppliedAmount of the same loans is already in EUR). 1,822 loans (all EE, 2009-2010, training sides only). Divide by 15.6466 for LoanDate < 2011-01-01. 106 incomes >100,000 (max 1,012,019): unusual, stay or check | CLEAN-21 |
| ExistingLiabilities | "Borrower's number of existing liabilities" | yes | numeric count | 0 for every 2009 loan and 52% of 2010 (with LiabilitiesTotal 0): not recorded then; 2009 to missing (CLEAN-10), 2010 not separable; training only | CLEAN-10 |
| LiabilitiesTotal | "Total monthly liabilities" | yes | numeric | **cleaning**: EEK before 2011 too (median 400-2,000 in H2 2010, 99-193 in H1 2011): same fix as IncomeTotal; 2009 all 0 = not recorded | CLEAN-21, CLEAN-10 |
| MonthlyPaymentDay | "The day of the month the loan payments are scheduled for" | yes (chosen at application; differs from FirstPaymentDate's day equally for rescheduled and other loans, 30.5% vs 31.4%) | numeric | fine | — |
| NoOfPreviousLoansBeforeLoan | "Number of previous loans" | yes (as of application by name) | numeric | fine | — |
| AmountOfPreviousLoansBeforeLoan | "Value of previous loans" | yes | numeric, EUR in 2009-2010 too | fine | — |
| PreviousRepaymentsBeforeLoan | "How much the borrower had repaid before the loan" | yes | blanks to 0 where no previous loan | fine | CLEAN-10 |
| PreviousEarlyRepaymentsCountBeforeLoan | "How many times the borrower had repaid early" | yes | numeric | fine | — |
| PreviousEarlyRepaymentsBeforeLoan | early repaid amount (field name misspelt "Befole" in the docs) | yes | blanks to 0 where count 0 | fine | CLEAN-10 |
| CreditScoreEeMini | 1000 ... 500, words per level | yes (bureau at application); EE only (96% filled in EE) | ordinal decoded, worst first, 0 to missing | fine; order checked against the docs (label 37.7% at 500 down to 12.8% at 1000) | CLEAN-14 |
| CreditScoreFiAsiakasTietoRiskGrade | "RL1 Very low risk 01-20 ... RL5 Huge risk 81-100" | yes; FI only | one unordered category holding two scales | cleaning: two scales in one column (RL0-RL5 to 2017-06-15, 6,418 loans, training only; digits 1-8 after, undocumented). RL1-RL5 have words and an order (label 27%, 37%, 56%, 46%, 80%); RL0 (1 loan) is outside the scale. Mildest: decode RL1-5 into the documented words and leave the digits as codes, noting the two scales; or split into two columns (CLEAN-21). Not material for the test windows (digits only) | CLEAN-12, CLEAN-21 |

Dropped columns: I agree with every drop in AFTER_PREDICTION_POINT, BONDORA_ASSESSMENT, STOPPED_2018 and the ids/timestamps. One remark: `Interest` is documented as "Maximum interest rate accepted in the loan application", the borrower's bid in the auction years; dropping it is still right for the years when Bondora sets the rate (the task predicts before the pricing), no change proposed.

**Problems, ranked (principles.md: Musts before Shoulds; none found at Must strength)**

1. **The four integer-coded categoricals can be decoded (CLEAN-12, Should).** The definition says the code tables are offline and no first-party copy was found; Bondora's own Public Reports page on the Wayback Machine (2019-12-22 and 2024-03-02) gives the words for Gender, Education, HomeOwnershipType, LanguageCode (and the Asiakastieto RL scale). Claim refuted; the dtype probe's four flags are answered by it. Remedy: `CODE_LABELS` + `decode` for the documented codes, undocumented LanguageCode values stay codes; Gender 2 "Undefined" to missing or kept as a level (curator; the rule says missing); update the Dtypes bullet and cite the archived page.
2. **Kroon amounts before 2011 (CLEAN-21, Should).** IncomeTotal and LiabilitiesTotal of the 1,822 Estonian loans of 2009-2010 are in EEK (x15.6 too large; step at 2011-01) while AppliedAmount and the previous-loan amounts are in EUR. Training rows only, so the score barely moves, but the column holds two units. Remedy: divide both by 15.6466 for LoanDate < 2011-01-01, one comment line. Also: ExistingLiabilities/LiabilitiesTotal are 0 for every 2009 loan (not recorded): missing for 2009.
3. **AppliedAmount may carry Bondora's offer (USE-6 / LEAK-10, question for the curator).** From 2019 the funded Amount equals AppliedAmount for 99.3% of loans, and in 2021-2023 three exact amounts (4,150, 518 and 3,632; 36,569 loans, 48% of Finnish loans, none in other countries) occur only with Bondora ratings B-D, never A/AA/E/F/HR; they default at 9.0% against 13.7% for the rest. AppliedAmount + LoanDuration predict "rating in B-D" at AUC 0.692 (3-fold, 2021+) against 0.580 for the label. Reading: a fixed-amount product offered by rating band, so the "applied" amount is partly Bondora's offer, which the task means to leave out (as it drops Rating and Interest). Alternative reading: a product the applicant chose, gated by rating (selection of issued loans, which is acceptable). Not settled by the data; options: (A) keep with a `Potential leak, kept on purpose:` note naming the product amounts; (B) add a note and ask a domain check of Bondora's Finnish product range 2021-2022; (C) drop AppliedAmount (too strong: it is a core application field and its single AUC is 0.562). Recommendation A, with B if a source is found.
4. **Category scales that changed within the history (CLEAN-21, Should).** EmploymentDurationCurrentEmployer (UpTo2-4Years folded into UpTo5Years from 2017-2019), Education (Basic folded into Primary from 2017-2019), HomeOwnershipType (4, 6, 7, 9 retired, 10 Other added from 2017). The test windows see only the new scales; the training sides hold levels that no longer exist and an UpTo5Years / Primary level whose meaning changed. Remedy: merge UpTo2-5Years into "1-5 years" and Primary+Basic into one level (lossless for the new scale); HomeOwnershipType only a note (no mapping given). Order: EmploymentDuration and Education stay unordered with a note (off-scale Retiree/Other; vocational vs secondary).
5. **CreditScoreFiAsiakasTietoRiskGrade, two scales (CLEAN-12/21, Should, low impact).** Decode RL1-5 with Bondora's words, RL0 to missing; digits stay codes; or split the column. Training only.
6. **HomeOwnershipType 0 "Homeless" in 2022-2023 (question, low).** 73 Estonian loans, 9.6% default, after 11 years without the code: probably a default/placeholder value; missing (CLEAN-11) or keep.

**No leak found** among the kept columns: LoanDuration is the original term in fact (99.9%) despite the word "Current"; the previous-loan fields are "before loan" by definition and weak (single AUC <= 0.55); bureau scores are application-time and country-scoped; ApplicationSignedHour/Weekday match the application start; MonthlyPaymentDay is not reset by rescheduling. No column stops or starts within the test period (all 23 filled or missing at a stable share through 2021-06 to 2023-04; EeMini/FI grade shares move with the country mix, not the recording).

</details>

<details><summary>Split audit</summary>

**Split audit: bondora_p2p_loan_default (split-auditor, 2026-11-30)**

**Verdict: right with notes.** The leaf, the regime, the 12-month gap and the nine windows hold up against the data. The gap is not only defensible, it is needed: with gap 0 a refit would learn from first-year outcomes that resolve during the test month, which adds +0.04 to +0.09 ROC AUC at equal training size, and test loans whose earlier loan by the same borrower defaulted after the test loan was issued default at 89-99%. One note to fix: the splits comment says the repeat-borrower link "cannot be measured" (no borrower id). It can be measured on a rebuilt key, and SPLIT-9 asks for the measured numbers rather than an assertion.

Models: LightGBM, 400 trees, 2 seeds.

**Tree walk (SPLIT-36)**
Dated Event Log → [LOG.meets] cases after the data (a new loan application) → Order and windows step → [ORDER.order] yes (`LoanDate` recorded on every loan) → [ORDER.windows] yes (35 monthly candidates; 20 at ≥50% train share) → [ORDER.small] no (large table) → **L-ORDER.windows**. This is the same leaf that `split_leaf`, the splits comment and the screening name. It is a forced leaf for neither reason and has no unanswered question.

**Checks with numbers**

| Check | Result |
|---|---|
| Time column = prediction moment (USE-3) | The prediction point is the application, and the time column is the issue date. Days from application start to `LoanDate`: median 0, p99 8, p99.9 17, max 83. Days from listing: p99 6, max 29. No loan is more than 30 days apart. The difference is negligible against a 12-month horizon and gap. |
| Input issued ahead of the time column | None. Bondora's PD, rating and interest are dropped. |
| Newest period complete | April 2023: 247 loans a day (March 268, February 236; 2022 range 130-225). Default rate 13.0% (Oct 2022-Mar 2023: 14.5-15.3%). Of its 12-month defaults, 39.7% fall in months 10-12 after issue, against 29.8-43.3% for the 2021-2023 cohorts. There is no shortfall of late defaults at the release end, which matches the builder's Go & Grow comparison (within 0.7 pp a month to Apr 2023). Cut at LAST_LABELLED_ISSUE 2023-05-01 against the snapshot 2024-05-23: the latest loan has 23 days of margin. |
| Cancelled loans | 0% in every month 2021-2023 among the kept loans. No selection. |
| Label delay vs gap (SPLIT-10) | Fixed 12-month horizon, so the label is final exactly 12 months after issue. The 12-month gap at window start means every training label is final at the refit. `label_known_by="window_start"` (the default) is the right reading; there is no snapshot lag to model. |
| Floor (SPLIT-14) | All nine windows ≥50%: 51.7% (Dec 2021) to 75.4% (Apr 2023). No exception needed. |
| Least test window | 4,279 loans and 531 defaults (Jun 2022). Every window ≫ 33. |
| Window count (SPLIT-15) | Target 9. 9 reached. The step of two months would allow a 10th window above the floor (Oct 2021, 50.5%), so it is the target that stops at 9, not the floor. The comment's phrase "under half from August 2021 back" is accurate. |
| Newest window included | Yes (April 2023). |
| Window choice from statistics | Two years (2021-2023) and six calendar months. No model score was used. |
| Training history (SPLIT-11) | Expanding. Training on only the 36 months before the gap gives -0.008, +0.009, +0.016 and -0.006 AUC (Apr 2023, Oct 2022, Apr 2022, Dec 2021). That is mixed and gives no case for truncating the 2009-2019 history. |
| Train/test target shift | Training sides default at 22.7-28.3%, test windows at 9.8-15.3% (the post-2020 book). This follows from the split and is part of the task. |
| Rows in no split | 33,559 loans of the last 12 months fall in no window. That is inherent to a gap of 12 with spaced windows. |

**Gap 0 against gap 12 (the alternative I doubted, as prosper_loan_data ships it)**

| Window | n train gap 12 | n train gap 0 | gap 12 (shipped) | gap 0 | gap 0, equal size to gap 12 (oldest dropped) | gap 12, last 36 months only |
|---|---|---|---|---|---|---|
| 2023-04 | 226,451 | 292,828 | 0.618 | 0.700 | 0.700 | 0.610 |
| 2022-10 | 189,647 | 256,202 | 0.726 | 0.761 | 0.764 | 0.734 |
| 2022-04 | 164,959 | 226,451 | 0.693 | 0.763 | 0.759 | 0.709 |
| 2021-12 | 155,214 | 202,628 | 0.635 | 0.725 | 0.726 | 0.629 |

The gain of gap 0 comes from the newest labels, not from more rows (equal-size ≈ full). Those labels resolve inside or after the test month, so a refit at the window's start could not hold them.

**Repeat borrowers on a rebuilt key (SPLIT-9: measured, not asserted)**
Key: the borrower's next loan carries `NoOfPreviousLoansBeforeLoan`+1 and `AmountOfPreviousLoansBeforeLoan` + this loan's funded `Amount` (rounded), with the same `Country` and `Gender`, issued later, and age +0 to 3.
- Of 164,110 loans with ≥1 earlier loan, 159,015 match some candidate and 62,557 match exactly one. As a placebo, with gender shuffled 121,979 still match some candidate, so the "any match" key is loose. The unique matches carry the label signal below, which chance matches could not produce.
- Median predecessor lag is 91 days (p90 347). In the test windows, 877-1,229 of 910-1,369 uniquely matched test loans have their predecessor in the 12 months before the window, which is the zone the gap removes.

| Window | test loans | uniquely matched | predecessor in gap zone | predecessor defaulted after the test loan's issue | test default rate after a predecessor default | after a predecessor without default | unmatched |
|---|---|---|---|---|---|---|---|
| 2023-04 | 7,418 | 1,369 | 1,229 | 78 | 97.5% (79) | 3.2% | 14.0% |
| 2023-02 | 6,621 | 1,047 | 922 | 45 | 95.8% (48) | 4.6% | 16.5% |
| 2022-12 | 5,792 | 968 | 875 | 73 | 98.6% (74) | 2.8% | 15.3% |
| 2022-10 | 4,962 | 1,067 | 974 | 68 | 93.2% (73) | 3.9% | 16.7% |
| 2022-08 | 4,408 | 999 | 917 | 75 | 97.4% (77) | 6.3% | 14.1% |
| 2022-06 | 4,279 | 946 | 866 | 81 | 98.8% (81) | 3.4% | 12.7% |
| 2022-04 | 6,756 | 1,165 | 1,074 | 97 | 96.9% (98) | 3.8% | 14.5% |
| 2022-02 | 5,736 | 910 | 849 | 54 | 93.2% (59) | 4.3% | 12.1% |
| 2021-12 | 6,249 | 1,001 | 877 | 50 | 89.3% (56) | 5.0% | 9.8% |

A borrower's loans default together. This is alfa_battle_2_0_task_2's strong link (95.1% against 2.3%), not lt_vehicle's weak one. The 12-month gap removes it by construction: a predecessor that trains is issued ≥12 months before the window, so its first-year label is final before any test loan. With gap 0, dropping every loose-key match from training (21,002-27,984 loans) moves AUC by only -0.003 to -0.005 against an equal random drop (0.686/0.689 Apr 2023, 0.695/0.698 Aug 2022, 0.718/0.723 Dec 2021). The gap-0 gain is therefore mostly the recency of unmatured labels (SPLIT-10), not only the own-borrower shortcut. A key filter like lending_club's could not replace the gap.

**Problems (ranked by principles.md)**
1. **The splits comment asserts that the repeat-borrower link cannot be measured (SPLIT-9, Must: "measured, not asserted").** The rebuilt key measures it: 89-99% default after a predecessor default against 3-6%, and 877-1,229 test loans a window have a predecessor inside the gap. The claim list's "Repeat borrowers: cannot verify" is refuted. *Remedy (notes only):* replace "the shortcut of SPLIT-9 that the release cannot measure (it has no borrower id)" with the rebuilt-key numbers and the gap-0 table (what the newest labels add at equal size: +0.04 to +0.09), and keep the gap.
2. **Consistency with prosper_loan_data (cross item, not this dataset's fix).** The two siblings were built in parallel. Prosper ships gap 0 under SPLIT-10's fixed-horizon clause and the floor (its 12-month gap leaves 10-32% training), and measured gap 0 at +0.026 AUC (review editor's note: that figure mixes training size with label maturity; Prosper's equal-size figure is +0.007, 95% CI -0.008 to +0.021). Bondora keeps the gap because the floor allows it. Both readings fit SPLIT-10 ("a gap is set where late labels are documented and the collection does not cover them"; a departure only where the floor forces it). The size here, +0.04 to +0.09 at equal size, is evidence for the curator that the fixed-horizon "no selection" argument does not make unmatured labels harmless. This belongs in the cross review only if prosper's gap is reopened; nothing changes here.
3. **Window choice note (SPLIT-15, Should, minor).** The every-second-month step covers six calendar months (Feb, Apr, Jun, Aug, Oct, Dec) and never an odd month. Monthly default rates show no seasonality (2022: 11.8-15.7% with no calendar pattern), so this costs little. *Option:* swap Feb 2022 and Apr 2022 for Nov 2021 (51.0%) and Mar 2022 (54.0%) to cover 8 calendar months. Recommendation: keep as built; the regular step is simpler to state.

No other problem found. The time column is the prediction moment, no input is issued ahead of it, the newest period is complete, no rows are selected by outcome, the floor holds, the test windows are large, and the training history is right.

**Horizon (H block, for the record's review)**
- **Verdict:** keep as built (option A).
- **Window length:** 1 month. Our assumption. Bondora states no refit cadence or test period, and a month is a refit's worth of applications (4,279-7,418 loans).
- **Gap:** 12 months. Derived from the source's label horizon: Bondora's PD is "within one year horizon", and Go & Grow's `has_default_within_12_months` is "NULL if not measurable yet". Label delay = exactly 12 months from issue, with no recording lag (late-default share stable to April 2023). Measured need: +0.04 to +0.09 AUC from unmatured labels at equal size, and a strong own-borrower link inside the gap zone.
- **Refit cadence:** monthly (assumed). The step between tested windows is two months, a sampling of the deployment period rather than the cadence.
- **Period covered:** Dec 2021-Apr 2023. The newest whole month with a complete 12-month label (Apr 2023) back to the oldest window with ≥50% training (Dec 2021 at the two-month step). Not tested: before 2021 (pandemic low lending, the Estonia/Spain book, and under the floor) and after Apr 2023 (no labels).

| Option | Windows | Test window size | Train share | Covers | Note |
|---|---|---|---|---|---|
| **A (implemented):** 1 month, gap 12, every 2nd month | 9 | 4,279-7,418 (52,221 total) | 51.7-75.4% | Dec 2021-Apr 2023, 6 calendar months, 2 years | target 9 met; a 10th (Oct 2021, 50.5%) is available |
| B: 3 months, gap 12, consecutive quarters ending Apr 2023 | 6 (7th Aug-Oct 2021 at 49.7% needs an exception) | 13,284-22,349 | 51.0-71.4% | Nov 2021-Apr 2023, all months | below target 9; monthly windows are not small (SPLIT-17 not triggered) |
| C: 1 month, gap 12, nine newest consecutive | 9 | 3,914-8,310 | 60.3-75.4% | Aug 2022-Apr 2023 only | one year; SPLIT-15 prefers spread |
| D: 1 month, gap 0 (prosper's choice) | 9+ | as A | higher | as A | trains on labels resolved in or after the test month: +0.04 to +0.09 AUC at equal size; own-borrower link 89-99% against 3-6%; reject |

**Recommendation:** A.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: bondora_p2p_loan_default (2026-11-30)**

I review this as a credit-risk modeller at a European consumer P2P platform. I build the application scorecard whose PD sets the rating and the interest rate. I also look at it as an investor on the platform. Experiments: LightGBM, 400 trees, 3 seeds, windows 2023-04, 2022-08 and 2021-12, the builder's set-up.

**Verdict**

- **Fit: direct, with one input gap named.** The prediction point (the application, before Bondora's rating and rate), the 12-month label (the horizon of Bondora's own PD) and the monthly windows with a 12-month gap all match how a scorecard is built, refit and validated. The gap: the public file holds far fewer inputs than a real scorecard, and in the test era Spanish and Dutch loans have no bureau score at all (below). `fit_reason` should name this. It is a thin version of the real decision, not another decision.
- **Metric: yes.** `roc_auc` is the Gini (2·AUC − 1) that scorecard teams use to pick and validate models. Calibration to the current default level is a separate recalibration step. A proper score would mostly measure the drift in the base rate: on log loss our model loses to a constant at the test rate in 2 of 3 windows (table). MET-1, MET-8.
- **Actor against the sibling: both are legitimate.** prosper_loan_data takes the investor at listing and keeps Prosper's rating and rate (USE-6). Bondora takes the platform's scorecard before its own rating, like lending_club. The data backs this choice for Bondora's test period. In 2021-2023 manual, Portfolio Manager and API investor bids funded only 3-8% of the issued amount (2021: 4.8% + 0.1% + 3.1%; 2022: 2.5% + 0.0% + 1.9%; 2023: 0.8% + 0.2% + 2.4%). The rest was funded by Bondora's own Go & Grow product, where investors do not pick loans. In 2014-2017 investor bids funded 100%. So the investor actor hardly exists in the windows we test. The platform scorecard is the real decision. Draft issue 1, option A (leave the assessment out) is right.

**1. Inputs at the moment of the decision**

I have these at application: age, country, language, education, employment length, home ownership, total income, monthly liabilities and their count, applied amount and term, payment day, signing hour and weekday, the local bureau grade, and the borrower's earlier Bondora loans. All are known before the decision. None looks recorded later. `Amount < AppliedAmount` is 0.0% in the test era, so no counter-offer remnant leaks.

Inputs I would always have but the file lacks, in order of how much they change the task:

1. **A bureau result for every applicant.** In the test era (Dec 2021-Apr 2023) the Finnish Asiakastieto grade covers 100% of FI loans and the Estonian score covers 99.4% of EE loans. ES (4,486 loans, 43.6% default) and NL (685 loans, 23.1% default) have no bureau field: both Spanish scores stopped in 2018-2019. No real scorecard decides without a bureau pull. Even FI and EE have only a coarse grade, not the payment-default entries or the inquiry counts.
2. **Affordability.** Bondora still computes DTI, free cash and the income components, but stopped publishing them after 2 June 2017. Only `IncomeTotal` and `LiabilitiesTotal` remain. Dropping the dead fields is correct, but the scorecard I build would run on them.
3. **Fields missing from this copy.** The documented `PublicDatasetItem` has marital status, dependants, employment status, work experience, use of loan, city and county. They are not in the Kaggle copy (or not filled). I could not check whether Bondora still records them.
4. **Bank-statement and open-banking data.** Modern EU consumer lenders use them. They were never public.

Consequence: our features reach ROC AUC 0.617-0.660, against 0.636-0.691 for Bondora's own PD on the same windows. The platform scores better with its private data. That is expected and not a defect.

Inputs I would *not* use:

- **`Gender`.** No EU lender I know of would put sex into a 2026 consumer scorecard.
  - CCD2 (Directive (EU) 2023/2225), Article 6, applies from 20 Nov 2026 and bars discrimination in the conditions for granting credit on any ground of Charter Article 21. Sex is one of those grounds. There is a carve-out for differences "duly justified by objective criteria". After Test-Achats, I would not rely on it for a statistical sex difference.
  - Credit scoring is also a high-risk use under the AI Act.
  - In the test era `Gender` is in fact a Spain flag. Code 2 covers 4,204 of 4,486 ES loans and 0 loans elsewhere. Code 2 is widely read as "undefined", which I could not confirm from a first-party source.
  - Dropping it costs ROC AUC −0.004, −0.003 and −0.004 (table) and log loss ±0.002.
  - The Tensions row on rating factors (principles.md) applies today's law only to insurance. For credit it lists home_credit_default_risk and credit_card_clients_default as "not reviewed yet". So this is a cross-dataset question for the credit family, not only for this dataset.
  - Options: (A) keep as built (home_credit precedent); (B) drop `Gender` here because EU law bars it today, as for bemtpl97; (C) open a cross item for every credit dataset with a sex column (home_credit_default_risk, credit_card_clients_default, this one, any other). **I recommend C, with B for this dataset.** It is an EU lender, the column is mostly a Spain marker, and dropping it costs at most 0.004.
- **`Age`** is also a Charter Article 21 ground. EU lenders do use it, under the objective-justification carve-out. Keep it.
- **`LanguageCode`** can stand in for ethnicity or nationality, for example Russian speakers in Estonia. Its codes are undecoded (draft issue 4). Keep it, but name it if the curator takes up option C.
- **`LoanDate` as a feature.** A scorecard would not carry the application date. Here it stands in for the vintage and policy era, which a practitioner handles by weighting recent vintages. Without it ROC AUC falls from 0.660 to 0.607 in Aug 2022. Training on the last 36 months without the date did not recover that (0.624). So the date does real work against the 2014-2019 → 2020+ regime change. That is legitimate. I would only mention it in the notes.
- `VerificationType` (dropped as assessment) is a fact of the underwriting process rather than a model output. In the test era it is 98.2% code 4 (likely "income and expenses verified", unconfirmed), so dropping it loses nothing. No issue.

**2. The target**

Default within 12 months of issue is exactly what my PD predicts: Bondora's `ProbabilityOfDefault` is "within one year horizon". I want a probability, which I map to rating bands and a rate. `DefaultDate` is when collection starts, the platform's own default event, and it matches Go & Grow's `has_default_within_12_months` within 0.7 pp a month. Most loans run 60 months (median), so lifetime loss pricing would need more than the first year. The rating, though, is set on the 12-month PD. The label is not a proxy (USE-5).

**3. Rows and test data**

- One row = one granted application. Rejected applications are absent. A scorecard is developed on accepted loans in practice too (reject inference aside), and the credit precedents (lending_club, granted loans only) accept this.
- Test windows = next month's applicants, refit with only outcomes already matured. That is what I face. The 12-month gap is right (SPLIT-10).
- I would refit quarterly rather than monthly, but monthly windows are a fair sample of that. On draft issue 2, option A is fine.
- What the test faces: training sides at 22-28% default (2014-2019 Estonia and Spain) against 10-14% in the test months (Finland-led). This regime shift is real and is the hardest part of my job, so the benchmark tests something practitioners care about. It also explains why log loss is a poor choice here (below). Draft issue 6 is an accept.

**4. Would I use the model?**

Not as it stands. A Gini of 0.23-0.32 is below the platform's own model, because the bureau and affordability inputs are missing (gap 1). I would trust it more without `Gender` and with every applicant carrying a bureau result. As a benchmark of method skill on a real, drifting credit population, it is sound.

**5. Metric**

`roc_auc` scores my decision: yes (MET-1, MET-8). AUC/Gini is how scorecards are compared and validated. Calibration is tested and fixed separately, against the current default level.

A proper rule (`log_loss`) would score mostly how well a model corrects the base-rate drift between training and test, not how well it ranks applicants:

| window | test default | train default | ours AUC | no Gender AUC | no Gender, no date AUC | last 36 m, no date AUC | ours log loss | constant at test rate log loss |
|---|---|---|---|---|---|---|---|---|
| 2023-04 | 0.130 | 0.226 | 0.617 | 0.613 | 0.622 | 0.611 | 0.389 | 0.386 |
| 2022-08 | 0.139 | 0.255 | 0.660 | 0.657 | 0.607 | 0.624 | 0.396 | 0.403 |
| 2021-12 | 0.098 | 0.282 | 0.642 | 0.639 | 0.637 | 0.643 | 0.323 | 0.321 |

No threshold or cost is fixed by the source (MET-6, MET-7), so `roc_auc` it is. Origin: `fallback` as declared, or `context` (Gini is the industry's scorecard metric). Either is defensible. I would not change it.

**What an expert would change, ranked**

1. Name the input gap in `fit_reason`: a thin public subset of the application, and no bureau field for ES/NL in the test era. Keep the fit direct.
2. `Gender`: drop it here (option B) and open a cross item for sex in credit tasks (option C). See section 1.
3. Draft issue 1: keep option A. In the test era the investor decides on ≤8% of the funded amount, so the assessment-as-input task (prosper-style) has no real actor there. The two siblings differ legitimately: Prosper 2011-2012 investors funded whole loans by picking listings.
4. Draft issues 2 and 6: accept as built.

**Sources**

- Bondora `PublicDatasetItem` field documentation (mirror): https://docs.rs/crate/bondora/latest/source/docs/PublicDatasetItem.md. No code tables for gender, education, home ownership, language or verification. PD "within one year".
- CCD2, Directive (EU) 2023/2225, Article 6 (via https://lawplayer.com/eu/article/32023L2225/art_6, reproducing EUR-Lex): Charter Article 21 grounds, objective-criteria carve-out. Applies from 20 Nov 2026. Article 18 bars GDPR Article 9 special categories from the creditworthiness assessment.
- Directive 2004/113/EC: https://eur-lex.europa.eu/eli/dir/2004/113/oj/eng. I could not read its scope article, so I do not rest on it.
- The builder's assessment experiment (Bondora PD alone 0.636/0.691/0.674).
- prosper_loan_data and lending_club `dataset.py`.
- `use_case.md`: USE-1, USE-3, USE-5, USE-6, USE-8. `metrics.md`: MET-1, MET-6, MET-7, MET-8. principles.md: the Tensions row on rating factors.

</details>

<details><summary>Blind review</summary>

**Blind review: bondora_p2p_loan_default**

I worked only from the clean-room kit (a 200,000-row sample of the data and the task text) and the public web.

**Verdict**

**Include with changes.** This is a real underwriting task on real loan data, with honest pre-issue features, a temporal split that suits it, moderate non-trivial signal and no leak I could find. It needs a currency fix for 2009-2010, nominal codes typed as categories, and a documented target definition and follow-up horizon.

**Task and use**

A P2P platform (Bondora) or an investor decides at listing or funding time whether to grant or buy a loan. The question is whether the borrower will default within 12 months of `LoanDate`. This is a standard use. All 23 features are application or bureau data, or the borrower's history before this loan (`...BeforeLoan`). I found no post-issue column: no payments, no status, no `DefaultDate`, no recovery or EAD. Bondora's own `Rating`, `Interest`, `ProbabilityOfDefault` and `ExpectedLoss` are absent. Investors did see those at listing time, so leaving them out is a choice (we are not benchmarking against Bondora's model) and not a leak. I would keep them out.

**Concerns, most serious first**

1. **Target definition and follow-up horizon are undocumented (could not verify).** the task text names `default_within_12_months` but does not say how it was derived. I assume `DefaultDate - LoanDate <= 12 months`, with Bondora's default meaning about 60 days past due. It also does not give the snapshot date of the source export. Loans run to 2023-04-30, so a full 12-month window needs a snapshot from 2024-05 or later.
   - The data suggest the window is mostly complete. The 2023 default rate (14.3%) is the same as 2022 (13.4%), and April 2023 dips only slightly (12.8% vs 14.6-15.2% in Jan-Mar 2023).
   - I could not confirm the snapshot date. The Bondora public-reports page now redirects to goandgrow.eu with "The Reports page is being revamped". The Kaggle page did not render, and the IEEE DataPort files need a login. The IEEE version covers only "between 1st March 2009 and 27th January 2020", so it cannot be the source of 2020-2023 rows.
   - **Change:** state the derivation, the snapshot date and the source file in the task text. Drop loans with less than 12 months of follow-up before the snapshot.
   - A related point: loans with `LoanDuration < 12` (about 13k in the sample) mature before the window closes. Their default rate is similar (about 10-14%), so the label is still well defined, but this should be stated.

2. **IncomeTotal is in EEK, not EUR, for 2009-2010 loans.** Median `IncomeTotal` is 10,200-12,100 per quarter through 2010Q4, then drops to 740-805 from 2011Q1. `AppliedAmount` in the same rows was converted: 319.5582 = 5,000 EEK / 15.6466. That affects about 1,200 rows in the sample (2009-2010), all on the training side.
   - **Change:** divide `IncomeTotal` by 15.6466 for `LoanDate < 2011-01-01`. The alternative is to start the data in 2011 or later. The 2009-2012 rows are a different era anyway: 1,820 rows, Estonia only, mostly missing bureau fields.

3. **Nominal codes stored as floats or ints.** `HomeOwnershipType` (0-10), `LanguageCode` (1-22, with codes such as 6 meaning ES at 53% default), `Gender` (0/1/2, where 2 means undefined) and probably `Education` (1-5, which is ordinal) are numeric. `MonthlyPaymentDay` has 20 rows equal to 0, which is invalid.
   - **Change:** make `HomeOwnershipType`, `LanguageCode` and `Gender` categorical. Keep `Education` numeric (ordinal) or make it categorical. Set `MonthlyPaymentDay == 0` to NaN.
   - `CreditScoreFiAsiakasTietoRiskGrade` mixes grades 1-8 with RL0-RL5 and has an empty level RL0. As a category this is acceptable.

4. **Strong drift and regime changes. This is a feature, but expect it.** The default rate goes from 37% (2017) to 10% (2021) to 14% (2023). Spain stays at 43-65% while Finland falls from 51% (2017) to 7.5% (2021). New countries appear late: NL from 2022, and SK only in 2014-2015.
   - A country-mean model has AUC 0.68 on 2019-2020 test windows but 0.43-0.50 on 2020H2-2021H2, which is worse than random. Bureau fields are missing in shifting proportions: `CreditScoreEeMini` is 28-78% missing depending on year, and `CreditScoreFiAsiakasTietoRiskGrade` 28-85%.
   - The temporal split is the right regime for this. **Change:** only report that windows before 2019 are not used for testing (the data before 2014 are too small), and check that each of the 9 test windows has enough positives. In my half-year windows the smallest had 6,334 rows at 10% positives, which is fine at full size.

5. **Repeat borrowers without an ID.** 44-57% of loans are to returning customers (`NewCreditCustomer == False`), and there is no borrower ID. Under a temporal split, earlier loans of the same person in training are legitimate history, the same as the `...BeforeLoan` features. This is not a leak, but a test row's borrower may appear in training.
   - Exact duplicates are negligible: 2 full-row duplicates in 200k, with no conflicting labels.
   - **Change:** none required. Note it in the task text.

6. **Signal: moderate and not trivial.** I trained LightGBM with an expanding window and nine half-year test windows from 2019-01 to 2023-01. AUC was 0.66-0.75 (mean about 0.71). Training on only the last 2 years gave about the same result (0.66-0.75).
   - No single feature exceeds AUC 0.59 on the last window. The top gain features are Country (25%), AppliedAmount (13%), Age, LoanDuration and PreviousRepaymentsBeforeLoan.
   - There is room between models and no shortcut. The size (300k rows) is ample.

7. **Missing classic Bondora application fields.** The public LoanData has more application-time fields, among them `UseOfLoan`, `MaritalStatus`, `EmploymentStatus`, `VerificationType`, `DebtToIncome`, `FreeCash` and the granted `Amount`. Several were blanked after about 2017 (GDPR), so dropping them is reasonable. The task does not say why they were dropped.
   - **Change:** if `VerificationType` and the granted amount are populated through 2023, consider adding them. Otherwise document why they were left out.

**Training weight**

the task text names no weight column, so there is nothing to judge.

**What I could not check**

- The exact source file and snapshot date, and the target derivation. These pages were inaccessible or not rendered: the Bondora reports redirect, Kaggle, and the IEEE files behind login.
- The licence. IEEE DataPort lists its 2009-2020 copy as "Creative Commons Attribution", but I found no licence or reuse clause on Bondora/Go & Grow. The source of the 2020-2023 rows is unclear.
- The full 300,246 rows. I saw only the 200k sample.
- The exact 9 test windows used by the task. I used my own half-year windows.

</details>

<details><summary>Task gamer</summary>

**Task gamer: bondora_p2p_loan_default**

**Verdict:** I found no leak inside the 24 features or the shipped split. The splits keep a 12-month gap before each test window, there are no copies across the split, and row order and number formats give nothing. The one exploit needs `data.parquet` rows dated after the test window. With them, a participant can find the same borrower's next loan, and that loan shows this loan was repaid. It adds +0.03 to +0.06 AUC on the three oldest test windows and nothing on the newest four.

Honest baseline: untuned LightGBM on `features()` (`LoanDate` as days), with no weight (task.json names none). Mean AUC 0.6617 over 9 monthly test windows.

| split | test month | train end | baseline AUC |
|---|---|---|---|
| r0f0 | 2023-04 | 2022-03 | 0.6145 |
| r1f0 | 2023-02 | 2022-01 | 0.6358 |
| r2f0 | 2022-12 | 2021-11 | 0.7019 |
| r3f0 | 2022-10 | 2021-09 | 0.7319 |
| r4f0 | 2022-08 | 2021-07 | 0.6623 |
| r5f0 | 2022-06 | 2021-05 | 0.6870 |
| r6f0 | 2022-04 | 2021-03 | 0.6684 |
| r7f0 | 2022-02 | 2021-01 | 0.6410 |
| r8f0 | 2021-12 | 2020-11 | 0.6129 |

**Exploits, ranked by gain**

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Find the same borrower's next loan among rows dated after the test window. Match on gender, country, language, age (+0 to +3), previous-loan count = n+1, and previous-loan amount = this loan's previous amount + its applied amount. Then use whether a next loan exists, the days until it, and repayments made in between. The lookahead is limited to the data left after each test window, the same for train and test rows. | 0.6617 | 0.6830 (loose key), 0.6775 (+education and payment day, unique match), 0.6743 (unique match) | -0.006 to +0.062. ~0 on r0-r3 (0-6 months of later data); +0.011 to +0.026 on r4/r5; +0.039 to +0.062 on r6-r8 | No. The next loan does not exist yet at the prediction point. | Give the model only the train and test rows of a split, never rows dated after the test window. Or cut `data.parquet` per split. |

Looking rows up in Bondora's public LoanData report (it carries loan status and default dates) is a lookup in the published source. It is not a flaw of the task.

**Flaws that hurt an honest model**

| # | Flaw | Honest score | Better score | Gain (per split) | Note |
|---|---|---|---|---|---|
| 1 | Old training rows (2009-2019) come from a different regime. The default rate was 25-45% in 2014-2019 against 10-15% in 2020-2023. Country, language code and the Finnish risk grade change direction: alone they score AUC 0.58-0.60 on the 2022-10 to 2023-04 windows and 0.39-0.47 on the 2021-12 to 2022-04 windows. A classifier separates the last 20k training rows from the test rows with AUC 0.955 (r0). | 0.6617 | 0.6685 (only the last 2 years of training rows) | -0.012 to +0.037 (+0.037 on r6, about 0 or less on most other splits) | Small and inside the noise on most splits (the random-column refit moved splits by up to ±0.010). Keeping only 1 year is worse (0.6487). Starting at 2014 changes nothing (0.6607). It is a drift warning, not a defect. |

**Mechanism and the mildest fix**

**Exploit 1, the borrower's next loan.** Bondora logs each repeat loan with the borrower's running totals: the number of previous loans, their amount, and the repayments made so far. A loan's next loan therefore has previous count = n+1 and previous amount = this previous amount + this amount. Matching on that and on gender, country, language and age links 29-77% of rows, depending on how strict the key is.

How the next loan relates to default (strict key, unique matches):
- With the next loan 180-365 days later, 5.8-6.8% of loans default. The base rate is 20.6%.
- With the next loan 90-180 days later, 8.9-9.8% default.
- With the next loan taken immediately (zero repayments in between), 7-8% default.

This is the outcome showing through: a borrower in collection does not get a new loan, and the next loan's repayment total reveals payments on this loan.

The gain follows how much later data exists after each test window:
- r0 has 0 days of later data: +0.000.
- r3 has 181 days: -0.004 to +0.006.
- r6 has 365 days: +0.039 to +0.062.
- r8 has 485 days: +0.031 to +0.060.

That pattern rules out noise. A random column moved splits by -0.007 to +0.010.

The key is loose: a median of 94 candidates under the loose key and 2 under the strict key. A better entity rebuild would likely gain more.

The exploit needs rows dated after the test window. A harness that gives the model only its split's train and test rows closes it. Within the test month alone the lookahead is at most 30 days, and next loans that close carry no signal: default rates of 17-22% against 20.6% overall. My first try at that version scored 0.6365-0.6430, below the baseline. Mildest fix: do not expose rows dated after the split's test window, or ship `data.parquet` cut per split.

**Flaw 1, the old regime.** The default rate moved with Bondora's policy (2014-2019 high, 2020+ low), and several categorical features change their effect over time. Since `LoanDate` is a feature, the trees can isolate the newest period; dropping it costs 0.024 AUC (0.6376). That is a legitimate use of the date, not an exploit. Mildest fix: none needed. Optionally, start the training data in 2018 or later, or note the drift.

**Attacks that found nothing**

- **Row order.** Rows are sorted by `LoanDate`. Row position within the test window gave AUC 0.47-0.52, and position within the day 0.48-0.51. The next row's label agrees as often as chance (e.g. 0.772 vs 0.774 expected on r0).
- **Number formats, alone.** Decimal part, whole-number share, last digit and round-100 flags of amount, income, liabilities and repayments, plus missing counts, score AUC 0.575 on their own. Missing repayment fields carry a weak class link: 17.4% default vs 20.7% (repayments), 10.3% vs 20.6% (early repayments).
- **Number formats, added to the model.** They add -0.002 (0.6593), so they carry nothing beyond the features. They look like a legitimate proxy (stated vs exact income), not a leak.
- **Exact copies across the split.** 0 test rows have an exact feature copy in training (r0-r2 checked). There are 2 duplicate rows in the whole table.
- **Training rows dated at or after the prediction point.** None. Every split ends training 12 months before its test month (e.g. r0: train ends 2022-03-31, test is 2023-04), so every training label had matured.
- **Each feature alone.** No single column comes close to the full model; the best is Gender at 0.577. Nothing looks recorded after the decision (the platform's own rating, interest rate, and status or default dates are absent).
- **Random column added.** 0.6623 vs 0.6617; per split -0.007 to +0.010. That is the noise band.
- **Web search** (Kaggle, IEEE DataPort, theses) for "leak" or "magic feature" threads on Bondora found none. Published work warns only against status, repayment and default-date columns, which are not in this kit.

**What I could not check**

- Whether the `...BeforeLoan` fields count only events before `LoanDate`. Bondora computes them, and I could not see their cut-off. A quick test would be whether a next loan taken within 0-7 days shows repayments made in between.
- Whether the source snapshot is at least 12 months newer than 2023-04-30, so that the newest test window (r0) has fully matured labels.
- Whether the benchmark harness exposes rows dated after the test window. That decides whether exploit 1 can be used at all.
- A stronger entity rebuild (fuzzy granted amount, chains through several loans). I ran only the exact-sum key, so exploit 1's gain is a lower bound.

</details>

<details><summary>Precedent check</summary>

**Precedent check: bondora_p2p_loan_default (precedent-checker, 2026-11-30)**

I read the definition (`dataset.py`), the record, the builder report, the register (6,407 decisions; flags on USE-6, SPLIT-9 and SPLIT-10), the sibling definitions (lending_club, prosper_loan_data, home_credit_default_risk, lt_vehicle_loan_default_prediction, credit_g, give_me_some_credit, african_credit_scoring_challenge, credit_card_clients_default, mortgage), prosper's builder report, the Tensions table of principles.md, the SPLIT-9 and SPLIT-10 text and Cases rows, and the USE-6 and USE-8 text and Cases rows.

**Verdicts per decision**

| # | Decision (builder) | Verdict | Closest precedents |
|---|---|---|---|
| 1 | Leave out Bondora's rating, PD, EL, LGD, return, ModelVersion, Interest, MonthlyPayment, VerificationType (draft issue 1, A) | **departs without a fact that sets it apart** from prosper_loan_data, which is built in parallel and keeps the same kind of fields. It also cites USE-6 the wrong way round. | lending_club (v1 definition comment, never a curator decision; the use case survived the reviews of 2026-11-11 and 2026-11-23); prosper_loan_data (keeps, investor actor, same day); mortgage (keeps the lender's interest rate); USE-6 (Must) |
| 2 | Gender kept (draft issue 5) | **departs without a stated reason** from the jurisdiction test of the Tensions row on rating factors. The precedents it cites (home_credit, credit_card_clients_default) are non-EU credit cases and are marked "not reviewed yet". | Tensions row "A rating factor known at the prediction point…" (amended 2026-11-09, Andrej); bemtpl97, frempl, pricing_game_2017, spanish_homeowners (EU, dropped); australian_vehicle_insurance (non-EU, kept); home_credit_default_risk and credit_card_clients_default (credit, kept, not reviewed) |
| 3 | 12-month gap, no entity filter (draft issue 2, horizon) | **consistent, with a stated reason**, but the notes give the weaker reason first | SPLIT-9 (Must) with lending_club's rebuilt `borrower_key` (Andrej, 2026-11-11), prosper (MemberKey filter, gap 0), lt_vehicle_loan_default_prediction (gap 0 under a fixed horizon, an application; Lennart, 2026-11-05); SPLIT-10 base text |
| 4 | Funded `Amount` dropped, `AppliedAmount` kept | consistent (LEAK-10). Prosper keeps its funded amount for a stated reason: 2.6% differ there, against up to 39% a year here, and no listed amount ships in Prosper's file. | prosper_loan_data note on `LoanOriginalAmount` |
| 5 | Fields Bondora stopped recording (2017-2019) dropped | consistent | lending_club's 14 fields reported only from December 2015 (Andrej, 2026-11-11, SPLIT-32) |
| 6 | `VerificationType` dropped with the assessment | consistent with decision 1 as built (lending_club drops `verification_status`). It moves with whatever the curator decides on decision 1. | lending_club |
| 7 | Issued loans only, fit `direct`, no `Selection Bias` marker | consistent: like lending_club, which also has an approval use case and only granted loans. Lennart set lt_vehicle apart on 2026-11-05 (USE-8 Cases row). Option B of decision 1 changes the actor, so the fit is re-read there. | USE-8 row lt_vehicle_loan_default_prediction; lending_club, home_credit, credit_g, give_me_some_credit (no marker) |
| 8 | `meta_license_unknown` to accept (draft issue 3) | consistent | lending_club (accepted: terms of use, uploader's CC0 on Kaggle); prosper_loan_data (same warning) |
| 9 | Metric: fallback roc_auc | consistent | lending_club, prosper_loan_data |
| 10 | Year 2024 = the export pinned (PROV-9) | consistent | PROV-9 |
| 11 | Unknown codes made missing (Education -1/0, HomeOwnershipType -1, EeMini 0, Age <18) | consistent (CLEAN-10). There is one possible gap inside the definition: Gender code 2 (see the note under decision 2). | lending_club `emp_length` unknowns |
| 12 | `LoanDuration` kept | consistent. lending_club drops `term` as "part of the company's own assessment", but after its 36-month selection `term` is constant, so its drop is moot. Prosper keeps `Term`. | lending_club, prosper_loan_data |

No drift: no curator has decided the platform-assessment question, or sex in credit. No exception of a kind that already has three: Bondora's gap is not an exception to SPLIT-10. The register's `amendment_due` flags on SPLIT-9 and SPLIT-10 do not involve this dataset.

**Decision 1: Bondora's own assessment**

- Prosper and Bondora are two P2P platforms whose listings show the platform's rating, loss estimate and rate to investors before funding. Prosper keeps these fields with an investor actor (`ProsperRating`, `EstimatedLoss`, `BorrowerRate`; USE-6). Bondora drops them with a platform-before-rating actor, as lending_club does. Neither definition names a fact of the platform that sets one actor apart from the other. Prosper's own panel raises the same question as its issue 4, so the question spans three datasets: a cross-dataset item fits (lending_club, prosper_loan_data, bondora_p2p_loan_default).
- The lending_club precedent is a code comment of the v1 definition ("We stick to treating the task as a pre-assessment modelling. An alternative version could also function as a 'stacking' model…"). The register holds no curator decision on it. The use case did pass the 2026-11-11 and 2026-11-23 reviews unchanged.
- Mis-citation: `curation_comments` says "Dropped as Bondora's own assessment and pricing (USE-6, …)". USE-6 (Must) says the opposite: "Anything known at the prediction point is a legitimate input, including a number the company itself computed… dropping it changes the task". The drop rests on the choice of prediction point, before the rating model runs (USE-3, prediction point), not on USE-6. Whichever option the curator chooses, the citation should change.
- Facts the builder measured that bear on the choice: the fields are set at issue (ModelVersion rises with the issue date), so keeping them leaks nothing. Bondora's PD scores ROC AUC 0.617 to 0.709 alone. Adding PD, Rating, Interest and VerificationType gains +0.03 to +0.07 (Apr 2023: 0.617 → 0.689). At Prosper the gain is +0.014 (0.707 → 0.721).

Reflection prompt, in the issue shape:

1. **Leave out Bondora's rating, default probability and interest rate, while prosper_loan_data keeps Prosper's?**
   * **Problem:**
     * prosper_loan_data, built the same day, keeps the platform's rating, loss estimate and rate for an investor deciding on a listing. This definition drops the same kind of fields for a platform-before-rating actor, and neither names a fact that sets the two platforms apart.
     * The drop follows lending_club, whose exclusion is a v1 code comment, not a curator decision. USE-6 (Must) reads the other way, yet the notes cite USE-6 for the drop.
     * Measured here: the fields are set at issue, and adding them gains ROC AUC +0.03 to +0.07 per window.
   * **Consistency check:** your call on bondora (drop, following lending_club) differs from prosper_loan_data (keep, USE-6, investor actor, same day), and the two platforms show the same fields to investors at listing. What sets Bondora apart?

     | | Option | Pro | Con |
     |---|---|---|---|
     | a | Keep the drop, recorded with a distinguishing fact: in the test windows (Dec 2021 - Apr 2023) Bondora funded loans mostly through automated Portfolio Manager and Go & Grow, not manual investor bids, so the platform's own scoring is the decision. To measure: the `BidsManual` share of the funded amount per year. | keeps lending_club's framing; one fact, checkable on the file | the fact is unmeasured yet. If manual bids are a real share, the investor actor exists here as at Prosper. |
     | b | Keep the assessment fields with an investor actor, as prosper_loan_data does (rating, PD, EL, LGD, ExpectedReturn, Interest, MonthlyPayment, VerificationType; ModelVersion as a recorded version) | the same decision for both P2P platforms; USE-6 read as written; +0.03 to +0.07 | departs from lending_club, which is then reopened (option d); input drift across ModelVersion renumbering (0 again from 2022, 99 on 2,277 loans) |
     | c | Treat prosper like bondora: reopen prosper's issue 4 and drop its assessment | consistent with lending_club | drops a USE-6 input at Prosper too. Prosper's investor actor is the source's own setting. |
     | d | A cross-dataset item for the three P2P datasets: one rule for a platform's own score (which actor, which prediction point) | settles the question once, as an amendment or a USE-6 Cases row | one more cross item for the curator |

   * **Recommendation:** (d) with (a) for now. Keep the build, measure the manual-bid share, and fix the citation to the prediction point (USE-3), not USE-6. If manual bids are a real share in 2021-2023, (b). (USE-6; lending_club, prosper_loan_data)

   Footnote: **USE-6** (Must): a company's own estimate made before the outcome is a legitimate input; dropping it changes the task.
   Footnote: lending_club v1 definition comment (pre-assessment use case); prosper_loan_data `curation_comments` ("ours is the investor's"), its panel's draft issue 4.

**Decision 2: Gender in an EU credit task**

- The Tensions row on rating factors (amended 2026-11-09, Andrej) decides sex by "today's law of the data's country", as if a ban had always applied. It is written for insurance pricing. Credit is listed as "home_credit_default_risk (`CODE_GENDER`) and credit_card_clients_default (`SEX`), credit not insurance, keep it, not reviewed yet". The builder's precedent is therefore an unreviewed default, and both datasets are outside the EU (Home Credit: country unnamed; the card data: Taiwan).
- Bondora lends in Estonia, Finland, Spain and the Netherlands, and the use case is a lender's decision today. EU law on sex in credit (to verify before relying on it): Directive 2004/113/EC bars sex discrimination in access to goods and services, financial services included. Its actuarial exception (Art. 5) covered insurance only and was struck down in Test-Achats. Directive (EU) 2023/2225 (Consumer Credit Directive 2), Art. 6, adds a non-discrimination clause for credit and applies from 20 November 2026. Read by the jurisdiction test, sex would leave this task. Bondora is the first EU credit case.
- The builder's own facts weigh the same way. Code 2 is almost all Spanish (16,694 of 17,001), defaults at 52.9%, and reads as a recording convention, not a sex. Bondora's API documentation, as I recall it, coded Gender 0 male, 1 woman, 2 undefined (unverified; the docs are offline, and the Wayback Machine may hold them). If that holds, CLEAN-10 makes code 2 missing, as the definition does for Education -1.

1. **Keep `Gender` as a feature of an EU lender's credit decision?**
   * **Problem:**
     * The jurisdiction test the curator set for sex (today's law of the data's country) drops it in every EU insurance task. Bondora is the first EU credit task, and EU equal-treatment law (Directive 2004/113/EC; CCD2 Art. 6 from 20 November 2026; to verify) likely bars sex in credit decisions.
     * The cited precedents, home_credit_default_risk and credit_card_clients_default, are non-EU and marked "not reviewed yet" in the Tensions row.
     * Code 2 (16,451 kept loans, 98% Spanish, 52.9% default) looks like "undefined", a recording code, not a sex.
   * **Consistency check:** your call on bondora (keep `Gender`) follows two unreviewed non-EU credit datasets but departs from the jurisdiction test applied to bemtpl97, frempl, pricing_game_2017 and spanish_homeowners (EU, dropped) and australian_vehicle_insurance (kept where law allows). What sets Bondora apart?

     | | Option | Pro | Con |
     |---|---|---|---|
     | a | Keep, recorded with a distinguishing fact: the jurisdiction test covers insurance pricing only, and credit stays a data-time use case (USE-6 keeps factors known at application) | no change to the build; matches home_credit and credit_card_clients_default | needs a fact that sets credit apart. EU law seems to bar sex in credit as in insurance. |
     | b | Drop `Gender`, extending the jurisdiction test to credit: EU law bars it today | one stance for sex across EU pricing and lending | first credit application of the row; the Tensions row is amended (credit added) |
     | c | Keep `Gender` and set code 2 missing (CLEAN-10), if the codebook confirms "undefined" | fixes the encoding whatever the answer to (a) or (b) | depends on recovering the codebook |
     | d | A cross-dataset item: the jurisdiction test for credit (Bondora EU; home_credit, credit_card_clients_default, credit_g (Germany, EU) and other credit sets reviewed by country) | settles "not reviewed yet" once | credit_g (German) may change too |

   * **Recommendation:** (d), with (b) for Bondora if the EU-law reading holds. Then code 2's meaning no longer matters. Otherwise (a) plus (c). (Tensions row on rating factors; USE-6, CLEAN-10)

   Footnote: principles.md, Tensions, "A rating factor known at the prediction point against a factor the actor may no longer use" (USE-1, USE-6; amended 2026-11-09, Andrej).
   Footnote: **USE-6** (Must); **CLEAN-10** (codes that mean unknown are missing).

**Decision 3: the 12-month gap**

Consistent. A fixed 12-month horizon alone would, under lt_vehicle_loan_default_prediction (2026-11-05, Lennart; SPLIT-10 Cases row "an application") and prosper_loan_data (same day, gap 0), permit gap 0. Two facts set Bondora apart, and both are in the data:

- SPLIT-9 (Must) can be neither met nor measured without a gap. No borrower id ships (`UserName` is absent), and no stable fields exist to rebuild a key: no birth date, ZIP code or first-credit-line date, unlike lending_club's `borrower_key` (Andrej, 2026-11-11) and home_credit's key. Prosper filters on `MemberKey`; Bondora cannot. The gap removes the shortcut by construction.
- The floor holds with the gap: 51.7% to 75.4% train in every window. At lending_club (12-month gap 22.5-45.9%) and prosper (10-32%) it would not.

Suggestion, not a departure: `splits_comment` leads with "The gap is the outcome window (SPLIT-10)…" and gives SPLIT-9 second. Under SPLIT-10 as amended, a fixed horizon alone does not call for a gap, so the decisive reason is SPLIT-9 with no borrower id, and it should lead. As prosper does, the notes could state the cost: ROC AUC with gap 0 against gap 12 at equal windows. This is optional, since the gap is chosen, not waived. The builder's horizon options (A/B/C: monthly x9, quarterly x7, 2021 months under the floor) depart from nothing. Option C would be an exception to SPLIT-14 needing the curator's sign-off, like lending_club's 2014 Q4 (Andrej, 2026-11-20).

**Reverse checks on prosper_loan_data (for its own review, not this one)**

- Funded amount: Prosper keeps `LoanOriginalAmount`, set when the listing closes for 2.6% of loans, while Bondora drops its funded `Amount`. The difference rests on a stated fact (2.6% against up to 39%, and no listed amount in Prosper's file), so it is consistent. Prosper could rebuild the listed amount as `LoanOriginalAmount / PercentFunded` before dropping `PercentFunded`, if its curator wants the two treated alike.
- Selection: prosper's `fit_reason` names "only funded listings are in the data" as a gap. By the USE-8 row (lt set apart from lending_club), that holds only when the actor would want the unfunded listings too. An investor choosing among listings would, so it is consistent there. Bondora under option (b) of decision 1 would carry the same sentence.

</details>

<details><summary>Advocate</summary>

**Opening brief**

**Advocate opening brief: bondora_p2p_loan_default (2026-11-30)**

Position: ship, with note fixes and the cheap cleaning fixes. No validity rule (P1-P5) fails on the evidence of the seven reports. The real problems are a citation, three notes that assert instead of measure, and P7 cleaning. One point (`Gender`) is a cross-dataset call for the curator, and either answer is a one-line change. I ran no new checks: every number below comes from the phase-A reports.

**1. The split is right, and the 12-month gap is what meets SPLIT-9 (P4; SPLIT-9 Must, SPLIT-10 Should, SPLIT-14 Must, SPLIT-15)**
- **Evidence (split_auditor):**
  - The tree walk reaches L-ORDER.windows, as declared.
  - The time column is the prediction moment: application start to `LoanDate` has a median of 0 days and a p99 of 8.
  - The newest month is complete: 39.7% of its defaults fall in months 10-12, inside the 29.8-43.3% band of earlier cohorts. Claim 13 holds.
  - All nine windows are at or above the floor (51.7-75.4% train). The smallest test window has 4,279 loans and 531 defaults.
- **The gap is needed:**
  - On a rebuilt borrower key, a test loan defaults at 89-99% when the same borrower's earlier loan defaulted after the test loan was issued, against 3-6% otherwise. That is alfa_battle's strong link.
  - Gap 0 adds +0.04 to +0.09 AUC at equal training size, from labels a refit could not hold.
  - The gap removes the link by construction, and the floor still holds. lending_club and prosper could not do that.
- **Problem, conceded:** `splits_comment` says the link "cannot be measured". SPLIT-9 says "measured, not asserted".
- **Mildest remedy:** a notes-only fix. Replace that sentence with the rebuilt-key table and the gap-0 table, and lead with SPLIT-9 rather than SPLIT-10 (precedent_checker). The split itself stays.

**2. No leak among the 23 features; the score sits below the field's model (P4; LEAK-10 Must, USE-3 Must, TP-11 Must)**
- **No leak found by any of four agents:**
  - Leak probe: all features 0.641, best single 0.595, missing-value indicator ≤0.55, 0 exact copies across the split, probe 13 |z|<3.
  - column_auditor: no leak. `LoanDuration` is the original term on 99.9% of loans; `MonthlyPaymentDay` is not reset by rescheduling.
  - task_gamer: row order, number formats, copies and single features give nothing.
  - blind_reviewer: no leak.
- **TP-11 holds the right way round.** Our features score 0.617-0.660 against 0.636-0.691 for Bondora's own PD on the same windows. The domain practitioner explains the gap as missing private inputs: bureau data for ES/NL and affordability.
- **The task gamer's one exploit is not a flaw of this definition.** It needs rows dated after the test window, so it is a property of how the harness serves data, not of the features or the split.
  - The same exploit would apply to any temporal dataset with repeat entities, such as lending_club.
  - A deployed model never has those rows. The gamer's own fix is to serve only each split's train and test rows.
  - Remedy: a cross-dataset harness item. Nothing changes in this definition.

**3. The use case is real and the label is the actor's own (P3; USE-1, USE-3, USE-5 Must; USE-8)**
- **The label is Bondora's own horizon.** Bondora's PD is defined "within one year horizon", and Go & Grow publishes `has_default_within_12_months`.
  - Our label agrees with Go & Grow on 99.53% of 91,271 loans joined loan by loan (2009-2019).
  - In the test months the monthly default rates differ by at most 0.17 pp (claim 2).
  - The domain practitioner confirms the target is the PD the platform rates on, not a proxy.
- **Leaving out Bondora's assessment (draft issue 1) now rests on a measured fact.** The precedent_checker asked for exactly this fact under its option (a).
  - In 2021-2023, manual, Portfolio Manager and API investor bids funded only 3-8% of the issued amount. Go & Grow funded the rest, and there investors do not pick loans.
  - So the investor actor of prosper_loan_data barely exists in the windows we test. The decision is the platform's scorecard, made before the rating (USE-3).
  - This is the fact that sets Bondora apart from prosper: two platforms, two different actors, both legitimate.
- **Conceded:** the notes cite USE-6 for the drop, but USE-6 argues the other way.
  - Remedy: cite the prediction point (USE-3) and state the investor-bid share as the distinguishing fact (a Should-level consistency record).
  - The cross item for the three P2P datasets (precedent_checker option d) can go ahead without blocking this one.

**4. Worth benchmarking, with the right metric and acceptable provenance (P6; TP-1 to TP-3, MET-1, MET-8; P5; PROV-9)**
- **Size and signal:**
  - 300,246 loans and 9 scorable windows.
  - Moderate, non-trivial signal: RF 0.670, LGBM 0.667, linear 0.655; the model beats the dummy on every window.
  - Room between models; the gamer's untuned LGBM averages 0.662.
  - `no_spread` is not a verdict.
- **Metric:** `roc_auc` is the fallback (claim 17 holds; no source fixes a threshold or costs).
  - It is the scorecard Gini practitioners use.
  - The domain practitioner shows that log loss would mostly score the base-rate drift: a constant at the test rate beats our model in 2 of 3 windows.
- **Train/test default shift (22-28% against 10-15%):** this follows from the split and is the real regime change practitioners face. It is an inherent warning to accept with the split, not a new item.
- **Provenance:** the `meta_license_unknown` warning has the same handling as lending_club and prosper (accepted: no licence stated, uploader's CC0). Year 2024 is the pinned export (PROV-9).

**5. `AppliedAmount` stays, with a note (P3/P4; USE-6 Must, LEAK-10 Must; mildest remedy: keep with a documented note)**
- **Concerns raised:**
  - claim_auditor (claim 7): in the test era the field is the contract amount including Bondora's fee.
  - column_auditor (problem 3): three exact amounts occur only with ratings B-D.
- **Measured effect is small:**
  - The fee part alone scores AUC 0.505-0.541; the raw field 0.499-0.540 in three windows.
  - The column's single AUC is 0.562.
  - The rating-band pattern predicts the band (0.692), not the label (0.580).
- **It is not a post-outcome value.** The amount is fixed when the application is decided, before the loan is listed and funded. It is a core application field.
- **Remedy (column_auditor option A):**
  - Add a `Potential leak, kept on purpose:` note naming the fee-inclusive amounts and the B-D product amounts.
  - Correct the "39% below applied" note: 0% in every test window; the 39% is 2009.
  - Dropping the field (option C) is the stronger remedy, and nothing measured calls for it.

**6. The cleaning gaps are P7: fix the cheap ones now (CLEAN-10, CLEAN-12, CLEAN-21 Should; Tension "a real task against imperfect cleaning")**
- **Decode the codes (CLEAN-12):**
  - The column_auditor recovered Bondora's own code tables from the Wayback Machine (2019 and 2024 Public Reports pages).
  - Decode `Gender`, `Education`, `HomeOwnershipType`, `LanguageCode` and RL1-5; undocumented codes stay as codes.
  - The definition's "no first-party copy found" sentence goes.
- **Convert kroon to euro (CLEAN-21):**
  - Divide `IncomeTotal` and `LiabilitiesTotal` by 15.6466 for loans issued before 2011-01-01.
  - This touches 1,822 rows, all on training sides. The blind reviewer found the same problem independently.
  - Set the 2009 liability zeros to missing (CLEAN-10).
- **Merge changed scales (CLEAN-21):** merge `EmploymentDurationCurrentEmployer` UpTo2-5Years into one level and Education Primary+Basic into one level. Both merges are lossless for the test era. For `HomeOwnershipType`, a note only.
- **Correct the wording of the refuted claims:**
  - Education -1 is 2-3% a year of kept loans (claim 8).
  - Duplicates are two pairs, not one (claim 9).
  - The minimum is 531 defaults per window, not 612 (claim 12).
  - The label check for the test era is monthly, not per loan (claim 2a).
- **Why none of this blocks shipping:** each fix is a definition edit, mostly on training rows. P7 problems are fixed when cheap and otherwise noted; they never exclude a real task.

**7. `Gender` does not block the dataset; it is the curator's call across the credit family (P3; USE-6 against the Tensions row on rating factors; CLEAN-10)**
- **Steelman of the build:**
  - The Tensions row applies the jurisdiction test to insurance pricing.
  - For credit it says "keep it, not reviewed yet". The builder followed the only written text.
- **Conceded:**
  - The phrase "the insurance rule on sex does not apply" carries no distinguishing fact.
  - Bondora is the first EU credit case. CCD2 Art. 6 applies from 20 Nov 2026, and the domain practitioner and the precedent_checker both read it as barring sex.
  - The archived codebook says code 2 = "Undefined", which is a code for unknown.
- **Cost either way is negligible:** dropping the column costs −0.003 to −0.004 AUC (domain_practitioner).
- **Remedy:**
  - The cross-dataset item proposed by the domain practitioner and the precedent_checker: the jurisdiction test for credit, covering bondora, home_credit, credit_card_clients_default and credit_g.
  - Until it is decided: either drop `Gender` here (option B), or keep it decoded with code 2 set to missing (CLEAN-10).
  - Both are one-line changes. This is a weighing call under a Tensions row that only the curator can amend, not a validity failure of this dataset.

**Judgment record (advocate's reading)**
Verdict: ship after changes.
Validity: USE-1/3/5 hold (direct fit; the cited USE-6 becomes USE-3, with the investor-bid fact); LEAK-10 holds (no leak; `AppliedAmount` kept with a note); SPLIT-9 met by the gap (the notes now give the measured numbers); SPLIT-14 and SPLIT-15 hold; PROV-9 holds; licence warning accepted as for lending_club and prosper.
Value: TP-2, a moderate real signal; TP-11 holds (below Bondora's PD); MET fallback `roc_auc`.
Quality: CLEAN-12 and CLEAN-21 fixes applied (decode, EEK, scale merges); wording corrections.
For the curator: `Gender` in EU credit (cross item); the harness serving rows after the test window (cross item).

**Rebuttal**

**Advocate rebuttal: bondora_p2p_loan_default (2026-11-30)**

The critic and I agree on the verdict (ship after changes) and on most of the remedies. I concede five points in full and two in part. On those two, I dispute only how the fix is done, not whether the problem is real. No new fact came up, so I add no new point.

**1. `Gender`: conceded in substance; disputed only on who decides**
- **Conceded:**
  - The keep in the definition names no fact that sets Bondora apart.
  - Code 2 is Bondora's own "Undefined" code (archived field table), and in the test era it marks 93-95% of Spanish loans.
  - Dropping `Gender` costs at most −0.004 AUC.
  - I accept the critic's remedy (drop here, plus a cross item on sex in credit) as the recommendation.
- **Disputed (who decides):** the critic calls this a validity point the definition must answer. The Tensions row as written today says credit "keep it, not reviewed yet". Applying the jurisdiction test to credit amends that row, and an amendment belongs to the curator (principles.md, exceptions and amendments).
- **What follows:**
  - Present it as an issue with the drop recommended, not as a fix applied without a decision.
  - If the curator keeps the column, set code 2 to missing (CLEAN-10). We agree on that fallback.

**2. `AppliedAmount`: the note conceded; the fee-stripping repair disputed**
- **Agreed:**
  - The facts: a fee-inclusive amount, the B-D product amounts, and 0.692 AUC for the rating band against 0.505-0.541 for the label.
  - LEAK-10 is graded by size here, so this is a note-level case.
  - The 39% comment must be corrected.
- **Disputed: stripping the fee as a "repair".** The source does not hold a base amount; we would have to infer one.
  - The fee rate is not fixed. It runs about 3.65-3.75% or 6.2-6.3% and varies with the rating mix (claim audit 7). Recovering the base therefore means guessing Bondora's pricing tier for each loan.
  - From 2016 only 1-21% of amounts are multiples of 50 (1% in 2023), so the "round base" assumption fails on most loans.
  - The repair ladder puts repair from the origin first. A rule we invent ourselves ranks below the source's own field (Tension "a better version against our own fix"; P5 over P7), and the minimal-preprocessing stance points the same way.
  - The gain is also small: the fee part carries at most 0.54 AUC.
- **What follows:** keep the column as published, with the `Potential leak, kept on purpose:` note the critic words (product amounts, the 0.692 rating link, the small label signal). If the curator wants the base amount anyway, the derived base should go in as an additional column, without replacing `AppliedAmount`.

**3. Repeat-borrower link: conceded**
- The fix is notes only: the rebuilt-key table, the gap-0 cost of +0.04 to +0.09 AUC, and SPLIT-9 leading the gap reason. My brief point 1 asks for the same.
- I agree the mediator should confirm that the harness serves a model only its split's rows. If it does not, this becomes a cross item for every temporal dataset with repeat entities, not a change to this definition.

**4. USE-6 citation and the bid-share fact: conceded**
- Cite USE-3, and write the 3-8% investor-bid share into the notes and into `fit_reason`. Keep the drop.
- The cross item for the three P2P datasets goes to the curator. This matches my brief point 3.

**5. Kroon amounts and the 2009 zeros: conceded**
- Divide both amounts by 15.6466 for loans issued before 2011-01-01, and set the 2009 liability zeros to missing (CLEAN-21, CLEAN-10).

**6. Decode the codes and merge the scales: conceded**
- Decode the four code columns with a `CODE_LABELS` map that cites the archived page (CLEAN-12).
- Merge UpTo2-5Years into one level and Basic with Primary into one level (CLEAN-21).
- `HomeOwnershipType` gets a note only.

**7. Refuted notes and the input gap in `fit_reason`: conceded**
- Correct the four statements: the Education share, two duplicate pairs, the 39% figure, and the label check being monthly only for 2020-2023. Add the 531 minimum (not 612) wherever the review quotes it.
- Naming the input gap in `fit_reason` is right under USE-8, and the fit stays `direct`:
  - no bureau field for ES/NL loans in the test era;
  - affordability reduced to two totals;
  - Bondora's PD scores above our features.

**Net position**
Ship after changes. Apply now, as definition and notes edits that need no decision:
- notes: points 3 and 4;
- cleaning: points 5 and 6;
- notes and `fit_reason`: point 7;
- the `AppliedAmount` note and the 39% correction from point 2.

Leave for the curator:
- `Gender`: drop recommended; if kept, code 2 to missing;
- the P2P assessment cross item;
- the harness question: does it serve rows dated after the test window?

</details>

<details><summary>Critic</summary>

**Opening brief**

**Critic, opening brief: bondora_p2p_loan_default (2026-11-30)**

**Position: ship after changes.** No point here asks for exclusion. The task is real, the split holds up (the split
auditor and the task gamer found no leak inside the shipped features and split), and the label checks out. Points 1-3
are validity points the definition has to answer. Points 4-7 are notes and cheap repairs. I ran no new experiment;
every number below comes from a phase-A report.

**1. `Gender` in an EU lender's credit decision, and code 2 means "Undefined" (validity)**

- **Problem:** the use case is a lender in Estonia, Finland, Spain and the Netherlands scoring an application today.
  The definition keeps `Gender` and cites home_credit_default_risk and credit_card_clients_default. Both are outside
  the EU, and the Tensions row on rating factors marks both "not reviewed yet". That row's jurisdiction test (today's
  law of the data's country) drops sex in every EU insurance task (bemtpl97, frempl, pricing_game_2017,
  spanish_homeowners). Bondora is the first EU credit case.
- **Effect on the task:** in the test era the column is not a sex at all. Code 2 covers 4,204 of 4,486 Spanish loans
  and 0 loans elsewhere, which is 93-95% of Spanish loans in 2021-2023 (domain practitioner; claim audit 10). Bondora's
  own field table, recovered from the Wayback Machine by the column auditor, reads "0 Male 1 Woman 2 Undefined". So the
  column is a second Spain flag plus sex.
- **Evidence:** dropping `Gender` costs ROC AUC -0.004, -0.003 and -0.004 in three windows (domain practitioner).
  CCD2 (Directive (EU) 2023/2225) Art. 6 bars discrimination on Charter Art. 21 grounds in granting credit from
  20 Nov 2026 (domain practitioner, read via a EUR-Lex reproduction). The precedent checker grades the keep as "departs
  without a stated reason".
- **Rule:** Tensions row "A rating factor known at the prediction point against a factor the actor may no longer use"
  (USE-1, USE-6; Must-level inputs, applied by the curator); CLEAN-10 (Should) for code 2; consistent judgement
  (principles.md).
- **Remedy:** drop `Gender` here and open a cross item on sex in credit (home_credit_default_risk,
  credit_card_clients_default, credit_g, this one). If the curator keeps it, the minimum is code 2 to missing under
  CLEAN-10, as the definition already does for `Education` -1.

**2. `AppliedAmount` carries Bondora's pricing, against the task's own prediction point (validity, small)**

- **Problem:** the task predicts "before the platform sets its own rating and interest rate", and on that ground it
  drops Rating, PD and Interest. But in the test era `AppliedAmount` is not the requested amount. From 2019 it equals
  the funded `Amount` on every loan (100% in every test window). Its top values (4150, 4146, 518, 531, 2126) are round
  amounts plus a 3.6-6.3% contract fee whose rate varies with the rating mix (claim audit 7, refuted as worded). Three
  exact amounts (4,150, 518, 3,632; 36,569 loans, 48% of Finnish loans) occur only with ratings B-D.
  `AppliedAmount` + `LoanDuration` predict "rating in B-D" at AUC 0.692 (column auditor, problem 3).
- **Effect on the task:** part of Bondora's assessment comes back in through a kept column. The measured signal is
  small: the fee part alone scores AUC 0.505-0.541 against the label, raw `AppliedAmount` 0.499-0.540. The change of
  definition (round amounts become fee-inclusive amounts in 2015-2016) is also the largest drift in every window
  (PSI 1.36-2.25).
- **Rule:** USE-3 (Must, prediction point); LEAK-10 (Must when strong; the strength is graded by size). By the size
  measured, this is a note-level case, not a drop.
- **Remedy:** repair first: strip the fee where the base amount can be recovered (round base plus the fee). Otherwise
  keep it with a `Potential leak, kept on purpose:` note that names the product amounts, the rating link (0.692) and
  the small label signal. Also correct the dataset.py comment and the notes: "below the applied amount for up to 39%
  of a year's loans" is true of 2009 only, and 0.0% in every test year.

**3. The repeat-borrower link is asserted "not measurable", yet it is measured and strong (SPLIT-9)**

- **Problem:** `splits_comment` says the SPLIT-9 shortcut is one "the release cannot measure (it has no borrower id)",
  and the builder reports "cannot verify". The split auditor rebuilt a key (previous-loan count +1, previous amount
  + funded amount, country, gender, age +0 to 3). Test loans whose predecessor defaulted after the test loan's issue
  default at 89-99%, against 3-6% after a predecessor without default. 877-1,229 test loans per window have their
  predecessor inside the 12-month gap zone. The gap removes this by construction, so the split stands.
- **Effect on the task:** none on the shipped split. But the note understates why the gap is needed. The task gamer
  shows the same link leaks from the other side: with rows dated after the test window in `data.parquet`, linking a
  loan to the borrower's next loan adds +0.03 to +0.06 AUC on the three oldest windows (0 on the newest). That holds
  only if the harness exposes those rows.
- **Rule:** SPLIT-9 (Must: "the link to the row's own entity is measured, not asserted"); SPLIT-10 for the gap.
- **Remedy:** notes only. Replace the "cannot measure" sentence with the rebuilt-key table and the gap-0 cost (+0.04
  to +0.09 AUC at equal size, split auditor). Lead with SPLIT-9 rather than the fixed horizon, as the precedent checker
  asks, since a fixed horizon alone allows gap 0 under SPLIT-10 (lt_vehicle, prosper). Have the mediator confirm that
  the harness gives a model only its split's rows. If it does not, this is a cross item for every temporal dataset
  with recurring entities, not a fix for this definition.

**4. The assessment drop cites USE-6 the wrong way round and lacks its distinguishing fact (consistency)**

- **Problem:** the notes say the Bondora assessment is dropped "(USE-6, as lending_club ...)". USE-6 (Must) says a
  number the company computed before the outcome is a legitimate input. prosper_loan_data, built the same day, keeps
  Prosper's rating, loss estimate and rate under USE-6 with an investor actor. The lending_club precedent is a v1 code
  comment, not a curator decision (precedent checker).
- **Effect on the task:** the drop is defensible. The domain practitioner measured that manual, Portfolio Manager and
  API investor bids funded only 3-8% of the issued amount in 2021-2023, against 100% in 2014-2017. So in the test era
  the platform's scorecard is the decision, not an investor's choice. But the definition does not say this, so the
  curator sees two P2P siblings decided in opposite ways with no stated reason.
- **Rule:** USE-3 (Must, prediction point) is the right citation; consistent judgement (principles.md: a departure
  names the fact that sets the case apart).
- **Remedy:** cite USE-3, not USE-6, and write the bid-share fact into the notes and `fit_reason`. Keep the drop.
  Leave the P2P cross item (lending_club, prosper, bondora) to the curator.

**5. Two units in `IncomeTotal` and `LiabilitiesTotal`, and 2009 liabilities not recorded (quality, cheap repair)**

- **Evidence:** the 1,822 Estonian loans before 2011-01-01 carry incomes and liabilities in kroon. The monthly median
  income is 10,100-12,200 in Jun-Dec 2010 against 720-865 from Jan 2011, a 15.6x step at the euro changeover. The
  amounts of the same loans are already in EUR (319.56 = 5,000 EEK). The column auditor and the blind reviewer found
  this independently. `ExistingLiabilities` and `LiabilitiesTotal` are 0 on every 2009 loan.
- **Effect:** training rows only, so the score barely moves, but the column holds two units.
- **Rule:** CLEAN-21 (Should: one unit per column); CLEAN-10 (Should) for the 2009 zeros.
- **Remedy:** divide both by 15.6466 for `LoanDate` < 2011-01-01, and set the 2009 liabilities to missing. One
  comment line each.

**6. The codebook exists: decode the codes and merge the changed scales (quality)**

- **Evidence:** the definition says the code tables are offline and leaves `Gender`, `Education`,
  `HomeOwnershipType` and `LanguageCode` as integers (CLEAN-12 departure). The column auditor recovered Bondora's
  Public Reports field table (Wayback, 2019-12-22 and 2024-03-02) with words for all four, and for the Asiakastieto
  RL grades. Scales changed inside the history:
  - `Education`: code 2 Basic vanishes while 1 Primary rises.
  - `EmploymentDurationCurrentEmployer`: UpTo2/3/4Years stop and UpTo5Years jumps from 927 to 14,740 loans a year.
  - `HomeOwnershipType`: 4, 6, 7 and 9 are retired and 10 Other starts in 2017.

  The test windows see only the new scales. The training sides hold levels whose meaning has since changed.
- **Rule:** CLEAN-12 (Should; the curator's rule of 2026-11-01: a code with a codebook is decoded); CLEAN-21 (Should)
  for the scales.
- **Remedy:** decode with a `CODE_LABELS` map and cite the archived page; undocumented `LanguageCode` values stay codes.
  Merge UpTo2-5Years into one "1-5 years" level and Basic with Primary. `HomeOwnershipType` gets a note only, since the
  docs give no mapping.

**7. Notes the data refute, and a `fit_reason` that hides the input gap (quality, notes)**

- Wrong facts in `curation_comments` (claim audit):
  - `Education` -1 is 2-3% of the kept loans a year, not "3% to 12%".
  - The duplicates are two pairs, not one.
  - The 39% funded-amount figure is 2009 only (point 2).
  - The per-loan label check (99.53% on 91,271 loans) covers only 2009-2019. The test months rest on the monthly
    rates alone (≤0.17 pp).
- `fit_reason` calls the features "the application as Bondora recorded it". In the test era the Spanish and Dutch
  loans have no bureau field at all, since both Spanish scores stopped in 2018-2019. Affordability is reduced to two
  totals. The public file holds a thin subset of the scorecard's inputs, and Bondora's PD beats our features in every
  tested window (0.636/0.691/0.674 against 0.617/0.660/0.642) (domain practitioner).
- **Rule:** EV-6 and EV-7 (claims backed by tests); USE-1 (the fit names its gaps).
- **Remedy:** correct the four statements and name the input gap in `fit_reason`; the fit stays `direct`.

**What I do not contest**

- The leaf, the 12-month gap, the nine monthly windows, the 50% floor and the expanding history (split auditor).
- The label and its cut at 2023-05-01.
- The post-issue drops, the stopped-field drops, the metric `roc_auc`, and the licence warning, which is accepted as
  for lending_club and prosper.
- The train/test default-rate shift: it follows from the chosen split and is accepted with it.

**Rebuttal**

**Critic, rebuttal: bondora_p2p_loan_default (2026-11-30)**

We agree on the verdict: ship after changes. The two briefs differ on two remedies (`Gender`, `AppliedAmount`) and one
omission (`fit_reason`). I add no new points and ran no new checks.

**Conceded**

- **Advocate 1 (split).** Conceded in full. It matches my point 3: the split stands, and the fix is to the notes only
  (the rebuilt-key table, the gap-0 table, SPLIT-9 named first).
- **Advocate 2 (no leak; TP-11; the harness exploit).** Conceded. I accept that the task gamer's exploit needs rows
  dated after the test window and so belongs to how the harness serves data. It goes to a cross-dataset harness item
  (lending_club and other temporal datasets with repeat entities), and this definition does not change for it. My
  point 3 already said the same.
- **Advocate 3 (use case, label, assessment drop).** Conceded. The 3-8% investor-bid share is the fact that sets
  Bondora apart from prosper_loan_data. The citation moves from USE-6 to USE-3, and the drop stays (my point 4).
- **Advocate 4 (value, metric, provenance, train/test shift).** Conceded. None of it was in my brief.
- **Advocate 6 (cleaning).** Conceded. It is the same list as my points 5 and 6, plus claim 12 (531, not 612) on the
  wording list, which I accept.

**Disputed**

**`Gender` (advocate 7; my point 1): a default is needed, not two equal options**

- **Where we agree:** the cross item on sex in credit is the curator's to settle, and either change is one line.
- **Dispute 1: code 2 is a separate question.** The advocate offers "drop" or "keep with code 2 missing" as equal
  interim options. Code 2 to missing does not wait on the cross item. The archived codebook says "2 Undefined", and
  CLEAN-10 (Should) sets a code that only means unknown to missing. The definition already does this for `Education`
  -1. This change applies whatever the curator decides on sex.
- **Dispute 2: the interim default should be drop.** The facts all point one way:
  - Bondora lends in the EU, and CCD2 Art. 6 applies from 20 Nov 2026.
  - The Tensions row has removed sex from every EU pricing task where today's law bars it (bemtpl97, frempl,
    pricing_game_2017, spanish_homeowners).
  - The precedent the builder cites is non-EU and marked "not reviewed yet".
  - Dropping costs -0.003 to -0.004 AUC.
- Keeping the column would be the departure. Under "Should is the default" (principles.md, Strengths), a departure
  needs the fact that sets the case apart, and the advocate concedes that none was stated.
- **Ask:** drop `Gender` until the cross item is decided. If the curator keeps it, set code 2 to missing in any case.

**`AppliedAmount` (advocate 5; my point 2): repair comes before a note**

- **The advocate argues against a claim I did not make.** "It is not a post-outcome value" is true. My point was the
  prediction point (USE-3): the task is defined as before Bondora's rating and pricing, and in the test era the field
  holds Bondora's fee, whose rate varies with the rating mix. A value fixed before listing can still come after the
  rating.
- **On the size, I agree:** fee part AUC 0.505-0.541 and single-column AUC 0.562 do not call for a drop. I do not ask
  for option C.
- **The remedy ladder** (principles.md, How to decide, step 5) puts "repair from the origin" before "keep with a
  note". The claim audit shows the fee-inclusive values decompose into a round base plus a 3.6-3.75% or 6.2-6.3% fee
  (4150 = 4000 + 3.75%, 518 = 500 + 3.6%). If that decomposition holds across the test era, keep the base amount.
- **Ask:** attempt the repair. Fall back to the advocate's note (option A) only where the base cannot be recovered
  reliably. The mediator can check this cheaply: the share of 2019+ amounts that are a round base times (1 + one fee
  rate).

**`fit_reason` and the input gap (my point 7; not addressed by the advocate)**

- The advocate's brief does not mention the `fit_reason` wording.
- `fit_reason` presents the features as "the application as Bondora recorded it". In the test era, Spanish and Dutch
  loans have no bureau field, and affordability is reduced to two totals (domain practitioner).
- USE-1 asks that the fit name its gaps. This is a notes fix, and the fit stays `direct`. I keep it on the list of
  changes to make now.

**Net position**

Ship after these changes:

- the notes fixes for SPLIT-9, USE-3 and the refuted claims;
- the CLEAN fixes: decode, kroon to euro, scale merges, 2009 zeros, `Gender` code 2 to missing;
- the `AppliedAmount` fee repair, or a note where the repair fails;
- naming the input gap in `fit_reason`;
- `Gender` dropped until the credit cross item is decided.

Two cross items go to the curator: sex in credit, and the harness serving rows after the test window.

</details>

<details><summary>Mediator</summary>

**Mediator: bondora_p2p_loan_default (2026-11-30)**

I read principles.md, the builder report, the seven phase-A reports, both briefs and both rebuttals, `dataset.py`, the
record and Bondora's archived field table. I ran the critic's decisive check on `AppliedAmount`, on the raw
file.

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL holds; USE-1, USE-3, USE-5 hold (direct fit; the input gap gets named in fit_reason); the assessment drop
  rests on USE-3 (prediction point before the rating), not USE-6, with the measured fact that investors chose 3-8% of
  the funding in 2021-2023; LEAK-10 holds: AppliedAmount kept as published with a note (the repair the critic asked for
  is not a repair from the origin, and it would not remove the rating link; measured below); LEAK-9 triggered (later
  loan of the same borrower in rows after a test window), known, covered by the protocol; the definition adds its
  protocol note; SPLIT-9 met by the 12-month gap (the notes give the measured link, not "cannot measure"); SPLIT-10,
  SPLIT-14, SPLIT-15 hold; PROV-9 holds; meta_license_unknown accepted as for lending_club and prosper_loan_data.
Value: TP-2, a moderate real signal (RF 0.670, LGBM 0.667, linear 0.655); TP-11 holds (below Bondora's own PD, 0.617-0.660
  against 0.636-0.691); metric roc_auc (fallback).
Quality: CLEAN-12 departure removed (codebook recovered: decode); CLEAN-21 fixes (kroon to euro, two merged scales);
  CLEAN-10 fixes (Gender 2 and -9, 2009 liabilities, RL0); notes corrected.
Weighed: size +, source + (Bondora's own export, through a third-party copy), gap + (EU consumer credit), drift - (a
  2014-2019 book at 22-28% default trains for a 2021-2023 book at 10-15%).
For the curator: issue 1, Gender in an EU credit task (an amendment of the rating-factor Tension for credit; drop
  recommended); issue 2, sign the assessment drop against prosper_loan_data (cross item on platform scores); issue 3,
  sign the monthly horizon (SPLIT-12); issue 4, accept meta_license_unknown.
```

**The decisive check: can `AppliedAmount` be split into a round base and one fee?**

Loans issued before 2023-05-01, `AppliedAmount` against `Amount`, `Country`, `Rating` (raw file).

| Year | Multiple of 50 | Multiple of 100 | Integer |
|---|---|---|---|
| 2011-2014 | 92.7-99.6% | 81-98.5% | 100% |
| 2015 | 77.7% | 76.2% | 100% |
| 2016-2022 | 6.5-21.4% | 0-2.2% | 97-100% |
| 2023 | 0.5% | 0% | 100% |

What the fee is (top amounts per year and country):

| Period | Country | Fee rate (base a multiple of 50) | Examples |
|---|---|---|---|
| to 2014 | all | none | 500, 1000, 3000 |
| 2015 | all | transition: mostly none, some 6% | 530 = 500 + 6% |
| 2016-2018 | EE, ES, FI | 6.0-6.3% | 530, 1060, 2125, 3185, 4250, 10630 |
| 2019 | FI | 6.25% and 3.6-3.75% side by side | 4250, 4150, 518 |
| 2019-2023 | EE, ES | 6.0-6.32% | 531, 1063, 2126, 3189, 3721, 6911 |
| 2019-2023 | FI | 3.6-3.77% (3.75% in 2021-2022, 3.60-3.65% in 2023) | 4150, 4146, 518, 1037, 3632, 3627 |
| 2017-2023 | NL (and some FI 2017-2019) | 1% | 1010, 2020, 3535, 4040, 7070 |

Small amounts take the fee rounded down (106 = 100 + 6, 212, 318, 103, 207, 414, 621).

Can the base be recovered for each loan?

- **Test windows, with a country rule** (FI 3.54-3.81%, EE and ES 6.14-6.36%, NL either band, base a multiple of 50,
  every loan carrying a fee): one base for 92.8-95.8% of the loans per window, none for 4.2-7.0%, several for 0-2.3%.
  By country: ES 100%, FI 96.2%, EE 91.5%, NL 23.4% (NL's 1% fee was outside the bands tried).
- **Over the training history it is not deterministic without a rate table by country and period that we would infer
  ourselves.** FI moved from 6.25% to about 3.7% during 2019, and 2015 mixes loans with and without a fee. With the
  country rule plus a no-fee reading, one base is found for 74.6-82.2% of loans a year in 2015-2019 and 77% in
  2021-2022. Any multiple of 50 such as 4150 reads as either "4150, no fee" or "4000 + 3.75%". A wrong band picks a
  wrong base without any error: FI 2018's 4250 (4000 + 6.25%) reads as 4100 + 3.66% under the test-era FI band.
- **The fee is a tariff by country and period, not per-loan pricing.** Within FI from June 2021, the implied exact
  rate scores ROC AUC 0.493 against the label and 0.556 against "rating C to HR". The rating mix differs between
  amounts because the countries differ. FI is 96% B-D whatever the rate.
- **A repair would not remove the rating link the critic named.** The B-D-only amounts (4,150, 518, 3,632) are FI
  products with bases 4,000, 500 and 3,500. The link sits in the base, which a repair keeps.

**Settled:** keep `AppliedAmount` as published, with a note.

- The first rung of the remedy ladder is a repair *from the origin*. The origin holds no base amount, so a stripped
  amount would be our own reconstruction from an inferred tariff (Tension "a better version against our own fix",
  P5 over P7).
- Its only gain is quality: one definition across 2009-2023. The leak part is not touched by a repair. The critic
  rests on USE-3 and the advocate on LEAK-10 graded by size. The measured sizes (fee part 0.505-0.541; implied rate
  0.493 within FI) put it at note level under either rule.
- A derived base column next to the published one is not recommended. It is the same invented rate table.

**Changes to make now (no decision needed)**

**Cleaning in `_clean`**

1. **Decode the coded categoricals from Bondora's field table (CLEAN-12).** Source: Bondora Public Reports field
   table, Wayback snapshots 2019-12-22 and 2024-03-02. Cite them in the Dtypes bullet and drop "no first-party copy
   was found".
   - `Gender`: `{0: "Male", 1: "Woman"}`. Code 2 "Undefined" and code -9 (45 loans, 2010-2012, undocumented) become
     missing (CLEAN-10). This applies only if the curator keeps the column (issue 1).
   - `Education`: `{1: "Primary education", 2: "Basic education", 3: "Vocational education", 4: "Secondary
     education", 5: "Higher education"}`, then merge 1 and 2 into one level, "Primary or basic education"
     (CLEAN-21). Basic fades out (925 loans in 2015, 4 in 2021, 0 from 2022) as Primary rises. -1 and 0 stay
     missing. The column stays unordered, with a note that vocational and secondary have no order.
   - `HomeOwnershipType`: `{0: "Homeless", 1: "Owner", 2: "Living with parents", 3: "Tenant, pre-furnished property",
     4: "Tenant, unfurnished property", 5: "Council house", 6: "Joint tenant", 7: "Joint ownership", 8: "Mortgage",
     9: "Owner with encumbrance", 10: "Other"}`. -1 stays missing.
     - Note only: 4, 6, 7 and 9 are near zero from 2020, and 10 starts in 2017. No source mapping exists to merge them.
     - Code 0 stays, since it is a documented level. Its 73 Estonian loans of 2022-2023 (9.6% default) get one note
       line.
   - `LanguageCode`: `{1: "Estonian", 2: "English", 3: "Russian", 4: "Finnish", 5: "German", 6: "Spanish", 9:
     "Slovakian"}`. The undocumented codes 7, 8, 10, 13, 15, 19, 21 and 22 stay as codes. Note that 19 is 670 NL
     loans of 2022-2023, probably Dutch, but undocumented.
   - `CreditScoreFiAsiakasTietoRiskGrade`: `{"RL1": "Very low risk", "RL2": "Low risk", "RL3": "Average risk", "RL4":
     "Big risk", "RL5": "Huge risk"}`. RL0 (1 loan, off the scale) becomes missing. The digits 1-8 (from 2017-06-15,
     undocumented) stay as codes in one unordered column, with a note on the two scales.
2. **Merge the changed employment scale (CLEAN-21).** In `EmploymentDurationCurrentEmployer`, merge `UpTo2Years`,
   `UpTo3Years`, `UpTo4Years` and `UpTo5Years` into one level, "1 to 5 years".
   - Why: the 2-4-year bands stop in 2019-2020 (0 to 2 loans a year from 2021), and UpTo5Years jumps from 927 (2016)
     to 14,740 (2019).
   - The merge is lossless for the test windows. The column stays unordered, since Retiree, Other and TrialPeriod are
     off the scale.
3. **Kroon to euro (CLEAN-21).** For `LoanDate < 2011-01-01`, divide `IncomeTotal` and `LiabilitiesTotal` by 15.6466,
   the fixed EEK/EUR rate.
   - This touches 1,822 Estonian loans of 2009-2010, all on training sides.
   - Evidence: median income 10,100-12,200 a month in Jun-Dec 2010 against 720-865 from Jan 2011. `AppliedAmount` of
     the same loans is already in euro (319.56 = 5,000 EEK).
4. **2009 liabilities not recorded (CLEAN-10).** Set `ExistingLiabilities` and `LiabilitiesTotal` to missing for
   loans issued in 2009, where every loan is 0. 2010 (52% zero) cannot be separated, so it gets a note only.
5. **`MonthlyPaymentDay` 0 to missing (CLEAN-11).** The blind reviewer found 20 in its 200,000-row sample. Recount on
   the full table when implementing.

**Notes (`curation_comments`, `splits_comment`, `fit_reason`, comments)**

6. **`Amount` comment and its note (EV-6).** Replace "below the applied amount for up to 39% of a year's loans" with:
   below for 39% of 2009's loans, falling to 0% from 2019 (5.4% in 2020), and equal to `AppliedAmount` on every loan
   of every test window.
7. **`AppliedAmount` note (LEAK-10, USE-3).** Add `Potential leak, kept on purpose:` with:
   - The amount is the requested amount to 2014. From 2015-2016 it includes Bondora's contract fee, a tariff by
     country and period: about 6.0-6.3% (EE, ES; FI to 2018), 3.6-3.77% (FI from 2019), 1% (NL).
   - The source holds no base amount, and recovering it needs a rate table we would infer.
   - Within FI the implied rate scores ROC AUC 0.493 for the label and 0.556 for the rating.
   - Three FI amounts (4,150, 518, 3,632; bases 4,000, 500, 3,500; 36,569 loans of 2021-2023) occur only with ratings
     B-D. Amount and term predict "rating B-D" at 0.692, against 0.580 for the label.
   - The definition change is the largest drift in every window (PSI 1.36-2.25).
8. **Assessment drop: cite USE-3, not USE-6 (consistency).** Add the distinguishing fact to the notes and to
   `fit_reason`:
   - In 2021-2023, manual, Portfolio Manager and API bids funded 3-8% of the issued amount (2021 4.8 + 0.1 + 3.1%;
     2022 2.5 + 0.0 + 1.9%; 2023 0.8 + 0.2 + 2.4%), against 100% in 2014-2017.
   - Go & Grow funded the rest without investors picking loans. So the decision in the test era is the platform's
     scorecard before its rating, unlike prosper_loan_data's investor at listing.
9. **`splits_comment`: SPLIT-9 measured, and leading (SPLIT-9, Must: "measured, not asserted").** Replace "the
   shortcut of SPLIT-9 that the release cannot measure (it has no borrower id)" with the rebuilt-key result:
   - The key: next loan has previous count + 1, previous amount + funded amount, the same country and gender, and age
     + 0 to 3.
   - A test loan whose predecessor defaulted after the test loan's issue defaults at 89.3-98.8%, against 2.8-6.3%
     otherwise. 849-1,229 uniquely matched test loans a window have their predecessor in the gap zone.
   - Add the gap-0 table: +0.04 to +0.09 AUC at equal training size, from labels a refit could not hold.
   - Lead with SPLIT-9, then the fixed horizon (SPLIT-10). Also fix the curation note "repeat borrowers cannot be
     keyed".
10. **Protocol note (LEAK-9, an evaluation leak).** This is the task gamer's exploit, worded as
    american_companies_bankruptcy and bank_marketing word theirs:
    - The file holds the loans issued after each inner test window. A test loan's next loan by the same borrower
      (linked on the running previous-loan count and amount) tells that the loan was not in collection.
    - A method reading the whole file gains ROC AUC +0.03 to +0.06 on the three oldest windows and about 0 on the
      newest four.
    - Each test row is predicted from the training rows and its own features only.
11. **`fit_reason` names the input gap (USE-1, USE-8).** The fit stays `direct`, but the reason should say:
    - In the test era Spanish and Dutch loans carry no bureau field (both Spanish scores stopped 2018-2019).
    - Affordability is two totals.
    - Bondora's own PD scores above our features in every window tested.
12. **Refuted wording (EV-6, EV-7).**
    - `Education` -1 is "2-3% of the kept loans a year from 2021 (7% and 12% in full 2023 and 2024)".
    - Duplicates: "two pairs of Spanish loans of 2017, identical features, same label; kept".
    - The per-loan label check (99.53% of 91,271 loans) covers 2009-2019. The test months rest on the monthly rates
      (≤0.17 pp).
    - The `Education` comment in `_clean` ("3-12%") changes the same way.
    - In the review, the smallest window has 531 defaults, not 612.
13. **Dtypes and Gender bullets** follow change 1 and issue 1. Drop "the insurance rule on sex does not apply", which
    carries no distinguishing fact.

**Issues for the curator, ranked**

**1. `Gender` in an EU lender's credit decision (P3; Tension "a rating factor ... against a factor the actor may no longer use", USE-1, USE-6; CLEAN-10)**

- **Problem:**
  - The definition keeps sex in a credit task of an EU lender (EE, FI, ES, NL). The only written jurisdiction test,
    today's law of the data's country, covers insurance pricing.
  - For credit, the row lists home_credit_default_risk and credit_card_clients_default (both non-EU) as "keep it, not
    reviewed yet". That is their status, not a rule for credit, so neither keep nor drop is the written default here.
- **Effect:**
  - In the test era code 2 "Undefined" marks 93-95% of Spanish loans and none elsewhere, so the column is a second
    Spain flag plus sex.
  - Dropping it costs ROC AUC -0.003 to -0.004 (three windows).
- **Critic's best evidence:**
  - CCD2 (Directive (EU) 2023/2225) Art. 6 bars discrimination on Charter Art. 21 grounds, sex among them, in granting
    credit. It applies from 20 November 2026, so it is today's law (read through a EUR-Lex reproduction; to verify).
  - Every EU insurance task already dropped sex under the jurisdiction test (bemtpl97, frempl, pricing_game_2017,
    spanish_homeowners).
- **Advocate's best evidence:**
  - Extending the test to credit amends a Tension row, and that is the curator's to do.
  - The builder followed the only text that names credit.
- **Mediator:** both sides agree on the facts and on code 2 to missing if kept (change 1). The open point is an
  amendment, so it is not mine to settle.
  - Recommendation: (b) drop, with (d) the cross item. The only written test, read for an EU actor today, drops it.
    The cost is ≤0.004, and the column is mostly a country marker.
- **Decision needed:**

  | | Option |
  |---|---|
  | a | keep, decoded, code 2 and -9 missing |
  | b | drop here |
  | c | — |
  | d | cross item "sex in credit": bondora_p2p_loan_default, home_credit_default_risk, home_credit_default_stability_1m, credit_card_clients_default, credit_g (its `personal_status_sex` mixes sex with status) |

**2. Bondora's rating, PD and rate left out, while prosper_loan_data keeps Prosper's (USE-3 against USE-6; consistency)**

- **Problem:**
  - Two P2P siblings built the same day decide opposite ways. The lending_club precedent is a v1 code comment, not a
    curator decision.
- **Effect:**
  - Adding PD, Rating, Interest and VerificationType gains +0.03 to +0.07 AUC per window.
  - The fields are set at issue (ModelVersion rises with the issue date), so keeping them would not leak.
- **Evidence:**
  - Both sides and the domain practitioner agree on the drop. The fact that sets Bondora apart is measured: investors
    chose 3-8% of the funding in the test era, so no investor actor exists there (change 8).
- **Decision needed:**
  - Sign the drop (recommended).
  - Decide whether a cross item on a platform's own score (lending_club, prosper_loan_data, bondora_p2p_loan_default)
    is wanted. Its rule: the score is an input when the actor sees it at the prediction point (USE-6), and out when
    the actor is the platform's scorecard before the rating (USE-3). The share of investor-chosen funding decides
    which actor exists.

**3. Horizon (SPLIT-12 sign-off)**

- **Agreed by all:** one-month windows, a 12-month gap, nine windows every second month from Dec 2021 to Apr 2023.
  Training shares are 51.7-75.4%, and test windows hold 4,279-7,418 loans with ≥531 defaults.
- The split auditor's option B (quarterly, 6 windows) and C (nine consecutive months) are weaker. Recommendation: A.
- **Accept with it:** the train/test default shift (22-28% against 10-15%) and the 33,559 loans in no split. Both
  follow from the split; they are inherent warnings.

**4. `meta_license_unknown` (PROV)**

- Bondora states no licence, the first publication is offline, and the CC0 is the uploader's. This is handled as for
  lending_club and prosper_loan_data. Recommendation: accept.

**Disputed points and how they settle**

| Point | Critic (rule) | Advocate (rule) | Settled by | Outcome |
|---|---|---|---|---|
| `Gender`: default while the cross item is open | drop is the default, since keeping departs without a fact (Should) | equal options, because it is an amendment | the rules: credit has no written default, so it is an amendment | to the curator (issue 1); drop recommended. Code 2 to missing if kept is agreed and applies whatever the decision |
| `AppliedAmount`: strip the fee or keep with a note | repair before note (remedy ladder; USE-3) | keep as published, since the origin has no base (P5 over P7) | the check above | **note.** The fee is a country and period tariff, not per-loan pricing (within FI: 0.493 label, 0.556 rating). A base is unique for 93-96% of test-window loans, but over the history only with a rate table we infer. A repair leaves the B-D link in the base amounts |
| `fit_reason` input gap | name it (USE-1) | conceded in the rebuttal | agreed | change 11 |

**Task gamer's exploit**

| Exploit | Rule | Definition's note | New or known | Measured | Action |
|---|---|---|---|---|---|
| A test loan linked to the same borrower's next loan among rows dated after the test window (previous count + 1, previous amount + this amount, gender, country, language, age) | **LEAK-9** (Should, amended 2026-11-29): an evaluation leak through rows after an inner temporal window; also the SPLIT-9 link seen from the test side | none yet | **known mechanism** (LEAK-9 cases: mortgage, rain_in_australia, bias_correction, american_companies_bankruptcy). New to this dataset only in that the note is missing | +0.03 to +0.06 AUC on the three oldest windows, ~0 on the newest four, a lower bound (loose key) | protocol note in the definition (change 10) |

- **Not a new harness cross item.** `docs/benchmark_integration.md` already says a fold reads only its train side and
  each test row's own features, and that no step may use the rows after an inner window (LEAK-9). The probe across
  every temporal dataset is open work under LEAK-9's Cases row.
- The gamer's "flaw" (the old regime in training) is a drift warning that follows from the split. It is not an
  exploit, so no change.

**Agreed facts**

- **Data.** Kaggle marcobeyer/bondora-p2p-loans holds LoanData.csv: 409,951 × 97, issued 2009-02-28 to 2024-08-22.
  Default fields end 2024-05-23. 300,246 loans are kept (issued before 2023-05-01), 20.6% default overall and 9.8-15.3%
  in the test months.
- **Label.** Default within 12 months of issue, Bondora's own PD horizon. It agrees with Go & Grow per loan for
  99.53% of 91,271 loans (2009-2019) and per month within 0.17 pp in the test months. Late defaults at the release
  end are in band (39.7% in months 10-12).
- **Split.** L-ORDER.windows with nine monthly windows, a 12-month gap and the floor held. The gap removes a strong
  own-borrower link (89-99% against 3-6%) and unmatured labels worth +0.04 to +0.09 AUC.
- **No leak in the 23 features** (four agents): best single 0.595, all features 0.641, 0 exact copies across the
  split.
  - `LoanDuration` is the original term on 99.9% of loans.
  - `MonthlyPaymentDay` is not reset by rescheduling.
  - The `...BeforeLoan` fields are application-time.
- **Signal.** RF 0.670, LGBM 0.667, linear 0.655, beating the dummy on every window. Bondora's PD scores 0.617-0.709
  alone. Log loss would mostly score the base-rate drift. roc_auc is the right metric.
- **Fields.**
  - Bondora's codebook survives on the Wayback Machine.
  - Incomes and liabilities are in kroon before 2011.
  - 2009 liabilities are 0.
  - Education, employment and home-ownership scales changed around 2017-2019.
  - `Gender` 2 means "Undefined", and in the test era it is 93-95% of Spanish loans.
- **Investor-chosen funding** was 3-8% of the issued amount in 2021-2023.
- **Wording errors.**
  - `Education` -1 is 2-3% a year from 2021.
  - The duplicates are two pairs.
  - "39%" is 2009 only.
  - The smallest window has 531 defaults.

**Consistency with precedent**

- **lending_club (assessment, gap, key).**
  - The drop of the platform's grade and rate follows lending_club, and now carries a measured fact (change 8).
  - The gap departs from nothing. lending_club keeps a 12-month gap and filters on a rebuilt `borrower_key`, but
    there the floor forces an exception. Here the floor holds with the gap.
  - A key filter could not replace the gap here: dropping every loose-key match at gap 0 moves AUC by only -0.003 to
    -0.005 against a random drop of equal size.
- **prosper_loan_data (assessment).** It keeps Prosper's rating, loss estimate and rate for an investor actor (USE-6).
  The fact that sets Bondora apart is that investors chose ≤8% of the test-era funding, against whole-loan picking at
  Prosper. Both stand, and issue 2 offers the cross item.
- **prosper_loan_data (gap).**
  - Prosper ships gap 0 under SPLIT-10's fixed-horizon clause, because its 12-month gap leaves 10-32% training. It
    measured +0.026 from gap 0 (review editor's note: that figure mixes training size
    with label maturity; Prosper's equal-size figure is +0.007, 95% CI -0.008 to +0.021).
  - Bondora's +0.04 to +0.09 at equal size, and its own-borrower link, are evidence for prosper's own review if its gap
    is reopened. Prosper's MemberKey filter removes the own-entity shortcut there.
  - This is one dataset's question, so it is not a cross item. Nothing changes here.
- **lt_vehicle_loan_default_prediction** (gap 0 with a fixed horizon, an application of SPLIT-10). It is set apart
  by fact: here the own-entity link is strong (alfa_battle_2_0_task_2's pattern), not weak.
- **Sex.**
  - The EU insurance tasks (bemtpl97, frempl, pricing_game_2017, spanish_homeowners) drop it under today's law.
  - australian_vehicle_insurance keeps it where the law allows.
  - The non-EU credit tasks keep it and are "not reviewed yet".
  - Bondora is the first EU credit case. Keeping it would depart from the only stated test without a fact, so issue 1
    goes to the curator, with the cross item recommended.
- **Licence, metric, stopped fields, issued-loans-only rows.** Consistent with lending_club and prosper_loan_data.
  This is the "granted loans only is a valid task" stance; no `Selection Bias`.

</details>
