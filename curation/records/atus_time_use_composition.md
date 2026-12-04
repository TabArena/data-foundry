---
unique_name: atus_time_use_composition
name: 'American Time Use Survey 2003-2024: minutes per activity group (BLS)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
decision_markers:
- No Good Target (yet)
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
original_source: GOV Website
collection_period: 2003-2024
domain: social science
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.bls.gov/tus/data/datafiles-0324.htm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 3, `No Good Target (yet)`: the American Time Use Survey's minutes per activity group of one diary day, a large documented federal survey, but BLS publishes it for estimates of how Americans spend their time and no actor acts on one person's predicted day; held for a curator who sees a use case rather than rejected, since the rule (SEL-3) rests on our reading of the purpose.
- Source: U.S. Bureau of Labor Statistics, ATUS 2003-2024 multi-year microdata (respondent, roster, who, activity, activity summary, ATUS-CPS, eldercare roster, replicate weight and case history files). The page: the files "combine several years of previously-released and publicly-available ATUS microdata", which "facilitates more detailed analyses about how Americans spend their time"; users "produce their own time-use estimates or conduct other analyses". One respondent per sampled household, interviewed once about the previous day; the ATUS-CPS file holds the household's CPS answers "collected 2 to 5 months before the ATUS interview". Respondent count not stated on the page (the search's lead: about 250,000, not recounted).
- Multi-target set: minutes per activity group in the activity summary file (sleep and personal care, paid work, household activities, caring, eating, leisure, travel and others), which sum to 1,440 for the day. The sum constraint makes the joint (compositional) distribution matter; per-target prediction breaks it.
- Use case: none named. Readings a curator could take: imputing time use into another survey by statistical matching (a fill-in), or the time-use profile of a later respondent; neither has a decision-maker in the source. Fit approximate at best: one diary day is a noisy draw of a person's usual week (many zero-minute days). Collection: respondents interviewed day by day over 2003-2024, the diary date recorded; features partly from CPS months earlier; type `Survey`.
- Split: leaf open at [SUR.meets]: later respondents (Order and windows step on the diary date, [L-ORDER.windows]) or respondents like those sampled (Fill-in step, [L-FILL.random]); the use case decides.
- Siblings and duplicates: no ATUS record; `us_unemployment_duration_cps` uses the CPS, ATUS's sampling frame (another task). External collections: none found.
- Better data: none found (BLS ATUS is the U.S. time-use survey; the harmonised Multinational Time Use Study at https://www.mtusdata.org pools other countries' surveys, wider but not the same population).
- Papers and pages: the BLS data page (https://www.bls.gov/tus/data/datafiles-0324.htm) and the ATUS user's guide.
- Metric: none found (BLS page); the fallback per target.
- Risks for /add-dataset: the target and use case (SEL-3, USE-1); the activity file sums to the summary targets (LEAK); diary day type and holidays are known inputs; no interviews from mid-March to mid-May 2020; survey weights; the 2003 wave larger than later ones.
- Priority: gap + (social science thin, 3), use case 0, source + (BLS documentation), shape + (hundreds of thousands of respondents, CPS-linked mixed features, dated), risk - (no target with a decision).
