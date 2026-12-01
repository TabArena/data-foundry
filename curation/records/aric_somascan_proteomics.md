---
unique_name: aric_somascan_proteomics
name: ARIC SomaScan plasma proteomics
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Many features
original_source: Other
domain: medical & healthcare
source_links:
- https://medrxiv.org/content/10.1101/2024.09.27.24314500v1
- https://doi.org/10.1101/2024.09.27.24314500
- https://sites.cscc.unc.edu/aric/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: SomaScan plasma proteomics (about 4,700-5,000 proteins) of ARIC participants, the cohort already recorded as `aric_incident_chd`; incident disease from proteins is a real task, but the linked paper is a pQTL GWAS that defines no prediction task, access is controlled, and UK Biobank's proteomics are larger.
- Source: the record's link is Sarnowski, Ma, Nguyen, ..., Coresh, ..., Boerwinkle and Yu, "Ancestrally diverse genome-wide association analysis highlights ancestry-specific differences in genetic regulation of plasma protein levels", medRxiv 2024.09.27.24314500 (posted 2024-09-28; abstract via the medRxiv API): "plasma proteomes in 9,455 participants of European and African (19.8%) ancestry from the Atherosclerosis Risk in Communities Study", 4,651 proteins. The data are ARIC's (NHLBI cohort, 15,792 adults from four US communities, enrolled 1987-89); an ARIC manuscript proposal (MP4390, cscc.unc.edu) lists SomaScan 5k at visit 2 (1990-92, n=14,348) and visit 5 (n=6,538). Published as tables of the cohort, not as one file; how the proteomic data are released (dbGaP, BioLINCC or the ARIC coordinating centre) was not confirmed.
- Use case: a clinician or a trial sponsor estimates a person's risk of incident heart disease, heart failure, dementia or diabetes from one blood draw, to decide on prevention or trial enrolment; our framing, not the linked paper's (it maps genetic effects on proteins). Fit approximate. Collection: participants seen at numbered visits in shared calendar windows, proteins at visits 2 and 5, events adjudicated over decades of follow-up (`Target: Varying Delay`); type Panel Data.
- Split: leaf [L-PAN.new-units] (Grouped · `UnseenGroup`, new participants) because the model predicts after the panel [PAN.when] for people not in it [PAN.units]; open: which visit is the baseline, and whether a later calendar matters for the use case.
- Siblings and duplicates: `aric_incident_chd` (`TBD -> Yes`, priority 3: the same cohort, risk factors from the BioLINCC tables) shares the participants and possibly the target; with proteins as the features it is a distinct task (PROV-7), but the curator may prefer one ARIC record with the proteins as a feature group. `ukb_ppp_olink_incident_disease` (this run) is the same task in another cohort. External collections: none found.
- Better data: the UK Biobank Pharma Proteomics Project, record `ukb_ppp_olink_incident_disease` (Sun et al., Nature 2023, doi 10.1038/s41586-023-06592-6: Olink Explore 3072 on 54,219 participants, recruited 2006-10, follow-up through the 2020s): about four times the participants, newer, also controlled access.
- Papers and pages: the medRxiv preprint (above); the ARIC design paper (Am J Epidemiol 1989) via `aric_incident_chd`.
- Metric: none found (the linked paper is an association study; no prediction metric), so the fallback `roc_auc` for a fixed-horizon binary target (MET-8); a time-to-event framing would need the curator's call.
- Risks for /add-dataset: access route and terms unverified (likely dbGaP authorisation or an ARIC proposal; no redistribution, EV-4); the target has to be built from the event tables with censoring (USE-3); proteins measured on stored plasma decades later (batch and storage effects; SomaScan normalisation over all samples, LEAK-30); width (about 5,000 proteins) against about 14,000 participants.
- Priority: gap 0 (medical and binary not thin), use case 0 (our framing), source + (ARIC is well documented), shape + (about 9,000-14,000 participants), risk - (better data found: UKB-PPP).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- ARIC SomaScan plasma proteomics: PR1 external: incident disease from SomaScan; 9,455 participants; access: restricted (BioLINCC / dbGaP, unverified); the paper's use: Proposal only, no experiments: named external cohort for PR1; remarks: Controlled.
