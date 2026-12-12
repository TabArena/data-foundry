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

## Review

**Outcome:** added as `alfa_bank_credit_history_default_1m`. Alfa-Bank's credit-bureau default task of Data Fest 2022
(ODS.ai): will a loan applicant default, from the products in their credit-bureau report at application? One row per
application, 417 inputs (416 counts of each code of each of the 59 product fields, as the organisers' boosting baseline
counts them, and the number of products); the application id `time_index` orders and splits the rows and is no input
(2026-12-03). Three temporal windows of 250,000 consecutive applications by id, of the oldest 2,850,000 (the id order is stated by the
organiser), each trained on the applications up to 720,000 before it (about 6 months) without the window's repeat
clients; a benchmark samples 1M of each training side. ROC AUC, the competition's metric. The competition rules'
"fictitious" is read as legal wording for anonymised records (2026-12-03).
Verdict: ship after changes; the definition imports but does not build until the framework has a train sampler for an
order without a calendar (issue 5).
Validity: the source is the organiser's files, and the data hold the same clients' reports read again months apart
(issue 1, resolved); the bank's history runs "up to the moment of the application", so no input is recorded after it;
no column leaks; the id order is quoted from the organiser's field description; repeat clients are removed from
training; a gap of about 6 months for the default to show; the newest 150,000 applications, whose default rate falls
below any earlier period, are cut (issue 8), so the oldest window trains on 48.3%, the curator's exception for the floor.
Value: untuned LightGBM 0.725 ROC AUC on the windows of 2026-12-03 (linear 0.678); about 8,650 to 8,750 defaults per test window.
Quality: the counts lose the order and recency of the products (0.73 here against 0.783 best private on the
sequences): a note, not a defect. The organiser's interval codes were cut once over the whole release, the
competition's test most likely included, so no split avoids them (issue 7, kept with the note).
Weighed: + size, + organiser files with a field description; - the rules forbid passing the data on (in the licence
field); - recency lost in the aggregation.

**Main points:** Decided 2026-12-03: the horizon (250,000-application windows, a gap of 720,000), issue 1 (keep as
anonymised records), issues 2 and 6 (`time_index` no input), issue 3 (settled by the horizon), issue 4 (no window under
half), issue 5 (a sampler for an order without a calendar; built 2026-12-12 as windows in rows with no time unit, the newest 1M applications, a). Decided
2026-12-04: issue 7 (the organisers' interval codes kept with the note, A), issue 9 (the protocol line for a client's
later application, B), issue 8 (the newest 150,000 applications cut, B; the oldest window then trains on 48.3%, accepted as the floor exception). Decided 2026-12-12: the `dataset_constant_column` warning on `pre_loans3060__4` accepted (issue 8, A). Nothing open.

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
  6-8 months and 0.10% at 9-12, so almost every default has shown by then.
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

**Review panel:** ship after changes (mediator). The rebuttal round was skipped under the budget rule: the opening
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
