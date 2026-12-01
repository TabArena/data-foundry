---
unique_name: imvigor210_checkpoint_response
name: IMvigor210 (atezolizumab, urothelial cancer; IMvigor210CoreBiologies)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Tiny Data
- Many features
original_source: Other
year: '2018'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- http://research-pub.gene.com/IMvigor210CoreBiologies/
- https://pubmed.ncbi.nlm.nih.gov/29443960/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 2: objective response to atezolizumab (anti-PD-L1) in metastatic urothelial cancer from pre-treatment tumour RNA-seq, TMB and clinical covariates, the largest open cohort of its kind; a real treatment decision, but about 300 evaluable patients and a package whose host refused the connection today.
- Source: Mariathasan et al. 2018, "TGFβ attenuates tumour response to PD-L1 blockade by contributing to exclusion of T cells", Nature 554:544-548 (doi 10.1038/nature25501), biomarker analysis of the phase 2 trial IMvigor210 (two cohorts: cisplatin-ineligible first line, and after platinum); data in the R package IMvigor210CoreBiologies "under the CC-BY license" (as cited by the easierData Bioconductor package, which redistributes it). As published (not read, the host research-pub.gene.com refused the connection on 2026-12-01): about 348 patients with RNA-seq counts over the transcriptome, best confirmed overall response by RECIST (CR, PR, SD, PD), TMB, immune phenotype, IC and TC PD-L1 levels, overall survival; the proposal's 298 evaluable patients is unverified. Raw reads at EGA (accession not checked).
- Use case: an oncologist deciding whether to start a PD-(L)1 inhibitor for a patient with metastatic urothelial cancer, from the pre-treatment biopsy; fit direct for the response label (approximate: the patients are trial participants all treated). Collection: patients enrolled over the trial's accrual (Samples over time), no date per row in the package (Time lost); the response is read during follow-up after treatment starts (varying delay); one row per patient; type Clinical Study.
- Split: leaf [L-FORCED.random] (Random · `ForcedIIDFromTemporal`) because later patients ([CLI.meets]), no date per patient ([CLI.dated] no), no order to rebuild ([ORDER.order] no), nothing measurable ([FORCED.test]), and no period or recurring unit to group ([FORCED.groups] no). Open: whether the package keeps a site or enrolment order, and whether the two trial cohorts (lines of therapy) should be a group (USE-10).
- Siblings and duplicates: `gide_melanoma_checkpoint_response`, `gse78220_melanoma_antipd1_response`, `liu2019_melanoma_pd1_response` (other cancers and cohorts of the same task, this run, not screened here): no duplicate.
- Better data: CRI iAtlas immune checkpoint inhibitor modules (https://www.cri-iatlas.org/, data on Synapse; ISB and the Cancer Research Institute, 2020): primary sequencing of 12 immuno-oncology trials harmonised (STAR and Salmon on hg38), IMVigor210 among them; larger and pan-cancer, counts not verified; no record.
- Papers and pages: Mariathasan et al. 2018; Rosenberg et al. 2016 and Balar et al. 2017 (Lancet, the trial cohorts); many reanalyses (TIDE, easier, IO score papers).
- Metric: none found for prediction (the paper tests associations, not a ranked classifier; the abstract and the easierData page read); the proposal's AUROC and AUPRC are not a source; so the fallback (`roc_auc`, `log_loss`; MET-8).
- Risks for /add-dataset: the responder rule (CR/PR against SD/PD, and the not-evaluable patients) must be fixed (USE-5); post-treatment variables and survival must leave the features (LEAK-10); count normalisation over all samples in the package (LEAK-30); about 20k-30k genes on ~300 rows (TP-5, TP-8); the package host may be gone, then easierData or EGA.
- Priority: gap 0, use case + (a treatment decision the paper's biomarker aim serves), source + (Nature paper, the trial), shape 0 (about 300 patients), risk - (better data found, unclear responder rule, download host).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- IMvigor210 (atezolizumab, urothelial cancer; IMvigor210CoreBiologies): Task R1: objective response to PD-L1 blockade from pre-treatment RNA-seq (+TMB, clinical); binary; 298 patients with RNA-seq x ~20k genes; access: open (CC BY 3.0 R package); the paper's use: Proposal only, no experiments: R1 cohort; leave-one-cohort-out AUROC/AUPRC; remarks: Package URL from memory, not in the proposal; verify. SD rule for responder must be fixed.
