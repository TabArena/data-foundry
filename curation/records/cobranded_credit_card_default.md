---
unique_name: cobranded_credit_card_default
name: Co-branded credit card defaults
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
- 'Target: Fixed Delay'
- Database Snapshot
year: '2018'
collection_period: Unknown
domain: finance
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/thedevastator/predicting-co-branded-credit-card-defaults-in-re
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
