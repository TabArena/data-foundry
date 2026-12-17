---
unique_name: dunnhumby_complete_journey
name: dunnhumby The Complete Journey
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- No Good Target (yet)
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Unknown'
- 'Entities: Recur'
original_source: Company
domain: business & marketing
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.dunnhumby.com/source-files/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: two years of all grocery purchases of
2,500 households with campaign and coupon tables, published without a task; a coupon-redemption target per household
and campaign can be built from the source's own tables, but it is ours, not the source's.
- Source: dunnhumby Source Files, "The Complete Journey" (dunnhumby page read 2026-12-17: "household level
  transactions over two years from a group of 2,500 households who are frequent shoppers at a retailer", with
  "customer attributes and direct marketing contact history" for some households). As published (8 tables, per the
  user guide and mirrors): `transaction_data` (basket lines, about 2.6M, day numbers 1-711, no calendar date) N:1
  `product`; `hh_demographic` (801 households only); `campaign_table` (household x campaign received),
  `campaign_desc` (30 campaigns with start and end day), `coupon` (coupon x product x campaign), `coupon_redempt`
  (household x coupon x day redeemed), `causal_data` (store x product x week display and mailer flags). A cut-down
  copy (R package completejourney: 2,469 households, one year, real 2017 dates) differs in span. Tables a task needs:
  household-campaign pairs (`campaign_table`) + transaction history before the campaign start (1:N, aggregate) +
  products (lookup) + demographics (sparse lookup) + `coupon_redempt` for the label: 4-5 tables. Entity:
  household x campaign, a few thousand pairs (count not read). Merge non-trivial (purchase histories).
- Use case: a retailer picks the households to mail a coupon campaign to, predicting who redeems; fit approximate (the
  source names no task; the target and window are our construction). Collection: transactions by day number; the
  redemption follows the campaign start within the campaign window; households recur across campaigns. Type Dated
  Event Log.
- Split: leaf L-ORDER.windows via LOG.meets "cases after the data" on the campaign start day; open: 30 campaigns
  (fewer of type A/B/C each) may give too few windows, then the Forced step.
- Siblings and duplicates: none in the records (grep dunnhumby, complete journey); the dunnhumby "Let's Get Sort of
  Real" and Breakfast at the Frat files are other dunnhumby releases, not checked; `acquire_valued_shoppers_challenge`
  is the shipped coupon-repeat task of another retailer.
- Papers and pages: dunnhumby Source Files page and user guide; CRAN completejourney (Boehmke, Ellis); used in
  teaching, no benchmark paper found.
- Metric: none from the source (no task); binary fallback ROC AUC (MET-1).
- Risks for /add-dataset: target ours (choice of label and window, USE-8); campaign targeting is not random (the
  retailer chose the households: selection), causal_data is large; no calendar dates. Licence and access: download
  button on the dunnhumby page (no sign-in seen); terms not on the page (a Terms and Conditions link and
  sourcefiles@dunnhumby.com); the R package's CC0 covers its own cut, not necessarily dunnhumby's files.
- Priority: gap 0, use case 0 (ours), source + (the company's page and user guide), shape 0 (2,500 households, the
  campaign pairs likely a few thousand), risk - (constructed target, heavy joins); total 2.
