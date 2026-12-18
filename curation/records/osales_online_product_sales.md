---
unique_name: osales_online_product_sales
name: Online product sales, 12 monthly sales after launch (Mulan osales, Kaggle)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- Many features
original_source: Kaggle
year: '2012'
collection_period: Unknown
domain: business & marketing
problem_type: Regression
original_data_state: One Table
source_links:
- http://mulan.sourceforge.net/datasets-mtr.html
- https://doi.org/10.1007/s10994-016-5546-z
- https://www.openml.org/d/41482
- https://www.kaggle.com/c/online-sales
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> 2nd Tier`, priority 1: Kaggle's Online Product Sales (2012), monthly sales of a new consumer product in each of its first 12 months, from obfuscated product and advertising-campaign attributes known at launch; no lagged sales, so not forecasting as it stands (SEL-11, as `visuelle_new_fashion_product_sales`), but 639 rows, 12 targets where the format ships one (precedent `concrete_slump_test`, `nantucket_sound_sea_duck_aerial_survey_counts`), an anonymous host and anonymised columns.
- Source: Kaggle competition "Online Product Sales" (2012, https://www.kaggle.com/c/online-sales; host not named on the pages we could read). As published (TU Darmstadt competition report, Ackermann, Dann and Ploetz 2013, Sec. 4.1): "a training set of 751 instances (products), which contains up to 12 labels for each product" and a test set of 519 products with 546 attributes; "The labels correspond to the number of monthly sales of the product in the first year after product launch rounded in steps of 500"; "The competition hosts obfuscated the meaning of attributes. A description is available only for two features: (1) the date when the product was announced and the advertisement started and (2) the date of the actual product sale launch". The Mulan/OpenML copy (41482): 639 rows x 401 features + 12 targets, "we removed examples with missing values in any target variable (112 out of 751) and attributes with one distinct value (145 out of 558)".
- Use case: a consumer-products company, at a product's announcement or launch, predicts its first-year monthly sales to plan stock and the campaign; fit approximate (the use case is the curation's reading; the obfuscated columns hide what is known when). Collection: products launched over a period, each with its announcement and launch dates (`Date_1`, `Date_2` kept in the OpenML copy, so `Time: Dated`); the 12 monthly targets arrive in the year after launch (`Target: Fixed Delay`); the report reads the products with missing months as "left the market within a year or have been released recently" (the newest products' labels incomplete); type Dated Event Log (one product launch per row, its date recorded).
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because [LOG.meets] a new product after the data, [ORDER.order] the launch date (`Date_2`) orders the rows; open: whether 639 products give three windows of the use case's size, the [ORDER.small] sign-off for a table under 2,500 units, and how the date columns are encoded (day numbers in the Kaggle files, not checked).
- Siblings and duplicates: no other record of osales, OpenML 41482 or the Kaggle online-sales competition (grep osales, online.sales, 41482); `visuelle_new_fashion_product_sales` (`TBD -> 2nd Tier`) is the same kind of task (new-product sales over a horizon) from another source. Mulan siblings: `atp1d_airline_ticket_prices`, `rf1_river_flow`, `scm1d_supply_chain_prices`, `scm20d_supply_chain_prices` (`No`, SEL-10), `concrete_slump_test` (2nd Tier). External collections: the `multitarget_datasets` repository behind ScoringBench holds it (`data/multi_horizon/dataset_mulan_osales`, at 6293f47), but its screen does not select it (`kci_screen_d2.csv`: `noncontinuous_target`, not selected), so the collection `ScoringBench (multivariate)` is not set; Mulan; OpenML 41482.
- Better data: `visuelle_new_fashion_product_sales` (existing record; 5,577 new products, 2016-2019, 12 weeks of sales from pre-launch attributes): the same task, larger and newer (data scout, 2026-12-18). The Kaggle original of osales is the same products (751 vs 639), a cleaner source, not better data.
- Papers and pages: Kaggle competition page (not readable without a sign-in); Ackermann, Dann, Ploetz, report on the Bond Trade Price and Online Product Sales contests (TU Darmstadt, 2013, https://www.ias.informatik.tu-darmstadt.de/uploads/Teaching/AckermannDannPloetz__AML_2013.pdf); Spyromitros-Xioufis, Tsoumakas, Groves, Vlahavas, Machine Learning 104 (2016), doi 10.1007/s10994-016-5546-z (aRRMSE over the 12 targets).
- Metric: RMSLE over all products and the 12 months, the competition's leaderboard metric as the report states it (Sec. 4.1, its Eq. 2; deliberate, MET-4; Kaggle's Evaluation tab not read, no sign-in); for one shipped target (a month, or the first-year sum) `rmsle` on that target; inputs none.
- Risks for /add-dataset: 12 targets, one curve per product (SEL-10 against SEL-11: ship one pre-launch number such as the first-year total, with no later month as input; TP-10); obfuscated features (Cat_*, Quan_*) whose timing cannot be read (LEAK-10 not checkable); many missing values and 401 columns on 639 rows (`Many features`); the newest products' incomplete labels were dropped by Mulan (selection on the target); the original files sit behind Kaggle's competition rules (a sign-in and the rules accepted), while the OpenML copy needs none.
- Priority: gap 0 (business & marketing and regression well covered), use case 0 (not stated by the source; anonymous host), source 0 (a Kaggle competition with an anonymous host and obfuscated columns; the report is a participant's), shape 0 (639 products), risk - (a 12-month curve as target, multi-target).
