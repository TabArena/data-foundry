---
unique_name: psid_marriage_history
name: PSID Marriage History File 1985-2023
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Target: Revised Later'
- 'Entities: Recur'
original_source: Website
collection_period: 1985-2023
domain: social science
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://psidonline.isr.umich.edu/documents/psid/intro/mh85_23intro.pdf
- https://simba.isr.umich.edu/Zips/ZipMain.aspx
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 65,226 dated marriage records of PSID individuals (1985-2023 waves) with the month and year of marriage, separation and divorce or widowhood; a divorce-prediction task needs the predictors joined from the PSID individual and family files, and no decision that uses the prediction is named.
- Source: Panel Study of Income Dynamics (Survey Research Center, University of Michigan), "1985-2023 Marriage History File Documentation (Release 2)", December 2025 (read 2026-12-01 from the psidtest mirror; the psidonline copy returned 403): "details about marriage events of eligible people living in a PSID family at the time of the interview in any wave between 1985 and 2023"; "a total of 65,226 records", "one-record-per-marriage"; 20 variables MH1-MH20 (individual and spouse ids, sex, month and year born, order of the marriage, month and year married, status of the marriage, month and year widowed or divorced, month and year separated, year most recently reported, number of marriages, last known status); "designed to be linked to the 1968-2023 Individual File"; available from the PSID data centre (free with registration).
- Use case: none the source states; a researcher's divorce-hazard model, or a counselling or policy programme targeting couples at risk (our framing); fit approximate; collection: a complete retrospective history in 1985 updated at every later wave, `Samples: Over Time`, `Time: Dated` (month and year of each event); the end of a marriage after a varying delay and a status updated while the marriage lasts, `Target: Varying Delay`, `Target: Revised Later`; several marriages per person and both spouses' records of one marriage, `Entities: Recur`; type Survey (a panel survey's own answers, kept with their dates, SPLIT-34 rule 3).
- Split: [SUR.meets] the surveyed population at a later round → Order and windows step on the year married → [ORDER.order] yes (recorded dates) → [ORDER.windows] likely yes (marriages over decades) → leaf [L-ORDER.windows] (Temporal · windows on the year married); open: a fixed outcome horizon (divorce within N years) with only closed windows in training (SPLIT-10), the retrospective pre-1985 marriages, and the couple as the unit (two records per marriage).
- Siblings and duplicates: `nsfh_marriage_to_divorce` (2nd Tier, 1; the record this was found for): another survey, not a duplicate (PROV-4). `perth_property_prices_2024` and `protein_model_quality_rf_pcp` match "PSID" only by text. No other PSID record.
- Better data: found as better data for `nsfh_marriage_to_divorce` (no further search round).
- Papers and pages: the PSID user guide (2023, Section 8) and this file's codebook (MH85_23).
- Metric: none found (the file documentation; no prediction task is published with it), so the fallback for the target the definition picks (MET-1); inputs none.
- Risks for /add-dataset: the predictors (education, income, age at marriage, children) come from joining the individual and family files by wave (heavy joins, as of the marriage date, LEAK); right-censoring by attrition and the last reported wave; two records per marriage (group by couple, USE-10); registration and PSID conditions of use (`sources_access.md`).
- Priority: gap + (social science thin), use case 0 (none stated), source + (documented by the PSID), shape 0 (the file alone holds only dates and ids), risk - (heavy joins, an unclear target).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `nsfh_marriage_to_divorce`: marriage events of every individual in a PSID family 1985-2023 with month and year and how the marriage ended; free with registration.
