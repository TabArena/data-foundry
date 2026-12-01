---
unique_name: b2b_software_contract_churn_proprietary
name: Client B B2B software churn (proprietary)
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
domain: business & marketing
problem_type: Binary Classification
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Not Available (from Paper))`): the contract history of an unnamed business-software company, which the only paper that uses it says is not released.
- Source: Relvas CEM, Bernardo GdG, "How Much Do Foundation Models Add to Gradient Boosting on Financial Event Sequences?", arXiv 2611.18914 (13 Nov 2026), Section 6.1: "Client B is a business-software company that scores each contract, defined as a client and one of its products, on the first day of a month t from the history of earlier months, and predicts whether a cancellation is recorded for it in month t + 6"; "Population and target are those of the company's production model"; Table 5: 35,292 contracts, 18.8 million events, 15,376 training labels, 10,000 test, 600 test positives; temporal split; AUC. "The proprietary datasets are not released, and we report only aggregate results without naming the companies."
- Use case: the vendor's retention team scores contracts monthly for cancellation six months ahead (direct: the company's production model); type `Dated Event Log` (monthly revenue, dated tickets and survey answers). Moot without the data.
- Siblings and duplicates: none (grep "b2b", "software", "churn" over the records, 2026-12-01; `bulgarian_telecom_business_churn` is another source and industry).
- Better data: not searched (rejected for access).
- Metric: AUC (the paper's headline). Not applicable without data.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 36: "How Much Do Foundation Models Add to Gradient Boosting on Financial Event Sequences?" (https://arxiv.org/abs/2611.18914).
- Client B B2B software churn (proprietary): binary: cancellation recorded in month t+6; 35,292 contracts, 18.8M events; access: not released; the paper's use: temporal split; AUC; remarks: proprietary, anonymous company.
