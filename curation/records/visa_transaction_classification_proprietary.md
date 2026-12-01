---
unique_name: visa_transaction_classification_proprietary
name: Visa payment-transaction classification data (proprietary)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Not Available (from Paper))
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
collections:
- https://arxiv.org/abs/2611.22308
original_source: Company
year: '2026'
collection_period: Unknown
domain: finance
problem_type: Binary Classification
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Not Available (from Paper))`): Visa's internal payment-transaction table, which the paper does not release and whose label it does not even define.
- Source: Visa Research, "VRLLM: Turning LLMs into Powerful Tabular Classifiers", arXiv 2611.22308 (technical report, WIP, 2026). As described: "billions of rows of labeled tabular data" (abstract) of payment transactions, a binary label with "an extremely rare positive class" (Sec. 2.1), hundreds of categorical and numeric features; validation and test later in time than training (Sec. 2.1).
- Why out: Disclaimer: "To comply with legal and privacy policies, we do not release the dataset or any model trained on it"; Sec. 2.1: the authors "cannot disclose the exact size of the data, positive class definition, class rate". No request route is named, so no `Available on Request`.
- Siblings and duplicates: `ieee_fraud_detection` (a public card-fraud table, another source); no Visa record (grep visa).
- Better data: public card-transaction fraud data is already recorded (`ieee_fraud_detection`); no search beyond that.
- Metric: Recall at a proprietary operating false-positive rate and PR-AUC (Sec. 4.1); the threshold is not disclosed (MET-6).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 44: "VRLLM: Turning LLMs into Powerful Tabular Classifiers" (https://arxiv.org/abs/2611.22308).
- Visa payment-transaction classification data (proprietary): binary, extremely rare positive class (undisclosed, likely fraud-type); billions of rows x hundreds of categorical/numeric features (merchant name > 50M unique values); access: not released; the paper's use: temporal holdout; Recall at a proprietary operating FPR and PR-AUC; fine-tuned Llama 3.2 1B beats tree models, TFMs and Visa's production model; frontier LLMs zero-shot on a 10k subset reach 0% recall at OFPR; remarks: Nothing to screen; no public data.
