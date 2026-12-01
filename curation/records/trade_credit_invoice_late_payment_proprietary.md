---
unique_name: trade_credit_invoice_late_payment_proprietary
name: Client A trade credit (proprietary)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Not Available (from Paper))
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Target: Fixed Delay'
- Dated Event Log
collections:
- https://arxiv.org/abs/2611.18914
original_source: Company
collection_period: Unknown
domain: finance
problem_type: Binary Classification
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Not Available (from Paper))`): the invoice data of an unnamed consumer-goods company, which the only paper that uses it says is not released.
- Source: Relvas CEM, Bernardo GdG, "How Much Do Foundation Models Add to Gradient Boosting on Financial Event Sequences?", arXiv 2611.18914 (13 Nov 2026), Section 6.1: "Client A is a consumer-goods company that extends trade credit to its points of sale. The unit is an invoice at its issue date, and the target is a payment more than seven days late"; Table 5: 56,000 entities, 1.4 million events, 24,000 training labels, 8,000 test, 563 test positives; out-of-time test from 2019-06-15; AUC. "The proprietary datasets are not released, and we report only aggregate results without naming the companies."
- Use case: a supplier's credit team scores an invoice at issue for late payment (direct, as the paper describes it); collection: events "dated when it became known"; type `Dated Event Log`. Moot without the data.
- Siblings and duplicates: none (grep "trade credit", "late payment", "invoice" over the records, 2026-12-01); the paper's public datasets are `sber_mbd_product_propensity` (MBD-mini, own record), `ibm_tabformer_card_fraud` and `ibm_aml_hi_small` (both synthetic).
- Better data: not searched (rejected for access; a public invoice-payment table would be a candidate of its own).
- Metric: AUC (the paper's headline). Not applicable without data.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 36: "How Much Do Foundation Models Add to Gradient Boosting on Financial Event Sequences?" (https://arxiv.org/abs/2611.18914).
- Client A trade credit (proprietary): binary: invoice paid > 7 days late; 56,000 points of sale, 1.4M events; access: not released; the paper's use: out-of-time test from 2019-06-15; AUC; remarks: proprietary, anonymous company.
