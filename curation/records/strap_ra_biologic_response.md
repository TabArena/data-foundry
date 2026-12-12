---
unique_name: strap_ra_biologic_response
name: STRAP trial synovial RNA-seq (E-MTAB-13733)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
- Many features
original_source: Other
year: '2025'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-13733
- https://doi.org/10.1038/s41467-025-60987-9
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: baseline synovial RNA-seq of 210 rheumatoid arthritis patients in a randomised trial of etanercept, tocilizumab and rituximab, with response at 16 weeks; the drug-choice decision is real and the trial is the best-powered of its kind, but the response label is not in the ArrayExpress deposit as far as read, and each drug has about 70 patients; found as better data for `gse198520_ra_antitnf_response`.
- Source: Lewis, Pitzalis et al. (Queen Mary University of London), "Deep molecular profiling of synovial biopsies in the STRAP trial identifies signatures predictive of treatment response to biologic therapies in rheumatoid arthritis", Nature Communications 16, 2025 (doi 10.1038/s41467-025-60987-9, PMC12223067); ArrayExpress E-MTAB-13733, "RNA-Seq of synovial tissue biopsies from individuals with rheumatoid arthritis from the STRAP randomised clinical trial", released 2025-04-28, Illumina NovaSeq, Salmon quantification (GENCODE 29), tximport, DESeq2 variance-stabilised values and TPM. As published: 210 baseline samples, one per patient; attributes read (first part of the page): `acr20_response` (0 for 203, 1 for 5, NA for 2, so not the 16-week response, whose responder rates the paper puts at 57 to 74%), age, sex, ethnicity, RF and CCP status, tender and swollen joint counts, arthritis activity, ESR, CRP, physician global assessment, B-cell type, pathotype, individual and sample ID; the arm and the DAS28 at 16 weeks were not seen among them. The paper: 208 patients with post-QC baseline RNA-seq, 67 etanercept, 69 tocilizumab, 72 rituximab; models predict DAS28-ESR below 3.2 at 16 weeks (the trial's primary endpoint was ACR20).
- Use case: a rheumatologist choosing the next biologic for an RA patient who failed conventional therapy, from a synovial biopsy at baseline; fit direct for the trial design, approximate in practice (a research biopsy). Collection: patients recruited over several years (STRAP-EU opened in 2018, the dates per patient not seen), one baseline sample each, response read at 16 weeks (`Samples: Over Time`, `Time: Lost`, `Target: Fixed Delay`); type `Clinical Study`.
- Split: leaf [L-PLACE.random] (Random · `ForcedIIDFromGrouped`, one place) provisionally, because the paper tests the models on another cohort (R4RA), so the use meets another site ([CLI.meets]), and the deposit holds no centre column among the attributes read ([PLACE.several] unknown, [PLACE.units] no: one row per patient); open: a centre or country column (then [L-PLACE.groups]) and a per-arm table against one table with the arm as a column.
- Siblings and duplicates: `gse198520_ra_antitnf_response` (found for; 46 patients, anti-TNF only), `gse42861_rheumatoid_arthritis_methylation` (RA diagnosis, another task); no record holds E-MTAB-13733 apart from that mention (grep; none in the draft PR records). External collections: none found.
- Better data: found as better data for `gse198520_ra_antitnf_response`.
- Papers and pages: Lewis et al. 2025 (results and data availability read); a Shiny explorer at strap.hpc.qmul.ac.uk; the R4RA trial as the validation cohort.
- Metric: the paper's AUC of nested cross-validation per drug (etanercept 0.763, tocilizumab 0.748, rituximab 0.754; Results), with accuracy and balanced accuracy beside it: AUC is the headline, so `roc_auc` fits (MET-5); inputs the arm for per-drug scoring (not seen as a column).
- Risks for /add-dataset: the 16-week DAS28 or response is not among the deposited attributes; the data availability statement says the clinical data are "in the Supplementary Information" or "available from the authors" (EV-4, a risk, no reject); the arm is a treatment assignment, so the task is per arm of about 70 (TP-5, TP-8); baseline DAS28 and CDAI enter the response rule (SEL-5 in part); the paper's own selection of a 16-week DAS28 cut over the trial's ACR20 endpoint (a label choice to state); about 20k genes on 208 rows.
- Priority: gap 0, use case + (a biologic choice), source + (Nature Communications, a randomised trial), shape 0 (208 patients, three arms), risk - (response label access, per-arm n).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse198520_ra_antitnf_response`: baseline synovial RNA-seq of 210 RA patients randomised to etanercept, tocilizumab or rituximab, response at 16 weeks (Lewis et al. 2025).
