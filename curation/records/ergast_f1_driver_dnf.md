---
unique_name: ergast_f1_driver_dnf
name: Ergast Formula 1 database (RelBench rel-f1)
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
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Website
collection_period: 1950-2024
domain: Other
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- http://ergast.com/mrd/
- https://relbench.stanford.edu/datasets/rel-f1
- https://arxiv.org/abs/2407.20060
- https://huggingface.co/datasets/stanford-star/relbench-v1
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: RelBench's driver-dnf task (does a Formula 1 driver fail to finish a race in the next month) on the Ergast database; a real 9-table history with a non-trivial merge, but a race-result forecast whose use case nobody names, and small (11,411 training rows, 702 test rows).
- Source: Ergast Developer API (ergast.com/mrd, a hobby web service "which provides a historical record of motor racing data for non-commercial purposes", F1 since 1950, CSV dump of 14 tables; deprecated, updated until the end of the 2024 season, continued by Jolpica-F1); task by RelBench (Robinson et al., NeurIPS 2024 D&B, arXiv 2407.20060): rel-f1, 9 tables, 74,063 rows, 67 columns, races from 1950-05-13, val 2005-01-01, test 2010-01-01; raw snapshot of February 2024. Tables the task needs: drivers 1:N results N:1 races (date) N:1 circuits; results N:1 constructors, N:1 status; qualifying, driver_standings, constructor_results and constructor_standings as further children of races; 9 tables. Entity: driver at monthly cutoffs, train/val/test 11,411 / 566 / 702 rows (RelBench Table 2; positives 12.0% / 22.1% / 29.5%, Appendix E). Merge non-trivial (each driver's result, qualifying and standings history to aggregate). CTU's ErgastF1 (14 tables, 1950-2017, task `win`, 31,313 driver-race rows, "the data available up to the start of the race") is another task on the same source.
- Use case: none named; RelBench writes "For each driver predict the if they will DNF (did not finish) a race in the next 1 month". A team or a bettor would be the actor (a reading); fit approximate. Collection: results dated by the race; the label covers the month after each cutoff (fixed delay); drivers recur across cutoffs. Type Dated Event Log.
- Split: leaf [L-ORDER.windows] via [LOG.meets] "cases after the data", time key the monthly cutoffs (RelBench's split is temporal); open: whether three test windows of the use-case size leave enough positives (702 test rows in 2010-2024).
- Siblings and duplicates: none (grep ergast, formula, jolpica); football records (`football_match_probability_prediction`, 2nd Tier) are another sport's result forecasts. External collections: RelBench (rel-f1), ReDeLEx/CTU (ErgastF1).
- Better data: Jolpica-F1 (jolpi.ca, the Ergast continuation, 2025 season on) adds one or two seasons, not a different task; the Kaggle mirror "Formula 1 World Championship (1950-2020)" (rohanrao) re-uploads the same tables. Quick look only.
- Papers and pages: RelBench paper (LightGBM on the entity row 68.56 AUROC against 72.62 for its GNN); RelBench v2 (arXiv 2602.12606); ReDeLEx (arXiv 2506.22199).
- Metric: ROC AUC (RelBench Table 2, one benchmark-wide choice for classification, MET-5); inputs the cutoff timestamp (ships with the task table).
- Risks for /add-dataset: a result forecast close to SEL-10's betting-style series (check TP-10: does a model beat each driver's own recent DNF rate?); DNF mixes mechanical failures and crashes, mostly chance; the test windows are small; RelBench dropped leaky columns (positionText, time, fastest lap) and shifted qualifying a day back, to re-check. Licence: Ergast terms allow "personal, non-commercial applications and services including educational and research purposes"; ReDeLEx lists CC BY-NC-SA 3.0, RelBench "license is not specified"; open, scriptable from the RelBench Hugging Face copy.
- Priority: gap 0 (sport, domain Other), use case 0 (RelBench's framing), source + (RelBench paper, documented API), shape + (9 tables, non-trivial merge), risk - (a race-result forecast with small test windows).
