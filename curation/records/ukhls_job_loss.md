---
unique_name: ukhls_job_loss
name: 'Understanding Society (UKHLS): job loss from earlier waves'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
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
collection_period: 2009-2024
domain: social science
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.understandingsociety.ac.uk/documentation/mainstage/dataset-documentation
- https://www.understandingsociety.ac.uk/documentation/mainstage/user-guides/main-survey-user-guide/list-of-data-files-and-their-descriptions
- https://doc.ukdataservice.ac.uk/doc/6614/mrdoc/UKDA/UKDA_Study_6614_Information.htm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: Understanding Society interviews every adult of about 40,000 UK households each year (waves 1-15, 2009-2024, UK Data Service SN 6614), one file per respondent type per wave keyed on `pidp`; a job loss (employed at wave t, unemployed or laid off at t+1) is a buildable target with a household and income history, in a thin domain; the file list is unverified (403), and the End User Licence bars online data tools including AI.
- Source: ISER, University of Essex, Understanding Society main survey, SN 6614 (21st edition, April 2026, waves 1-15 with the harmonised BHPS 1991-2009; UKDS catalogue). Files: each wave has the same root names with a wave prefix (`a_` to `o_`): indresp (adult interview), hhresp (household), indall (all household members), egoalt (relationship grid), income (income sources, 1:N), child, youth, plus cross-wave xwavedat (main survey user guide, as reported by the UKDS pages; the user-guide file list returned 403, so the employment-history files the scout names (jobhist, annual event history) are unverified). Tables the task needs: xwavedat (person, 1 row per pidp, roughly 90k persons over time, unverified) with indresp by wave (1:N), hhresp (N:1 per household-wave), income (1:N per person-wave), egoalt (1:N), and the employment spells if they exist as a file. About 5-6 of 15+ tables used per wave (count unverified); non-trivial merge (person-wave histories, household and income children).
- The 1:N history: mostly wave records (one row per person and wave); the annual event history questions (employment spells since the last interview) give dated spells, which would make a real event history if they ship as a spell file (to verify in the user guide).
- Use case: a public employment service or a lender predicting who is likely to lose a job in the next year; fit approximate (ours). Collection `Samples: Over Time` (annual waves, fieldwork over two years each), `Time: Dated` (interview date), `Target: Fixed Delay` (the next wave), `Entities: Recur`; type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after the data, [PAN.units] the same people and new ones, [PAN.calendar] a shared calendar (interview year), windows by year; open: grouping by household; overlapping fieldwork years per wave.
- Siblings and duplicates: none on UKHLS or BHPS (grep). Same task proposed on PSID (`psid_job_loss_next_wave`) and SOEP (`soep_core_first_birth_or_job_loss`), this run; another source is no `Duplicate` (PROV-4).
- Papers and pages: UKDS study page; job-loss and displacement studies on UKHLS (not read).
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs the household for grouping.
- Risks for /add-dataset: involuntary loss must be separated from quits and retirement (reason for leaving, if asked every wave); the label's wave also records the features of that wave (cut the feature period at wave t, LEAK-10); attrition. Access: UK Data Service registration and the End User Licence; commercial use needs the owner's approval; Understanding Society's user support says its data "cannot be analysed using AI or any online tools" under the EUL's clause on Online Data Tools (support issue 2337, iserredex.essex.ac.uk), so the AI agents of /add-dataset may not read the rows and no redistribution; **how the data is fetched**: a UKDS account and download after accepting the EUL, `blocked on data` until the curator decides.
- Priority: gap + (social science has 3 accepted datasets), use case 0 (ours), source + (ISER/UKDS documentation), shape + (tens of thousands of people a year, household children), risk - (the AI clause and an unverified file list).
