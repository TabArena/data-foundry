---
unique_name: wyscout_soccer_shots_xg
name: Wyscout soccer match event data (Pappalardo et al. 2019)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2019'
collection_period: 2016-2018
domain: Other
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.nature.com/articles/s41597-019-0247-7
- https://figshare.com/collections/Soccer_match_event_dataset/4415000
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: Wyscout's public event logs of every match of seven competitions (2016-2018), with a shot-outcome (expected goals) task on the shot events; a real, widely used task on open data, but the merge is mostly lookups (the shot's own row plus player, team and match attributes and the events just before it), and the outcome tags sit in the shot's own row.
- Source: Pappalardo et al., "A public data set of spatio-temporal match events in soccer competitions", Scientific Data 6:236 (2019); figshare collection 4415000 (version 5, 2020-01-28, read through the API): events, matches, players, teams, competitions, coaches, referees, PlayeRank scores and the event and tag mappings, as JSON; "all the spatio-temporal events (passes, shots, fouls, etc.) that occur during all matches of an entire season of seven competitions (La Liga, Serie A, Bundesliga, Premier League, Ligue 1, FIFA World Cup 2018, UEFA Euro Cup 2016)", collected by Wyscout. Tables the task needs: events (shot events, plus the preceding events of the same match) N:1 matches (date, teams, competition), N:1 players (role, foot, height, birth date), N:1 teams; 3-4 tables, lookups plus a within-match sequence. Entity: shot; about 1,900 matches and 3.25M events (scouts' figures, not counted), shots a few percent of them (not counted). Merge light: lookups, plus optionally a player's earlier shots.
- Use case: a club or broadcaster values a chance by the probability that a shot scores (expected goals), for scouting and match analysis; the source paper names player evaluation (PlayeRank), not xG, so the use case is the field's, not the source's; fit direct. Collection: matches dated, events timed within the match; players and teams recur. Type Dated Event Log.
- Split: [LOG.meets] "cases after the data" → [L-ORDER.windows] on the match date; open: one season per competition gives few windows (the Forced step, or grouped by competition as [L-PLACE.groups] if the use case is a new league).
- Siblings and duplicates: none (grep wyscout, pappalardo, expected goals, statsbomb); `open_international_soccer_database` and `football_*` records are match-result tasks. External collections: none known.
- Better data: StatsBomb Open Data (github.com/statsbomb/open-data: shots with freeze frames of all players, many competitions and seasons, a non-commercial user agreement) carries the same task with richer shot context. Quick look only.
- Papers and pages: the Scientific Data paper; PlayeRank (Pappalardo et al., ACM TIST 2019); the Soccer Data Challenge that used the data.
- Metric: none from the source; xG models are scored by log loss or Brier score in the literature; fallback `log_loss`.
- Risks for /add-dataset: the shot's tags hold the outcome (goal tag 101, accurate and not accurate, blocked) and the next events (keeper save, goal kick) follow it (drop); positions are on a 0-100 pitch grid by Wyscout operators; JSON parsing (`Needs extensive data wrangling` light); penalties and own goals to separate. Licence: figshare's API shows no licence on the items; mirrors state CC BY 4.0 (verify on the figshare page); open, scriptable.
- Priority: gap 0 (sport, domain Other), use case 0 (the field's, not the source's), source + (Scientific Data paper), shape + (tens of thousands of shots, mixed features), risk - (outcome tags in the row, lookups-only merge).
