---
unique_name: event_recommendation_user_attendance
name: Event Recommendation Engine Challenge (RelBench rel-event)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Anonymized
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Kaggle
year: '2013'
domain: technology & internet
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/competitions/event-recommendation-engine-challenge
- https://relbench.stanford.edu/datasets/rel-event
- https://arxiv.org/abs/2407.20060
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: RelBench's user tasks (attendance count,
repeat attendance, ignored invitations in the next 7 days) on the 2013 Kaggle event-recommendation data; 5 tables and a
social graph, but the release is a recommendation contest, the task rows are few (3.8k to 19k), and the windows span
only weeks.
- Source: Kaggle "Event Recommendation Engine Challenge" (2013, an events app; MAP@200 on which events a user is
  interested in). Files: `users.csv` (about 38k: locale, birth year, gender, joined, location, timezone),
  `user_friends.csv`, `events.csv` (about 3M events with start time, location, 100 word-count columns),
  `event_attendees.csv` (yes/maybe/invited/no lists), `train.csv`/`test.csv` (user-event invitations). RelBench rel-event
  (arXiv 2407.20060, Table 1 read 2026-12-17): 5 tables, 41,328,337 rows, 128 columns; val 2012-11-21, test 2012-11-29.
  Tables a task needs: users + event_attendees (1:N responses) + events (N:1) + user_friends (1:N): 4-5 tables. Entity:
  user at a cutoff; RelBench rows (train/val/test) user-attendance 19,261 / 2,014 / 2,006 (regression), user-repeat
  3,842 / 268 / 246, user-ignore 19,239 / 4,185 / 4,010 (Table 2). Merge non-trivial (responses and friends).
- Use case: an events app predicts whether a user will engage with or ignore invitations, to tune notifications; fit
  approximate (RelBench's framing; the source asked for a ranking). Collection: responses dated through the events'
  start times; labels the next 7 days; users recur. Type Dated Event Log.
- Split: leaf L-ORDER.windows via LOG.meets; open: the dated span with labels is a few weeks (val and test 8 days
  apart), so three use-case windows may not exist (ORDER.windows; then the exception or the Forced step).
- Siblings and duplicates: none in the records. External collections: RelBench.
- Papers and pages: Kaggle competition; RelBench paper (LightGBM on the entity row: user-ignore AUROC 79.9, GNN 81.6).
- Metric: RelBench: MAE for user-attendance, ROC AUC for user-repeat and user-ignore (Table 2); deliberate (MET-5);
  inputs the cutoff (ships).
- Risks for /add-dataset: SEL-8/SEL-9 (original task is recommendation, MAP@200; re-framing published by RelBench, so
  a doubt); small task tables (user-repeat 3.8k training rows); events dated back to 1912 in RelBench's table (bad
  dates); ids anonymised; 2012 app data (`Outdated` is a question). Licence and access: Kaggle competition rules
  (registration and rule acceptance; terms not read); RelBench serves the processed database on Hugging Face.
- Priority: gap 0, use case 0, source + (Kaggle page documents the files, RelBench paper), shape 0 (small task tables,
  few weeks), risk - (SEL-8 doubt, short span); total 1.
