---
unique_name: elliptic_plus_plus_bitcoin_illicit
name: Elliptic++ Bitcoin transactions and wallet addresses
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Unknown'
- 'Entities: Recur'
original_source: Github
year: '2023'
collection_period: Unknown
domain: finance
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/git-disl/EllipticPlusPlus
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: Bitcoin transactions and wallet addresses with illicit/licit labels, real and temporal, but the data is a graph (edge lists) rather than parent-child tables, the transaction task is Elliptic's of 2019, the features are anonymised and partly neighbour aggregates, and the labels come from Elliptic's heuristics.
- Source: Elmougy and Liu (Georgia Tech DiSL), "Demystifying Fraudulent Transactions and Illicit Nodes in the Bitcoin Network for Financial Forensics", KDD 2023 (doi 10.1145/3580305.3599803; arXiv 2306.06108); GitHub git-disl/EllipticPlusPlus (README read), data on Google Drive. Extends the Elliptic data set (Weber et al., KDD workshop 2019, released on Kaggle). As published: transactions 203,769 (4,545 illicit, 42,019 licit, 157,205 unknown; 183 features, 166 of them Elliptic's unnamed local and neighbour-aggregate features) with 234,355 tx-tx edges; wallet addresses 822,942 (14,266 illicit, 251,088 licit, 557,588 unknown; 56 features over 1,268,260 address-time rows) with 2,868,964 address-address edges and address-tx-address links (`AddrTx`, `TxAddr` edge lists); 49 time steps. Tables for the address (actor) task: `wallets_classes` 1:1 address, `wallets_features` 1:N per address and time step, `AddrTx`/`TxAddr` N:M to `txs_features` (the address's transactions to aggregate); 4-5 tables, entity the address, 265,354 labelled; the merge is non-trivial but runs through graph edges. For the transaction task, `txs_features` + `txs_classes` is 1:1 (2 tables; the edge list is graph context), below the 3-table bar.
- Use case: a compliance analyst at an exchange flags illicit transactions and actors (anti-money-laundering, the paper's framing); fit approximate (labels mark known illicit categories, not cases found by an investigation at that time). Collection: 49 time steps about two weeks apart, no calendar published (`Samples: Over Time`, `Time: Dated` by the step index); when a label was assigned is not stated (`Target: Unknown`); an address appears in many transactions and steps (`Entities: Recur`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time step) because later transactions or addresses ([LOG.meets]; Weber et al. trained on steps 1-34 and tested on 35-49) and a recorded step ([ORDER.order] yes); open: the dark-market shutdown near step 43, after which the original paper's models fail, and whether address features summarise an address's lifetime (they would see the future).
- Siblings and duplicates: no Elliptic or Elliptic++ record in `curation/records/` (grep elliptic). The transaction task is the Elliptic data set's with 17 added features (a version, PROV-6); the actor task is new (PROV-7). External collections: Elliptic is a common graph benchmark (PyTorch Geometric `EllipticBitcoinDataset`).
- Better data: quick look only: Elliptic2 (2024, subgraph classification of money-laundering shapes) is another task; none found for this one.
- Papers and pages: Weber et al. 2019 (random forest on the features beat the GCN); Elmougy and Liu 2023.
- Metric: the papers report precision, recall and F1 of the illicit class (and micro-F1), one of several and a threshold metric with no fixed threshold (MET-6); so the fallback for binary (MET-8); inputs the time step for the split (ships).
- Risks for /add-dataset: neighbour-aggregate and lifetime features (LEAK, as-of by time step); labels by Elliptic's heuristics, actor labels possibly derived from transaction labels (to check, TP-4 / circularity); 77% of transactions unlabelled; anonymised features (SEL weighed: `Anonymized`); graph structure where a GNN may be the field's model (SEL-12, though the 2019 paper found tabular models competitive). Licence/access: no licence stated in the repository; Google Drive download (scriptable with a drive tool, no sign-in); the original Elliptic set on Kaggle needs a sign-in.
- Priority: gap 0 (finance, binary), use case + (AML flagging, stated), source + (KDD paper, README), shape + (265k labelled addresses, 49 steps), risk - (graph rather than tables, heuristic labels, lifetime features). Not counted: joins (this run's aim).
