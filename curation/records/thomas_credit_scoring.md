---
unique_name: thomas_credit_scoring
name: Thomas credit scoring data (Credit Scoring and its Applications)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
- 'Target: Unknown'
- Database Snapshot
original_source: Other
year: '2002'
collection_period: Unknown
domain: finance
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://arxiv.org/abs/2605.18147
- https://github.com/deepanshu88/Datasets/blob/master/CreditData/Loan%20Data.csv
- https://listendata.com/2019/08/datasets-for-credit-risk-modeling.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public pages and a preview of a public copy of the data, NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> 2nd Tier`, priority 1: the 1,225-applicant teaching file of the textbook Credit Scoring and its Applications (Thomas, Edelman and Crook, SIAM 2002), application scoring with 14 inputs; a data dictionary circulated with it reportedly says the values were altered for teaching, the money columns carry tell-tale offsets, and no date or population is given, so it is at best a small, dated companion of `credit_g`.
- Source: Thomas, Edelman, Crook, Credit Scoring and its Applications, SIAM, Philadelphia, 2002 (library records list "1 CD-ROM" with the book; the CD's text not read); second edition SIAM 2017 (not checked for the data). The copy read: github.com/deepanshu88/Datasets, CreditData/Loan Data.csv (linked from listendata.com's "Datasets for Credit Risk Modeling", which reproduces the dictionary), 1,225 rows x 15 columns, `;`-separated: YOB (two digits, 99 unknown), NKID, DEP, PHON, SINC (spouse's income), AES (employment status, 11 letter codes), DAINC (applicant's income), RES (residential status, 5 codes), DHVAL (home value), DMORT (mortgage outstanding), DOUTM, DOUTL, DOUTHP, DOUTCC (outgoings on mortgage or rent, loans, hire purchase, credit cards), BAD (1 bad, 0 good): 323 bad, 26.4%, the size and rate of Baesens et al. 2026's PD11. A search engine's summary of the dictionary's notes (publicdict.pdf on a Masaryk University course page, which answers automated requests with a bot check, so not read) says "the data have been altered so that no scorecard which may be estimated from them will have any commercial reliability, accuracy or meaning" and that it is for practice only: to read in the book or the dictionary before this record moves.
- Preview (2026-11-30, the copy above): every DHVAL above 0 is a multiple of 8, the most frequent values being (28,928 x37, 8,928 x32, 48,928 x28, 54,464 x26, 34,464 x23; last four digits 8,928, 3,392, 4,464, 2,464 ...), DMORT holds 4 in 94 rows, outgoings are multiples of 4: a transformation of the money values, as the dictionary's note says; the patterns are not split by class (a gradient-boosting model on the values modulo 1,000 alone: ROC AUC 0.57, 5-fold, against 0.62 for all columns and 0.63 for logistic regression, a weak task); 23 rows duplicated in full, 28 in the features; DHVAL with odd digits appears almost only for owners (564 of 624). Baesens et al. 2026 report ROC AUC 0.65 (TabPFN-3) and 0.62 (CatBoost) on it.
- Use case: a lender scores an application for a consumer loan at the time of application, accepting or declining; fit approximate (altered values, no date, population and the bad definition not read; outgoings, hire purchase and the codes point to a UK lender). Collection: applications at unknown dates, the bad outcome after a performance period the copy does not give; type `Database Snapshot` (no date per row).
- Split: leaf L-FORCED.random (Random, `ForcedIIDFromTemporal`) because the use case scores new applications (DB.meets: new cases one by one), no order is recorded or can be rebuilt (ORDER.order: no), nothing can be measured for a stationary reading and no person has given a reason (FORCED.test, FORCED.reason: no), and one row per applicant leaves no unit to group (FORCED.groups: no), as `credit_g`; open: whether the book's text dates the sample.
- Siblings and duplicates: `credit_g` (`Yes`, the German credit data of 1973-1975, 1,000 applicants, `ForcedIIDFromTemporal`): the same task on another small, old application file, so no duplicate (PROV-4); `homeq_default_prediction` (`No (Retired)`, `Data Quality Issue`: the classes of the Baesens textbook HMEQ file were generated differently): here the alteration does not track the class in the preview, the difference that keeps this from a fast reject; `lgd` (`No`, the Baesens textbook LGD file, `Not Representative`) and `mortgage` (`Yes`, the Baesens textbook panel, shipped after review); `give_me_some_credit`, `home_credit_default_risk`, `lending_club`, `pakdd_private_label_credit` (larger application-scoring tasks). No other record of this file found (grep by name, columns and book). External collections: Lessmann, Seow, Baesens, Thomas 2015 (EJOR 247(1)) list a 1,225 x 14 retail set used by Yu et al. 2009b in their survey table; Baesens et al. 2026, PD11.
- Better data: `bondora_p2p_loan_default` (Bondora public loan dataset, European consumer P2P loans 2009-2020, about 200k loans, default within 12 months; screened as `TBD -> Yes`) and `prosper_loan_data` (Prosper's loan export, 113,937 US P2P loans 2005-2014; screened as `TBD -> Yes`): application default on real, dated loans, about 100 times larger; the larger application files already on record (`credit_g` is as small, `home_credit_default_risk`, `pakdd_private_label_credit`, `give_me_some_credit`) cover the task too (data scout, 2026-11-30). The priority stays at its floor of 1.
- Papers and pages: the book (not read); listendata.com's dataset list with the dictionary; Lessmann et al. 2015, Table 1; Baesens et al. 2026, Tabular Foundation Models for Credit Risk Prediction (arXiv 2605.18147, Table 2, PD11).
- Metric: none found from the source (the book and its CD not read); Baesens et al. 2026 report many metrics and rank on ROC AUC (one ranked criterion), so the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: read the dictionary's note and the book's description first: values altered on purpose may make the rows generated in the sense of PROV-3 (SEL-16, `AHDS`), though the class does not follow the alteration here; the bad definition and the outcome window are not known (USE-5); the population, country and years are not known (`collection_period` Unknown; `Outdated` likely, SEL-18); the codes 0 for no response mix with true zeros in the money columns (DHVAL, DMORT: "no response or non-owner"); 23 full duplicates; YOB two-digit with 99 unknown; the licence of the book's data is not stated (EV-4, no criterion).
- Priority: gap 0 (finance 18 accepted, binary not thin), use case 0 (application scoring is the book's subject, but the data's lender, period and decision are not documented), source 0 (a textbook companion file reached only through third-party copies), shape + (1,225 applicants, 14 mixed features), risk - (values altered on purpose, a weak task: ROC AUC about 0.62-0.65).

Found as a public dataset of Baesens et al. 2026, "Tabular Foundation Models for Credit Risk Prediction: A Dedicated Review and Empirical Comparison" (arXiv 2605.18147, Table 2, PD11 Thomas): 1,225 rows, 14 variables, default rate 26.4%; cited as Thomas, Edelman and Crook (2002), Credit Scoring and its Applications, no link given.
