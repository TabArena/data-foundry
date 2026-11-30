---
unique_name: embed_breast_imaging
name: EMBED Open Data (Emory Breast Imaging Dataset)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Time: Lost'
- 'Target: Varying Delay'
- 'Entities: Recur'
- 'Features: Revised Later'
- Panel Data
original_source: Other
collection_period: 2013-2020
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://github.com/Emory-HITI/EMBED_Open_Data
- https://registry.opendata.aws/emory-breast-imaging-dataset-embed/
- https://arxiv.org/abs/2202.04073
- https://doi.org/10.1148/ryai.220047
- '# the research use agreement'
- https://github.com/Emory-HITI/EMBED_Open_Data/blob/main/EMBED_license.md
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and a preview of the published files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 2: a large digital-era screening and diagnostic mammography registry with per-finding BI-RADS assessment, density and the mass and calcification lexicon, the descriptors `breast_cancer_prediction` lacked; pathology is attached only to findings that were biopsied or resected, so a malignancy label for unbiopsied findings has to come from the patient's later exams inside Emory, and the research use agreement forbids redistribution and derivative works.
- Source: Emory HITI lab, EMBED (Jeong et al., "The EMory BrEast imaging Dataset (EMBED)", Radiology: AI 2023, doi 10.1148/ryai.220047; arXiv 2202.04073); the AWS Open Data release is "20% of the dataset divided into two equal cohorts at the patient level": 22,382 patients, 76,373 exams (72% screening, 28% diagnostic), 480,323 2D and C-view images, four hospitals, 2013-2020 (registry: "collected from 2013-2020"). As published: tables EMBED_OpenData_clinical.csv ("one row per finding as described by the radiologist") and EMBED_OpenData_metadata.csv (one row per image), plus reduced versions and a legend (AWS_Open_Data_Clinical_Legend.csv); key clinical fields empi_anon (patient), acc_anon (exam), study_date_anon, desc (screening or diagnostic), tissueden, asses (BI-RADS 0-6), side, numfind, massshape, massmargin, massdens, calcfind, calcdistri, bside, procdate_anon, type, path1-path10, path_severity (0 invasive cancer to 6 non-breast cancer), race, ethnicity; whether age ships was not read. Access: controlled ("ControlledAccess: https://data.hitilab.com/"), not downloaded.
- Verification (README, section VI): "Pathology information is entered retroactively by an administrator for all patients who receive breast biopsies, lumpectomies, or mastectomies and are attributed to the original finding that led to the biopsy/surgery"; a negative screen has no pathology; section IX: "because this is a manual process there is potential for error in which the pathology result is recorded only to the diagnostic study and not the screening exam". So the outcome is verified only where the read sent the finding to biopsy; for every other exam it is the absence of a later cancer in Emory's records, which the release allows (all exams of a patient over time; the lab's screening label notebook assigns follow-up and interval cancers this way), but with no registry linkage a cancer treated elsewhere is missed.
- Use case: after a screening read (BI-RADS 0, 1, 2) or a diagnostic read (3, 4, 5), a model refines the chance of cancer within a year from the read, density and descriptors, to set the follow-up the category leaves open (as on `breast_cancer_prediction`, CC 2026-11-30: "a task where models refine an expert's reading is still wanted"); fit approximate (in-system follow-up as the negative label; the release's purpose is image AI). The descriptors are radiologist readings, in scope as on `breast_cancer_prediction` (SEL-14). Collection: exams over 2013-2020, dates "shifted randomly across patients, but the same within a patient" (`Time: Within Entity`, the shared calendar lost); pathology dated by procdate_anon after a varying delay; patients recur (about 3.4 exams each); exams were addended later (the label notebook re-codes negative exams with a linked pathology as BI-RADS 0 because "they had all been addended", `Features: Revised Later`); type `Panel Data` (patients with repeated, ordered exams).
- Split: leaf L-PAN.own-sequence (each unit's last occasions, not declarable yet, to a reviewer) because the model predicts after the data (PAN.when) for both returning and new patients (PAN.units) and the shifted dates leave each patient only their own sequence (PAN.calendar); open: whether the use case is new patients only (then L-PAN.new-units, grouped by empi_anon), and whether a hospital column ships (four hospitals; then the place step).
- Siblings and duplicates: `cbis_ddsm` (`TBD -> 2nd Tier`, priority 1; film, case-selected, assessments likely updated), `breast_cancer_prediction` (`No (Retired)`, `Trivial`, 2026-11-30; BCSC, no descriptors), `bcsc_risk_estimation` (`Yes`; the risk before the read), `cmmd_mammography` (`No`); no duplicate (PROV-4). External collections: none found for the tabular findings.
- Better data: none new found (quick look: the README and registry); the full EMBED (364,000 exams of 110,000 patients) is a larger version of the same source by separate agreement (PROV-6). Found as better data for `cbis_ddsm`.
- Papers and pages: the README and licence on GitHub, the AWS registry entry, the lab's screening label assignment notebook (read 2026-11-30); the Radiology: AI paper was not read.
- Metric: none found for a tabular task (README, registry; the dataset paper describes the data), so the fallback `roc_auc` (MET-1, MET-5); log loss too, as the test against the read's category rates (TP-4); inputs: empi_anon as the group, which ships.
- Risks for /add-dataset: access and terms: "YOU MAY NOT DISTRIBUTE, PUBLISH, OR REPRODUCE A COPY of any portion or all of EMBED to others without specific prior written permission" and "You must not modify, reverse engineer, decompile, or create derivative works from EMBED", non-commercial research only: shipping a container needs Emory's written permission (no reason for `No`, EV-4, but it may block the add); the label: biopsy-verified only for read-positive findings, the rest from in-system follow-up (USE-5); choose the row (exam or finding) and the horizon, and drop path, procdate, bside and type (LEAK-10); diagnostic exams after a screening recall share the pathology of the screen (one cancer, several rows; group by patient, LEAK-17); addended assessments (USE-3); row per exam with 90% negative screens and few cancers per exam.
- Priority: gap 0 (medical & healthcare 40 accepted, binary not thin), use case 0 (the release's use is image AI; the refining framing is the curation's), source + (an academic lab, a paper, documentation), shape + (76,373 exams of 22,382 patients, mixed categorical descriptors, repeated exams), risk - (terms forbid redistribution and derivative works; outcome verified only after a biopsy).

Found as better data for `cbis_ddsm` by the data scout of 2026-11-30 (a clinical decision correction task: a clinician's assessment as an input, an outcome checked independently of it). Not screened yet.
