---
unique_name: stephenson_covid_donor_level_scrna
name: Stephenson 2021 COVID-19 single-cell multi-omics
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- Many features
original_source: Other
year: '2021'
domain: medical & healthcare
source_links:
- https://doi.org/10.1038/s41591-021-01329-2
- https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-10026
- https://covid19cellatlas.org/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: COVID-19 severity from single-cell PBMC multi-omics of 130 patients at three UK centres, a cross-sectional discovery study whose severity is the patient's state at sampling; the donor-level table would be ours to build.
- Source: Stephenson et al. 2021, "Single-cell multi-omics analysis of the immune response in COVID-19", Nature Medicine 27:904-916 (doi 10.1038/s41591-021-01329-2): "single-cell transcriptome, surface proteome and T and B lymphocyte antigen receptor analyses of over 780,000 peripheral blood mononuclear cells from a cross-sectional cohort of 130 patients with varying severities of COVID-19", from Newcastle, Cambridge and UCL. ArrayExpress E-MTAB-10026 (released 17 Mar 2021): "hospitalised COVID-19 patient peripheral blood immune cells and healthy controls donors", "in response to SARS-CoV-2 infection or LPS challenge"; processed data there and at covid19cellatlas.org (also CELLxGENE and the HCA portal).
- Use case: a clinician triaging a COVID-19 patient by expected severity from a blood draw; the severity label is the clinical state at sampling (WHO-style asymptomatic to critical), so the label is known when the blood is taken (SEL-7 doubt: whether the label is the worst status over the illness, which would make it a forward task, is not checked); fit approximate. Collection: patients sampled during 2020 (over time), calendar dates not seen in the release; one moment per patient as far as read; type Clinical Study.
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, centre) when the use case meets another hospital ([CLI.meets] another site; three centres, [PLACE.several] yes, though three groups are few for the repeats); for later patients, [CLI.dated] unknown, else the Forced step. Open: whether a sampling date or days from symptom onset ships, whether some patients were sampled repeatedly, and the enough-groups check on three centres.
- Siblings and duplicates: `combat_covid_donor_level_scrna` (COMBAT, 124 donors, this run, same kind of task, other cohort), `perez_sle_donor_level_scrna` (same construction): no duplicate.
- Better data: Ren et al. 2021, Cell, "COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas" (GEO GSE158055; 196 individuals, 171 with COVID-19, 284 samples, about 1.46 million cells, China 2020; counts from memory of the paper, not read today): more donors for the same severity task; no record.
- Papers and pages: Stephenson et al. 2021; the proposal (item 13) names it as cohort SC2.
- Metric: none for a prediction (a discovery study; the abstract read), so the fallback (`roc_auc` or multiclass `log_loss`; MET-8).
- Risks for /add-dataset: the target's definition and moment (SEL-7, USE-3); the donor table built from per-cell annotations made on the same profiles (LEAK-27); centre and severity are confounded (USE-8); LPS-challenged and control donors to drop or keep; ~130 patients (TP-5).
- Priority: gap 0, use case 0 (written by us), source + (Nature Medicine, ArrayExpress), shape - (130 patients), risk - (label moment, derived table, better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- Stephenson 2021 COVID-19 single-cell multi-omics: SC2: severity; 130 patients, 3 centres; access: open (processed); raw EGA; the paper's use: Proposal only, no experiments: SC2 cohort; remarks: Data portal link not given in proposal.
