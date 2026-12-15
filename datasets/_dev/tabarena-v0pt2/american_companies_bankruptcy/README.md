---
report_format: data-foundry-report-v2
unique_name: american_companies_bankruptcy
container_format: 2
checksum: v2:c1cdad1cb6138d890b9acf031aef1c15071ab5388418bc8edbf6ad373b03829e
build:
  uuid: 01a272c1-13a1-7f47-b75b-d0baf9eec32d
  checksum: v2:c1cdad1cb6138d890b9acf031aef1c15071ab5388418bc8edbf6ad373b03829e
  built_at: '2026-12-14T04:13:12+00:00'
  path: american_companies_bankruptcy/01a272c1-13a1-7f47-b75b-d0baf9eec32d
  data_foundry_version: 0.0.5
  git_sha: 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8
  libraries:
    python: 3.12.3
    pandas: 2.3.3
    numpy: 2.1.3
    pyarrow: 20.0.0
    scikit-learn: 1.7.2
    polars: 1.41.1
build_stale: false
raw_files:
  american_bankruptcy_dataset.csv: d64ed85ae786d75113455ae238feb24015d19716c10ec1de3a90a52eddc7b04a
  american_bankruptcy_dataset_2022.csv: 1aff805af8d2f4368ffcd876814a4589e09905a9cbac289a7b780ed0f7a2478a
data:
  n_rows: 78682
  n_features: 21
  dtypes:
    category: 4
    float64: 17
    int64: 1
  n_test_dataset_rows: null
task:
  target: bankruptcy_next_year
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: bankruptcy_next_year
  time_on: fyear
  time_unit: years
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: years
  time_gap: null
  time_gap_unit: null
  reason: 'Nine one-year test windows, newest first: the fiscal years 2018, 2016,
    2015, 2014, 2013, 2012, 2011, 2010 and 2008, each trained on every earlier fiscal
    year, with no gap. They hold 2,723 (2018), 3,191, 3,354, 3,504, 3,484, 3,485,
    3,513, 3,625 and 3,857 (2008) firm-years with 36, 29, 33, 33, 28, 26, 25, 35 and
    58 bankruptcies; the training sides hold 96.5% down to 52.3% of the 78,682 rows.
    The count is the 9 splits an IID split of 78,682 rows would get (SPLIT-33). Eleven
    years are eligible (2008 to 2018; 2007 would train on 47.3%, under the half-the-rows
    floor). The curator kept the first and the last eligible year, 2008 (the recession
    filings) and 2018, and two of the nine years between them leave: the two with
    the fewest bankruptcies, 2017 (21) and 2009 (23), whose scores are the noisiest;
    a rule on event counts, not on any model''s score (SPLIT-15). They stay in the
    training sides of the later windows.


    Window length: one fiscal year. The source predicts one year ahead (Section 3:
    "predict bankruptcy at least one year before it happens") and names no refit cadence;
    statements are annual, so a lender refits once a year (our assumption, for the
    curator''s sign-off), as in the other yearly panels (spanish_homeowners_motor_insurance_2010_2014,
    wisconsin_local_government_property_insurance_fund). Few events in a window (21
    to 58) are part of the task, not a reason for wider windows (TP-9): SPLIT-14 counts
    the scored rows, and each window holds over 2,700. The source''s own split (Sections
    3 and 6: "We used data from 1999 until 2011 for training, data from 2012 until
    2014 for validation and model comparison, and the remaining years from 2015 to
    2018 as a test-set") is one temporal cut, not a refit cadence.


    No gap (SPLIT-10): the outcome horizon is fixed (a filing in the year after the
    statement) and every label is final at release, so the newest training year''s
    labels are known before the statements of the test year are filed, and no training
    label is selected by its outcome. SPLIT-9''s shortcut through a company''s own
    label cannot arise: a training Yes is a company''s last year, so that company
    has no test row. Measured at equal training size (untuned LightGBM, 3 seeds, the
    no-gap training side subsampled to the gapped size), the newest training year
    adds +0.007 ROC AUC on average over 2009-2018 (0.912 against 0.905; per window
    -0.013 to +0.044), no sign of a shortcut. The one residue: fiscal years that do
    not end in December, whose next-year filings may run past the next statements;
    the data carry no month, so it cannot be measured. Dropping the gap makes fiscal
    2008, the recession filings of 2009 (58 events, 1.5%), an ordinary window at 52.3%.


    Companies recur: 92% to 98% of each test year''s firm-years, and 301 of the windows''
    303 bankruptcies, are of companies with earlier years on the training side. The
    use case scores listed companies a lender has seen before as well as new ones,
    and the company id ships as an input (`company`), so a method can learn a company''s
    own level from its earlier years; seen and new companies scored alike on the earlier
    test period 2015-2018 (ROC AUC 0.910 against 0.908).


    Protocol (LEAK-9): a test row''s next fiscal year of the same company is in the
    file for every test year but 2018, and having one means No (ROC AUC 0.94 to 0.97
    through the shipped `company` id; recovered in part from the features alone).
    Inside a split the next year is never present; the channel is open only to a method
    that reads the whole file. Each test row is predicted from the training rows and
    its own features only; no feature or model step may use other rows of the file,
    and a method that reads another row of the same company is called out and not
    benchmarked.'
  n_train:
    min: 41189
    max: 75959
  n_test:
    min: 2723
    max: 3857
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    dataset_pure_feature_value: 'Early fiscal years (1999-2002, 99.6-99.9% No) and
      large sectors (Services and SIC major groups 73, 38, 49, 80 and 50, about 99.5%
      No) against a base rate of 99.2%: year and sector base-rate effects, not leaks
      (review panel, 2026-11-25).'
decisions:
- Decimal points restored
- Label on the last fiscal year of a failed company
---

# american_companies_bankruptcy

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `bankruptcy_next_year`, scored with `roc_auc` on temporal splits by `fyear` (one step is a year). 78,682 rows and 21 features. Source: GitHub (2022).

Built as `01a272c1-13a1-7f47-b75b-d0baf9eec32d` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a US listed company file for Chapter 7 or Chapter 11 bankruptcy in the year after this annual statement?

**Use case.** A lender or investor assesses a listed company's credit risk from its latest annual statement, to decide whether to lend to it, hold it or price its debt, before a filing in the next year.

**One row.** One fiscal year of one company listed on the NYSE or NASDAQ, 1999 to 2018 (78,682 firm-years of 8,971 anonymised companies).

**Predicted.** Whether the company files for bankruptcy in the year after the statement: the last fiscal year of a company that failed is Yes (609, 0.77%), every other year No.

**Known at prediction time.** The statement's 17 items (assets, liabilities, debt, revenue, costs, earnings, retained earnings, market capitalisation), its fiscal year, the company's anonymised id and its industry (SIC division and major group).

**What the test data stands for.** Nine later fiscal years from 2008 to 2018 (not 2009 and 2017), each tested on its own and trained on every earlier year, whose labels are all known by then; most test companies have earlier years in training.

**Our changes to the source.** We restored the decimal points the current release lost, named the columns by the source's split files, dropped net sales (a copy of revenue), and moved the bankruptcy label from every year of a failed company to its last year, as the source defines it.

> **Use case fit: approximate (a stand-in with a known gap).** The source names credit risk assessment one year ahead, and the rows are the statements a lender reads. Approximate: no filing dates ship, so the one-year horizon cannot be verified, and a company that leaves in distress stays No; the inputs are accounting items only, of a firm set fixed by earlier papers.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/american_companies_bankruptcy.md`](../../../../curation/records/american_companies_bankruptcy.md)
- The original source: <https://github.com/sowide/bankruptcy_dataset>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/american_companies_bankruptcy/`. To get them:

```text
mkdir -p local-data-warehouse/american_companies_bankruptcy && cd local-data-warehouse/american_companies_bankruptcy
# the current release (commit 279e4275, 2024-04-10): decimal points lost, columns reordered, SIC columns added
wget -O american_bankruptcy_dataset.csv https://raw.githubusercontent.com/sowide/bankruptcy_dataset/279e4275101e5df7a39e8e6b3179b66c442557f3/american_bankruptcy_dataset.csv
# the first release (commit 7f56a80b, 2022-07-26): the same values with their decimal points, no SIC columns
wget -O american_bankruptcy_dataset_2022.csv https://raw.githubusercontent.com/sowide/bankruptcy_dataset/7f56a80b73c2f32582fcc01d28acb6adc665ae40/american_bankruptcy_dataset.csv
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `american_bankruptcy_dataset.csv` | GitHub publication | 12,395,824 |  | `d64ed85ae786d751` |
| `american_bankruptcy_dataset_2022.csv` | GitHub publication | 13,196,887 |  | `1aff805af8d2f436` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/american_companies_bankruptcy   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/american_companies_bankruptcy   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GitHub: https://github.com/sowide/bankruptcy_dataset |
| year | 2022 |
| domain | finance |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | lombardo2022machine |
| rows x columns | 78,682 x 22 |
| task.target | bankruptcy_next_year |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | bankruptcy_next_year |
| task.time_on | fyear |
| task.time_unit | years |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | AUC (area under the ROC curve), the paper's model selection criterion (Sections 6 to 8) |
| reference | https://doi.org/10.3390/fi14080244 |
| definition | area under the ROC curve |

<details>
<summary>Feature types: 4 categorical, 0 string, 0 datetime</summary>

- categorical (4): `company`, `Division`, `MajorGroup`, `bankruptcy_next_year`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{lombardo2022machine,
  title={Machine Learning for Bankruptcy Prediction in the American Stock Market: Dataset and Benchmarks},
  author={Lombardo, Gianfranco and Pellegrino, Mattia and Adosoglou, George and Cagnoni, Stefano and Pardalos, Panos M. and Poggi, Agostino},
  journal={Future Internet},
  volume={14},
  number={8},
  pages={244},
  year={2022},
  publisher={MDPI},
  doi={10.3390/fi14080244}
}
```

</details>

## Sample rows

The first 5 of 78,682 rows of the final frame (the oldest rows: the frame is sorted by `fyear`); 12 of 22 columns, the target first. Cells are cut at 40 characters.

| bankruptcy_next_year | company | fyear | Division | MajorGroup | current_assets | total_assets | cost_of_goods_sold | total_long_term_debt | depreciation_and_amortization | ebit | ebitda |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | C_3676 | 1999 | Manufacturing | 39 | 4.005 | 7.141 | 10.506 | 0 | 0.836 | -1.123 | -0.287 |
| No | C_2559 | 1999 | Services | 73 | 4.44 | 6.159 | 4.221 | 0 | 0.419 | 1.276 | 1.695 |
| No | C_5929 | 1999 | Retail Trade | 55 | 729.587 | 1035.65 | 609.412 | 613.9 | 28.768 | 117.035 | 145.803 |
| No | C_3982 | 1999 | Services | 70 | 134.652 | 525.817 | 221.969 | 533.92 | 14.163 | 49.28 | 63.443 |
| No | C_2242 | 1999 | Manufacturing | 36 | 13.453 | 18.119 | 16.996 | 0 | 0.505 | 4.84 | 5.345 |

## Curation notes

We start with `american_bankruptcy_dataset.csv` of GitHub sowide/bankruptcy_dataset at commit 279e4275 (April 2024), the data of Lombardo et al., Future Internet 14(8):244, 2022, and check its values against the same file at commit 7f56a80b (July 2022, published with the paper).

- Files: the definition reads the current CSV (the values, and the SIC columns `Division` and `MajorGroup`, which only it has) and the July 2022 CSV (only to check the repair below). Left out: `dataset_paper.zip`, the split files of the later multimodal paper (Lombardo et al., IEEE Access 2024: one row per company with three years of items and the text of 10-K Items 1, 5 and 7; train 2001-2014, validation 2015, test 2016-2018), another task on a subset of these firm-years; it served to check the repair, the column names and the label (measured 2026-11-25, below). `README.md` and `LICENSE.md` hold no data.
- Decimal points (`Data Quality Issue`, PROV-13): in the current CSV 914,068 of the 1,416,276 item cells (64%) lost their decimal point (C_1's total assets read 740998 in 1999 and 701.854 in 2000). Every item token without a point is divided by 1,000 (`repair_decimal_points`, on the file read as text). `_clean` asserts that the repaired values equal the July 2022 CSV in every cell, row for row, so the repair restores the published values exactly; before it, 29% to 87% of each column's cells matched. The split files agree: 6,170 of their 6,170 firm-years are found after the repair, 972 before (measured 2026-11-25).
- Column names: the current CSV reorders the columns, so the paper's Table 2 and the Kaggle copy's names (X1 current assets, X2 cost of goods sold, X3 depreciation and amortization, X4 EBITDA, ...) are wrong for it: under them EBIT plus D&A equals EBITDA in 0.01% of rows. Table 2 names the July 2022 CSV correctly (`ITEMS_2022`), and the split files' header order names the current one (`ITEMS`); the two agree column for column. After the repair EBIT + D&A = EBITDA, cost of goods sold + gross profit = revenue, current assets <= total assets and current liabilities <= total liabilities hold in all but 3, 2, 1 and 2 rows (99.996% or more; measured 2026-11-25). `ebitda` (EBIT + D&A), `gross_profit` (revenue - cost of goods sold) and `total_operating_expenses` (revenue - EBITDA, off in 4 rows) are derived columns, kept: unlike `net_sales` they are not copies. The source states no currency unit.
- Dropped: `net_sales` (X17), equal to `total_revenue` (X14) in every row of both releases.
- Label (USE-5): both releases mark all 5,220 rows of the 609 failed companies `failed`, while the paper (Section 3) labels "the fiscal year before the chapter filing as 'bankruptcy' (1) for the next year. Otherwise, the company is considered healthy (0)". The target is Yes on a failed company's last fiscal year only: 609 events (0.77%). Per fiscal year they equal the paper's Table 1 counts of bankrupt firms one year later (58 in fiscal 2008 against 58 in Table 1's 2009; 36 in fiscal 2018 against 36 in 2019). The split files agree: 496 of their 502 failed rows found in the main file are a failed company's last year, none an earlier year (measured 2026-11-25). With the label as published, every year of a failed company, grouped ROC AUC falls to about 0.70 (LightGBM, measured 2026-11-25).
- Note: the label means "bankruptcy while listed". A company that leaves the panel for any other reason (acquired, delisted, gone private; 5,675 of the 8,362 never-failed companies end before 2018) stays No, also when it left in distress and filed later. Such exits look like distress: among the No rows of the test periods 2015-2018, 2012-2014 and 2009-2011, the last year of an early exit ranks above the other No rows (ROC AUC 0.60, 0.64 and 0.58, untuned LightGBM) and makes up 11%, 19% and 13% of the top 1% of scores against about 7% of all rows (measured 2026-11-25). This is label noise every model meets alike, not a leak.
- Note: the data has no filing dates, so a failed company whose last statement came more than a year before its filing is labelled on that last statement all the same, and for a filing soon after a fiscal year end the last statement may have been published after the filing. Neither can be checked here. A statement published after a filing would move liabilities subject to compromise out of current and long-term debt; the share of liabilities in neither stays flat on the Yes rows (median 0.060, against 0.066 the year before and 0.052 for companies that left for other reasons; measured 2026-11-25), so no sign of it shows.
- `company` (the source's `company_name`): the anonymised company id (`C_1` to `C_8971`, numbered roughly by first year, Spearman 0.49 with it per company), shipped as a categorical input (curator, 2026-11-25): a lender knows which company a statement belongs to and has scored its earlier statements, so the id is known at the prediction point, as duolingo_spaced_repetition_recall_1m keeps its learner id. Added to untuned LightGBM it changed ROC AUC by +0.002 on average over the nine windows (better on 5 of 9; measured 2026-11-25). A company new to a test year has an unseen level. Dropped: `status_label`, the source of the target.
- `fyear` is the fiscal year: the time column and a feature (the actor knows the year of the statement it scores). `Division` is decoded from the SIC letter into the division's name (SIC Manual 1987, `SIC_DIVISIONS`); every major group lies in its division's range. `MajorGroup`, the two-digit SIC major group (73 codes), is categorical: a code, not a quantity. Both SIC columns arrived with the 2024 release and are constant within each of the 8,971 companies: one lookup per company at extraction, not the industry of each year (LEAK-10). No mechanism ties a change of industry to bankruptcy, so they stay, with this note, as registry attributes stayed in tunisian_fraud_detection_challenge.
- Anomaly: a few items are negative where an amount cannot be (current assets in 6 rows, cost of goods sold in 6, total revenue in 13); kept as recorded, since the source documents no correction.
- Selection: the firm set is the one of the authors' earlier 10-K papers ("we consider the same companies used in [6,37] since this set of firms has been proved to be a fair approximation of the American stock market for each year", Section 3), and the paper says the bankruptcy rate "can be underestimated due to the exclusion of some companies in the past because of their small market capitalization". The panel shrinks from 5,308 firms in 1999 to 2,723 in 2018, and few new listings enter late (87 in 2017, 47 in 2018). Fiscal years 1999 to 2002, the dot-com bust, when bankruptcies of US listed companies peaked, hold only 3, 7, 10 and 17 events; they sit on training sides only. The README and the paper count 8,262 companies, the CSV 8,971 ids; the difference is not explained. The record carries `Selection Bias` for this (as polish_companies_bankruptcy).
- Class-dependent recording checked and absent (LEAK-39): label-free recording markers (cells without a point, `.0` endings, zeros, whole numbers) reach grouped ROC AUC 0.538 alone and add nothing to the 17 items (0.858 against 0.857; measured 2026-11-25). Both classes come from one file of one extraction.
- No duplicate company-years and no duplicate rows. 710 companies miss a year between their first and last.
- Metric: ROC AUC, the paper's selection criterion (Section 8: "we compared all the models in terms of the AUC, and we identified the best model for both tasks using this metric. This metric was chosen for two reasons: first, due to the imbalance test set, but also because it is most commonly used in literature for this task"). The paper also questions it: a regulatory body "should not blindly trust the AUC value ... they should design and compare the ML models using the macro-F1 score and then the AUC" (Section 8.1), and "computing precision, recall for the single classes, and the macro-F1 score would better define the models' performance" (Section 9). It fixes no threshold, so a hard-label metric cannot be declared and ROC AUC stays (MET-5, MET-6). The paper scored about one sample per company of its test period (Table 4: 105 positives of 3,345 samples, 3.1%), we score every firm-year (2,723 to 3,857 a window, 0.6% to 1.5% positive), since the lender re-scores each statement: the paper's AUCs (best test 0.861) are not comparable with scores on this task.
- Potential leak, kept on purpose (LEAK-9, an evaluation leak): a Yes row is a failed company's last row, so every row whose company has a row in the next fiscal year is No, and the shipped file holds the next year of every test year but 2018. With the company ids, which ship as `company`, "no row in the next year" alone scores ROC AUC 0.94 to 0.97 in each of the windows 2008 to 2017 for a method that reads the whole file; without ids, linking a row to its successor from the features (nearest neighbour within the major group) lifted mean ROC AUC from 0.867 to 0.938 on three-year test windows (+0.035 to +0.115 per window; measured 2026-11-25). Inside a split nothing leaks: a method gets the training rows (every earlier year) and the one test year, so a test row's successor never reaches it; the channel is open only to a method that reads the whole shipped file. Each test row is predicted from the training rows and its own features only; no feature or model step may use other rows of the file, and a method that reads another row of the same company is called out and not benchmarked (as for loan_default_prediction_imperial_college and spanish_motor_insurance_coverage_level_2022_2024).

## Splits

Expanding-window temporal splits: 9 test window(s) of 1 time value, starting at 2018, 2016, 2015, 2014, 2013, 2012, 2011, 2010, 2008, newest first; train is all earlier data. The test windows by `fyear`, as listed: 2018 (2,723 test, 75,959 train rows); 2016 (3,191 test, 69,754 train rows); 2015 (3,354 test, 66,400 train rows); 2014 (3,504 test, 62,896 train rows); 2013 (3,484 test, 59,412 train rows); 2012 (3,485 test, 55,927 train rows); 2011 (3,513 test, 52,414 train rows); 2010 (3,625 test, 48,789 train rows); 2008 (3,857 test, 41,189 train rows).

Nine one-year test windows, newest first: the fiscal years 2018, 2016, 2015, 2014, 2013, 2012, 2011, 2010 and 2008, each trained on every earlier fiscal year, with no gap. They hold 2,723 (2018), 3,191, 3,354, 3,504, 3,484, 3,485, 3,513, 3,625 and 3,857 (2008) firm-years with 36, 29, 33, 33, 28, 26, 25, 35 and 58 bankruptcies; the training sides hold 96.5% down to 52.3% of the 78,682 rows. The count is the 9 splits an IID split of 78,682 rows would get (SPLIT-33). Eleven years are eligible (2008 to 2018; 2007 would train on 47.3%, under the half-the-rows floor). The curator kept the first and the last eligible year, 2008 (the recession filings) and 2018, and two of the nine years between them leave: the two with the fewest bankruptcies, 2017 (21) and 2009 (23), whose scores are the noisiest; a rule on event counts, not on any model's score (SPLIT-15). They stay in the training sides of the later windows.

Window length: one fiscal year. The source predicts one year ahead (Section 3: "predict bankruptcy at least one year before it happens") and names no refit cadence; statements are annual, so a lender refits once a year (our assumption, for the curator's sign-off), as in the other yearly panels (spanish_homeowners_motor_insurance_2010_2014, wisconsin_local_government_property_insurance_fund). Few events in a window (21 to 58) are part of the task, not a reason for wider windows (TP-9): SPLIT-14 counts the scored rows, and each window holds over 2,700. The source's own split (Sections 3 and 6: "We used data from 1999 until 2011 for training, data from 2012 until 2014 for validation and model comparison, and the remaining years from 2015 to 2018 as a test-set") is one temporal cut, not a refit cadence.

No gap (SPLIT-10): the outcome horizon is fixed (a filing in the year after the statement) and every label is final at release, so the newest training year's labels are known before the statements of the test year are filed, and no training label is selected by its outcome. SPLIT-9's shortcut through a company's own label cannot arise: a training Yes is a company's last year, so that company has no test row. Measured at equal training size (untuned LightGBM, 3 seeds, the no-gap training side subsampled to the gapped size), the newest training year adds +0.007 ROC AUC on average over 2009-2018 (0.912 against 0.905; per window -0.013 to +0.044), no sign of a shortcut. The one residue: fiscal years that do not end in December, whose next-year filings may run past the next statements; the data carry no month, so it cannot be measured. Dropping the gap makes fiscal 2008, the recession filings of 2009 (58 events, 1.5%), an ordinary window at 52.3%.

Companies recur: 92% to 98% of each test year's firm-years, and 301 of the windows' 303 bankruptcies, are of companies with earlier years on the training side. The use case scores listed companies a lender has seen before as well as new ones, and the company id ships as an input (`company`), so a method can learn a company's own level from its earlier years; seen and new companies scored alike on the earlier test period 2015-2018 (ROC AUC 0.910 against 0.908).

Protocol (LEAK-9): a test row's next fiscal year of the same company is in the file for every test year but 2018, and having one means No (ROC AUC 0.94 to 0.97 through the shipped `company` id; recovered in part from the features alone). Inside a split the next year is never present; the channel is open only to a method that reads the whole file. Each test row is predicted from the training rows and its own features only; no feature or model step may use other rows of the file, and a method that reads another row of the same company is called out and not benchmarked.

9 repeat(s) x 1 fold(s) with seed 4267; train 41,189 to 75,959 rows, test 2,723 to 3,857 rows. Prediction horizon: 1 years.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 75959 | 2723 | 1999 | 2017 | 2018 | 2018 |
| 1 | 0 | 69754 | 3191 | 1999 | 2015 | 2016 | 2016 |
| 2 | 0 | 66400 | 3354 | 1999 | 2014 | 2015 | 2015 |
| 3 | 0 | 62896 | 3504 | 1999 | 2013 | 2014 | 2014 |
| 4 | 0 | 59412 | 3484 | 1999 | 2012 | 2013 | 2013 |
| 5 | 0 | 55927 | 3485 | 1999 | 2011 | 2012 | 2012 |
| 6 | 0 | 52414 | 3513 | 1999 | 2010 | 2011 | 2011 |
| 7 | 0 | 48789 | 3625 | 1999 | 2009 | 2010 | 2010 |
| 8 | 0 | 41189 | 3857 | 1999 | 2007 | 2008 | 2008 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows american_companies_bankruptcy`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | 2018 - 2018 (years) | 2723 | 0.965 | Yes 1.3% (about 36) | Yes 0.7% (about 509) | 0.238 | retained_earnings (0.24), ebitda (0.17), net_income (0.17) | 0.0173 |
| 1 | 2016 - 2016 (years) | 3191 | 0.887 | Yes 0.9% (about 29) | Yes 0.7% (about 516) | 0.147 | retained_earnings (0.15), total_long_term_debt (0.10), ebitda (0.10) | 0.0486 |
| 2 | 2015 - 2015 (years) | 3354 | 0.844 | Yes 1.0% (about 33) | Yes 0.7% (about 485) | 0.131 | retained_earnings (0.13), gross_profit (0.12), ebitda (0.11) | 0.0534 |
| 3 | 2014 - 2014 (years) | 3504 | 0.799 | Yes 0.9% (about 33) | Yes 0.7% (about 453) | 0.11 | retained_earnings (0.11), market_value (0.10), gross_profit (0.10) | 0.0756 |
| 4 | 2013 - 2013 (years) | 3484 | 0.755 | Yes 0.8% (about 28) | Yes 0.7% (about 434) | 0.107 | market_value (0.11), current_assets (0.09), retained_earnings (0.08) | 0.0741 |
| 5 | 2012 - 2012 (years) | 3485 | 0.711 | Yes 0.7% (about 26) | Yes 0.7% (about 403) | 0.078 | current_assets (0.08), gross_profit (0.07), total_assets (0.07) | 0.0749 |
| 6 | 2011 - 2011 (years) | 3513 | 0.666 | Yes 0.7% (about 25) | Yes 0.7% (about 367) | 0.076 | net_income (0.08), ebit (0.07), retained_earnings (0.07) | 0.0609 |
| 7 | 2010 - 2010 (years) | 3625 | 0.62 | Yes 1.0% (about 35) | Yes 0.7% (about 327) | 0.064 | retained_earnings (0.06), net_income (0.06), ebitda (0.05) | 0.0524 |
| 8 | 2008 - 2008 (years) | 3857 | 0.523 | Yes 1.5% (about 58) | Yes 0.6% (about 253) | 0.066 | retained_earnings (0.07), net_income (0.07), gross_profit (0.04) | 0.0394 |

## Decisions

### 1. Decimal points restored

Item tokens without a decimal point are divided by 1,000; after that every cell equals the July 2022 release (asserted in `_clean`).

| column | cells without a point | share equal to the 2022 release before the repair |
|---|---|---|
| current_assets | 55705 | 0.292 |
| total_assets | 55365 | 0.296 |
| cost_of_goods_sold | 55214 | 0.298 |
| total_long_term_debt | 35552 | 0.548 |
| depreciation_and_amortization | 52861 | 0.328 |
| ebit | 55594 | 0.293 |
| ebitda | 55644 | 0.293 |
| gross_profit | 55477 | 0.295 |
| inventory | 40360 | 0.487 |
| total_current_liabilities | 55497 | 0.295 |
| net_income | 55336 | 0.297 |
| retained_earnings | 55739 | 0.292 |
| total_receivables | 53636 | 0.318 |
| total_revenue | 55246 | 0.298 |
| market_value | 10518 | 0.866 |
| total_liabilities | 55560 | 0.294 |
| net_sales | 55246 | 0.298 |
| total_operating_expenses | 55518 | 0.294 |

### 2. Label on the last fiscal year of a failed company

The CSV marks every year of a failed company; the source labels the year before the filing. The target per fiscal year equals the paper's Table 1 one year later.

| fiscal year | rows marked failed | target Yes |
|---|---|---|
| 1999 | 380 | 3 |
| 2000 | 404 | 7 |
| 2001 | 414 | 10 |
| 2002 | 414 | 17 |
| 2003 | 415 | 29 |
| 2004 | 404 | 46 |
| 2005 | 379 | 40 |
| 2006 | 366 | 51 |
| 2007 | 336 | 59 |
| 2008 | 284 | 58 |
| 2009 | 234 | 23 |
| 2010 | 218 | 35 |
| 2011 | 194 | 25 |
| 2012 | 182 | 26 |
| 2013 | 167 | 28 |
| 2014 | 142 | 33 |
| 2015 | 111 | 33 |
| 2016 | 83 | 29 |
| 2017 | 57 | 21 |
| 2018 | 36 | 36 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `dataset_pure_feature_value`: Early fiscal years (1999-2002, 99.6-99.9% No) and large sectors (Services and SIC major groups 73, 38, 49, 80 and 50, about 99.5% No) against a base rate of 99.2%: year and sector base-rate effects, not leaks (review panel, 2026-11-25).

## Data checks

### Feature summary

<details>
<summary>Show the table (22 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| company | category | 0 | 0 | 8971 | C_956, C_1012, C_999, C_969, C_10, C_966, C_1000, C_1001, C_1002, C_1003 |
| Division | category | 0 | 0 | 10 | Manufacturing, Services, Transportation, Communications, Electric, Gas and Sani… |
| MajorGroup | category | 0 | 0 | 73 | 73, 28, 36, 38, 35, 13, 49, 48, 37, 20 |
| bankruptcy_next_year | category | 0 | 0 | 2 | No, Yes |
| current_assets | float64 | 0 | 0 | 65895 | 0.002, 0.001, 0.003, 0.015, 0.024, 0.014, 0.008, 0.031, 0.037, 0.009 |
| total_assets | float64 | 0 | 0 | 71521 | 0.001, 0.002, 0.015, 0.02, 0.617, 0.025, 0.09, 0.027, 0.005, 0.14 |
| cost_of_goods_sold | float64 | 0 | 0 | 65690 | 0.0, 0.002, 0.005, 0.001, 0.006, 0.008, 0.009, 0.017, 0.023, 0.02 |
| total_long_term_debt | float64 | 0 | 0 | 39741 | 0.0, 150.0, 200.0, 100.0, 0.006, 0.013, 0.003, 10.0, 0.008, 0.005 |
| depreciation_and_amortization | float64 | 0 | 0 | 36010 | 0.0, 0.001, 0.002, 0.003, 0.005, 0.006, 0.009, 0.004, 0.008, 0.014 |
| ebit | float64 | 0 | 0 | 56949 | -0.608, -0.719, -1.1, -0.097, -0.04, -0.14, -0.778, -0.098, -0.001, 0.016 |
| ebitda | float64 | 0 | 0 | 59060 | -0.075, 0.4, -0.262, -0.141, -0.102, -0.266, -0.309, -0.13, -0.093, -0.307 |
| gross_profit | float64 | 0 | 0 | 64952 | 0.002, 0.011, 0.0, 0.001, 0.008, 0.016, 0.007, 0.006, 0.004, 0.01 |
| inventory | float64 | 0 | 0 | 38898 | 0.0, 0.002, 0.004, 0.007, 0.003, 0.001, 0.006, 0.019, 0.018, 0.011 |
| total_current_liabilities | float64 | 0 | 0 | 58685 | 0.507, 1.228, 1.36, 2.255, 0.694, 2.282, 0.65, 0.989, 0.774, 0.768 |
| net_income | float64 | 0 | 0 | 55550 | 0.024, 0.392, -0.257, -0.138, 0.162, -0.216, 0.082, -0.945, 1.004, 1.034 |
| retained_earnings | float64 | 0 | 0 | 72062 | 1.174, -1.246, -6.647, -18.0, 1557.0, -3.425, 114.0, -4.302, 204.0, -4.051 |
| total_receivables | float64 | 0 | 0 | 49577 | 0.0, 0.001, 0.002, 0.004, 0.003, 0.006, 0.005, 0.008, 0.009, 0.007 |
| total_revenue | float64 | 0 | 0 | 68596 | 0.002, 0.003, 0.001, 0.005, 0.019, 0.004, 0.006, 0.1, 0.02, 0.015 |
| market_value | float64 | 0 | 0 | 77580 | 0.3058, 10.905, 3.0938, 3.0, 0.0007, 0.3445, 10.8066, 16.32, 39.528, 9.0825 |
| total_liabilities | float64 | 0 | 0 | 64640 | 0.621, 0.507, 0.653, 5.937, 4.818, 0.593, 0.71, 1.761, 3.018, 0.272 |
| total_operating_expenses | float64 | 0 | 0 | 70840 | 0.982, 1.511, 1.516, 8.424, 4.695, 1.429, 1.565, 0.643, 0.147, 3.939 |
| fyear | int64 | 0 | 0 | 20 | 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008 |

</details>

### Target distribution

| bankruptcy_next_year | count | pct |
|---|---|---|
| No | 78073 | 99.23 |
| Yes | 609 | 0.77 |

### Numeric features

<details>
<summary>Show the table (18 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| fyear | 78682 | 2007.51 | 5.74277 | 1999 | 2018 |
| current_assets | 78682 | 880.362 | 3928.56 | -7.76 | 169662 |
| total_assets | 78682 | 2867.11 | 12917.9 | 0.001 | 531864 |
| cost_of_goods_sold | 78682 | 1594.53 | 8930.48 | -366.645 | 374623 |
| total_long_term_debt | 78682 | 722.484 | 3242.17 | -0.023 | 166250 |
| depreciation_and_amortization | 78682 | 121.234 | 652.377 | 0 | 28430 |
| ebit | 78682 | 255.525 | 1494.64 | -25913 | 71230 |
| ebitda | 78682 | 376.759 | 2012.02 | -21913 | 81730 |
| gross_profit | 78682 | 769.491 | 3774.7 | -21536 | 137106 |
| inventory | 78682 | 201.606 | 1060.77 | 0 | 62567 |
| total_current_liabilities | 78682 | 610.072 | 2938.39 | 0.001 | 116866 |
| net_income | 78682 | 129.382 | 1265.53 | -98696 | 104821 |
| retained_earnings | 78682 | 532.467 | 6369.16 | -102362 | 402089 |
| total_receivables | 78682 | 286.833 | 1335.98 | -0.006 | 65812 |
| total_revenue | 78682 | 2364.02 | 11950.1 | -1965 | 511729 |
| market_value | 78682 | 3414.35 | 18414.1 | 0.0001 | 1.07339e+06 |
| total_liabilities | 78682 | 1773.56 | 8053.68 | 0.001 | 337980 |
| total_operating_expenses | 78682 | 1987.26 | 10419.6 | -317.197 | 481580 |

</details>

### Categorical features

<details>
<summary>Show the table (17 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| Division | 1 | Manufacturing | 38384 | 48.78 |
| Division | 2 | Services | 17148 | 21.79 |
| Division | 3 | Transportation, Communications, Electric, Gas and Sanitary Services | 7203 | 9.15 |
| Division | 4 | Retail Trade | 5695 | 7.24 |
| Division | 5 | Mining | 4181 | 5.31 |
| MajorGroup | 1 | 73 | 11186 | 14.22 |
| MajorGroup | 2 | 28 | 8458 | 10.75 |
| MajorGroup | 3 | 36 | 7113 | 9.04 |
| MajorGroup | 4 | 38 | 6430 | 8.17 |
| MajorGroup | 5 | 35 | 4560 | 5.8 |
| bankruptcy_next_year | 1 | No | 78073 | 99.23 |
| bankruptcy_next_year | 2 | Yes | 609 | 0.77 |
| company | 1 | C_956 | 20 | 0.03 |
| company | 2 | C_1012 | 20 | 0.03 |
| company | 3 | C_999 | 20 | 0.03 |
| company | 4 | C_969 | 20 | 0.03 |
| company | 5 | C_10 | 20 | 0.03 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a272c1-13a1-7f47-b75b-d0baf9eec32d |
| checksum | v2:c1cdad1cb6138d890b9acf031aef1c15071ab5388418bc8edbf6ad373b03829e |
| built_at | 2026-12-14T04:13:12+00:00 |
| path | american_companies_bankruptcy/01a272c1-13a1-7f47-b75b-d0baf9eec32d |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
