---
unique_name: fec_candidate_election_win
name: FEC bulk data (candidates, committees, linkages, contributions, disbursements)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: social science
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.fec.gov/data/browse-data/?tab=bulk-data
- https://www.fec.gov/resources/cms-content/documents/federalelections2022.pdf
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: whether a US House or Senate candidate wins the general election, from the candidate's committees and their receipts, transfers and spending up to a cut-off before election day; FEC bulk files have 20+ file types back to 1979-80 with real transaction children, but the result is not in the bulk files (FEC's "Federal Elections" result reports, by cycle) and the outcome depends on the rivals in the same race, as in `br_tse_candidates_election`.
- Source: US Federal Election Commission, bulk data page (read 2026-12-17): candidate summary (`weball`, 1979-80 to 2025-26), candidate master (`cn`), candidate-committee linkages (`ccl`, from 1999-2000), House/Senate current campaigns (`webl`), committee master (`cm`), committee summary, PAC summary, leadership PACs, Form 1/Form 2 statements, transactions: committee-to-committee (`oth`), individual contributions (`indiv`), committee contributions to candidates and independent expenditures (`pas2`), operating expenditures (`oppexp`, from 2003-04), communication costs, electioneering, independent expenditures, lobbyist bundling; Postgres dumps of Schedules A, B, E. Terms: "names and addresses of individual contributors may not be sold or used for commercial purposes or to solicit contributions". Label: FEC's "Federal Elections YYYY" result reports per cycle (PDF found for 2022; spreadsheet versions and an FEC id column not verified). Tables the task needs, on `CAND_ID` and `CMTE_ID`: `cn` (entity: candidate per cycle) 1:n `ccl` n:1 `cm`, committees 1:n `indiv` (dated receipts), 1:n `pas2` (PAC contributions and independent expenditures for/against), 1:n `oth`, 1:n `oppexp`, results (label): 6-8 of ~20 file types used, 4-5 one-to-many transaction children. Entity: candidate-cycle, a few thousand House and Senate candidates per cycle (general-election candidates fewer). Merge non-trivial (receipts and spending to a cut-off, donor composition).
- Use case: a party committee or PAC allocating money to competitive races, or a forecaster rating races from fundraising; a reading (the FEC names none); fit approximate. Collection `Samples: Over Time` (two-year cycles), `Time: Dated` (transaction dates, election day), `Target: Fixed Delay` (election day), `Entities: Recur` (incumbents run again, committees persist); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] later elections (time key: cycle, a cut-off date before election day per cycle); open: races are not independent (group by race or keep cycles whole), and whether primaries losers are in or out (general-election candidates only).
- Siblings and duplicates: `br_tse_candidates_election` (`TBD -> Yes`, 3: Brazil's candidacies, assets, accounts; same task shape, another country); `ces_validated_turnout` and `anes_voting_2026` predict voters. Not a duplicate.
- Better data: quick look only: MIT Election Data and Science Lab returns (House 1976-2024, Senate; Harvard Dataverse, CC0) as an alternative label source, matched by state, district and name (no FEC id); no record.
- Papers and pages: the bulk-data page and its file descriptions; Jacobson's work on campaign spending and election outcomes (not read).
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs: the race (state, district) to score within races, if the curator wants that.
- Risks for /add-dataset: incumbency (`CAND_ICI`) dominates House outcomes, uncontested races are trivial (drop or flag); receipts and expenditures after election day and post-election debt retirement leak (cut at a date before the election, LEAK-10); `weball` totals cover the full cycle (not as-of; drop or rebuild from transactions); result-to-`CAND_ID` matching (the result reports may carry FEC ids; else MEDSL name matching); individual contributors' names and addresses dropped (FEC terms bar commercial use). Open download, no key; a script can fetch the zips.
- Priority: gap + (social science thin), use case 0 (a reading), source + (FEC file descriptions), shape + (thousands of candidates over ~20 cycles, transaction children), risk - (label in a separate report, race dependence, incumbency).
