---
unique_name: iati_aid_activity_completion
name: IATI aid activities (activity, participating org, transaction, budget, result/indicator, location, sector, policy marker)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Revised Later'
- 'Entities: Recur'
- 'Features: Revised Later'
original_source: Website
domain: social science
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://iatistandard.org/en/iati-tools-and-resources/iati-datastore/
- https://iatistandard.org/en/iati-tools-and-resources/bulk-data-service/
- https://iatistandard.org/en/iati-standard/203/codelists/activitystatus/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: about a million aid activities from 1,846 publishers with dated transactions, budgets, results, sectors and locations as real one-to-many children; but the proposed label, `activity-status` cancelled (5) against closed (4), is a field each publisher overwrites in its current file (no history), its use differs by publisher, and no source names a prediction on it.
- Source: International Aid Transparency Initiative (IATI Standard v2.0x, XML per publisher file); Datastore (search exports in XML, JSON, CSV per activity, transaction or budget; the v3 API needs a free key) and the Bulk Data Service (one ZIP of all registered XML files, refreshed within a day of the publisher's change). As published (datahub mirror, 2026-12-09, unverified): 1,038,446 activities from 1,846 publishers in 13,814 files, ZIP about 820 MB. Tables the task needs, keyed on `iati-identifier`: activity (1 row per activity: reporting org, dates planned/actual, status, aid type, finance type, flow type) 1:n transaction (dated commitments, disbursements, expenditures), 1:n budget (periods), 1:n sector, 1:n recipient country/region and location, 1:n participating-org, 1:n result/indicator/period, 1:n policy-marker, 1:n related-activity, document-link: about 8-10 of ~12 element groups used, 7-8 of them one-to-many children, lookups the codelists (sector, org type, aid type); the Datastore flattens only activity, transaction and budget, the rest must be parsed from XML (count of element groups from the scout and the Standard, not counted on files). Entity: activity, ~1.04M (all statuses; closed and cancelled a subset, not counted). Merge non-trivial (transaction histories and budgets to a cut-off).
- Use case: a donor's portfolio monitor or a recipient-government aid office flagging activities at risk of cancellation or of under-disbursement; a reading (the Standard publishes data for transparency, no prediction named); fit approximate. Collection `Samples: Over Time` (activities start 2011 onward, some earlier), `Time: Dated` (activity-date start/end, transaction dates), `Target: Revised Later` (status is the publisher's current value, overwritten; no dated status history in the files), `Entities: Recur` (publishers and recipient countries), `Features: Revised Later` (budgets, results and descriptions are edited in place); type `Panel Data` approximated (activities with dated transactions; the files are a current snapshot of each publisher).
- Split: leaf [L-ORDER.windows] because the model meets later activities (actual start date as the time key, label only for activities ended by the cut); open: whether archived bulk snapshots exist to date the status (the Bulk Data Service keeps the current copy only), and whether to group by publisher (status conventions differ).
- Siblings and duplicates: none of IATI (grep iati, aid activity); `worldbank_ida_statement_of_credits`, `worldbank_fif_contributions`, `wri_china_overseas_finance_inventory` are other aid-finance tables with other targets.
- Better data: AidData's Project Performance Database (https://www.aiddata.org/data/project-performance-database, evaluators' success ratings of ~20,000 projects from about a dozen donors; not opened) has an evaluated outcome instead of a publisher's status field; quick look only, no record.
- Papers and pages: the IATI Standard and its codelists; Honig (2019) and the AidData PPD papers on project success (not read).
- Metric: none found (IATI pages; no competition), so the fallback `roc_auc` (MET-1).
- Risks for /add-dataset: label quality (cancelled is rare and used differently per publisher; many ended activities stay at implementation status), a current-snapshot label with transactions and budgets that run to the end (cut at a reference date after the actual start, LEAK-10), duplicated activities reported by funder and implementer (`participating-org`, `related-activity`); licence per publisher (CC BY, CC0, ODC-BY, PDDL, some non-commercial or unspecified: filter by the registry's licence field); open bulk ZIP, a script can fetch it (the v3 API needs a free key).
- Priority: gap + (social science thin), use case 0 (a reading), source + (IATI Standard, codelists), shape + (1M activities, dated children), risk - (overwritten status label, publisher heterogeneity), better data - (AidData PPD).
