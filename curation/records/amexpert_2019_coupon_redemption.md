---
unique_name: amexpert_2019_coupon_redemption
name: AmExpert 2019 Machine Learning Hackathon
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Website
year: '2019'
collection_period: Unknown
domain: business & marketing
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://datahack.analyticsvidhya.com/contest/amexpert-2019-machine-learning-hackathon
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: a retailer's coupon-redemption task over 28 dated campaigns with purchase histories, items and coupon-item maps (6 tables), the same kind of targeting task as the accepted `acquire_valued_shoppers_challenge`; the redemptions themselves show in the transaction table, so the as-of cut is critical.
- Source: American Express x Analytics Vidhya, "AmExpert 2019 Machine Learning Hackathon" (DataHack, Sept-Oct 2019; the contest page now shows only "Event closed"; data description from Analytics Vidhya's "5 winning solutions" blog, 2019-10). As published: `train` (customer-coupon pairs offered under 18 campaigns, `redemption_status`), `test` (pairs of the next 10 campaigns), `campaign_data` (28 campaigns, type, start and end dates), `coupon_item_mapping` (items each coupon discounts), `item_data` (brand, brand type, category), `customer_demographics` (some customers only), `customer_transaction_data` (purchases per customer and item with date, quantity, price, `other_discount`, `coupon_discount`). Row counts not on any page read (write-ups: about 78k training pairs, about 1.3M transactions; unverified). Joins: pair N:1 campaign (lookup), N:1 coupon 1:N coupon_item_mapping N:1 item (the coupon's items), N:1 customer 1:N transactions (history to aggregate, cut at the campaign start) and 1:1 demographics. 6 tables plus test; entity the customer-coupon pair, about 78k labelled rows (unverified); the merge is non-trivial.
- Use case: the retailer "would like the ability to predict whether customers redeem the coupons received across channels" to "develop more precise and targeted marketing strategies" (blog's problem statement); who gets which coupon is decided before the campaign; fit direct. Response targeting, like `acquire_valued_shoppers_challenge` (`Yes`) and `tianchi_o2o_coupon_redemption`, not a CTR or ranking task from the source's words (SEL-9 does not apply). Collection: pairs offered in dated campaigns (`Samples: Over Time`, `Time: Dated`), redemption within the campaign (`Target: Fixed Delay`), customers in several campaigns (`Entities: Recur`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the campaign start) because later campaigns ([LOG.meets]; the source's own split: 18 train, 10 test campaigns, by date) and recorded campaign dates ([ORDER.order] yes); open: whether the 18 labelled campaigns give three windows with enough redemptions (about 1% positives in write-ups), and campaigns that overlap in time.
- Siblings and duplicates: none in `curation/records/` (grep amexpert, analyticsvidhya coupon). Kin by task: `acquire_valued_shoppers_challenge`, `tianchi_o2o_coupon_redemption` (other sources, PROV-7). External collections: none found; Kaggle re-uploads exist.
- Better data: quick look only (data scouts covered it): none beyond the two kin above.
- Papers and pages: Analytics Vidhya blog (winning approaches: features only from transactions before each campaign's start); DMBGN (arXiv 2106.03356) on voucher redemption, another dataset.
- Metric: ROC AUC (blog: "area under the ROC curve"), the leaderboard metric (MET-4); inputs none.
- Risks for /add-dataset: redemptions are recorded in `customer_transaction_data.coupon_discount`, and the transactions cover the campaign periods, so every transaction from the campaign start on must be cut (LEAK, the winners' main point); the test labels were never released, so only the 18 training campaigns count; demographics for part of the customers. Licence/access: Analytics Vidhya contest terms, no licence; the official files sit behind an AV sign-in on a closed contest (may not be downloadable any more); Kaggle re-uploads of unknown licence. A script cannot fetch it without an AV account, and possibly not at all: check before /add-dataset.
- Priority: gap 0 (business, binary), use case + (coupon targeting, stated), source + (AmEx/AV problem statement), shape + (about 78k pairs, 6 tables, dated campaigns), risk - (redemption leak through the transactions; access).
