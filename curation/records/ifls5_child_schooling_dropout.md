---
unique_name: ifls5_child_schooling_dropout
name: 'Indonesia Family Life Survey (IFLS-5): child schooling dropout / stunting'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Website
collection_period: 1993-2015
domain: education
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.rand.org/well-being/social-and-behavioral-policy/data/FLS/IFLS/access.html
- https://www.rand.org/well-being/social-and-behavioral-policy/data/FLS/IFLS/datadoc.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the Indonesia Family Life Survey followed about 30,000 households' members over five waves (1993, 1997, 2000, 2007, 2014-15) with book files per topic and a community and facility survey; a child leaving school by the next wave is buildable, but the waves are seven years apart since 2000, so the task has two usable transitions and a long horizon, and the record also proposes stunting, a second target.
- Source: RAND with Universitas Gadjah Mada and SurveyMETER, IFLS public-use files (register to download, rand.org; file names from the scout and RAND/World Bank catalogue snippets, unverified). Books per wave: household roster (book K, AR), individual books on education (DL, with a retrospective schooling history: entry and exit years by level), health (KK, US anthropometry), marriage (MA), employment (TK), fertility (BR), child books (5), and the community-facility survey (CF, FKU) joined by community id. Tables the task needs: roster (child-wave, about 50k individuals in IFLS-5 per the scout) with 1:N DL schooling, US anthropometry, the household's expenditure and assets books (N:1 household), the parents' education and employment (N:1 via roster), and the community school facilities (N:1 community). About 6-8 of 30+ book files used (unverified); non-trivial merge.
- The 1:N history: wave records plus one real retrospective history (DL, years of school entry, grades and leaving); not a dated event log.
- Use case: an education ministry or NGO targeting cash transfers or support at children at risk of leaving school; fit approximate (ours; IFLS is a research survey). Collection `Samples: Over Time` (five waves), `Time: Dated` (interview date), `Target: Fixed Delay` (the next wave, 3-7 years), `Entities: Recur`; type `Panel Data`.
- Split: [PAN.when] after the data; [ORDER.windows] fails (two or three transitions), so the forced step or leaf [L-PAN.new-units] (new households, grouped by household or community); open: the horizon (the DL history allows a yearly label from the retrospective dates, which would give more windows).
- Siblings and duplicates: `chile_school_dropout_mineduc` (`TBD -> Yes`, priority 4, administrative registry, millions of students, yearly label): the same task with much better data for the use case (yearly, full population); `indonesia_dhs_2017_contraceptive_method` (another Indonesian survey, other task). Not a `Duplicate` (another source, PROV-4).
- Papers and pages: RAND IFLS user guides (not read); studies of schooling and dropout in Indonesia on IFLS (not read).
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs household or community for grouping.
- Risks for /add-dataset: seven-year gaps (age at baseline decides most of the label: a primary-school child at wave t is out of school by age at t+7 by design; define the label by age band, TP-4 with an age-only rule); split-off households tracked by RAND's ids; two targets proposed (pick one). Access: one-time registration at RAND; users "may not distribute the IFLS Public Use Data files to others"; restricted files (coordinates) by application; nothing found on AI use (to check with RAND); **how the data is fetched**: a RAND registration and download, `blocked on data` until an account exists.
- Priority: gap + (education thin), use case 0 (ours), source + (RAND documentation), shape 0 (few transitions over long gaps), risk - (better yearly data for the task in `chile_school_dropout_mineduc`; age decides much of the label).
