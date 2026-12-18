---
unique_name: fr_baac_road_accident_severity
name: France BAAC road injury accidents (caracteristiques, lieux, vehicules, usagers)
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
original_source: GOV Website
year: '2013'
collection_period: 2005-2025
domain: social science
required_split:
- Temporal (NON-IID)
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.data.gouv.fr/datasets/bases-de-donnees-annuelles-des-accidents-corporels-de-la-circulation-routiere-annees-de-2005-a-2024
- https://www.data.gouv.fr/datasets/bases-de-donnees-annuelles-des-accidents-corporels-de-la-circulation-routiere-annees-de-2005-a-2025
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: France's police file of every injury road accident (BAAC, ONISR), 2005-2025, in 4 yearly tables plus a vehicle-registration add-on; the accident's worst injury (killed within 30 days, hospitalised, slight, unhurt) from the scene, its vehicles and its road users, the French counterpart of `stats19_collision_severity`.
- Source: Ministère de l'Intérieur / Observatoire national interministériel de la sécurité routière (ONISR), "Bases de données annuelles des accidents corporels de la circulation routière - Années de 2005 à 2025", data.gouv.fr (created 2013-07-08, modified 2026-12-01, Licence Ouverte `fr-lo`): "les bases de données de 2005 à 2025 sont désormais annuelles et composées de 4 fichiers (Caractéristiques – Lieux – Véhicules – Usagers)"; some user and vehicle fields are withheld for privacy (CADA opinion of 2 January 2012); "Les données sur la qualification de blessé hospitalisé depuis l'année 2018 ne peuvent être comparées aux années précédentes". 111 resources, with the BAAC form and the coding guide. Previewed the 2024 files (2026-12-17): `caract` 54,403 accidents x 15 (`Num_Acc`, date and time, light, department and commune, built-up area, junction, weather, collision type, lat/long); `lieux` 70,249 rows x 18 (road category, lanes, profile, plan, surface, infrastructure, speed limit; more rows than accidents, so one-to-many); `vehicules` 92,677 x 11 (`id_vehicule`, category, fixed and mobile obstacle, point of impact, manoeuvre, engine); `usagers` 125,188 x 16 (`id_vehicule`, seat, user category, `grav`, sex, birth year, trip purpose, safety equipment, pedestrian fields); `vehicules-immatricules-baac-2024` 83,731 x 7 (CNIT type code, vehicle category, vehicle age), keyed by `Id_accident` in another format.
- Tables and joins: the task needs 4 tables, `caract` 1:1 the accident, `lieux` 1:n on `Num_Acc`, `vehicules` 1:n on `Num_Acc`, `usagers` 1:n on `Num_Acc` + `id_vehicule` (the registration file a fifth); entity the accident, 54,403 in 2024, on the order of 1M over 2005-2025 (not counted). The merge is non-trivial: vehicles and users are child rows to aggregate (counts and mixes of vehicle categories, obstacles, impacts, user categories, ages, safety equipment), and the target itself is an aggregate of `usagers.grav`.
- Use case: no prediction actor in the source (ONISR publishes statistics). Closest decision: at the report of an injury accident, the emergency dispatch or a road authority estimates how severe it is from the scene and the vehicles and people involved; fit approximate. Collection `Samples: Over Time`, `Time: Dated` (day, month, year, time per accident), `Target: Fixed Delay` (killed counts deaths within 30 days); no entity recurs; type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] cases after the data (accidents of a later year), then the order step on the accident date with 21 yearly windows; open: the 2018 change in recording hospitalised injuries (a change in recording, so whether pre-2018 years train at all) and the overseas territories added from 2019.
- Siblings and duplicates: `stats19_collision_severity` (AI `TBD -> Yes`, priority 3: Great Britain's STATS19, the same task on another country's police file), `nhtsa_crss_crash_severity` (AI `TBD -> Yes`), `chicago_traffic_crashes` (`Yes`, one table): the same use-case family, another source each, so no duplicate (PROV-4); the curator may want one or two. No other record of BAAC (grep BAAC, ONISR, accidents corporels). External collections: Kaggle mirrors of 2005-2016 ("Accidents in France"), not checked.
- Papers and pages: the data.gouv.fr page, the BAAC form and the coding guide (not opened); ONISR's labelled indicators.
- Metric: none found (the page defines statistics, no prediction task), so the fallback `log_loss` for the classes (MET-1, MET-8); inputs none.
- Risks for /add-dataset: `usagers.grav` is the label (aggregate it, then keep only non-outcome user fields; LEAK-10); whether uninjured users are listed in all years and for all user categories (a pedestrian appears only when injured, so the user mix may carry the label; check); the 2018 recording change of `hospitalisé` (PROV-13, a class-dependent change by year); the killed class is rare (TP-8 per window); the CNIT add-on's key format differs from `Num_Acc`. Open data, no registration, Licence Ouverte; a script can fetch every file from data.gouv.fr.
- Priority: gap + (social science has 3 accepted datasets; multiclass is thin), use case 0 (no actor in the source), source + (ONISR, coding guide), shape + (about 54,000 accidents a year over 21 years, 4 joined tables with child aggregation), risk - (label built from a child table, the 2018 recording change, a sibling task already screened).
