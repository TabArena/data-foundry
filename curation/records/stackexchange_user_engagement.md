---
unique_name: stackexchange_user_engagement
name: Stack Exchange data dump (RelBench rel-stack user engagement)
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
original_source: Company
collection_period: Feb 2009 - 2023
domain: technology & internet
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://archive.org/details/stackexchange
- https://relbench.stanford.edu/datasets/rel-stack
- https://arxiv.org/abs/2407.20060
- https://huggingface.co/datasets/stanford-star/relbench-v1
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: RelBench's user-engagement task (does a stats.stackexchange user vote, post or comment in the next 3 months) on the Stack Exchange data dump; a large, genuine 7-table activity history, but the use case is RelBench's reading and the label sits close to the user's own activity series.
- Source: Stack Exchange Inc., quarterly data dump on the Internet Archive (archive.org/details/stackexchange; CC BY-SA); task by RelBench (Robinson et al., arXiv 2407.20060): rel-stack, the stats.stackexchange site downloaded November 2023, 7 tables, 4,247,264 rows, 52 columns, from 2009-02-02, val 2020-10-01, test 2021-01-01. Tables the task needs: users 1:N posts, comments, votes, badges, postHistory (all dated), postLinks between posts; 7 tables. Entity: user at quarterly cutoffs, train/val/test 1,360,850 / 85,838 / 88,137 rows, positives 5.0% / 2.8% / 2.7% (RelBench Table 2, Appendix E). Merge non-trivial (each user's posts, comments, votes and badges to aggregate). RelBench dropped snapshot columns that leak later activity (Reputation, Views, UpVotes, LastAccessDate, post Score, ViewCount and more; provenance script).
- Use case: none named by Stack Exchange; RelBench: "For each user predict if a user will make any votes, posts, or comments in the next 3 months"; the platform targeting retention is a reading; fit approximate. Collection: every row dated; the label is the 3 months after each cutoff (fixed delay); users recur across cutoffs. Type Dated Event Log.
- Split: leaf [L-ORDER.windows] via [LOG.meets] "cases after the data", time key the quarterly cutoffs (RelBench's split is temporal); open: none.
- Siblings and duplicates: `stackoverflow` (`No`, `NLP (Text)`, another task on Stack Overflow posts), `stackoverflow_polarity`, `stackoverflow_salary_data` (other tasks); the scouts' CTU Stats (`ctu_stats_stackexchange*`, the same site in CTU's copy) and 4DBInfer's StackExchange are the same data. External collections: RelBench (rel-stack), 4DBInfer, CTU/ReDeLEx (Stats).
- Better data: the dumps of larger sites (math, superuser, Stack Overflow itself) give the same task with far more users; 4DBInfer's StackExchange database is a larger cut. Quick look only.
- Papers and pages: RelBench paper (LightGBM on the entity row 63.39 AUROC against 90.59 for its GNN: the signal sits in the child tables); RelBench v2.
- Metric: ROC AUC (RelBench Table 2, MET-5); inputs the cutoff timestamp (ships).
- Risks for /add-dataset: an activity label next to its own history (TP-10: does a model beat "was active last quarter"?); post bodies, titles and comments are text (drop or encode; `NLP (Text)` was the sibling's reason); usernames may name people (RelBench Appendix D); 5% positives. Licence: dump CC BY-SA 4.0 (posts) per Stack Exchange; since 2024 new dumps sit behind a Stack Exchange login with terms, the archived 2023 dumps and RelBench's Hugging Face copy stay open and scriptable.
- Priority: gap 0 (technology & internet not thin), use case 0 (RelBench's framing), source + (company dump, RelBench paper), shape + (7 tables, 1.5M entity rows), risk - (activity series, text and usernames).
