---
unique_name: eu_opentender_single_bidding
name: opentender.eu (DIGIWHIST) procurement data
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
collection_period: 2007-2024
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://zenodo.org/record/14006724
- https://data.open-contracting.org/en/publication/94
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 1: the record's Zenodo deposit is OpenTender's OCDS export for the EU institutions only (1,306 processes in `main.csv`), flattened into 13 CSVs whose children are the lots, bids and awards of the same process; single bidding from the call is the TED task already screened as `ted_public_procurement_single_bid`, and OpenTender's national publications are the larger data.
- Source: OpenTender platform and Government Transparency Institute, "European Union: OpenTender", Zenodo 14006724 (published 2024-10-29, no licence field): OpenTender "collects, transforms and publishes contracting data from 35 jurisdictions ... The data come from Tenders Electronic Daily (TED) and from national procurement portals"; this deposit is the EU-institutions publication. Files (sizes in bytes): `main.csv` 502,268, `tender_lots.csv`, `tender_items.csv`, `tender_documents.csv`, `bids_details.csv`, `bids_details_tenderers.csv`, `bids_statistics.csv`, `awards.csv`, `awards_suppliers.csv`, `awards_items.csv`, `awards_documents.csv`, `parties.csv`, `parties_additionalIdentifiers.csv`. Previewed 2026-12-17: `main.csv` 1,306 rows (id, date, ocid, buyer id and name, procurement method and category, title, description, award criteria, value, tender-period end), `tender_lots.csv` 1,522, `bids_statistics.csv` 1,199 (`measure`, `value`, `relatedLot`), `awards.csv` 1,090. The OCDS Data Registry's page of the same publication: CC BY-NC-SA 4.0, January 2007 to December 2024, "no longer updated by the publisher", 22,433 tenders and 36,812 awards; that count and the deposit's 1,306 rows disagree (not resolved).
- Tables and joins: `main` 1:1 the process (entity, 1,306 here), `tender_lots` 1:n, `bids_statistics` 1:n per lot (the bid count, so the label), `bids_details` 1:n, `awards` 1:n, `parties` 1:n, on `_link_main`. Fewer than 3 tables carry call-time features (process and lots); bids and awards are post-outcome; the history a model would aggregate (a buyer's past single-bid share) is a self-join of `main` on `buyer_id`, not a child table. So the merge is lookups and nested children of one process, not child histories.
- Use case (written by the curation): a buyer or an oversight body, at publication of a call, flags calls likely to draw a single bid; fit approximate. Collection `Samples: Over Time`, `Time: Dated` (`date`, tender-period end), `Entities: Recur` (buyers); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] cases after the data, windows on the call date; open: none beyond the size.
- Siblings and duplicates: `ted_public_procurement_single_bid` (AI `TBD -> Yes`, priority 2): the same single-bidding task on TED notices, of which OpenTender's EU-institutions data is a reprocessed subset; another publisher's processing (PROV-4, PROV-7), so no `Duplicate` by provenance, but the TED record already covers the task for above-threshold contracts. `worldbank_ipf_contract_awards` (another procurement system). External collections: the OCDS Data Registry publications per country.
- Better data: OpenTender's national publications on the OCDS Data Registry (data.open-contracting.org, publications per country, 2006-2024, CSV/JSON/Excel), which add below-threshold national tenders; licences differ by country (CC BY-NC-SA 4.0 on several pages).
- Papers and pages: Fazekas and colleagues' single-bidding indicator work (the DIGIWHIST project), not read this round.
- Metric: none found (Zenodo, registry page), so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: tiny as deposited (1,306 processes); bids, awards and suppliers are post-outcome (LEAK-10); bidder counts missing in several countries per the scout (check the share of lots with a bid count); overlap with the TED record. Open download; licence CC BY-NC-SA 4.0 on the registry (no criterion, EV-4).
- Priority: gap 0, use case 0 (ours), source + (GTI, OCDS standard), shape 0 (1,306 processes; fewer than 3 tables of call-time data), risk - (overlap with the TED record, small).
