---
unique_name: seznam_ad_client_prepay
name: Seznam (CTU relational repository) advertiser wallet/charges
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '? (2015)'
collection_period: Unknown
domain: technology & internet
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://relational.fel.cvut.cz/dataset/Seznam
- https://github.com/awslabs/multi-table-benchmark
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: real ad-wallet data of Seznam.cz in 4 tables, but the only published targets are the service type of a charge or prepayment, a field the billing system records, with no decision behind it; no client-level target exists in the source.
- Source: CTU Prague Relational Learning Repository ("Seznam", Motl and Schulte, arXiv 1511.03086, 2015), data of Seznam.cz; reused by 4DBInfer (Wang et al., arXiv 2404.18209, 2024, Appendix A.8). As published (4DBInfer Table 3 and A.8; the CTU page timed out from here): 4 tables, 14 columns, 2,681,983 rows: `client` (location and domain field of the anonymised client), `dobito` (charges from the wallet), `probehnuto` (prepayments into the wallet), `probehnuto_mimo_penezenku` (charges outside the wallet), each with a timestamp. Joins: `dobito`, `probehnuto` and `probehnuto_mimo_penezenku` N:1 `client` on the client id. 4 tables; the 4DBInfer entities are the charge row (443,276 / 55,410 / 55,410 train/val/test) and the prepay row (1,151,620 / 143,952 / 143,953); a client-level task (the record's name, "client prepay") is not defined by any source. For the row tasks the merge is a client lookup plus the client's other rows (a history to aggregate) — non-trivial, but the target is a column of the same row.
- Use case: 4DBInfer: "predict the type of each charge, i.e., Dobito.sluzba" and "the type of each prepay, i.e., Probehnuto.sluzba", 8 classes each; nobody at Seznam predicts which service a charge was for, the billing system records it; fit none found (a doubt, USE-2, not a fast reject: one could argue for predicting which service a client prepays next, which the source does not state). Collection: dated charges and prepayments over an unstated period (`Samples: Over Time`, `Time: Dated`), many rows per client (`Entities: Recur`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the charge date) if the use case is later charges ([LOG.meets]); open: the use case itself, and whether a client may sit on both sides (SPLIT-24).
- Siblings and duplicates: none in `curation/records/` (grep seznam, relational.fel). External collections: CTU repository, 4DBInfer (`seznam`), RelBench's dbinfer adapter.
- Better data: quick look only (data scouts covered it): none found.
- Papers and pages: Motl and Schulte 2015; 4DBInfer 2024 (Appendix A.8, Table 4).
- Metric: accuracy over 8 classes (4DBInfer Table 4 and A.8.1-A.8.2), a benchmark's deliberate choice, not Seznam's (MET-1); inputs none.
- Risks for /add-dataset: no use case (USE-1, SEL-3); the label (service type) may be implied by amount or by the client's other rows of the same service (TP-4); Czech column names; the first publication by Seznam itself not found. Licence/access: no licence found (4DBInfer: upstream licences per database); open download from the CTU public MariaDB server or the 4DBInfer copy, no sign-in.
- Priority: gap 0 (multiclass is thin but the task is in doubt; not counted), use case 0 (none), source 0 (a repository mirror with a few lines of description), shape + (2.7M rows, 4 tables, dated), risk - (no decision behind the target).
