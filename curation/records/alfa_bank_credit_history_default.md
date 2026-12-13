---
unique_name: alfa_bank_credit_history_default
name: Alfa-Bank credit history data competition (Data Fest 2022, ODS.ai); Alfa BKI dataset
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
decision_markers:
- Needs extensive data wrangling
- Anonymized
tags:
- Non-IID (Temporal)
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Database Snapshot
original_source: Other
year: '2022'
collection_period: Unknown
domain: finance
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
source_links:
- https://ods.ai/competitions/dl-fintech-bki
- https://huggingface.co/datasets/mllab/alfa_bki
- https://huggingface.co/datasets/pytorch-lifestream/alfa-scoring-bki
v2_path: datasets/_dev/tabarena-v0pt2/alfa_bank_credit_history_default_1m/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: Alfa-Bank's 2022 credit-bureau competition (ODS.ai): 3,000,000 loan applications, each with the applicant's credit-bureau history and a default flag, for the bank's decision to issue the loan; the bank and target of `alfa_battle_2_0_task_2`, from bureau records instead of card transactions.
- Source: Alfa-Bank with ODS.ai, competition dl-fintech-bki (2022; the ODS page timed out here, so the dates, participants and metric are the scout's: 2022-06-04 to 2022-07-31, 447 participants, ROC AUC); data on Hugging Face as mllab/alfa_bki (CC BY 4.0; one train split of 3M applications in 12 parquet files, 1.12 GB) and pytorch-lifestream/alfa-scoring-bki (names the ODS competition; train_data with 26.2M product rows, test_data with 4.72M, train_target and test_target files). As published (mllab card): per application an `id`, a `history` (one entry per credit product, each with documented fields: days since opening and to the planned and actual closing, limit, balance, overdue amounts, late-payment counts by bucket, utilisation ratios, monthly payment statuses `enc_paym_0..n`, holder type, status, currency and credit type) and `flag` (1 when the client defaulted). The values are binned and encoded per field; every field is described.
- Use case: the bank scores an applicant at application from the bureau history to decide whether to issue the loan (mllab card: models "that predict applicant default"); fit direct; regime temporal by the competition's design (test applications from the months after training, per the scout), though no calendar date ships per application.
- Siblings and duplicates: `alfa_battle_2_0_task_2` (Yes, DF: Yes; AlfaBattle 2.0 card transactions, default on a credit product) and `alfa_battle_2_0_task_1` (`No`) come from the same bank with other data; the same lender and target with other inputs and applications make a distinct task (PROV-7); whether the applicants overlap is unknown. No other record of the BKI data (grep: alfa, lifestream, dl-fintech). External collections: none in our vocabulary; the pytorch-lifestream Hugging Face organisation hosts a copy.
- Better data: a related task next to `alfa_battle_2_0_task_2`, and from the curator's Zotero collection (item 141, pytorch-lifestream); no further search this round.
- Papers and pages: the ODS.ai competition page (not readable here); the two Hugging Face cards; the pytorch-lifestream library.
- Metric: ROC AUC, the competition's leaderboard metric per the scout (MET-4), not confirmed on the ODS page; it is the fallback too; inputs none.
- Risks for /add-dataset: sequence data: aggregate the products per application as the competition's solutions did (`Needs extensive data wrangling`; the precedent of `alfa_battle_2_0_task_2`, CC 2026-10-13); no calendar date per application, so the temporal split rests on the competition's train and test parts and on whether the test labels are open (the pytorch-lifestream viewer shows test_target as locked) (SPLIT-7, SPLIT-19); binned and encoded values are documented per field, so no `Anonymized` marker (as on `home_credit_default_stability`), but read the encoding of each field; the day counts are relative to the data collection date, so check that no field is recorded after the application (LEAK-10).
- Priority: gap 0 (finance, binary and temporal not thin), use case +, source + (an organiser-run competition and a documented field list), shape + (3,000,000 applications), risk - (sequence aggregation, no dates for the split).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through a related task next to `alfa_battle_2_0_task_2`; the curator's Zotero collection, item 141: "pytorch-lifestream (PyTorch-Lifestream)".
- as published: 3,000,000 applications (Hugging Face train split, 1.12 GB parquet), each with the applicant's credit-bureau history: one record per past credit product with about 37 fields (amounts, limits, overdue ...; target: flag: the applicant defaulted on the loan (binary); metric ROC AUC; access: open, registration.
- Why: same bank, same default target and the same application decision as alfa_battle_2_0_task_2, but the inputs are bureau records instead of the bank's card transactions; may be read as the same task by the curator | Real bank credit-bureau data at scale, with a lending decision and an organiser-defined target and metric.
- Adds: about three times the applications, newer, licence stated (CC BY 4.0 on Hugging Face) where the AlfaBattle files carry competition rules; caveats: anonymized, sequence data needing aggregation like task 2, and the competition test labels are likely not public | Bureau-history features, unlike the card transactions of ...

**Assessment (AI, 2026-11-08):** size check for the large-datasets review: 3,000,000 labelled applications (one row each; the ids follow the application date), built from 26,162,717 credit-product rows x 59 fields, aggregated per application (the organisers' baseline makes 419 count features); the call stands at priority 3, with one fact for the curator under PROV-3: the competition rules call the histories "fictitious".
- As published: ODS.ai "Data Fest 2022. Соревнование на данных кредитных историй" (https://ods.ai/competitions/dl-fintech-bki), organiser АО «Альфа-Банк», operator ООО «Соревнования анализа данных» (rules, 1.2), 2022-06-04 to 2022-07-31, 447 participants, 1,625 submissions, "Метрика соревнования – ROC AUC"; test loans come from the K months after the M months of the training loans, scored on public and private parts. The data tab (https://ods.ai/competitions/dl-fintech-bki/data) lists train_data (305 MB zip), test_data (55 MB), train_target.csv (28 MB, `id`, `flag`), test_target.csv (4 MB, ids only), description.xlsx and sample_submission.csv. The pytorch-lifestream copy on Hugging Face (its card links the ODS page): train_data 26,162,717 rows x 61 columns (`id`, `rn`, 59 fields) and test_data 4,724,601 x 61 (datasets-server); train_target has 3,000,000 ids, 106,442 with flag 1 (3.55%, counted here); test_target has 500,000 ids (3,000,000 to 3,499,999) and no flag. mllab/alfa_bki (CC BY 4.0, created 2023-10-30) holds the same 3,000,000 training applications nested as `id`, `history`, `flag` (3,000,000 x 3, 12 parquet files, 1.12 GB). description.xlsx: "Заявки пронумерованы так, что более поздним заявкам соответствует более поздняя дата" (a later application has a higher id); `rn` orders the products by opening date; numeric fields are cut into intervals and each interval gets a number "случайным образом" (at random), and categorical fields are recoded to random integers.
- The task's table: one row per training application, 3,000,000 (stated), each with its label; 8.72 products per application on average (computed, 26,162,717 / 3,000,000). The 500,000 test applications have no public labels, so the temporal split is cut within the training ids by their stated date order. Inputs: 59 fields per product (25 monthly payment statuses `enc_paym_0..24` and 34 others), aggregated per application; the organisers' boosting baseline (https://github.com/SmirnovValeriy/dl-fintech-bki, `gb_baseline/baseline.ipynb`) one-hot encodes every field and sums per application into 3,000,000 x 421 (419 features with `id` and `flag`), CV ROC AUC 0.763.
- Access: open on Hugging Face, no login; 404 MB (training parquet) plus 73 MB (test) for the lifestream copy, 1.12 GB for mllab's. The rules (Rules_Data_Fest_2022.pdf, linked from the ODS page, 6.1.5 and 6.1.9) forbid participants to reproduce, publish or pass on the data without the organiser's written consent; the CC BY 4.0 copy came later, and its card does not say who posted it (a note, EV-4).
- Changes the call: (1) the rules state the task as a model that takes "данные вымышленных кредитных историй" and predicts the "вероятность дефолта вымышленного клиента" (fictitious credit histories, a fictitious client; 3.3), while the ODS page asks to "решить задачу кредитного скоринга клиентов Альфа-Банка" on data that are "тщательно анонимизированы", and the mllab card says the data come "from the real data source of credit history bureaus". The curator decides whether "fictitious" is the legal wording for anonymised records or a generated table (PROV-3, SEL-16); the accepted sibling `alfa_battle_2_0_task_2` was re-hosted for the same Data Fest 2022, and whether its competition carried the same wording was not checked. (2) Random bin numbers remove the order of every amount, count and day field, so these become categorical codes: the same kind of value replacement for which `alfa_battle_2_0_task_2` carries `Anonymized`; the marker may apply here too (the screening said no marker). (3) The stated id order settles the screening's "no date for the split" risk: the split is temporal by id (SPLIT-7). Priority: gap 0, use case + (the organiser names credit scoring of Alfa-Bank's clients), source + (an organiser-run competition with a field description), shape +, risk - (aggregation, the PROV-3 question): 3, unchanged.
- Not checked: what "fictitious" covers (no test of PROV-3's Methods run on the data); the values of M and K; whether the applicants overlap with `alfa_battle_2_0_task_2`; who posted mllab/alfa_bki.

CC (2026-11-08, Lennart): accepted for adding (`Yes`) in the screening review of the large candidates, round 2 (wide tables outside biology and medicine, tables with 2M+ rows).

**Assessment (AI, 2026-11-08):** the accept is provisional on PROV-3's tests at /add-dataset: the competition rules (3.3) call the data "fictitious credit histories", the ODS page "carefully anonymised", the mllab card "from the real data source of credit history bureaus" (consistency check of 2026-11-08). The random bin numbers are the value replacement for which alfa_battle_2_0_task_2 carries `Anonymized`.

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (made: gap 0 recorded as an exception to SPLIT-10 serving SPLIT-14, as for alfa_battle_2_0_task_2; the frame size of 2,503,777 of 3,000,000 explained; a CLEAN-19 note on the bag-of-codes counts; the id-order quote checked, description.xlsx sheet 1 row `id`: "Идентификатор заявки. Заявки пронумерованы так, что более поздним заявкам соответствует более поздняя дата." (Application id. The applications are numbered so that a later application has a later date.), so SPLIT-7 is tested); rebuttal round skipped under the budget rule; disputed: SPLIT-22 (`time_index` as an input), SEL-16/PROV-3 ("fictitious" in rules 3.3); for the curator: issues 1-2. Priority 3: gap 0, use case +, source +, shape +, risk - (the "fictitious" wording open, recency lost in the aggregation).

**Assessment (AI, 2026-12-01):** port of the definition onto main's API and record rules; Lennart's curation is unchanged. Definition: one publication `Source` in place of the old source fields; `version_of` and `version_comment` removed (the `_1m` name carries the collection's budget); the custom split replaced by the declared one, `Temporal(splits=..., exclude_test_entities_on="client_key")`, with the same windows and the same repeat-client filter; the container now keeps every earlier application and a benchmark sub-samples each train side (until now the definition drew a random 1M itself); `split_leaf = "L-ORDER.exception"`. Record: collection type `Database Snapshot` (no date per row; the organiser's field description states the id order, `Time: Inferred`), `Samples: Over Time`, `Target: Varying Delay` (a default flag with no stated horizon, as on alfa_battle_2_0_task_2), `Entities: Recur` (repeat clients linked by their bureau histories), `collection_period: Unknown` (the source gives no dates). For the curator: the horizon (H) and issues 3 to 5 of the review. The README is not regenerated (no build).

CC (2026-12-03, Andrej): the declared horizon (windows of 250,000 applications, about 2 months; a gap of 720,000 applications, about 6 months; the newest three windows, test ids 2,250,000-2,999,999) is checked, chosen in place of the competition's 500,000 with no gap so that a refit at a window's start trains only on loans whose default had time to show, with every window above the 50% floor (50.9% to 67.5%) (review H, change, C).

CC (2026-12-03, Andrej): the competition rules' "fictitious credit histories" are read as legal wording for anonymised records: the data hold the same clients' bureau reports read again at later applications, months apart by their id distance, with a lender's outcomes across them, which no generator of rows produces; the dataset stays with `Anonymized` (review issue 1, change, A).

CC (2026-12-03, Andrej): no exception to the gap rule is signed off; the horizon's gap of 720,000 applications replaces the no-gap split (review issue 3, settled by review H's C).

CC (2026-12-03, Andrej): a benchmark's train sample of this application order is to come from a sampler for an order without a calendar (the newest N rows or random rows), which the framework does not have yet; no nominal time unit is set, so the definition does not build until then (review issue 5, change, C).

CC (2026-12-03, Andrej): `time_index` (the application id) stays the time column that orders and splits the applications but is no model input; declared `time_of="label"`, with the reason that it dates the application, not the label (review issue 2, change, B).

CC (2026-12-03, Andrej): the application id is no input because a running id lies beyond the training range in every test window and cannot generalise; the running-id warning is moot and not accepted (review issue 6, change, B).

CC (2026-12-03, Andrej): no window under the floor of half is left to accept: under the horizon's windows the oldest trains on 50.9% (review issue 4, ok, C as implemented).

**Assessment (AI, 2026-12-04):** protocol line for a client's later application added (review issue 9, B): the later application lists the earlier loan with its payment record (+0.08 to +0.10 ROC AUC on linked test applications) and its default flag ranks the earlier default at 0.96 to 0.97; no shipped column keys a client, so the honest score is unaffected (LEAK-9).

CC (2026-12-04, Andrej): the notes and the splits comment state the protocol for a client's later application, which may list a test application's loan with its record and carry its outcome: each test row is predicted from the training side and its own features only (review issue 9, change, B).

CC (2026-12-04, Andrej): the newest 150,000 applications (ids from 2,850,000) are dropped, as their default rate falls below any earlier period and immature labels cannot be ruled out; 2,850,000 remain. The windows move back 150,000 (test ids 2,100,000-2,849,999), and the oldest trains on 48.3%, accepted as the curator's exception for the floor (review issue 8, change, B).

CC (2026-12-04, Andrej): the declared split (temporal on the application order `time_index`, three windows of 250,000 applications, test ids 2,100,000-2,849,999, a gap of 720,000 applications, training sides without the applications linked to the window's clients, the oldest at 48.3% as the floor exception of review issue 8) is checked and signed off as declared.

CC (2026-12-04, Andrej): the declared metric (ROC AUC, the competition's metric) is checked and signed off as declared.

CC (2026-12-12, Andrej): the application id is declared an order without a calendar (windows in rows, no time unit), so a benchmark trains on the newest 1M applications of each train side; the definition builds (review issue 5, a, implementing C).

CC (2026-12-12, Andrej): the constant-column warning on `pre_loans3060__4` is accepted: its only non-zero application lies in the ids no window trains or tests on, so the column is 0 in every shipped row; it stays as the organiser encoded it (review issue 8, A).

CC (2026-12-12, Andrej): the repeat-client link key leaves out `enc_loans_credit_type`, which the source recoded twice on products of every age, and links histories from 5 products (review issue 10, change, B): 80,271 links join 136,321 applications into 63,836 clients, none in a shuffled control; the training sides leave out 5,696, 4,120 and 3,832 linked applications, newest window first.

CC (2026-12-12, Andrej): the gap is 670,000 applications, the estimate of the default's delay (about 4.7 to 5.7 months): 670,000 and 720,000 both lie inside the ±10% of the conversion from ids to months, and the data place no edge of the delay between them, so the gap is chosen within that range, with the effect that every window trains on half the data or more (67.5%, 58.8% and 50.0%); no floor exception is left to accept (review issue 11, change, B).

CC (2026-12-12, Andrej): the declared split (temporal on the application order `time_index`, three windows of 250,000 applications, test ids 2,100,000-2,849,999, a gap of 670,000 applications, training sides without the applications linked to the window's clients on the key of review issue 10, 67.5%, 58.8% and 50.0% of the 2,850,000) is checked, as changed by review issues 10 and 11.

**Assessment (AI, 2026-12-12):** issues 10 and 11 applied, recounted on the definition's own key and windows: training sides 1,924,304 / 1,675,880 / 1,426,168 applications (67.52% / 58.80% / 50.04%), each test window 250,000 (8,652 / 8,651 / 8,753 defaults); 45 / 47 / 32 test applications have a linked earlier application that defaulted and default at 22.2% / 25.5% / 25.0% (other linked 2.5%, unlinked 3.5%); the returners' delay curve on the new key gives about 3.2% to 3.4% of the newest million training defaults not yet shown at a window's start (2.8% to 2.9% at 720,000); ids 1,930,000-2,099,999 are in no split, so `pre_loans3060__4` (only application 2,004,475) stays constant and its acceptance holds. `dataset check`: 0 errors, 0 warnings (`splits_train_under_half` no longer fires). Text fixes applied: the threshold's reason, the exclusion's reason, the credit-type recodes on the feature side, the SPLIT-15 sentence, the duplicate counts on the 2,850,000 kept (51,804 / 16,423 / 12,408), the `GAP` docstring ("most" defaults, with the curve). The ODS page showed 449 participants on 2026-12-12 (447 when the screening read it).

## Review

**Outcome:** added as `alfa_bank_credit_history_default_1m`. Alfa-Bank's credit-bureau default task of Data Fest 2022
(ODS.ai): will a loan applicant default, from the products in their credit-bureau report at application? One row per
application, 417 inputs (416 counts of each code of each of the 59 product fields, as the organisers' boosting baseline
counts them, and the number of products); the application id `time_index` orders and splits the rows and is no input
(2026-12-03). Three temporal windows of 250,000 consecutive applications by id, of the oldest 2,850,000 (the id order is stated by the
organiser), each trained on the applications up to 670,000 before it (about 5 months, issue 11) without the window's repeat
clients (linked from 5 products without the credit type, issue 10); a benchmark samples 1M of each training side. ROC AUC, the competition's metric. The competition rules'
"fictitious" is read as legal wording for anonymised records (2026-12-03).
Verdict: ship after changes; the definition imports but does not build until the framework has a train sampler for an
order without a calendar (issue 5).
Validity: the source is the organiser's files, and the data hold the same clients' reports read again months apart
(issue 1, resolved); the bank's history runs "up to the moment of the application", so no input is recorded after it;
no column leaks; the id order is quoted from the organiser's field description; repeat clients are removed from
training; a gap of 670,000 applications (about 4.7 to 5.7 months), the estimate of the default's delay; the newest 150,000
applications, whose default rate falls below any earlier period, are cut (issue 8); every window trains on half the data
or more (67.5%, 58.8%, 50.0%).
Value: untuned LightGBM 0.725 ROC AUC on the windows of 2026-12-03 (linear 0.678); about 8,650 to 8,750 defaults per test window.
Quality: the counts lose the order and recency of the products (0.73 here against 0.783 best private on the
sequences): a note, not a defect. The organiser's interval codes were cut once over the whole release, the
competition's test most likely included, so no split avoids them (issue 7, kept with the note).
Weighed: + size, + organiser files with a field description; - the rules forbid passing the data on (in the licence
field); - recency lost in the aggregation. Second round (2026-12-12): issues 10 and 11 decided (B, B); nothing open.

**Main points:** Decided 2026-12-03: the horizon (250,000-application windows, a gap of 720,000), issue 1 (keep as
anonymised records), issues 2 and 6 (`time_index` no input), issue 3 (settled by the horizon), issue 4 (no window under
half), issue 5 (a sampler for an order without a calendar; built 2026-12-12 as windows in rows with no time unit, the newest 1M applications, a). Decided
2026-12-04: issue 7 (the organisers' interval codes kept with the note, A), issue 9 (the protocol line for a client's
later application, B), issue 8 (the newest 150,000 applications cut, B; the oldest window then trains on 48.3%, accepted as the floor exception). Decided 2026-12-12: the `dataset_constant_column` warning on `pre_loans3060__4` accepted (issue 8, A). Nothing open from the first round.
Decided 2026-12-12 (second round): issue 10 (the link key without the credit type, from 5 products, B) and issue 11 (a gap
of 670,000 as the delay estimate, no floor exception, B). Nothing open.

**Record judgment:** valid source (Alfa-Bank's files on the competition's data tab, with a field description and a
baseline); the record's fields agree with the definition (binary, temporal, finance, 2022). The `Anonymized` marker
is set, as on alfa_battle_2_0_task_2: every amount and day count is replaced by a randomly numbered interval. No one on the panel disputes the marker.

**Horizon:**

* **Verdict:** windows of 250,000 consecutive applications (about 2 months) with a gap of 720,000 applications (about
  6 months), the curator's choice (2026-12-03, option C): a refit at a window's start trains only on loans whose default
  had time to show; no source gives a calendar horizon or a refit cadence[^h-s12].
* **Length:** 250,000 applications, about 2 months (0.7 to 0.85 months per 100,000 applications, from the payment
  records of products open in two linked reports); half the competition's test of 500,000.
* **Gap:** 720,000 applications, about 6 months: the earlier loan's default rate of returning clients falls to 0.54% at
  6-8 months and 0.10% at 9-12, so almost every default has shown by then. Since issue 11 (2026-12-12, B): 670,000
  applications, the delay estimate of about 4.7 to 5.7 months, within the conversion's uncertainty of 720,000.
* **Time frame:** the 3,000,000 labelled applications in the organiser's id order; the competition's own 500,000 test
  applications have no public labels. Test ids 2,250,000-2,999,999; each train side keeps every application before the
  gap without the window's repeat clients (1,527,649 to 2,025,789, 50.9% to 67.5%), and a benchmark fits on a million
  of them.
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | 500,000 applications, no gap | ids 2,500,000-2,999,999, 2,000,000-2,499,999 and 1,500,000-1,999,999 | 3 x 500,000, all tested (at the 500,000 test cap) | the competition's own test size | no source on a refit cadence; the oldest window trains on 49.7% (issue 4) |
  | B | 250,000 applications, no gap | the newest three half-size windows, ids 2,250,000-2,999,999 | 3 x 250,000, all tested | every window trains on about 75% or more (the oldest just under 75% once its repeat clients leave; corrected in the recheck of 2026-12-01, was "75% or more") | no reason from the use case; half the test rows |
  | C | 250,000 applications, gap of 720,000 applications (about 6 months; added 2026-12-02) (implemented) | the newest three 250,000-application windows, each trained on the applications up to 720,000 before it (`TemporalSplits(window=250_000, unit="rows", n_windows=3, gap=720_000)`) | 3 x 250,000, all tested; train shares 67.5%, 59.2% and 50.9% after the repeat-client filter | trains only on loans whose default had about 6 months to show, by when re-applying clients show almost all defaults; every window above the 50% floor, so issues 3 and 4 need no exception | half the test rows; the months per application are estimated (0.7-0.85 per 100,000); 0.002-0.007 ROC AUC lower than no gap at equal training size |
  | D | 250,000 applications, gap of 500,000 applications (about 4 months; added 2026-12-02) | as C with `gap=500_000` | 3 x 250,000; train shares 74.8%, 66.5% and 58.2% | the shortest time a 90-day default needs to show (first instalment plus 90 days); more training data than C | defaults that show 4 to 6 months after the issue still train in |

**Andrej (2026-12-02, discuss):** Why didn't you add a gap? Is it realistic to assume there shouldn't be one?

**Answer (AI, 2026-12-02):** no, a gap is realistic: a default is known only months after the loan is issued, so a scoring model refit at a window's start cannot have the labels of the loans issued in the months before it, and the shipped split trains on them. The data put that delay at about 3 to 6 months, which is about 360,000 to 720,000 applications.
  - The label: "1 – факт ухода в дефолт" (description.xlsx); neither the competition page nor the rules give a horizon or a days-past-due rule. In retail lending a default is usually 90 or more days past due within 12 months of the issue, so it cannot show earlier than about 4 months after the issue (the first instalment plus 90 days).
  - Months against ids: products open in both of a client's linked reports gain payment-record months with the id distance (issue 1's answer): about 0.7 to 0.85 months per 100,000 applications (median 3 months at 300,000-500,000 ids apart, 5 at 500,000-750,000, 6 at 750,000-1,000,000). So a window of 500,000 applications spans about 4 months and the 3,000,000 applications about two years.
  - When the default becomes known, from the clients who came back: among linked pairs the earlier loan's default rate is 2.35% to 3.06% when the second application came within 2 months, 1.63% at 3-5 months, 0.54% at 6-8 and 0.10% at 9-12 (issue 1's table). A client whose default shows gets no new loan, so most defaults have become visible by about 6 months after the issue and almost all by 9; within 2 months none has. In the later report the products added since the earlier one (the earlier loan among them) carry no 30-day delay even where the earlier application defaulted (0 of 278 pairs at 3-5 months), so at the later application that default had not yet shown.
  - At a window's start, the training rows of the last 3 to 6 months (about 360,000 to 720,000 applications) thus carry defaults the bank could not yet know. The release itself has follow-up after its newest application (the newest 75,000 still default at 2.61%, not near 0), so its labels are more mature than a refit inside the data would have; issue 8's fall at the release end is the remainder.
  - SPLIT-10, amended (Lennart, 2026-11-05) asks for a gap where late labels are documented and the collection does not cover them, and drops it only where the time step is longer than the delay, the newest period is as complete as a later read, or one fixed horizon makes every label final: none holds here (ids have no calendar step, issue 8 shows the newest period less complete, no horizon is stated).
  - Effect of a gap, measured (train share after the repeat-client filter, of the 3,000,000 applications; ROC AUC of untuned LightGBM on the newest 600,000 eligible training applications, two seeds each, which differ by at most 0.001):

    | Windows | Gap (applications, about) | Train share, newest / second / oldest window | ROC AUC newest window | ROC AUC second window |
    |---|---|---|---|---|
    | 3 x 500,000 | none (implemented) | 82.9% / 66.3% / 49.7% | 0.7380 | 0.7473 |
    | 3 x 500,000 | 250,000 (2 months) | 74.7% / 58.1% / 41.5% | 0.7357 | 0.7453 |
    | 3 x 500,000 | 500,000 (4 months) | 66.4% / 49.8% / 33.2% | 0.7325 | 0.7423 |
    | 3 x 500,000 | 720,000 (6 months) | 59.2% / 42.6% / 25.9% | 0.7310 | 0.7407 |
    | 3 x 250,000 | none | 91.4% / 83.1% / 74.8% | | |
    | 3 x 250,000 | 500,000 (4 months) | 74.8% / 66.5% / 58.2% | | |
    | 3 x 250,000 | 720,000 (6 months) | 67.5% / 59.2% / 50.9% | | |

  - A gap costs 0.002 to 0.007 ROC AUC at equal training size, growing with its length: an upper bound on what the immature newest labels add, as it also moves the training data back in time. Small, but above the seed noise, and it is the advantage the shipped split gives over what the bank could do.
  - With windows of 500,000 a realistic gap breaks the training floor (33.2% at 4 months, an exception down to the 30% bound; 25.9% at 6 months, under it). Windows of 250,000 applications (about 2 months, Horizon B) hold a 6-month gap with every window on at least half of the data (50.9%), and a 4-month gap at 58.2%; they test 3 x 250,000 applications (about 8,000 to 9,500 defaults each).

* **Recommendation:** C: the shipped no-gap split trains on defaults the bank could not yet know (about 3 to 6 months of loans before each window), and only windows of 250,000 let a gap of the measured delay keep every window at half the data; D if a shorter gap is preferred. A stays possible only as the recorded exception (issue 3). Choosing C or D also answers issue 3 (a gap instead of the exception), issue 4 (no window under half) and issue 8 C. **Decision:** A, B, C or D?

  [^h-s12]: **SPLIT-12** (Should): the horizon is a human judgment from the source; the curator signs off on the
    horizon and the test windows of every new temporal dataset (Lennart, 2026-11-10).

**Andrej (2026-12-03, change):** Option C: 250,000 applications, gap of 720,000 applications (about 6 months; added 2026-12-02).

**Resolved (2026-12-03, Andrej):** change, option C: windows of 250,000 applications with a gap of 720,000 applications (about 6 months). `dataset.py`: `TemporalSplits(window=250_000, unit="rows", n_windows=3, gap=720_000)` (`WINDOW`, `GAP`); the newest three windows test ids 2,750,000-2,999,999, 2,500,000-2,749,999 and 2,250,000-2,499,999 (7,973, 8,434 and 8,284 defaults) and train on the applications before ids 2,030,000, 1,780,000 and 1,530,000, less 4,211, 2,831 and 2,351 linked applications of the window's clients: 2,025,789, 1,777,169 and 1,527,649 applications, 67.5%, 59.2% and 50.9% of the 3,000,000, every window above the floor of half, so `splits_train_under_half` needs no acceptance. The task summary's split, changes and fit text, the splits comment and the repeat-client and row-budget notes follow; the no-gap exception of issue 3 is gone, so `split_leaf` moves from `L-ORDER.exception` to `L-ORDER.windows` (three windows of the chosen size without an exception). A consequence of the gap: the applications in no split (ids 2,030,000-2,249,999) leave the container, and with them application 2,146,269, the only one with code 0 of `pre_loans6090` (one product of the 26,162,717, one of the five one-product codes the notes keep), so `dataset check` warns `dataset_constant_column` on `pre_loans6090__0`; proposed with this decision: accept the warning with that reason, as the column is judged over all the task's rows (not accepted yet, for your ok). Task probe on the new windows (with a nominal time unit, as the definition does not build until the sampler of issue 5 exists): LightGBM 0.723 ROC AUC, linear 0.678, the best single feature 0.559; no flags. Leak probe: no test row has a feature copy in its training side, 1-NN label agreement at chance (0.938 against 0.930), the best single feature 0.565; the newest 8 of 40 periods pooled default at z -3.2 (issue 8's fall at the release end, unchanged). With the gap the linked test applications whose earlier application defaulted default at 18.8% to 36.4%, against 71.0% to 82.1% on the old windows, as the closest pairs no longer straddle the cut. The record has the CC line.

**Issues for Lennart:**

1. **Read the competition rules' "fictitious credit histories" as legal wording for anonymised records, and keep the dataset?**

   * **Problem:**
     - The competition rules (3.3) describe the input as "данные вымышленных кредитных историй" (data of fictitious credit histories) and the target as the "вероятность дефолта вымышленного клиента" (default probability of a fictitious client).
     - The competition page says the opposite: the task is credit scoring of Alfa-Bank's clients on data that were "тщательно анонимизированы" (carefully anonymised).
     - A generated table is excluded under our rules, and no dataset so far has had a first-party statement on each side[^prov3][^sel16].
   * **Effect on the task:** if the histories are generated, the task is not a real bank's and the dataset goes; if they are anonymised, nothing changes.
   * **Experiments:**
     - All three tests are the builder's; no panel agent re-ran them.
     - Every `is_zero_*`, `pclose_flag` and `fclose_flag` = 1 falls into a single code of the field it summarises (the interval holding zero), as in a real bureau extract (builder).
     - `rn`, which orders the products by opening date, moves `pre_since_opened` one way in 99.53% of the 14.8M changes between consecutive products, against 42% with the pairs shuffled (builder).
     - No row-counter pattern (codes against the id modulo k < 200), and the default rate rises from 2.4% to 5.0% when the newest product was opened recently, a known credit-hunger pattern (builder).
   * **Consistency:**
     - No earlier case: ibm_hr and water_quality went out where the creator stated generation and nothing contradicted it; here a first-party page contradicts the word and the tests pass.
     - The sibling alfa_battle_2_0_task_2 (same bank, Data Fest 2022 re-host) carries `Anonymized` for the same random interval numbers; its competition rules were not read for the same wording.
   * **Panel:** the advocate, the builder, the domain practitioner and the precedent checker read it as legal wording; the critic accepts that reading but asks that it be recorded as a precedent and that the sibling's rules be checked first.
   * **What would settle it:** reading alfa_battle_2_0_task_2's competition rules for "вымышлен" (its definition and record have no such word, and its rules PDF was not read); the same word there with the same anonymised-data page would make this a family reading, its absence would leave this case alone; a statement from the organiser would also settle it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Legal wording for anonymised records (implemented) | keep the dataset with `Anonymized`; the reading goes into the record as the first case | the organiser's page and the provenance tests agree; a real bank's bureau data at scale | rests on reading a legal text against its words; first case of its kind |
     | B | Exclude | the record goes to `No` | follows the rules' words | loses a real-looking 3M-row credit task against a contradicting first-party page |
     | C | Decide after reading the sibling's rules | the dataset waits; the sibling's rules are read for the same wording | a fact that may settle it | a delay; the sibling's rules may not exist in the same form |

   **Andrej (2026-12-02, discuss):** Before deciding between A and B, we need to analyze the data very closely and find out whether it was artificially generated or just anonymized.

   **Answer (AI, 2026-12-02):** real bureau reports, anonymised as the organiser describes, not a generated table: 61,961 pairs of applications are the same client's credit report read again later (the stable fields of 6 or more products identical and in order, with newer products appended), against none when the products are shuffled across applications or the fields drawn independently, and the later report is older by about the months its id distance implies. A row generator (independent marginals, a copula, CTGAN) draws applications independently and makes none of this.
   - Data: the organiser's 12 product files (26,162,717 products of 3,000,000 applications, 59 fields) and train_target.csv; every test on all rows. "Control" is the same statistic with the products shuffled across applications (the joint of each product kept) or with each column shuffled on its own (independent marginals, what the simplest generator gives).

     | Test | Real data | Control | What a generator would give |
     |---|---|---|---|
     | Same client re-appears: a history of 6 or more products whose stable fields (limit, planned term, cost, type, currency, holder type, planned-close flag) are the start of a later application's history | 61,961 pairs, 103,519 applications | 0 (products shuffled), 0 (fields independent) | none: rows are drawn independently |
     | The same, at 3 or more products | 124,138 pairs | 369 (products shuffled) | chance level |
     | Time runs one way: a shared product's "days since opening" interval in the later report (interval order recovered from `rn`) | older 53.7%, same 46.3%, younger 0.09% | | no direction |
     | Months between the two reports (growth of the payment record of products open in both) by id distance | median 1 month at 50,000-200,000 ids apart, 2 at 200,000-300,000, 3 at 300,000-500,000, 5 at 500,000-750,000, 6 at 750,000-1,000,000; Spearman 0.46 over 59,815 pairs | | no relation to the id |
     | Payment-status strings of the shared products agree with the later report's (best shift of 0-18 months) | median agreement 0.977; 76.1% of pairs at 0.95 or more | 0.608; 0.05% (an unrelated later application) | chance level |
     | What changes between the two reports | limit, term, cost, type, currency 100% equal (the link's fields); outstanding amount changes on 8.9%, status on 6.5%, "days since confirmed" on 34.9% of shared products | | |
     | Months without a payment record form one block, the months before opening | 97.5% of the products with such months | 0.09% (columns independent) | broken unless the generator models the sequence |
     | A ratio follows its parts: H(utilisation given outstanding and limit) / H(utilisation) | 0.47 (overdue / limit 0.38, max overdue / limit 0.33, days to planned close given planned term and days since opening 0.18) | 1.00 | 1.00 for independent marginals; approximate for a copula or CTGAN |
     | A flag agrees with the monthly statuses: products with a 30-60-day delay carry status code 2 somewhere in their 25 months | 75.5% | 0.18% of products without such a delay | weak |
     | Exact copies of a whole product row (59 fields) | 46.1% | 0.0% (columns independent) | far fewer for any fitted generator |

   - The labels follow a real lender's process, across rows a generator treats as independent: in linked pairs, the later application defaults in 87% to 94% of cases when the earlier one did, against 1.5% to 3.3% when it did not, and the earlier default rate among clients who came back falls with the months between the reports, because a client whose default shows gets no new loan:

     | Months between the reports | Pairs | Earlier application's default rate | Later default when the earlier defaulted |
     |---|---|---|---|
     | 0 | 11,366 | 2.35% | 86.9% |
     | 1-2 | 18,527 | 3.06% | 90.1% |
     | 3-5 | 17,288 | 1.63% | 94.0% |
     | 6-8 | 7,186 | 0.54% | 89.7% |
     | 9-12 | 3,813 | 0.10% | 4 cases |

   - The default rate rises with the risk signals a bureau scorecard uses (all 3,000,000 applications): 3.2% with no product with a 90-day delay, 5.1%, 6.8% and 8.6% with one, two, three or more; 2.9% when the newest product is in the oldest opening interval, rising steadily to 10.2% in the most recent (credit hunger); 5.2% with a single product against 3.0% to 3.5% with more (thin files).
   - Not testable: Benford's law and rounding, since every amount arrives as an interval number assigned at random (description.xlsx, footnote *); the even counts per interval of the amounts are what quantile intervals give.
   - What the organisers wrote: the rules (Rules_Data_Fest_2022.pdf, the organiser's link on the competition page, 8 pages, uploaded 2022-07-27) use "вымышлен" once, in 3.3's statement of the task ("данные вымышленных кредитных историй", "вероятность дефолта вымышленного клиента"); the competition page says "Все публикуемые данные тщательно анонимизированы" and asks for credit scoring of Alfa-Bank's clients; description.xlsx gives the anonymisation (intervals and categories renumbered at random); the mllab/alfa_bki card says the data come "from the real data source of credit history bureaus".
   - The sibling (option C): the card-transactions competition of the same Data Fest 2022 (ods.ai/competitions/dl-fintech-card-transactions) links no rules of its own, and its page speaks of "транзакционной истории клиентов банка"; its files are AlfaBattle 2.0's of 2020. So the sibling's rules cannot settle the word; the data do.
   - Limit: a real table reworked by noise on single codes cannot be fully excluded, but a reworked table would not keep the same client's reports consistent across applications, ages and months; everything measured fits real bureau reports recoded as the organiser describes, with "вымышленных" as the rules' legal wording for depersonalised records.

   * **Recommendation:** A: the data are the same clients' bureau reports read at different applications, months apart, with a lender's outcomes, which no generator of rows produces; the rules' "вымышленных" is legal wording for depersonalised records, and C is done (the sibling's competition has no rules of its own to read). **Decision:** A or B?

   **Notes for the AI:** on A, add a CC line to the record with the reading and the reasons, and a case row in
   `provenance.md` (Cases) through the curator. On B, set the record to `No` with `Synthetic` and retire the folder.
   On C, read the sibling alfa_battle_2_0_task_2's competition rules for "вымышлен".

   [^prov3]: **PROV-3** (Must): the data is real, not generated or a real table someone reworked; the curator checks
     a claim of generation with the methods of the rule.
   [^sel16]: **SEL-16**: a generated or simulated table is out unless the generator is the object of study.

   **Andrej (2026-12-03, change):** (no note; a reply to the AI's answer of 2026-12-02)

   **Resolved (2026-12-03, Andrej):** change on the AI's answer of 2026-12-02, which recommends one option: A, legal wording for anonymised records; the dataset stays, with `Anonymized`. `dataset.py`: the curation comments' note on "fictitious" now gives the answer's findings (the same client's bureau report read again at a later application, months later by its id distance, with none in the shuffled controls; payment strings that agree across the two reports; a lender's outcomes across linked applications) and the reading. The record has the CC line; the case row for the provenance rules (Cases) goes to the curator.

2. **Keep `time_index` (the application id) as a model input, or only as the time column?**

   * **Problem:**
     - `time_index` is the application id, the only time the data has; the definition keeps it as the time column and as one of the 418 inputs.
     - Under the temporal split every test value lies beyond the training range, so a tree reads it as "the newest training slice".
   * **Background:** no house rule says whether a time column is also an input; california_house_prices_2020 keeps its id as both[^split22].
   * **Effect on the task:** it never helps an honest model; ROC AUC per window ignores a constant shift of the predictions, so the harm is small: up to 0.003 ROC AUC with a 300k training sample, within noise at 1M.
   * **Experiments:**
     - Task gamer (random 300k training rows, 400 trees): -0.0022, -0.0032 and -0.0032 ROC AUC with it, against noise of a random column up to 0.0015.
     - Split auditor (the full 1M training sides, 300 trees): -0.0004, -0.0006 and +0.0012, noise about 0.0016; the mean prediction moves up by 0.0018-0.0045.
     - The two setups differ in training size: the harm is small and grows when the training sample is thinner.
   * **Consistency:**
     - Keeping it follows california_house_prices_2020; alfa_battle_2_0_task_2 dropped its app id because a month could be rebuilt from it, which does not hold here.
     - Dropping it here would depart from california, on two facts: the id is a fine-grained counter with no coarser time, and there is a measured harm.
   * **Panel:** for keeping, the advocate and the precedent checker (no rule forbids it; the metric is invariant to the shift); for the time column only, the critic, the split auditor, the task gamer and the blind reviewer (an ordering key that extrapolates); the column auditor raised it as a question and would keep it if the house keeps time columns as inputs.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Time column and input (implemented) | as now | follows california_house_prices_2020; no rebuild | an input that cannot generalise; small measured harm on smaller training samples |
     | B | Time column only | `time_index` stays the time column and is marked not a feature | removes an extrapolating input | departs from california; the duplicates note changes (2.8k-4.8k test rows then have training copies, harmless) |

   * **Recommendation:** B, lightly: an id that only extrapolates is no input a deployed model would use, and the call is a convention for every dataset whose only time is an id. **Decision:** A or B?

   **Notes for the AI:** on B, mark `time_index` not a feature in `dataset.py` (keep `Temporal(on="time_index")`),
   restate the curation_comments' "Duplicates" note without `time_index` (copies across the split are natural repeats
   of coarse codes), re-run `dataset check` and the leak probe on duplicates; consider a house rule in `splits.md`.

   [^split22]: **SPLIT-22**: a temporal split needs a time column; the definition names it.

   **Andrej (2026-12-03, note):** Perfect, document these findings and close the issue.

   **Answer (AI, 2026-12-03):** this issue has no AI answer whose findings the note could mean, and closing it needs a choice between A and B that the note does not make, so it stays open.
   - The issue's own findings are the review panel's two measurements (`time_index` with against without: -0.0022 to -0.0032 ROC AUC on random 300k training rows, -0.0004 to +0.0012 on the 1M training sides), and they recommend B; issue 6, unmarked, asks the same question under the newer rule on what the time column dates and recommends A.
   - The note's words fit issue 1's answer (the generation tests, "document these findings"), whose mark carries no note: those findings are now in the curation comments, and issue 1 is resolved as A.
   - To close this issue: A (time column and input, which resolves issue 6 as A with `dataset_identifier_column` accepted) or B (time column only, issue 6 B).

   * **Recommendation:** A, decided together with issue 6: the application id dates the application, which the bank holds when it scores, and the measured harm is within noise at the 1M a benchmark fits on. **Decision:** A or B?

   **Andrej (2026-12-03, change):** Option B: Time column only.

   **Resolved (2026-12-03, Andrej):** change, option B, time column only: `time_index` (the application id) stays the time column that orders and splits the rows and is no model input; the inputs are the 417 counts. `dataset.py`: `Temporal(..., time_of="label")`, the API's way to keep a time column out of the inputs, with a comment and the Time note saying the id dates the application (the prediction point), not the label; `accepted_check_warnings` takes `task_label_time_gap` with that reason (the gap of 720,000 applications is the default's own delay); the Duplicates note is restated on the counts alone (0.5% to 0.8% of each test window have an exact copy in the training side, 0.1% with both labels). `dataset check` (run with a nominal time unit, as the definition does not build until the sampler of issue 5 exists): 0 errors, 417 features, no `dataset_identifier_column`, `task_label_time_gap` accepted; the one warning left is `dataset_constant_column` on `pre_loans6090__0`, proposed with the horizon. Task probe: LightGBM 0.725 ROC AUC (0.723 with `time_index` as an input), linear 0.678, no flags. Issue 6 is resolved the same way (B). The record has the CC line.

3. **Sign off the split without a gap, or send it to the forced step?**

   * **Problem:**
     - The default has no stated horizon and the data no label dates, so a refit at a window's start would not yet have known the newest training labels, and the length of the gap they need cannot be measured.
     - A gap of 250,000 applications, half a window, leaves the oldest window 42% of the rows, under the floor of half, so three windows of the competition's size hold only without a gap.
     - The splits comment calls the missing gap an exception like alfa_battle_2_0_task_2's, but no curator's line in this record signs it off, and the split tree leaves that call to a person.
   * **Port:** opened by the port of the definition onto main's split tree (AI, 2026-12-01); the split is unchanged and names the leaf of a person's exception[^p3-tree].
   * **Effect on the task:** with the sign-off the windows stay; without it the split goes to the forced step, where a stationary-relation test over the id order decides between a forced split and the windows.
   * **Experiments:** the builder's measurements (2026-11-09, untuned LightGBM at equal training size of 500,000 rows, two draws each):

     | Window | Cost of a 250,000-application gap (ROC AUC) | Two draws differ by up to |
     |---|---|---|
     | newest | 0.0015 | 0.003 |
     | second | 0.0010 | 0.003 |

   * **Consistency:**
     - alfa_battle_2_0_task_2 (same bank and target, no label dates) and lending_club carry the same exception, signed off by Lennart on 2026-10-21[^p3-s10].
     - The review's main points sent this case to the item across datasets on such exceptions, which no amendment has settled since.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Sign off no gap | a CC line and an exception line in the record; the split stays | as for the sibling; the measured cost of a gap is within the noise of two draws | the newest training labels may not have matured |
     | B | A gap of 250,000 applications | the windows train up to half a window before them; the oldest window on 42% | closer to a refit that waits for labels | a second exception, the floor; no measured delay to size the gap |
     | C | The forced step | run the stationary-relation test over the id order and follow the tree | no exception | three windows of the competition's size are possible, so a forced split loses the forward test |

   * **Recommendation:** A, as for alfa_battle_2_0_task_2: the same facts, and a gap costs no more than the noise. **Decision:** A, B or C?

   **Notes for the AI:** on A, write `**Exception to SPLIT-10 (<date>, Lennart):** ... Serves SPLIT-14: ...` into the
   record's comments and the date into the splits comment; on B, `TemporalSplits(..., gap=250_000)` and the curator's
   line for the 42% window; on C, run the test of the checks section over three to five id blocks and walk the forced
   step.

   [^p3-tree]: split_tree.md, "Who answers": the windows exception (training down to 30%, wider windows, or no gap) is a person's call; the agent answers no.
   [^p3-s10]: **SPLIT-10** (Should): a gap of about the label's delay; where the gap a case needs breaks the training floor, the departure is an exception. Cases table: alfa_battle_2_0_task_2 and lending_club (2026-10-21, Lennart).

   **Andrej (2026-12-03, discuss):** Should now be settled in H. Note: I believe we need a rule change to list sign off issues as normal numbered issues, not like we do it no because this leads to them not properly resolving.

   **Resolved (2026-12-03, Andrej):** settled by the horizon's decision (review H, change, option C): the windows are now 250,000 applications with a gap of 720,000 applications (about 6 months), so the split no longer goes without a gap and no exception to the gap rule is signed off; neither this issue's A (no gap) nor its B (a 250,000 gap on 500,000 windows) is taken. `dataset.py`: the splits comment no longer records the exception. The suggested rule change (sign-off items such as the horizon listed as numbered issues) is for the rules, not this record.

4. **Accept that the oldest window trains on 49.7% of the applications?**

   * **Problem:**
     - Since the port the container keeps every application (3,000,000), and each train side every earlier one but the applications of the window's repeat clients.
     - The oldest window so trains on 1,492,257 applications, 49.7% of the rows, just under the floor of half; the others train on 66.3% and 82.9%.
     - Before the port the definition kept only the 2,503,777 applications a split used and read the floor on the history before the filter (50%).
   * **Port:** opened by the port onto main (AI, 2026-12-01); `dataset check` warns `splits_train_under_half` ("window 2 on 49.7%"; confirmed by the check of 2026-12-01 on a copy with a nominal `time_unit`) until the warning is accepted with the curator's line[^p4-s14].
   * **Background:** the repeat-client shortcut is removed whatever it costs the floor[^p4-s9]; the 7,743 applications it removes from the oldest train side are the whole shortfall.
   * **Effect on the task:** none on the rows or the scores; the warning stays until accepted.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Accept the 49.7% | a CC line; the definition accepts `splits_train_under_half` with that date | the competition's window size; the shortfall is the repeat-client filter | an exception, if a small one |
     | B | Windows of 490,000 applications | the oldest window trains on about 50.7% | no exception | departs from the competition's 500,000 |
     | C | Nothing to accept: the horizon's windows (added 2026-12-03) (implemented) | review H's option C: windows of 250,000 with a gap of 720,000; the oldest window trains on 50.9% | no exception and no warning | none beyond H's own (half the test rows, a gap) |

   * **Recommendation:** A: the shortfall of 0.3 points comes from removing a shortcut, which the rule puts before the floor. **Decision:** A or B?

   **Notes for the AI:** on A, add `accepted_check_warnings = {"splits_train_under_half": "..."}` with the CC date;
   on B, `WINDOW = 490_000` and the windows text of the splits comment and the notes.

   [^p4-s14]: **SPLIT-14** (Must): every window trains on at least 50% of the data; a window under 50% is the curator's exception, down to 30%, accepted only once the record carries the curator's CC line.
   [^p4-s9]: **SPLIT-9** (Must): a training row whose label tells a test row's outcome and was not yet known at the prediction point must not be in train; the shortcut is measured and removed, whatever it costs the floor.

   **Andrej (2026-12-03, discuss):** Should be resolved with the window change + gap, right?

   **Answer (AI, 2026-12-03):** yes: under the horizon's new windows the oldest window trains on 1,527,649 of the 3,000,000 applications, 50.9%, above the floor of half, so there is no window under 50% left to accept and `dataset check` raises no `splits_train_under_half`.
   - Counted on all 3,000,000 applications with the definition's windows, gap and repeat-client filter:

     | Test ids | Training ids (before the gap) | Linked applications removed | Training applications | Share of the 3,000,000 |
     |---|---|---|---|---|
     | 2,750,000-2,999,999 | 0-2,029,999 | 4,211 | 2,025,789 | 67.5% |
     | 2,500,000-2,749,999 | 0-1,779,999 | 2,831 | 1,777,169 | 59.2% |
     | 2,250,000-2,499,999 | 0-1,529,999 | 2,351 | 1,527,649 | 50.9% |

   - The repeat-client filter still costs the floor something (2,351 applications, 0.08 points, in the oldest window), but the oldest window keeps 0.9 points above it; the issue's 49.7% belonged to the windows of 500,000 without a gap, which are gone.
   - The dataset check on the new windows (run with a nominal time unit, as the definition does not build until the sampler of issue 5 exists) shows no `splits_train_under_half`.

   * **Recommendation:** C: resolve the issue as moot, since no window is under half; nothing is accepted. **Decision:** A, B or C?

   **Andrej (2026-12-03, ok):**

   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (C), as the answer stands: under the horizon's windows the oldest window trains on 1,527,649 applications, 50.9%, above the floor of half, so there is nothing to accept and no `splits_train_under_half` acceptance is written. Nothing changed.

5. **What does one step of the application id count, now that a benchmark samples the train sides?**

   * **Problem:**
     - A `_1m` version may no longer build its own split, so the container keeps every earlier application and a benchmark draws 1M by the default rule: the newest year before the window, extended back until it holds 1M rows[^p5-budget].
     - On a numeric time column that rule needs what one step counts (minutes to years), and the build stops without it; the application id counts applications, whose dates are unknown.
     - Any unit gives the same draw here, the newest 1M applications of each train side, as no unit's year (at most 525,600 steps) holds 1M ids.
   * **Port:** opened by the port onto main (AI, 2026-12-01); the definition now declares its split (the windows and the repeat-client filter give the same positions as the custom split) and leaves the unit out, so it imports but does not build.
   * **Effect on the task:** a benchmark that uses the default trains on the newest 1M applications instead of the random 1M of all earlier ones the definition drew; the task gamer measured the newest 300k against a random 300k at +0.0046, +0.0037 and +0.0009 ROC AUC (newest window first).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No unit (implemented) | the definition imports; `dataset check` and the build stop | claims nothing false | no container |
     | B | A nominal unit (`"days"`) with the reason in the notes | builds; the default draws the newest 1M applications | no framework change | the README reads one application as a day, which no source says |
     | C | A sampler for an order without a calendar (chosen; waits for the framework) | the framework lets a row order declare its train sample (the newest N rows, or random rows) | true to the data; also serves other id orders | a change beyond this dataset |

     Effort: C is a change to the shared definition code and its tests, for a person to schedule.
   * **Recommendation:** C, with B as a stopgap if a container is needed before it. **Decision:** A, B or C?

   **Notes for the AI:** on B, add `time_unit="days"` to `Temporal(...)` and a `Row budget:` sentence that the unit is
   nominal; check that the bundle check comparing the horizon with the unit does not fire (checked 2026-12-01 on a copy
   with `"days"`: it does not; the README then reads "one step is a day" and dates the windows in days); on C, open a
   GitHub issue for the sampler.

   [^p5-budget]: knowledge-data-foundry definitions.md, "Larger than the row budget: the `_1m` version": the test side is capped in the container, the train side keeps every row, and a benchmark sub-samples it (Lennart, 2026-11-10); the refusal of a custom split on a `_1m` version stays (Lennart, 2026-11-30).

   **Andrej (2026-12-03, change):** Option C: A sampler for an order without a calendar.

   **Resolved (2026-12-03, Andrej):** change, option C, a sampler for an order without a calendar: the framework is to let a row order declare its train sample (the newest N rows, or random rows) in place of a time unit. An issue for it is open in the framework's repository (data-foundry #191, "Train sampler for a time column that is only an order"). `dataset.py`: no nominal unit; the comment above `temporal` and the row-budget note say the definition waits for the sampler, so it imports but does not build until then. The record has the CC line.

   **Andrej (2026-12-12, chat):** how should the sampler be solved?
   **Answer (AI, 2026-12-12):** the default sampler takes the newest year of a train side and, when that year holds fewer
   rows than the budget, extends back to the newest N rows by order alone. Here every unit's year holds fewer than 1M
   ids, so the draw is always the newest 1M applications. Only a guard in the definition and a check in the sampler need
   a unit. No other `_1m` definition on any branch counts its windows in rows.

     | | Option | Change | Effect |
     |---|---|---|---|
     | a | Rows mean "order only" | windows counted in rows and no `time_unit` declare the column an order; the guard accepts it and the sampler takes the newest N rows; the README says so | no change to the container schema; the definition builds as it stands |
     | b | A declared sampler | a new `train_sample="newest_rows"` in the definition, the container's `TrainSampling` and the sampler | the same draw, with a schema change every container reader must learn |
     | c | A nominal unit | `time_unit="days"` in the definition | builds, but the README reads one application as a day |

   * **Recommendation (2026-12-12):** a. **Decision:** a.

   **Andrej (2026-12-12, chat):** implement a, in the change with the datasets.

   **Resolved (2026-12-12, Andrej):** a. The framework: a numeric time column without `time_unit` whose windows count
   rows is an order without a calendar (`_order_only` in the definition), the unit guard accepts it, and the default
   sampler takes the newest N rows of a train side on a numeric time column without a unit; the splits comment and the
   README say so; tests for both; the data-foundry knowledge reference on the default sampler names the case.
   `dataset.py`: the comment above `temporal` and the row-budget note say how the sample is drawn; the definition
   builds. Record: decision set, CC line added.

6. **Keep `time_index` as an input, as the application date the bank holds, and accept the running-id warning?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: since the review panel, the rules decide a time column's role by the moment it dates, and issue 2's precedent changed.
   * **Problem:**
     - `dataset check` now warns `dataset_identifier_column` on `time_index` (one value per row, numbered like a running id); nothing accepts it, and issue 2 decides the same column.
     - Issue 2 leans to B on the measured harm and cites california_house_prices_2020 for A; since then you made california's id no input because its sale order arrives with the target (2026-11-12), and the definition rules say the moment the column dates decides, not the score with or without it[^r6-timeof].
     - The application id dates the application, the prediction point the bank holds when it scores, so by that test it is an input; issue 2's B would now need `time_of="label"`, which says the id dates the label.
   * **Effect on the task:** none on the rows or the windows; on A the warning is accepted and `time_index` stays one of the 418 inputs, on B it leaves them.
   * **Experiments:** issue 2's measurements (review panel, 2026-11-09):

     | Setup | ROC AUC with `time_index` against without, newest window first | Noise |
     |---|---|---|
     | random 300k training rows, 400 trees (task gamer) | -0.0022, -0.0032, -0.0032 | up to 0.0015 |
     | the 1M training sides, 300 trees (split auditor) | -0.0004, -0.0006, +0.0012 | about 0.0016 |

   * **Consistency:** california_house_prices_2020 (no input: the sale's place in the order is known only once the home sells) and the time-column issues of the v0.2 review, decided by whether the actor holds the time when predicting; here the actor does.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Input, warning accepted (implemented) | issue 2 A; `accepted_check_warnings` takes `dataset_identifier_column` with your CC date (the acceptance not yet written) | follows the rule on what the column dates; the bank holds the id | a small measured harm on thin training samples |
     | B | No input | issue 2 B; `time_index` only orders and splits | removes an input that only extrapolates; no warning | `time_of="label"` would misstate what the id dates; departs from the rule on a score |

   * **Recommendation:** A: the application id is the prediction point, which is what the rule asks; the harm is at most 0.003 and within noise at the 1M a benchmark fits on. This answers issue 2 too. **Decision:** A or B?

   **Notes for the AI:** on A, add `accepted_check_warnings = {"dataset_identifier_column": "<date>, Andrej: time_index
   is the application id, the stated order and the prediction point the bank holds; an input"}`, a CC line, and
   resolve issue 2 as A. On B, resolve issue 2 as B; declare the column no input (`Temporal(..., time_of="label")`
   is the API's way, but it states the id dates the label: say in `splits_comment` that it dates the application;
   check whether `NonFeature("time_index", "identifier")` keeps a time column, untried), then follow issue 2's notes.

   [^r6-timeof]: knowledge-data-foundry definitions.md, "What the time column dates": "What decides is which moment the column dates against the use case's prediction point ...; the score with or without the column does not."

   **Andrej (2026-12-03, change):** Option B: No input. The column can't generalize, it doesn't make any sense to add it.

   **Resolved (2026-12-03, Andrej):** change, option B, no input: a running application id lies beyond the training range in every test window, so it cannot generalise. Resolved with issue 2's B (same change in `dataset.py`: `Temporal(..., time_of="label")`, the Time note saying the id still dates the application). The running-id warning is moot: `time_index` is no input, so `dataset check` no longer raises `dataset_identifier_column` and no acceptance is written; instead `task_label_time_gap` is accepted, as the declaration it answers reads the id as a label time while the gap is the default's delay. The record has the CC line.

7. **Keep the organiser's interval codes, cut over all rows, with the potential-leak note?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: every `Potential leak, kept on purpose:` note gets its own decision; the review panel listed this one as a note with no decision.
   * **Problem:**
     - Every amount, day count and ratio arrives as an interval number, and the intervals were most likely cut over all rows, the test applications included: the counts per interval of `pre_loans_credit_limit` are near even (18 of 20 between 1.0M and 1.5M of 26.2M products), as quantile intervals give.
     - A label-free transform over all rows is a weak transductive leak; the cut points are not published, so the values cannot be rebuilt[^r7-l30].
   * **Effect on the task:** every test row's codes carry a trace of the whole table's distribution; the column audit found no gain from it (identical count vectors across train and test: -0.0013 to +0.0010 ROC AUC).
   * **Consistency:** the rule keeps such data with the note unless the leak is strong; bioresponse and others are kept that way; the sibling alfa_battle_2_0_task_2 ships the same organiser's random interval numbers.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the note (implemented) | as now | the rule's default for a weak leak; the codes are all the release has | a transductive trace stays |
     | B | Exclude | the record goes to `No` | no transductive trace | loses the task for a weak leak the rule keeps |

   * **Recommendation:** A. **Decision:** A or B?

   **Notes for the AI:** on A, a CC line; on B, set the record to `No` and retire the folder.

   [^r7-l30]: **LEAK-30** (Must when strong, Should when weak): features the source transformed over all rows are kept with a `Potential leak, kept on purpose:` note when they cannot be rebuilt; only a strong suspected leak is a reason for `No`.

   **Andrej (2026-12-03, discuss):** This should not matter at all the way we design our splits and evaluate, correct?

   **Answer (AI, 2026-12-03):** correct for labels and for comparing methods: the codes are a fixed value-to-interval map with no label in it, applied alike to every row, so no outcome reaches a training or test row through them and every method sees the same codes; what remains is that the cut points were placed partly by values from after each window's training cut, which shifts the resolution of the codes, not what they say about a default, and which cannot be measured because the raw values are not released.
   - What the organisers cut on: the products of the 3,000,000 labelled applications and of the competition's 500,000 test applications (26,162,717 + 4,724,601 = 30,887,318 products; the quantile pattern, near-even counts per interval, holds on the labelled part). Under the new windows, the share of these products that a window's training side could not have seen:

     | Test ids | Training cut (gap included) | Products after the cut, competition test included | Share of the 30,887,318 |
     |---|---|---|---|
     | 2,750,000-2,999,999 | 2,030,000 | 13,726,624 | 44.4% |
     | 2,500,000-2,749,999 | 1,780,000 | 15,953,484 | 51.7% |
     | 2,250,000-2,499,999 | 1,530,000 | 18,139,728 | 58.7% |

   - So about half the values that placed each field's 20 or so cut points are from after the cut. What passes from them to a model is the position of those cut points, a label-free summary of each field's marginal: a bank fitting at the window's start would have cut on its history only and drawn slightly different intervals. No row's code depends on its own label or on another row's label, and the split's gap and repeat-client filter are untouched by it.
   - Measured so far: the column audit found no gain from test rows whose count vector equals a training row's (-0.0013 to +0.0010 ROC AUC). The effect of the cut points themselves cannot be measured: the intervals cannot be re-cut on the training rows without the raw values.
   - For the evaluation: a benchmark ranks methods on the same codes, so the trace does not favour one method over another; the absolute scores could differ slightly from those of codes cut at each window's start, in a direction no measurement can show.

   * **Recommendation:** A: keep with the note, adding the share of the cut pool that lies after each window's cut (44% to 59%) and that the trace is in the cut points only. **Decision:** A or B?

   **Andrej (2026-12-03, discuss):** Is it possible to define our split based on the cut points to avoid this?

   **Answer (AI, 2026-12-03):** no: the cut points were fixed once over the whole release, the competition's 500,000 unlabelled test applications (ids 3,000,000-3,499,999, after every labelled one) most likely among them, and neither the cut values nor the order of the randomly numbered intervals is published, so every split of the 3,000,000 labelled applications tests rows whose interval boundaries were placed partly with rows from after its training side; no choice of windows avoids that.
   - Where the cuts were fixed: an equal-frequency cut gives every interval the same share of the pool it was cut on. On the field closest to that, `pre_since_opened` (20 codes), the pool with the competition's test products is the most even of all pools tried (distance from an even split 0.036, against 0.042 for the labelled products alone and 0.047 to 0.124 for each block of 250,000 ids); on the fields with ties (amounts and delays with many equal values) no pool is clearly more even. No block of ids looks cut on its own, so the 12 files share one map; it is consistent with one cut over all 30,887,318 products, and no id range has codes fixed without later rows.
   - The cut points cannot be recovered: an amount or a day count arrives only as an interval number assigned at random, and the release has no raw values, so the map cannot be rebuilt on a training side's rows. Choosing windows at "stable" boundaries does not help either: the map is the same for all rows, and what varies by id is only how the products fill the intervals.
   - What can be measured is how far a training side's own fill of the intervals is from the pool's, which is what a cut on the training side alone would follow. Over the 19 interval fields (product shares per code, distance = half the summed absolute difference), against the real drift between the training side and its test window:

     | Test ids | Training side before | Training side vs the whole pool: median over fields | largest (field) | Training side vs its test window: median | largest (field) |
     |---|---|---|---|---|---|
     | 2,750,000-2,999,999 | 2,030,000 | 0.8% | 4.4% (`pre_loans_credit_cost_rate`) | 1.7% | 10.0% (`pre_since_opened`) |
     | 2,500,000-2,749,999 | 1,780,000 | 1.0% | 5.0% (`pre_since_opened`) | 2.0% | 9.5% (`pre_since_confirmed`) |
     | 2,250,000-2,499,999 | 1,530,000 | 1.2% | 5.8% (`pre_since_opened`) | 2.2% | 9.4% (`pre_since_opened`) |

   - So a cut on each training side would follow interval shares that differ from the pool's by about 1% per field (up to 6% on the day counts since opening), about half the change the test window itself brings; the newest window, with the largest training side, is the closest. How many products would change interval cannot be counted without the interval order. No label enters the map, and every method reads the same codes.
   - The earlier answer (cut pool 44% to 59% after each training cut) stands; this answer adds that the competition's test is likely in the pool, so even a training side of all 3,000,000 labelled applications would not have been cut on its own.

   * **Recommendation:** A: keep with the note, extended by these facts (the map was fixed once over the release, the competition test most likely included, so no split of the labelled ids can avoid it; a training side's interval shares differ from the pool's by about 1% per field, up to 6%, half the drift to its test window). No split can be defined on the cut points. **Decision:** A or B?

   **Andrej (2026-12-04, ok).**

   **Resolved (2026-12-04, Andrej):** the ok mark: as implemented (A), the encoding note kept as it stands; no split can avoid the organisers' cut points, as the answer of 2026-12-03 shows. Nothing changed.

8. **Keep the newest applications, whose default rate falls below any earlier period?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: the leak probe of 2026-12-01 flags the release end, and the definition keeps it with a note the review panel closed with no decision.
   * **Problem:**
     - The newest 75,000 applications default at 2.61%, below every other period of 75,000 (2.97% to 4.15%); with the period before, 2.79% (z -3.2), and the newest 600,000 pooled 3.32% (z -4.3).
     - A fall at the release end is the mark of labels not yet set (immature defaults), and the default has no stated horizon and no dates[^r8-l24].
     - The definition reads it as a change of applicants: a model trained before id 2,500,000 predicts most of the fall, and the observed minus predicted rate (-0.2 to -0.5 points) stays within that of the blocks from 2,620,000 to 2,740,000 (-0.3 to -0.5).
   * **Effect on the task:** if labels are immature, some newest-window defaults are scored as non-defaults; ROC AUC then rewards ranking like the newest training labels.
   * **Experiments:** leak probe, 40 periods of 75,000 by `time_index` (2026-12-01):

     | Periods | Default rate | z against the earlier periods |
     |---|---|---|
     | 2,925,000-2,999,999 | 2.61% | -3.2 |
     | 2,850,000-2,924,999 | 2.97% | -2.1 |
     | 2,775,000-2,849,999 | 3.89% | +0.6 |
     | newest 2 pooled | 2.79% | -3.2 |
     | newest 8 pooled (2,400,000 on) | 3.32% | -4.3 |
     | earlier range (0 to 2,399,999) | 2.99% to 4.15% | |

   * **Consistency:** the definition's second decision; no second download exists to compare (one extraction).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented) | as now, with the note | the model-based reading follows the applicants; the newest data is the deployment period | immaturity cannot be ruled out |
     | B | Cut from id 2,850,000 | the newest two periods (pooled z -3.2) go; the windows move back 150,000 | no flagged period left | the oldest window trains on about 48% of the remaining applications (estimated from the 2026-12-03 windows, not run), under the floor of half, so a floor exception; no fact shows the labels immature |

   * **Recommendation:** A: the measurement points to the applicants and nothing can show immaturity; B costs the floor without a fact. **Decision:** A or B?

   **Andrej (2026-12-04):** You mention a gap as a solution, don't we already have one in the split?

   **Answer (AI, 2026-12-04):** Yes: since the horizon's decision (review H, C, 2026-12-03) every training side ends
   720,000 applications (about 6 months) before its window, so the former option C (a gap) is in place and is removed
   from the table. It does not touch this issue: the low default rate sits in the newest test window (ids 2,850,000
   on), and a gap only keeps unsettled labels out of training; test labels that are not yet set stay in the score
   whatever the gap. Only keeping them (A) or cutting them (B) decides it.

   **Andrej (2026-12-04, change):** Option B: Cut from id 2,850,000. We cannot fully tell whether the label shift is due
   to immaturity, but the dataset is large enough that we can just choose the safe option without losing too much.

   **Resolved (2026-12-04, Andrej):** change, B: the newest 150,000 applications (ids 2,850,000-2,999,999) are dropped;
   2,850,000 remain (3.59% default). `dataset.py`: `LABELLED_END` and step 0 of `_clean`; the windows of 250,000 and
   the gap of 720,000 stay as decided with the horizon, so the three windows move back 150,000:

   | Window (test ids) | Test defaults | Train before id | Linked applications removed | Train applications | Train share of 2,850,000 |
   |---|---|---|---|---|---|
   | 2,600,000-2,849,999 | 8,652 (3.46%) | 1,880,000 | 3,577 | 1,876,423 | 65.8% |
   | 2,350,000-2,599,999 | 8,651 (3.46%) | 1,630,000 | 2,527 | 1,627,473 | 57.1% |
   | 2,100,000-2,349,999 | 8,753 (3.50%) | 1,380,000 | 2,184 | 1,377,816 | 48.3% |

   - The oldest window falls under SPLIT-14's floor of half, the con named with B: `splits_train_under_half` is accepted
     as the curator's exception and `split_leaf` moves to `L-ORDER.exception`. SPLIT-10 asks for later or fewer
     windows first: none is later (the windows end at the newest kept application) and fewer than three are not
     allowed; windows of 200,000 would keep the floor (train shares 67.6%, 60.6% and 53.6%) but change the window
     size decided with the horizon. If you prefer them, say so and the windows change.
   - Leak probe after the cut: no period flagged (the newest of 40 periods at z -1.2, the newest 8 pooled at z -2.8,
     against -3.2 and -4.3 before); 0.7% to 0.8% of each test window has an exact feature copy in its training side;
     1-NN label agreement at chance (0.934 against 0.931).
   - Linked test applications whose earlier application defaulted: 19, 21 and 9 per window, defaulting at 31.6%,
     33.3% and 11.1%, against 2.3% to 2.5% for the other linked ones and 3.5% for the unlinked.
   - The notes' "Note" on the release-end fall becomes "Cut at the release end", with the probe's numbers; the task
     summary's row, target rate and changes, the splits comment, the repeat-client, duplicate and row-budget notes and
     the second decision follow.
   - A consequence: the gap now holds ids 1,880,000-2,099,999, which leave the container with application 2,004,475,
     the only one with code 4 of `pre_loans3060`, so `dataset check` warns `dataset_constant_column` on
     `pre_loans3060__4` (application 2,146,269, whose `pre_loans6090__0` was constant before, is back in the oldest test
     window). Not accepted: the same proposal as before, now on this column, waits for your ok.
   - `dataset check` (with a nominal time unit, as the definition does not build until issue 5's sampler): 0 errors,
     that one warning; record tests pass.

   **Notes for the AI:** on A, a CC line; rename the note `Potential leak, kept on purpose:` and add the probe's numbers. On
   B, drop ids from 2,850,000 in `_clean`, re-run `dataset check`, the leak probe and the split numbers in the notes,
   and raise the oldest window's share under the floor as a new issue.

   **Andrej (2026-12-12, chat):** is the column constant on the train and the test side of every split? We use all samples.
   **Answer (AI, 2026-12-12):** yes. The training sides end at ids 1,879,999, 1,629,999 and 1,379,999 and the test
   windows start at 2,600,000, 2,350,000 and 2,100,000, so ids 1,880,000-2,099,999 (220,000 applications) are in no
   split and leave the container; every training row of the other ids is kept. Application 2,004,475, the only one with
   code 4 of `pre_loans3060`, is among them, so `pre_loans3060__4` is 0 in every shipped row. The stretch goes only with
   a smaller gap or other windows, both set with the horizon.

     | | Option | Effect |
     |---|---|---|
     | A | Accept the warning, keep the column | the counts stay as the organiser encoded them; as on ember2024 (a column constant once the rows in no split leave) |
     | B | Drop the column | one column fewer, no warning |

   * **Recommendation (2026-12-12):** A. **Decision:** A.

   **Andrej (2026-12-12, chat):** yes, accept it as A.

   **Resolved (2026-12-12, Andrej):** A: `accepted_check_warnings` takes `dataset_constant_column` with the reason above;
   the curation note's open line is removed. Record: decision set, CC line added.

   [^r8-l24]: **LEAK-24** (Must): a target right-censored in the newest periods is cut where follow-up is complete or re-sourced with settled labels; compare two downloads first.

9. **Add the protocol line for a client's later application, which may show the earlier loan's outcome?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: the rule on later rows of a test unit was amended and swept after the review panel.
   * **Problem:**
     - The two inner windows (ids 1,500,000-2,499,999) ship with the applications after them, and the notes say a client's later bureau report lists the earlier products again, so a test application's own loan can appear, with its payment record, in a later application of the same client.
     - The later-rows probe found no unit in the shipped frame (`client_key` is dropped, and no shipped columns key a client); measured on the raw product rows with the definition's links, the later application separates the earlier one's default: its new products add +0.08 to +0.10 ROC AUC and its default flag alone reaches 0.96 (table below), on the 1.4% to 2.2% of each inner window's applications that have a linked later one.
     - The rule asks a definition whose later rows can tell a label to say so in its notes; the sweep gave the line to african_credit_scoring_challenge for a later loan of the customer[^r9-l9].
   * **Effect on the task:** none on the honest score; a method that reads rows outside its fold could read the future for those test rows.
   * **Experiments:** later-rows probe (2026-12-01): no unit (best key of four count columns unique on 95% of rows against 93% by chance; no rows affected).
     Linked later applications (2026-12-01): for each test application T of the two inner windows, the nearest later application L whose history starts with T's whole history (the links of `client_keys`, 6 products or more) and adds at least one product; untuned LightGBM predicts T's default only on these T, 5-fold cross-validation grouped by client, 5 repeats; difference to T's own counts with its bootstrap SE.

     | Test ids | T with a later L | L after the window | T default rate | T defaults when L defaulted | L defaults when T defaulted | T own counts | + L's new products | L's new products alone | + L's whole history | + L's default flag |
     |---|---|---|---|---|---|---|---|---|---|---|
     | 1,500,000-1,999,999 | 10,935 (2.2%) | 7,919 | 2.3% | 56.0% | 94.0% | 0.635 | 0.735 (+0.100 ± 0.012) | 0.711 (+0.077 ± 0.022) | 0.708 (+0.074 ± 0.011) | 0.975 (+0.341 ± 0.019) |
     | 2,000,000-2,499,999 | 7,143 (1.4%) | 5,348 | 1.7% | 47.8% | 95.2% | 0.542 | 0.626 (+0.084 ± 0.020) | 0.656 (+0.114 ± 0.037) | 0.595 (+0.053 ± 0.020) | 0.976 (+0.433 ± 0.028) |

     L adds 1.3 to 1.4 products on average (the loan applied for at T is among them); the spread of the T-own AUC across the 5 repeats is 0.010 and 0.017. The other L lie inside the same test window. L's default flag alone ranks T's default at 0.962 and 0.967 ROC AUC. The later application thus carries the earlier loan's outcome twice: in its history and, more strongly, in its own label.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No line (implemented) | as now | the probe finds no unit in the frame | the notes describe the mechanism the rule names |
     | B | The protocol line | a sentence in the notes and `splits_comment`: each test row is predicted from the training side and its own features; a later application of the same client may list the loan with its record | as for the swept cases; text only; the channel is measured (+0.08 to +0.10 ROC AUC from the history, 0.96 from the later label) | none beyond the sentence |
     | C | Measure first | for linked test applications of the inner windows, whether the later application's history separates the earlier default | sizes the channel | a run on the cluster |

   * **Recommendation:** B, now backed by the measurement (C, 2026-12-01): the later history separates the earlier default; the line should name both the later application's product record and its default flag, the stronger channel. **Decision:** A, B or C?

   **Notes for the AI:** on B, add the line to `curation_comments` and `splits_comment` in the wording of the swept
   cases, with an Assessment line; on C, run the measurement on the cluster with the raw product rows and `client_keys`,
   then B if the later history separates the outcome.

   **Andrej (2026-12-04, change):** Option B: The protocol line.

   **Resolved (2026-12-04, Andrej):** change, B. `dataset.py`: a `Protocol (LEAK-9, an evaluation channel)` note in `curation_comments` (a later application of the same client lists the earlier loan with its payment record and carries its outcome in its own default; measured on the windows of 500,000 of 2026-12-01: +0.08 to +0.10 ROC AUC from the later application's new products, 0.96 to 0.97 from its default flag; no shipped column keys a client, so the score is honest; the protocol reads only the fold's training side and each test row's own features) and a `Protocol:` sentence in `splits_comment`. The record has the CC line and an Assessment line.

   [^r9-l9]: **LEAK-9** (Should; amended 2026-11-29): the protocol reads only the fold's train side and each test row's own features; a definition where a later row carries the label says so in its notes.

10. **Take `enc_loans_credit_type` out of the repeat-client link key and link histories from 5 products, so that the filter also catches clients whose earlier report predates a credit-type recode?**

   * **Problem:**
     - Without credit type in the key and from 5 products, the link finds 7,828 more links between a client's applications, and on these the later application defaults in 64% of the cases where the earlier one did (114 earlier defaults), against a base rate of 3.5%, while a shuffled control finds 0 chance links at 5 or 6 products, with or without credit type.
     - The shipped key misses them because the source recoded credit type twice on products of every age (code 7 from application 1,306,006, code 6 from about id 2,200,000), so a report from before a recode is no longer the start of the same client's report after it; more than half of the extra links cross a recode.
     - The key (credit type among the seven linked fields, at least 6 products) was the definition's choice when the dataset was added and never came to you as an issue, and changing it changes the training rows of every window.
   * **Background:** each training side leaves out the applications linked to a test application of its window, because a client's earlier default flag was often set after the later application, so it carries the later application's own outcome[^r10-s9]. The release has no client id: the definition links two applications when the earlier history, read on seven fields a product keeps from report to report, is the start of the later one, over at least 6 products. Its stated reason for 6 ("shorter ones match by chance too often") is refuted by the 0 chance links. As code 7 appears, code 1 falls from about 9% to 0.5% of all products, and type-7 products sit all through the histories, so old products were relabelled, not new loans of a new type (column and split auditors, devil's advocate); the feature side of the recode is a note, not this issue.
   * **Effect on the task:** with the shipped key, 26, 24 and 18 more test applications per window than under B have their own client's earlier default in training, a label a bank refitting at the window's start would not hold; no measurable change in ROC AUC either way.
   * **Experiments:** second-round mediator on all 3,000,000 applications and 26,162,717 products, the keys built as `client_keys` builds them; the shuffled control permutes products within each position across applications:

     | Key | Min. products | Links | Linked applications | Shuffled-control links | P(later default \| earlier default) | P(later default \| no earlier default) | Pairs across id 1,300,000 | Pairs across id 2,250,000 |
     |---|---|---|---|---|---|---|---|---|
     | with credit type (implemented) | 6 | 61,961 | 103,519 | 0 | 0.902 | 0.0190 | 14,132 | 15,726 |
     | with credit type | 5 | 75,178 | 124,553 | 0 | 0.892 | 0.0204 | 18,295 | 19,297 |
     | without credit type | 6 | 68,432 | 113,576 | 0 | 0.894 | 0.0200 | 17,415 | 17,621 |
     | without credit type (B) | 5 | 83,006 | 136,321 | 0 | 0.873 | 0.0215 | 22,373 | 21,670 |

     The links that dropping credit type adds (mediator; the record's own agreement at this id distance is about 53%):

     | Min. products | Extra links | P(later default \| earlier default) (earlier defaults) | Across 1,300,000 | Across 2,250,000 | Median id distance |
     |---|---|---|---|---|---|
     | 6 | 6,471 | 0.782 (78) | 3,283 | 1,895 | 794,000 |
     | 5 | 7,828 | 0.640 (114) | 4,078 | 2,373 | 833,000 |

     Per window at the gap of 720,000, recorded (issue 8's resolution, claim auditor reproduced them) against the second round (mediator); ROC AUC of LightGBM (300 trees, learning rate 0.05, 63 leaves) fit on the newest 1M eligible rows of each training side and scored on the whole window, one seed, B against the key with credit type at 5 products (the mediator did not score the shipped key; the claim auditor's run on it gives 0.732 / 0.738 / 0.746):

     | Window (test ids) | Training rows removed, A (recorded) | Training rows removed, B | Test applications whose linked earlier one defaulted, A / with credit type at 5 / B | Train share, A / B | ROC AUC, B / with credit type at 5 |
     |---|---|---|---|---|---|
     | 2,600,000-2,849,999 | 3,577 | 5,407 | 19 / 33 / 45 | 65.84% / 65.78% | 0.7330 / 0.7332 |
     | 2,350,000-2,599,999 | 2,527 | 3,883 | 21 / 36 / 45 | 57.10% / 57.06% | 0.7381 / 0.7375 |
     | 2,100,000-2,349,999 | 2,184 | 3,561 | 9 / 21 / 27 | 48.34% / 48.30% | 0.7460 / 0.7461 |

   * **Consistency:** the key follows the cases where a client was rebuilt from stable fields, alfa_battle_2_0_task_2 and lending_club's `borrower_key`; neither had a recode inside its range, so dropping a recoded field from a link key is new, not a departure (mediator).
   * **Panel:** the devil's advocate found both the recode and that links at 5 products are as reliable as at 6; the critic asked to repair the key, as the rule asks for a check that the filter removes the shortcut, and would accept a note alone if the lost links proved negligible; the advocate conceded the threshold but asked for a measurement first, as a looser key could add chance links; the mediator's run found no chance links and real extra links, and rules for the change (listed by the mediator as a change with no decision; it comes to you because it changes the training rows).
   * **Reflection:** evidence was missing: `dataset check` reported the recode as `splits_feature_rare_rate_shift`, whose hint asks for the date to be found and raised, and neither the review nor the first panel read it; the record's own shuffled control (124,138 pairs at 3 or more products against 369 by chance) already contradicted the threshold's reason.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the key (implemented) | credit type among the seven linked fields, histories of 6 products or more; 3,577 / 2,527 / 2,184 training rows removed per window | no change to the training rows; its links agree most (0.902) | misses links across both recodes; 19 / 21 / 9 test applications per window caught against 45 / 45 / 27 under B; the threshold's stated reason is refuted |
     | B | Drop credit type, link from 5 products | `enc_loans_credit_type` leaves `STATIC_FIELDS`, `LINK_MIN_PRODUCTS = 5`; 5,407 / 3,883 / 3,561 training rows removed per window | links across both recodes; 0 chance links in the shuffled control; no measurable ROC AUC change | train share 0.04 to 0.06 points lower (oldest window 48.30%); the extra links agree less (0.64, against a base rate of 0.035) |

     Effort: a constant and a tuple in `dataset.py`, then the split numbers, the notes and `dataset check` again.

   * **Recommendation:** B: the filter exists to remove the own client's earlier default from training whatever it costs, the extra links are real (0.64 against 0.035, none by chance), and they cost 0.04 to 0.06 points of train share and no measurable score. **Decision:** A or B?

   **Notes for the AI:** on B, remove `("enc_loans_credit_type", 3)` from `STATIC_FIELDS` (the packed key drops from 23 to 20 bits) and "type" from its docstring; set `LINK_MIN_PRODUCTS = 5` with the measured reason (0 chance links in a per-position shuffle at 5 and 6 products; P(later default | earlier default) 0.873 at 5 without credit type) in place of "shorter ones match by chance too often"; update the `client_keys` docstring; re-run `dataset check`, the leak and later-rows probes and the split counts; update the "Repeat clients" note and `splits_comment` (links, linked applications and clients, removed rows 5,407 / 3,883 / 3,561, the linked test applications with an earlier default 45 / 45 / 27 and their default rates), the train shares in the task summary, the splits comment and the accepted `splits_train_under_half` reason (oldest window 48.30%), the record's outcome and horizon figures; a CC line. If issue 11 also goes B, apply this key first, as issue 11's figures assume it. On A, a CC line; the refuted reason is replaced anyway by the text fixes of this round.

   [^r10-s9]: **SPLIT-9** (Must; amended 2026-11-05, Lennart): a training row whose label tells a test row's outcome and was not yet known at the prediction point must not be in train; the shortcut is measured and removed, whatever it costs the floor; the link to the row's own entity is measured, not asserted, on a key rebuilt from stable fields where the release has no id; "Check that the filter removes the shortcut". Cases: alfa_battle_2_0_task_2 (the training products of clients with a product in the test window dropped).

   **Andrej (2026-12-12, change):** Option B: Drop credit type, link from 5 products.

   **Resolved (2026-12-12, Andrej):** change, B. `dataset.py`: `enc_loans_credit_type` left `STATIC_FIELDS` (the packed key is 20 bits) with the recodes as the reason, `LINK_MIN_PRODUCTS = 5` with the measured reason (0 links in a per-position shuffle at 5 and 6 products; later default after an earlier one 0.873 over all linked pairs) in place of "shorter ones match by chance too often". The prepared features were rebuilt with the new `client_key`: 80,271 links join 136,321 applications (4.5%) into 63,836 clients (over consecutive linked pairs: later default 89.7% after an earlier default, 2.0% otherwise; the earlier one defaulted in 47.5% of the later defaults). With issue 11's gap of 670,000 the training sides leave out 5,696 / 4,120 / 3,832 linked applications (newest window first), and 45 / 47 / 32 test applications have a linked earlier application that defaulted (default rate 22.2% / 25.5% / 25.0%); at the gap of 720,000 the counts are the issue's 5,407 / 3,883 / 3,561 and 45 / 45 / 27. The "Repeat clients" note (with the exclusion's reason reworded: the flag has no horizon and the granted later loan shows the earlier default had not shown), a new note on the two credit-type recodes on the feature side, the splits comment and the decision table's reason follow. `dataset check`: 0 errors, 0 warnings. The record has the CC line.

11. **Keep the gap of 720,000 applications with the floor exception (the oldest window trains on 48.3%), or shorten the gap to 670,000 so that every window trains on half the data?**

   * **Problem:**
     - A gap of 670,000 applications keeps all three windows at half the data or more (67.52 / 58.80 / 50.04%), so the oldest window's floor exception taken with issue 8 would not be needed; issue 8's options held the gap fixed and never offered it.
     - The two gaps are about 4.7-5.7 and 5.0-6.1 months (0.7-0.85 months per 100,000 ids), and the rate at which returning clients' earlier loans defaulted falls smoothly through both, so the data place no edge of the label's delay between them.
     - ROC AUC does not separate them, and at 670,000 an estimated 3.5% of the training defaults have not shown yet at the window's start, against 3.0% at 720,000.
   * **Reopens:** Issue 8, settled by Andrej on 2026-12-04 as option B (cut the newest 150,000 applications; the oldest window's 48.3% accepted as the floor exception), and the horizon's gap of 720,000 (H, settled by Andrej on 2026-12-03 as option C).
   * **Background:** the gap keeps out of training the loans whose default had not yet shown when a model is refit at the window's start. The source states no horizon for `flag`, so the record sized the gap from returning clients (how often the earlier loan defaulted, by id distance) and converted "about 6 months" at 0.7-0.85 months per 100,000 ids. The rules put the gap first: where it breaks the floor of half, later or fewer windows come first, then the curator's exception down to 30%[^r11-s10][^r11-s14]. Later windows do not exist (the newest 150,000 are cut) and fewer than three are not allowed; windows of 200,000 would also keep the floor but change the window length you signed off (precedent checker), so they are not offered. The second round's numbers below use issue 10's key B; with the shipped key a gap of 670,000 gives 67.6 / 58.9 / 50.1% (devil's advocate).
   * **Effect on the task:** B adds to each training side the 50,000 applications 670,000 to 720,000 before the window (about 4.7 to 6.1 months), so the benchmark trains on slightly more outcomes that a bank refitting at the window's start would not yet know (about 0.5 points more of the training defaults); the score does not move beyond seed noise.
   * **Experiments:** recorded (H, issue 8) against the second round (mediator: LightGBM, 300 trees, learning rate 0.05, 63 leaves, on the newest 1M eligible rows of each training side, two seeds, scored on the whole window; seed noise up to 0.0010):

     | | Recorded: gap 720,000 (A) | Second round: gap 720,000 (A) | Second round: gap 670,000 (B) |
     |---|---|---|---|
     | Months (0.7-0.85 per 100,000 ids) | about 6 | 5.0-6.1 | 4.7-5.7 |
     | Train share, newest / mid / oldest window | 65.8 / 57.1 / 48.3% | 65.78 / 57.06 / 48.30% | 67.52 / 58.80 / 50.04% |
     | Floor exception | yes | yes | no |
     | Returners' earlier default rate, the 50,000 newest training applications (id distance); key with credit type at 5 / key B | not measured | 0.43% / 0.37% (720,000-770,000) | 0.52% / 0.51% (670,000-720,000) |
     | The same, as a share of the rate under 150,000 ids apart (4.69%) | not measured | about 9% | about 11% |
     | Estimated share of the training defaults (newest 1M) not yet shown at the window's start | not measured | about 3.0% | about 3.5% |
     | ROC AUC, newest window (seeds 0, 1) | not measured for this choice | 0.7332, 0.7322 | 0.7339, 0.7321 |
     | ROC AUC, mid window | not measured | 0.7375, 0.7381 | 0.7379, 0.7377 |
     | ROC AUC, oldest window | not measured | 0.7461, 0.7452 | 0.7460, 0.7454 |

     Returning clients' earlier default rate by id distance between consecutive linked applications (mediator, key with credit type at 5 products; the record's coarser table: 1.63% at 3-5 months, 0.54% at 6-8, 0.10% at 9-12):

     | Id distance | under 150,000 | 450,000-570,000 | 570,000-620,000 | 620,000-670,000 | 670,000-720,000 | 720,000-770,000 | 770,000-870,000 | 870,000-1,000,000 | 1,000,000-1,300,000 |
     |---|---|---|---|---|---|---|---|---|---|
     | Earlier default rate | 4.69% | 1.30% | 0.71% | 0.56% | 0.52% | 0.43% | 0.32% | 0.15% | 0.13% |

     The "not yet shown" row weights this curve by the sampled training rows and assumes the returners' curve holds for every loan.
   * **Consistency:** A matches floor exceptions at the same level, pricing_game_2016_french_fleet (48.7%) and nhamcs_ed_death_after_triage (49.996%) (precedent checker); none of them had a gap that kept the floor, so B would be the first gap set with the floor in view. alfa_battle_2_0_task_2 and lending_club ship the same kind of default label with no gap, under exceptions taken before the gap was put above the floor.
   * **Panel:** the advocate (A): a gap shortened until the floor fits is sized by the floor, not by the delay, the 670,000-720,000 band still shows 0.52% earlier defaults, and the exception is the rule's written path; the critic (B): 720,000 is a rounding of "about 6 months", not a measured edge, both gaps are equally the delay on this evidence, and the one that needs no exception is the rule's first step; the devil's advocate found the option; the mediator recommends A, narrowly.
   * **Reflection:** evidence was missing, and the floor exception is weakened: issue 8's options table held the gap fixed although it was converted from months with about ±10% uncertainty, and nobody asked which gap would just keep the floor.
   * **Unknown:** a stated performance window for `flag` would settle it; none is published.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Gap 720,000, floor exception (implemented) | training sides end 720,000 applications before each window; oldest window at 48.30% under your exception | the gap is set by the delay alone; floor exceptions at 48.7% and 49.996% elsewhere | an exception the data could avoid at no measurable score cost |
     | B | Gap 670,000, no exception | `GAP = 670_000`; every window at 50.04% or more | no exception; the same score; 1.7 points more train share per window | about 0.5 points more training defaults not yet shown; the gap is chosen with the floor in view |

   * **Recommendation:** A, narrowly: the gap is sized by the label's delay before the floor is considered[^r11-s10], and B buys back only 1.7 points of train share at about 0.5 points more unshown training defaults; B is defensible, as the evidence cannot place the delay's edge between the two gaps. On A the splits comment names 670,000 and why it was declined. **Decision:** A or B?

   **Notes for the AI:** on A, add to `splits_comment` that a gap of 670,000 would keep every window at half the data and was declined because the gap is sized by the delay, not the floor (with the delay curve above); a CC line. On B, set `GAP = 670_000`; remove `splits_train_under_half` from `accepted_check_warnings` and move `split_leaf` from `L-ORDER.exception` to `L-ORDER.windows`; the training sides then end before ids 1,930,000, 1,680,000 and 1,430,000, and ids 1,930,000-2,099,999 are in no split (application 2,004,475 among them, so the accepted `dataset_constant_column` on `pre_loans3060__4` stays: check it); rewrite the `GAP` docstring, the task summary's split text, `splits_comment`, the repeat-client and row-budget notes and the record's outcome and horizon figures; re-run `dataset check` and the leak and later-rows probes; a CC line.

   [^r11-s10]: **SPLIT-10** (Must; applies SPLIT-9): train as deployed; the gap is the target's delay, "whatever a measurement shows"; "Where the gap breaks SPLIT-14's floor, the gap stays: first try later or fewer windows that keep the floor; where none does, the curator's exception". split_tree.md: "A gap the label's delay needs is never excepted".
   [^r11-s14]: **SPLIT-14** (Must; amended 2026-11-08 and 2026-11-11, Lennart): at least 3 windows, each trained on at least 50% of the data; a window under 50% is the curator's exception, down to 30%.

   **Andrej (2026-12-12, change):** Option B: Gap 670,000, no exception.

   **Resolved (2026-12-12, Andrej):** change, B: the gap is 670,000 applications as the estimate of the default's delay, about 4.7 to 5.7 months; 670,000 and 720,000 both lie inside the ±10% of the conversion from ids to months and the data place no edge of the delay between them, so 670,000 is chosen within that range, with the effect that every window trains on half the data or more. `dataset.py`: `GAP = 670_000` with its docstring (most defaults shown by then, with the returners' curve on the new key: 4.6% under 150,000 ids apart, 0.47% at 670,000-720,000, 0.34% at 720,000-770,000, 0.13-0.15% past 870,000); `splits_train_under_half` removed from `accepted_check_warnings`; `split_leaf` `L-ORDER.windows`; the task summary's split and fit reason, the splits comment, the row-budget note and the accepted `task_label_time_gap` and `dataset_constant_column` reasons follow. Recounted with issue 10's key: training sides end before ids 1,930,000, 1,680,000 and 1,430,000 and hold 1,924,304 / 1,675,880 / 1,426,168 applications (67.52% / 58.80% / 50.04% of the 2,850,000); ids 1,930,000-2,099,999 are in no split, application 2,004,475 among them, so `pre_loans3060__4` stays constant and its acceptance holds; about 3.2% to 3.4% of the newest million training defaults had not shown at a window's start by the curve (2.8% to 2.9% at 720,000). `dataset check`: 0 errors, 0 warnings. The record has the CC line.

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: the fresh panel, the devil's advocate and the debate confirm the recorded decisions (the 61,961 links with 0 chance links, the cut of the newest 150,000, `time_index`, the sampler, the interval codes, the protocol line); credit type was recoded twice (code 7 from application 1,306,006, code 6 from about id 2,200,000), to be noted on the feature side (a text fix), and the repeat-client link key misses real links across the recodes (issue 10: drop credit type from the key and link from 5 products, change recommended); a gap of 670,000 would keep every window at half the data (issue 11: keep 720,000 and the floor exception, A, narrowly); no exploit above noise.
First round (2026-11-09): ship after changes (mediator). The rebuttal round was skipped under the budget rule: the opening
briefs converged except on `time_index` as an input and the id-order quote, which the mediator settled from the
source file (description.xlsx, re-read 2026-11-09). Claim audit: no claim refuted. Column audit: no leak in any
column. Split audit: right with notes (no gap, now recorded as an exception). Blind review: include with
changes (its concern about the id order is answered by the quote). Task gamer: no exploit above noise; training on the newest 300k rows instead of a random 300k gains up to 0.0046, a
modelling choice (no change). Disputed:
`time_index` as an input (issue 2); "fictitious" left to the curator (issue 1).

<details><summary>Mediator</summary>

Mediator report: alfa_bank_credit_history_default (folder alfa_bank_credit_history_default_1m), 2026-11-09
Rebuttal round skipped (budget rule); settled on the opening briefs, the seven phase-A reports and the builder's report.

1. RECOMMENDATION (judgment record)
Verdict: ship after changes.
Validity: SEL-1 holds; SEL-16/PROV-3 open for the curator (rules 3.3 say "fictitious"; PROV-3 tests pass; issue 1);
  USE-1 holds (approximate fit: a bureau-only sub-score); LEAK-10 holds (23% recency test, history "до момента подачи
  заявки"); LEAK-16..21 hold (copies only without time_index, short histories, LEAK-18); LEAK-30 kept with its note;
  SPLIT-7/22 hold (id order quoted verbatim below); SPLIT-9 holds (repeat-client filter, 0 shared client_key);
  SPLIT-10 departed from (gap 0) for SPLIT-14: record as exception, not application (change 1); SPLIT-12/14/19 hold.
Value: TP holds (LightGBM 0.73, 16.4k-19.0k positives per test window); MET-2 holds (ROC AUC, source's metric).
Quality: CLEAN-14 holds; CLEAN-19 baseline counts kept (no published top solution) with a note (change 3).
Weighed: size +, source + (organiser files), licence - (rules forbid passing on; noted), recency features lost -.
For the curator: issue 1 (Must, "fictitious"), issue 2 (time_index as input, weighing), issue 3 (row_budget library
  change), issue 4 (SPLIT-10 amendment, cross-dataset), issue 5 (Anonymized marker confirmation).

2. CHANGES TO MAKE NOW (no decision needed)
C1. SPLIT-10 / SPLIT-14 (P4): restate the splits comment's "No gap (SPLIT-10 as amended 2026-11-05)" as an exception
    to SPLIT-10 serving SPLIT-14's floor, like alfa_battle_2_0_task_2 (2026-10-21). None of the amended rule's no-gap
    conditions holds (no label dates, no fixed horizon); the 250k gap would leave the oldest window 42%. Every panel
    agent who spoke to it agrees (advocate concedes, critic, split, domain, precedent). Wording only, no rebuild.
    Record the exception in the record's CC lines.
C2. Reproducibility (builder issue 2, metadata): until the library takes row_budget after a custom _make_splits, keep
    the README sentence on the frame size and make it plain: 3,000,000 source applications -> 2,503,777 rows = union of
    three 500k test windows and three 1M stratified training samples (ids below 1.5M kept at about two thirds); no
    filter by target besides the SPLIT-9 removal. The blind reviewer read the gap as "500k rows dropped unexplained".
C3. CLEAN-19 note (quality, Should): one line in the description that the table is a bag-of-codes aggregation of the
    product sequences (organisers' baseline), losing order and recency, which caps scores (0.73 here vs 0.783 private
    on sequences). The definition already says the construction; add the consequence.
C4. Note in the record that the id-order quote was re-read (below) so SPLIT-7 is no longer "untested".

3. ISSUES FOR THE CURATOR (ranked: validity first, Must first)
Issue 1 (P2/P5, Must; SEL-16, PROV-3): "fictitious" in the competition rules.
  Problem: rules 3.3 say "данные вымышленных кредитных историй" / "вымышленного клиента"; the ODS page says carefully
  anonymised data of Alfa-Bank clients. Effect: if generated, the task is not real (exclude).
  For keeping (advocate, builder, domain, precedent): PROV-3 tests pass: flags fall inside one code of the field they
  summarise; rn keeps opening order in 99.53% of 14.8M changes vs 42% shuffled; no row-counter pattern; newest-product
  recency raises default 2.4% -> 5.0% (a real credit-hunger pattern); first-party page contradicts "fictitious".
  Against (critic): no panel agent re-ran the tests; first case of its kind; the sibling's rules not checked.
  Precedent: none direct; ibm_hr and water_quality excluded where the creator states generation and nothing
  contradicts it. Distinguishing fact here: a conflicting first-party statement plus passing tests.
  What would settle it: the sibling's (alfa_battle_2_0_task_2) competition rules read for the same wording (the grep of
  its definition and record finds no "fictitious"; its rules PDF was not read); or a statement from the organiser.
  Decision: read "fictitious" as legal wording for anonymised records (recommended; write the reading into the record
  as a precedent) or exclude.
Issue 2 (P4, weighing; SPLIT-22, no house rule): time_index (application id) also a model input?
  Facts agreed: every test value lies beyond the training range; it never helps.
  Measured: gamer (random 300k training sample, 400 trees) -0.0022/-0.0032/-0.0032 vs random-column noise up to
    -0.0015; split auditor (full 1M training sides, 300 trees) -0.0004/-0.0006/+0.0012, noise ~0.0016, mean prediction
    shifted up by 0.0018-0.0045. The two setups differ (training size), so the numbers do not contradict each other:
    the harm is small and grows when the training sample is thinner. Not a conflict of rules; no rule decides.
  For keeping (advocate, precedent): california_house_prices_2020 keeps the id as time column and feature; ROC AUC per
    window is invariant to a constant shift; no rule forbids it.
  For dropping from features (critic, column, split, gamer, blind): an ordering key that extrapolates, helps no honest
    model, measured harm at 300k.
  Mildest remedy if dropped: keep it as the time column, mark it not a feature; then restate the duplicates note
    without time_index (2.8k-4.8k test rows have train copies, LEAK-18, harmless). A departure from california would
    name its fact: here the id is a fine-grained per-application counter with no coarser time, and a measured harm.
  What would settle it: the curator's house convention on time columns as inputs (applies across datasets).
Issue 3 (process, not a rule): library change so make_splits applies a declared row_budget after a custom
  _make_splits (builder option a). Supported by split auditor, critic, advocate. A change to
  src/data_foundry/v2, beyond this dataset; C2 covers the gap until then.
Issue 4 (cross-dataset; principles.md "Exceptions and amendments"): this is the fifth SPLIT-10 exception serving
  SPLIT-14 (alfa_battle_2_0_task_2, lending_club, spanish_homeowners_motor_insurance_2010_2014,
  wisconsin_local_government_property_insurance_fund, this); an amendment is due at the third. Proposed (precedent
  checker): "no gap where the needed gap breaks SPLIT-14's floor and SPLIT-9 is met", citing the five cases.
Issue 5 (selection.md marker): confirm the Anonymized marker (every amount and day count replaced by random interval
  numbers; description.xlsx footnotes * and **), as on the sibling. No one disputes it.
Notes only (no decision): LEAK-24 release-end default fall (applicants, measured; kept); EV-4 licence (rules 6.1.5,
  6.1.9; already in the definition's license field; critic's remedy met: cite the organiser files, which the
  definition does). Selection to issued loans only (domain): note.

4. AGREED FACTS
- Source: 3,000,000 applications, target 3.55% (106,442); 418 inputs (417 counts + time_index), no constants, uint8.
- Id order is time, quoted verbatim from description.xlsx (sheet 1, row "id"; re-read by the mediator 2026-11-09):
  "Идентификатор заявки. Заявки пронумерованы так, что более поздним заявкам соответствует более поздняя дата."
  This settles disputed fact (b) and answers the blind reviewer's concern 1 (he had no access to the xlsx). A weak or
  non-monotone label trend by id (AUC 0.495-0.522) does not refute stated order.
- Splits: test ids 2.5-3.0M / 2.0-2.5M / 1.5-2.0M; max train id below test min; 1M/500k sizes; frame 2,503,777.
- SPLIT-9 filter: 13,224 / 10,642 / 7,743 training rows removed; 0 shared client_key after.
- Gap: a 250k gap costs 0.0010-0.0015 AUC (upper bound) and would leave the oldest window at 42%.
- No leak in any column; LEAK-30 interval cuts likely over all rows (weak, noted).
- Task gamer: no exploit above noise (0.0015).
- ROC AUC is the source's metric; best private 0.782805.

Task gamer's exploits mapped:
- Count of identical vectors over train+test: LEAK-30 (transductive), new, gain -0.0013..+0.0010 = none. No issue.
- Training-label lookup of exact copies: LEAK-16..21 / LEAK-18, known (definition's duplicates note), 0.6-1.0% of test
  rows, gain -0.0003..-0.0002; matches the note (natural coarse repeats). No issue.
- time_index as feature: SPLIT-22, known (issue 2), harms. Issue 2.
- Recent 300k training rows +0.0046/+0.0037/+0.0009: SPLIT-14 / modelling choice, new; not a task flaw (a participant
  may weight recent rows). Optional, no change recommended: shrinking training sets to recent rows would change the
  shared random-sample design for all temporal 1M versions.
- Lookup in the public HF copy: known for every public set; not ranked.
No exploit's gain differs from what a note says.

5. CONSISTENCY WITH PRECEDENT
- time_index as time column: follows california_house_prices_2020; sibling dropped app_id because a month was
  rebuildable there (distinguishing fact). Dropping it as an input (issue 2) would depart from california, with the fact
  named above, or as a curator convention.
- Gap 0: C1 brings it in line with alfa_battle_2_0_task_2 and lending_club; as written it departed (application) with
  no amendment condition met.
- SPLIT-9 filter: same as alfa_battle_2_0_task_2.
- "Fictitious": no precedent; whatever the curator decides becomes the first case (add to provenance.md Cases).
- Metric: source's ROC AUC, consistent with the MET-4 tension row (a company's competition).
- Anonymized marker: consistent with the sibling.

</details>

<details><summary>Claim audit</summary>

Claim auditor: alfa_bank_credit_history_default_1m (2026-11-09)
Verdict: no claim refuted. Pipeline run in memory only (_load_raw, _clean, _make_splits on the cached application_features.parquet), nothing built.

claim | source | test | result | evidence | rule
10 target 3.55% | curation_comments, claims 10 | count flag in raw | holds | 106,442 / 3,000,000 = 0.03548 | -
16 418 inputs | claims 16, task_summary.known | count columns after _clean | holds | 418 (417 counts incl. n_products + time_index); no constant column; max count 58 fits uint8 | CLEAN-14
18 drop of 3 codes | _clean asserts | ran asserts | holds | asserts pass on the data | CLEAN
23 windows | splits_comment | ids per split | holds | test 2.5M-3.0M / 2.0M-2.5M / 1.5M-2.0M; max train id below test min; no index overlap | SPLIT-11/12
25 SPLIT-9 filter | splits_comment, decision 1 | client_key of train vs test per split | holds | 0 training applications share a client_key with their test window | SPLIT-9
28 budget and frame | splits_comment, version_comment | sizes, overlap, rates | holds | 1,000,000 / 500,000 each; frame 2,503,777; train pos rate 3.62/3.63/3.57% vs 3.55% overall (stratified); train sides overlap 798k/599k/748k (one shared random order, as stated) | -
P6 worth benchmarking | builder checklist | test positives | holds | 16,407, 17,715, 18,998 | TP
21/32 copies across split | claims 21, 32 | hash of all features without time_index, test vs train | holds | 2,823 / 4,092 / 4,771 test rows have an exact copy in train, none with 5+ products (all short coarse histories, LEAK-18) | LEAK-16..21
12 metric | metric block | ODS page, data tab, FAQ text | holds | "Метрика соревнования - ROC AUC"; leaderboard column ROC AUC; binary per application, no scoring inputs; every window has >16k positives | MET-1..3
13 best private 0.782805 | claims 13 | ods_lb.html | holds | 134 teams, 1st 0.782805 | -
29 / decision 2 release-end fall | decision 2 why | default rate per 100k block | holds | newest 2.61% vs 3.05%-4.15% before (text's 3.1-4.2 is rounding) | LEAK-24
implicit: time_index is a fair feature | definition | AUC of -time_index alone per test window | holds (weak signal, as intended for a temporal task) | 0.522 / 0.519 / 0.505 | SPLIT-22
implicit: horizon / label maturity | fit_reason | untestable: no label dates, one extraction | untested | - | LEAK-24, EV-5
22 id order = time | description.xlsx | not re-read (xlsx quote taken from builder) | untested here | - | SPLIT-7
6 "fictitious" | rules 3.3 | builder's PROV-3 tests not re-run | untested here (no new test cheaper than the builder's) | prov3.log | SEL-16, PROV-3

Minor inconsistency (not a refutation): decision 2's why says the mean prediction drops "from 3.6% to 3.0%", curation_comments says "2.9-3.1%"; same fact, consistent within range.

Ranked refuted: none.
Ranked untested: (1) "fictitious" data, SEL-16/PROV-3 Must, curator issue 1 stands; remedy: curator decision, as drafted. (2) Label maturity at the release end (LEAK-24): no data can settle it; remedy: keep the note. (3) id order = time (SPLIT-7): rests on description.xlsx quote; remedy: a reviewer opens description.xlsx once.
Builder issues weighed: issue 2 (row_budget not recorded) is metadata only, the budget is applied correctly (verified sizes); issue 3 gap 0 consistent with measured small gap cost.

</details>

<details><summary>Column audit</summary>

Column auditor: alfa_bank_credit_history_default_1m (2026-11-09)

Verdict: no leak and no cleaning problem in any column. One question for the curator (time_index as model input), plus two notes.

Checked: application_features.parquet (3,000,000 x 422): no constant column, no count >= 255 (uint8 is safe), 59 fields with 2 to 20 codes each. dtype probe: 0 of 418 flagged ("no codebook": description.xlsx only describes id and flag, and the field meanings come from the ODS data tab, as quoted in curation_comments).

Column table (grouped: the 417 counts share one construction)
column | meaning | known at prediction? | dtype and cleaning | verdict | rule
default (target) | source flag, 1 = default on the issued loan, no horizon | outcome | category No/Yes | fine (horizon gap noted, LEAK-24) | CLEAN-25
time_index | application id, in date order (description.xlsx) | yes, it is the application order | int64, time column, also a model input | question | SPLIT-7/SPLIT-22
n_products | number of bureau products before the application | yes ("до момента подачи заявки"; LEAK-10 recency test, 23%) | uint8 count | fine | CLEAN-14
pre_since_opened/confirmed__k, pre_pterm/fterm__k, pre_till_pclose/fclose__k | day counts to the collection date, as random interval codes | yes, measured to the application moment; the sign of pre_till_* cannot be read (random codes), and fclose_flag sits inside one code | uint8 counts per code, no order assumed | fine | CLEAN-14, LEAK-37 (cannot verify)
pre_loans_credit_limit, next_pay_summ, outstanding, max_overdue_sum, credit_cost_rate __k | amounts as random intervals | yes | counts | fine; max_overdue_sum__0 dropped correctly (it marks the same single product) | CLEAN-14
pre_loans_total_overdue__0/1 | current overdue debt, one code on all products but one | yes | dropped (the __0 count equals n_products) | fine, correct drop | CLEAN-*
pre_loans5/530/3060/6090/90 __k, is_zero_* | late-payment counts by bucket and zero flags | yes | counts | fine | CLEAN-14
pre_util, pre_over2limit, pre_maxover2limit, is_zero_util/over2limit/maxover2limit | utilisation ratios | yes | counts | fine | CLEAN-14
enc_paym_0..24 __k | monthly payment status, last 25 months | yes (at collection) | counts, 4 codes each | fine | CLEAN-14
enc_loans_account_holder_type, credit_status, credit_type, account_cur __k | relation, status, type, currency | yes (status as of the application) | counts | fine | CLEAN-14
pclose_flag, fclose_flag __0/__1 | planned/actual close date is missing | yes | counts | fine | CLEAN-14
id/rn (product level), client_key | ids | - | not in the frame: rn ordered the linking, client_key dropped after the splits | fine |

Problems, ranked
1. (Question, low) time_index is a model input. Under a temporal split its test values are all beyond the training range. A tree treats it as a constant at the edge, but it can still pick up the default-rate drift (3.0-4.5% falling to 2.5-2.9% at the newest end). The mildest remedy is to keep it if the house convention keeps the time column as a feature; otherwise the curator marks it as not a feature. I did not measure its effect.
2. (Note) Each of the 12 two-code fields (the is_zero_*, pclose_flag, fclose_flag, pre_loans_total_overdue already dropped) gives __0 + __1 = n_products, so one count of each pair is redundant. This is lossless, harmless, and the organisers' baseline. Remedy: none.
3. (Note, kept) The interval cuts were most likely made over all rows (LEAK-30, weak). Already stated in the definition.
Builder issues weighed in my role: issue 5 (baseline features only) is acceptable, since no richer published features exist. Issues 1, 2, 3, 4, 6 and 7 do not concern columns.

</details>

<details><summary>Split audit</summary>

Split auditor: alfa_bank_credit_history_default_1m
Verdict: right with notes.

Regime. A bank scores each new application from the client's bureau report and refits on past applications: a stream
over time. Declared temporal on time_index (the application id, stated by description.xlsx to follow the date;
SPLIT-7, SPLIT-22). Three expanding windows of 500,000 (the competition's own test size, SPLIT-12/19); train sides
50/67/83% before sampling (SPLIT-14 met). Measured train/test ranges: [1, 2,499,998] -> [2.5M, 3.0M), [1, 1,999,999]
-> [2.0M, 2.5M), [1, 1,499,999] -> [1.5M, 2.0M); no overlap. Training side sampled to 1M (stratified), test 500k.
Not a grouped task: a new client is not the use case (most applicants are unseen; 3.5% of applications link), so the
SPLIT-9 filter on linked repeat clients is the right handling of the hidden groups, not a grouped split.

Gap and late labels. No label dates, no horizon. Gap 0, defended by the builder's measurement (a 250k gap costs
0.0010-0.0015 AUC, an upper bound; it would put the oldest window at 42%). Same facts as alfa_battle_2_0_task_2,
recorded there as an exception (builder's issue 3). I agree with gap 0; I lean to recording it as an exception
serving SPLIT-14 like the sibling, since "every label final at release / not selected by outcome" (the 11-05
amendment) cannot be shown here without label dates. Rate by training quarter (newest window): 3.20, 3.81, 3.81,
3.63%; test 3.28%. The newest quarter drops less than the release-end window, consistent with drift, not strong
censoring.

Hidden groups. Linked repeat clients (60,048 links) removed from each training side when linked to a test row
(13,224 / 10,642 / 7,743): SPLIT-9 met. Partial (histories under 6 products not linked); the builder measured the
residual effect as small. No copies with time_index; one-product count profiles repeat naturally (LEAK-18).

Finding 1 (P4, low; question raised by the column auditor): time_index as a model input.
Evidence (untuned LightGBM 300 trees, lr 0.05, 63 leaves, shipped splits, 418 features with vs 417 without):
  window 0 (newest): AUC 0.7369 with, 0.7373 without (-0.0004); mean prediction 0.0369 vs 0.0351, test rate 0.0328
  window 1:          AUC 0.7463 with, 0.7469 without (-0.0006); mean prediction 0.0385 vs 0.0340, test rate 0.0354
  window 2:          AUC 0.7481 with, 0.7469 without (+0.0012); mean prediction 0.0357 vs 0.0330, test rate 0.0380
  time_index takes 1.7-2.2% of the gain, yet adds nothing beyond draw noise (two draws differ by ~0.0016).
Every test value lies beyond the training range, so a tree reads it as "the newest training slice" and carries the
recent rate forward; with ROC AUC (rank per window) a constant shift cancels, hence the null effect. It is an
ordering key, not something the bank knows about the applicant besides the date, and it cannot generalise to new ids.
Rule: P4 / SPLIT-22 keep it as the time column; whether the time column is also an input has no house rule.
Mildest remedy: keep it as the time column but mark it not a feature (it costs nothing measurable and removes an
extrapolating input); keeping it is also defensible since the metric is invariant to the shift. Curator decides.

Finding 2 (note): builder's issue 2 (row_budget not recorded because of the custom _make_splits) is metadata only;
the split itself applies the 1M/500k budget correctly. Support option (a).

</details>

<details><summary>Domain practitioner</summary>

Domain practitioner report: alfa_bank_credit_history_default (folder alfa_bank_credit_history_default_1m)
Actor: a retail credit-risk modeller / underwriting decision at Alfa-Bank, scoring a loan application from the credit-bureau (BKI) report.

FIT: approximate (agree with the definition). The bureau report at application is a real input I always have and default on the issued loan is what I act on, but I would also have the application form and the bank's own data, the target has no stated horizon, and only issued loans are labelled.

1. Inputs at the moment of prediction (USE-1, LEAK-10)
- Have: every bureau field per product, as of the application date (organisers: history "up to the moment of the application"); the builder's check that the applied-for loan is not in its own history (23% newest-interval share) satisfies me. No leak from the future in the inputs, apart from the label-free interval cuts over all rows (LEAK-30, weak, kept; I agree).
- Missing that I would always have: application form (amount and term requested, product, income, age, region), the bank's internal history with the client (for existing clients, the strongest block), the bureau's own score. So a model here is a bureau-only sub-score, which is how banks actually build modules (a bureau scorecard combined with an application scorecard), so this is a realistic component, not the whole decision.
- Representation: counts of codes per field (baseline aggregation) drop recency and order (the newest products, the latest 25-month payment string). A real bureau scorecard leans on "worst delinquency in last 12 months", "number of inquiries / new products in last N months". The data supports such features (order recoverable from rn); keeping the organisers' baseline is defensible under CLEAN-19 but caps realism. I would add at least the latest product's codes as an expert; leave as is for the benchmark (builder issue 5: agree, keep).
- Anonymised random interval numbers: no monotone order in amounts; a practitioner loses monotone constraints and reason codes (regulatory explainability). Acceptable for a benchmark; it is the source's state (builder issue 4: confirm the Anonymized marker).

2. Target
- default = "client defaulted", no horizon (in practice usually 90+ DPD within 12 months on book). Proxy close enough; the immature newest labels concern is real but measured (release-end fall explained by applicants, LEAK-24 note: agree).
- Labels exist only for issued loans (selection bias / reject inference). Training and testing both on the accepted population is standard practice for behavioural benchmarks; note only.
- I want a probability (PD): for the cut-off by approval rate and for pricing / IFRS 9 provisioning.

3. Row and test (USE-2, SPLIT-11, SPLIT-9)
- One row = one application = one decision: yes.
- Test = next 500,000 applications after training, refit on all earlier: exactly how a scorecard is redeveloped and deployed (out-of-time validation). Good.
- Repeat-client filter (SPLIT-9): correct and necessary; the earlier application's flag set after the later application is a classic leakage a validator would flag. Gap 0 (builder issue 3): in practice an out-of-time sample is chosen so labels have matured; with no dates the 250k gap costs only 0.001-0.0015 AUC; I accept gap 0 and lean toward recording it as an exception like the sibling, since the reason is the missing horizon, not a measured absence of immaturity.

4. Would I use it? Yes as a bureau module challenger model (gradient boosting vs. logistic scorecard). Trust: out-of-time windows, repeat-client filter, stable 3.5% rate. Distrust: no reason codes on random codes, no horizon, the "fictitious" wording (builder issue 1: I read it as legal anonymisation wording; the measured internal structure, e.g. recency raising default 2.4% -> 5.0%, is what real bureau data shows).

5. Metric: YES. ROC AUC (Gini = 2*AUC-1) is the industry standard for selecting a credit scorecard on discriminatory power, and the source's own metric (MET-2). Per application is the unit I act on (MET-1). No cost matrix or single cut-off is fixed (cut-off is set later by approval-rate policy), so a threshold metric would be wrong (MET-6, MET-7). Imbalance (3.5%) is no reason for PR AUC (MET-9). Only gap: I also need calibrated PDs for pricing/provisioning (MET-8); log loss would score that, but AUC is how I choose the model, calibration is done after. Keep roc_auc.

Gaps ranked by how much they change the task:
 1. Bureau-only inputs: no application form or internal bank data (a module, not the full decision).
 2. Baseline count features lose recency/order of the history (the core of bureau scoring).
 3. No default horizon, newest labels possibly immature (gap 0).
 4. Accepted-only population (no reject inference).
 5. Random interval codes: no monotonicity, no explainability.
What an expert would change: add recency features (latest product, last-12-month delinquency); define a fixed horizon; out-of-time gap; combine with application data. None are possible from the release except recency features.

Builder issues weighed: 1 keep (fictitious = anonymised); 2 no domain view, (a) fine; 3 gap 0, record as exception; 4 confirm Anonymized; 5 keep baseline; 6, 7 notes.

Sources: dataset.py and README.md of the folder; builder_report.md; https://ods.ai/competitions/dl-fintech-bki (as quoted in the definition); https://github.com/SmirnovValeriy/dl-fintech-bki (baseline); general credit-scoring practice (Gini/AUC for scorecard selection, out-of-time validation, 90+ DPD 12-month default definition, Basel/IFRS 9 PD calibration). No web pages fetched in this review beyond the definition's citations.

</details>

<details><summary>Blind review</summary>

BLIND REVIEW: alfa_bank_credit_history_default
Verdict: include with changes. The data is real and useful, but the "temporal" split rests on an id whose time ordering no source documents. The features are a fixed hand-made aggregation, and the row count does not match the source.

TASK
Alfa-Bank / ODS competition (dl-fintech-bki). Predict whether a loan applicant will default, using only their credit-bureau history. The bank's credit desk would make this prediction when the application arrives, to approve or price the loan. This is a real use. The competition metric is ROC AUC.
Prepared table: 200k-row sample of 2,503,777 rows, 419 columns. There is 1 int64 time_index, 1 category target (Yes = 3.58%), and 417 uint8 count features. Each feature counts how many of the applicant's credit products fall in each bin of an original encoded field (pre_*, enc_*, is_zero_*, flags), plus n_products (1-54, median 7). Check: summed over each row, the 416 bin counts equal exactly 58 x n_products for every row. So the table is a "bag of bins" aggregation of the sequence data.

CONCERNS (most serious first)
1. The temporal split is not supported by the sources. time_index ranges 1..2,999,982, with one unique value per row, so it is the source's application id. The HF card (mllab/alfa_bki) calls it the "application ID" and does not say whether ids are chronological. The ODS page says the competition split is temporal ("train ... M months, test ... following K months"). That describes the hidden competition test set, not id order inside train. In the sample, the default rate by id decile rises and then falls (0.030, 0.035, 0.040, 0.041, 0.039, ..., 0.035, 0.030), and time_index alone has AUC 0.495. Nothing shows it is time. Change: either find documentation that ids are chronological, or call it a random / iid split and drop the "temporal" claim. Either way, keep time_index out of the features: it is an id.
2. The row count does not match the source. The source train set has 3,000,000 applicants, but the task says 2,503,777, and ids reach 2,999,982. About 500k applicants were dropped, and I could not find why. If the drop was by target or by history length, it biases the task. Change: document the filter.
3. The features are a fixed, lossy aggregation. Order and recency of products are gone (no per-product sequence, no "last product" features). The source invites sequence modelling. The table is still a legitimate tabular task, but the encoding choice decides how well models can do. The counts are also unnormalised, so they scale with n_products. Change: say in the description that this is an aggregation, and consider adding per-client means or the last product's values.
4. The classes are imbalanced (3.6% positive). That is fine with AUC. Scale is fine: 2.5M rows, roughly 90k positives.
5. Duplicates: 447 of 200k sampled rows (0.2%) have identical features. This is expected for applicants with 1-2 products and is not a leakage concern.

SIGNAL / DIFFICULTY
LightGBM (400 trees), trained on the first 80% of the sample by id and tested on the last 20%: AUC 0.714. This is not trivial, and top competition scores were about 0.78-0.79 on sequence models, so there is room to improve. Top features: is_zero_loans530, pre_loans_credit_cost_rate, pre_util, pre_till_pclose. None of them looks like a target proxy.

LEAKAGE
All features describe the bureau history before the application, according to the source. I found no target proxy. I could not verify how the source measures or binarises each bureau field.

COULD NOT CHECK
- The ODS Data tab, which needs a login, so the real meaning of id or whether there is a timestamp.
- The full 2.5M rows; I looked only at the sample.
- Why 500k rows are missing.
- The exact binning that produced the __k columns.

</details>

<details><summary>Task gamer</summary>

Task gamer report: alfa_bank_credit_history_default (roc_auc; 3 temporal windows of 500k test rows each)

Verdict: I found no exploit that beats the honest baseline by more than the noise (about 0.0015 AUC).

Setup: untuned LightGBM (400 trees, lr 0.05, 63 leaves), trained on a random 300k-row sample of each training set and scored on the full test window with score.py. 

Split   honest  +random  +time_index  +dupcount_all  +copylabel  recent300k  nonzero-count only
r0f0    0.7250  0.7252   0.7228       0.7260         0.7247      0.7296      0.522
r1f0    0.7345  0.7330   0.7313       0.7332         0.7343      0.7382      0.529
r2f0    0.7366  0.7357   0.7334       0.7361         0.7362      0.7375      0.532
Noise: adding a random column moves the score by -0.0015 to +0.0002.

Exploits ranked by gain: none clear the noise.
1. Count of identical feature vectors over train and test together (uses test-row statistics): -0.0013 to +0.0010. This is noise. Fix: none needed.
2. Mean training label of exact copies of a test row: copies cover only 0.6-1.0% of test rows; gain -0.0003 to -0.0002. Fix: none needed.
3. time_index (the application id, consecutive within each test window) as a feature: -0.0032 to -0.0022, which hurts. The default rate drifts with the id (3.1% to 4.1% to 3.2%), but a tree cannot extrapolate past the training ids. Fix: keep time_index out of the features, or say plainly that it is an index.

Row order: the label is uncorrelated with the next row's label (r = 0.001). The gaps between ids do not differ by label (mean 1.198 for both classes). ids below 1.5M are subsampled to two thirds; ids above 1.5M are kept whole.
Formats: all features are uint8 bin codes, so decimals and sentinels do not apply. The number of non-zero cells alone gives AUC 0.52-0.53, which is just the history length. That is signal, not an artefact.
Columns from after the prediction point: none seen. The features are binned bureau history known at application, and no single column comes close to the full model (not checked column by column).
Web: nothing public on leaks or magic features for the ODS.ai dl-fintech-bki competition. Looking rows up in the Hugging Face source (mllab/alfa_bki) works as with any public set; not ranked.

Flaw that hurts an honest model (mild): training on the most recent 300k training rows instead of a random 300k gives +0.0046 / +0.0037 / +0.0009, with the default rate drifting over time. An honest deployed model would do the same, so this is a modeling choice, not a task flaw. The likely cause is old rows dominating each training set of 1M rows. Fix (optional): build the training sets from the most recent rows.

Not checked: per-row aggregation from the raw product sequences (the kit ships only aggregates); tuned or full-data models; per-column AUC scans.
Sources: https://huggingface.co/datasets/mllab/alfa_bki ; https://app.alphaneural.io/datasets/mllab/alfa_bki

</details>

<details><summary>Precedent check</summary>

Precedent checker: alfa_bank_credit_history_default (folder alfa_bank_credit_history_default_1m), 2026-11-09
Read-only. Sources: splits.md (SPLIT-7/10/14/22 text and Cases), provenance.md and selection.md Cases, sibling
datasets/_dev/tabarena-v0pt2/alfa_battle_2_0_task_2 (dataset.py, README.md, record), california_house_prices_2020,
lt_vehicle_loan_default_prediction, records grepped for "fictitious/fictional".

VERDICT: consistent on time_index and on the anonymisation reading as far as precedent reaches; ONE real departure
in how gap 0 is labelled (application vs exception) - the domain practitioner is right; and an amendment is overdue.

1. time_index (the application id) as the time column and a feature -- CONSISTENT, with a nuance.
   - SPLIT-7 / SPLIT-22: an id in date order kept as the time column. Precedent: california_house_prices_2020
     ("a higher ID means a later sale ... we name the ID column time_index and use it as a time feature");
     SPLIT-22 cases seismic_bumps, california; bank_marketing (file date order). Same facts here (description.xlsx:
     later ids = later dates). Follows california.
   - Sibling alfa_battle_2_0_task_2 kept the reconstructed issue_month (0-23) as time column and feature and DROPPED
     app_id. Distinguishing fact: there a month could be rebuilt from the week codes, so app_id only re-dated the
     issue at finer grain; here no coarser time exists, so the id IS the time column. Not a departure.
   - Column auditor's worry: a fine-grained id is constant within the test window for trees (extrapolation), and the
     README says no duplicates exist only WITH time_index (LEAK-16..21 read without it). No rule or case makes the
     time column a non-feature; leave as a curator question only if the auditor shows a measured effect.

2. Gap 0 under SPLIT-10 -- DEPARTS in its label, not its outcome.
   - The definition calls gap 0 an application of SPLIT-10 as amended 2026-11-05. The amended text's no-gap
     conditions are: time step longer than the delay (ames, perth), newest period complete on a later read
     (melbourne), or a fixed outcome horizon with every label final (lt_vehicle_loan_default_prediction, 2026-11-05,
     the only "application" for a default task). None holds here: no label dates, no stated horizon, and the falling
     default rate at the release end is explained (applicants) but not measured away as selection.
   - The rule's own last sentence: "Where the gap a case needs breaks SPLIT-14's floor, the departure is an
     exception." A 250k gap leaves the oldest window 42% (< 50% floor). That is exactly the sibling's recorded
     reason: alfa_battle_2_0_task_2, exception 2026-10-21 (Lennart), gap 0 2026-10-26; also lending_club
     (2026-10-21). Same facts (bureau default, no label dates, no horizon, SPLIT-9 met by the repeat-client filter).
   - So: record it as an exception to SPLIT-10 serving SPLIT-14, like the sibling. Builder issue 3 should
     recommend that, not leave it either way.
   - Amendment due: SPLIT-10 exceptions serving SPLIT-14 already number four (alfa_battle_2_0_task_2, lending_club,
     spanish_homeowners_motor_insurance_2010_2014 2026-11-02 Andrej, wisconsin_local_government_property_insurance_fund
     2026-11-08 Lennart); this is the fifth. principles.md asks for an amendment at the third; none is proposed (the
     proposed amendment in the Cases table is the ames/perth one, a different reason).

3. "Fictitious" in rules 3.3 (PROV-3 / SEL-16) -- NO DIRECT PRECEDENT; reading it as anonymised is reasonable.
   - Closest cases: ibm_hr_analytics_... (No, AHDS: "fictional data set created by IBM data scientists") and
     water_quality_and_potability (first upload says "Synthetically generated"): there the creator states
     generation and nothing contradicts it. Here the organiser's own page says Alfa-Bank clients' data, carefully
     anonymised, and the PROV-3 tests pass (flags inside one code, rn order kept in 99.53% vs 42% shuffled, no
     row-counter). Retirements under PROV-3 (credit_card_customers, ecommerce_shipping, homeq...) all rest on failed
     tests; none here. Distinguishing fact: a conflicting first-party statement plus clean tests.
   - Still a Must and a first case of this kind: the curator decides, and the reading should be written into the
     record (and the sibling's rules checked for the same wording, which the builder did not do) so the next case
     follows it. Anonymized marker (issue 4): consistent with the sibling's record ("- Anonymized").

DRAFT ISSUE (for REVIEW.md, the gap label; the one departure without a stated reason)
Should gap 0 be recorded as an exception to SPLIT-10 serving SPLIT-14, as on alfa_battle_2_0_task_2, rather than as an application of the amended rule?
**Problem:**
- The definition calls gap 0 an application of SPLIT-10 (2026-11-05), but none of the amendment's no-gap conditions
  holds: no label dates, no fixed horizon, not every label known final.
- A 250k gap would leave the oldest window 42% (< SPLIT-14's floor), the rule's stated case for an exception.
- The sibling, same bank, same kind of default label, recorded the exception (2026-10-21, gap 0 2026-10-26).

| Option | Pro | Con |
|---|---|---|
| (a) Exception serving SPLIT-14, like the sibling (AI's guess at the fact: the floor, not a measurement, is why no gap) | like cases alike; matches the rule's text | fifth exception of this reason, so the amendment becomes due now |
| (b) Application of the amended rule | no new exception | no amendment condition met; departs from the sibling without a stated fact |
| (c) Amend SPLIT-10 now: "no gap where the needed gap breaks the floor and SPLIT-9 is met", cite the five cases | ends the exception run | a rule change, decided on purpose, beyond this dataset |

Recommendation: (a) for this dataset, and open (c) as a cross-dataset item.
[1]: SPLIT-10, SPLIT-14, SPLIT-9; principles.md "Exceptions and amendments", "Tensions".

</details>

<details><summary>Advocate</summary>

ADVOCATE opening brief: alfa_bank_credit_history_default (folder alfa_bank_credit_history_default_1m). Ship as defined.

1. No leak, no exploit (LEAK-*, CLEAN-*, Must). Column auditor: no leak in any of 418 columns. Task gamer: no attack beats
   the honest baseline by more than noise (0.0015 AUC); copies (0.6-1.0% of test rows) give nothing. The strongest
   failure modes were checked with numbers and none appears. Outranks every softer objection below: these rules rank first.

2. Real task, right metric (P2/SEL, PROV). Domain practitioner: a bank scoring a new application from the bureau report,
   a challenger to a logistic scorecard; "would use it". ROC AUC is the source's metric (claim auditor). "Fictitious"
   (builder issue 1, SEL-16/PROV-3 Must): the data shows real bureau structure (newest-product recency raises default
   2.4% -> 5.0%; flags inside the intervals they summarise); ODS calls it anonymised clients' data. Mildest remedy:
   curator reads it as anonymised, plus the Anonymized marker (builder issue 4), as for the sibling alfa_battle_2_0_task_2.

3. Temporal split is right (SPLIT-7/12/14/19/22). description.xlsx states ids follow the date; precedent
   california_house_prices_2020 (id as time). Three 500k windows = competition test size; pools 83/67/50%. Blind reviewer's
   "AUC 0.495, no trend" does not refute order: SPLIT-7 rests on the stated order, and a weak label trend is expected
   for a stable 3.5% rate. Remedy if doubted: one reviewer opens description.xlsx (claim auditor), not a re-split.

4. Hidden-group shortcut removed (SPLIT-9, Must). 60,048 repeat-client links (later default 89% after an earlier one)
   filtered from training sides (7.7k-13.2k rows per window); same handling as the sibling.

5. Gap 0 (SPLIT-10): concede the label, keep the outcome. A 250k gap costs only 0.0010-0.0015 AUC and would break
   SPLIT-14 (oldest window 42%). Record it as an exception serving SPLIT-14, like alfa_battle_2_0_task_2 (precedent,
   split auditor, domain). A wording change, no rebuild.

6. "~500k rows dropped" (blind 2) is the row budget, not a filter: source 3,000,000 rows; train sides sampled to 1M,
   tests 500k; frame 2,503,777 = union kept (split auditor, claim row 28: holds). Fix = metadata only (builder issue 2:
   library applies row_budget after custom _make_splits, or state it in the README). No selection by target.

7. time_index as an input: harmless, consistent. Measured -0.0004/-0.0006/+0.0012 (noise 0.0016); gamer -0.002/-0.003
   only when exploited deliberately. Precedent california_house_prices_2020 keeps id as time column and feature; no
   rule forbids it. Excluding it is a curator preference, not a defect. Baseline features (CLEAN-19): no published
   top solution, so the organisers' aggregation is the sourced choice; blind 3 is an extension, not a failure.

</details>

<details><summary>Critic</summary>

Critic, opening brief: alfa_bank_credit_history_default (folder alfa_bank_credit_history_default_1m), 2026-11-09
Position: ship only after the changes below. No point asks for exclusion; points 1-2 are Must-level and must be settled first.

1. "Fictitious" source data (validity, SEL-16 / PROV-3, Must). Rules 3.3 call the input "fictitious credit histories" of a "fictitious client". The ODS page says anonymised client data. The builder's PROV-3 tests pass (flags inside one code, rn order 99.53% vs 42% shuffled, recency 2.4% -> 5.0%), but no panel agent re-ran them (claim auditor: untested), and nobody checked whether the sibling's rules use the same words. This is the first case of its kind (precedent checker). Effect: if the data is generated, the task is not real. Remedy: the curator decides, and the reading ("fictitious" = legal wording for anonymised, backed by the PROV-3 results) goes into the record as a precedent. Check the sibling alfa_battle_2_0_task_2's rules for the same wording before deciding.
2. Gap 0 is labelled as an application of SPLIT-10, but none of the amended rule's no-gap conditions holds (SPLIT-10, Must, with SPLIT-14). There are no label dates and no horizon, so labels are not known to be final. A 250k gap costs 0.0010-0.0015 AUC and would push the oldest window to 42%, below the floor. Effect: newest labels may be immature, and the definition hides that this departs from the rule. Precedent, split auditor and domain practitioner all agree. Remedy: fix the definition so it records an exception serving SPLIT-14, as the sibling does (2026-10-21). Open the overdue SPLIT-10 amendment (fifth case) as a cross-dataset item.
3. time_index, the application id, is a model input (P4 / SPLIT-22, Should). Every test value lies outside the training range. Measured effect: gamer -0.0022 to -0.0032 AUC (beyond noise 0.0015); split auditor -0.0004/-0.0006/+0.0012, and the mean prediction shifts by 0.002-0.0045. It is an ordering key that cannot generalise to new ids, and it helps no honest model. Remedy: keep it as the time column but mark it not a feature. The README line "no copies with time_index" must then be restated without it (2.8k-4.8k test rows have train copies; harmless, LEAK-18).
4. The id-is-time claim rests on one quote nobody re-read (SPLIT-7, Must for the temporal regime). The claim auditor marked "id order = time" untested. The blind reviewer, without description.xlsx, saw no trend (time_index AUC 0.495) and doubted the temporal split. Remedy: a reviewer opens description.xlsx once and quotes it verbatim in the README.
5. Row budget missing from the metadata (Should, reproducibility). The custom _make_splits samples by hand, so the container records no splits.row_budget. The blind reviewer read the 2,503,777-row frame against the source's 3,000,000 as "500k rows dropped unexplained". It is in fact the budget sample of ids below 1.5M (gamer: two thirds kept). Remedy: builder option (a), the library change, or at least a README sentence explaining the frame size.
6. Features are the organisers' baseline counts only (quality, CLEAN-19, Should; not a reason to exclude). Order and recency are lost, and recency is the core of bureau scoring (domain). This caps realism: LightGBM reaches 0.73 against 0.78 private. Remedy: a note in the description saying this is a bag-of-codes aggregation, with no recency features.
7. Licence (EV-4, note). Rules 6.1.5 and 6.1.9 forbid passing the data on. The CC BY 4.0 copy's uploader is unknown. Remedy: a note in the README, and a citation to the organiser-hosted files, not the HF copy.

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

Run on all 3,000,000 applications and 26,162,717 products; the keys built as `client_keys` builds them, with and without `enc_loans_credit_type`. Models: LightGBM with the devil's advocate's parameters (300 trees, lr 0.05, 63 leaves), fit on the newest 1M eligible rows of each training side (the benchmark's sampler) and scored on the full window.

**Recommendation (judgment record)**

Verdict: **ship after changes.**
Validity: SEL-16/PROV-3 hold (anonymised real records, issue 1). LEAK-10 holds. LEAK-24 is triggered and fixed (newest
150,000 cut; the second round's evidence is stronger). SPLIT-9 is triggered and fixed, but the key misses real links:
repair it (below). SPLIT-10 holds with a gap of 720,000. The SPLIT-14 floor exception (48.3%) is reopened as a
weighing against a 670,000 gap.
Value: real, modest signal (ROC AUC 0.73-0.75). No exploit above noise.
Quality: CLEAN-21. Credit type was recoded twice. No mapping is published, so the counts stay with a note.
For the curator: one issue, the gap against the floor.

**Facts the sides disputed, settled by the experiment**

**(a) The client link across the credit-type recodes**

| Key | Min. products | Links | Linked apps | Shuffled-control links | P(later=1 \| earlier=1) | P(later=1 \| earlier=0) | Pairs across id 1.3M | Pairs across id 2.25M |
|---|---|---|---|---|---|---|---|---|
| with credit type (shipped) | 6 | 61,961 | 103,519 | 0 | 0.902 | 0.0190 | 14,132 | 15,726 |
| with credit type | 5 | 75,178 | 124,553 | 0 | 0.892 | 0.0204 | 18,295 | 19,297 |
| without credit type | 6 | 68,432 | 113,576 | 0 | 0.894 | 0.0200 | 17,415 | 17,621 |
| without credit type | 5 | 83,006 | 136,321 | 0 | 0.873 | 0.0215 | 22,373 | 21,670 |

The shuffled control permutes products within each position across applications. It finds no chance link at 5 or 6
products, with or without credit type.

The links gained by dropping credit type are mostly real:

| Min. products | Extra links | P(later=1 \| earlier=1) of the extra links (n earlier defaults) | Across 1.3M | Across 2.25M | Median id distance |
|---|---|---|---|---|---|
| 6 | 6,471 | 0.782 (78) | 3,283 | 1,895 | 794k |
| 5 | 7,828 | 0.640 (114) | 4,078 | 2,373 | 833k |

The base rate is 0.035. At this distance the record's own long-distance agreement is about 53%. More than half of the
extra links cross a recode. So the recode does cut real links, and the key misses them.

Per window, at gap 720,000: training rows removed, then test applications whose linked earlier application defaulted.

| Window (test ids) | with ct, 6 (shipped) | with ct, 5 | without ct, 6 | without ct, 5 |
|---|---|---|---|---|
| 2,600,000-2,849,999 | 3,577 / 19 | 4,577 / 33 | 4,222 / 20 | 5,407 / 45 |
| 2,350,000-2,599,999 | 2,527 / 21 | 3,240 / 36 | 3,036 / 24 | 3,883 / 45 |
| 2,100,000-2,349,999 | 2,184 / 9 | 2,850 / 21 | 2,763 / 10 | 3,561 / 27 |

Train shares, without ct at 5: 65.78 / 57.06 / 48.30%, against 65.84 / 57.10 / 48.34% shipped. ROC AUC with the key
without ct at 5 against with ct at 5 (seed 0): 0.7330 vs 0.7332, 0.7381 vs 0.7375, 0.7460 vs 0.7461. No measurable cost.

**Ruling:** this is a fact. It sits under a Must (SPLIT-9: "check that the filter removes the shortcut"), and the
remedy is free. Dropping credit type catches 12, 9 and 6 more test applications per window, on top of the agreed
threshold of 5, whose earlier default stays in training today. That is 45 / 45 / 27 instead of 33 / 36 / 21. It costs
at most 0.04 points of train share. It is a change, not an issue. The critic said he would concede the note alone if
the lost links were negligible. They are small in score but real in kind, and SPLIT-9 removes the shortcut whatever it
costs.

**(b) Gap 670,000 with no floor exception, against gap 720,000 with the exception**

Both columns use the key without credit type at 5 products, with the 150,000 cut.

| | Gap 720,000 (implemented) | Gap 670,000 |
|---|---|---|
| Months (0.7-0.85 per 100k ids) | 5.0-6.1 | 4.7-5.7 |
| Train shares, newest / mid / oldest | 65.78 / 57.06 / **48.30%** (exception) | 67.52 / 58.80 / **50.04%** (no exception) |
| Returners' earlier default rate in the last 50k ids before the gap (key ct/5; no-ct/5) | 0.43% / 0.37% (720-770k) | 0.52% / 0.51% (670-720k) |
| Same rate as a share of the rate at < 150k (4.69%) | ~9% | ~11% |
| Estimated share of the training defaults (newest 1M) not yet shown at the window's start | ~3.0% | ~3.5% |
| ROC AUC, newest window (seeds 0, 1) | 0.7332, 0.7322 | 0.7339, 0.7321 |
| ROC AUC, mid window | 0.7375, 0.7381 | 0.7379, 0.7377 |
| ROC AUC, oldest window | 0.7461, 0.7452 | 0.7460, 0.7454 |

Delay curve (consecutive linked pairs, key with ct at 5; earlier default rate by id distance): 4.69% (<150k), 3.36%,
1.98%, 1.30% (450-570k), 0.71% (570-620k), 0.56% (620-670k), 0.52% (670-720k), 0.43% (720-770k), 0.32% (770-870k),
0.15% (870k-1M), 0.13% (1-1.3M). The curve falls smoothly through both gaps. Neither 670k nor 720k is an edge, and at
720k about 9% of defaults have still not shown. The "share not yet shown" row is an estimate: it weights the curve by
the sampled training rows and assumes the returners' curve holds for all loans.

**Ruling:** the score cannot separate the two gaps (differences of -0.0001 to +0.0007, seed noise up to 0.0010). The
delay evidence separates them only by degree: about 0.5 points more training defaults unshown at 670k. This is a
weighing of SPLIT-10's gap (Must, "the gap stays") against SPLIT-14's floor (Must, with the curator's exception).
It goes to the curator as the issue below.

**Per past decision**

| # | Decision | Ruling | One line |
|---|---|---|---|
| H | 250k windows, gap 720k | **stands** for the window; the gap value is **reopened** with 8's floor (issue below) | gap cost reproduced at 0.0054-0.0069 (devil's advocate) |
| 1 | "fictitious" = anonymised, keep | **stands** | 61,961 links reproduced, 0 in shuffled controls; label agreement 0.90 / 0.019 |
| 2/6 | `time_index` orders, no input | **stands** | +0.0003 / -0.0007 / -0.0007 with it (devil's advocate); task gamer the same |
| 3 | moot after H | **stands** | — |
| 4 | moot (superseded by 8) | **stands** | 48.3% reproduced |
| 5 | newest-1M sampler | **stands** | newest over random 1M +0.0013 to +0.0024 |
| 7 | interval codes kept with the note | **stands** | 18 of 20 limit codes at 1.0-1.5M products, reproduced |
| 8 | cut newest 150k | **stands**, stronger | observed/predicted 0.83-0.93 in the dropped blocks against 0.87-1.02 kept; the 25k rate falls steadily |
| 8 | floor exception 48.3% | **reopen** (weighing) | a 670k gap keeps 50.04%; this option was never offered |
| 9 | protocol line for a later application | **stands** | text only; P(later=1 \| earlier=1) 0.91 |
| — | SPLIT-9 key (credit type in `STATIC_FIELDS`, at least 6 products) | **falls** in part | the threshold's reason is refuted (0 chance links), and the recodes cut real links (table a) |

Reflection on the key: evidence was missing. `dataset check` flagged the recode as `splits_feature_rare_rate_shift`,
and nobody read it. The record's own shuffled control already contradicted the "chance" reason. Reflection on 8's floor:
the options table held the gap fixed, although the gap was converted from months with ±10% uncertainty. Nobody asked
which gap would just keep the floor.

**Changes now, no decision needed**

1. `LINK_MIN_PRODUCTS = 5` (agreed by both sides; SPLIT-9 Must).
2. Take `enc_loans_credit_type` out of `STATIC_FIELDS`; adjust the packing bits and the docstring (SPLIT-9 Must,
   settled in (a)). The training rows removed per window become 5,407 / 3,883 / 3,561. Re-run `dataset check`, the
   split numbers in the notes, and the record's repeat-client figures. Note for the main session: this changes the
   training rows (+830 to +1,377 removed per window against shipped), so it wants a CC line.
3. Keep the repeat-client exclusion, with the reworded reason (SPLIT-9; text fixes).
4. Splits comment: the SPLIT-15 sentence (Should; text fixes).
5. `curation_comments`: the two credit-type recodes on the feature side, plus the smaller shifts (CLEAN-21 Should,
   note; text fixes).

**Issue for the curator**

**Keep the gap of 720,000 applications and the floor exception (48.3%), or shorten the gap to 670,000 so that every
window trains on half the data?**

* Problem: the oldest window trains on 48.3% under the curator's floor exception (issue 8, 2026-12-04). A gap of
  670,000 keeps all three windows at 50.0% or more. Issue 8's options table never offered it, because the gap was held
  fixed.
* Reopens: issue 8, the floor exception (Andrej, 2026-12-04), and the horizon's gap value (C, 2026-12-03).
* Numbers: table (b). Recorded: gap 720k ≈ 6 months; shares 65.8 / 57.1 / 48.3%. Second round: 670k keeps 67.5 / 58.8 /
  50.0%. ROC AUC is the same within seed noise. Unshown training defaults are about 3.5% at 670k against 3.0% at 720k.
* Best for 720k (advocate; SPLIT-10 Must, split_tree "a gap the label's delay needs is never excepted"): a gap sized
  to fit the floor is sized by the floor, not by the delay. The 670-720k band still shows 0.52% earlier defaults. The
  floor exception is the rule's written path, and it has precedents at the same level (pricing_game_2016_french_fleet
  48.7%, nhamcs_ed_death_after_triage 49.996%).
* Best for 670k (critic; SPLIT-14 Must, exception last): 720k is a rounding of "about 6 months", not a measured edge.
  The delay curve falls smoothly through both, and 720k still leaves about 9% of defaults unshown. On this evidence
  both gaps are equally "the delay", and the one that needs no exception is the rule's first step. No precedent had
  this option (precedent checker).
* Options:

  | | Option | Train shares | Pro | Con |
  |---|---|---|---|---|
  | A | Gap 720,000, floor exception (implemented) | 65.8 / 57.1 / 48.3% | the gap is set by the delay alone; precedents at 48.7% and 49.996% | an exception the data could avoid at no measurable cost |
  | B | Gap 670,000, no exception | 67.5 / 58.8 / 50.0% | no exception; same score | about 0.5 points more unshown training defaults; the gap is chosen with the floor in view |

* Recommendation: **A**, narrowly. SPLIT-10 orders the gap before the floor ("the gap stays"), and B buys back only
  1.7 points of train share. The splits comment should name 670,000 and why it was declined. B is defensible: the
  evidence cannot place the delay's edge between the two gaps.
* What would settle it: a stated performance window for `flag` (none is published).

**Task gamer's exploits, mapped**

| Exploit | Rule | Known? | Measured against the note |
|---|---|---|---|
| copies of the feature vector, and their order and label (1-3) | LEAK duplicates / cross-split copies | known (duplicate note: 0.7-0.8% copies across) | ≤ +0.0017, within noise; as recorded |
| `time_index` as a feature (5) | L-ORDER rule (a rebuilt order is no input), issues 2/6 | known | +0.0005 / -0.0004 / -0.0007; as recorded |
| neighbouring-id label means, id gaps, rank (4, 6, 7) | L-ORDER rule | known (no labelled neighbours in test) | ≤ 0 |
| covariate-shift weights (8) | none (a modelling choice) | — | hurts (-0.026 to -0.029) |
| not tested: a later application of the same client | SPLIT-9 / issue 9 protocol line | known | the line covers it |

Nothing new. No measured size differs from the notes.

**Blind reviewer and domain practitioner**

* The blind reviewer's points do not hold (agreed by both sides). `test_target` holds ids only. The missing ids are
  the 150k cut and the gap block. The licence is a note (EV-4).
* Domain practitioner gap 3 (the exclusion reason against the gap reason): a text fix. The exclusion stays.

**Agreed facts**

* The cut of the newest 150k reproduces (2.79%; observed/predicted 0.83-0.93).
* The 61,961 links reproduce. "Fictitious" reads as anonymised.
* `time_index`, the sampler and the interval codes reproduce as recorded.
* Code 7 starts at application 1,306,006, and code 6 from about 2.2M. They relabel old products. The feature cost is
  -0.0011 to +0.0004.
* At 5 products the links are as reliable as at 6.
* The gap costs 0.0054-0.0069 against no gap.

**Consistency with precedent**

* The cut follows LEAK-24, as the precedent checker found.
* The key follows the SPLIT-9 cases (alfa_battle_2_0_task_2, lending_club `borrower_key`). Neither of those had a
  recode inside its range, so dropping a recoded field from a link key is new and not a departure.
* Floor exception at 48.3% (A): in line with 48.7% and 49.996%. B would be the first case where the gap was set
  against the floor.
* Cross item, not this record's issue: gap plus floor exception here, against gap 0 plus a SPLIT-10 exception on
  alfa_battle_2_0_task_2 and lending_club. The precedent checker recommends reopening those in their own reviews.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

All on the full 3,000,000 applications / 26,162,717 products. Models: LightGBM 300 trees, lr 0.05, 63 leaves, colsample 0.5, subsample 0.8, trained on the newest 1M eligible rows of each declared train side (as the benchmark's sampler does), scored on the full 250,000-row window; two seeds differ by at most 0.0001.

**Verdict**

Ship as decided; every decision stands (one is weakened). One problem nobody found: `enc_loans_credit_type` is recoded
partway through the id range. One gap is smaller: the repeat-client link threshold misses real links.

**Part 1: what nobody found**

**O1. `enc_loans_credit_type` is recoded inside the training range (confirmed; Should, recording change)**

* What I found: code 1 carries 8.6-9.3% of all products in ids 0-749,999. That falls to 6.6, 3.5, 1.9 and 0.7% over
  ids 750,000-1,749,999, then stays at about 0.5%. Code 7 appears from id 1,250,000 (0 → 2.3%). Code 6 appears only from
  id 2,250,000 (0.28-0.68%), so it is 0 in every training side and non-zero in the test windows.
* Why it is recoding and not a change in the product mix: the share of *all* products in a history falls as fast as the
  share of the *newest* product (9.1 → 0.72% against 5.6 → 0.57%). If only new loans had stopped being type 1, the old
  type-1 products would stay in clients' histories for years and the all-products share would lag behind. Instead, old
  products change type in later reports.
* Effect on the task:
  * the 8 `enc_loans_credit_type__*` counts mean something different in the old training rows than in the test windows.
    The oldest window's newest-1M sample (ids about 380k-1.38M) lies mostly before or during the change.
  * credit type is one of the 7 `STATIC_FIELDS` that link a client's applications, so pairs that span the recoding
    cannot link. The SPLIT-9 filter is weaker for the oldest window. I did not measure by how much (a question).
* Why it was missed: `dataset check` reported it as an info (`splits_feature_rare_rate_shift`), and that check's own
  advice says to find the date and raise it. Neither the review nor the first panel read it.
* Options:
  * (a) keep it, with a "change of recording" note in the curation comments giving the id range. Costs nothing.
    **Recommended.**
  * (b) merge or drop the credit-type counts. The mapping between codes is unknown.
  * (c) start the data at id 1,750,000. That breaks the windows.

**O2. The link threshold of 6 products misses real repeat clients (confirmed; SPLIT-9 Must, effect negligible)**

The code says histories shorter than 6 products "match by chance too often". The data say otherwise:

| Min. products | Linked apps | P(later default given earlier default) | Test apps per window whose linked earlier app defaulted (newest / mid / oldest) |
|---|---|---|---|
| 6 | 103,519 | 0.902 | 19 / 21 / 9 |
| 5 | 124,553 | 0.892 | 33 / 36 / 21 |
| 4 | 149,201 | 0.824 | 64 / 62 / 47 |

At 5 products the links are as reliable as at 6, and at 4 almost as reliable (base rate 0.035). About 12-45 more test
applications per window keep a defaulted linked application in training. That is under 0.02% of each window, so the
score barely moves.

* Option: set `LINK_MIN_PRODUCTS` to 5 (or 4). This removes about 1,000-2,300 more training rows per window.
* Why it was missed: the record's own shuffled control (124,138 pairs at 3+ products against 369 by chance) already
  contradicted the "chance" reason, but no one stepped the threshold.

**Looked at and found sound**

* LEAK-10 (the history is pulled at application, not at extraction): the reports of linked clients differ in the
  fields that move over time, so each report was collected at its own application.
* Licence: the rules forbid passing the data on. Under EV-4 that is a note, never a verdict reason.
* Number of windows: SPLIT-33 asks for 3 at this size. Met.
* The interval evenness behind the issue 7 note: reproduced (18 of 20 `pre_loans_credit_limit` codes hold 1.0-1.5M
  products).

**Part 2: the decisions on trial**

| # | Decision (Andrej) | Case against | My test | Recorded | Mine | Verdict |
|---|---|---|---|---|---|---|
| 8 | Cut ids ≥2.85M; floor exception 48.3% | applicants changed, not immature labels; the cut costs the floor | observed/predicted default rate per 50k block (model trained on ids <1.88M); 25k block rates | the model "predicts most of the fall", within the dip at 2.62-2.74M | dropped blocks 0.93/0.84/0.83 against 0.87-1.02 for every kept block; the 25k rate falls steadily (3.34 → 2.44%), as immature labels would | **stands, stronger.** The floor part is **weakened**: an unlisted gap of 670,000 instead of 720,000 keeps every window at ≥50% (67.6/58.9/50.1%). 670k is about 4.7-5.7 months against 5.0-6.1 for 720k, inside the estimate's own uncertainty. SPLIT-10 says "the gap stays", so this is the curator's weighing |
| 1 | "fictitious" = anonymised; keep | the rules' wording | linked pairs and label agreement reproduced | 61,961 pairs; 89% / 2.0% | 61,961 pairs, 103,519 apps; 0.90 / 0.019 | stands |
| 7 | keep the interval codes with a note | test pool in the cut | evenness reproduced; no split can avoid it | 18 of 20 | 18 of 20 | stands (untestable beyond this) |
| 4 | moot (C) | superseded by 8 | shares recomputed | 48.3% | 48.3% (no cut: 50.9%) | stands as superseded; see 8 |
| H | 250k windows, gap 720k | the gap costs AUC | newest-1M models with and without the gap | 0.002-0.007 | 0.0054 / 0.0069 / 0.0066 | stands (cost real, at the upper end) |
| 2/6 | `time_index` is no input | the bank holds the id | with `time_index` against without | -0.003 to +0.001 | +0.0003 / -0.0007 / -0.0007 (seed noise 0.0001) | stands |
| 5 | sampler takes the newest 1M rows | random rows instead | newest 1M against random 1M | +0.0009 to +0.0046 (300k) | +0.0024 / +0.0024 / +0.0013 | stands |
| 9 | protocol line for a client's later application | not needed | label agreement in linked pairs | 0.96 | P(later=1 given earlier=1) 0.91; P(earlier=1 given later=1) 0.51 | stands (text only; the flag behaves close to a client-level flag) |
| 3 | moot after H | — | — | — | — | stands |

Choices no issue argued:

* Rows, target, metric and the SPLIT-9 key: sound, apart from O1 and O2.
* Splits comment: it walks back from the newest windows without the reason SPLIT-15 asks for. The reason is simple
  (no calendar, so no seasons to choose from) and could be added in one line.

**Reflection on 8 (the floor):** the options table gave only window size and cut. The gap was treated as fixed, though
it was converted from months with ±10% uncertainty. Nobody asked what gap would just keep the floor.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Position**

Ship after two small changes. Every past decision holds on the second round's data. One new fact (credit type
recoded) is real and wants a note. One stated reason (the link threshold) is wrong and its constant should move.
Neither changes the task, the split or the verdict.

**Opening brief (strongest first)**

**1. The cut of the newest 150,000 stands, and stands stronger than recorded (issue 8; LEAK-24 Must)**

* Evidence: devil's advocate, model trained on ids < 1.88M, observed/predicted default rate per 50k block: the dropped
  blocks sit at 0.93 / 0.84 / 0.83, against 0.87-1.02 for every kept block; the 25k-block rate falls steadily
  (3.34 → 2.44%), the shape of labels still maturing, not of a new applicant pool. Leak probe after the cut: no period
  out of band (z -1.2; pooled z -2.8, split auditor). Claim 19 (2.79%, 2.61/2.97 against 2.99-4.15%) reproduced
  exactly (claim auditor).
* Rule: LEAK-24 (Must) cuts a right-censored newest period; precedent checker: consistent ("cut before the first
  period out of band").
* Against the objection "applicants changed, not immature labels": the record called it undecidable and took the safe
  side; the second round now has the test that tips it toward immature labels. The decision was right on weaker
  evidence and is right on stronger.

**2. The gap of 720,000 and 250,000-row windows stand; the 48.3% floor exception is the rule's own path (H, 8; SPLIT-10 Must over SPLIT-14's exception)**

* Evidence: the cost of the gap is real and inside the recorded band (devil's advocate 0.0054 / 0.0069 / 0.0066 against
  recorded 0.002-0.007). Its size rests on data: the earlier loan's default rate of returning clients is 1.63% at 3-5
  months, 0.54% at 6-8, 0.10% at 9-12 (record H). The domain practitioner calls the gap data-backed and, if anything,
  short of a bank's 12-month convention.
* Rule: SPLIT-10 (Must) "the gap is the target's delay ... whatever a measurement shows"; split_tree, Who answers 1:
  "A gap the label's delay needs is never excepted; where it breaks the floor, later or fewer windows come first."
  SPLIT-14 (Must) allows the curator's exception down to 30%; 48.3% is 1.7 points under. Precedents at the same level:
  pricing_game_2016_french_fleet 48.7%, nhamcs_ed_death_after_triage 49.996% and 39.5% (precedent checker).
* The devil's advocate's 670,000 gap (shares 67.6 / 58.9 / 50.1%): I concede the options table never showed it, so the
  curator did not see that a 7% shorter gap clears the floor. But 670,000 is 4.7-5.7 months, which reaches back into
  the 3-5-month band where returning clients' earlier defaults still show at 1.63%; 720,000 (5.0-6.1 months) is already
  the lower edge of the 6-8-month band. Shortening a Must-sized gap to meet a floor that has a written exception
  inverts the order split_tree gives (gap first, floor excepted). Mildest remedy: keep 720,000 and the exception; show
  670,000 as an option row so the curator weighs it knowingly.
* The precedent checker's cross item (alfa_battle_2_0_task_2 and lending_club ship gap 0): this record follows the
  current SPLIT-10; the October siblings predate it. That is a question for their reviews (option a of the cross item),
  not a reason to loosen this one.

**3. Keeping the data as anonymised real records stands (issue 1; SEL-16 / PROV-3)**

* Evidence: devil's advocate reproduced 61,961 linked pairs (103,519 applications) against 0 in shuffled controls and
  label agreement 0.90 / 0.019; claim auditor confirmed the organiser's quote "Все публикуемые данные тщательно
  анонимизированы". The isolated blind reviewer and task gamer, who never saw the word "fictitious", both treat the
  data as a real credit-scoring table (drift, client copies, 0.73-0.75 AUC).
* Precedent checker: distinguished, not drift: bank_customer_churn, food_delivery_time and tour_travels_churn were
  untraced uploads with generator evidence; this is a bank-run competition whose reports stay consistent across a
  client's applications, ages and months. A measurement on the data outranks a page's wording (EV-2).

**4. `time_index` as order only, the newest-1M sampler, the interval codes and the protocol line all reproduce (issues 2/6, 5, 7, 9)**

* Evidence (devil's advocate, full 3M, newest-1M train, seed noise 0.0001):
  * `time_index` as input: +0.0003 / -0.0007 / -0.0007 (recorded -0.003..+0.001); task gamer +0.0005 / -0.0004 / -0.0007.
  * newest 1M over random 1M: +0.0024 / +0.0024 / +0.0013 (recorded +0.0009..+0.0046).
  * interval evenness: 18 of 20 `pre_loans_credit_limit` codes at 1.0-1.5M products, as recorded.
  * protocol line: P(later=1 | earlier=1) 0.91 (recorded 0.96 on a different reading; the line is text only).
* Task gamer: ten attacks, none above noise (copies of the full vector at most +0.0017; neighbouring-id label means
  hurt, -0.0032). The isolated split auditor walks the tree to the leaf the definition names (L-ORDER.exception).
* Rules: the L-ORDER rule "a rebuilt order orders the split and is no input"; LEAK-10 history at the application
  (devil's advocate: linked reports differ in time-moving fields, so each was pulled at its own application).

**5. The credit-type recoding is real; the mildest remedy is a note, not a change of features (new; CLEAN-21 Should, P7)**

* I concede the fact, found independently by three reports: code 7 from id 1,306,006 and code 6 from about 2.2M, on
  products of every age while code 1 falls 9% → 0.5% (devil's advocate, column and split auditors). It was missed
  although `splits_feature_rare_rate_shift` asked for it to be dated and named.
* Why it does not reopen the task: the measured cost of dropping all 31 flagged columns, type 7 included, is -0.0011 to
  +0.0004 ROC AUC (split auditor, below the record's draw-to-draw spread 0.0016. A refit at the bank faces
  the same reclassification (domain practitioner: "realistic, no change").
* Rule: CLEAN-21 (Should) puts a column on one scale "with the conversion the source or the measuring body publishes".
  None is published: merging 7 into 1 would be our own coding, and code 6's source is unknown. Principles step 3: a
  quality problem without a cheap, safe fix is kept with a note. Remedy: option A of the split auditor (name both
  changes with their ids and the measured cost in `curation_comments`).
* What I cannot defend without a number: code 6 was not measured separately (2-6.6% of the two newer windows' test
  applications), and the effect of `enc_loans_credit_type` in `STATIC_FIELDS` on the repeat-client link across the
  recode. Both are tests for the mediator, not grounds to change anything yet.

**6. The link threshold: concede the reason, move the constant (SPLIT-9 Must)**

* Fact (devil's advocate): at 5 products the links are as reliable as at 6 (P(later default | earlier default) 0.892 vs
  0.902; base rate 0.035); 12-24 more test applications per window keep a defaulted linked application in training.
  The code's reason ("shorter ones match by chance too often") is contradicted by the record's own shuffled control
  (124,138 pairs at 3+ products against 369 by chance).
* SPLIT-9 is a Must and says the shortcut "is measured and removed, whatever it costs SPLIT-14's floor"; at 5 it costs
  about 1,000-2,300 training rows per window (0.1% of a train side, a few hundredths of a point of share). I do not
  defend 6. Set `LINK_MIN_PRODUCTS = 5`, fix the comment, re-run the split counts. Score effect under 0.02% of a window,
  so no decision downstream moves. Whether 4 (0.824) is worth it is a weighing the curator can take.

**7. The blind reviewer's and the domain practitioner's changes are answered by facts or are text**

* Blind reviewer 1 (12.4% missing in two blocks): deliberate. Ids 2.85M+ are issue 8's cut; ids 1.88-2.1M are the last
  gap, used by no window (claim auditor: 2,630,000 ids in windows vs 2,628,867 rows, the difference the client
  filter).
* Blind reviewer 2 (unused test set): test_target.csv holds ids 3.0-3.5M with no `flag` (column auditor, HF copy
  checked). Nothing to add.
* Blind reviewer 6 (licence): EV-4, a licence is never a verdict reason; noted in the record.
* Domain practitioner 3 (the exclusion's reason "flags most likely not known" contradicts the gap's reason): wording.
  Dropping the exclusion would lean on the gap alone while the horizon is unstated; SPLIT-9's measured shortcut
  (+0.0024..+0.0102 on linked test applications) is removed at 0.1-0.2% of training rows. Reword as caution about the
  unstated horizon (their option A).
* Text fixes, no decision: the splits comment's one-line SPLIT-15 reason (no calendar, no seasons to choose from);
  duplicate counts are over 3M, not the shipped 2.85M (51,804 / 16,423 / 12,408); participants 449 on the page today,
  not 447; the code comment of `LINK_MIN_PRODUCTS`.

**Judgment record**

Verdict: ship after changes.
Validity: SEL-16/PROV-3 hold (anonymised real records, issue 1); USE-1 holds (approximate fit); LEAK-24 triggered, fixed
(newest 150k cut, issue 8); LEAK-10 holds; SPLIT-9 triggered, fixed, threshold to move from 6 to 5; SPLIT-10 holds
(gap 720k); SPLIT-14 exception at 48.3% (curator's, recorded).
Value: real modest signal (0.73-0.75), no exploit above noise.
Quality: CLEAN-21, credit-type recoding kept with a note (no published mapping).
For the curator: whether to take the 670,000 gap to clear the floor (a weighing: SPLIT-10's delay against SPLIT-14's
floor; I recommend keeping 720,000).

**Rebuttal to the critic (one round)**

No new experiments: the facts the two briefs dispute are the measurements the critic already names for the mediator.

| Critic's point | Reply | Evidence and rule |
|---|---|---|
| 1. Credit type recoded, and the SPLIT-9 link reads it | **Concede the link side as a Must to measure; dispute that anything is shown broken yet.** The recode can break prefixes across id 1.3M and 2.25M, and SPLIT-9 asks that the filter is checked, so the mediator's experiment (`client_keys` with and without `enc_loans_credit_type`, at 6 and 5 products, shuffled control included) is warranted. What is measured so far is a link rate per 1,000 earlier applications (6.3-7.4 against 8.3-8.4 / 11.1-11.7) that population change also moves (the critic says so), and the whole shortcut is small: 9-21 test applications per window with a defaulted linked earlier one. Removing the field from `STATIC_FIELDS` also loosens the key, so the shuffled-control chance links must be re-counted before it ships. The feature side stays a note: no published mapping (CLEAN-21 Should; principles step 3), measured cost -0.0011..+0.0004. On code 6 I concede the "newest items recorded like the newest training rows" premise fails (training ends 370,000 ids before it). That makes the note more needed. It does not give a remedy, because code 6's source type is unknown. | SPLIT-9 Must; CLEAN-21 Should; column auditor 1, split auditor finding 1 |
| 2. Gap 670k keeps the floor; the floor exception is weakened | **Dispute the recommendation; concede that it is a weighing for the curator (reopen, not falls).** I accept that 670k and 720k are both inside the conversion's ±10%. I still dispute the order. SPLIT-10's first steps when the floor breaks are "later or fewer windows", and split_tree (Who answers 1) says a gap the delay needs "is never excepted". A gap shortened until the floor fits has been sized by the floor, not by the delay. On the recorded curve, 670k (4.7-5.7 months) reaches back toward the 3-5-month bin (1.63%) more than 720k (5.0-6.1) does. The critic's "median 5 months for both" is a median of id-distance pairs, not of the default delay. The floor misses by 1.7 points, in line with the precedents at 48.7% and 49.996%. SPLIT-14 provides the curator's exception for exactly this, and the curator signed it (2026-12-04). Shortening the gap costs a Must-sized horizon to save a written exception. Either choice is defensible. I keep 720k as the recommendation, with 670k shown as the alternative and the reason it was declined written in the splits comment (the critic's second option). | SPLIT-10 Must (gap stays), SPLIT-14 Must with curator exception; record H delay table |
| 3. Threshold of 6 rests on a refuted reason | **Concede** (as in my point 6). Set 5 and re-measure in the same job as point 1. | SPLIT-9 Must |
| 4. The exclusion's reason contradicts the gap's | **Concede the text; agree that the exclusion stands.** The critic's reason is the better one (a granted later loan shows the earlier default had not shown; P(earlier=1 given later=1) 0.47-0.51). Replace the wording; dropping the exclusion would be wrong. | SPLIT-9 Must; USE-10 not engaged, since the outcome was not known |
| 5. No SPLIT-15 reason for the walk back | **Concede**: one sentence (no calendar, no seasons; gap plus floor leave no room). | SPLIT-15 Should |
| 6. Blind reviewer's source points do not hold | **Agree** (my point 7). | EV-4 for the licence |
| 7. Text fixes | **Agree**, including the sentence on the smaller level shifts next to the recode note. | — |

Net after the rebuttal: decisions 1, 2/6, 3, 4, 5, 7, 9 and the cut of 8 stand. H/8's gap against the floor is a reopen (a weighing; I recommend 720k plus the exception). The SPLIT-9 key needs the mediator's one link experiment, then threshold 5 and possibly credit type out of `STATIC_FIELDS`. The rest is a note and text. Verdict unchanged: ship after changes.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Verdict**

Ship after changes. The task is real and the split is the right kind; no point calls for exclusion. Two Must problems
sit in the split's repeat-client filter (points 1 and 3). One past decision is weakened: the floor exception of issue 8,
because a gap the evidence cannot tell apart from 720,000 keeps the floor (point 2). The rest are a note and text.

**Opening brief (most fundamental first)**

**1. `enc_loans_credit_type` is recoded twice, and the client link that SPLIT-9 rests on reads it (Must: SPLIT-9; note: splits.md feature-recording guidance, CLEAN-21 Should)**

* Problem. The bureau, or the organiser, relabelled existing products partway through the id range (column auditor
  1, split auditor finding 1, devil's advocate O1, three independent runs on the full data):
  * code 7: 0 before id ~1.25-1.30M (first product in application 1,306,006), then 0.79% → 2.1% of products; code 1
    falls from ~9% to 0.5% of products. Type-7 products sit all through the histories (mean relative position 0.47,
    78% three or more products from the newest), and the share of *all* products falls as fast as the share of the
    newest product: old products were relabelled, not new loans of a new type;
  * code 6: on 13 applications before id 2.2M, then up to 3,275 per 50k block; 36,705 applications in all. It is 0 in
    every training side (all end at id ≤ 1,879,999) and non-zero in 2-6.6% of the test applications of the two newer
    windows. The check's rare-shift info cannot see it (train share ~0).
* Effect on the task.
  * (a) The split (Must). `enc_loans_credit_type` is one of the 7 `STATIC_FIELDS` of `client_keys`. A report before the
    recode cannot be a prefix of one after it when a product changed type. Shares of 6+-product histories with a
    type-1 product: 52.5-55.8% before id 750k, 3.7-3.9% after 1.75M. Links to an application
    250k-750k ids later per 1,000 earlier applications: 8.3-8.4 in blocks 0-250k, 6.3-7.4 in blocks 500k-1.0M (whose
    partners lie across the recode), 11.1-11.7 after 1.25M. So roughly 12-25% of links across the code-7 recode are lost
    against the pre-recode level (more against the post-recode one; part of the rise is population). Every linked
    earlier application of the oldest window's test (2.10-2.35M) lies in its training side (≤1.38M), mostly before or
    at the recode, and type 7 is on 15.1% of that test window's applications against 0.40% of its newest-1M training
    rows. The code-6 recode cuts links again between the newer windows' tests (from 2.35M) and every training row.
    The filter removes the own client's earlier default, which the record measures at +0.0024 to +0.0102 ROC AUC on
    the linked test applications. SPLIT-9: "Check that the filter removes the shortcut"; it is measured only as a whole,
    never for pairs across the recode (the devil's advocate: "I did not measure by how much").
  * (b) The features (quality). The 8 credit-type counts mean something else in the old training rows than in the test
    windows. Measured cost of dropping all 31 flagged columns: -0.0011 to +0.0004 (split auditor); code 6 not measured
    alone. The rule's own premise for "a fact for the notes" (the newest items are recorded like the newest training
    items, splits.md (a)) fails for code 6: the newest training row predates it by 370,000 ids.
* Why it was missed. `dataset check` raised it as an info whose hint says "find the date, name it in
  `curation_comments` and raise it for the curator"; neither the review nor the first panel read it.
* Remedy (mildest that works).
  * Repair the link: read credit type out of `STATIC_FIELDS` (or link on code 1 ∪ 7 and code 6 ∪ its unknown source,
    which needs the source type, so dropping the field is simpler). Re-measure: links, the shuffled control's chance
    links, P(later default | earlier default), the training rows removed per window, and the linked-test default rates.
    **Experiment for the mediator:** `client_keys` with and without `enc_loans_credit_type`, at ≥6 and ≥5 products:
    linked apps, shuffled-control pairs, P(later=1 | earlier=1) for pairs across id 1.3M and across 2.25M.
  * Name both recodes in `curation_comments` (ids, codes, relabel of old products, measured cost) and raise the
    feature side to the curator as options: keep with the note (recommended), or merge 7 into 1 (CLEAN-21; the mapping
    is inferred, not published).

**2. Issue 8's floor exception is weakened: a 670,000 gap keeps the floor, and the evidence cannot tell it from 720,000 (Must: SPLIT-14, SPLIT-10)**

* Problem. The oldest window trains on 48.3% under the curator's floor exception. SPLIT-10: "Where the gap breaks
  SPLIT-14's floor, the gap stays: first try later or fewer windows that keep the floor; where none does, the curator's
  exception". The options table of issue 8 held the gap fixed at 720,000 and tried only window size and cut. A gap of
  670,000 keeps every window at ≥50% (67.6 / 58.9 / 50.1%, devil's advocate; the largest gap that
  keeps it is about 672,000 ((2,100,000 − g − ~2,200 linked rows) / 2,850,000 ≥ 0.5).
* Is 670,000 still the label's delay? The gap's own evidence is coarser than 50,000 ids:
  * months per id: 0.7-0.85 months per 100,000, so 720k = 5.0-6.1 months and 670k = 4.7-5.7 months; the record's
    empirical median is 5 months for both (pairs 500k-750k ids apart);
  * the delay curve has bins 3-5 months (1.63%) and 6-8 months (0.54%); 720k reaches the 6-month bin only at the upper
    end of the conversion, so "about 6 months" was a round number before it was a measurement. The domain practitioner
    reads the same table as "mostly within 5 months".
  So both gaps are equally "the delay" on the recorded evidence. The floor is a Must and the exception is the last
  resort; a gap inside the delay's uncertainty that avoids the exception is the rule's first step, not a weakened gap.
* Effect. 50,000 more of the newest training applications, at ~4.7-5.7 months; the recorded gap cost (0.002-0.007 AUC)
  is the size of the whole gap, so the change moves scores by a fraction of that.
* Remedy. Option to the curator: gap 670,000 (≈5-5.5 months), no floor exception (recommended); or keep 720,000 and the
  exception, with the 670,000 alternative and why it was declined in the splits comment. Reflection: evidence present
  but a gap converted from months with ±10% was treated as exact.

**3. The link threshold of 6 products rests on a reason the data refute (Must: SPLIT-9, "measured, not asserted")**

* Problem. `LINK_MIN_PRODUCTS = 6` with the reason "shorter ones match by chance too often". Devil's advocate O2 on the
  full data: P(later default | earlier default) 0.902 at ≥6 (103,519 apps), 0.892 at ≥5 (124,553), 0.824 at ≥4
  (149,201), base rate 0.035. The record's own shuffled control (124,138 pairs at 3+ products against 369 by chance)
  already contradicted it.
* Effect. 12-24 more test applications per window keep a defaulted linked earlier application in training (33/36/21
  at ≥5 against 19/21/9 at ≥6); under 0.02% of a window, so a small score effect; ~1,000-2,300 more training rows
  removed per window. Small, but SPLIT-9 removes the shortcut "whatever it costs", and the threshold's stated reason is
  false.
* Remedy. Set 5 (as reliable as 6) and re-measure together with point 1; or keep 6 and replace the reason with the
  measured one (a cost/benefit choice, not chance). The mediator's experiment in point 1 covers both.

**4. The repeat-client exclusion's stated reason contradicts the gap's (SPLIT-9 vs SPLIT-10 consistency; text)**

* Problem. The splits comment removes linked earlier applications because "their default flags were most likely not
  known when the test applications were made". Every such application lies ≥720,000 ids (~6 months) before its test
  application, the delay at which the gap's docstring says "almost every default of a loan has shown". The domain
  practitioner (gap 3) reads this as a conflict with USE-10, which calls a known client's history legitimate.
* Where the exclusion still holds. The bank granted the later loan; "a client whose default shows gets no new loan"
  (record). So when the earlier application is flagged and the later one was granted, the earlier default had not shown
  at the later application, gap or not; and P(earlier=1 | later=1) is only 0.47-0.51, so the earlier flag behaves partly
  like a client-level outcome set after the later application (devil's advocate, issue 9 row). The exclusion stands
  under SPLIT-9; dropping it (practitioner option B) would be wrong.
* Remedy. Text: give that reason (no horizon on the flag; a granted later loan shows the earlier default had not shown;
  the gap covers the typical delay, not the tail) in the splits comment and the `client_keys` note. No decision needed.

**5. The windows walk back from the newest without the reason SPLIT-15 asks (Should for the older windows; text)**

* Problem. SPLIT-15: walking back from the newest "needs its reason too". The splits comment gives none (devil's
  advocate). The reason exists: no calendar, so no seasons or years to choose, and the gap plus floor leave no room.
* Remedy. One sentence in the splits comment.

**6. The blind reviewer's source points: checked, none holds (dropped)**

* "The source's labelled later-period test set is unused": refuted. `test_target.csv.gz` on
  pytorch-lifestream/alfa-scoring-bki has one column, `id`, and 500,000 rows (downloaded and read 2026-12-12; the column
  auditor read the same). The record already says so (ids 3,000,000-3,499,999, no flag).
* "12.4% of clients missing, dropped files": the newest 150,000 are the issue-8 cut and the 220,000 ids
  1.88-2.10M are the gap, both documented; no file is missing (claim auditor: 12 files of 250k).
* Licence: mllab/alfa_bki's card says CC BY 4.0 (checked 2026-12-12), the competition rules forbid passing the data
  on; the record carries both and the definition's licence field cites the rules. EV-4: a note, never a reason. Nothing
  to change.

**7. Text fixes (no decision)**

* Duplicate counts 53,699 / 17,048 / 12,743 are over 3M applications; on the shipped 2.85M frame 51,804 / 16,423 /
  12,408 (claim auditor).
* Participants: 447 in the record, 449 on the ODS page today (claim auditor); state the date read.
* `curation_comments` "Repeat clients": "shorter ones match by chance too often" (point 3) and the exclusion reason
  (point 4).
* The smaller level shifts (`pre_since_confirmed` codes 1/3/13, `pre_loans_credit_cost_rate` 0/8/11/13 at ~1.3M and
  ~1.9M; `n_products` 7.8 → 10.3) in one sentence next to the recode note (column auditor 2).

**Past decisions, my reading**

| # | Decision | My reading |
|---|---|---|
| 8 | cut newest 150k; floor exception 48.3% | cut stands (stronger: devil's advocate's observed/predicted 0.83-0.93 in the dropped blocks); **floor exception weakened** (point 2) |
| H | 250k windows, gap 720k | window stands; gap value reopens with point 2 |
| 1 | "fictitious" = anonymised, keep | stands (61,961 pairs reproduced; 0 in controls) |
| 2/6 | `time_index` no input | stands (+0.0003 / -0.0007 / -0.0007) |
| 5 | newest-1M sampler | stands (+0.0013 to +0.0024) |
| 7 | interval codes kept with note | stands |
| 9 | protocol line for a later application | stands |
| 3, 4 | moot | stand as superseded |
| choice | SPLIT-9 key (`STATIC_FIELDS`, ≥6 products) | **weakened**: points 1 and 3 |

Cross item, not this record's: the precedent checker's split between this record (gap + floor exception) and
alfa_battle_2_0_task_2 / lending_club (gap 0 + SPLIT-10 exception) for the same kind of default label. Point 2 narrows
it here but does not settle it there.

**Rebuttal to the advocate (one round, no new experiment)**

Conceded:

* Advocate 1 (cut of the newest 150k stands, stronger): agreed; I never contested it.
* Advocate 3 (anonymised real records), 4 (`time_index`, sampler, interval codes, protocol line): agreed, all reproduce.
* Advocate 6 (threshold): we agree. Set `LINK_MIN_PRODUCTS = 5` and fix the comment (my point 3). Re-run the counts
  together with the credit-type link test, because both change the same key.
* Advocate 7 (blind reviewer, practitioner, text fixes): agreed, including option A for the exclusion's reason (my
  point 4). The reason I give is the stronger one: the bank granted the later loan, so the earlier default had not
  shown. The advocate's "caution about the unstated horizon" is not enough on its own.

Disputed:

* **Advocate 2 (keep 720,000; 670,000 "reaches back into the 3-5-month band").** The same holds for 720,000. Its range
  is 5.0-6.1 months, so its lower end also lies at the 3-5-month band's edge. It reaches the 6-8-month band only at the
  top of the conversion. The record's own id-distance table gives a median of 5 months for both gaps (pairs
  500k-750k ids apart). The evidence cannot tell 670,000 from 720,000. So 720,000 is a rounding of "about 6 months",
  not the measured delay. The advocate says shortening the gap "inverts the order split_tree gives". It does not: SPLIT-10
  says "first try later or fewer windows that keep the floor; where none does, the curator's exception". A gap inside
  the delay's own uncertainty that keeps the floor is that first step. The floor is a Must too (SPLIT-14), and the
  exception is the last resort. We agree on the remedy's form: show 670,000 as an option row, because the earlier
  options table never offered it. We differ on the recommendation: I recommend 670,000 and no exception. The precedents
  at 48.7% and 49.996% had no such option (the precedent checker found none).
* **Advocate 5 (credit type: "a note, not a change").** For the features, I concede: keep them with a note. No mapping
  is published (CLEAN-21), and the measured cost is -0.0011 to +0.0004. That cost covers the features only. The link
  is a separate question. `enc_loans_credit_type` is in `STATIC_FIELDS`, and SPLIT-9 (Must) asks for the filter to be
  checked: "check that the filter removes the shortcut". The advocate himself "cannot defend [it] without a number".
  The column auditor's rates already show links falling for pairs across the code-7 recode (6.3-7.4 per 1,000, against
  8.3-8.4 before it). Taking the field out of the link key is a repair that changes no feature. Here I keep point 1: the
  mediator's test (links with and without the field, at 5 and 6 products) decides it. If the lost links turn out to be
  negligible, I concede the note alone.
* **"A refit at the bank faces the same reclassification" (advocate 5, from the practitioner).** Not for code 6. A bank
  refitting at a window's start would hold the new code in its recent applications. Here the gap leaves code 6 out of
  every training side: the newest training row (id < 1.88M) comes 370,000 ids before the code's first use. That is an
  artefact of the gap, not something deployment would face. It belongs in the note with its window shares (2-6.6% of
  the newer windows' test applications). It asks for no further change.

After the rebuttal:

* Floor exception (issue 8): reopen, a weighing call with 670,000 as an option row.
* Link key: open, pending the mediator's measurement (credit type in the key; threshold 5).
* Credit-type features: a note.
* Everything else: stands or a text fix.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

| claim | test | result | evidence |
|---|---|---|---|
| 10 target 106,442 / 3.55% | train_target.csv | holds | 106,442, 3.548%; xlsx: "1 – факт ухода в дефолт" |
| 11 8.7 products (1-58), 59 fields, 419 counts | features parquet | holds | mean 8.721, 1-58, sum 26,162,717, 419 counts, 417 shipped features |
| 15 id order quote; 12 files of 250,000 consecutive ids | description.xlsx; parquet ids | holds | quote verbatim (sheet deals and features); files 0-11 = blocks of 250k |
| 16 one-product codes | counts | holds | total_overdue__1 and max_overdue_sum__0 only on 1,447,962; total_overdue__0 != n_products on 1 app |
| 17 linked 103,519 apps / 48,841 clients | client_key | holds | 103,519 / 48,841 |
| 19 newest 150k 2.79% (2.61/2.97) vs 2.99-4.15% | 75k blocks | holds | exact |
| 21-23, 35 windows: removed 3,577/2,527/2,184; shares 65.8/57.1/48.3; defaults 8,652/8,651/8,753; linked-with-earlier-default 19/21/9 at 31.6/33.3/11.1% | recomputed split | holds | exact |
| 20 duplicates 53,699 / 17,048 / 12,743; 0.7-0.8% copies across | hashed 417 features | holds with a caveat | cross-split 0.71/0.75/0.76%; within-frame counts are over all 3M: on the shipped 2.85M frame 51,804 / 16,423 / 12,408 |
| 27 pre_loans3060__4 only 2,004,475 | counts | holds | only id 2,004,475 (gap) |
| 11/37 untuned LightGBM ~0.73, 0.725 | LGBM, newest 1M train per window | holds | default 0.730/0.735/0.744; 300 trees 0.732/0.738/0.746 (newest to oldest) |
| 28 metric ROC AUC, private test | ODS page | holds | "Метрика соревнования – ROC AUC"; winners on private part; page shows 449 participants (record 447) |
| 14 "carefully anonymised" quote | ODS page | holds | "Все публикуемые данные тщательно анонимизированы" |

Not tested (cost or not testable cheaply): 9 (23% newest-product share needs the opening-interval order, codes are random), 13 interval evenness, 14a-e realness statistics, 17/18 gain figures (500k windows), 33/34 horizon and drift tables, 21 newest-vs-random gain.

Implied claims: n_products alone AUC 0.51-0.52 (no trivial size shortcut); shipped frame 2,630,000 ids in windows vs probe 2,628,867 rows (1,133 rows dropped in all three train sides by the client filter; consistent).

Refuted: none. Minor text fixes: duplicate counts are over 3M, not the shipped frame; participants 447 vs 449 on the page today.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Files**
Release (ODS.ai; HF mirror pytorch-lifestream/alfa-scoring-bki): train_data (12 files), train_target, test_data (2 files),
test_target, description.xlsx. test_target.csv holds ids 3,000,000-3,499,999 only, no `flag` (checked the HF copy):
leaving test_data out is justified (no labels). Nothing missing.

**Column table (by family; every column is a count of products carrying one code, uint8, numeric per CLEAN-14)**

| family (codes) | meaning (codebook) | known at application? | dtype / cleaning | verdict |
|---|---|---|---|---|
| n_products | products in the bureau report | yes | count | fine |
| pre_since_opened (20), pre_since_confirmed (18) | days from opening / last confirmation to data collection | yes (collection = application) | random-numbered intervals, counted per code | fine; since_confirmed has mid-history bumps (code 13: 0.21 -> 0.46 -> 0.20 share at ids 1.3-2.0M), population/recording drift, info only |
| pre_pterm (18), pre_till_pclose (17), pclose_flag (2) | planned term, planned days to close, "planned term undefined" | yes | fine | fine |
| pre_fterm (17), pre_till_fclose (16), fclose_flag (2) | actual term / days to actual close (closed products) | yes: closure before collection | fine | fine |
| pre_loans_credit_limit (20), next_pay_summ (7), outstanding (5), credit_cost_rate (14) | amounts, APR | yes | fine; cost_rate shifts ~1.9M (code 0: 0.26 -> 0.38) | fine |
| pre_loans_total_overdue (dropped), max_overdue_sum (3 left) | current / max overdue | yes | total_overdue carries one product; its 2 counts + max_overdue__0 dropped, correct | fine |
| pre_loans5/530/3060/6090/90 (13/20/10/5/7) | number of delays by bucket | yes | 30+ codes non-zero in <=50 rows; pre_loans3060__4 zero everywhere (accepted) | fine, noise columns |
| is_zero_loans* (5x2), is_zero_util/over2limit/maxover2limit (3x2) | flags of the above | yes | no flag equals a single code column exactly; code0+code1 = n_products | fine (59 fields each sum to n_products: one redundant count per field, harmless) |
| pre_util, pre_over2limit, pre_maxover2limit (20 each) | ratios | yes | fine | fine |
| enc_paym_0..24 (4 each) | monthly payment status, last 25 months | yes | strongest single columns (AUC <= 0.589) | fine |
| enc_loans_account_holder_type (7), credit_status (7), account_cur (4) | relation, status, currency | yes | status__4 0.03 -> 0.09 -> 0.05 over ids | fine |
| enc_loans_credit_type (8) | product type | yes | **two recodes, see 1** | question |

No column is post-outcome; single-column AUC max 0.589 (leak probe 0.569); no exact duplicate columns; no AUC sign
flips between train and test above 0.01 except pre_loans_credit_cost_rate__2 in the oldest window (0.488 vs 0.516).

**Problems, ranked**

1. **`enc_loans_credit_type` is recoded twice within the history (change of recording).** Code 7 appears from ids
   ~1.25M and code 6 from ~2.2M, on products of every age, the oldest in the history included (type 7 on the oldest
   product: 0.000 before 1.25M, 0.020-0.024 after), while code 1 falls from ~9% of products to 0.5% (oldest products
   too). The bureau (or organiser) reclassified existing products, not a new product type. Consequences:
   (a) `enc_loans_credit_type__6` is 0 in every training side (all end at id <= 1,879,999) and non-zero in 2-6.6% of
   the test applications; `__7` is nearly absent from the oldest window's training side (ends 1,379,999) and 14-17%
   non-zero in its test. Not a leak; the windows test a real recording shift the models cannot learn.
   (b) `enc_loans_credit_type` is one of the `STATIC_FIELDS` that link a client's reports (`client_keys`), so a report
   before the recode does not link to one after it: 52-56% of 6+-product histories before id 750k hold a type-1
   product (3.8% after 1.75M), and applications linked to one 250k-750k ids later fall to 6.3-7.4 per 1,000 for
   earlier blocks 500k-1.0M against 11.1-11.7 for blocks after 1.25M. The SPLIT-9 repeat-client filter is therefore
   weaker for clients whose earlier application predates the recode (most of the oldest training sides). Impact on
   score likely small (the record measures +0.0024 to +0.0102 on linked test applications from the linked rows).
   Options: A keep, name both recodes in `curation_comments` (mildest); B also drop `enc_loans_credit_type` from
   `STATIC_FIELDS` (or merge codes 1/7 and 6 with their source) and re-measure the link counts and chance links;
   C merge the recoded codes in the features too (not recommended: the mapping is not documented, code 6's source
   is unclear). Recommend A+B-measured.
2. Smaller level shifts (info, no action): `pre_since_confirmed` codes 1/3/13 and `pre_loans_credit_cost_rate`
   codes 0/8/11/13 step at ids ~1.3M and ~1.9M; `n_products` rises 7.8 -> 10.3 over the history. Population or
   bureau-recording drift that the temporal windows test; worth one sentence next to the recode note.
3. Rare codes: 30+ delay-bucket code columns non-zero in <= 50 of 2.63M rows (`pre_loans5__10`, `pre_loans530__17`,
   `pre_loans3060__3` in one row each). As published; harmless, no action.

Rule pointers: change of recording mid-history (column-auditor step 4, the `splits_feature_rare_rate_shift`
guidance); entity link for the split (SPLIT-9); counts kept numeric (CLEAN-14); anonymised codes (`Anonymized`).

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict: right with notes**

**Tree**

Prediction at application, later applications → Order step. ORDER.order: yes (id order stated in description.xlsx,
checked against the payment-record growth of linked reports, Time: Inferred). ORDER.windows: three windows of the
use case's size (250,000 ≈ 2 months) exist only with the oldest training side at 48.3% → no. ORDER.exception: the
curator allowed it (2026-12-04) → **L-ORDER.exception**, the leaf the definition names. Matches.

**The 18-feature `splits_feature_rare_rate_shift` info**

| group | features | per-100k-block pattern | reading |
|---|---|---|---|
| credit type code 7 | `enc_loans_credit_type__7` | 0.000% of applications in every block before id 1,300,000, then 5.5%, 9.0%, 11.3% ... 17.3% | step: a code that did not exist before id 1.3M (one-step R² 0.94) |
| delinquency buckets | `pre_loans5__*`, `pre_loans3060__*`, `pre_loans6090__1`, `pre_loans90__*` (12 cols) | smooth rise 2-4x over 0-2.85M (Spearman with id 0.77-0.96, line R² 0.72-0.93) | gradual population drift (more late-payment history), no recording date |
| over-limit codes | `pre_over2limit__*` (9 cols) | flat (Spearman 0.26-0.37), a hump around 1.0-1.8M | fire only against the sampler's newest 1M in the newest window; a hump, not a change |
| others | holder type 2 (falls), holder type 5, status 6 (rise), `pre_since_confirmed__15` (0.03% → 0 from ~500k) | gradual; the last an interval that empties | drift; the last is an aged-out interval code (≤ 2 test rows) |

Effect on scores: LightGBM (400 trees, 63 leaves) on the newest 1M of each training side, all 417 features vs without the
31 flagged: 0.7452 / 0.7454, 0.7380 / 0.7369, 0.7321 / 0.7325 (oldest to newest window). Within ±0.0011, below the
draw-to-draw spread of 0.0016 stated in the record.

**Finding 1: credit type 7 appears from id 1,300,000 (a step, not drift)**

* Product-level: 310,217 type-7 products, the first in application 1,306,006, none before. Its share of products goes
  0 → 0.79% (block 1.3M) → 2.1% (2.0M on). At the same time type 1 falls from 3.97% / 2.90% (blocks 1.0M / 1.2M) to
  1.91%, 1.30%, 0.49%. Every other type stays flat (type 3 ≈ 30%, type 4 ≈ 57%). Applications with any type-1 product,
  per 50k block: 18.0% (1.25M) → 14.2 → 10.4 → 9.0 → 7.7% (1.45M). Applications with type 7: 0 → 3.8 → 7.1 → 8.5 → 9.4%.
* Type-7 products sit all through the histories: mean relative position 0.47 against 0.50 for other types, and 78% are
  3 or more products from the newest (69% for other types). Newly opened products would sit at the end, so old products
  were relabelled. The likely cause is a recording change: part of credit type 1 recoded as 7 from about id 1.30M (the
  source gives no date; at 0.7-0.85 months per 100k, about 11 months into the 2 years).
* A second new code, outside the check's 31: `enc_loans_credit_type__6` is on 13 applications before id 2.2M, then 52,
  65, 257, 1,604, 2,101, ... 3,275 per 50k block (2.2M → 2.8M). That is 36,705 applications, defaulting at 4.4% against
  3.55%. The check cannot see it: its train share is about 0, so it fails the 20-expected-rows condition. In windows 2
  and 3 (test from 2.35M and 2.6M) it is on about 4-6% of test applications (my block counts) and on about 0 training
  rows (ids < 1.63M / 1.88M).
* Which windows it touches: type 7 hits the oldest window. Its training side (newest 1M: ids ≈ 0.38-1.38M) holds type 7
  on 0.40% of applications and its test on 15.1%. Type 6 hits the two newer windows.
* Effect measured: dropping all 31 flagged columns (type 7 included) changes ROC AUC by -0.0011 to +0.0004. Type 6 was
  not measured separately. A tree model has never seen type 6, so it reads its count as 0-like. It can still lose the
  information in the type-1 count that type 7 took over.

Severity: a recording change that the windows test as if it were drift. Its measured cost is at the noise level. It is
not in `curation_comments`, and the check's hint asks for it to be named.

Options for the curator:

| option | what | cost |
|---|---|---|
| A (recommended) | keep, and name both changes in `curation_comments` (type 7 from id ≈1.306M replacing part of type 1, a relabel of old products; type 6 from ≈2.30M), measured cost ≤ 0.0011 ROC AUC | none |
| B | harmonise: add `enc_loans_credit_type__7` into `__1` (the falls and rises match). Leave type 6 as is, since its source type is not identified | one line. Is it a fix of recording or the curator's own coding? |
| C | start the data at 1.31M | breaks the windows and floor; not advisable |

**Other checks (no new finding)**

* Windows: test ids 2.10-2.85M, gap 720,000, train shares 65.8/57.1/48.3% reproduced (train 1,377,816 / 1,627,473 /
  1,876,423 after the linked-client filter).
* Newest period: cut at 2,850,000; leak probe flags no period after the cut (z -1.2, pooled 8 z -2.8).
* Later-rows probe: no unit key among shipped columns; the protocol line covers the client's later application.
* Sampler (newest 1M of each train side): it also shrinks the drift (type 7: train rate 0.40% / 2.9% / 6.4% under the
  sampler against 0.29% / 1.8% / 3.4% on the full side), so the check, which reads the whole train side, overstates
  what the benchmark model sees.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

Actor: Alfa-Bank's retail credit-risk analyst who builds and refits the application scorecard.

**Fit: approximate (agree)**
A bureau-only application score is a real product (bureau sub-scores feed the approval decision), and one row = one
application decision, tested on the next ~2 months of applications (USE-1, USE-3). Approximate because the label has
no stated horizon and values are random-numbered bins (USE-5, USE-8), as `fit_reason` says.

**Gaps, ranked by how much they change the task**
1. Missing inputs the bank always has at application: the requested amount, term and product, and the application form
   (income, age, employment) plus internal data. The task is the bureau component of the score, not the whole
   decision. Scope of the source; the use_case text could say "the bureau part of the score" (USE-8 wording only).
2. Label horizon unstated. A bank would define default as 90+ DPD within a fixed performance window (commonly 12
   months on book) and refit on applications at least that old. The 6-month gap is shorter than that convention but
   rests on data (returning clients' earlier default shows mostly within 5 months); the shipped labels are final, so
   the gap only affects realism, not a leak. The period table shows no gradual decline toward the release end (2,775,000
   block at 3.89%), so no long immature tail remains after the 150,000 cut. No change.
3. Repeat-client exclusion vs USE-10: the linked earlier applications removed from training all lie at least 720,000
   ids (~6 months) before every test application, the delay the gap itself says is enough for a default to show. The
   bank would know its own earlier loan's outcome then; USE-10 calls a known entity's history legitimate. So the
   splits_comment reason "their default flags were most likely not known" conflicts with the gap's reason. Impact is
   negligible (2,184-3,577 of 1.38M-1.88M training rows; 9-21 test applications per window with a defaulted linked
   earlier one). Options: (A) keep and reword the reason as caution about the unknown horizon; (B) drop the exclusion
   as unneeded under the gap. Recommend A (cheapest, consistent with an unstated horizon).
4. Strong product-mix drift (PSI 0.55-0.86 on enc_loans_credit_type__1) is what a refit really faces; realistic, no change.
5. Labels only for issued loans: the same population a deployed refit trains on; not a gap.

**Would I use it / trust it**
Yes as a bureau-score benchmark. Distrust only the random bin numbers (no monotonic constraints possible, which a
regulated scorecard would want).

**Metric: yes**
ROC AUC (Gini = 2*AUC - 1) is how banks compare application scorecards for an approval cut-off; it is the
competition's metric (MET-4, MET-1). Pricing and provisioning would also want calibrated PDs (log loss, MET-8), but
that is a secondary use; no change.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: would benchmark, changed.** Real credit-scoring task, modest signal, sound out-of-time split; but 12% of source clients missing and the source's labelled later-period test set unused.

Task: default at application from bureau history (3.6% Yes in sample), ODS Data Fest 2022; ROC AUC. Each client's 1-50 products collapsed to per-bin counts: 417 columns over 58 binned fields; every block sums to n_products.

**Concerns, most serious first**

1. **371,133 clients (12.4%) missing, in two blocks of consecutive ids.** Source train has 3,000,000 (ids 0-2,999,999); task has 2,628,867. Sample gaps: 1,879,985-2,100,023 (220,040 wide; usual max gap ~160) and everything above 2,849,978; together ~370k. Mirror stores train in 12 files (train_data_0..11): looks like dropped files. Since ids run in time order, this leaves a mid-timeline hole and cuts the newest training period. Fix: load all 12 files.
2. **The source's labelled later-period test set is unused.** pytorch-lifestream/alfa-scoring-bki publishes test_data (ids from 3,000,000) with test_target.csv.gz. Fix: add as the latest period (~3.5M clients).
3. **time_index is the client id, not a date.** Evidence ids follow time: credit-type code 1 falls 9%→0.5% and code 7 rises 0→2.3% between ids ~0.8M and 1.6M; oldest "since opened" bin share rises 0.014→0.060; mean n_products 7.9→9.4; early vs late half separable at AUC 0.88. Neighbouring ids no more alike than random (L1 489 vs 493), labels uncorrelated (r=0.002).

| Split (LightGBM, trained on first 70% of sample) | AUC |
|---|---|
| Later window 1 | 0.716 |
| Later window 2 | 0.716 |
| Later window 3 | 0.711 |
| Random split | 0.739 |

   Fix: keep temporal split, document that time_index is an id assumed to follow application order.
4. **Counts lose order/recency; modest signal.**

| Model (random split, 200k sample) | AUC |
|---|---|
| Logistic regression on log1p counts | 0.748 |
| LightGBM | 0.739 |
| Best single column | 0.566 |

   12 columns constant in the sample (e.g. pre_loans5__10, pre_loans6090__0). Fix: drop them; optionally add most-recent-product features.
5. **430 exact duplicate feature rows (0.2%)**, default rate 9.6% in those groups. Minor.
6. **Licence unclear.** mllab/alfa_bki says CC BY 4.0; ODS names none (Data Fest rules); lifestream mirror none.

**Could not check**
Full table; whether missing blocks were absent upstream of preparation; calendar dates; bin meanings; one person under several ids.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict:** could not game it. None of ten attacks beat the honest model beyond a random column (noise -0.0006 to +0.0008 AUC). Gaming needs raw per-loan sequences or client identity, not in the kit.

**Setup**
- Honest baseline (LightGBM lr 0.08, 63 leaves, 600 rounds, all training rows): ROC AUC 0.7314 / 0.7359 / 0.7435.
- Better honest (lr 0.04, 1500 rounds): 0.7351 / 0.7398 / 0.7460 (+0.0026 to +0.0039).
- Noise (+ random column): -0.0002 / +0.0008 / -0.0006.

**Exploits (all within noise; gain r0 / r1 / r2)**

| # | Exploit | Gain | Deployed model has it? | Fix |
|---|---|---|---|---|
| 1 | Copy count of full feature vector over all rows incl. test | +0.0011 / +0.0014 / -0.0000 | No | none needed |
| 2 | Copy count and order within own side | +0.0017 / -0.0003 / +0.0009 | No | none needed |
| 3 | Mean label of exact copies in training (LOO) | +0.0009 / +0.0001 / -0.0005 | Yes | not an exploit |
| 4 | Rank of n_products within window | +0.0004 / +0.0006 / -0.0003 | No | none needed |
| 5 | time_index as feature | +0.0005 / -0.0004 / -0.0007 | No | already excluded |
| 6 | Id gaps / density | -0.0014 / -0.0003 / +0.0005 | No | none needed |
| 7 | Rolling means over neighbouring ids incl. test | -0.0002 / -0.0011 / -0.0032 | No | hurts |
| 8 | Covariate-shift weights | -0.029 / -0.028 / -0.026 | Partly | hurts |

**Flaws hurting an honest model**
None. Most recent 700k rows only: -0.006 / -0.009 / -0.008.

**Mechanisms**
- Exact copies: 1.76% of rows share their 417-column vector; default 5.5% (2 copies), 8.7% (≥5) vs 3.5%; only 0.7% of test rows have an exact copy in training (4.4% default).
- Ids: time_index runs 0-2,849,999 and rises with time; next-row label agreement 0.0374 vs base 0.0357; label sum over ±1000 neighbouring ids AUC 0.526 but test windows have no labelled neighbours; position within test window 0.519 / 0.509 / 0.474 (drift).
- Id gaps from the split gap, not the label: 221,133 ids missing (1.88M-2.1M block + ~1,100 scattered in 1.6M-1.88M); default after a gap 3.36% vs 3.57%; gap features AUC 0.500.
- Covariate shift: train-vs-test AUC 0.908 (credit-type counts, pre_since_confirmed__17); reweighting loses 0.026-0.029.
- Best single column enc_paym_15__0 AUC 0.589; all features uint8 counts.

**Web**
ODS Data Fest 2022 "dl-fintech-bki": out-of-time split (train M months, test following K). No leak thread. HF mllab/alfa_bki allows label lookup by id (any public dataset; not ranked). Kit drops the last 150k ids and the 1.88M-2.1M block.

**Not checked**
A later application by the same client inside a test window (its bureau history would reveal the earlier outcome): no client id, histograms shift, could not rebuild clients. Sequence-level artefacts (removed by aggregation).

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

**Verdict: consistent with the current rules; one pair of sibling cases now decided differently**

| Decision (from the definition) | Standing | Precedents |
|---|---|---|
| Gap 720,000 ids (~6 months) for a default with no label dates | consistent with the current SPLIT-10 ("the gap stays"; "a gap the label's delay needs is never excepted", split_tree.md, Who answers 1) | rosbank1 (gap = LABEL_MONTHS). **Opposite outcome:** alfa_battle_2_0_task_2 (same bank and organiser, same kind of default label, no label dates) and lending_club ship gap 0 under SPLIT-10 exceptions (Lennart, 2026-10-21/26; splits.md Cases rows). Those were made before SPLIT-10 put the gap above the floor. The register flags `amendment_due` on SPLIT-10 (11 datasets) and SPLIT-14 (6) |
| Oldest window at 48.3% training share (L-ORDER.exception) | departs from the 50% floor, with a stated reason, inside the 30% bound | nhamcs_ed_death_after_triage 49.996% and 39.5% (Andrej 11-30, Lennart 12-01), pricing_game_2016_french_fleet 48.7%. The stated reason holds: later or fewer windows are not possible. Windows of 200,000 would keep the floor but would change the signed-off horizon (SPLIT-12) |
| Newest 150,000 cut (default rate below any earlier period) | consistent | LEAK-24 / probe 13: "cut before the first period out of band" |
| Leave out linked repeat clients (`client_key`, rebuilt from stable fields) | consistent | SPLIT-9 Cases row for alfa_battle_2_0_task_2; lending_club `borrower_key` |
| Keep despite "fictitious" in the rules (SEL-16/PROV-3; register `drift` flag: Andrej excluded until 11-06, kept on 12-03) | distinguished, not drift | bank_customer_churn, food_delivery_time and tour_travels_churn were untraced uploads with evidence of a generator. This one is a bank-run competition whose real-data tests read 61,961 linked report pairs against 0 in the shuffled controls |
| `time_index` orders the rows and is not an input; `Anonymized`; source ROC AUC | consistent | L-ORDER rule "a rebuilt order orders the split and is no input"; alfa_battle_2_0_task_2 (`Anonymized`) |

**Cross item (two datasets or more, not for this record's review)**
Credit defaults with no label dates are now split two ways: a gap of the label delay plus a floor exception (this record) and gap 0 plus a SPLIT-10 exception (alfa_battle_2_0_task_2, lending_club).
| Option | Pro | Con |
|---|---|---|
| a. Reopen the gap on alfa_battle_2_0_task_2 and lending_club under the current SPLIT-10 | like cases decided alike | their floors fall further (alfa_battle 35-53% at 6 months; lending_club 33-46% at 12 months) |
| b. Record the October exceptions as grandfathered | no rework | two rulings for the same label |
| c. Amend SPLIT-10 for the case with no label dates | settles the amendment the register flags as due | a rule change |
Recommendation: a. That is what the rule says now, and it is a question for those records' reviews.

</details>
