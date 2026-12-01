---
unique_name: cri_iatlas_checkpoint_inhibitor
name: CRI iAtlas immune checkpoint inhibitor cohorts
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Unknown'
- 'Target: Varying Delay'
- Many features
original_source: Other
year: '2020'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.cri-iatlas.org/
- https://f1000research.com/articles/9-1028
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: harmonised RNA-seq and clinical response of several immune checkpoint inhibitor trials in one resource, so a pooled task of response to PD-1, PD-L1 and CTLA-4 therapy with a natural split by trial; larger and wider than any single cohort, but the cohort list, the counts and the access were not verified; found as better data for `imvigor210_checkpoint_response` and `liu2019_melanoma_pd1_response`.
- Source: the Cancer Research Institute and the Institute for Systems Biology with Sage Bionetworks (Eddy et al., "CRI iAtlas: an interactive portal for immuno-oncology research", F1000Research 9:1028, 2020, the TCGA-based first release); the immunotherapy modules followed in December 2020. As published (pages read 2026-12-01; the counts disagree): the ISB release note names "six independent studies" (melanoma, bladder cancer, glioblastoma); a CRI data-catalogue entry says harmonised primary sequencing of 12 immuno-oncology trials; a 2023 conference abstract says 15 ICI trials and 1,142 samples; the site says 23 immune checkpoint inhibitor datasets. The data sit on Synapse, which needs an account; the portal's tables are flat feather files (F1000Research), whether the ICI cohorts' response columns download is not verified.
- Use case: an oncologist deciding whether to start a PD-(L)1 or CTLA-4 inhibitor, from the pre-treatment tumour; fit direct for the response label (approximate: trial and cohort patients, all treated). Collection: patients treated over the years of each trial, no date per row known (`Samples: Unknown`), response read during follow-up (`Target: Varying Delay`), probably one row per patient; type `Clinical Study` (a closed pooling of published cohorts; the portal keeps adding cohorts, 6 in 2020 and 23 now, so the curator may read it as a catalogue, SPLIT-34).
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, the study) because the model meets another hospital or trial ([CLI.meets] another site) and the data holds many cohorts ([PLACE.several] yes); open: the enough-groups check (12 to 23 cohorts, but of different cancers and lines of therapy, USE-10), and whether the pooled response label is comparable across studies.
- Siblings and duplicates: `imvigor210_checkpoint_response`, `liu2019_melanoma_pd1_response` (found for; IMvigor210 is a source study of iAtlas per the sibling's note, so rows overlap if both enter, PROV-4 to decide), `gide_melanoma_checkpoint_response`, `gse78220_melanoma_antipd1_response` (cohorts that may be among the iAtlas studies, not verified); no draft PR record. External collections: iAtlas is itself a pooling of published cohorts (TIDE and similar reanalyses use the same).
- Better data: found as better data for `imvigor210_checkpoint_response` and `liu2019_melanoma_pd1_response`.
- Papers and pages: Eddy et al. 2020; the ISB release note of 2020-12-18; the studies' own papers (Mariathasan 2018, Liu 2019, Gide 2019, Riaz 2017 and others, from the siblings).
- Metric: none found (the portal is descriptive; searched the site, the F1000Research paper and the release note), so the fallback `roc_auc` (MET-1, MET-8); inputs the study as group (ships if the response table carries it).
- Risks for /add-dataset: access and download of the ICI tables from Synapse, the cohort list and counts (EV-4, PROV-1); responder definitions differ by study and cancer (USE-5, a pooled label needs one rule); cancer type and line of therapy confound the study (USE-8, TP-4); post-treatment samples in some cohorts (LEAK-10); expression normalised across studies (LEAK-30); overlap with the single-cohort records (PROV-4).
- Priority: gap 0, use case + (a treatment decision), source + (ISB and CRI harmonisation), shape + (pooled cohorts, a natural group split), risk - (unverified cohorts and access, the label rule).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `imvigor210_checkpoint_response, liu2019_melanoma_pd1_response`: harmonised primary sequencing of 12 immuno-oncology trials (ISB and CRI, 2020); data on Synapse; patient counts not verified.
