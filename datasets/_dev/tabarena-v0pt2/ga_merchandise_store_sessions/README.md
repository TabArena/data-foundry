---
report_format: data-foundry-report-v2
unique_name: ga_merchandise_store_sessions
container_format: 2
checksum: v2:05ff3cbc4e36e5915ecaa666a5551cf29d5c4966f6585b8292c68970e2fa41f4
build:
  uuid: 01a27692-f6d8-7a98-823f-5360ce71b7d9
  checksum: v2:05ff3cbc4e36e5915ecaa666a5551cf29d5c4966f6585b8292c68970e2fa41f4
  built_at: '2026-12-14T22:01:18+00:00'
  path: ga_merchandise_store_sessions/01a27692-f6d8-7a98-823f-5360ce71b7d9
  data_foundry_version: 0.0.5
  git_sha: 740c5653a0e5519511b944ccd624f89652ce1712
  libraries:
    python: 3.12.3
    pandas: 2.3.3
    numpy: 2.1.3
    pyarrow: 20.0.0
    scikit-learn: 1.7.2
    polars: 1.41.1
build_stale: false
raw_files:
  ga_sessions_cut.csv: 2190a1e885f8b075751c88938bf4792b5dae7e55360415fd1621b4b162fd2a8e
data:
  n_rows: 305819
  n_features: 34
  dtypes:
    category: 11
    datetime64[ns]: 1
    float64: 2
    int64: 21
  n_test_dataset_rows: null
task:
  target: purchase
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: purchase
  time_on: visit_start
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 8
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: months
  time_gap: 1
  time_gap_unit: days
  reason: 'Eight test windows, each one calendar month from December 2016 to July
    2017, each trained on the visits that

    started at least one day before it (an expanding train side). The window is a
    month because the store is

    assumed to refit its model monthly and score the visits of the month after (the
    source names no task,

    horizon or refit cadence). Gap (SPLIT-10, Andrej, 2026-11-25, as on fugaku_hpc_job_failure_1m):
    one day, the

    lag between building a model and applying it; the label alone needs none, as it
    is known when the visit

    ends, within the day. So each window''s training side lacks the previous month''s
    last day (424 to 1,320

    visits; later windows train on it). The windows and their train shares of the
    305,819 visits: July 25,115 test visits (train

    91.5%), June 22,577 (84.1%), May 24,556 (76.2%), April 22,530 (68.8%), March 23,691
    (61.0%), February

    21,919 (53.8%), January 24,276 (46.0%) and December 30,716 (35.7%). January and
    December train on less

    than half the visits: the curator''s exception (Andrej, 2026-11-25, SPLIT-14),
    to test the holiday season,

    December''s buy rate of 4.5% and its most visits of the year, which the newer
    months lack, and to come

    closer to the target count, as on the earlier exceptions. December trains on four
    months, before the

    traffic drop from about 950-990 visits a day in November and December 2016 to
    about 780 from January

    2017, a change of unknown cause (Google''s sampling or real) the windows test
    across. The buy rate of the

    test months moves from 2.9% (January) to 4.5% (December and May). The target for
    an IID split of 305,819

    visits is 9 splits (SPLIT-33); November 2016 would train on less than the 30%
    floor, so the count is 8.

    The sample''s last table, 2017-08-01 (959 visits), is dropped on purpose: one
    day is no month, and merging

    it into July would bend July''s window. Protocol (LEAK-9): 14.2% to 18.3% of a
    test month''s visits have a

    later visit by the same visitor in that month, whose features (among them `previous_purchases`)
    can give

    the earlier visit''s purchase away; each test visit is predicted from the training
    rows and its own

    features only, and no feature or model step may use other test rows.'
  n_train:
    min: 109119
    max: 279837
  n_test:
    min: 21919
    max: 30716
bundle_checks:
  ok: true
  errors: []
  warnings:
  - dataset_pure_feature_value
  - meta_license_unknown
  infos:
  - splits_feature_rare_rate_shift
  accepted:
    splits_train_under_half: 'The curator''s exception for this dataset (Andrej, 2026-11-25):
      January 2017 trains on 46.0% and December 2016 on 35.7% of the visits (one-day
      gap), added to test the holiday season the newer months lack and to come closer
      to the target of 9 windows, as on the earlier exceptions.'
    splits_dimensions_off_protocol: '8 windows against a target of 9 (Andrej, 2026-11-25):
      November 2016 would train on 26.2% of the visits, under the 30% floor, so the
      eight months December 2016 to July 2017 are all the sample holds.'
decisions: []
---

# ga_merchandise_store_sessions

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `purchase`, scored with `roc_auc` on temporal splits by `visit_start`. 305,819 rows and 34 features. Source: Other (2018).

Built as `01a27692-f6d8-7a98-823f-5360ce71b7d9` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a visit to Google's online merchandise store, seen up to its third page, end in a purchase?

**Use case.** At a visitor's third pageview, before any checkout step, the store's site estimates whether the visit will buy, to decide whether to intervene (an offer or a chat prompt).

**One row.** One visit to the Google Merchandise Store that reaches a third pageview with no checkout step before it, August 2016 to July 2017 (305,819 visits of 240,212 visitors; Google's obfuscated GA360 sample).

**Predicted.** Whether the visit records a transaction after its third pageview (11,392 visits, 3.7%).

**Known at prediction time.** The visit's start time, channel, source and medium, device, browser, operating system, country and visit number; the visitor's earlier visits in the sample (count, purchases before this visit, days since the last); and the first three pages: seconds on site, promotion clicks, quickview clicks and other events, distinct pages, product list clicks and views, cart adds and removes, and the kinds of pages opened.

**What the test data stands for.** Each month from December 2016 to July 2017 is predicted from the visits that started at least a day before it: the store's model, refit monthly, scores the next month's visits.

**Our changes to the source.** We cut each visit at its third pageview and count its hits up to there; the visit's final totals (pageviews, time on site, revenue) are never features. A visit stored as two rows at midnight is one. We add the visitor's earlier visits from the sample, and set the traffic sources the export masks to missing.

> **Use case fit: approximate (a stand-in with a known gap).** A real store's export with its hits in order, so the features end where the site would act; but Google names no task, the third pageview is our choice, the data predicts the purchase, not whether an offer changes it, and masked Referral visits (16% of visits, 44% of buyers) are probably Google's employee store, a hypothesis.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/ga_merchandise_store_sessions.md`](../../../../curation/records/ga_merchandise_store_sessions.md)
- The original source: <https://support.google.com/analytics/answer/7586738>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/ga_merchandise_store_sessions/`. To get them:

```text
The rows are a query of Google's public BigQuery tables, run with the bq tool of the Google Cloud SDK under
any Google Cloud project (BigQuery's free tier covers it; the query scans about 0.37 GB). Save the SQL below as
ga_sessions_cut.sql and pipe it through stdin (its leading comment breaks the argument form):

mkdir -p local-data-warehouse/ga_merchandise_store_sessions
bq query --use_legacy_sql=false --format=csv --max_rows=2000000 < ga_sessions_cut.sql > local-data-warehouse/ga_merchandise_store_sessions/ga_sessions_cut.csv

ga_sessions_cut.sql:

-- One row per visit of the Google Merchandise Store GA360 sample that reaches a 3rd pageview, with the visit's
-- start (traffic source, device, country, visit number), the visitor's earlier visits in the sample, its hits up to
-- and including the 3rd pageview, and the label.
-- A visit stored as two rows (one visitId over two dates, split at midnight) is one visit: its hits in order.
WITH p AS (
  SELECT fullVisitorId AS uid, visitId, date, visitStartTime, visitNumber, channelGrouping,
    trafficSource.source AS src, trafficSource.medium AS medium, IFNULL(trafficSource.isTrueDirect, FALSE) AS true_direct,
    device.deviceCategory AS device, device.browser AS browser, device.operatingSystem AS os,
    geoNetwork.continent AS continent, geoNetwork.subContinent AS subcontinent, geoNetwork.country AS country,
    IFNULL(totals.transactions, 0) AS transactions, hits,
    ROW_NUMBER() OVER (PARTITION BY fullVisitorId, visitId ORDER BY date) AS part,
    COUNT(*) OVER (PARTITION BY fullVisitorId, visitId) AS parts,
    FIRST_VALUE(visitStartTime) OVER (PARTITION BY fullVisitorId, visitId ORDER BY date) AS start0
  FROM `bigquery-public-data.google_analytics_sample.ga_sessions_*`
),
s AS (  -- the visit: its first row's start fields, transactions summed over its rows
  SELECT CONCAT(p.uid, '-', CAST(p.visitId AS STRING)) AS vid, p.uid, MAX(parts) AS parts,
    ARRAY_AGG(STRUCT(date, visitStartTime, visitNumber, channelGrouping, src, medium, true_direct, device, browser, os,
      continent, subcontinent, country) ORDER BY part LIMIT 1)[OFFSET(0)].*,
    SUM(transactions) AS transactions
  FROM p GROUP BY p.uid, p.visitId
),
h AS (  -- every hit of the visit, in order: row, then hit number; time in ms from the visit's start
  SELECT CONCAT(p.uid, '-', CAST(p.visitId AS STRING)) AS vid, p.part, x.hitNumber AS hn,
    (p.visitStartTime - p.start0) * 1000 + x.time AS t, x.type AS typ, LOWER(x.page.pagePath) AS path,
    x.eCommerceAction.action_type AS act, x.transaction.transactionId AS tx, x.eventInfo.eventAction AS eact
  FROM p, UNNEST(p.hits) x
),
o AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY vid ORDER BY part, hn) AS k,
    COUNTIF(typ = 'PAGE') OVER (PARTITION BY vid ORDER BY part, hn ROWS UNBOUNDED PRECEDING) AS pv_so_far
  FROM h
),
cut AS (SELECT vid, MIN(k) AS cut_k FROM o WHERE typ = 'PAGE' AND pv_so_far = 3 GROUP BY vid),
funnel AS (  -- the first checkout hit: a checkout step or purchase action, a transaction, or a checkout page
  SELECT vid, MIN(k) AS f_k FROM o
  WHERE act IN ('5', '6', '8') OR tx IS NOT NULL OR REGEXP_CONTAINS(path, r'yourinfo|payment|revieworder|ordercompleted|checkout')
  GROUP BY vid
),
lab AS (SELECT vid, COUNTIF(tx IS NOT NULL) AS tx_hits, MIN(IF(tx IS NOT NULL, t, NULL)) AS tx_t FROM o GROUP BY vid),
hist AS (  -- the visitor's visits of the sample (all of them, kept or not) that started at least a second earlier
  SELECT vid, COUNT(*) OVER w AS prev_visits, (visitStartTime - MAX(visitStartTime) OVER w) / 86400 AS prev_days
  FROM s WINDOW w AS (PARTITION BY uid ORDER BY visitStartTime RANGE BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING)
),
buys AS (  -- the time of each visit's first transaction hit, in epoch seconds
  SELECT s.uid, s.visitStartTime + lab.tx_t / 1000 AS tx_time FROM s JOIN lab USING (vid) WHERE lab.tx_t IS NOT NULL
),
prev_buy AS (  -- the visitor's earlier visits whose transaction came before this visit started
  SELECT s.vid, COUNT(*) AS prev_purchases FROM s JOIN buys ON buys.uid = s.uid AND buys.tx_time < s.visitStartTime
  GROUP BY s.vid
),
feat AS (  -- the hits up to and including the 3rd pageview
  SELECT o.vid, MIN(o.hn) AS first_hit,
    COUNT(*) AS c_hits, COUNTIF(typ = 'EVENT') AS c_events,
    COUNTIF(typ = 'EVENT' AND eact = 'Promotion Click') AS c_ev_promo,
    COUNTIF(typ = 'EVENT' AND eact = 'Quickview Click') AS c_ev_quickview,
    COUNTIF(typ = 'EVENT' AND IFNULL(eact, '') NOT IN ('Promotion Click', 'Quickview Click')) AS c_ev_other,
    MAX(t) / 1000 AS c_secs, COUNT(DISTINCT path) AS c_paths,
    COUNTIF(act = '1') AS c_list_click, COUNTIF(act = '2') AS c_detail, COUNTIF(act = '3') AS c_add,
    COUNTIF(act = '4') AS c_remove,
    COUNTIF(typ = 'PAGE' AND REGEXP_CONTAINS(path, r'basket')) AS c_basket,
    COUNTIF(typ = 'PAGE' AND REGEXP_CONTAINS(path, r'signin|register|myaccount')) AS c_account,
    COUNTIF(typ = 'PAGE' AND REGEXP_CONTAINS(path, r'^/home$|^/$|^/home\?|^/home-2')) AS c_home,
    COUNTIF(typ = 'PAGE' AND REGEXP_CONTAINS(path, r'apparel|wear|shirt|hat')) AS c_apparel,
    COUNTIF(typ = 'PAGE' AND REGEXP_CONTAINS(path, r'electronics')) AS c_electronics,
    COUNTIF(typ = 'PAGE' AND REGEXP_CONTAINS(path, r'bags')) AS c_bags,
    COUNTIF(typ = 'PAGE' AND REGEXP_CONTAINS(path, r'drinkware|office|accessories|lifestyle')) AS c_other_cat,
    COUNTIF(typ = 'PAGE' AND REGEXP_CONTAINS(path, r'\.axd$|quickview')) AS c_quickview,
    COUNTIF(typ = 'PAGE' AND REGEXP_CONTAINS(path, r'search|shop\+by\+brand|brand')) AS c_search_brand,
    COUNTIF(typ = 'PAGE' AND REGEXP_CONTAINS(path, r'store\.html|asearch|google\+redesign/(?:[^/]+)$')) AS c_listing
  FROM o JOIN cut USING (vid)
  WHERE o.k <= cut.cut_k
  GROUP BY o.vid
)
SELECT s.vid, s.uid, s.parts, s.date, s.visitStartTime, s.visitNumber, s.channelGrouping, s.src, s.medium,
  s.true_direct, s.device, s.browser, s.os, s.continent, s.subcontinent, s.country,
  hist.prev_visits, IFNULL(prev_buy.prev_purchases, 0) AS prev_purchases, hist.prev_days,
  feat.* EXCEPT (vid),
  CAST(s.transactions > 0 AS INT64) AS buy, lab.tx_hits,
  funnel.f_k IS NOT NULL AND funnel.f_k <= cut.cut_k AS funnel_before_cut
FROM s JOIN cut USING (vid) JOIN feat USING (vid) JOIN lab USING (vid) JOIN hist USING (vid)
  LEFT JOIN funnel USING (vid) LEFT JOIN prev_buy USING (vid)
ORDER BY s.vid
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `ga_sessions_cut.csv` | Other publication | 72,598,273 |  | `2190a1e885f8b075` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/ga_merchandise_store_sessions   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/ga_merchandise_store_sessions   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://support.google.com/analytics/answer/7586738 |
| year | 2018 |
| domain | business & marketing |
| license |  |
| data_tags | Non-IID, Temporal, Spatial |
| reference | google2018gasample |
| rows x columns | 305,819 x 35 |
| task.target | purchase |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | purchase |
| task.time_on | visit_start |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | Google's sample defines no task or metric (help page and announcement read 2026-11-25); the Kaggle competition on the same visits scored the RMSE of each visitor's log revenue, another task (google_analytics_customer_revenue_prediction); Sakar et al. 2019, whose in-visit setting the use case follows, report accuracy, TPR, TNR and F1 with no single criterion. roc_auc is the binary fallback. |

<details>
<summary>Feature types: 11 categorical, 0 string, 1 datetime</summary>

- categorical (11): `channel`, `source`, `medium`, `true_direct`, `device`, `browser`, `operating_system`, `continent`, `subcontinent`, `country`, `purchase`
- string (0): none
- datetime (1): `visit_start`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{google2018gasample,
  title = {Google Analytics Sample Dataset for {BigQuery}},
  author = {{Google}},
  year = {2018},
  howpublished = {\url{https://support.google.com/analytics/answer/7586738}},
  note = {BigQuery public dataset bigquery-public-data.google\_analytics\_sample: obfuscated Google Analytics 360 data of the Google Merchandise Store, 2016-08-01 to 2017-08-01}
}
```

</details>

## Sample rows

The first 5 of 305,819 rows of the final frame (the oldest rows: the frame is sorted by `visit_start`); 12 of 35 columns, the target first. Cells are cut at 40 characters.

| purchase | visit_number | channel | source | medium | true_direct | device | browser | operating_system | continent | subcontinent | country |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 1 | Organic Search | google | organic | False | tablet | Amazon Silk | Android | Americas | Northern America | United States |
| No | 1 | Organic Search | google | organic | False | desktop | Chrome | Windows | Americas | Northern America | Canada |
| No | 3 | Organic Search | google | organic | False | mobile | Chrome | Android | Americas | Northern America | United States |
| No | 1 | Direct | (direct) | (none) | True | mobile | Safari | iOS | Europe | Northern Europe | United Kingdom |
| No | 1 | Organic Search | google | organic | False | desktop | Safari | Macintosh | Asia | Southeast Asia | Vietnam |

## Curation notes

We start with ga_sessions_cut.csv, the result of the query in the download notes on Google's GA360 sample of
the Google Merchandise Store (`bigquery-public-data.google_analytics_sample.ga_sessions_*`, one table a day
from 2016-08-01 to 2017-08-01, 903,653 visit rows of 714,167 visitors; queried 2026-11-25).

- Prediction point: the visit's 3rd pageview, before any checkout step. Every feature is the visit's start
  (traffic source, device, browser, operating system, geography, the visitor's visit number), the visitor's
  visits of the sample that started before it, or a count over the visit's hits up to and including that
  pageview, in the order of the hits; nothing recorded after it (LEAK-10). Hit times rise with the hit number in every visit of the sample (measured), so that order is the
  order of time.
- Not shipped: the visit's final totals (`totals.pageviews`, `hits`, `timeOnSite`, `transactions`,
  `transactionRevenue`), which the query reads only for the label. They give the visit's own purchase away:
  on the six test months of the time (February to July 2017) untuned LightGBM reaches ROC AUC 0.977 with them
  (0.936 from the final pageviews alone) against 0.873 at the cut (measured 2026-11-25, before the history
  columns, the masking fix and the eight windows).
- The checkout pattern, settled on the data: every hit with a checkout or purchase action (Enhanced Ecommerce
  action types 5 and 6; 7 and 8 never occur) or a transaction id is on one of four pages, `/yourinfo.html`,
  `/payment.html`, `/revieworder.html` and `/ordercompleted.html` (titled "Checkout Your Information",
  "Payment Method", "Checkout Review" and "Checkout Confirmation"), but one purchase hit on a category page,
  which its transaction id marks. The query flags a visit whose first such hit comes at or before its 3rd
  pageview, and we drop those 234 visits (115 buy): the site acts before checkout. No page a kept visit opens
  before the cut belongs to the funnel: among page paths opened before the cut by at least 50 kept visits,
  the highest buy rate is 27% (an infant apparel quick view), against 94% of the visits that open
  `/ordercompleted.html`, 85% `/revieworder.html`, 65% `/payment.html` and 49% `/yourinfo.html`.
- The label: the visit's transactions (`totals.transactions`, summed over its rows) above 0. It agrees with
  the hits on every kept visit (the visits with a transaction count are the visits with a transaction hit),
  and the funnel filter puts every such hit after the cut.
- Midnight splits: Google Analytics stores a visit that runs over midnight as two rows with one visitId; the
  second row goes on numbering the hits but restarts the clock. The query joins the two rows of each of the
  898 such visits: hits in order (row, then hit number), time from the visit's start, the start fields of the
  first row, transactions summed. Cut row by row, 317 of them appeared twice.
- We drop 2017-08-01 (959 visits), the last table of the sample: one day, not a month.
- Dropped columns: the visit and visitor ids (`vid`, `uid`; Google obfuscated them), the date and the start in
  epoch seconds (the start ships as `visit_start`), the number of stored rows (`parts`), the two checks
  (`tx_hits`, `funnel_before_cut`), `first_hit`, the number of a visit's first stored hit, `c_hits`, which
  is 3 plus `c_events` in every row (up to the cut there are pageviews and events only), and `c_events`,
  which the three event counts split by action.
- Anomaly: 2,264 kept visits (0.7%) start at a later hit than 1, most at hit 2: Google's sample lacks their
  first hit, so the cut falls one pageview later where the missing hit was a pageview. Kept: they buy at
  3.1%, against 3.7% for all visits.
- Anomaly (CLEAN-10): Google's export masks the traffic source of 112,478 visits whose `channel` is not
  Direct: `source` is "(direct)" and `medium` "(none)", while `channel` keeps the true channel. Three
  patterns (measured 2026-11-25): Organic Search and Paid Search are masked by month, 0% in August 2016 and
  March and May 2017, up to 96-97% in November 2016 and 53-56% in June 2017 (organic-search visits buy at
  2.3% masked and 2.4% unmasked); Display is masked in June 2017 only (17%); Referral is masked at 72-84% in
  every month, and these 48,947 visits (16% of all) buy at 10.3% against 1.4% for the referrals with a
  visible source, are 93% from the United States and hold 5,052 of the 11,392 buyers (44%). So the masking
  follows the label within Referral: a referrer the export hides, known when the visit starts and stable
  over the months, which a deployed site would see. That it is Google's employee store
  (`mall.googleplex.com`, absent from all 198 visible sources) is a hypothesis, not checked. We set both
  values to missing where `channel` is not Direct: the deployed site sees the true source, and a Referral
  visit with a missing source still marks the hidden group (untuned LightGBM, 6 windows, 2 seeds: 0.8740
  against 0.8739 as published; dropping `source` and `medium` costs 0.002 and is worse in 5 of 6 windows).
  The masked share still moves by month, so `source` and `medium` stay the start fields that drift most
  against a window's train side (population stability index up to 0.80 in March 2017 with the masked values
  missing, 0.64 as published).
- `visit_start` is the visit's start in the store's time zone (America/Los_Angeles; it gives the sample's
  `date` on every row), a model input and the time key.
- Features built in the query from the hits up to the cut, the counts a store's analyst builds from its hits:
  `promotion_clicks`, `quickview_clicks` and `other_events` (event hits by event action),
  `seconds_on_site` (the time of the last hit up to the cut), `distinct_pages`,
  `product_list_clicks`, `product_detail_views`, `cart_adds` and `cart_removes` (Enhanced Ecommerce action
  types 1 to 4), and pageviews by page path: basket, account (sign-in, register, my account), home, apparel,
  electronics, bags, other categories (drinkware, office, accessories, lifestyle), product pages (`.axd`
  pages and quick views), search and brand, and listings. A path can count in more than one group. The home
  group counts `/home-2`, a home page variant of November 2016 to February 2017 (about 5,400 visits). The site
  stopped opening its top-level category pages (`/google+redesign/bags` and the like, counted as listings)
  in August-September 2016, so listing pageviews fall from 25% of the pageviews before the cut in August
  2016 to 11-14% later.
- Events by action: "Promotion Click" events before the cut are in 5,057-5,962 visits a month from August
  to November 2016, 2,854 in December and none from January 2017 on (the share of visits with any event
  falls from 33% to 13-17%), so they are a column of their own, `promotion_clicks`, and the other events do
  not change meaning; `other_events` holds add to cart, remove from cart, product click, contact-us click
  and unlabelled events (the cart and product clicks also count in the action-type columns). No test month
  after December 2016 has a promotion click, so `promotion_clicks` is the feature that drifts most against
  the train side of January to May 2017 (population stability index 0.73 to 1.34, measured without the gap).
- "(not set)", Google Analytics' empty value, is missing (source 23 visits, medium 45, operating system 976,
  continent, subcontinent and country 331 each).
- Ids and fields: Google obfuscated `fullVisitorId` and removed `clientId`, `adWordsClickInfo` and parts of
  `geoNetwork` ("Not available in demo dataset", the help page); country is set for 99.9% of the visits.
  Whether Google drew the sample at random from the store's traffic is not stated.
- Returning visitors (`Entities: Recur`; SPLIT-13): 32.7% of the visits belong to one of 34,485 visitors
  with several, and 9.3% to 11.8% of a test month's visits (December 2016 to July 2017) come from a visitor
  seen in an earlier month (they buy at 7.2% to 11.4%, against 2.3% to 4.0% for new visitors; 20% to 28%
  after an earlier purchase, February to July 2017). The store knows its returning visitors (its cookie) and
  their visit number, which ships, so they stay; the visitor id does not ship. The model cannot single a visitor out: untuned
  LightGBM scores ROC AUC 0.869 over three random folds and 0.867 over three folds grouped by visitor.
- The visitor's history (USE-10, LEAK-34): the store knows a returning visitor's earlier visits and orders,
  so three columns come from the same `fullVisitorId`'s visits of the sample that started at least a second
  before this one, all of them, kept or not (short visits and the 234 dropped funnel visits count too):
  `previous_visits`, `previous_purchases` (those whose first transaction hit came before this visit
  started) and `days_since_previous_visit` (missing without one). Earlier visits in the same test month
  count: the site knows them when the visit starts. The history starts with the sample in August 2016
  (`visit_number`, the store's own count, reaches 395), so it understates what the store knows: 70% to 74% of
  a test month's visits have no earlier visit in the sample and 96.2% to 97.5% no earlier purchase (December
  2016 to July 2017). Visits with an earlier purchase buy at 17.2%, against 3.3% without. As information, not as the reason: untuned
  LightGBM gains 0.002 to 0.007 ROC AUC with the three columns (mean 0.004, higher on 6 of the 6 windows of
  the time, February to July 2017, 2 seeds) and 0.005 to 0.022 on the visits with an earlier visit (measured
  2026-11-25). The missing
  `days_since_previous_visit` marks a first visit in the sample; its missing indicator alone scores ROC AUC
  0.66 (the leak probe), the new-visitor effect.
- Protocol (LEAK-9, an evaluation leak): 14.2% to 18.3% of each test month's visits (December 2016 to July
  2017) have a later visit by the same visitor in the same month, and those visits buy at 5.4% to 7.2%
  against 2.3% to 4.2%. Reading that later visit through the visitor id adds 0.014 to 0.017 ROC AUC to LightGBM (March, May and July 2017,
  measured before the history columns); about 80% of such pairs can be linked from shipped columns
  (`visit_number` plus one, the same device, browser, operating system and country), and the later visit's
  `previous_purchases` counts this visit's purchase. Chains rebuilt from the shipped columns gained nothing
  before the history columns (0.8761 against 0.8763). Each test visit is predicted from the training rows
  and its own features only; no feature or model step may use other test rows.
- Another task on the same visits: `google_analytics_customer_revenue_prediction` predicts each visitor's
  revenue in a later window (one row per visitor, regression); this task is one row per visit, cut inside
  it, binary (PROV-7). Kaggle's "Google Analytics Customer Revenue Prediction" files are a later copy: v1
  holds the same visits without hits, v2 adds hits and 15 more months (not read here).
- The target (CLEAN-25): "Yes" when the visit buys, the event the metric scores.

## Splits

Expanding-window temporal splits: 8 test window(s) of 1 month, starting at 2017-07-01, 2017-06-01, 2017-05-01, 2017-04-01, 2017-03-01, 2017-02-01, 2017-01-01, 2016-12-01, newest first; train is all earlier data up to a gap of 1 days. The test windows by `visit_start`, as listed: 2017-07-01 to 2017-07-31 (25,115 test, 279,837 train rows); 2017-06-01 to 2017-06-30 (22,577 test, 257,268 train rows); 2017-05-01 to 2017-05-31 (24,556 test, 233,050 train rows); 2017-04-01 to 2017-04-30 (22,530 test, 210,260 train rows); 2017-03-01 to 2017-03-31 (23,691 test, 186,540 train rows); 2017-02-01 to 2017-02-28 (21,919 test, 164,565 train rows); 2017-01-01 to 2017-01-31 (24,276 test, 140,731 train rows); 2016-12-01 to 2016-12-31 (30,716 test, 109,119 train rows).

Eight test windows, each one calendar month from December 2016 to July 2017, each trained on the visits that
started at least one day before it (an expanding train side). The window is a month because the store is
assumed to refit its model monthly and score the visits of the month after (the source names no task,
horizon or refit cadence). Gap (SPLIT-10, Andrej, 2026-11-25, as on fugaku_hpc_job_failure_1m): one day, the
lag between building a model and applying it; the label alone needs none, as it is known when the visit
ends, within the day. So each window's training side lacks the previous month's last day (424 to 1,320
visits; later windows train on it). The windows and their train shares of the 305,819 visits: July 25,115 test visits (train
91.5%), June 22,577 (84.1%), May 24,556 (76.2%), April 22,530 (68.8%), March 23,691 (61.0%), February
21,919 (53.8%), January 24,276 (46.0%) and December 30,716 (35.7%). January and December train on less
than half the visits: the curator's exception (Andrej, 2026-11-25, SPLIT-14), to test the holiday season,
December's buy rate of 4.5% and its most visits of the year, which the newer months lack, and to come
closer to the target count, as on the earlier exceptions. December trains on four months, before the
traffic drop from about 950-990 visits a day in November and December 2016 to about 780 from January
2017, a change of unknown cause (Google's sampling or real) the windows test across. The buy rate of the
test months moves from 2.9% (January) to 4.5% (December and May). The target for an IID split of 305,819
visits is 9 splits (SPLIT-33); November 2016 would train on less than the 30% floor, so the count is 8.
The sample's last table, 2017-08-01 (959 visits), is dropped on purpose: one day is no month, and merging
it into July would bend July's window. Protocol (LEAK-9): 14.2% to 18.3% of a test month's visits have a
later visit by the same visitor in that month, whose features (among them `previous_purchases`) can give
the earlier visit's purchase away; each test visit is predicted from the training rows and its own
features only, and no feature or model step may use other test rows.

8 repeat(s) x 1 fold(s) with seed 4267; train 109,119 to 279,837 rows, test 21,919 to 30,716 rows. Prediction horizon: 1 months. Gap between train and test: 1 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 279837 | 25115 | 2016-08-01 00:04:41 | 2017-06-29 23:56:17 | 2017-07-01 00:00:05 | 2017-07-31 23:54:18 |
| 1 | 0 | 257268 | 22577 | 2016-08-01 00:04:41 | 2017-05-30 23:59:50 | 2017-06-01 00:03:01 | 2017-06-30 23:58:41 |
| 2 | 0 | 233050 | 24556 | 2016-08-01 00:04:41 | 2017-04-29 23:59:17 | 2017-05-01 00:08:52 | 2017-05-31 23:59:54 |
| 3 | 0 | 210260 | 22530 | 2016-08-01 00:04:41 | 2017-03-30 23:59:53 | 2017-04-01 00:01:13 | 2017-04-30 23:57:49 |
| 4 | 0 | 186540 | 23691 | 2016-08-01 00:04:41 | 2017-02-27 23:56:02 | 2017-03-01 00:02:05 | 2017-03-31 23:55:40 |
| 5 | 0 | 164565 | 21919 | 2016-08-01 00:04:41 | 2017-01-30 23:53:40 | 2017-02-01 00:11:20 | 2017-02-28 23:49:10 |
| 6 | 0 | 140731 | 24276 | 2016-08-01 00:04:41 | 2016-12-30 23:58:30 | 2017-01-01 00:03:25 | 2017-01-31 23:58:51 |
| 7 | 0 | 109119 | 30716 | 2016-08-01 00:04:41 | 2016-11-29 23:59:50 | 2016-12-01 00:01:42 | 2016-12-31 23:58:53 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows ga_merchandise_store_sessions`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Jul 2017 | 25115 | 0.915 | Yes 4.1% (about 1,030) | Yes 4.0% (about 11,193) | 0.357 | source (0.36), medium (0.31), product_pageviews (0.07) | 7: previous_purchases, promotion_clicks, other_events, ... | 0.0003 |
| 1 | Jun 2017 | 22577 | 0.841 | Yes 4.1% (about 931) | Yes 3.9% (about 9,905) | 0.162 | source (0.16), channel (0.09), medium (0.08) | 7: previous_purchases, promotion_clicks, other_events, ... | 0.0004 |
| 2 | May 2017 | 24556 | 0.762 | Yes 4.5% (about 1,096) | Yes 3.4% (about 8,005) | 0.739 | promotion_clicks (0.74), source (0.59), medium (0.45) | 6: previous_purchases, other_events, cart_adds, ... | 0.0001 |
| 3 | Apr 2017 | 22530 | 0.688 | Yes 4.0% (about 912) | Yes 3.5% (about 7,370) | 0.818 | promotion_clicks (0.82), source (0.46), medium (0.41) | 6: previous_purchases, other_events, cart_adds, ... | 0.0021 |
| 4 | Mar 2017 | 23691 | 0.61 | Yes 3.6% (about 864) | Yes 3.4% (about 6,296) | 0.982 | promotion_clicks (0.98), source (0.83), medium (0.80) | 6: previous_purchases, other_events, cart_adds, ... | 0.0006 |
| 5 | Feb 2017 | 21919 | 0.538 | Yes 3.2% (about 698) | Yes 3.6% (about 5,965) | 1.111 | promotion_clicks (1.11), source (0.18), medium (0.13) | 6: previous_purchases, other_events, cart_adds, ... | 0.0013 |
| 6 | Jan 2017 | 24276 | 0.46 | Yes 2.9% (about 703) | Yes 3.7% (about 5,158) | 1.337 | promotion_clicks (1.34), source (0.35), medium (0.32) | 6: previous_purchases, other_events, cart_adds, ... | 0.0003 |
| 7 | Dec 2016 | 30716 | 0.357 | Yes 4.4% (about 1,358) | Yes 3.4% (about 3,748) | 0.465 | source (0.47), medium (0.43), promotion_clicks (0.09) | 6: previous_purchases, other_events, cart_adds, ... | 0.0077 |

## Bundle checks

0 error(s), 2 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **warning** `dataset_pure_feature_value`: 26 feature value(s) determine the class on their own: channel = Social: 26,112 rows, 99.6% purchase=No (overall 96.3%, visit_start 2016-08-01 02:23:05-2017-07-31 23:34:33); channel = Affiliates: 5,002 rows, 99.8% purchase=No (overall 96.3%, visit_start 2016-08-01 05:20:05-2017-07-31 22:27:01); source = youtube.com: 21,864 rows, 99.9% purchase=No (overall 96.3%, visit_start 2016-08-01 02:23:05-2017-07-31 23:34:33); source = Partners: 5,002 rows, 99.8% purchase=No (overall 96.3%, visit_start 2016-08-01 05:20:05-2017-07-31 22:27:01); source = analytics.google.com: 4,692 rows, 100.0% purchase=No (overall 96.3%, visit_start 2016-08-02 23:42:29-2017-07-31 22:50:59); medium = affiliate: 5,002 rows, 99.8% purchase=No (overall 96.3%, visit_start 2016-08-01 05:20:05-2017-07-31 22:27:01); continent = Europe: 44,815 rows, 99.8% purchase=No (overall 96.3%, visit_start 2016-08-01 00:12:01-2017-07-31 23:54:18); continent = Asia: 43,626 rows, 99.7% purchase=No (overall 96.3%, visit_start 2016-08-01 00:18:12-2017-07-31 23:42:43); continent = Oceania: 4,461 rows, 99.7% purchase=No (overall 96.3%, visit_start 2016-08-01 00:50:04-2017-07-31 22:36:03); subcontinent = Western Europe: 14,979 rows, 99.8% purchase=No (overall 96.3%, visit_start 2016-08-01 01:42:49-2017-07-31 18:21:49); ... (16 more). (hint: Often a leak: a column derived from the outcome or recorded after it. Check the column's documentation; drop it if so, otherwise accept the warning with the reason.)
- **warning** `meta_license_unknown`: The license is None (unknown or missing) for ['Other publication']. (hint: Record the license if one exists — downstream users need it to redistribute the data.)
- **info** `splits_feature_rare_rate_shift`: 5 feature(s) mostly one value whose other values become much rarer or more common in a test window: `promotion_clicks` (r0f0 8.81% of the train rows other than 0.0, 0.00% of the test rows); `cart_removes` (r0f0 0.09% of the train rows other than 0.0, 0.14% of the test rows); `cart_adds` (r3f0 1.93% of the train rows other than 0.0, 3.05% of the test rows); `previous_purchases` (r7f0 2.33% of the train rows other than 0.0, 3.81% of the test rows); `basket_pageviews` (r7f0 4.99% of the train rows other than 0.0, 8.05% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_train_under_half`: The curator's exception for this dataset (Andrej, 2026-11-25): January 2017 trains on 46.0% and December 2016 on 35.7% of the visits (one-day gap), added to test the holiday season the newer months lack and to come closer to the target of 9 windows, as on the earlier exceptions.
- `splits_dimensions_off_protocol`: 8 windows against a target of 9 (Andrej, 2026-11-25): November 2016 would train on 26.2% of the visits, under the 30% floor, so the eight months December 2016 to July 2017 are all the sample holds.

## Data checks

### Feature summary

<details>
<summary>Show the table (35 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| source | category | 112501 | 36.79 | 198 | google, (direct), youtube.com, Partners, analytics.google.com, dfa, google.com,… |
| medium | category | 112523 | 36.79 | 6 | organic, (none), referral, cpc, affiliate, cpm |
| operating_system | category | 976 | 0.32 | 18 | Macintosh, Windows, Android, iOS, Linux, Chrome OS, Windows Phone, Samsung, Bla… |
| continent | category | 331 | 0.11 | 5 | Americas, Europe, Asia, Oceania, Africa |
| subcontinent | category | 331 | 0.11 | 22 | Northern America, Western Europe, Northern Europe, Southern Asia, Eastern Asia,… |
| country | category | 331 | 0.11 | 205 | United States, Canada, India, United Kingdom, Japan, Germany, Taiwan, France, A… |
| channel | category | 0 | 0 | 8 | Organic Search, Referral, Direct, Social, Paid Search, Affiliates, Display, (Ot… |
| true_direct | category | 0 | 0 | 2 | False, True |
| device | category | 0 | 0 | 3 | desktop, mobile, tablet |
| browser | category | 0 | 0 | 34 | Chrome, Safari, Firefox, Internet Explorer, Edge, Android Webview, Safari (in-a… |
| purchase | category | 0 | 0 | 2 | No, Yes |
| visit_start | datetime64\[ns\] | 0 | 0 | 303552 | 2017-04-25 11:49:35, 2016-12-10 03:32:05, 2016-09-09 00:43:17, 2016-11-05 04:38… |
| days_since_previous_visit | float64 | 224871 | 73.53 | 65615 | 0.0001, 0.0001, 0.0001, 0.0, 0.0001, 0.0, 0.0, 0.0, 0.0001, 0.0001 |
| seconds_on_site | float64 | 0 | 0 | 136629 | 32.009, 12.092, 20.191, 31.322, 14.724, 20.319, 18.36, 18.228, 26.152, 19.331 |
| visit_number | int64 | 0 | 0 | 360 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| previous_visits | int64 | 0 | 0 | 267 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 |
| previous_purchases | int64 | 0 | 0 | 33 | 0, 1, 2, 3, 4, 5, 7, 6, 9, 8 |
| promotion_clicks | int64 | 0 | 0 | 21 | 0, 1, 2, 3, 4, 5, 8, 7, 6, 14 |
| quickview_clicks | int64 | 0 | 0 | 5 | 0, 1, 2, 3, 4 |
| other_events | int64 | 0 | 0 | 19 | 0, 1, 2, 3, 4, 5, 6, 8, 7, 10 |
| distinct_pages | int64 | 0 | 0 | 6 | 3, 2, 1, 4, 5, 6 |
| product_list_clicks | int64 | 0 | 0 | 7 | 0, 1, 2, 3, 4, 5, 10 |
| product_detail_views | int64 | 0 | 0 | 6 | 0, 1, 2, 3, 4, 5 |
| cart_adds | int64 | 0 | 0 | 16 | 0, 1, 2, 3, 4, 5, 6, 8, 7, 10 |
| cart_removes | int64 | 0 | 0 | 6 | 0, 1, 2, 3, 6, 5 |
| basket_pageviews | int64 | 0 | 0 | 4 | 0, 1, 2, 3 |
| account_pageviews | int64 | 0 | 0 | 4 | 0, 1, 2, 3 |
| home_pageviews | int64 | 0 | 0 | 4 | 1, 2, 0, 3 |
| apparel_pageviews | int64 | 0 | 0 | 4 | 0, 1, 2, 3 |
| electronics_pageviews | int64 | 0 | 0 | 4 | 0, 1, 2, 3 |
| bags_pageviews | int64 | 0 | 0 | 4 | 0, 1, 2, 3 |
| other_category_pageviews | int64 | 0 | 0 | 4 | 0, 1, 2, 3 |
| product_pageviews | int64 | 0 | 0 | 4 | 0, 1, 2, 3 |
| search_brand_pageviews | int64 | 0 | 0 | 4 | 0, 1, 2, 3 |
| listing_pageviews | int64 | 0 | 0 | 4 | 0, 1, 2, 3 |

</details>

### Target distribution

| purchase | count | pct |
|---|---|---|
| No | 294427 | 96.27 |
| Yes | 11392 | 3.73 |

### Numeric features

<details>
<summary>Show the table (23 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| visit_number | 305819 | 2.69551 | 11.1351 | 1 | 395 |
| previous_visits | 305819 | 1.17882 | 7.35316 | 0 | 275 |
| previous_purchases | 305819 | 0.0460109 | 0.451637 | 0 | 32 |
| days_since_previous_visit | 80948 | 11.2037 | 25.9275 | 1.15741e-05 | 362.985 |
| promotion_clicks | 305819 | 0.0858482 | 0.336285 | 0 | 45 |
| quickview_clicks | 305819 | 0.145426 | 0.410854 | 0 | 4 |
| other_events | 305819 | 0.0636651 | 0.338312 | 0 | 29 |
| seconds_on_site | 305819 | 101.69 | 210.547 | 0.001 | 3427.66 |
| distinct_pages | 305819 | 2.40122 | 0.632961 | 1 | 6 |
| product_list_clicks | 305819 | 0.159902 | 0.456935 | 0 | 10 |
| product_detail_views | 305819 | 0.177788 | 0.445833 | 0 | 5 |
| cart_adds | 305819 | 0.0272024 | 0.223868 | 0 | 29 |
| cart_removes | 305819 | 0.000994052 | 0.0360616 | 0 | 6 |
| basket_pageviews | 305819 | 0.0716568 | 0.291734 | 0 | 3 |
| account_pageviews | 305819 | 0.167835 | 0.558796 | 0 | 3 |
| home_pageviews | 305819 | 1.2171 | 0.905867 | 0 | 3 |
| apparel_pageviews | 305819 | 0.544096 | 0.821948 | 0 | 3 |
| electronics_pageviews | 305819 | 0.129253 | 0.422672 | 0 | 3 |
| bags_pageviews | 305819 | 0.158682 | 0.485961 | 0 | 3 |
| other_category_pageviews | 305819 | 0.306005 | 0.633355 | 0 | 3 |
| product_pageviews | 305819 | 0.294812 | 0.597708 | 0 | 3 |
| search_brand_pageviews | 305819 | 0.343079 | 0.681964 | 0 | 3 |
| listing_pageviews | 305819 | 0.419313 | 0.664162 | 0 | 3 |

</details>

### Categorical features

<details>
<summary>Show the table (52 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| browser | 1 | Chrome | 233350 | 76.3 |
| browser | 2 | Safari | 47547 | 15.55 |
| browser | 3 | Firefox | 9843 | 3.22 |
| browser | 4 | Internet Explorer | 4738 | 1.55 |
| browser | 5 | Edge | 2876 | 0.94 |
| channel | 1 | Organic Search | 144581 | 47.28 |
| channel | 2 | Referral | 61890 | 20.24 |
| channel | 3 | Direct | 52251 | 17.09 |
| channel | 4 | Social | 26112 | 8.54 |
| channel | 5 | Paid Search | 12759 | 4.17 |
| continent | 1 | Americas | 210071 | 68.69 |
| continent | 2 | Europe | 44815 | 14.65 |
| continent | 3 | Asia | 43626 | 14.27 |
| continent | 4 | Oceania | 4461 | 1.46 |
| continent | 5 | Africa | 2515 | 0.82 |
| country | 1 | United States | 185601 | 60.69 |
| country | 2 | Canada | 12544 | 4.1 |
| country | 3 | India | 11736 | 3.84 |
| country | 4 | United Kingdom | 8816 | 2.88 |
| country | 5 | Japan | 5338 | 1.75 |
| device | 1 | desktop | 224759 | 73.49 |
| device | 2 | mobile | 70253 | 22.97 |
| device | 3 | tablet | 10807 | 3.53 |
| medium | 1 | &lt;NA> | 112523 | 36.79 |
| medium | 2 | organic | 87175 | 28.51 |
| medium | 3 | (none) | 52251 | 17.09 |
| medium | 4 | referral | 39055 | 12.77 |
| medium | 5 | cpc | 6666 | 2.18 |
| operating_system | 1 | Macintosh | 100526 | 32.87 |
| operating_system | 2 | Windows | 94933 | 31.04 |
| operating_system | 3 | Android | 41083 | 13.43 |
| operating_system | 4 | iOS | 38192 | 12.49 |
| operating_system | 5 | Linux | 16443 | 5.38 |
| purchase | 1 | No | 294427 | 96.27 |
| purchase | 2 | Yes | 11392 | 3.73 |
| source | 1 | &lt;NA> | 112501 | 36.79 |
| source | 2 | google | 92139 | 30.13 |
| source | 3 | (direct) | 52251 | 17.09 |
| source | 4 | youtube.com | 21864 | 7.15 |
| source | 5 | Partners | 5002 | 1.64 |
| subcontinent | 1 | Northern America | 198163 | 64.8 |
| subcontinent | 2 | Western Europe | 14979 | 4.9 |
| subcontinent | 3 | Northern Europe | 14228 | 4.65 |
| subcontinent | 4 | Southern Asia | 13494 | 4.41 |
| subcontinent | 5 | Eastern Asia | 13067 | 4.27 |
| true_direct | 1 | False | 196720 | 64.33 |
| true_direct | 2 | True | 109099 | 35.67 |
| visit_start | 1 | 2017-04-25 11:49:35 | 7 | 0 |
| visit_start | 2 | 2016-12-10 03:32:05 | 6 | 0 |
| visit_start | 3 | 2016-09-09 00:43:17 | 4 | 0 |
| visit_start | 4 | 2016-11-05 04:38:24 | 4 | 0 |
| visit_start | 5 | 2017-03-07 08:33:41 | 4 | 0 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27692-f6d8-7a98-823f-5360ce71b7d9 |
| checksum | v2:05ff3cbc4e36e5915ecaa666a5551cf29d5c4966f6585b8292c68970e2fa41f4 |
| built_at | 2026-12-14T22:01:18+00:00 |
| path | ga_merchandise_store_sessions/01a27692-f6d8-7a98-823f-5360ce71b7d9 |
| data_foundry_version | 0.0.5 |
| git_sha | 740c5653a0e5519511b944ccd624f89652ce1712 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
