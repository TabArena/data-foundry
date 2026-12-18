---
unique_name: nl_rdw_vehicle_inspection_defects
name: 'RDW open data: vehicles, APK inspections and defects'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- 'Features: Read Later'
- Dated Event Log
original_source: GOV Website
collection_period: Dec 2023 - Dec 2026
domain: industry & manufacturing
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://opendata.rdw.nl/d/m9d7-ebf2
- '# Geconstateerde Gebreken (defects found per plate and inspection)'
- https://opendata.rdw.nl/d/a34c-vvps
- '# Keuringen (expiry date of the latest APK per plate)'
- https://opendata.rdw.nl/d/vkij-7mwc
- '# Gebreken (the defect catalogue)'
- https://opendata.rdw.nl/d/hx2c-gt7k
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and papers, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the Dutch vehicle registry (16.9 million plates) with every APK defect found since December 2023 (24.6 million rows, 7.0 million plates) and the latest APK expiry per plate; a vehicle's defects at its next APK from its registry row and earlier defects is a 3-table task with a real history, but clean inspections are not recorded, the defect table keeps only a rolling three years, and the source names no task.
- Source: RDW (Dienst Wegverkeer), opendata.rdw.nl (Socrata), rolling releases; licence Public Domain / CC0 (API metadata, data.overheid.nl). As published (counts by the API, 2026-12-17): `Gekentekende_voertuigen` m9d7-ebf2, 16,914,126 plates (kenteken, voertuigsoort, merk, handelsbenaming, vervaldatum_apk, datum_eerste_toelating, catalogusprijs, massa, cilinderinhoud, wam_verzekerd, ... about 90 columns; sub-tables for fuel, body and axles join on kenteken); `Geconstateerde Gebreken` a34c-vvps, 24,632,983 rows on 6,984,862 plates, 2023-12-18 to 2026-12-15 (kenteken, inspection type, report date and time, gebrek_identificatie, number found; 22.7M light-vehicle APK, 1.8M heavy); `Keuringen` vkij-7mwc, 12,407,950 plates (expiry of the latest APK); `Gebreken` hx2c-gt7k, 1,003 defect codes with articles and validity dates. Task tables: the entity is a vehicle at an APK (plates up to 16.9M); the registry row is a many-to-one lookup, earlier defects of the plate join one-to-many on kenteken and date (counts by code family through the catalogue), the next APK's defects are the target; 4 tables, non-trivial merge.
- Use case: a fleet owner, a used-car buyer or the RDW's supervision of inspection stations estimates which vehicles will show defects at their next APK (our reading; RDW states no task); fit approximate. The target is built by our rule: an APK with at least one defect row on its date; an APK without defects leaves no row, and its date is known only through the latest expiry in `Keuringen` (expiry minus the validity period), so only each plate's latest clean inspection can be recovered. Collection: defects dated to the minute, the registry read at download, vehicles recur; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the time key) because the model meets later inspections ([LOG.meets]); open: three years of defects hold few yearly windows, and the negatives exist only for each plate's latest inspection ([ORDER.windows]).
- Siblings and duplicates: no RDW record (`grep` RDW, APK, kenteken). External collections: none found.
- Better data: none found in a quick look.
- Papers and pages: the RDW dataset pages and API metadata; no paper found.
- Metric: none found; fallback roc_auc / log_loss (MET-8); inputs none.
- Risks for /add-dataset: the registry is today's state (vervaldatum_apk, wam_verzekerd, datum_tenaamstelling and `Keuringen` move after the inspection: `Features: Read Later`, LEAK-10); negatives only for the latest inspection (USE-5: the target's definition decides which inspections enter); defects repaired on the spot are recorded too (a defect found, not a failed APK); validity periods differ by age and fuel. Licence/access: CC0, open download (Socrata CSV export or API; the vehicle table is several GB).
- Priority: gap 0, use case 0 (none stated), source + (a government registry with column documentation), shape + (millions of vehicles, 4 tables, real histories), risk - (target built by our rule from incomplete negatives).
