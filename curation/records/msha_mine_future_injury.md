---
unique_name: msha_mine_future_injury
name: MSHA mine data (mines, inspections, violations, accidents)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: GOV Website
collection_period: 2000-2026
domain: industry & manufacturing
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.msha.gov/data-reports
- https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: MSHA's own weekly open data, 20 files keyed by mine id and inspection event number, give each mine-year an inspection, violation, injury and employment history to aggregate; "a reportable injury in the next year" is our target, and `msha_mine_injury_frequency` is a 2013-2016 cut of the same source.
- Source: US DOL Mine Safety and Health Administration, Open Government Data (arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp, read 2026-12-17): pipe-delimited zipped text, updated every Friday, from 1/1/2000 (Mines from 1/1/1970). Tables the task needs and joins: `Mines` (Mine ID unique) 1-N `Inspections` ("every mine inspection conducted by MSHA beginning on 1/1/2000", Event Number unique, Mine ID) 1-N `Violations` (Event Number; vacated ones excluded) ; `Mines` 1-N `Accident Injuries` (document number, Mine ID: "all accidents, injuries and illnesses reported by mine operators and contractors"); `Mines` 1-N `Employment/Production` quarterly and yearly (Mine ID, year, hours, production); also assessed and contested violations, dust and noise samples, controller/operator history. At least 5 tables, non-trivial merge (one-to-many histories per mine). Entity: the mine-year; count not read (scout: about 30k mines, 100k+ mine-years; the sibling has 53,746 mine-years for 2013-2016).
- Use case: MSHA by law inspects every underground mine four times and every surface mine twice a year, so routine visits are not chosen by a model; MSHA does choose mines for impact inspections and for its Pattern of Violations screening from violation and injury history (named on MSHA's pages, not read here); the operator's safety programme is the other actor. Target (lost-time injury in the next year, or an injury rate with hours as exposure) is ours; fit approximate. Collection: dated inspections, violations and accidents over 2000-2026; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (`[LOG.meets]` cases after the data, windows on the year); open: mines recur every year (SPLIT-9: a mine's earlier years are its history, held as features, not as rows across sides).
- Siblings and duplicates: `msha_mine_injury_frequency` (`TBD -> Yes`, p3): the SOA 2018 exam's mine-year table (CASdatasets usMSHA1316), one table, no mine id, injury count with hours; this record is the raw source with the history tables, a version of the same source (PROV-6): the curator decides which enters. `osha_inspection_violations` is the OSHA analogue. External collections: none found.
- Papers and pages: the MSHA files above; the SOA exam via the sibling.
- Metric: none found for the next-year task (the sibling's source scores Poisson deviance on counts); fallback.
- Risks for /add-dataset: injuries reported late or amended; contractor injuries attach to the mine; exposure from the employment table (offset or rate); abandoned and intermittent mines; violations contested or vacated later (`Target`/`Features: Revised Later` to check). Licence/access: US government work, public domain; open download, no sign-in.
- Priority: gap 0 (industry & manufacturing not thin), use case + (MSHA's impact inspections and POV screening pick mines by history), source + (MSHA, field definitions per file), shape + (many mine-years, 5+ tables, mixed types), risk - (overlaps the sibling, joins, target ours).
