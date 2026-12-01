---
unique_name: ukb_ppp_olink_incident_disease
name: UK Biobank Pharma Proteomics Project (UKB-PPP, Olink Explore 3072)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Target: Varying Delay'
- Many features
original_source: Other
year: '2023'
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1038/s41586-023-06592-6
- https://doi.org/10.1038/s41591-024-03142-z
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: a large real cohort (tens of thousands of people) with about 2,900 measured plasma proteins and registry follow-up for incident disease, a strong and direct prognosis use case; access is by an approved UK Biobank application and the analysis must run in its platform, which is the main risk.
- Source: the UK Biobank Pharma Proteomics Project (UKB-PPP), a pre-competitive consortium of 13 biopharma companies; Sun et al., "Plasma proteomic associations with genetics and health in the UK Biobank", Nature 622:329-338, 2023 (doi 10.1038/s41586-023-06592-6): plasma of 54,219 participants, 2,941 assays on 2,923 unique proteins (Olink Explore 3072). As a task: one row per participant, the proteins plus age and sex (and clinical covariates), the target the time to an incident disease from linked hospital and death records (right-censored); the Zotero paper counts about 46.6k randomly selected participants (I could not open the paper's Methods to confirm; the rest of the 54,219 are consortium-selected and COVID-imaging participants as I recall the design).
- Use case: a physician or health system, at a health check, estimates a person's 10-year risk of a disease from a blood panel to decide screening or prevention; fit direct. Collection: baseline plasma drawn at recruitment (2006-2010), outcomes accrue by follow-up (`Samples: Over Time`, `Target: Varying Delay`, censored at the end of follow-up); whether the release dates each participant I did not verify (UK Biobank records the assessment date per participant, as far as I know), so no `Time:` tag; one row per person, `Entities` do not recur; type `Clinical Study` (a cohort labelled by follow-up outcomes).
- Split: leaf [L-PLACE.groups] (assessment centre hold-out, the Zotero proposal's split) or the Order and windows step on the assessment date, via CLI.meets and CLI.dated; open: whether the use case is a later person or another centre, whether the assessment date ships (then the type would change to Dated Event Log under SPLIT-34), the 22 assessment centres as groups.
- Siblings and duplicates: none for UK Biobank among `curation/records/` (grep ukb, biobank, olink: only `aric_somascan_proteomics`, another cohort and platform, and two body-composition records that mention it). Related work on the same data: Carrasco-Zanini et al., Nature Medicine 2024, proteomic signatures for 218 diseases (10-year risk better than clinical models for 67); an atlas of 53,026 adults (Cell, 2024).
- Better data: none found for the task; UKB-PPP is the largest proteomic cohort with incident disease I found (searched the papers that cite it).
- Papers and pages: Sun et al. 2023 (the data paper; pQTL mapping, no prediction task); Carrasco-Zanini et al. 2024 (risk prediction; scored C-index for 10-year risk).
- Metric: none from the data paper; the prediction papers score the C-index (a survival measure, one of several, MET-5); so the fallback, `roc_auc` on a fixed-horizon event (MET-1); inputs the time and event columns.
- Risks for /add-dataset: access (an approved UK Biobank application, data stays in the research platform, no redistribution; licence terms are no reject, EV-4, but the build and the published definition must work without shipping rows); about 2,900 features with Olink NPX values and sub-LOD missingness; which disease(s) to pick (many incident outcomes, a multi-target choice); prevalent cases at baseline must be removed (SEL-7); right-censoring; the sample selection (randomly selected versus consortium-selected participants differ in enrichment, a leak or bias to check).
- Priority: gap -, use case +, source +, shape + (46k+ rows, thousands of features), minus for the access risk.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- UK Biobank Pharma Proteomics Project (UKB-PPP, Olink Explore 3072): Task PR1: time to incident disease from ~2,923 plasma proteins + age/sex; survival; ~46.6k randomly selected of 54,219 participants; access: restricted (UK Biobank RAP, no redistribution); the paper's use: Proposal only, no experiments: PR1, centre hold-out, C-index/IBS; remarks: Controlled; must run inside UKB platform. Not eligible for a redistributable benchmark.
