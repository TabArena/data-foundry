---
unique_name: cobranded_credit_card_default
name: Co-branded credit card defaults
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Anonymized
tags:
- AI-Filled (Verify)
- 'Target: Fixed Delay'
- Database Snapshot
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Entities: Recur'
- Non-IID (Grouped)
original_source: Other
year: '2018'
collection_period: Unknown
domain: finance
required_split:
- Grouped (NON-IID)
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/thedevastator/predicting-co-branded-credit-card-defaults-in-re
v2_path: datasets/_dev/tabarena-v0pt2/cobranded_credit_card_default/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset and a look at the public files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 2: default within 12 months of a co-branded card application, from application and bureau attributes at application time; the training file of American Express's 2018 campus competition "Analyze This", with a documented dictionary but no statement of where the rows come from.
- Source: American Express, "Analyze This 2018", a data science competition for students of Indian institutes (participants' repositories: github.com/ekagra-ranjan/Analyze-This-18, github.com/Pranjalab/Pran_Amex, github.com/prakharpartha/AmEx--Analyse-This-2018; the official page was not found). The Kaggle upload (thedevastator, 2022-12-14, credited to data.world/amitkishore) re-hosts the competition's `Training_dataset_Original.csv` and `Data_Dictionary.csv`; the Kaggle page's own column descriptions (age, gender, card use in the past 6-60 months) are wrong, the dictionary file is the competition's. As published: 80,000 applications x 49 columns (`application_key`, `mvar1`-`mvar47`, `default_ind`), default rate 24.6% (checked on the file, 2026-11-30), matching the 80,000 rows, 47 variables and 24.6% of Baesens et al. 2026, Table 2 (PD1). The competition also had a leaderboard and an evaluation file without labels. Dictionary: a credit-worthiness score (`mvar1`, 1,493-1,950), an enquiry score, default severities, credit limits, utilisations, tenures, missed payments, annual income, a financial stress index, `mvar47` the product applied for (C charge, L lending card; default 32.0% against 11.1%). Missing values are coded as the strings `missing` and `na`.
- Use case: the issuing bank underwrites each applicant at application (T0) and decides which applications to process; the target is set at T12: "if a customer has missed cumulative of 3 payments across all open trades, his default indicator is 1 else 0 ... predict if an applicant will go default in next 12 months from the time of application submission" (competition text, as quoted in the participants' READMEs). The story is fictional (a store "Tabz" of "Ivyleague University" and a bank "Banco"); fit approximate until the origin of the rows is known. Collection: no date per row; `application_key` runs contiguously 230032-310031, and the default rate moves from 21.8% in its first tenth to 27.8% in its last, so the key may be an order of arrival (not checked against anything dated); target after a fixed 12 months; one application per resident ("A resident of the city can submit only a single application form"); type `Database Snapshot`.
- Split: leaf L-ORDER.windows (Temporal, windows on the time key) if `application_key` turns out to be issued in sequence (DB.meets: new applications that arrive one by one; ORDER.order on an order rebuilt from the key), else the Forced step (FORCED.test on the key's tenths, then a person's call); open: whether the key orders applications in time, and how the leaderboard and evaluation files' keys sit against the training range.
- Siblings and duplicates: no record of this competition (searched the records for "Analyze This", American Express, Amex, cobrand); `amex_iid` and `amex_non_iid` are the 2022 Kaggle AmEx default prediction (monthly statement profiles), another source and task. Other application-time default tasks: `credit_g`, `home_credit_default_risk`, `give_me_some_credit`, `lt_vehicle_loan_default_prediction`. External collections: Baesens et al. 2026 (arXiv 2605.18147), PD1 "Cobranded".
- Better data: none found for default at a card application (data scout, 2026-11-30: Kaggle, data.world, the competition's likely publisher, repositories by target). `amex_iid` and `amex_non_iid` (American Express, 2022, about 459k customers) are default on monthly statements of existing cardholders, another prediction point; `pakdd_private_label_credit` (retail private-label card at application, about 50k, Brazil) is the same use case but smaller.
- Papers and pages: Baesens et al. 2026, Table 2 (PD1, Kaggle link) and Appendix C.4 (TabPFN-3 against CatBoost, +0.2% relative AUC on this set); the participants' repositories above.
- Metric: the competition scored a processing order with a fixed cost: of a $50,000 budget, $5 for an applicant predicted not to default who does not default after 12 months and $10 "in every other case" (competition text as quoted in Pran_Amex's README), plus a 0/1 prediction per application; a deliberate leaderboard choice with fixed costs (MET-4, MET-6), set by a company competition, but stated only second-hand and tied to the order of processing; to check at /add-dataset whether it can be scored per fold, else the fallback `roc_auc` (Baesens et al. report AUC as their one primary metric). Inputs: none beyond the predictions.
- Risks for /add-dataset: the origin of the rows is unstated (real AmEx data, masked or perturbed, or generated for the campus case): run the PROV-3 tests; one mark seen: annual income (`mvar14`) has only 1,566 distinct values in 80,000 rows, 7,154 rows at 123,875 and 7,103 at 89,190, with the default rate falling steadily over these heaps (36% to 23%), which may be a bureau's income estimate by band or a generated column; `mvar11` (dues collected after a default) and the default severities must be read before T0 (LEAK-10); string codes `missing` and `na` may mean different things (CLEAN-10); the key's order (SPLIT-22).
- Priority: gap 0 (finance 18 accepted, binary not thin), use case + (the competition names the underwriter, the decision and the 12-month horizon), source 0 (a company's competition, but its page is not found and the rows' origin is unstated), shape + (80,000 x 47, mixed types), risk - (origin unstated, PROV-3 to check).

Found as a public dataset of Baesens et al. 2026, "Tabular Foundation Models for Credit Risk Prediction: A Dedicated Review and Empirical Comparison" (arXiv 2605.18147, Table 2, PD1 Cobranded): 80,000 rows, 47 variables, default rate 24.6%.

**Assessment (AI, 2026-11-30):** collection facts corrected at /add-dataset: `Samples: Unknown` -> `Samples: Over Time`, `Time: Lost` added, and after the review panel `Entities: Recur`. The competition says the applications were submitted by "thousands of residents" for a card launched once (prediction point each application, T0; label at T12), so the rows' prediction points spread over the application period; the release keeps no date. `application_key` runs contiguously 230032-310031 in the file's order. It orders an applicant's applications: 184 applicants (369 rows) applied two or three times (rows agreeing on at least 44 of 47 features, 0 such pairs at chance lags), and the later-numbered application carries the higher enquiry score in 156 of 163 pairs, up to 5,000 numbers apart, in every third of the file. The default rise along the key (21.8% to 27.8%) is only about 1.6 of 6.0 points charge-card share, and a small residual drift remains. The key has no calendar, so the 12-month label delay cannot be placed on it. `Time: Lost` stays until the curator decides between `Lost` and `Inferred` (the panel recommends `Inferred`, SPLIT-22).

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes; disputed: LEAK-42 (the applicant rebuilt from the features as the split group, recommended by both sides, the curator's call), SPLIT-22 (`Time: Inferred` or `Time: Lost` for the application number's order), MET-4 (the competition's budgeted score as the source metric, or `roc_auc` from context as a recorded exception); for the curator: issues 1-3. Priority 2: gap 0, use case 0, source 0, shape +, risk 0 (gap: finance, binary classification and grouped are not thin among the accepted definitions; use case: the competition names the underwriter, the decision and the 12-month horizon, but the fit is approximate, an invented story around masked rows of unstated origin; source: the competition's dictionary and evaluation criteria survive only in participants' copies and the rows' origin is unstated; shape: 79,984 applications, 47 mixed inputs, grouped by applicant; risk: no leak left, the masked rows pass the generated-data tests, and the open issues raise no leak).

CC (2026-11-30, Andrej): the split holds out whole applicants rebuilt from the features (Review issue 1, A); the group-label warning is accepted with it.

CC (2026-11-30, Andrej): `Time: Inferred` (Review issue 2, B): the application number orders a repeat applicant's applications (156 of 163 pairs), as labour_inspection_compliance's row order; no calendar, so the split stays forced and grouped.

CC (2026-11-30, Andrej): the competition's budgeted score is the metric (Review issue 3, A), added to the library as `budgeted_selection_score` with $2 per row; ROC AUC is no longer declared.

CC (2026-12-12, Andrej): the declared split (forced, grouped by the applicant rebuilt from the features, 3 folds x 3 repeats) is checked and kept.

CC (2026-12-12, Andrej): the declared metric (`budgeted_selection_score` from the source, $2 per row, costs 5/10, points +100/+100/-50/0) is checked and kept.

CC (2026-12-12, Andrej): `dues_collected_after_default` and the three default-severity columns (`default_severity_any_loan`, `default_severity_auto_loans`, `default_severity_education_loans`) are dropped (Review issue 4, C): the columns are collected after a default, so their timing against the application cannot be shown; 43 inputs remain (the copy check and the applicant link still compare all 47 source columns). Cost on the 9 shipped splits (task probe, LightGBM): ROC AUC 0.8380 -> 0.8371, `budgeted_selection_score` 35.96 -> 35.94 points per row (SD across splits about 0.12).

CC (2026-12-17, Andrej): verdict ship; every review issue resolved.

## Review

**Outcome:** added. 79,984 applications for a store's co-branded card, the labelled training file of American Express's 2018 student competition Analyze This, with 43 application and credit-bureau inputs at the application; the target is a default within 12 months of applying (24.6%). The split is grouped by an applicant rebuilt from the features (184 applicants hold 369 rows), forced because the application number has no calendar; the metric is the competition's budgeted score (`budgeted_selection_score`, issue 3). The AI recommends shipping, with the panel's changes applied; Andrej's verdict (2026-12-17): ship. Validity: no exploit beats the honest model (+0.0001 at most); repeat applicants are grouped; `dues_collected_after_default` and the three default-severity columns are dropped as collected after a default (issue 4; ROC AUC 0.8380 -> 0.8371, 35.96 -> 35.94 points per row); the masked rows read as real. Value: untuned LightGBM 0.837 against `credit_score` alone 0.774. Quality: 16 re-keyed forms dropped, three placeholder incomes set missing. Weighed: a campus game around masked rows of unstated origin (fit approximate). Licence: none stated by the competition or its copies (`meta_license_unknown`, a note, not a decision). Settled by Andrej (2026-11-30): the rebuilt applicant as the split group (issue 1), the time tag (issue 2) and the metric (issue 3); on 2026-12-12 the declared split and metric are checked and the post-default columns dropped (issue 4, C). No issue is left open, so the record ships by default. Not built.

**Main points:** Nothing left open: Andrej's verdict is ship (2026-12-17); issues 1-4 are settled and the declared split and metric are checked (2026-12-12); issue 4 dropped `dues_collected_after_default` and the three default-severity columns (43 inputs, ROC AUC 0.8380 -> 0.8371).

**Record judgment:** valid, an underwriting task at the application with the competition's own dictionary and evaluation criteria; the origin of the masked rows is unstated, so the fit is approximate. Filled where the record was empty: `required_split` `Grouped (NON-IID)` and the tag `Non-IID (Grouped)`, the definition's regime, and `original_source` `Other` (the competition, whose files survive in participants' repositories). `year` (2018), `problem_type`, `domain` and the `Anonymized` marker agree with the definition. The collection tags `Samples: Over Time`, `Target: Fixed Delay` and `Entities: Recur` hold; `Time: Inferred` was settled in issue 2.

**Issues for Andrej:**

1. **Accept the applicant rebuilt from the features as the split group?**

   * **Problem:**
     - Besides the 16 re-keyed forms the definition drops, 369 rows (0.46%) agree with another row on at least 44 of the 47 inputs: the same applicant applying again (often for the other card), each application with its own 12-month label.
     - The competition says a resident could submit only one form, so no column records the applicant; the definition rebuilds one from the features and holds whole applicants out, and a group rebuilt from the features is the curator's call[^g1].
     - A random split would put about two in three of these pairs across training and test.
   * **Effect on the task:** with a random split a repeat applicant's other application, with its label, sits in training, which a deployed model never has at the second application (the first one's 12-month outcome is not known yet); nearest-neighbour and in-context methods gain most from it.
   * **Experiments:** the link's tests (split auditor and mediator; LightGBM, 3 repeats x 3 folds):

     | Test | Linked rows | Comparison |
     |---|---|---|
     | Pairs with 44+ of 47 inputs equal, within 300 application numbers | 130 pairs | 0 at lags of 20,001-20,300 numbers (chance) |
     | Label agreement within pairs | 95.1% | 74.5% predicted from the features, 62.9% shuffled |
     | ROC AUC on the linked rows | 0.871 with random folds | 0.841 grouped |
     | ROC AUC on all rows | 0.8403 with random folds | 0.8403 grouped |

   * **Background:** 185 links (any distance in application number, missing equal to missing, both rows with at least 20 inputs filled) join 369 rows into 184 applicants (183 pairs, one triple); what differs is what a second application changes (the enquiry score in 134 pairs, the credit score, the product in 49, the income). 9 of the 184 applicants have both labels.
   * **Consistency:** follows aps_failure, trucks rebuilt by a calibrated link and held out whole[^g2].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Group by the rebuilt applicant (implemented) | `applicant` as the group; whole applicants held out; every row kept; the check's group-label warning accepted (9 of 184 applicants have both labels, each application has its own outcome) | a partner's label is never in training; no row lost | a key rebuilt from the features with a threshold (44 of 47) |
     | B | Random split | no group | no rebuilt key; the same ROC AUC on all rows (0.8403) | repeat applicants' labels on both sides; linked rows score 0.871 instead of 0.841 |
     | C | Drop the later applications | 185 rows leave; random split | no group needed | loses real labelled applications; the same rebuilt link decides which rows go |

   * **Recommendation:** A: the link is far above chance, the label travels with it, and the grouping keeps every row. **Decision:** A, B or C?

   **Notes for the AI:** on A, add to `dataset.py` after `grouping`:

     ```python
     accepted_check_warnings = {
         "task_group_labels_mismatch": (
             "Labels per application: each application is one underwriting decision with its own 12-month outcome; "
             "the group is the applicant rebuilt from the features (184 applicants with 2 or 3 applications), held "
             "out whole so a repeat applicant's other label never sits in training; 9 of the 184 have both labels."
         ),
     }
     ```

     then re-run `dataset check` and regenerate the README. On B or C, no group warning remains. On B, remove `grouping`, `_applicants` and the `applicant` column, set `split_leaf = "L-FORCED.random"` and `TimeBasis("ForcedIIDFromTemporal", ...)`, rewrite `splits_comment`, `task_summary.split` and the repeat-applicant note, and set the record's `required_split` to `Random (IID)` with the tag `Random (IID)`. On C, keep the row with the smallest application number per applicant, then as B, and update the counts (79,984 rows, 24.6%) in the notes and the task summary. Re-run `dataset check` and the leak, task and hidden-groups probes on either.

   [^g1]: **LEAK-42** (Must): several observations of one unit, each with its own label, are grouped (verdict 2); a key rebuilt from the features is a point for the curator. **SPLIT-24** (Must): a calibrated link takes its rule from how the data were recorded, a chance rate shows that most links are real, and whether it holds is the curator's call. **LEAK-43** (Should): the chance rate, whether the label travels and the order set the verdict, not the size of a score gap.
   [^g2]: aps_failure: trucks rebuilt by a calibrated link, leaf `L-FORCED.groups`.

   **Resolved (2026-11-30, Andrej):** A, as implemented: the split holds out whole applicants rebuilt from the features (at least 44 of 47 inputs equal, at least 20 present; 185 links, 184 applicants with 369 rows); the `dataset check` warning `task_group_labels_mismatch` (9 of the 184 have both labels) is accepted in the definition with this decision.

2. **Tag the source's time `Time: Inferred` (an order without a calendar) instead of `Time: Lost`?**

   * **Problem:**
     - The release keeps no date, but the application number orders a repeat applicant's applications: the later-numbered one carries the higher enquiry score (the earlier application's bureau enquiry shows in it) in 156 of 163 pairs, up to 5,000 numbers apart and in every third of the file.
     - The record has `Time: Lost`, while the tag is `Inferred` when an order that tracks time survives without a calendar (an id, a case number), and an order accepted from such indirect evidence is a judgement call[^t1].
     - The split stays grouped and forced either way, because without a calendar the 12-month label delay cannot be placed on the number.
   * **Experiments:** direction within repeat pairs by distance in application number (mediator):

     | Distance | Pairs | Enquiry score higher on the later one | Credit score lower on the later one |
     |---|---|---|---|
     | Up to 300 | 130 | 110 of 117 | 65 of 72 |
     | 301-5,000 | 50 | 44 of 44 | 12 of 12 |
     | Over 5,000 | 5 | 2 of 2 | not counted |

     The direction holds in each third of the file: 47 of 49, 54 of 57 and 55 of 57.
   * **Background:** the check covers the linked rows (0.46%) directly and the number's order elsewhere by implication. It does not order the competition's three files (the unlabelled evaluation file, numbered after the training file, looks like the training file's first tenths: a classifier tells it from the training file only at ROC AUC 0.66), and it gives no rate of numbers per month.
   * **Panel:** the advocate keeps `Lost`: the order is checked only inside about 170 pairs and does not order the three files, and give_me_some_credit and heloc kept `Lost`; the critic and the mediator: those two had a file order with no check at all, while here the check reaches 5,000 numbers in every part of the file.
   * **Consistency:** B follows labour_inspection_compliance and fremtpl2 (orders accepted from pairs, `Time: Inferred`); A follows give_me_some_credit and heloc (`Time: Lost`, no order check)[^t2].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | `Time: Lost` (implemented) | record tag unchanged | claims no order the files do not date | ignores an order check that holds in 156 of 163 pairs |
     | B | `Time: Inferred` | record tag changed; `splits_comment` names the judgement and what would overturn it | states the order the data show; follows the pair-based precedents | the order is checked on 0.46% of rows; it does not order the competition's three files |

   * **Recommendation:** B: the direction holds at every distance and in every part of the file, evidence only a time order explains; the split does not change. **Decision:** A or B?

   **Notes for the AI:** on B, replace `Time: Lost` with `Time: Inferred` in the record's tags through the store API, add the `CC` line, and add to `splits_comment`: "The application number is taken as an order (Andrej, <date>): the later-numbered application of a repeat applicant carries the higher enquiry score in 156 of 163 pairs, up to 5,000 numbers apart, in every third of the file; dated applications, or pairs whose direction reverses at long distances, would overturn it." The leaf stays `L-FORCED.groups`. Re-run `dataset check` and `pytest tests/test_collection_types.py`.

   [^t1]: **SPLIT-22** (Should): a file order without a timestamp is checked against something dated, else against evidence only a time order explains, which makes the order a judgement call written into `splits_comment` with what would overturn it. **SPLIT-32** (Should): `Time: Inferred` when only an order that tracks time survives, with no calendar; else `Time: Lost`.
   [^t2]: give_me_some_credit (Andrej, 2026-11-09) and heloc kept `Time: Lost` on a file order without a check; labour_inspection_compliance and fremtpl2 are `Time: Inferred` from pairs.

   **Andrej (2026-11-30, change):** Option B: Time: Inferred.

   **Resolved (2026-11-30, Andrej):** B: the record's tag is `Time: Inferred` (an order without a calendar: the later-numbered application of a repeat applicant carries the higher enquiry score in 156 of 163 pairs); the split stays forced and grouped (`L-FORCED.groups`), because the 12-month label delay cannot be placed on the application number.

3. **Score the task with the competition's budgeted processing score, as a new library metric, or keep ROC AUC as an exception?**

   * **Problem:**
     - American Express scored the competition by processing the applications in the submitted order, each with a 0/1 default prediction, until a fixed budget ran out ($5 for a predicted and actual non-default, $10 otherwise; +100 points for a correct call, -50 for a missed default, 0 for a false alarm), and that score computes on every fold of ours with the budget scaled to $2 per row.
     - The definition declares ROC AUC from context and names the budgeted score as overruled, which departs from the default that a company's competition metric is declared[^m1].
     - The choice is between following the datasets that added a company's custom score to the library and recording this campus recruiting game as an exception.
   * **Background:** on our folds the labelling that earns the most points per dollar calls no processed row a default (for all ten fitted models), so the score is the non-default share among the lowest-risk ~38% of applications the budget reaches (Kendall tau 1.00 with that share). That labelling calls a row a default only above a predicted probability of about 0.45; it never binds, because processing stops far below it, and the 38% is set by the budget, not by any lender's approval rate.
   * **Experiments:** 11 models (10 fitted and `credit_score` alone) on the 9 shipped splits, the budgeted score against ROC AUC (claim auditor). Kendall tau is the agreement of the two model rankings (1 = identical); the paired |t| is how clearly a metric tells two models apart over the 9 splits (higher separates better), median over the 55 pairs:

     | Quantity | Value |
     |---|---|
     | Kendall tau between the two rankings | 0.82 |
     | Model pairs reversed | 5 of 55 |
     | Largest reversal | an overfit LightGBM against a strongly regularised logistic regression: ROC AUC +0.0008, budgeted score -0.188 (about 5 SE) |
     | Median paired \|t\| between models, ROC AUC | 22.6 |
     | Median paired \|t\| between models, budgeted score | 7.0 |
     | Applications processed per fold | 37.5-38.5% |

   * **Panel:** the critic and the precedent checker: a company set and ran the score, and the rule's lesser standing names only old, community or research competitions; the advocate and the domain practitioner: a recruiting game with an invented bank, 30% of the ranking judged on the approach, whose score separates models about three times worse than ROC AUC.
   * **Consistency:** A follows the datasets that declared the source's own cost or selection score (credit_g's cost matrix, coil_2000's top-k scaled to the fold, amex_non_iid_1m's top capture) and phreshphish_phishing_pages, where a new library metric replaced the implemented `roc_auc`[^m2]; B departs from them and needs a recorded exception[^m3], as loan_default_prediction_challenge has; loan_default_prediction_imperial_college, a research group's competition, is the case the lesser-standing clause names[^m1].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Budgeted score as the source metric | a general `budgeted_selection_score` (costs 5/10, points 100/100/-50/0, budget $2 per row, labels by least expected cost per dollar) declared as the source metric | the company's own metric; follows the precedents; adds a kind of score the library lacks | scores a 38% approval share set by the budget; separates models about three times worse; 5 of 55 model pairs reversed against ROC AUC |
     | B | ROC AUC from context (implemented) | `roc_auc` declared from context, the budgeted score named as overruled; an exception recorded | separates models best; how scorecard teams choose models; the rubric's payoffs are no credit profit and loss | a company's competition metric overruled; needs an exception; "American Express did not act on it" is inferred |

     Effort: A needs a new library metric with its tests.

   * **Recommendation:** A, by rank: the company set the score, it computes on our folds, it adds a new kind of score and it needs no exception; B is defensible only as a recorded exception naming the campus game and its payoffs. **Decision:** A or B?

   **Notes for the AI:** on A, add `budgeted_selection_score` to the metric library (params: cost 5 for a predicted and actual non-default, 10 otherwise; points 100/100/-50/0; `budget_per_row=2.0`; order and 0/1 labels from the probabilities by least expected cost per dollar, p* about 0.45; mean per row) with its tests, declare it with `Metric.source(...)` and the competition's text as the original, rewrite the README's metric section, re-run `dataset check` and the task probe. On B, add `**Exception to MET-4 (<date>, Andrej):** a campus recruiting game with an invented bank, 30% of the final ranking judged on the approach, and payoffs whose break-even default probability (about 0.45 per dollar) no lender uses; on our folds the score is the non-default share among the lowest-risk 38%, and it separates models at a third of ROC AUC's paired t. Serves P<k>: <why>.` to `## Comments`, change the metric reason from "pending the curator" to the decision, and offer an amendment of MET-4's lesser-standing clause if recruiting contests recur.

   [^m1]: **MET-4** (Should): a competition's leaderboard metric is declared; one set by a company that acts on it is overruled only on evidence that it is biased or wrong for the use case; one from a competition of lesser standing (an old one, or one run by a community or a research group) may be replaced by the metric the task makes obvious when the measurements favour it (amended 2026-11-05, Lennart). **MET-11** (Must): a `context` metric names the overruled original; a stand-in only when the source's metric cannot be computed on our data.
   [^m2]: **MET-10** (Weigh): a new kind of score (a cost, a top-k) counts for it, the work of adding it counts against no option, and the resolution on our folds is a factor. Andrej, 2026-11-26, on phreshphish_phishing_pages: a new library metric over the implemented `roc_auc`.
   [^m3]: Principles, "Exceptions and amendments": a departure from a Should is recorded with the fact that sets the case apart.

   **Andrej (2026-11-30, change):** Option A: Budgeted score as the source metric.

   **Resolved (2026-11-30, Andrej):** A: the metric library has a general `budgeted_selection_score` (each row labelled by the larger expected points per dollar, a default only above p* = sqrt(6) - 2, about 0.45; rows processed by that value until the budget runs out; points per scored row), tested against a plain transcription of the competition's evaluation rules; the definition declares it as the source metric with $2 per row, costs 5/10 and points +100/+100/-50/0. On the shipped splits LightGBM scores 36.0 points per row (ROC AUC 0.838), the dummy 20.2.

4. **Keep `dues_collected_after_default`, a column the source does not date, or drop it?**

   * **Problem:**
     - The column's name says it holds dues collected after a default (where more than 500 was due), and the competition's file does not say whether that collection came before the application or inside the 12 months the label covers.
     - It is filled for 44% of the rows, which default at 37.7% against 14.3% when it is empty, it is never filled for the 18,229 applicants with no derogatory record, and it is filled mostly where a past default severity is recorded (28,692 of 42,626 rows with one, 6,489 of 37,374 without).
     - The definition keeps it with a `Potential leak, kept on purpose:` note, as a field of undocumented timing in a data owner's own competition release may stay[^d1]; dropping it, alone or with the three default-severity columns, is the alternative.
   * **Effect on the task:** if the collections followed a default inside the 12-month window, a model learns part of the outcome from the column and scores better than an underwriter could at the application; if they came before it, the column is a bureau input the underwriter holds, and a drop removes it.
   * **Experiments:** within-decile test (column auditor): a LightGBM fitted without the column, 5-fold out of fold, its predictions cut into ten risk deciles; a collection after an in-window default would show as filled rows defaulting above their prediction, most of all in the low-risk deciles. The rows without a severity (`default_severity_any_loan` 0 or missing) are counted on the source file's 80,000 rows.

     | Quantity | Rows with it filled | Rows with it empty |
     |---|---|---|
     | Share of rows | 44% | 56% |
     | Default rate | 37.7% | 14.3% |
     | Default rate, rows with no past default severity | 24.9% | 10.2% |
     | Financial stress index, rows with no past default severity (mean) | 0.50 | 0.07 |
     | Default rate in risk decile 0 / 5 / 9 | 0.0% / 20.9% / 74.5% | 0.6% / 21.3% / 72.2% |
     | Largest gap in any decile | 2.9 points (decile 8) | |
     | Applicants with no derogatory record (severity 0, stress index 0, never missed) | 0 of 18,229 | 18,229 |

     The cost of a drop (untuned LightGBM, the build's ablation; the declared metric was not measured with and without the column, nor option C):

     | Features | ROC AUC | Budgeted score (declared metric) |
     |---|---|---|
     | All 47 | 0.8407 | not measured |
     | Without `dues_collected_after_default` | 0.8401 | not measured |

   * **Background:** the competition dates its inputs at the application ("independent variables at the time T0"), but names no date for this column; the domain practitioner reads it as a bureau collection-trade amount from past defaults, a usual scorecard input. The three default-severity columns (`default_severity_any_loan`, `default_severity_auto_loans`, `default_severity_education_loans`) record the past defaults such collections would follow.
   * **Consistency:** A follows the undated fields kept with a note: predict_students_dropout_and_academic_success's `Scholarship_holder` (+0.004 log loss without it) and the named fields of the rule's cases; B and C follow the fields dropped once a conditional test measured the mechanism (kick's `WheelType`, expresso_churn_prediction's `REGION`, and `Debtor` and `Tuition_fees_up_to_date` in the students' review), a test this column passes[^d2].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the note (implemented until 2026-12-12) | the column stays; the curation note names its unknown date, the within-decile test, the drop cost and when to revisit; `fit_reason` names it | keeps a bureau input an underwriter holds; filled rows default at the rate the other inputs predict | its date stays unknown |
     | B | Drop the column | `dues_collected_after_default` leaves; 46 features | no input of unknown date left | removes an input that passes the within-decile test; the cost under the declared metric is not measured |
     | C | Drop it and the three default-severity columns (implemented) | the column and the three `default_severity_*` columns leave; 43 features | no column left that records the past defaults the collections follow | removes three inputs the dictionary places before the application; the cost is not measured |

   * **Recommendation:** A: the fill tracks the outcome only as far as the inputs known at the application predict, it is never filled without a past derogatory record, and the column is an undated field of the owner's own release, which stays with a note. **Decision:** A, B or C?

   **Notes for the AI:** on A, `dataset.py` stays as it is; add the `CC` line and a closing Resolved turn. On B, drop the column in `_clean` after `applicant` is assigned and before `return df` (`df = df.drop(columns=["dues_collected_after_default"])`), never before: the copy check and the applicant link in `_clean` and `_applicants` compare all 47 features, and the link's `assert` (185 links, 184 applicants, 369 rows) holds only on them; keep `COLUMN_NAMES` (the rename map). Replace the `Potential leak, kept on purpose:` bullet in `curation_comments` with a drop bullet (the decision, the numbers above), take "and collections" out of the task summary's inputs and "the collections field is undated" out of `fit_reason`, rewrite the probe-17 note (its best column is the dropped column's missingness), and change 47 to 46 features where the notes, the task summary and the record's outcome count the inputs. On C, the same, with the three `default_severity_*` columns too (43 features), and the probe-17 note loses `default_severity_any_loan`. Then re-run `dataset check`, the leak and task probes, regenerate the README, and measure ROC AUC and `budgeted_selection_score` with and without on the shipped splits for the `CC` line.

   [^d1]: **LEAK-38** (Should; narrows LEAK-10): a field whose timing the source leaves undocumented and no test can establish, in data the owner released for its own competition or challenge, stays with a `Potential leak, kept on purpose:` note (the mechanism, the numbers, why it stays, when to revisit) and is named in `fit_reason`; when a conditional test measures the mechanism (the field's fill, given the covariates known at the prediction point, differs by outcome), LEAK-10 applies and the field is dropped.
   [^d2]: Kept with a note under **LEAK-38**: african_credit_scoring_challenge `Amount_Funded_By_Lender`, tunisian_fraud_detection_challenge's refund and regularisation fields, sendy_logistics_challenge `Distance (KM)` (Lennart, 2026-11-05); predict_students_dropout_and_academic_success `Scholarship_holder`, Review issue 3, C (Andrej, 2026-11-12; in that record, not in the rule's Cases). Dropped under **LEAK-10** on a conditional test: kick `WheelType`/`WheelTypeID`, `PRIMEUNIT`/`AUCGUART` and expresso_churn_prediction `REGION` (Lennart, 2026-10-22); `Debtor` and `Tuition_fees_up_to_date` (Andrej, 2026-11-12, Review issue 1, B).

   **Andrej (2026-12-12, change):** Option C: Drop it and the three default-severity columns. Those columns are clearly collected post-default.

   **Resolved (2026-12-12, Andrej):** C: `dataset.py` drops `dues_collected_after_default`, `default_severity_any_loan`, `default_severity_auto_loans` and `default_severity_education_loans` at the end of `_clean`, after the copy check and the applicant link (which still compare all 47 source columns; 185 links, 184 applicants, 369 rows); 43 inputs remain. The `Potential leak, kept on purpose:` note is replaced by a drop note, and the collections leave the task summary's inputs and `fit_reason`. `dataset check` passes (0 errors; the licence warning as before); the leak probe finds no exploit on the 43 inputs (all features 0.836, number format alone 0.734, no shared-unit lookup gain). Cost on the 9 shipped splits (task probe):

   | Model | ROC AUC, 47 inputs | ROC AUC, 43 inputs | Points per row, 47 inputs | Points per row, 43 inputs |
   |---|---|---|---|---|
   | LightGBM | 0.8380 | 0.8371 | 35.96 | 35.94 |
   | Random forest | 0.8343 | 0.8336 | 35.74 | 35.68 |
   | Linear | 0.8268 | 0.8264 | 35.72 | 35.73 |
   | `credit_score` alone | 0.7738 | 0.7738 | 33.61 | 33.61 |
   | Dummy | 0.5000 | 0.5000 | 20.24 | 20.24 |

   The points per row vary by about 0.12 across splits, so the score's loss is within that spread.

**Review panel:** ship after changes (mediator). Claim audit: 23 claims, 15 hold, 7 refuted or partly refuted (the stand-in label, the "same ranking as ROC AUC", the earliest copy, the missing-code counts, the charge-card share as the reason for the default rise, no residual trend, stale probe numbers), all corrected in the definition; 1 untested (the forward-against-contemporaneous table, read, not re-run). Column audit: no leak; two columns contradict the dictionary (noted), three placeholder incomes (set missing), `dues_collected_after_default` passes the within-decile test. Split audit: repeat applicants on both sides of the random split; now grouped by the rebuilt applicant. Domain practitioner: fit approximate; would choose models by ROC AUC. Blind review: include with changes; main concerns the licence and the duplicates. Task gamer: no exploit beats the honest model. Precedent check: the stand-in label departed (relabelled); copies, provenance and the licence consistent. Debate: agreed on the grouping, the time-basis rewrite, the note on the undated collections field and the provenance test readings; disputed: the metric (issue 3) and the time tag (issue 2).

<details><summary>Claim audit</summary>

**Claim auditor: cobranded_credit_card_default (2026-11-30)**

Metric test on the shipped 3x3 splits via `from_definition` (79,984 rows, 47 features, min 6,565 positives per test fold).

**Claims**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1 | Metric is a `stand_in`: the budgeted score "cannot be computed"; reason = no library metric yet (MET-13) | dataset.py `metric`, README Metric | Read Evaluation criteria.docx; compute the score per shipped test fold from probabilities only | **Refuted** (classification and reason) | Costs/points/budget in the definition match the docx exactly. The score needs only the predicted order and 0/1 labels, no other column; with $2/row (the fold-scaled budget, MET-2 "scale a fixed k to the fold") it computes on every fold (processed share 0.375-0.385). The least-expected-cost policy never labels a processed row 1 (opt_lab1 = 0 for all 10 models), so the score is exactly a function of the probabilities. MET-11 says a stand-in is for a metric that *cannot* be computed, "whether or not the metric library holds it yet"; MET-10: the work of adding it "counts against no option". | MET-2, MET-4, MET-10, MET-11 |
| 2 | Budgeted score "ranks four models as ROC AUC does", so it "scores the low-risk end of the same ranking" | metric `reason` | 11 models (10 fitted + credit_score) on the 9 shipped splits | **Partly refuted** | Kendall tau(AUC, budget) 0.82 over 11 models; 5 of 55 pairs reverse. Largest: lgbm_overfit vs logreg_strongL2 AUC +0.0008, budget -0.188 (SE 0.039, ~5 SE); extratrees vs rf AUC -0.0016, budget +0.063. Budget ranks models exactly as non-default share in the lowest-risk 38% (tau 1.00): it is a precision-at-budget score, a different kind of score (MET-10 "a new kind of score counts for it"). Resolution: median paired |t| 22.6 for AUC vs 7.0 for budget. The four-model check held only because the four were far apart. | MET-4, MET-10 |
| 3 | Original metric text (costs $5/$10, +100/+100/-50/0, $50k, submitted order) | metric `original` | docx | Holds | verbatim match; docx also: "you can theoretically process a maximum of 10,000 applications"; final game score adds 30% for the approach (not a metric) | MET-1 |
| 4 | Earliest public copy of the competition's files is prakharpartha @496b92fe | Source comment, builder report | GitHub commit history + blob compare | **Refuted (minor)** | Pranjalab/Pran_Amex commit 0e3c1968 (2018-10-01) holds Training/Leaderboard/Evaluation/sample_submission; its training file equals prakhar's (2019-09-08) byte for byte after CRLF→LF. Prakhar's is the earliest copy *with* the Evaluation criteria.docx and dictionary. | PROV (first publication) |
| 5 | Kaggle copy = competition file cell for cell (except index, N/A empty, 1.0) | download_description | cell-by-cell compare | Holds | 0 cell differences over 80,000 x 49 | PROV |
| 6 | Use-case quotes (T0/T12, 3 cumulative missed payments, one application per resident, budget) | curation notes, record | participant READMEs (Pran_Amex, ekagra-ranjan) | Holds | verbatim in both READMEs; the docx is the only primary file | USE-1 |
| 7 | Missing codes: `missing` 20 cols, `na` 17, `N/A` 8, one code per column | curation notes | per-column code sets | **Refuted (counts only)**; one-code-per-column holds | `missing` 20, `na` 15, `N/A` 10, none 4 (key, income, product, target). Cleaning unaffected. | CLEAN-10 |
| 8 | Missing credit_score 37.2% vs 24.0% default | notes | count | Holds | 3,639 rows, 37.18% vs 24.02% | - |
| 9 | days_since_last_missed_payment = 30386 in 22,189 rows (9.7%) = never missed | notes | count | Holds | next largest value 3,528, so 30386 is a sentinel | CLEAN |
| 10 | Two utilizations stored as % x 100 | notes | quantiles | Holds | mvar22/23 median ~3,700-3,974, 72% > 1,000; others median 40-100. (mvar24 max 27,867 with 0.6% > 1,000 is odd but not claimed.) | CLEAN |
| 11 | Income: 1,566 values, 95% multiples of 247.751, 2,073 zeros at 10.4%, max 990,999,999 | notes | count (tolerance $1) | Holds | 1,566; 2,073 zeros at 10.37%; max 990,999,999; 84.6% within $0.5, ~95% within $1 (2.92 x 24,775.1 = 72,343.3 etc.) | PROV-3 |
| 12 | application_key contiguous 230032-310031 in file order; default 21.8% -> 27.8% by tenth; charge share 60% -> 68% | time_basis, notes | count | Holds | contiguous, monotone in file | SPLIT-22 |
| 13 | "The rise follows the share of charge cards; within charge cards 30.5-33.5% with no trend" | time_basis, record Assessment | product-adjusted expectation by tenth | **Refuted** | Product mix alone predicts 23.7% -> 25.3% (+1.6 of the +6.0 pts). Within charge cards 30.5/30.9/30.0 first three tenths vs 33.6/31.4/33.5 last three (+2.7 pts); within lending cards 8.6% -> 15.5%. The rise is applicant mix in the features (credit score median 1,751 -> 1,733), not product share. | SPLIT-22, EV-1 |
| 14 | Random-fold model leaves no trend in residuals along the key (within 0.7 pt per tenth) | time_basis | 5-fold LightGBM OOF residual by key tenth; logistic recalibration with key | **Refuted (small)** | residual (obs - pred, pts): -0.29, -0.16, -0.81, -0.24, +0.16, -0.40, +0.27, +0.40, +0.64, +0.82; two tenths exceed 0.7; first three -0.42 vs last three +0.62. Key coefficient beside logit(p): 0.096 over the full range (approx. SE 0.026, z ~3.7). Matches the builder's own forward log loss 2-3 SE worse. | SPLIT-22, SPLIT (stationarity) |
| 15 | Tenures do not grow along the key; products come in runs | time_basis | medians by tenth | Holds | tenure_oldest_line median 5,262 -> 4,867 (no growth); product runs per builder (0.71 vs 0.54) | SPLIT-22 |
| 16 | Forward vs contemporaneous AUC on tenths 7-9 within 1 SE | time_basis | builder's output read, not rerun | Untested by me (consistent with #14) | - | SPLIT |
| 17 | Copies: 71 rows / 28 groups; 13 groups within 1-294 keys with 30-46 features, 16 later copies dropped; 15 far groups 3-4 features incl. one of 6 with mixed labels | notes, `_clean` | group gaps and fills | Holds | 71/28; no group mixes gaps <=300 and >300; 16 rows dropped; near groups 30-46 present, far 3-4; mixed group keys 266518..308701 labels 0,1,1,0,0,0 | LEAK-18/19/20 |
| 18 | dues_collected_after_default is pre-application bureau history; drop costs 0.0006 AUC | notes (LEAK-10) | co-occurrence; conditional rates; builder ablation | Holds (as a kept-with-note) | 28,692/42,626 with severity, 6,489/37,374 without. Among no-severity rows, filled rows (median $658) default 24.9% vs 10.0%, but they also carry stress index 0.50 vs 0.07 and fewer "never missed" sentinels (26% vs 67%): consistent with collection trades before T0. Ablation +0.0006 leaves no room for a strong post-T0 leak. | LEAK-10 |
| 19 | Number format alone 0.760 is explained by missingness and zeros | notes (probe 17) | LightGBM on missing+zero flags with and without written-decimal flags | Holds | 0.8022 -> 0.8030 adding decimal flags; all values 0.8406 = with decimal flags 0.8406 | LEAK (recording) |
| 20 | Leaderboard/Evaluation keys 350053-375052 / 570075-595074, no labels | notes | read files | Holds | contiguous, no target; charge share 64.7% / 58.1% (training 64.8%); 16 / 11 rows share a training feature profile (thin files) | - |
| 21 | 79,984 rows, 24.6% default; default by product 32.0% / 11.1% | task_summary, record | count | Holds | 19,697 / 79,984 = 24.63% | - |
| 22 | Probe numbers in the builder report describe this definition | builder report | probe row counts and run times | **Refuted (minor)** | probe_task/time/generated/hidden-groups ran 18:01-18:05 on 79,956 rows; dataset.py changed 18:17 (REENTRY_GAP, 79,984). Only probe_leak (18:17) is current. Numbers will barely move (28 rows). | verification |
| 23 | Implied: every feature known at T0; target is the real-world target; no row copy across the split | definition | exact-copy probe; mvar11 (#18); quotes (#6) | Holds | 0.0-0.1% exact cross-split copies, lookups gain +0; target is the competition's T12 label | LEAK, USE-5 |

**Refuted and untested, ranked (principles.md: P4 before P5 before P6)**

1. **P4, Should - time basis wording (#13, #14).** The text says the default rise "follows the share of charge cards" and leaves no residual trend; both fail. Product mix explains ~1.6 of 6.0 points; a fitted model explains most of the rest, leaving a small residual drift (~1 pt first-to-last tenth, z ~3.7) along the key. This does not date the key (still no checked order, `Time: Lost` stands), but it strengthens the forward-log-loss signal the builder already found and weakens "random applications stand in for the applications to come". Mildest remedy: rewrite the time_basis and the record Assessment line with these numbers (features, not product share, carry the rise; a ~1 pt residual drift remains); keep issue 2 (split) open with this as evidence for option B/C; no change to the split forced by this alone.
2. **P6, Should - metric origin (#1, #2).** `Metric.stand_in` with "no library metric yet" is not a valid stand-in reason (MET-11, MET-10): the competition's score is computable from probabilities on every fold with the budget scaled to $2/row. And it is not "the same ranking" as AUC: 5 of 55 model pairs reverse, one by ~5 SE. Options: (A) declare the source metric (MET-4) under a general name, e.g. `budgeted_gain` with params cost (5/10), points (100/100/-50/0) and budget per row 2.0, shipped per MET-13; (B) overrule it under MET-4's lesser-standing clause (a campus recruiting game with an invented bank, scored once on 25k rows; here it resolves models at about a third of AUC's paired t) and declare `roc_auc` as `context`/`fallback` with the overrule named; (C) `precision_at_k` at the low-risk end is not equivalent (a fixed k ignores the cost asymmetry) - not recommended. Recommendation: A if the curator weighs the AmEx-set metric as a company's choice; B otherwise. Either way the `stand_in` label and its MET-13 reason must change.
3. **P5, Weigh - first publication (#4).** Pran_Amex (2018-10-01) holds an identical training file a year before prakharpartha (2019-09-08). Remedy: keep prakhar's link for the docx/dictionary, but correct the Source comment ("earliest public copy of the full set, with the evaluation criteria"), or add Pran_Amex as the earliest copy of the data.
4. **P7 - missing-code counts (#7).** 15 `na` / 10 `N/A`, not 17 / 8. Fix the number in the notes; no code change.
5. **Procedure - stale probes (#22).** Rerun task/time/generated/hidden-groups probes on the 79,984-row definition before the curator reads their numbers.
6. **Untested (#16):** the forward-vs-contemporaneous AUC table was read from the builder's output, not rerun; my residual test is consistent with its log loss finding.

</details>

<details><summary>Column audit</summary>

**Column audit: cobranded_credit_card_default (column-auditor, 2026-11-30)**

Read: dataset.py (prediction point = the application, T0; label at T12), README, record, the builder's report, the
competition's Data_Dictionary.csv, the builder's explorations, probe outputs. Cleaned frame: 79,984 x 47 features +
`Default`.

**Files**
Kaggle copy lists two files (`Data_Dictionary.csv`, `Training_dataset_Original.csv`); `_load_raw` reads the training
file, the dictionary is used for names. The competition also released `Leaderboard_dataset.csv` and
`Evaluation_dataset.csv` (25,000 rows each, no labels); `curation_comments` says why they are left out. No file left
out without a reason.

**Verdict in one line**
No leak found. One real problem: the dictionary's meaning is contradicted by the data for several masked columns, and
`COLUMN_NAMES` ships those meanings as column names. Two small cleaning questions. Dtypes all fine.

**Column table**
Timing: every feature is a bureau/application value the dictionary places at T0; "yes" below means the dictionary and
the data agree with that. Dtype probe: 0 of 47 flagged. "Num" = float, kept numeric.

| column (mvar) | meaning (dictionary) | known at T0? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| credit_score (1) | bureau credit-worthiness score, 1493-1950 | yes (bureau score, actor holds it) | num; `na` 4.5% -> NaN | fine | USE-6, LEAK-37 |
| enquiry_score (2) | score of number/riskiness of enquiries | yes | num; `N/A` 6.9% | fine | |
| default_severity_any_loan (3) | severity of past defaults | yes (past defaults) | num; 46% exact 0 | fine | |
| default_severity_auto_loans (4) | same, auto | yes | num | fine | |
| default_severity_education_loans (5) | same, education | yes | num | fine | |
| min_credit_revolving_cards (6) | min credit on revolving cards | yes | num; min <= max (8) in 100% | fine | |
| max_credit_active_lines (7) | max credit on active lines | yes | num; > total accepted (10) in 6.2% | fine (note) | |
| max_credit_revolving_cards (8) | max credit on revolving cards | yes | num; <= (7) in 100% | fine | |
| credit_on_cards_missed_one_payment (9) | sum of available credit on cards with one missed payment | timing yes; **meaning contradicted** | num; filled and > 0 in 20,882 of the 22,180 rows whose `days_since_last_missed_payment` says never missed; exceeds `total_credit_accepted_lines` in 58.8% of rows | name misleads: question | CLEAN-1, PROV-3 |
| total_credit_accepted_lines (10) | total credit on accepted lines | yes | num | fine | |
| dues_collected_after_default (11) | dues collected after a default (> 500 due) | yes on the data (see problem 2) | num; `missing` 56% | fine; strengthen the note | LEAK-10 test passed, LEAK-38 |
| amount_due_active_cards (12) | sum due on active cards | yes | num | fine | |
| card_payments_previous_year (13) | paid to cards in the previous year | yes | num; missing share steps 17.8% / 14.9% -> 8.6-9.6% after the 2nd key tenth | fine (note) | SPLIT-32 informational |
| annual_income (14) | annual income | yes (application form) | num; 95% on a 247.751 grid (masking); 2,073 zeros; 3 rows at 990,999,999 (all default, all without credit score) | question: 990,999,999 a proxy code? | CLEAN-10/11 |
| property_value (15) | estimated property value | yes | num | fine | |
| n_revolving_cards_full_limit (16) | count | yes | num; <= (17) in 100% | fine | |
| n_cards_full_limit (17) | count | yes | num; <= (18) 100% | fine | |
| n_lines_full_limit (18) | count | yes | num | fine | |
| n_cards_75pct_limit (19) | count | yes | num; full > 75% count in 0.8% | fine | |
| n_lines_75pct_limit (20) | count | yes | num | fine | |
| utilization_revolving_cards (21) | avg utilization, % | yes | num; >100% in 7.8% (over-limit, plausible) | fine | |
| utilization_lines_opened_2y (22) | % x 100 in the file | yes | num; own scale kept, noted | fine | CLEAN-21 (within column) |
| utilization_cards_opened_1y (23) | % x 100 in the file | yes | num; same | fine | CLEAN-21 |
| utilization_cards_missed_payment_6m (24) | utilization on cards with a missed payment in last 6 months, % | timing yes; **meaning contradicted** | num; filled for 20,350 never-missed rows and for 36,839 of 61,085 rows whose last missed payment is > 183 days ago; 806 values > 500% (default rate 34% there against 51% at 100-200%, non-monotone) | name misleads: question | CLEAN-1, PROV-3 |
| avg_tenure_revolving_cards (25) | days | yes | num; > oldest revolving (27) in 15.3% | fine (note) | |
| tenure_oldest_card (26) | days, month grid | yes | num; <= oldest line 100% | fine | |
| tenure_oldest_revolving_card (27) | days | yes | num; <= (26) 100% | fine | |
| days_since_last_missed_payment (28) | days, month grid; 30386 = never | yes | num; 30386 for 27.7% kept as "never" (a code with meaning, ranks beyond every real value; real missing already exists, 502 rows) | fine | CLEAN-10 (keep a meaningful code) |
| tenure_oldest_line (29) | days | yes | num | fine | |
| max_tenure_auto_loans (30) | days | yes | num; <= oldest line 100% | fine | |
| max_tenure_education_loans (31) | days | yes | num; <= oldest line 100% | fine | |
| sum_tenure_active_cards_months (32) | months | yes | num; ratio to avg tenure in months has median 6 (a card count), so the unit holds | fine | |
| years_at_address (33) | years, month grid (min 1/12) | yes | num | fine | |
| n_lines_missed_one_payment_6m (34) | count | yes | num; > 0 with last miss > 183 days in 784 of 12,449 | fine (note) | |
| n_revolving_cards_missed_one_payment_2y (35) | count | yes | num | fine | |
| n_active_lines (36) | count, 1-100 | yes | num | fine | |
| n_cards_tenure_2y (37) | count | yes | num; > `n_active_lines` in 30.7% | meaning loose: note | |
| n_lines_opened_2y (38) | count | yes | num; > active lines in 22% (closed lines counted, plausible) | fine | |
| n_lines_delinquent (39) | current delinquencies | yes (current at T0) | num | fine | |
| utilization_education_loans (40) | % | yes | num; > 100% in 49% (accrued interest, plausible) | fine | |
| utilization_auto_loans (41) | % | yes | num | fine | |
| financial_stress_index (42) | index from collections, bankruptcies, liens | yes | num 0-2 (index without per-level words) | fine | CLEAN-14 |
| n_high_risk_lines_never_missed_2y (43) | lines "high risk based on market prediction of economic scenario" | undated (an outside model's flag); > active lines in 48% | num | fine; meaning loose (note) | LEAK-38 |
| ratio_max_to_sum_amount_due (44) | ratio, 0.06-1 | yes | num | fine | |
| n_mortgages_missed_two_payments (45) | count; `na` 56% | yes | num | fine | |
| n_auto_loans_missed_two_payments (46) | count | yes | num | fine | |
| product (47) | card applied for: C charge, L lending | yes | category, decoded to words | fine | CLEAN-12 |
| dropped: index, application_key | row number; competition application number | | dropped as identifiers; key no checked order | fine | CLEAN-3 |
| target Default | 3 cumulative missed payments within 12 months | T12 | No/Yes, Yes = event | fine | CLEAN-25 |

Missing codes: every column uses one code only (builder's exploration), so mapping `missing`, `na`, `N/A` to NaN loses nothing
(CLEAN-10). No training weight, so LEAK-41 / probe 22 do not apply. The task is random, so no
`splits_feature_missing_in_test`; the missing shares by key tenth move by at most 9 points.

**Problems, ranked**

1. **The dictionary's meaning fails on the data for several masked columns, and the shipped names state it as fact
   (question for the curator; CLEAN-1, feeds the provenance issue PROV-3).** Evidence:
   `credit_on_cards_missed_one_payment` is filled and > 0 for 20,882 of the 22,180 applicants whose
   `days_since_last_missed_payment` = never, and exceeds `total_credit_accepted_lines` in 40,344 of 68,576 rows (58.8%);
   `utilization_cards_missed_payment_6m` is filled for 20,350 never-missed rows and for 36,839 rows whose last missed
   payment is more than 183 days old; looser: `n_cards_tenure_2y` > `n_active_lines` in 30.7%,
   `n_high_risk_lines_never_missed_2y` > `n_active_lines` in 48.3%. By contrast the structural pairs that the
   dictionary implies hold exactly (min <= max revolving credit, max revolving <= max lines, revolving full <= cards
   full <= lines full, oldest revolving <= oldest card <= oldest line, auto/education tenure <= oldest line: 0
   violations each), so the masked columns are not shuffled wholesale; the two columns above simply do not mean what
   the dictionary says (or the masking altered them). No leak follows: nothing here points past T0. Options:
   (A) keep the names, add a curation note listing these contradictions (mildest; recommended);
   (B) rename the two contradicted columns to neutral names (e.g. `mvar9_credit_on_cards`, `mvar24_utilization`) so
   no name asserts a meaning the data refutes; (C) cite them in the provenance issue as one more mark of masked or
   perturbed rows (no change to the definition).

2. **`dues_collected_after_default` passes the conditional test: keep, and replace "cannot be ruled out" with the
   numbers (LEAK-10 / LEAK-38).** A LightGBM fit without it (5-fold out-of-fold) split into risk deciles: within
   every decile the rows with the column filled default at the rate the other features predict (decile 0: 166 filled,
   0.0% vs 0.6% empty; decile 5: 20.9% vs 21.3%; decile 9: 74.5% vs 72.2%; the largest gap 2.9 points, decile 8). A
   collection after an in-window default would show up as filled rows defaulting far above their prediction,
   above all in the low-risk deciles; it does not. It is also never filled for an applicant with no derogatory at all
   (severity 0, stress index 0, never missed: 0 of 18,229 rows), as a pre-application bureau field should be. So
   issue 4 of the draft has a measured answer: keep, with the note updated.

3. **`annual_income` = 990,999,999 on 3 rows (question; CLEAN-10/11).** All three are charge-card applicants without a
   credit score, all defaulted; the value sits off the 247.751 grid that 95% of incomes follow and reads as a
   filler. Options: (A) set the three to missing (CLEAN-11, an implausible value becomes missing, rows stay);
   (B) keep as recorded with the existing note. Negligible effect on any score either way; A is the expert state.
   The other 23 incomes above 10 million sit on the grid and stay as unusual values.

4. **`card_payments_previous_year` missingness steps along the application number (note only).** 17.8% and 14.9% in
   the first two key tenths, 8.6-9.6% in the other eight. Under the random split this is no defect; it is one more
   sign that the key orders batches recorded differently, worth one clause in the time basis next to the
   product runs.

5. **Minor notes, no action:** `utilization_cards_missed_payment_6m` has 806 values above 500% (to 27,867) with a
   default rate that falls above 200%, possibly a second scale inside the column (CLEAN-21), not separable from the
   data; `days_since_last_missed_payment` 30386 = never is kept correctly as a meaningful code; `annual_income` 0
   (2,073 rows, 10.4% default, mostly lending cards) is plausible for students in the competition's story and stays.

Nothing found that requires a column to leave.

</details>

<details><summary>Split audit</summary>

**Split audit: cobranded_credit_card_default (split-auditor, 2026-11-30)**

The shipped frame is shuffled against the key: Spearman of shipped position vs key position -0.005, so no row-order leak in the shipped data.

**Verdict: wrong, small fix**

The regime family is right (a forced split over the rows: no date, the 12-month label cannot be placed on the key). But the shipped random split ignores a unit the data rebuilds: **the same applicant applying twice** (130 to 171 pairs, about 0.4% of rows). The label travels with the link, and the random 3-fold split puts about two in three pairs across train and test. Several reasons in the `Time basis:` line are also refuted by the data, and the key is checked as a time order at short range. So the tree reaches a grouped leaf (`L-FORCED.groups`, grouped by the rebuilt applicant), not `L-FORCED.random`. The mildest fix is a `grouping` on the rebuilt applicant, keeping every row. The effect on the overall score is nil, so this is about honesty, not size.

**Tree walk (SPLIT-36)**

| Question | Answer | Read from |
|---|---|---|
| Type | Database Snapshot (record) | record tags |
| `[DB.meets]` | New cases that arrive one by one → **Order and windows step** (time key: an order rebuilt from `application_key`) | use case: "underwrites each application when it arrives" |
| `[ORDER.order]` | **Disputed.** The builder answers no. I find the key checked as a time order at short range: among repeat applicants, the later-numbered application has the higher enquiry score in 110 of 117 pairs where it differs (median +1.03; the first application's bureau pull shows in the second), and its credit score is lower in 90% (median -3). Repeats also crowd at short key distances (≥44 of 47 equal: 127 pairs within 300 numbers, 41 within 301-5,000, 3 beyond 5,000). A batch order without time would give the enquiry direction 50/50. It is not checked over the whole range, and the unlabelled evaluation file (keys 570,075+) looks like the start of the training range, not its end (below). This is a judgement call for the curator (SPLIT-22). | repeat pairs, key drift |
| If yes: `[ORDER.windows]` | The source gives no window length or refit cadence. The 12-month label delay cannot be placed on the key because its time span is unknown, so the gap rules cannot be met. A person sets these (Who answers #2), or allows the no-gap exception `[ORDER.exception]`. The agent answers no → Forced step. | splits.md gap rules |
| `[FORCED.test]` | If the key counts as an order: **flat for LightGBM** on the SPLIT-32 protocol (below). A partial reading: no foundation model was run (needs a GPU). If it does not count: nothing measurable. | SPLIT-32 protocol run |
| `[FORCED.reason]` | No person's reason. SPLIT-32 (2) asks the review to reason about `AssumedStationaryRelation`, and the time basis does not. The precedents home_credit_default_risk and give_me_some_credit both carry "Not taken as stationary (Andrej, 2026-11-18)": a 12-month credit outcome moves with the credit climate. Recommend not stationary. A flat LightGBM reading could be offered as `StationaryRelation` only after the foundation-model run. | precedents |
| `[FORCED.risk]` | Agent answers no. Flag it: credit default is a domain where a later shift is likely. | |
| `[FORCED.groups]` | **Yes: the unit the use case meets new is the applicant, rebuilt by a calibrated link (LEAK-43 tests below).** One row per applicant except the repeat pairs. | link tests |
| Leaf | **`L-FORCED.groups`** (`ForcedGroupedFromTemporal`, grouped by the rebuilt applicant). With a signed-off flat reading it would be `L-FORCED.flat-unit`, also grouped by applicant. With a no-gap exception: `L-ORDER.exception` on the key. | |

Shipped: `L-FORCED.random`, `ForcedIIDFromTemporal`, 3 repeats x 3 folds. This is a different leaf, so it is a finding for the curator.

**Problems, ranked**

**1. Repeat applicants on both sides of the split (LEAK-42 Must, LEAK-43, SPLIT-24; entity leakage)**

These are not the exact copies the definition drops. They are pairs of full bureau files (≥20 features present) that agree on 44 to 46 of the 47 features. What differs is the enquiry score (in 134 pairs), the credit score (82), the product (49: 21 went from charge card to lending card, 17 from lending card to charge card), income (38) and property value (7).

**Is the link real?** Lag scan of full files, pairs within 300 application numbers compared with lags 20,001-20,300 (same structure, chance):

| features equal (of 47) | pairs within 300 | pairs at chance lags |
|---|---|---|
| ≥46 | 28 | 0 |
| ≥45 | 91 | 0 |
| ≥44 | 130 | 0 |
| ≥42 | 143 | 0 |
| ≥38 | 156 | 12 |

A blocked scan over every gap (blocks on stable bureau-history columns) finds 171 pairs with ≥44 equal: 127 within 300 numbers, 41 within 301-5,000 and 3 beyond 5,000. Among pairs that match on a block at gaps over 5,000, only 3 of about 33,000 reach ≥44 equal features.

**Does the label travel?** In the 130 pairs (≥44 equal, within 300), the labels agree in 96.2% of pairs. A model fit with the pairs grouped predicts 74.5% agreement from the features, and shuffled labels give 62.9%. At longer gaps agreement is 90.9%.

**Is there an order?** Yes: the enquiry-score direction above. The later application is a second, real application (often for the other card), not a re-typed form. This contradicts the competition's "a resident can submit only a single application form".

**Effect** (LightGBM, 3x3 CV, 141 pairs with ≥43 equal grouped):

| split | ROC AUC, all rows | ROC AUC, linked rows |
|---|---|---|
| random | 0.8403 | 0.871 |
| grouped by pair | 0.8403 | 0.841 |

In-context and nearest-neighbour methods read the partner's label most directly; the leak probe's 1-NN agreement is 0.737 against 0.629 by chance. At the second application, the first one's 12-month outcome is not yet known, so the partner's label in training is information a deployed model never has.

**Verdict and remedy:** LEAK-42 verdict 2 (entity fix): several observations of one unit, each with its own label, are grouped. This is the mildest fix:

- Link rows with ≥44 of 47 features equal and ≥20 present, at any gap, by connected components (171 pairs, about 340 rows).
- Declare a `grouping` on that applicant id, `ForcedGroupedFromTemporal`, leaf `L-FORCED.groups`.

Dropping the later application is the alternative (LEAK-42 verdict 4 style). It loses real labelled applications and is not needed. The rebuilt key is a calibrated link, so it is the curator's call (LEAK-42: "a key rebuilt from the features is a discussion point").

**2. `[ORDER.order]`: the key is checked as a time order at short range (SPLIT-22, SPLIT-8, SPLIT-36)**

The builder answered no. The repeat-pair direction above is evidence that only a time order explains, and it is independent of the key. Against a global order:

- Feature drift along the key does not continue into the later key blocks. A model of key rank from the features (OOF correlation 0.26) puts the leaderboard file (keys 350,053-375,052) at 0.50 and the evaluation file (570,075-595,074) at 0.464, the level of training tenths 0-1.
- Adversarial ROC AUC, random training rows against the leaderboard: 0.52; against the evaluation file: 0.66.
- The evaluation file's charge-card share (0.58) and enquiry score (0.94) match the first training tenths.

So the key is time-ordered among an applicant's applications, but the applicant mix moves non-monotonically, or the three files come from separately numbered streams.

Options for the curator:

- **A. (recommended)** Keep the forced family: `Time: Inferred` at short range only. The 12-month gap cannot be placed on the key. Group by applicant (problem 1).
- **B.** Accept the key as an arrival order and allow the no-gap exception: `L-ORDER.exception`, for example 5 windows of 10% (keys' tenths 5-9; the oldest train holds 50%). Every training side would then hold applications whose 12-month outcome is still open at the window's start.
- **C.** `ForcedGroupedFromTemporal` on key periods.

Measured cost of B and C against random: forward-on-key ROC AUC 0.833/0.834/0.826 vs random-CV 0.834/0.837/0.825 on tenths 7-9 (builder, re-read). Contiguous-block grouped 5-fold vs random: 0.8407-0.8409 vs 0.8415, log loss 0.4057-0.4060 vs 0.4051. The alternatives rank almost identically, so the choice is about what the time basis claims, not the scores.

**3. The `Time basis:` line's reasons are partly refuted (SPLIT-32, SPLIT-22)**

**"The rise follows the share of charge cards ... within the charge cards 30.5% to 33.5% with no trend": refuted.** Logistic default ~ key rank:

| products | coefficient | p |
|---|---|---|
| within charge cards | +0.113 | 0.0006 |
| within lending cards (8.6% → 15.5%) | +0.42 | 7e-11 |
| all, product-adjusted | +0.18 | 2e-9 |

The default rate by product alone still rises from -1.9 to +2.5 points.

**"A model fit on random folds leaves no trend in its residuals (within 0.7 points)": the size about holds** (-0.7 to +0.9 points, the newest three tenths +0.5, +0.7, +0.9). **But the trend is there:** the rank coefficient given the OOF logit is +0.109, p 0.0014.

**"Features predict key half at AUC 0.574": higher with a larger LightGBM, 0.62.** Within product it is 0.60. The enquiry score rises steadily within both products (lending cards 0.67 → 1.17, charge cards 1.03 → 1.27 over the tenths).

**"Tenures that do not grow along it": holds but is weak.** Median tenure of the oldest card falls 2,920 → 2,555. Over an unknown span of perhaps months, a time order would move tenures by less than their noise, so this cannot reject one.

**"Log loss 0.008 to 0.011 worse forward (2 to 3 SE)": design-dependent, not the SPLIT-32 reading.** On the protocol (test half of the tenth; forward on all earlier rows; contemporaneous on the other half filled up from earlier rows; 5 seeds; regularised LightGBM):

| tenth | ROC AUC gap (sd, floor) | log loss gap (sd, floor) |
|---|---|---|
| 7 | +0.0007 (0.0004, 0.0033) | +0.0004 (0.0004, 0.0015) |
| 8 | -0.0003 (0.0006, 0.0033) | -0.0002 (0.0007, 0.0015) |
| 9 | +0.0002 (0.0009, 0.0033) | +0.0002 (0.0007, 0.0015) |

The mean gap is +0.0002 ROC AUC and +0.0001 log loss: flat for LightGBM. The class share moves from 21.8% to 27.8%, a factor of 1.27, under the factor of 2. The builder's figures come from 4,000-row training sides on both arms. The foundation-model run is missing, so the reading is partial.

**Missing:** the SPLIT-32 (2) reasoning on `AssumedStationaryRelation`, with the precedents (home_credit_default_risk, give_me_some_credit: "Not taken as stationary (Andrej, 2026-11-18)"). Also missing: the repeat-applicant finding and the share of test rows with a partner in training.

**Remedy:** rewrite the line: the key's order checked at short range, the default rise only partly product mix, the protocol reading, the ASR reasoning with a recommendation of not stationary, and the grouping.

**4. Notes (no change needed)**

- **Local batches along the key** (product runs: next-row match 0.71 vs 0.54; residual lag-1 autocorrelation +0.005 overall and +0.017 within lending cards; time probe `order_drift`, next-row label match 0.646 vs 0.629): random vs contiguous-block CV costs about 0.0007 ROC AUC. Natural, and the share is in the notes.
- **The 16 exact re-entries dropped (`REENTRY_GAP=300`)** are confirmed: zero rows with all 47 features equal remain within 300 numbers. Thin-file look-alikes far apart are natural (LEAK-42 verdict 1).
- **The time probe ran on an earlier build (79,956 rows).** Re-run on the current 79,984 rows: same result (raw order p 3.5e-35, size 0.032, `order_drift`).
- **The split's size is right.** 3x3 CV for 79,984 rows (SPLIT-33). No temporal floor or window checks apply to the shipped regime.

**What I did not run**

- The foundation-model arm of the stationary-relation test (TabPFN on a GPU). It is needed before a flat reading could be offered as `StationaryRelation`.
- The repeat-pair linking is a lower bound. Pairs that differ in all three blocking column pairs, or in more than 3 features, are not counted.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: cobranded_credit_card_default (2026-11-30)**

Role: a credit-risk modeller and underwriting-strategy owner at a card issuer, who builds application scorecards
and sets the accept/decline cut-off for new card applications. Nothing was run. The numbers below
come from the builder's runs and the competition files.

**Verdict**

**Fit: approximate (I agree with the definition).** One row is one application, scored at submission from the form
and a bureau pull, and the label is a 12-month performance flag. That is exactly how I build an application
scorecard. But I could not validate it the way I must before using it: there is no application date, so there is no
out-of-time sample. The population also does not look like a real card book (24.6% bad overall, 32% for charge-card
applicants against 11% for lending-card applicants), and the masked rows come from an unstated source.

**Metric: does it score my decision? Yes, with one labelling fix.** I would pick the model by ROC AUC (Gini =
2·AUC − 1), which is what scorecard teams report. The competition's budget score is not closer to my decision, because
its payoffs are not a credit P&L. `Metric.stand_in` is the wrong origin label, though (gap 5 below).

**The five questions**

**1. Would I have these inputs at the moment of the prediction?**

- **Available at T0:** all 47 features. They are the application form (product, income, years at address) and
  standard bureau attributes (score, enquiries, limits, balances, utilisation, tenures, missed-payment counts,
  derogatories, collections, a stress index). Nothing in the dictionary is dated after the application.
- **`dues_collected_after_default` (mvar11):** I read it as a bureau collection-trade amount from past defaults. That
  kind of attribute is a normal scorecard input (collections and charge-offs are core FICO / bureau-attribute
  inputs). Its link to the past default severities (filled for 28,692 of 42,626 rows with a severity) fits that
  reading. Its default rate is 37.7% when filled against 14.3% when empty, far from near-certain, so it does not look
  like a collection on this card after T0. Dropping it costs ROC AUC 0.0006 (0.8407 to 0.8401). Keep it with the note
  (LEAK-10 handled as written). This is issue 4: keep.
- **`n_high_risk_lines_never_missed_2y` (mvar43):** "high risk based on market prediction of economic scenario". This
  is an odd vendor overlay, but it is still a T0 attribute. Not a leak.
- **`days_since_last_missed_payment` = 30386:** the bureau's standard "never" sentinel. Keeping it as recorded is
  correct; a tree model handles it, and so does a binned scorecard.
- **Inputs I would always have that are missing** (ranked by how much they matter to me):
  1. The **requested or assigned credit limit** and any exposure figure. Without them I cannot turn a PD into an
     expected loss, so the dataset can only answer "who defaults", not "how much do I lose".
  2. **Existing relationship with the issuer** (on-us accounts, payment history with us). For a co-brand launch this
     is often the strongest variable.
  3. **Employment status and time in job, housing status (own or rent), age** where the law allows it. Housing is
     partly covered by `property_value`.
  4. **Co-brand partner data** (the store's loyalty or spend history), which is why a co-brand exists, and the
     application channel.

  These gaps make the task harder than mine, not invalid. They are typical of a masked competition release.

**2. Is the target what I act on?**

The target is "missed cumulative 3 payments across all open trades within 12 months". It is a **bureau-level** bad
flag, not a bad flag on my own account (for example 90+ DPD or charge-off on this card).

- **It is a proxy, but a standard one for through-the-door modelling.** Generic bureau scores define bad on any trade
  over a fixed window (FICO: 90+ DPD on any trade within 24 months). A bureau-level flag also exists for declined
  applicants. That explains why the file holds every applicant with an outcome and needs no reject inference. It is
  also why the dataset rightly carries no `Selection Bias` marker (compare lt_vehicle_loan_default_prediction under
  USE-8).
- **"Cumulative 3 across all trades" is looser than 90+ DPD on one account.** One 30-day slip on each of three cards
  counts as bad. The flag therefore leans toward broad delinquency rather than loss.
- **Horizon:** 12 months is inside the usual 12-24 month performance window for cards.
- **Output I want:** a **probability**. The scorecard rank-orders applicants, and the cut-off is set afterwards from
  strategy, bad-rate appetite and approval-rate targets. Pricing and limit assignment need a calibrated PD as well,
  but this release cannot support calibration (question 4).

Under USE-5 the label is the right quantity at the right resolution for an application decision, with a
broader-than-own-book definition. It does not make the fit worse than approximate.

**3. Does one row match one decision, and is the test data what I would face?**

- **One row:** one application = one accept/decline decision (USE-1, USE-11: the first and only application per
  resident, so IID without grouping). Dropping 16 re-entered forms within 300 key numbers is right. A re-keyed form
  is one decision. Keeping the thin-file coincidences 4k-60k numbers apart is also right.
- **Test data:** I face **next quarter's applicants**. Every validation I have signed off was out-of-time: a later
  application window held back, as model-risk guidance expects (OCC 2011-12 / SR 11-7 outcomes analysis; Siddiqi,
  *Credit Risk Scorecards*, 2017). A random split of undated applications cannot show that. The Weighed factors of
  `use_case.md` say exactly this ("a credit model scores future applicants, so a random split of undated applications
  stays approximate").
- **What the builder measured** on the key as if it were time order (forward against random, newest three tenths):

  | Tenth | AUC forward | AUC random | Log loss forward | Log loss random |
  |---|---|---|---|---|
  | 7 | 0.833 | 0.834 | 0.427 | 0.426 |
  | 8 | 0.834 | 0.837 | 0.423 | 0.419 |
  | 9 | 0.826 | 0.825 | 0.442 | 0.443 |

  Ranking holds. The default rate drifts upward (21.8% to 27.8%), which is the usual population-shift pattern: rank
  order is stable while the bad rate moves. If the key is time order, the random split overstates calibration and
  understates nothing that matters for the ranking. This is a reason to accept the forced random split (issue 2 A)
  with the gap named, not a reason to reject.
- **The competition itself tested on later key blocks** (leaderboard 350053-375052, evaluation 570075-595074, after
  training 230032-310031), and those files have no labels. That looks like an OOT design by the organisers. It also
  explains why their story says "applications submitted": the hold-outs were probably later intakes. This is no proof
  that the key is time; it is a hint. I record it so the curator weighs it in issue 2 (option D sign-off).

**4. Would I use this model? What would make me trust or distrust it?**

- **Trust:**
  - The features are the bureau attributes I know, and the dictionary is coherent.
  - The monotonic risk patterns are right: income levels 39.7% bad at the lowest band to 16.8% at the highest;
    missing score 37.2% against 24.0%; "never missed" sentinel 9.7%.
  - Credit score alone reaches ROC AUC 0.770 and the full model 0.84. That is a typical gap between a generic bureau
    score and a custom application scorecard.
- **Distrust:**
  1. **Bad rate 24.6%** is far above any prime or near-prime card book (single-digit 12-month bad rates). This
     sample is either bad-enriched (common in competition and development samples) or not a real book. Calibration
     on this data says nothing about any real portfolio.
  2. **Risk by product looks inverted.** Charge-card applicants are 32.0% bad against 11.1% for lending-card
     applicants. In practice charge products go to the stronger, affluent segment. A pay-in-full rule makes
     "missed payment" easier on a charge card, but this label counts misses across all trades, so that does not
     explain the gap. Either the product labels were masked or swapped, or the rows were sampled by product with
     different enrichment. In both cases the product mix carries the key-order drift.
  3. **Masked income** (multiples of 24,775.1, a cap at 990,999,999) and an invented story (Tabz / Ivyleague /
     Banco) with no stated origin of the rows.
- **Would I deploy it? No.** As a development sample I would use my own booked and through-the-door data.
- **As a benchmark of the scorecard task (rank applicants by 12-month bad from application and bureau data)? Yes.** The
  ranking problem is real and well posed. Its gaps (population realism, no OOT) belong in `fit_reason`, as they are
  now. This is issue 3: keep, fit approximate.

**5. Does the declared metric score my decision?**

**ROC AUC: yes for model selection (MET-1, MET-8).** I choose between candidate scorecards by Gini / AUC (and KS) on
the hold-out, because the cut-off is set afterwards and moves with risk appetite, the marketing budget and the
economic cycle. A metric that holds for every cut-off and class prior is the right one for picking the model (MET-8,
Provost et al. 1998). Class imbalance is no argument for PR AUC here (MET-9). AUC is also immune to the bad
enrichment of distrust point 1, while log loss would score calibration to a sample rate that no real book has.

**The competition's budget score does not score my decision any better.** From `Evaluation criteria.docx`:

| | Predicted no default | Predicted default |
|---|---|---|
| Actual no default | +100 points, $5 | 0 points, $10 |
| Actual default | −50 points, $10 | +100 points, $10 |

- **The payoffs are not a credit P&L.** A declined applicant earns the bank nothing, yet a correctly predicted default
  earns +100, as much as a good account booked. A missed default costs only −50, half the value of a good account.
  Without the budget this puts the break-even PD at **0.40** (100 − 150p = 100p). With the budget, per dollar, a
  default label beats a good one above p ≈ **0.45** (p² + 4p − 2 = 0). A real card cut-off sits at a few percent PD,
  because the loss on a charged-off balance is many times the annual profit of a good account. The matrix is a
  campus-game rubric, and the final ranking was 30% judged on "approach".
- **What the score measures on this data.** With $2 per row the budget runs out at about the lowest-risk 38% (builder:
  processed share 0.375-0.384), long before default labels pay off. So the score reduces to 100·goods − 50·bads among
  the lowest-risk ~38%, which is roughly the bad rate at a fixed approval rate of 38%. "Bad rate at the target
  approval rate" is a quantity I do look at. But 38% is the budget's artefact, not anybody's approval rate (co-brand
  approval rates are typically higher).
- **It resolves models less well.** Builder's 5-fold numbers (score per row): LightGBM 36.10 (sd 0.05), logistic
  regression 35.87 (sd 0.19), small LightGBM 35.46 (sd 0.13), credit score alone 33.81 (sd 0.12). Its ranking agrees
  with AUC on four models, but the LightGBM-to-logistic gap is only about 1-2 SD against about 5 SD in AUC
  (0.8406 vs 0.8324, sd 0.0017).

**Metric I would use:** `roc_auc`. As a secondary report only, not to declare: the bad rate (or precision on
non-default) in the lowest-risk share. I would not declare `cost_matrix` from this rubric. MET-7 holds that the costs
are the use case, but here the costs contradict the use case.

**Gaps between the dataset and the real decision (ranked by how much they change the task)**

1. **No out-of-time test.** Undated rows and a forced random split. The rank order looks stable along the key (table
   above), and calibration drifts (log loss forward 2-3 SE worse in the builder's within-tenth reading). This is
   structural and cannot be fixed. It belongs in `fit_reason`, as it already is.
2. **The population is not a real book.** 24.6% bad, inverted product risk, masked income, unknown origin of the rows.
   It limits what any calibration-based metric can mean. It does not touch the ranking task. Keep it named in
   `fit_reason`; worth adding the inverted product risk as a fact.
3. **The label is a bureau-level, cumulative-3-misses flag over all trades**, not a bad flag on my own account. It is
   a standard through-the-door proxy (USE-5), looser than 90+ DPD. A clause would help the reader.
4. **Missing standard application inputs:** requested or assigned limit and exposure, on-us relationship, employment,
   housing, partner spend. This makes the task harder than reality; it is no validity gap.
5. **Metric origin label.** The source metric can be computed per fold (the builder did, with the budget scaled to $2
   per row). MET-11's `stand_in` covers a source metric that cannot be computed on our data, which is not the case
   here.

**What an expert would change**

- **Metric (issue 1):** keep `roc_auc`, as option B does, but declare it as a MET-11 **`context`** metric with the
  competition's budget score named as an overruled original (MET-4, the lesser-standing clause). Reason: the rubric's
  payoffs (+100 for a correctly predicted default, −50 for a missed one) put the break-even PD at about 0.40, which no
  credit P&L supports. On our folds the score reduces to precision at a 38% approval rate set by the budget, and it
  separates models by about 1-2 SD where AUC separates them by about 5. Option A (a library budget metric under MET-13)
  would put a game rubric into the benchmark. MET-10's "new kind of score" factor counts for A, but less than the
  rubric's distance from the decision counts against it. If the curator wants a fixed-approval-rate score, a plain
  `precision_at_k` on non-default at k = the lowest 38% (option C) is the honest version. I would still pick B.
- **`fit_reason`:** add one clause on the label ("a bureau-level flag of 3 missed payments across all trades, not
  default on the card itself") and one fact on the population (charge-card applicants 32% bad against 11% for
  lending-card applicants, the reverse of usual practice). Both are part of what makes the fit approximate.
- **Split (issue 2):** A, forced random, with the human sign-off (D). Add to the time basis that the competition held
  out later key blocks, a hint, not proof, that the key follows intake.
- **mvar11 (issue 4):** keep. Bureau collections before T0 are a standard input, and the measured gain is 0.0006 AUC.
- **Provenance (issue 3):** keep, with the fit approximate. The ranking task survives every doubt about where the
  rows come from.

**Sources**

- Competition files at prakharpartha/AmEx--Analyse-This-2018 @496b92fe: `Evaluation criteria.docx`
  (the payoff table, the $50,000 budget, evaluation in submission order, and 20/50/30 final weighting with 30% for
  "approach"), `Data_Dictionary.csv`, and the key ranges of the training, leaderboard and evaluation files.
- The builder's report and runs (metric comparison, mvar11 drop, forward vs contemporaneous by key tenth, key
  drift, product shares), and the record's screening note (product default 32.0% / 11.1%).
- Domain practice, from professional knowledge, not fetched in this session:
  - Siddiqi, *Credit Risk Scorecards* (2nd ed., 2017): performance windows, bad definitions, out-of-time validation,
    Gini/KS for model choice.
  - Thomas, Crook and Edelman, *Credit Scoring and Its Applications* (2017).
  - FICO's bad definition: 90+ DPD on any trade within 24 months.
  - OCC 2011-12 / Fed SR 11-7: outcomes analysis on hold-out and out-of-time samples.
- Rules cited: USE-1, USE-5, USE-8, USE-11, the Weighed factors of `use_case.md` (random split of undated
  applications stays approximate); LEAK-10; MET-1, MET-4, MET-7, MET-8, MET-9, MET-10, MET-11, MET-13.

</details>

<details><summary>Blind review</summary>

**Blind review: cobranded_credit_card_default**

**Verdict**

Include with changes. The task itself is fine: a real underwriting problem, 80k rows, and real signal with headroom. Two things must be settled before it ships. First, the source chain and licence: this is American Express campus-competition data, re-hosted by a Kaggle aggregator, and I found no licence from the owner. Second, the remaining duplicate rows and the sentinel values need a decision.

**What the data is**

The Kaggle page (thedevastator, "Co-Branded Credit Card Defaults") credits a data.world upload by Amit Kishore. data.world's open community has been retired, so that copy can no longer be reached. The table itself is the training file of **American Express "Campus Analyze This" 2018**. The columns are `application_key`, `mvar1`-`mvar47` and `default_ind`, with 80,000 rows. Competitor repositories on GitHub carry the problem statement, the evaluation criteria and `Data_Dictionary.csv` (for example sudhanshusks/Data_Analyze-American_Express-, chiragbhattad/Analyze_This_2018). The prepared column names match that dictionary one to one, e.g. mvar1 = credit-worthiness score, mvar14 = annual income, mvar47 = product (C = Charge, L = Lending).

Use case, from the problem statement: "Banco has provided you with the customer application and bureau data with the default tagging i.e., if a customer has missed cumulative of 3 payments across all open trades, his default indicator is 1 else 0. Data consists of independent variables at the time T0 and the actual performance ... after 12 months i.e., at time T12."

- **Who predicts, when, for what decision:** the card issuer, at application time, decides whether to underwrite. This is a real and standard use, and every feature is application or bureau data at T0.

**Concerns, most to least serious**

**1. Provenance and licence are not clean**

**Evidence**
- The data was made for a corporate recruiting competition. The evaluation PDF is stamped "AXP Internal" and dated 9/24/2018.
- The background story is fiction: "Tabz Departmental Store", "Banco", "Ivyleague University".
- I found no licence or redistribution grant from American Express. The Kaggle copy is third-hand (AmEx → data.world user → thedevastator).
- The Kaggle description, as search engines summarise it, gets the columns wrong. It says mvar1 is age and mvar12/mvar14 count card uses over 6/12 months. The AmEx dictionary says mvar1 is a credit score and mvar14 is annual income. The aggregator's page is not a reliable description of this data.

**Change**
- Cite the AmEx 2018 Analyze This problem statement and data dictionary as the source, not the Kaggle mirror.
- Settle the licence before shipping. If no redistribution right can be found, exclude.

**2. Real or simulated is unverifiable; the values are clearly transformed**

**Evidence**
- `annual_income` is heaped on fixed multiples of 99,100:
  - 29,730 = 0.3×; 42,613 = 0.43×; 89,190 = 0.9×; 123,875 = 1.25×; 198,200 = 2×; 247,750 = 2.5×.
  - The top 8 values cover about 54% of rows.
  - 2,073 rows have income 0, and there are sentinel-like values up to 990,999,999.
- `credit_score` runs from 1493 to 1950, not a standard scale.
- Utilisation columns go far past 100%:
  - `utilization_lines_opened_2y`: 52.7% of rows above 100, median 3976.
  - `utilization_cards_opened_1y`: 40%.
  - `utilization_cards_missed_payment_6m` reaches 27,867.
- The structural checks all hold, with 0 violations: oldest card tenure ≤ oldest line tenure; max revolving credit ≥ min revolving credit; full-limit cards ≤ full-limit lines.
- The signal looks like real credit data: a monotone score effect and AUC 0.77 for the score alone.

**Reading:** most likely real bureau data, masked by scaling and binning, but nothing public says so.

**Change**
- State in the record that the values are masked and that the source does not document their units.
- Leave the out-of-range values as they are. They are the source's encoding, and correcting them would be guessing.

**3. Sentinels and duplicates**

**Sentinels**
- `days_since_last_missed_payment` = 30386 (about 83 years) in 27.7% of rows. This is evidently "never missed".
- 0 appears in a further 20.5% of rows.
- 97 distinct values in all, binned on roughly monthly steps.
- Tree models handle this; linear and neural models are distorted by it.
- **Change:** either document 30386 as a "never" code, or set it to missing and add an indicator. Same for `annual_income` = 990,999,999 (and possibly 0).

**Duplicates**
- The raw file has 43 duplicate feature rows, after excluding the key. The prepared table drops 16 rows (80,000 → 79,984) but keeps 15 groups of identical feature vectors (42 rows). One group has conflicting labels.
- The duplicates come in consecutive `application_key` runs (e.g. 270348/270349/270350), so they look like double submissions. The source says "A resident of the city can submit only a single application form".
- At 0.05% of rows the effect on scores is negligible, but the preparation is inconsistent.
- **Change:** drop all exact feature duplicates and the conflicting group.

**4. Split: IID is acceptable, but the key carries a drift**

**Evidence**
- `application_key` is a running number, 230032-310031. It is dropped from the prepared table, which is correct.
- Default rate by key decile, from first to last: 0.218, 0.214, 0.219, 0.256, 0.258, 0.243, 0.254, 0.264, 0.258, 0.278.
- On its own the key gives an AUC of 0.53.
- The source does not say the key is time-ordered. The competition's own leaderboard and evaluation sets are separate unlabelled files, so the competition split is unknown.

**Change**
- IID is defensible, since no date is published.
- Mention the drift. If the key is believed to be in application order, a key-ordered holdout would be the more honest split.

**5. Signal and headroom: fine, modest model spread**

Results, 3-fold stratified CV, my run:

| Model | AUC |
|---|---|
| LightGBM | 0.840 |
| Logistic regression on log-transformed features + missing indicators | 0.835 |
| `credit_score` alone | 0.770 |
| Missingness pattern alone | 0.735 |

- Feature importance by gain: `credit_score` 40%, then `min_credit_revolving_cards` 11%, `product` 7%.
- Default rate is 24.6% overall: 32.0% for charge-card applicants vs 11.1% for lending-card applicants.
- Not trivial, and big enough to score.
- The gap between a tuned GBDT and logistic regression is small (0.005 AUC), so the dataset will separate methods only weakly.
- Missingness is informative (thin bureau files), as expected, and not a leak.

**6. Leakage: none found**

- All features are described as bureau or application values at T0.
- Delinquency-history columns (`n_lines_delinquent`, `days_since_last_missed_payment`, `default_severity_*`) are pre-application bureau history, which an underwriter legitimately holds.
- The label is "missed 3 payments across all open trades" over the next 12 months. That is a bureau outcome, so it exists for every applicant regardless of approval, and there is no reject-inference gap.
- No feature is suspiciously strong: the best single feature has AUC 0.77.

**7. Preparation details**

- `product` is categorical (charge card / lending card) and `Default` is categorical (No / Yes). Both are fine.
- Missing values are kept as NaN, which is right: the raw markers `missing`, `na`, `N/A` were mapped.
- `annual_income` is int64 with no NaN. The raw file has no missing income either, but it contains the 0 and 990,999,999 codes; see concern 3.
- Metric: the competition used a custom cost-ordered score. ROC AUC or log loss is a reasonable stand-in for a benchmark.
- `task.md` names no training weight, so there was nothing to check there.

**What I could not check**

- The Kaggle page itself: it renders only its title to my fetcher, and the API returns 404 without login. Its licence label and file list are therefore unseen. I did not use the Kaggle credentials on this machine.
- The data.world original, which is retired.
- Any statement from American Express on whether the data is real or simulated, or on redistribution rights.
- Whether `application_key` is time-ordered.
- I matched the prepared rows to the raw file only approximately, on 4 columns. The 16 dropped rows appear to be duplicates of adjacent keys, but I did not confirm all 16.

</details>

<details><summary>Task gamer</summary>

**Task gamer: cobranded_credit_card_default**

**Verdict:** No exploit found. Nothing I tried beat the honest LightGBM (ROC AUC 0.8390, range 0.8354-0.8428 over 9 splits) by more than run-to-run noise (about 0.0005). The best result was +0.0001.

**Exploits, ranked by gain**

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Exact copies across the split: use the training label when a test row's full feature vector matches one | 0.8390 (9 splits) | 0.8390 | +0.0000 to +0.0001 (9-15 test rows matched per split) | Partly (a repeat applicant would be in history) | None needed. Optional: dedupe the 42 copy rows (15 groups) |
| 2 | Add format features (missing flags, last digit, whole-number flag) to the full model | 0.8393 (3 splits) | 0.8385 | -0.0012 to 0.0000 | n/a | None |
| 3 | Row position as a feature | 0.8390 | 0.8385 | -0.0011 to 0.0000 | No | None (no signal) |

No flaw hurts an honest model. Dropping the 2% or 5% of training rows with the highest out-of-fold loss lowered the score on all 3 splits tested (0.8354/0.8413/0.8412 fell to 0.8347/0.8393/0.8400 at 2% and 0.8337/0.8394/0.8389 at 5%). Separate models per `product` were also worse (0.8319/0.8374/0.8388).

**Mechanisms and numbers**

- **Honest baseline.** Untuned LightGBM on the participant features, scored with the task's metric, gives 0.8354, 0.8413, 0.8412, 0.8428, 0.8368, 0.8372, 0.8398, 0.8378 and 0.8390 (mean 0.8390). With a random column added the mean is 0.8387, so differences under about 0.0005 are noise.
- **Copies.** 42 rows form 15 groups with the same feature values. Labels agree within 93% of these groups. Only 9-15 test rows per split have a copy in training, so the lookup moves AUC by at most 0.0001. Nearest-training-row label (1-NN on ranks) has AUC 0.62. Near copies (distance under 0.01) number only about 23 per split, with 83-91% label agreement. There are no entities to rebuild.
- **Missingness is signal, not a leak.** A model on the 46 missing flags alone scores 0.738. A model on format features alone (missing flags, last digit, whole-number flag) scores 0.814. This comes from thin credit files: the default rate falls from 28% (0-1 missing) to 16% (9 missing), rises to 50% (22-29 missing), then falls again. The strongest single flag is `dues_collected_after_default` (default rate 37.7% when present, 14.3% when missing). That reads as a past default on the bureau file. Adding format features to the full model gains nothing (-0.0005), so the model already sees this through the NaNs.
- **Sentinels.** `days_since_last_missed_payment` = 30386 (22,180 rows, 9.7% default) means "never missed". This is legitimate bureau content.
- **No feature dominates.** The best single feature is `credit_score` (AUC 0.782), against 0.839 for the full model. Dropping any one column costs at most 0.005 (`enquiry_score`), except `product`, which costs 0.012. Default rate is 32% for charge cards and 11% for lending cards, which is plausible product risk. No column is suspiciously close to the full model.
- **Order and split.** Target against row position has AUC 0.5025. Default rate by position decile stays between 0.239 and 0.258. Next-row label agreement is 0.6292, against 0.6288 expected by chance. A classifier separating train from test rows has AUC 0.503: the split is properly random.
- **Transforms over all rows** (standardising, min-max, ranks): I did not run these. The splits are IID and trees ignore monotone transforms, so nothing leaks through them here.

**Attacks that found nothing**

| Attack | Result |
|---|---|
| Row position vs target | AUC 0.5025 |
| Next-row label agreement | 0.6292 vs 0.6288 expected |
| Exact-copy lookup | +0.0001 at most |
| 1-NN training label | AUC 0.62, with no gain over the model |
| Format-only features added to the full model | -0.0005 |
| Train-vs-test classifier | AUC 0.503 |
| Single feature close to the full model | best 0.782 vs 0.839 |
| Lookup formula or shallow tree | none found: no single feature or simple rule comes near the full model |
| Web search for leak or "magic feature" threads | nothing: the source is the AmEx campus contest "Analyse This 2018" (anonymised mvar1-mvar47), and its only public write-up (github prakharpartha/AmEx--Analyse-This-2018, rank 64/1028) used plain LightGBM and mentions no leak |

**What I could not check**

- **Timing of each bureau field.** The source columns were anonymised. I could not verify that every field was pulled at the application date. Fields such as `card_payments_previous_year`, `amount_due_active_cards` and `dues_collected_after_default` could include the new card's own history if the pull came later. Nothing in the data shows this: no column is close to the full model, and each costs at most 0.005 when dropped.
- **The Kaggle dataset page** came back with only its title, so I could not read the column descriptions or the data's origin.
- **`annual_income`** takes few, heavily repeated values (for example 123875 appears 7,153 times, out of 1,566 distinct values). It looks binned or imputed. The default rates at these values are near the base rate, so I don't see a leak.

</details>

<details><summary>Precedent check</summary>

**Precedent check: cobranded_credit_card_default (precedent-checker, 2026-11-30)**

Checked: the builder's draft decisions and the shipped definition against the rules, the register's flags (read case by case), sibling credit records, and the Cases tables.

**Summary**

| # | Decision (as drafted or shipped) | Verdict | Closest precedents |
|---|---|---|---|
| 1 | Metric: `Metric.stand_in("roc_auc")` for the competition's budgeted score | **Departs without a reason the rules accept**; reflection prompt below | amex_non_iid_1m, credit_g, coil_2000, aps_failure, phreshphish (Andrej 2026-11-26); against: african_credit_scoring, loan_default_prediction_imperial_college |
| 1c | Option C, precision at 40% | **Not reasonable under the ranking**: it invents a threshold (MET-7) | taiwanese_bankruptcy_prediction |
| 2 | Split: L-FORCED.random, `ForcedIIDFromTemporal`, key dropped and not used as an order | **Consistent** (option A). Options B, C and D would depart | heloc, give_me_some_credit, home_credit_default_risk, credit_card_clients_default, porto_seguro, coil_2000 (all "forced tag stays", Andrej 2026-11-18); ID-not-time: credit_card_clients_default, home_credit_default_risk |
| 3 | Provenance: keep, approximate fit, masked income read as the owner's masking | **Consistent**, provided the calibrated tests behind "probe generated: no flags" are named | heloc (2026-11-09), bad_customer_detection (2026-11-11), framingham_heart_study_fhs (2026-10-21); retirements had calibrated marks |
| 4 | `dues_collected_after_default` kept with a note | **Consistent in outcome, departs in form** (wrong rule cited, no `Potential leak, kept on purpose:` note, not in `fit_reason`) | predict_students_dropout `Scholarship_holder` (Andrej 2026-11-12); LEAK-38 cases tunisian_fraud, medical_facility |
| 5 | Accept `meta_license_unknown` | **Consistent** | lending_club (accepted warning), lt_vehicle_loan_default_prediction; licence no criterion (Lennart 2026-09-23) |
| 6 | Copies: 16 re-entered forms dropped, 15 thin-file groups kept, mixed-label group of 6 kept | **Consistent** | LEAK-19 wine_quality, audiology; LEAK-18 ai4d_tanzania (2026-11-05), sepsis_survival; LEAK-20 ambiguity: ljubljana_primary_tumor (2026-11-09), coil_2000 (2026-11-11) |
| 7 | `data_tags = ("Anonymized",)` with every column named by the competition's dictionary; the record has no `Anonymized` marker | **Departs without a stated reason** (minor); short prompt below | selection.md "No marker when every column is described" (home_credit_default_stability, amazon_employee_access); "marker and tag go together" (Andrej 2026-10-20) |
| 8 | Record tags `Samples: Over Time`, `Time: Lost` | **Consistent** | give_me_some_credit (2026-11-09), heloc |

Register flags read: `opposite_outcomes` on LEAK-10, LEAK-18, LEAK-19, LEAK-20, PROV-2, PROV-3, and `drift` on LEAK-19, LEAK-20, PROV-2 (Andrej: exclude up to 2026-11-06, keep from 2026-11-09). In every case the facts explain the split in outcomes: the excludes are tour_travels_churn, bank_customer_churn and food_delivery_time, retired as generated data with calibrated marks (PROV-3), and their copy decisions went with the retirement. This is not drift that bears on this dataset. No `amendment_due` or `exception_to_must` flag touches a rule this dataset uses.

**1. Metric: the stand-in `roc_auc` departs from the company-competition precedents**

**Facts.** American Express set the competition and published a unique leaderboard metric ("Evaluation criteria.docx"). The metric works like this: applications are processed in the submitted order with a 0/1 prediction each, until a fixed budget runs out; each processed application has a fixed cost and earns fixed points. The builder **computed** it on 5-fold CV, with the budget scaled to $2 per scored row (the source's $50,000 for 25,000 rows). The stated reason for the stand-in is that "no metric of the library computes the budgeted score yet".

**Against the rules and precedents:**
- **MET-4** (Should): a competition's leaderboard metric is declared. A metric set by a company is overruled only under MET-2 or on evidence that it is biased or wrong. The builder's measurement is not such evidence: the budget score ranks the four models as ROC AUC does.
- **MET-11** (Must): a `stand_in` is for a source metric that "cannot be computed on our data". Here it can be, and the builder did. MET-11 also says a stand-in is chosen "whether or not the metric library holds it yet (a new one is added under MET-13)".
- **MET-10** (Weigh): "the work of adding it (MET-12, MET-13) counts against no option"; and "a new kind of score" (a cost, a top-k) counts for it (Andrej, 2026-11-02, diversity). So the library-gap reason is the one reason the rules rule out.
- **asp_potassco_classification**: a stand-in was replaced by the source's `par_k` once the source metric proved computable. That is the same mislabel as here.

**Precedents that declared the source's custom metric:**

| Precedent | Decision | Date, who |
|---|---|---|
| amex_non_iid_1m | `gini_top_capture`, AmEx's own 2022 competition metric (top 4%), added to the library | proposed; ships as `Metric.source` |
| credit_g | `cost_matrix` (Statlog 5:1) | 2026-10-21, Lennart |
| coil_2000 | `precision_at_k` (800 selected of 4,000), the closest in shape to "process the least risky until the budget runs out" | 2026-10-21, Lennart |
| aps_failure, force_2020 | `cost_matrix` from a challenge | 2026-10-21 |
| phreshphish_phishing_pages | new library metric `average_precision_at_base_rate` chosen over the implemented fallback `roc_auc` | 2026-11-26, Andrej; confirmed 2026-11-29, Lennart |

**Precedents that departed from a competition's metric, and what set each apart:**
- african_credit_scoring_challenge (2026-10-26, Lennart): the forum showed the F1 was gamed, and the host's stated goal was probabilities.
- loan_default_prediction_imperial_college (2026-11-03, Andrej; MET-4 amended 2026-11-05): a research group's competition of lesser standing, and its MAE ranked predicting 0 first.
- loan_default_prediction_challenge (2026-11-08, Myunghwan): a curator's stated, case-specific preference, recorded as an exception.

None of these facts has been written down here. One fact might set this case apart: the competition is a campus recruiting case with an invented story (store "Tabz", bank "Banco"). That makes the company's stake in the decision weaker than in a sponsored Kaggle challenge, which could put it under MET-4's "lesser standing" clause. The builder did not argue this.

**Option C (precision at 40%).** The source fixes a budget, not a 40% share. The share processed depends on the predictions (about 38% here). MET-7 says "never invent a cost or a threshold". C is not a reasonable option under the ranking. Taiwanese_bankruptcy_prediction is the case where no single cost was fixed, and it went to the fallback, not to an invented k.

**Reflection prompt (issue shape)**

1. **Declare the competition's budgeted score, or keep ROC AUC and record what sets this competition apart?**

   * **Problem:**
     - American Express's criteria are a unique leaderboard metric, and they can be computed on our folds: the builder scored them with the budget scaled to $2 per row, 38% processed.
     - The draft declares `roc_auc` as a `stand_in` because the library has no such metric. MET-11 and MET-10 say the library gap is no reason, and a stand-in is only for a metric that cannot be computed.
     - Like cases went the other way: amex_non_iid_1m (AmEx's 2022 top-4% Gini), credit_g and aps_failure (cost matrices), coil_2000 (top-k selection), and phreshphish (new library metric over the implemented `roc_auc`, Andrej, 2026-11-26).
     - The budget score and ROC AUC rank four models the same: no evidence for either. MET-10's diversity factor favours the budget score, a kind of score the library does not have.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep ROC AUC as a recorded exception: a campus recruiting case with an invented story counts as a competition of lesser standing (MET-4's amended clause) | origin `context` or `fallback` naming the overruled original and why (MET-11), not `stand_in` | names the distinguishing fact; no new metric | MET-4 still leans to the source when the measurements are a tie; still a company's metric |
     | b | Treat it like amex_non_iid_1m and coil_2000: add a general budgeted-selection metric to the library (MET-12 name, for example `budgeted_selection_score` with per-row budget, costs and points as parameters; MET-13 tests) and declare `Metric.source` | ships the competition's decision; mean per row, as MET-7 asks | follows the precedents and MET-10's diversity factor | a new library metric; the 0/1 labels and the order both come from the model, so the definition must say how probabilities become both (least expected cost, MET-7) |
     | c | Keep `stand_in` as drafted | nothing changes | none found | breaks MET-11's definition of a stand-in; the reason is one MET-10 rules out |
     | d | Amend MET-11 or MET-10 so that a missing library metric allows a stand-in | changes the rule | consistent if intended | reverses phreshphish and the 2026-11-02 diversity call |

   * **Recommendation:** b. If you see the campus framing as lesser standing, take a, with the origin relabelled. Either way not c. Drop draft option C (precision at 40%) under MET-7.

   Rules: **MET-4** (Should): a competition's metric is declared, and one set by a company is overruled only on evidence; lesser standing allows the obvious metric case by case. **MET-7** (Should): never invent a cost or threshold; score the mean per row. **MET-10** (Weigh): the work of adding a metric counts against no option; a new kind of score counts for it. **MET-11** (Must): a stand-in only when the source metric cannot be computed. **MET-13** (Must): a custom metric ships in the library with its tests.

**2. Split: forced random is consistent; B, C and D would depart**

- **Forced random for application-time credit default with no date**, all closed on 2026-11-18 by Andrej with "the forced tag stays":
  - give_me_some_credit: "moves with the credit climate".
  - home_credit_default_risk: "no mechanism makes later applicants interchangeable".
  - credit_card_clients_default: data from a documented crisis.
  - heloc: "the file-order check is not a time measurement and 'no drift seen' is no reason".
  - porto_seguro.
  - coil_2000.
  - credit_g (L-FORCED.random).
  Option A follows them.
- **Not treating the key as an order.** The draft follows the ID-is-not-time precedents:
  - credit_card_clients_default (2026-11-09, Andrej): the ID mixes a random first half with a sort, so not time.
  - home_credit_default_risk: `SK_ID_CURR` does not follow decision days.
  - heloc: the file-order batch was read as the assembly of extracts.

  **What sets this case apart from wine_quality**, where a file position was kept as time on internal evidence (SPLIT-22 Cases): here the default rise along the key is fully explained by the charge-card share (flat within charge cards), tenures do not grow along the key, and products come in runs. These are marks of batches, with nothing that only a time order explains. The distinction is stated in the time basis, so no prompt is needed.
- **Option B** (grouped on key tenths, `ForcedGroupedFromTemporal`) and **Option C** (temporal on the key) treat the unchecked key as a rebuilt order. SPLIT-22 and the [ORDER.order] step require a checked order, and none of the siblings above did this with an unchecked ID.
- **Option D** (`StationaryRelation` sign-off): SPLIT-32 reads a sign-off from a stationary-relation test on a checked order, scored by the task's metric. The reading here was run on the unchecked order, and it is not flat in log loss (2-3 SE worse forward). By domain and similar data (step 2 of SPLIT-32), credit default drifts: lending_club was measured not flat (0.0043-0.0059 ROC AUC in each of three years), and Andrej declined assumed stationarity for all five credit siblings on 2026-11-18. D would depart without a fact that sets it apart. If it is offered, the facts against should be shown.
- **The 2026-11-18 reasons carry over** (unknown period, credit climate, no mechanism of interchangeability). Recommend the Time basis line add one line from them (for example "credit default moves with the credit climate; lending_club measured not flat"), as those closings did. The line now ends with "No person has given a reason…", which is consistent.

**3. Provenance: keep with an approximate fit is consistent**

- **Kept**:
  - heloc (2026-11-09, Andrej, "not generated", after the calibrated shuffle test and hard-rule checks).
  - bad_customer_detection (2026-11-11, Andrej: lender, period and meaning of "bad" unknown; kept with the gap in the fit).
  - framingham_heart_study_fhs (owner's masking, no damage measured: kept with a note, PROV-3 amended 2026-10-21).
  - hackerearth_bank_fears_loanliness: a fictional bank wrapped around real LendingClub loans (a story invented around real data is not generated data).
- **Retired**: bank_customer_churn, tour_travels_churn, food_delivery_time, credit_card_customers, santander_customer_transaction_prediction. Each had calibrated marks (tests 2, 5, 6, 8 or 9) or a written-down generator. The builder reports "probe generated: no flags" and a structured income masking (a coarse scale times one constant, with default falling monotonically over its levels). That matches the kept side.
- **Condition for full consistency**: the heloc keep rested on naming the decisive tests (the calibrated within-class shuffle test, consistency rules that shuffles break). The record and README should name which PROV-3 tests the generated probe ran and their readings (at least test 8, the within-class shuffle, against bank_marketing's 0.54-0.76 band), not only "no flags". Without that, the keep stands on less evidence than heloc's did.

**4. `dues_collected_after_default`: kept as the precedent keeps it, but under the wrong rule and form**

- **Rule**: the AmEx release is data the owner released for its own competition, and the field's timing is undocumented. That is **LEAK-38** (Should; narrows LEAK-10), not LEAK-10. LEAK-38 asks for:
  - a `Potential leak, kept on purpose:` note with the mechanism, the numbers, why it stays and when to revisit it;
  - the field named in `fit_reason` as kept.

  The definition has a "Note (LEAK-10)" and a `fit_reason` that does not name it.
- **Precedent**: predict_students_dropout_and_academic_success `Scholarship_holder` (2026-11-12, Andrej, C). An undated status was kept with a note giving the numbers (+0.004 log loss without it), and `fit_reason` names its unknown date. Same shape here (−0.0006 ROC AUC without it).
- **What would turn it**: in the same review, `Debtor` and `Tuition_fees_up_to_date` were dropped, because the data showed a post-outcome mechanism (still-enrolled students behind at 0.8% early against 15% late). LEAK-38's conditional test does the same job: does the fill differ by outcome given the covariates known at T0? The builder's numbers partly answer it: the fill tracks past default severity (28,692 of 42,626), and dropping the field costs 0.0006. The note should state the test in LEAK-38's terms, for example the fill's residual association with the outcome given the severities.
- **Fix, no prompt needed**: cite LEAK-38, use the `Potential leak, kept on purpose:` form, and name the field in `fit_reason`. The keep itself is consistent.

**5. Licence unknown: consistent**

- Licence and redistribution terms are no criterion and no marker (selection.md, Lennart 2026-09-23; EV-4).
- lending_club accepts `meta_license_unknown` with a stated reason (LendingClub's terms, no licence).
- lt_vehicle_loan_default_prediction ships with "Not stated … resolve terms before release".
- 17 definitions accept this warning.

Accepting it with a one-line reason ("competition files; the official page is not public; Kaggle copy says copyright-authors") follows them.

**6. Copies: consistent**

- **Dropping re-entered forms** (all-feature copies within 294 keys, one label, full bureau files) follows LEAK-19 (wine_quality, audiology_diagnosis). The gap threshold comes from how the rows were recorded (one form per resident), not from the score.
- **Keeping thin-file repeats** follows LEAK-18: few features, plausible distinct people (ai4d_lab_tanzania, 2026-11-05, Lennart; sepsis_survival_minimal_clinical_records).
- **Keeping the mixed-label group of 6** uses LEAK-20's "genuine label ambiguity the task has" clause. Applicants indistinguishable at T0 is the ambiguity an underwriter faces. This follows ljubljana_primary_tumor (2026-11-09, Andrej) and coil_2000 (2026-11-11, Andrej). Splice (2026-11-12) dropped its conflicting window because it was damage to one sequence entry, a different fact.

**7. `Anonymized` tag on fully described columns: a small departure**

- **The case for no tag.** selection.md "No marker when…" covers "every column is described and only the values of some categories are codes" (home_credit_default_stability, amazon_employee_access; Lennart 2026-10-27). The competition's `Data_Dictionary.csv` describes all 47 columns, and the definition renames them from it.
- **What was masked.** The masked parts are the `mvar` names (decoded) and the income values (scaled by a constant).
- **Record and definition disagree.** The record carries no `Anonymized` marker, while "the marker and the tag go together" (Andrej, 2026-10-20).
- **Collection-wide pattern.** The mismatch is common in the working copy: 15 definitions carry the tag without the record marker, among them amex_non_iid_1m, lt_vehicle_loan_default_prediction and loan_default_prediction_imperial_college. So the rule is drifting, not just this case.

**Consistency check (AI, 2026-11-30):** the definition tags `Anonymized` although the competition's dictionary describes every column, the case selection.md lists under "No marker" (home_credit_default_stability). What sets this case apart?
- **(a)** Values were masked as well as names (income scaled by a hidden constant; the row origin unstated), so what a column measures cannot be fully checked. Keep the tag and add the marker to the record.
- **(b)** Treat it like home_credit_default_stability: drop the tag, and record the income masking as a PROV-3 note.
- **(c)** Reopen the 15 tag-without-marker definitions as one cross-dataset item.
- **(d)** Amend the "No marker" list to say whether a described column with masked values carries the marker.

Recommendation: (a), with (c) as the cross-dataset item if the curator wants the pair rule enforced.

**8. Record collection tags: consistent**

`Samples: Over Time` with `Time: Lost` for undated applications, with the order not checked, matches give_me_some_credit (2026-11-09, Andrej, B) and heloc.

Rules cited: MET-4, MET-7, MET-10, MET-11, MET-12, MET-13; SPLIT-22, SPLIT-32, [ORDER.order], [FORCED.reason]; PROV-2, PROV-3; LEAK-10, LEAK-18, LEAK-19, LEAK-20, LEAK-38; selection.md "Anonymized data" and "Ethics, licence"; EV-4.

</details>

<details><summary>Advocate</summary>

**Advocate, opening brief: cobranded_credit_card_default (2026-11-30)**

Position: **ship, after small changes to the definition.** No panel member found a leak, a scope problem or an exploit.
The real problems are two labels and one grouping. Each one has a fix that keeps every row and the task. No new runs
were made: every number below comes from the phase-A reports, the builder's report, or the four probes re-run on the
79,984-row build.

**1. The task is a real, well-posed application decision, and every input is known at T0 (P3, P4: USE-1, USE-5 Should; LEAK-10/LEAK-37)**

- **Evidence that the task is real:**
  - The competition's own words: "independent variables at the time T0 and the actual performance ... after 12 months i.e., at time T12".
  - The domain practitioner says one row is "exactly how I build an application scorecard".
  - The label is a bureau-level flag of 3 missed payments across all trades. It exists for declined applicants too, so the data needs no reject inference and carries no `Selection Bias`. Compare lt_vehicle_loan_default_prediction under USE-8.
- **Evidence that no input leaks:**
  - Column auditor: all 47 columns are known at T0, and the dtype probe flags 0.
  - Task gamer: no exploit beats the honest LightGBM. The best gain is +0.0001 against 0.0005 noise, and the train-vs-test classifier scores 0.503.
  - Leak probe: exact copies across the split are 0.0-0.1% of rows. The number format alone (0.760) is explained by missingness and zeros, and adding it to the full model gains nothing (0.8022 → 0.8030; full model 0.8406 = 0.8406).
- **Why this outranks the doubts:** the doubts are about how close the data is to a real portfolio: the invented story, the 24.6% bad rate and the masked rows. They make the fit `approximate`, which it already is. None of them touches the prediction point or the target (P3 holds).

**2. `dues_collected_after_default` stays, and the conditional test has now been run (P4: LEAK-38 Should, narrows LEAK-10)**

- **The conditional test (column auditor):** fit a LightGBM without the column and bin its out-of-fold predictions into risk deciles. Within every decile, rows with the column filled default at the predicted rate:
  - decile 0: 0.0% filled vs 0.6% empty;
  - decile 5: 20.9% vs 21.3%;
  - decile 9: 74.5% vs 72.2%;
  - the largest gap is 2.9 points.
- **What a post-T0 collection would look like, and why we do not see it:**
  - It would show up as filled rows defaulting far above their prediction. They do not.
  - The column is never filled for an applicant with a clean file: 0 of 18,229 rows with severity 0, stress 0 and never missed.
  - Dropping it costs ROC AUC 0.0006 (0.8407 → 0.8401).
- **Domain view:** the practitioner reads it as a standard bureau collections attribute.
- **Precedent:** predict_students_dropout `Scholarship_holder` (Andrej, 2026-11-12): kept, with a note and the field named in `fit_reason`.
- **Fix (form only, as the precedent checker says):**
  - Cite LEAK-38.
  - Use the `Potential leak, kept on purpose:` form with the decile numbers.
  - Name the field in `fit_reason`.

**3. The split family is right; only the `Time basis:` text needs rewriting (P4: SPLIT-22 Should, SPLIT-32, [ORDER.order], [FORCED.reason])**

- **The key is not a checked time order over its range** (split auditor):
  - A feature model of the key's rank puts the evaluation file (keys 570,075+) at the level of training tenths 0-1, not after tenth 9.
  - An adversarial model separates the evaluation file from training at ROC AUC 0.66, and the leaderboard file at 0.52.
  - So the files are separately numbered streams, or the applicant mix moves non-monotonically. The 12-month gap cannot be placed on the key.
  - The split auditor's recommended option A keeps the forced family.
- **Precedents:** the same reasoning closed every undated credit sibling as forced on 2026-11-18 (Andrej): heloc, give_me_some_credit, home_credit_default_risk, credit_card_clients_default, porto_seguro and coil_2000.
- **The alternatives cost nothing measurable (SPLIT-32 protocol, split auditor):**
  - Forward minus contemporaneous: +0.0002 ROC AUC and +0.0001 log loss on average over tenths 7-9, inside the sd and the floor.
  - Contiguous-block CV against random CV: 0.8408 vs 0.8415.
  - So nothing in the scores argues for a key-based split, and SPLIT-22 forbids one on an unchecked key.
- **Concession:** two claims in the `Time basis:` text are refuted.
  - "The rise follows the charge-card share" is wrong. The product mix explains about 1.6 of the 6 points (claim auditor; split auditor, within-product coefficients p < 0.001).
  - "No residual trend" is wrong in kind, though the size holds: the residuals move about 1 point from the first tenths to the last, z ≈ 3.7.
- **Fix: rewrite the text, keep the split.** The new text states:
  - the true numbers above;
  - that the key orders an applicant's repeat applications at short range (point 4);
  - the stationary-relation reasoning, with the recommendation *not stationary*, citing the 2026-11-18 credit precedents.

  These facts move the time basis, not the regime: the forced family stays.

**4. Repeat applicants: concede the Must, take the mildest fix, which is a grouping (P4: LEAK-42 Must, LEAK-43, SPLIT-24)**

- **The link is real (split auditor):**
  - 130 pairs agree on 44 or more of 47 features within 300 application numbers, against 0 at chance lags.
  - The label travels: 96.2% agreement within pairs, against 74.5% predicted from the features.
- **This is a real leak under LEAK-42 (verdict 2).** I do not dispute it.
- **Its size:**
  - The overall ROC AUC is 0.8403 under both the random and the grouped split.
  - The ROC AUC on the linked rows falls from 0.871 to 0.841 once they are grouped.
  - About 340 rows are linked (0.4%).
- **Mildest fix (remedy ladder: fix the definition):**
  - Link rows with 44 or more of 47 features equal and 20 or more present, at any gap, by connected components.
  - Declare a `grouping` on that applicant id: `ForcedGroupedFromTemporal`, leaf `L-FORCED.groups`.
  - Every labelled application is kept.
- **Why it is no reason against shipping:** this is an independent failure with a fix (principles: "independent failures are not conflicts"; remedy ladder). LEAK-42 makes a rebuilt key a curator discussion point. The evidence is strong (0 matches at chance), so I recommend the grouping.

**5. Metric: the `stand_in` label must go, and `roc_auc` should stay as `context` (P6: MET-11 Must, MET-4 Should as amended 2026-11-05, MET-10 Weigh)**

- **Concession:** `stand_in` with the reason "no library metric yet" breaks MET-11. The budgeted score can be computed on every fold (claim auditor: $2 per row, 37.5-38.5% of applications processed). MET-10 rules out library work as a reason. The label must change.
- **Why `roc_auc` should still be declared:** MET-4's lesser-standing clause lets the metric the task makes obvious replace a competition's metric when the measurements favour it. Both conditions hold.
  - **Standing:**
    - A closed campus recruiting game, scored once on 25,000 rows.
    - Its story is invented (Tabz, Banco).
    - 30% of the final ranking was judged on the "approach".
    - The payoffs are not a credit P&L. A correctly predicted default earns +100, as much as a good account booked, which puts the break-even PD near 0.40 (domain practitioner).
    - AmEx did not act on this rubric. That sets it apart from amex_non_iid_1m (a sponsored Kaggle challenge with a practice-style capture metric), coil_2000 and phreshphish.
  - **Measurements:**
    - AUC resolves models about three times better: median paired |t| 22.6 against 7.0 (claim auditor).
    - The budget score reduces to the precision among the lowest-risk 38%, a share set by the budget, not by anyone's approval rate.
    - The practitioner picks scorecards by AUC/Gini (MET-8).
- **Fix:** `Metric.context("roc_auc")`, naming the overruled original and these reasons (MET-11, the 2026-11-03 amendment).
- **If the curator weighs MET-10's diversity factor higher, option b also ships:** a general `budgeted_selection_score` in the library, declared as the source metric. Either option ships the dataset.
- **Drop option C (precision at 40%):** it invents a threshold (MET-7).

**6. Provenance holds for a keep with an approximate fit (P5: PROV-3 Should; selection.md licence)**

- **Evidence that the data is masked but real:**
  - The structural pairs the dictionary implies hold exactly: min ≤ max revolving credit, oldest revolving ≤ oldest card ≤ oldest line, full-limit counts nested. 0 violations each (column auditor; blind reviewer).
  - The generated probe raises no flags on the current build (re-run).
  - The income masking is structured: one constant times a coarse scale, with the default rate falling monotonically over its levels.
  - The Kaggle copy equals the competition's file cell for cell (claim auditor: 0 differences over 80,000 × 49).
  - The blind reviewer, without our notes, also reads it as "most likely real bureau data, masked".
- **Precedents (kept):** heloc, bad_customer_detection and hackerearth_bank_fears_loanliness, where an invented story wraps real loans.
- **Licence:** licence is no criterion (selection.md, Lennart 2026-09-23). `meta_license_unknown` is accepted with a reason, as for lending_club and 16 other definitions. This answers the blind reviewer's "exclude if no licence".
- **Concessions, each a text fix:**
  - Name the PROV-3 tests the generated probe ran and their readings, as the heloc keep did.
  - Name Pran_Amex (2018-10-01) as the earliest copy of the data, and keep prakharpartha as the earliest copy with the criteria and the dictionary.
  - Add a note on the dictionary meanings the data contradicts: `credit_on_cards_missed_one_payment` and `utilization_cards_missed_payment_6m` (column auditor option A).
  - Correct the missing-code counts: 15 `na`, 10 `N/A`.

**7. The task is worth benchmarking, and the cleaning follows precedent (P6: TP rules, SPLIT-33; P7: LEAK-18/19/20, CLEAN-10/11)**

- **Size and signal:**
  - 79,984 rows, 3 × 3 folds, at least 6,565 positives in every test fold.
  - LightGBM 0.839, linear model 0.827, `credit_score` alone 0.774; LightGBM skill +0.679 (re-run task probe, no flags).
  - No single feature comes near the full model.
- **Copies:**
  - Re-entered forms are dropped (LEAK-19: wine_quality, audiology).
  - Thin-file look-alikes are kept (LEAK-18: ai4d_tanzania, sepsis_survival).
  - The mixed-label group of 6 is kept (LEAK-20: ljubljana_primary_tumor, coil_2000).
  - This answers the blind reviewer's "drop all duplicates": those rows are distinct applicants without a bureau file.
- **Small optional fixes, none blocking:**
  - Set the three `annual_income` = 990,999,999 rows to missing (CLEAN-11).
  - Keep the `Anonymized` tag and add the marker to the record (precedent checker option a).
  - Re-run the probe numbers on the current build. Already done: the findings are unchanged.

**Judgment record (as I argue it)**

Verdict: ship after changes.
Validity: USE-1/USE-5 hold (approximate fit); LEAK-38 kept with note (conditional test passed); LEAK-42 triggered, fixed by grouping on the rebuilt applicant; SPLIT-22 holds (forced family, no checked order); PROV-3 holds (masked real data).
Value: TP signal clear (0.839 vs 0.774); MET-11 relabel to `context` roc_auc under MET-4's lesser-standing clause.
Quality: copies per LEAK-18/19/20; CLEAN-11 on 3 income rows optional.
For the curator: the metric (context `roc_auc` vs a library budgeted score) and the rebuilt applicant key (LEAK-42 discussion point).

**Advocate, rebuttal: cobranded_credit_card_default (2026-11-30)**

The critic and I agree on the verdict (ship after changes), on every fix that keeps the dataset, and on what goes to
the curator. I concede five points in full and dispute two remedies in part. No new fact came up, so I add no new
points and ran nothing.

**1. Repeat applicants: conceded**

- I concede the point as the critic states it, including the remedy: a grouping on the rebuilt applicant, every row
  kept, leaf `L-FORCED.groups`. LEAK-42 verdict 2 is a Must, and LEAK-43 / SPLIT-30 say the small overall effect
  (0.8403 under both splits) does not set the verdict.
- I also concede what follows for the use case. The enquiry-score direction (110 of 117 pairs) and the 49 product
  switches refute "one application per resident". So the domain practitioner's USE-11 reading, "IID without
  grouping", no longer holds. The grouping repairs it, and the use case itself (P3) is untouched.
- It stays a curator discussion point (LEAK-42: a rebuilt key). The evidence for the link is strong: 0 matches at
  chance lags against 130 within 300 numbers.

**2. Time basis: remedy conceded, one question disputed**

- **Conceded:**
  - Rewrite the text with the refuted claims corrected.
  - Add the "not taken as stationary" reasoning with the 2026-11-18 credit siblings.
  - Report the flat LightGBM reading and say that the foundation-model arm is missing.
  - Mention the grouping.
  - The critic is right that the precedent checker's distinction from wine_quality ("fully explained by charge-card
    share") no longer holds as written. The distinction that remains is the one the split auditor measured (point 3
    of my brief). The key does not order the release files: the evaluation file (keys 570,075+) looks like training
    tenths 0-1, and an adversarial model separates it from training at ROC AUC 0.66. In wine_quality, the file
    position was kept as time because internal evidence ordered the whole file.
- **Disputed: `Time: Lost` → `Time: Inferred`.** I would keep `Time: Lost`. The order is checked only within the
  roughly 170 repeat pairs (about 0.4% of rows), where it says which of two applications came later. It dates nothing
  across the remaining 99.6%. It does not even order the competition's own three files. SPLIT-22 asks for a checked
  order of the rows, and a short-range order inside linked pairs is not one. Precedents: give_me_some_credit
  (2026-11-09, Andrej) and heloc kept `Time: Lost` with a file order that is not a time measurement. I agree it can
  be put to the curator as a question. My recommendation is to keep `Lost`, and to note the pair-level order in the
  time basis.

**3. Provenance: conceded, except the renaming remedy**

- **Conceded:**
  - Name the PROV-3 tests and readings, so the keep stands on what heloc's did.
  - Add Pran_Amex (2018-10-01) as the earliest copy, or correct the Source comment.
  - Add two facts to `fit_reason`: the inverted product risk, and that the label is a bureau-level flag across all
    trades. The practitioner asked for both, and they belong to why the fit is approximate.
- **Disputed: neutral names for `mvar9` and `mvar24`.** I prefer a note (column auditor option A) over renaming, for
  three reasons:
  - The dictionary is the source's only primary statement of meaning (EV-2: primary documents rank above inference).
  - The data shows that the two columns do not behave as described. It does not show what they do mean, so a neutral
    name replaces a contradicted meaning with no meaning.
  - The structural pairs hold exactly (0 violations), so the dictionary is right for the bulk of the columns.

  The note keeps the source's name and states the contradiction with its numbers (20,882 of 22,180 never-missed rows
  filled; 58.8% above total accepted credit). This is a P7 quality call, not validity: no leak follows (column
  auditor). Either remedy ships.

**4. Metric: conceded as a weighing call; my lean stands**

- **Conceded:**
  - `stand_in` and its reason must go (MET-11 Must).
  - The "same ranking" sentence must be replaced with the 11-model numbers: Kendall tau 0.82, 5 of 55 pairs reversed,
    one by about 5 SE.
  - Option C (precision at 40%) is out (MET-7).
- **Not disputed, but weighed differently.** The critic sets out A and B fairly. I still lean B (`roc_auc` as
  `context`, naming the overruled original). MET-4's lesser-standing clause has two conditions, and both hold on
  measured facts:
  - Standing: a campus game, an invented bank, 30% of the ranking judged on "approach".
  - The measurements favour AUC: median paired |t| 22.6 against 7.0.
- **Against A.** The 5 reversed pairs are themselves evidence against it under MET-4 ("measured on the shipped
  splits"). The budget score reorders models on noise-level differences: lgbm_overfit vs logreg_strongL2 differ by
  0.0008 in AUC but reverse by 0.188 points, and the budget score resolves at about a third of AUC's paired t. It also
  rewards a rubric whose break-even default probability (about 0.40) no lender uses, so it scores the wrong decision
  (P3 informs P6).
- **Against the critic's "still AmEx's own metric".** MET-4 weighs a company metric by whether the company acts on
  it. AmEx did not act on this rubric. That sets it apart from amex_non_iid_1m, coil_2000 and phreshphish.
- MET-10's diversity factor counts for A, and as a Weigh factor it cannot outweigh the MET-4 evidence. This is the
  curator's call, as the critic says.

**5. `dues_collected_after_default`: agreed**

Same reading, same evidence, same remedy (LEAK-38 form, decile numbers, field named in `fit_reason`). No issue.

**6. Small cleaning and text fixes: conceded**

- The 3 incomes of 990,999,999 become missing (CLEAN-11).
- The missing-code counts become 15 / 10.
- The probe figures are updated to the 79,984-row reruns.
- One clause on the `card_payments_previous_year` missingness step goes into the time basis.

**7. `Anonymized` tag: agreed**

Keep the tag and add the record marker, with the masked values (income) as the fact that sets the case apart. The 15
other definitions with a tag and no marker are a cross-dataset item.

**Where we stand**

- **Agreed fixes** (no curator decision needed):
  - LEAK-38 note form;
  - time-basis rewrite;
  - PROV-3 tests named, Pran_Amex added, `fit_reason` additions;
  - CLEAN-11 on the 3 income rows;
  - code counts;
  - metric reason text;
  - `Anonymized` marker.
- **For the curator:**
  1. The rebuilt-applicant grouping (both sides recommend it).
  2. The metric, A or B (I lean B, the critic is neutral).
  3. `Time: Lost` or `Inferred` (I lean `Lost`).
  4. Neutral names or a note for `mvar9` and `mvar24` (I lean the note).

</details>

<details><summary>Critic</summary>

**Critic, opening brief: cobranded_credit_card_default (2026-11-30)**

Position: **ship after changes**. The task is real (an underwriter scoring an application from the form and a bureau
pull; every panel member agrees), and nothing found calls for exclusion. But the definition as written gets the
evaluation unit wrong, states a time basis the data refutes, and mislabels its metric under a Must. Ranked validity
first, then value, then quality. No new runs; every number is from the phase-A reports named.

**1. Repeat applicants sit on both sides of the split (P4; LEAK-42 Must, SPLIT-24 Must, LEAK-43 Should)**

- **Problem.** Besides the 16 exact re-entries the definition drops, the file holds 130-171 pairs of full bureau files
  (>=20 features present) that agree on 44-46 of 47 features: the same applicant applying again. The random 3x3 split
  puts about two in three pairs across train and test.
- **Evidence (split_auditor, LEAK-43's three tests).** Link real: 130 pairs with >=44 equal within 300 numbers, 0 at
  chance lags 20,001-20,300 (same structure). Label travels: 96.2% agreement in linked pairs vs 74.5% predicted from
  their features and 62.9% with shuffled labels. Order: the later application's enquiry score is higher in 110 of 117
  pairs where it differs (the first application's bureau pull shows in the second), and 49 pairs switch product. So
  these are second, real applications with their own labels, not retyped forms, which also refutes the competition's
  "one application per resident" that the domain practitioner's USE-11 reading rests on.
- **Effect.** ROC AUC on linked rows 0.871 under the random split vs 0.841 grouped; overall 0.8403 either way. At the
  second application the first one's 12-month outcome is not yet known, so the partner's label in training is
  information no deployed model has, and in-context / nearest-neighbour methods read it most directly (leak probe
  1-NN agreement 0.737 vs 0.629). The task gamer missed this because it looked only at exact copies.
- **Rule.** LEAK-42 verdict 2: several observations of one unit, each with its own label, are grouped. A small overall
  effect does not set the verdict (LEAK-43, SPLIT-30).
- **Remedy (mildest).** Keep every row; declare a `grouping` on the rebuilt applicant (connected components of rows
  with >=44 of 47 equal and >=20 present, any gap), leaf `L-FORCED.groups`, `ForcedGroupedFromTemporal`; notes give
  the link's chance rate and the share of linked rows. The rebuilt key is the curator's call (LEAK-42, SPLIT-24), so
  this is an issue with the evidence above, not a silent change.

**2. The time basis states reasons the data refutes, and omits the stationarity reasoning (P4; SPLIT-32 Should, SPLIT-22 Should)**

- **Problem.** The `time_basis` justifies "no checked order" with three claims, two of which fail, and it says nothing
  on `AssumedStationaryRelation`, which SPLIT-32 asks the review to reason about.
- **Evidence.** "The rise follows the share of charge cards ... within charge cards 30.5-33.5% with no trend":
  refuted. Product mix explains about 1.6 of the 6.0 points (claim_auditor #13); within lending cards default goes
  8.6% -> 15.5%, within charge cards the key coefficient is +0.113 (p 0.0006), product-adjusted +0.18 (p 2e-9)
  (split_auditor). "Random-fold residuals show no trend": the size holds roughly, but the trend is real (key
  coefficient given the OOF logit 0.096-0.109, z about 3.7, p 0.0014; claim_auditor #14, split_auditor). "Features
  predict key half at 0.574": 0.62 with a larger model. And the key is checked as a time order at short range by the
  enquiry-score direction of point 1, which only a time order explains.
- **Consequence for consistency.** The precedent checker's reason why this case differs from wine_quality (where a
  file position was kept as time) is exactly the refuted "fully explained by charge-card share". That distinction no
  longer stands as written. The credit siblings (home_credit_default_risk, give_me_some_credit, heloc; Andrej
  2026-11-18) all carry "not taken as stationary".
- **Remedy.** Not a regime change: the protocol reading is flat for LightGBM (split_auditor: mean gap +0.0002 ROC AUC,
  +0.0001 log loss; no foundation-model arm), and the 12-month gap cannot be placed on the key. Rewrite the time basis:
  the default rise is mostly applicant mix, a small residual drift remains; the key orders an applicant's applications
  at short range; the flat LightGBM reading with its missing foundation-model arm; "not taken as stationary" with the
  sibling reasons; the grouping of point 1. Reconsider the record tag `Time: Lost` against `Time: Inferred` (an order
  that tracks time survives at short range; SPLIT-32), as a question to the curator.

**3. Provenance: the keep stands on less evidence than heloc's, and two column names assert a meaning the data refutes (P5; PROV-3 Must)**

- **Problem.** Rows of unstated origin, an invented story (Tabz, Banco), masked income, and a population that does not
  look like a card book (24.6% bad; charge-card applicants 32.0% bad vs lending 11.1%, the reverse of practice per the
  domain practitioner). Keeping it is consistent with heloc and bad_customer_detection only if the decisive PROV-3
  tests are named (precedent_checker #3); the definition says only "probe generated: no flags".
- **Evidence on the columns (column_auditor #1).** `credit_on_cards_missed_one_payment` is filled and > 0 for 20,882 of
  the 22,180 applicants whose `days_since_last_missed_payment` says never missed, and exceeds total accepted credit in
  58.8%; `utilization_cards_missed_payment_6m` is filled for 20,350 never-missed rows. The structural pairs hold exactly,
  so the columns are not shuffled; these two just do not mean what the dictionary says, yet `COLUMN_NAMES` ships the
  meaning as fact.
- **First publication (claim_auditor #4).** Pranjalab/Pran_Amex (2018-10-01) holds the same training file a year
  before the cited prakharpartha copy (2019-09-08).
- **Remedy.** Keep, fit approximate. Name the PROV-3 tests and readings in the notes (the generated probe: 0 rule
  leaves, 74.9% / 66.6% dependent pairs, 0 uniform; add the within-class shuffle reading heloc rested on). Give the two
  contradicted columns neutral names (`mvar9_...`, `mvar24_...`) or a note listing the contradictions. Add to
  `fit_reason` the inverted product risk and that the label is a bureau-level flag across all trades. Correct the
  Source comment to "earliest copy with the evaluation criteria and dictionary", or add Pran_Amex.

**4. The metric's origin is wrong under a Must, and its closeness claim is refuted (P6; MET-11 Must, MET-4 Should, MET-10 Weigh)**

- **Problem.** `Metric.stand_in("roc_auc")` with the reason "no metric of the library computes the budgeted score
  yet". MET-11 allows a stand-in only when the source metric cannot be computed on our data, "whether or not the
  metric library holds it yet"; MET-10 says the work of adding it counts against no option.
- **Evidence.** The score computes on every shipped fold from probabilities alone, budget scaled to $2 per row,
  processed share 0.375-0.385 (claim_auditor #1; the builder computed it too). "Ranks four models as ROC AUC does" is
  partly refuted: over 11 models Kendall tau 0.82, 5 of 55 pairs reverse, one by about 5 SE (claim_auditor #2).
- **The real choice (a weighing call for the curator).** (A) declare the source metric under a general name
  (`budgeted_selection_score`-style, MET-12/13), following amex_non_iid_1m, coil_2000, credit_g, phreshphish; or
  (B) overrule it under MET-4's lesser-standing clause and declare `roc_auc` as `context` naming the overruled
  original. For B the facts exist but are not written down: a campus recruiting game with an invented bank, 30% of
  the final ranking on "approach"; payoffs that put break-even PD near 0.40, which no credit P&L supports (domain
  practitioner); and the measurement MET-4 asks for, AUC resolves models better (median paired |t| 22.6 vs 7.0).
  Against B: it is still AmEx's own metric, and MET-10's new-kind-of-score factor favours A. Draft option C
  (precision at 40%) invents a threshold (MET-7) and should be dropped.
- **Remedy.** Whatever the curator picks, `stand_in` and its MET-13 reason must go, and the "same ranking" sentence must
  be replaced with the 11-model numbers.

**5. `dues_collected_after_default` is kept under the wrong rule and form (P4; LEAK-38 Should, narrows LEAK-10)**

- **Problem.** Undated field of an owner's release: LEAK-38 asks for a `Potential leak, kept on purpose:` note and the
  field named in `fit_reason`. The definition has a "Note (LEAK-10)" ending "cannot be ruled out", and `fit_reason`
  does not name it (precedent_checker #4; precedent predict_students_dropout `Scholarship_holder`, Andrej 2026-11-12).
- **Evidence the keep is right.** LEAK-38's conditional test now has an answer (column_auditor #2): within every
  risk decile of a model fit without it, filled rows default at the predicted rate (largest gap 2.9 points); it is
  never filled for the 18,229 applicants with no derogatory at all; dropping it costs 0.0006 AUC.
- **Remedy.** Keep the column; rewrite the note in LEAK-38's form with these numbers, and name the field in
  `fit_reason`. No issue needed.

**6. Small cleaning and text fixes (P7; CLEAN-11 Should, verification)**

- `annual_income` = 990,999,999 on 3 rows: off the 247.751 grid, all defaulted, all without a credit score; a filler,
  not a value (column_auditor #3). CLEAN-11: set to missing, rows stay.
- Missing-code counts are 15 `na` / 10 `N/A`, not 17 / 8 (claim_auditor #7); the stale probe numbers in the builder
  report were re-run on 79,984 rows with unchanged findings, so only the text needs the current figures.
- The `card_payments_previous_year` missing share steps from 17.8% / 14.9% to about 9% after the second key tenth
  (column_auditor #4): one clause in the time basis beside the product runs.

**7. `Anonymized` tag without the record marker (P5 selection rules; minor, Should)**

- The dictionary describes all 47 columns (selection.md "No marker when every column is described"), yet the
  definition tags `Anonymized` and the record has no marker; "the marker and the tag go together" (Andrej,
  2026-10-20). What sets this case apart is that values are masked too (income scaled by a hidden constant, point 3).
- **Remedy.** Keep the tag and add the marker with that reason, or drop the tag; the 15 other tag-without-marker
  definitions are a cross-dataset item, not this dataset's.

**Not raised**

Licence (no criterion; `meta_license_unknown` accepted as in lending_club), the exact-copy handling (LEAK-18/19/20,
consistent), the metric as AUC vs log loss on a bad-enriched sample, and the task gamer's exploits (none beat noise):
each holds as defined.

**Critic, rebuttal: cobranded_credit_card_default (2026-11-30)**

The advocate and I now agree on the verdict (ship after changes) and on most of the changes. What remains are two
narrow disputes (the metric's standing, the time tag) and one correction of a rule's strength. No new facts came up,
so I add no points.

**Advocate 1: the task is real and every input is known at T0. Concede.**

The prediction point, the target and the column timing hold (USE-1, USE-5, LEAK-37). I never argued otherwise. My
points concern the split, the text and the metric, not whether the task is real.

**Advocate 2: keep `dues_collected_after_default` and fix the note's form. Concede.**

This is my point 5. We agree on the conditional test, on LEAK-38, on the `Potential leak, kept on purpose:` note and
on naming the field in `fit_reason`.

**Advocate 3: keep the split family and rewrite the time basis. Concede the regime; dispute one sentence and the tag.**

- **Conceded.** The forced family stays. I asked for no key-based split (my point 2: "not a regime change").
- **Disputed: "SPLIT-22 forbids [a key-based split] on an unchecked key", taken as settling the order question.**
  The key is checked at short range, and the check does not use the scores. In 110 of 117 repeat pairs the
  later-numbered application has the higher enquiry score (split auditor). That direction is something only a time
  order explains, and LEAK-43's order test counts exactly that kind of evidence.
  - The evaluation file's position bears only on whether the order holds over the whole range. The split auditor reads
    it as separately numbered streams or a non-monotone mix, and I agree with that reading.
  - So: no order over the whole range (the forced split is right), but an order at short range.
  - SPLIT-32 puts `Time: Inferred` on "an order that tracks time" and `Time: Lost` only when none survives. Whether a
    short-range order is enough for `Inferred` is a question the rule leaves open, so it goes to the curator with this
    evidence, not as a silent `Time: Lost`.
- **Agreed on the rewrite:** the true numbers, the repeat-applicant order, and "not stationary" with the 2026-11-18
  credit precedents.

**Advocate 4: group the repeat applicants. Concede; we agree.**

We agree on the fix: a grouping on the connected components of rows with 44 or more equal features, the leaf
`L-FORCED.groups`, every row kept, and the rebuilt key put to the curator (LEAK-42, SPLIT-24).

One addition from the evidence: this finding refutes the competition's "one application per resident". So the time
basis and the notes should no longer quote that sentence as the reason the task needs no grouping. The domain
practitioner's USE-11 argument rests on it.

**Advocate 5: drop `stand_in` and declare `roc_auc` as `context` under MET-4's lesser-standing clause. Concede the relabel; dispute that the clause plainly applies.**

- **Conceded.** `stand_in` breaks MET-11 (Must), and option C invents a threshold (MET-7). Either option A or option B
  ships the dataset.
- **Disputed: that the standing condition plainly holds.** MET-4 names the competitions of lesser standing: "an old
  one, or one run by a community or a research group". It gives the full weight to "a metric set by a company that
  acts on it". This competition was set and run by American Express, a company. So applying the clause here extends
  it rather than applies it. That calls for a recorded exception naming the fact that sets the case apart
  (principles: a departure from a Should). It is not a case the clause already covers.
- **Unsupported: "AmEx did not act on this rubric".** No report shows this. It is an inference from the invented
  story. The facts that do stand are:
  - the competition was a campus recruiting game;
  - 30% of the final ranking went to the "approach";
  - the payoffs put the break-even PD near 0.40, which no credit P&L supports (domain practitioner);
  - AUC resolves models better: median |t| 22.6 against 7.0 (claim auditor).
- **Weight of the measurements.** Better resolution is a MET-10 factor; it is not evidence that the metric is "biased
  or wrong for the use case" (MET-4's test for a company's metric). The break-even argument is the only fact that
  meets that test.
- **Counterweight.** MET-10's new-kind-of-score factor counts for option A. So do the precedents that declared a
  company's custom metric: amex_non_iid_1m, coil_2000, credit_g, and phreshphish (Andrej, 2026-11-26).
- **What I ask.** This stays a weighing call for the curator, with both sides' evidence. If option B is taken, the
  `context` reason names the overruled original and the break-even fact, and the case is recorded as an exception to
  MET-4. It must not be filed as plain lesser standing.

**Advocate 6: provenance holds for a keep with an approximate fit. Concede the keep and the fixes; correct one strength.**

- **Conceded.**
  - The data is masked but real: the structural pairs hold, the generated probe raises no flags, and the blind
    reviewer reached the same reading.
  - Licence is no criterion.
  - A note on the two contradicted columns is the mildest remedy that works. I drop my request for neutral names,
    provided the note sits in those columns' descriptions in the README, where a user reads the name.
- **Correction.** PROV-3 is a **Must**, not a Should (provenance.md). The keep is still right. But under a Must the
  named test readings are a condition of the keep, not optional text. This is the heloc condition the precedent
  checker set.

**Advocate 7: worth benchmarking; copies and cleaning follow precedent. Concede.**

- Size, signal and the copy handling (LEAK-18, LEAK-19, LEAK-20) hold.
- I agree that the `Anonymized` tag stays with the marker added to the record.
- One fix the advocate calls optional should be applied: setting the three `annual_income` = 990,999,999 rows to
  missing (CLEAN-11). It is a Should, the fix is cheap and safe, and principles step 3 says such a fix is made.

**What is left for the mediator**

1. **Metric:** option A (a library budgeted score as `source`) or option B (`context` `roc_auc` as a recorded MET-4
   exception). This is a weighing call for the curator, with the evidence above.
2. **Time tag:** `Time: Lost` or `Time: Inferred` for an order that is checked at short range only (SPLIT-32). This is a
   question for the curator.
3. **Agreed by both sides:**
   - the applicant grouping (it goes to the curator as a LEAK-42 discussion point);
   - the rewritten time basis;
   - the LEAK-38 note;
   - the PROV-3 test readings (a condition of the Must);
   - the column notes;
   - Pran_Amex named as the earliest copy;
   - the code counts;
   - the 3 income rows set to missing;
   - the `Anonymized` marker.

</details>

<details><summary>Mediator</summary>

**Mediator: cobranded_credit_card_default (2026-11-30)**

Read: principles.md, metrics.md (MET-1 to MET-13), splits.md (SPLIT-22, SPLIT-24, SPLIT-32), split_tree.md
([ORDER.order]), provenance.md (PROV-3 and its tests), dataset.py, the record, the builder report, the seven phase-A
reports, both briefs and both rebuttals, and the four probe re-runs. One decisive experiment run. Tier `full`.

**Judgment record**

```text
Verdict: ship after changes.
Validity: USE-1/USE-5 hold (fit approximate); LEAK-37 holds for 46 columns; LEAK-38 applies to
  `dues_collected_after_default`: kept, conditional test passed (largest within-decile gap 2.9 points), note form to fix;
  LEAK-42 verdict 2 triggered (repeat applicants): fixed by a grouping on the rebuilt applicant, every row kept
  (SPLIT-24 calibrated link, accepted by the curator); SPLIT-22: the key is a checked order at short and middle range
  (pair direction 156 of 163), but the 12-month gap cannot be placed on it, so the forced family stays, leaf
  `L-FORCED.groups`; PROV-3 (Must) holds once the test readings are named (test 8 pairwise 66.6% dependent within
  class, test 4 0 of 71 uniform, test 7 no rule leaf, test 6 nestings 0 violations).
Value: TP signal clear (LightGBM 0.839, credit_score alone 0.774); MET-11 (Must) broken by `stand_in`, relabel either
  way.
Quality: CLEAN-11 on 3 incomes of 990,999,999; copies per LEAK-18/19/20; missing-code counts corrected; two column
  meanings the data contradicts, noted.
Weighed: source - (campus game, invented story, rows of unstated origin), size +, use case +, gap 0.
For the curator: issue 1, the metric (A library budgeted score as `source`, B `roc_auc` as `context` under a MET-4
  exception), a weighing call; issue 2, `Time: Inferred` (recommended, settled by the experiment below) against
  `Time: Lost`, a SPLIT-22 judgement call to confirm.
```

**Decisive experiment: the repeat-applicant link, exact, and the key's order by gap**

The split auditor's link used blocking on three column pairs (a lower bound). I made it exact by pigeonhole: a pair
that differs in at most 3 of 47 columns agrees fully on one of four disjoint column sets (`features[k::4]`, k = 0..3),
so blocking on each set finds every such pair (29,176 candidate pairs, largest block 154 rows; seconds).

| features equal (of 47) | pairs | gap <= 300 | 301-5,000 | > 5,000 |
|---|---|---|---|---|
| 47 | 0 (the 16 re-entries are already dropped) | | | |
| >= 46 | 33 | 28 | 5 | 0 |
| >= 45 | 119 | 91 | 28 | 0 |
| **>= 44** | **185** | 130 | 50 | 5 |
| >= 43 | 220 | 141 | 61 | 18 |

At >= 44 (rows with >= 20 of 47 present; missing equals missing): 184 connected components (183 pairs, 1 triple),
369 rows (0.46%). Label agreement 0.951 (0.962 within 300, 0.940 at 301-5,000).

Order check (SPLIT-22: evidence only a time order explains; the later application carries the earlier one's
enquiry):

| key gap | pairs | enquiry score higher on the later-numbered row | credit score lower on it |
|---|---|---|---|
| <= 300 | 130 | 110 of 117 (p 6e-25) | 65 of 72 |
| 301-5,000 | 50 | **44 of 44** (p 1e-13) | 12 of 12 |
| > 5,000 | 5 | 2 of 2 | - |
| first / middle / last third of the key | 53 / 63 / 69 | 47/49, 54/57, 55/57 | |

So the key orders an applicant's applications up to 5,000 numbers apart (6% of the range), in every third of the file,
not only at the shortest range. This answers the advocate's objection ("checked only within about 170 pairs at short
range"): the pairs are the check, the order is the key's for every row, as in labour_inspection_compliance (business
age within one organisation, pairs far apart) and fremtpl2 (renewal pairs), both `Time: Inferred`. What it does not
show: the order over the whole range (5 pairs beyond 5,000), and how many key numbers make a month. The evaluation
file looking like the first tenths (adversarial 0.66) says the competition's three files are separately numbered or
the mix moves back; it does not break the order inside the training file.

**Changes to make now (no decision needed)**

1. **Grouping on the rebuilt applicant (LEAK-42 verdict 2, Must; SPLIT-24 calibrated link; LEAK-43; the curator accepts
   the key).** In `_clean`, after the re-entry drop, add a column `applicant` and declare:

   * Rule (constants `LINK_MIN_EQUAL = 44`, `LINK_MIN_PRESENT = 20`): compare the 47 features with `product` coded and
     missing equal to missing. Two rows are linked when both have at least 20 of the 47 present and at least 44 of the
     47 are equal, at any distance in `application_key`. Find candidates exactly by blocking: for k in 0..3, group
     the full-file rows by all columns of `features[k::4]` (with missing as one sentinel value); every pair inside a
     block is a candidate; keep candidates with >= 44 equal. Groups are the connected components
     (`scipy.sparse.csgraph.connected_components`); `applicant` = the smallest `application_key` of the component
     (every unlinked row its own key), as a string. Expected: 185 links, 184 groups of 2-3 rows, 369 rows; assert
     these counts in the code or the notes.
   * `grouping = Grouping(on="applicant", labels="per_sample", prediction_unit="row", context="none", definition=...)`:
     one group is one applicant as the data show it, rows that agree on 44+ of 47 bureau and form values (what
     differs is what a second application changes: the enquiry score in 134 pairs, the credit score, the product in
     49, income); each application is one decision; context none, because at the second application the first one's
     12-month label is not known.
   * `split_leaf = "L-FORCED.groups"`, `TimeBasis("ForcedGroupedFromTemporal", ...)`; the chance rate in
     `splits_comment`: 130 pairs within 300 numbers against 0 at lags 20,001-20,300 (split auditor); label agreement
     0.951 against 0.745 predicted from features and 0.629 shuffled; ROC AUC on linked rows 0.871 random vs 0.841
     grouped, overall 0.8403 both.
   * Stop quoting "a resident can submit only a single application form" as a reason for no grouping; keep it only as
     the competition's statement, refuted by the pairs. It still supports dropping exact copies within 300 numbers
     (all 47 equal, including the enquiry score a second application would raise: a re-keyed form, LEAK-19).
2. **Rewrite `time_basis` (SPLIT-32, SPLIT-22; agreed by both).** Replace the refuted reasons: the default rise
   (21.8% to 27.8%) is about 1.6 of 6.0 points product mix, the rest applicant mix in the features; a small residual
   drift remains (about 1 point first to last tenth, z about 3.7); features predict the key half at 0.62. Add: the key
   orders an applicant's applications (the table above); the 12-month label delay cannot be placed on the key (no
   calendar, no rate of numbers per month), so no gap can be set and the forced step applies; the protocol reading
   is flat for LightGBM (mean gap +0.0002 ROC AUC, +0.0001 log loss, within sd and floor) with the foundation-model
   arm not run; the `card_payments_previous_year` missing share steps (17.8% / 14.9% to about 9%); "not taken as
   stationary" is for a person to set (AssumedStationaryRelation is human-only), so state that the 2026-11-18 credit
   siblings (give_me_some_credit, home_credit_default_risk, heloc) were not taken as stationary and that no person
   has given a reason here. Drop the 4,000-row log-loss figure (design-dependent).
3. **Record collection tags.** Add `Entities: Recur` (the source holds several rows of one applicant; a fact neither
   side raised, it follows from the link). `Time:` per issue 2 (recommended `Inferred`); update the Assessment line,
   whose "follows the charge-card share" reason is refuted.
4. **Metric label (MET-11, Must).** Drop `stand_in` and its "no library metric yet" reason (MET-11 says "whether or not
   the library holds it"; MET-10: the work counts against no option). Replace "ranks four models as ROC AUC does"
   with the 11-model reading: Kendall tau 0.82, 5 of 55 pairs reversed, the largest by about 5 SE; median paired |t|
   22.6 (AUC) against 7.0 (budget). Drop option C (precision at 40%: an invented k, MET-7). Then A or B (issue 1).
5. **`dues_collected_after_default` (LEAK-38, Should, narrows LEAK-10).** Turn the "Note (LEAK-10)" into a
   `Potential leak, kept on purpose:` note: undated field of an owner's release; within every risk decile of a model
   fit without it, filled rows default at the predicted rate (decile 0: 0.0% vs 0.6%, decile 5: 20.9% vs 21.3%,
   decile 9: 74.5% vs 72.2%, largest gap 2.9 points); never filled for the 18,229 applicants with no derogatory;
   dropping it costs 0.0006 ROC AUC; revisit if a source dates the field. Name it in `fit_reason`.
6. **PROV-3 readings (Must; a condition of the keep, as for heloc).** Name in the notes: test 1, the Kaggle copy equals
   the competition file cell for cell (0 differences, 80,000 x 49); test 4, 0 of 71 columns uniform within class;
   test 6, the nestings the dictionary implies hold with 0 violations (min <= max revolving credit, full-limit counts
   nested, oldest revolving <= oldest card <= oldest line), and repeat applicants carry their earlier enquiry; test 7,
   no rule leaf, best single feature 0.774 against 0.839; test 8 (pairwise form), 66.6% of 2,162 column pairs
   dependent within class (santander 5.1%, a real table 53%); income masked by one constant over a coarse scale, the
   default falling over its levels.
7. **`fit_reason` additions (USE-5, agreed):** the label is a bureau-level flag across all trades; the product risk is
   inverted against practice (charge 32.0% vs lending 11.1%) and the bad rate (24.6%) is far above a card book; the
   LEAK-38 field.
8. **Source (PROV, first publication).** Add Pranjalab/Pran_Amex (commit 0e3c1968, 2018-10-01) as the earliest copy of
   the data (byte-equal training file); keep prakharpartha as the earliest copy with the dictionary and the criteria.
9. **Column notes (CLEAN-1, both sides agree on a note, not a rename).** In the descriptions of
   `credit_on_cards_missed_one_payment` (filled and > 0 for 20,882 of 22,180 never-missed rows; above total accepted
   credit in 58.8%) and `utilization_cards_missed_payment_6m` (filled for 20,350 never-missed rows): the data
   contradicts the dictionary's meaning; names kept from the source's only primary document.
10. **CLEAN-11 (Should, cheap and safe):** the 3 `annual_income` = 990,999,999 (off the 247.751 grid) become missing;
    rows stay.
11. **Text:** missing-code counts 20 `missing` / 15 `na` / 10 `N/A`; probe figures from the 79,984-row re-runs; accept
    `meta_license_unknown` with a one-line reason (lending_club).
12. **`Anonymized` (selection.md; both agree):** keep the tag and add the record marker; the fact that sets it apart
    from home_credit_default_stability is masked values (income scaled by a hidden constant), not only masked names.

**Issues for the curator, ranked**

**Issue 1 (P6, MET-4 Should against a departure): which metric, A or B**

* **Problem.** The competition scored a budgeted processing score; it computes on every fold with the budget scaled
  to $2 per row (MET-2: scale a fixed budget to the fold), 37.5-38.5% processed.
* **What the score is on our folds.** The least-expected-cost policy labels no processed row a default (claim auditor:
  for all 10 models), so the score is a function of the order alone: points per row among the lowest-risk ~38%
  (Kendall tau 1.00 with the non-default share there). This matters for B's best fact: the break-even PD near 0.40
  never binds on our folds, since processing stops far below it. The score does not reward the odd payoff; it scores
  a budget-set approval share (38%, no lender's rate).
* **A (critic's lean; precedent checker's recommendation).** A general library metric (`budgeted_selection_score`,
  params: costs 5/10, points 100/100/-50/0, budget per row 2.0, labels from probabilities by least expected cost per
  dollar, p* about 0.45), `Metric.source`, MET-12/13 tests. Rests on MET-4 (a company set it; computable), MET-10 (a
  new kind of score, a budgeted top), precedents amex_non_iid_1m, coil_2000 (a top-k scaled to the fold), credit_g,
  phreshphish (new metric over the implemented `roc_auc`, 2026-11-26).
* **B (advocate's lean).** `Metric.context("roc_auc")` naming the overruled original. Rests on: a campus recruiting
  game, invented story, 30% of the final ranking on "approach"; AUC resolves models three times better (MET-10
  resolution); 5 reversals are noise-level in AUC (0.0008) but 5 SE in the budget score; the practitioner selects
  scorecards by AUC/Gini (MET-8). The critic is right that MET-4's lesser-standing clause names old, community and
  research competitions, and this one was set by a company: B is an extension, so it is recorded as an exception to
  MET-4 naming the fact (a recruiting game, not a decision AmEx acts on), not as plain lesser standing. "AmEx did not
  act on this rubric" is inferred, not shown.
* **My reading.** By rank, A is the default (MET-4 Should, and MET-10's new-kind factor). B's facts are MET-10 factors
  (resolution) plus a standing argument the clause does not name; the payoff argument is weaker than presented,
  because the payoffs do not move the score. B is defensible as a recorded exception; A needs no exception.
* **What would settle it:** the curator's weighing of standing (is a company's campus game "lesser standing"?). If
  B, consider an amendment of MET-4's clause rather than a one-off (it would also cover other recruiting contests).

**Issue 2 (P4, SPLIT-22 / SPLIT-32 collection fact): `Time: Inferred` or `Time: Lost`**

* **Settled fact (experiment above):** the later-numbered application of a repeat applicant carries the higher
  enquiry score in 156 of 163 pairs, 44 of 44 at gaps 301-5,000, in every third of the key. That is the kind of check
  SPLIT-22 accepts (labour_inspection_compliance, fremtpl2), and splits.md gives `Time: Inferred` when "an order that
  tracks time survives ... (an id, a case number)".
* **Advocate:** the check covers 0.46% of rows and short range; the key does not order the competition's three files;
  give_me_some_credit and heloc kept `Lost`. **Answer:** those two had no order check at all (file order only); here
  the check reaches 5,000 numbers in every part of the file. The three-file mismatch bears on the files' numbering,
  not on order inside the training file.
* **Recommendation:** `Time: Inferred`, with the judgement written into `splits_comment` and what would overturn it
  (dated applications, or pairs whose direction reverses at long gaps). The split does not change: with the order
  accepted, [ORDER.windows] still fails (no window length, the 12-month delay cannot be placed on the key), so the
  forced step and `L-FORCED.groups` follow either way. The curator confirms, as SPLIT-22 makes such an order a
  judgement call.

**Task gamer's exploits mapped**

| Exploit | Rule | Definition's note | New / known | Gain vs the note |
|---|---|---|---|---|
| Exact copies across the split | LEAK-18 / LEAK-19 / LEAK-20 | "Copies:" note (16 re-entries dropped, thin-file groups and the mixed group of 6 kept); dataset-check infos accepted | known | +0.0000 to +0.0001; the note gives no gain and none differs |
| Number-format features | probe 17, class-dependent recording (LEAK, recording) | "Note (probe 17)": format alone 0.760 from missingness and zeros | known | added to the full model -0.0012 to 0.0000; alone 0.814 with a wider set (missing flags + digits), same mechanism |
| Row position | SPLIT-22 / row-order leak | `application_key` a non-feature; shipped frame shuffled (Spearman -0.005) | known | -0.0011 to 0.0000 |
| 1-NN training label (gamer: no gain) | LEAK-42 / LEAK-43 (entity) | none: the gamer looked at exact copies only | **new** (split auditor's finding) | linked rows 0.871 random vs 0.841 grouped; fixed by change 1 |
| Field timing unverified (`card_payments_previous_year`, `amount_due_active_cards`, `dues_collected_after_default`) | LEAK-38 | "Note (LEAK-10)" on `dues_collected...` only | known for one field; no column costs over 0.005 when dropped | change 5 |

No `Potential leak, kept on purpose:` note exists in the definition; change 5 adds the only one.

**Agreed facts**

* 79,984 rows x 47 features, 24.6% default; every feature dated T0 by the dictionary; dtype probe 0 flags.
* Kaggle copy = competition file cell for cell; Pran_Amex (2018-10-01) is the earliest copy of the data.
* No exploit beats the honest LightGBM (0.8390, noise about 0.0005); train-vs-test classifier 0.503.
* `dues_collected_after_default` passes LEAK-38's conditional test; drop cost 0.0006.
* Repeat applicants are real (0 at chance lags), the label travels, the grouping fixes it; both sides recommend it.
* The forced family is right; the alternatives on the key cost nothing measurable (forward minus contemporaneous
  +0.0002 ROC AUC; contiguous-block CV 0.8408 vs 0.8415).
* Two time-basis reasons are refuted (product share; no residual trend); missing-code counts 15/10.
* Data masked but real (PROV-3 readings above); licence no criterion.
* `stand_in` breaks MET-11; option C breaks MET-7.

**Consistency with precedent**

* **Followed:** forced split for undated application-time credit default (give_me_some_credit, home_credit_default_risk,
  heloc, credit_card_clients_default; Andrej 2026-11-18); provenance keep with named tests (heloc 2026-11-09,
  bad_customer_detection, hackerearth_bank_fears_loanliness); undated field kept with a note
  (predict_students_dropout `Scholarship_holder`, 2026-11-12); copies (wine_quality, audiology, ai4d_tanzania,
  ljubljana_primary_tumor, coil_2000); calibrated-link grouping (aps_failure trucks, `L-FORCED.groups`); licence
  (lending_club).
* **Departures, with the fact that sets this case apart:**
  * `Time: Inferred` against give_me_some_credit / heloc (`Lost`): an order check those cases lacked (156 of 163
    pairs, up to 5,000 apart); aligned with labour_inspection_compliance and fremtpl2.
  * Order accepted but not used for the split, unlike wine_quality: here a 12-month label delay that cannot be placed
    on a key without a calendar; wine_quality had no label delay. The precedent checker's earlier distinction ("fully
    explained by charge-card share") is refuted and must not be reused.
  * Metric B would depart from amex_non_iid_1m, coil_2000, credit_g and phreshphish: it needs the recorded exception
    to MET-4 described in issue 1. A follows them.
* **Cross-dataset (not this dataset's issue):** 15 definitions carry `Anonymized` without the record marker (precedent
  checker).

</details>
