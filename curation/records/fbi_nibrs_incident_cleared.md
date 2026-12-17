---
unique_name: fbi_nibrs_incident_cleared
name: FBI NIBRS master file (Group A incident reports, segment tables)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Revised Later'
- 'Entities: Recur'
- 'Features: Read Later'
original_source: GOV Website
domain: social science
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads
- https://www.icpsr.umich.edu/sites/nacjd/resources/learning-and-data-guides/nibrs-resource-guide/nibrs-file-structure
- https://www.icpsr.umich.edu/web/NACJD/studies/39270
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 3: whether a reported crime incident is cleared (by arrest or exceptionally) from the incident's offenses, property, victims and agency; millions of incidents a year with real one-to-many segments, but the offender segment is filled as the investigation goes on, the arrestee segment is the label, clearance depends on agency practice, and a policing triage model with victim and offender race is an ethics call for the curator.
- Source: FBI Uniform Crime Reporting Program, National Incident-Based Reporting System (national standard since 2021); downloads in the Crime Data Explorer (master file and per-state files, page is a JS app, not opened) and ICPSR/NACJD extract files per year (e.g. 2023, ICPSR 39270: batch header, administrative, incident-level, victim-level, arrestee-level files; not opened; ICPSR structure page returned 403). Segments per the NIBRS technical specification: administrative (incident date, hour, ORI, exceptional clearance and its date, data elements 4-5), offense, property, victim, offender, arrestee, plus Group B arrest and zero-report records, and sub-groups (weapon, injury, victim-offender relationship, bias motivation); key ORI + incident number. Task: administrative (entity) 1:n offense, 1:n property, 1:n victim (with injury, relationship), 1:n offender (only attributes known at report time: number, age, sex; see Risks), n:1 agency (ORI, population group), arrestee (label only): 5-6 tables used of about 10 segment types plus lookup codes; table counts unverified (CDE file list not read). Entity: Group A incident, about 3-5 million a year (scout, unverified). Merge non-trivial (offense, victim and property rows per incident) but within one incident, little history.
- Use case: a police department ranking incoming reports by solvability to assign detectives (solvability factors are a known practice), or researchers of clearance rates; fit approximate (the FBI publishes statistics, no prediction). Collection `Samples: Over Time` (incident dates), `Time: Dated`, `Target: Revised Later` (agencies submit arrestee segments and clearances in later months and can update the incident), `Entities: Recur` (agencies; offenders across incidents are not linked), `Features: Read Later` (offender and property details are updated after the report); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] later incidents (time key: incident date; a cut leaving time for clearances to arrive); open: the place step instead (unseen agencies, since clearance practice varies by agency), and whether the year-end master file has a fixed clearance-reporting lag.
- Siblings and duplicates: none of NIBRS (grep nibrs, clearance); `chicago_traffic_crashes` (`Yes`) is another police-report task.
- Better data: quick look only: none found (city open-data portals such as Chicago or Los Angeles publish incidents with arrest flags in one table; fewer tables).
- Papers and pages: NIBRS technical specification and user manual (Texas and Tennessee copies found, not read); ICPSR codebooks; IJIS note on the exceptional clearance element.
- Metric: none found, so the fallback `roc_auc` (MET-1).
- Risks for /add-dataset: the arrestee segment and the clearance fields are the label; offender attributes (age, sex, race) are often recorded only when a suspect is identified, so "offender known" leaks the clearance (keep only report-time fields or drop the segment) (LEAK-10); race and ethnicity of victims, offenders and arrestees as features of a policing model: SEL-1 is not triggered by the source but it is the curator's call (likely drop them); agency reporting coverage changed sharply around the 2021 transition (selection by year); fixed-width master files need a parser (the per-state CSVs or ICPSR extracts are easier). Open download (CDE, public domain); ICPSR extracts need a free ICPSR account and its terms.
- Priority: gap + (social science thin), use case 0 (a reading), source + (FBI specification), shape + (millions of incidents, several segments), risk - (offender segment read later, ethics of race features).
