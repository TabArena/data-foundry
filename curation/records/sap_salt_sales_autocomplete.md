---
unique_name: sap_salt_sales_autocomplete
name: SAP SALT (sales order autocomplete)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
decision_markers:
- Anonymized
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Unknown'
- 'Entities: Recur'
- Multi-target
original_source: Other
year: '2024'
collection_period: 2018-2020
domain: business & marketing
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://arxiv.org/abs/2501.03413
- https://huggingface.co/datasets/sap-ai-research/SALT
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 4: SAP's real ERP sales orders (2018-2020),
published with a task: fill in the order fields users typically leave missing (sales office, group, payment terms,
shipping condition, shipping point, plant, incoterms); 4 linked tables, but the joins the task needs are lookups to
the order header, the customer and the address, and SAP also ships the joined table.
- Source: Klein, Biehl, Costa, Sres, Kolk, Hoffart (SAP SE), "SALT: Sales Autocompletion Linked Business Tables
  Dataset", NeurIPS 2024 Table Representation Learning workshop, arXiv 2501.03413 (read 2026-12-17); data on Hugging
  Face sap-ai-research/SALT (released 2024-12-19). As published: I_SalesDocument 500,908 orders, I_SalesDocumentItem
  2,319,944 items, I_Customer 139,611 business partners, I_AddrOrgNamePostalAddress 1,788,887 addresses, plus a joined
  table of 2,319,944 rows (one per item), Jan 2018 to Dec 2020. Tables the task needs: item N:1 document on
  SALESDOCUMENT; item N:1 customer through four roles (sold-to, ship-to, bill-to, payer); customer N:1 address: 4
  tables, all lookups. A child history (the same customer's earlier orders and their filled fields) is the one
  non-trivial merge, and it is ours (RelBench v2's rel-salt autocomplete tasks allow it). Entity: the sales order item
  (2.3M) or the order header (0.5M) for header fields.
- Use case: the source's own: models that "assist users by predicting fields typically missing in sales orders"
  (paper); actor the ERP user entering an order, moment order creation, decision accept the suggested value; fit
  direct. Collection: orders and items dated by creation timestamp; the target fields are "populated at a later stage"
  of order creation (delay not stated); customers recur. Type Dated Event Log.
- Split: leaf L-ORDER.windows via LOG.meets "cases after the data", time key the creation timestamp; the source's own
  split is temporal (validation from 2020-02-01, test from 2020-07-01). Open: none beyond whether the header fields
  should be predicted per header (no item duplication).
- Siblings and duplicates: none in the records (grep SALT, rel-salt). External collections: RelBench v2 (rel-salt, 8
  autocomplete tasks), CARTE/TabArena-style baselines in the paper.
- Papers and pages: the SALT paper; RelBench v2 (Jan 2026). Baselines (average MRR over targets): CARTE 0.79,
  AutoGluon 0.77, XGBoost 0.76, CatBoost 0.71, GraphSAGE 0.67, LightGBM 0.50, majority class 0.51.
- Metric: mean reciprocal rank per target (paper); deliberate, one ranked criterion (MET-5); inputs none. Classes per
  target: sales group 589, payment terms 158, shipping point 97, shipping condition 56, sales office 45, plant 39,
  incoterms 14.
- Risks for /add-dataset: 8 targets (one definition per target or `Multi-target`); the target fields are correlated
  (plant and shipping point, header and item incoterms), so another target may not be an input unless known at
  entry; categorical values encrypted (`Anonymized`); one enterprise only; the task is lookups-only unless the
  customer history is built, which weakens it for a relational aim. Licence and access: CC BY-NC-SA 4.0 (Hugging Face
  card; the arXiv page shows CC BY 4.0 for the paper); gated on Hugging Face (accept the conditions while signed in),
  then scriptable with a token.
- Priority: gap + (multiclass thin), use case + (named by SAP), source + (paper by the data owner), shape + (2.3M
  items, dated), risk - (correlated targets, encrypted categories); total 4.
