---
unique_name: ctu_accidents_severity
name: 'CTU relational repository: Accidents'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
original_source: GOV Website
collection_period: 1995-2006
domain: social science
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://relational.fel.cvut.cz/dataset/Accidents
- https://www.policija.si/o-slovenski-policiji/statistika/prometna-varnost
- https://huggingface.co/datasets/stanford-star/redelex
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: Slovenian police records of every road accident 1995-2006 (508,993 accidents, 954,036 persons), target the accident class, which is the worst injury among its persons (a rule over the persons table, SEL-5); only two real tables, and the police publish them as one flat file per year, now 1995-2026.
- Source: Policija (Slovenian police), "Prometna varnost" statistics page: one zip per year (pn1995 ... pn2026), each a single CSV of person rows with the accident's fields repeated (2024 file read: ZaporednaStevilkaPN, KlasifikacijaNesrece, date, hour, place, road, cause, type, weather, traffic, surface, coordinates, then the person's role, age, sex, injury, participant type, belt, licence years, alcohol test). CTU Relational Learning Repository (relational.fel.cvut.cz, unreachable; archived page read; mirrored as ReDeLEx `ctu-accidents` on Hugging Face, files read): "all accidents that happened in Slovenia's capital city Ljubljana between the years 1995 and 2005", but the copy holds all 59 administrative units of Slovenia and 1995-2006. Tables: nesreca (accident, 508,993) 1:N oseba (person, 954,036; median 2 per accident) and N:1 upravna_enota (64 units, population and area: a lookup); 3 tables, one child table. Entity: accident, 508,993 rows (CTU page: 503,362). Merge light (about two persons per accident to aggregate); fewer than 3 data tables, and the original is one table, so `original_data_state` set to `One Table`.
- Use case: none named; severity of an accident from the scene, as the sibling `stats19_collision_severity` (a reading: a road authority or insurer). Fit approximate. Collection: each accident dated and timed (`cas_nesreca`); the class exists with the report. Type Dated Event Log.
- Split: leaf [L-ORDER.windows] via [LOG.meets] "cases after the data", time key the accident date (ReDeLEx ships a temporal variant: val 2004-03-01, test 2005-03-01); open: none.
- Siblings and duplicates: `stats19_collision_severity` (`TBD -> Yes`, the UK analogue), `fr_baac_road_accident_severity` (this run, France), `thailand_road_accident_register_2019_2022` (`No`); no record of this source. External collections: CTU repository, ReDeLEx (accidents-original, accidents-temporal).
- Better data: the same police source now spans 1995-2026 (policija.si/baza/pn<year>.zip, 20,359 accidents in 2024, counted): a newer release of the same data (PROV-6), for the curator to take instead of CTU's cut.
- Papers and pages: CTU page (Motl and Schulte, arXiv 1511.03086); ReDeLEx (Peleška and Šír, arXiv 2506.22199: accidents, 3 tables, multiclass, macro F1).
- Metric: none from the source; ReDeLEx scores macro F1 (one benchmark's habit); fallback `log_loss`.
- Risks for /add-dataset: the target is the worst `poskodba` (injury) of the accident's persons, measured on the CTU copy: worst S (fatal) gives class S in 3,312 of 3,312, worst H gives H in 19,573 of 19,574, worst L gives L in 84,288 of 84,309; drop the injury column (SEL-5) and test what the rest predicts; class U (47,061) and P need the police codebook; persons' alcohol and expert-test values are read after the accident but before the report. Licence: the police page states no terms in the part read; open download, scriptable; CTU's own copy only through a MariaDB guest login.
- Priority: gap + (social science is thin), use case 0 (a reading, as stats19), source + (national police register), shape 0 (one child table, the original a flat file), risk - (target a rule over the persons' injuries; better data from the same source).
