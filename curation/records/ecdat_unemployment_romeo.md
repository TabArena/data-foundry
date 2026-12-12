---
unique_name: ecdat_unemployment_romeo
name: Unemployment (Ecdat; Romeo 1999)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- 'Features: Read Later'
- Tiny Data
original_source: Other
year: '1999'
collection_period: '1993'
domain: social science
original_data_state: One Table
source_links:
- https://rdrr.io/cran/Ecdat/man/Unemployment.html
- http://qed.econ.queensu.ca/jae/1999-v14.6/romeo/
- https://cran.r-project.org/package=Ecdat
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 452 US unemployment spells of 1993 with race, sex, reason for unemployment, search effort, public-agency use and full-time search, the weeks to re-employment and a completion flag; a real duration task, but tiny, with inputs read at later survey points, and the CPS displaced-worker data hold the same task with far more.
- Source: Romeo, "Conducting Inference in Semiparametric Duration Models under Inequality Restrictions on the Shape of the Hazard Implied by Job Search Theory", Journal of Applied Econometrics 14(6):587-605, 1999; data in the JAE archive (readme read 2026-12-01): "a 452x15 matrix", the duration of the first spell in weeks, a heaping code, the completion flag, RACE, SEX, JLOSE, JLEAVE, REENTR, SEARCH, PUBEMP, FTPT1-FTPT4 ("searching for full time work at survey s, s = 1,2,3,4") and NOBS ("number of observations on the first spell"); the readme names the search methods "In the CCO" and does not name the survey further. Kept in the R package Ecdat as `Unemployment` ("a cross-section from 1993", "United States", 452 rows, 11 columns, without the heaping code).
- Use case: an unemployment-insurance agency profiles a new claimant for the risk of a long spell (the use case of the sibling, not one this source states); fit approximate (no claim or wage variables); collection: people unemployed at a first survey and followed over up to four survey points in 1993, month not in the file, `Samples: Over Time`, `Time: Lost`; the end of a spell after a varying delay, `Target: Varying Delay`; SEARCH, FTPT2-4 and NOBS read at survey points after the spell began, `Features: Read Later`; type Survey.
- Split: [SUR.meets] later respondents → Order and windows step → [ORDER.order] no (no date or order in the file) → Forced step → [FORCED.test] nothing measurable → [FORCED.reason] no (an agent answers no) → [FORCED.risk] no → [FORCED.groups] no (one row per person, no periods) → leaf [L-FORCED.random] (Random · `ForcedIIDFromTemporal`); open: none from the page.
- Siblings and duplicates: `us_unemployment_duration_cps` (split out of it; `TBD -> Yes`, 3: McCall's 3,343 CPS displaced-worker spells, the record that also named this table): another survey and sample, not a duplicate (PROV-4). `fiat_500` mentions Ecdat only. External collections: none of our vocabulary.
- Better data: split out of `us_unemployment_duration_cps` (no further search round); that record and its IPUMS CPS Displaced Worker Supplement hit hold the same task with thousands of spells over 1984-2024.
- Papers and pages: Romeo 1999 (JAE); Ecdat documentation (rdrr.io).
- Metric: none found (the JAE readme, the Ecdat page; the paper tests hazard shapes, no prediction score), so the fallback for the target the definition picks (a fixed-horizon flag or the censored duration; MET-1); inputs none.
- Risks for /add-dataset: NOBS and the later FTPT and SEARCH values are read after the spell starts and track its length (LEAK, drop or keep only FTPT1); censoring (`spell` = 0) defines the target; 452 rows, `Too Small` possible on a binary horizon (TP-5).
- Priority: gap + (social science thin), use case 0 (none stated by the source), source + (journal archive readme), shape 0 (452 rows, ten inputs), risk - (leaky later-survey inputs; larger data for the same task).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Split out of `us_unemployment_duration_cps`: the UnempDur record also named Ecdat Unemployment (452 people, a 1993 cross-section; same task, another source).
