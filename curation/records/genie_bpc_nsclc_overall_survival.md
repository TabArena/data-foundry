---
unique_name: genie_bpc_nsclc_overall_survival
name: AACR Project GENIE Biopharma Collaborative (BPC) NSCLC v2.0-public
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Target: Varying Delay'
original_source: Other
year: '2022'
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.aacr.org/professionals/research/aacr-project-genie/bpc/nsclc/
- https://www.aacr.org/wp-content/uploads/2022/05/GENIE-BPC-NSCLC-v2.0-public-Analytic-Data-Guide-1.pdf
- https://www.synapse.org/genie
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: GENIE BPC NSCLC v2.0-public, 1,846 lung-cancer patients of four centres with curated EHR histories in 8 linked datasets (regimens, pathology, imaging and oncologist notes as one-to-many children) and censored overall survival; a good relational shape, but small, censored, left-truncated by design (patients enter at sequencing) and behind a no-redistribution term.
- Source: AACR Project GENIE Biopharma Collaborative, NSCLC v2.0-public (2022), Analytic Data Guide (read 2026-12-17, 136 pages): "There are 8 analytic datasets": `patient_level_dataset.csv` (one record per patient), `cancer_level_dataset_index.csv` (the BPC project cancer), `cancer_level_dataset_non_index.csv` (other cancers), `regimen_cancer_level_dataset.csv`, `pathology_report_level_dataset.csv` ("one record per pathology report, per patient"), `imaging_level_dataset.csv` ("one record per imaging report"), `med_onc_note_level_dataset.csv`, `cancer_panel_test_level_dataset.csv`; joined on `cohort` and `record_id` (plus `ca_seq` for the cancer). Tables the task needs: 7-8 of 8, 5-6 one-to-many children (regimens, pathology, imaging, notes, panel tests, other cancers) and the patient and index-cancer rows: a non-trivial merge cut at the prediction moment. Entity: patient, 1,846 (MSKCC, DFCI, VICC, UHN). Eligibility: stage I-IV NSCLC, sequenced 2014-2017 (UHN 2014-2015), "randomly selected from the AACR Project GENIE Cancer Registry", at least two years of possible follow-up after sequencing.
- Use case: the oncologist's prognosis at genomic sequencing or at the start of first-line therapy, for treatment intensity and trial referral; no source names a prediction (fit approximate; the data serve real-world-evidence studies). Target: ours, death within a fixed horizon from sequencing (e.g. 2 years) built from `os_dx_status` and `tt_os_dx_days` ("Patients were censored if not known to be dead"); all intervals are days from diagnosis (`Time: Within Entity`). Type `Clinical Study`.
- Split: [CLI.meets] at another hospital → Place step; four institutions, leaf [L-PLACE.groups] if the public files carry the institution (unverified), else [L-PLACE.random]; open: the institution column.
- Siblings and duplicates: `aacr_genie_cancer_type_from_panel` (`TBD -> Yes`, priority 4): same GENIE consortium, main registry, another task (cancer type from the panel); the BPC panel tests are a subset of those samples (PROV-7, no `Duplicate`). External collections: the `genieBPC` R package and cBioPortal host the BPC data.
- Papers and pages: the data guide; Lavery et al., JCO CCI 2022 (BPC curation QA); Brown et al., JAMA Oncol 2022 (selection bias from delayed entry); the AACR BPC NSCLC page.
- Metric: none found for a predictive task (data guide, AACR page); fallback `roc_auc` for death within the horizon (MET-1).
- Risks for /add-dataset: left truncation and selection: patients enter at sequencing, often long after diagnosis, and the guide warns "these selection criteria may impact the generalizability ... may lead to several forms of bias" (`Selection Bias` candidate); censoring before the horizon (drop or treat, the curator's call); every child table runs past the prediction moment (cut by `*_int` days, LEAK-10); investigational drug names redacted; 1,846 patients, a few hundred events per horizon. Licence/access: free Synapse account and acceptance of the GENIE and release terms; "Users will not redistribute the data without express written permission from the AACR Project GENIE Coordinating Center" (GENIE data guide, as cited on the sibling); no AI/ML clause found in the BPC guide. **How the data is fetched:** a Synapse login and the accepted terms (`genieBPC::pull_data_synapse`), so the data cannot ship.
- Priority: gap 0, use case 0 (target and moment ours), source + (136-page guide, papers), shape + (1,846 patients, 6 one-to-many histories), risk - (left truncation, censoring, no redistribution).
