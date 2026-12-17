---
unique_name: nba_kaggle_draft_pick_career
name: NBA Database (Kaggle, wyattowalsh/basketball; sqlite built from stats.nba.com via nba_api)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Database Snapshot
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
original_source: Kaggle
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/wyattowalsh/nbadb
- https://www.kaggle.com/datasets/wyattowalsh/basketball
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: Wyatt Walsh's NBA database (Kaggle `wyattowalsh/basketball`, rebuilt as `nbadb` from stats.nba.com through `nba_api`), with draft history, draft combine, player info and game tables; a drafted player's career outcome (games played or starter within 3 years) is our rule, and the only pre-draft inputs are the pick, the team and combine measurements, since the game histories come after the draft and build the label; the task overlaps `nba_rookie_five_year_career` and `nba_draft`.
- Source: Wyatt Walsh, GitHub `nbadb` (read 2026-12-17): MIT licence for the code, data from the NBA stats API via `nba_api` 1.11.4, daily and monthly refresh, table families `dim_*`, `fact_*`, `bridge_*`, `agg_*`, `analytics_*` ("all 261 runtime transform outputs"); the Kaggle upload's 16-table SQLite layout (draft_history, draft_combine_stats, common_player_info, player, team, game, line_score, play_by_play, other_stats, inactive_players) is the scout's memory, unverified. Tables the task needs: draft history (entity: a drafted player, about 7,000 picks since 1947 per the scout) 1:1 combine (2000 on, about 1-2k players), n:1 team, and for the label player info and box scores: 3 to 4 tables, feature side lookups only; no pre-draft one-to-many history (no college games). Shape: a point off.
- Use case: NBA teams choosing at the draft; the decision is real, but the pick number already holds the teams' consensus and the label is ours; fit approximate. Collection: draft dates and seasons dated; each player drafted once (no recurrence); the career outcome arrives 3 seasons later (`Target: Fixed Delay`); type `Database Snapshot` (a maintained extract, rows dated by draft year).
- Split: leaf [L-ORDER.windows] because the use case predicts later drafts; windows on the draft year with a gap of the 3-season label window; open: whether the curator wants a draft-year split or the leaf for a snapshot.
- Siblings and duplicates: `nba_rookie_five_year_career` (`TBD -> 2nd Tier`, priority 1: five-year career of rookies from Basketball-Reference), `nba_draft` (`TBD -> 2nd Tier`, `No Good Target (yet)`, Lennart): same entity and a near-same target from flat tables; `nflverse_draft_pick_career_outcome` (this run, not screened) is the NFL analogue. Not the same target word for word, so no `Duplicate`; the curator keeps at most one NBA career task.
- Papers and pages: nbadb repository and Kaggle page; draft-value studies are many (not read).
- Metric: none found, so the fallback `roc_auc` (MET-1).
- Risks for /add-dataset: label ours (threshold on games or starts); pick number dominates (a one-feature baseline, TP-4); combine only since 2000 and not all picks attend; NBA stats API terms of use restrict commercial reuse and redistribution, the data licence is unstated (code MIT); Kaggle download needs an account (API, scripted).
- Priority: gap 0, use case 0 (decision real, target ours), source 0 (a hobbyist rebuild of the NBA's API), shape 0 (lookups only on the feature side, a few thousand picks), risk - (overlap with two NBA records).
