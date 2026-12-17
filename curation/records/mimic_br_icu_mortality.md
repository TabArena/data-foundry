---
unique_name: mimic_br_icu_mortality
name: MIMIC-BR (Brazilian ICU database)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Time: Within Entity'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: Other
year: '2026'
collection_period: Unknown
domain: medical & healthcare
problem_type: TBD
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.physionet.org/content/mimic-br/
- https://doi.org/10.13026/mkg6-8h16
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: MIMIC-BR, 28,799 adult ICU patients with 34,217 hospital visits at Hospital Israelita Albert Einstein (three unnamed years between 2015 and 2025) in OMOP CDM; a true relational database, but the `death` table holds only 87 rows, so the mortality target the record's name proposes is very rare or incompletely captured; length of stay or readmission would be the task.
- Source: Steil, Vanhoz, de Lima Freitas, ... Pereira, MIMIC-BR on PhysioNet (v1.0.0 of 21 May 2026, v1.0.1 of 9 Aug 2026, doi 10.13026/mkg6-8h16); no data paper found. As published, rows per table: person 28,799, visit_occurrence 34,217, visit_detail 113,099, condition_occurrence 40,734, procedure_occurrence 144,367, drug_exposure 891,732, measurement 1,384,509, observation 663,814, death 87, drug_era 681,129, condition_era 95,938; dates shifted per patient, years withheld; OMOP vocabularies from ATHENA separately. Task tables: visit_occurrence N:1 person, 1:N visit_detail, 1:N measurement, 1:N drug_exposure, 1:N condition_occurrence (+ death or the next visit for the label): 6-7; entity the hospital visit (34,217 rows); the merge is non-trivial.
- Use case: the page's "predictive models and clinical decision support tools suited to Brazilian and Latin American populations", no decision; an ICU team at 24 h estimating length of stay or readmission (our reading); fit approximate. Collection: visits over three years whose calendar is lost (per-patient shift); patients recur (1.19 visits each); type Clinical Study.
- Split: leaf [L-PLACE.units] because the use case meets another hospital ([CLI.meets] another site), the release is one hospital ([PLACE.several] no) and patients recur ([PLACE.units] yes); open: none beyond the target.
- Siblings and duplicates: `mimic_iv` (1), `eicu_collaborative_research_database` (2), `hirid_icu` (2), `amsterdamumcdb` (2): other hospitals, no duplicate (PROV-4). The name "MIMIC-BR" is a brand, not a MIMIC subset.
- Better data: none found (a quick look at the publisher's other releases and PhysioNet/registry neighbours; the run's data scouts searched this domain).
- Papers and pages: https://www.physionet.org/content/mimic-br/ (asks users to cite Pollard et al. 2026, the PhysioNet platform paper).
- Metric: none found (PhysioNet page), so the fallback.
- Risks for /add-dataset: the target (87 deaths among 28,799 ICU patients is far below any ICU mortality, so death capture is likely incomplete: `Data Quality Issue` to check before mortality is used); OMOP concept mapping needs the ATHENA vocabularies; v1.0.1 changed the cohort filter. **How the data is fetched:** PhysioNet credential, CITI training, the Contributor Review Health Data DUA 1.5.0 and the contributors' review of each study; no redistribution; `blocked on data` until a curator holds access.
- Priority: gap 0 (medical not thin), use case 0 (no decision named), source + (PhysioNet page of a large hospital), shape + (34,217 visits, 6-7 joined tables), risk - (unclear target: 87 deaths; contributor-review access): 2.
