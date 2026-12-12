---
unique_name: cfdna_targeted_methylation_gse97923
name: Targeted cfDNA methylation sets (GSE97923, GSE97932)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Unknown'
- Many features
original_source: Other
year: '2020'
domain: medical & healthcare
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE97923
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE97932
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: targeted cfDNA methylation at 888 regions in serum of 773 colon cancer patients (GSE97923) and 654 lung cancer patients (GSE97932); the releases hold no non-cancer controls and no outcome, so the proposed cancer-against-non-cancer task cannot be built; only colon against lung from two separately deposited series is left.
- Source: GEO GSE97923, "Cell-free DNA methylation markers in diagnosis and prognosis of common cancers (COAD)", and GSE97932, the same for lung cancer (LUNC); both submitted 2017-04-18, public 2020-01-01; contributors Krawczyk, Wang, Flagg and Kang Zhang (UCSD); no PubMed id linked. Design: "Base-pair resolution DNA methylation across 888 genomic ~100bp regions was analyzed in circulating tumor DNA (ctDNA) extracted from serum of 773 colon cancer patients" (654 lung cancer patients in GSE97932). As published (previewed): one processed matrix per series, samples x 888 regions of methylation fractions with NA, the same 888 columns in both (a few region names spreadsheet-mangled, `Oct-65`); every sample record says only "sample type: cell-free DNA", titles `COAD.ct-<n>` and `LUNC.ct-<n>`.
- Use case: the series' stated aim is diagnosis, surveillance and prognosis of colon and lung cancer from cfDNA, but no control, stage or outcome is released; colon against lung among patients known to have one of the two is no decision a clinician makes (USE-2), so no use case fits the release as it stands. Fit none yet; collection unknown (no dates, no centre); type Clinical Study.
- Split: leaf not reached: no target the use case would act on [CLI.meets]; open: whether the paper behind the series (not found) or the authors hold controls and outcomes.
- Siblings and duplicates: `cfdna_5hmc_cancer_detection`, `cfmedip_plasma_cancer_detection`, `gse243474_cfdna_medip_profiles` (this run) and `cancerseek_blood_cancer_detection` are other liquid-biopsy sets; no duplicate. The curator's proposal names GSE112679 as having lost its labels in 2023 (confirmed: GEO note of 2023-06-05). External collections: none found.
- Better data: see `cfdna_5hmc_cancer_detection` (labelled cases and controls); no search beyond it.
- Papers and pages: the two GEO series; no paper found (GEO lists none; one search).
- Metric: none found (GEO pages; no paper), so the fallback `roc_auc` if a binary task is ever built (MET-8).
- Risks for /add-dataset: no label beyond the series itself (`No Good Target (yet)` if no paper turns up); a colon-against-lung label equals the deposit, so any batch difference between the two series gives it away (Class-dependent Recording, LEAK-39); the region panels were chosen on tissue data, possibly including these patients.
- Priority: gap 0, use case 0 (none fits the release), source 0 (GEO only, no paper), shape + (1,427 samples x 888 regions), risk - (no usable target, series confounded with the only label).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- Targeted cfDNA methylation sets (GSE97923, GSE97932): ME2: cancer vs non-cancer; 773 and 654 samples; access: open (GEO); the paper's use: Proposal only, no experiments: candidate sets for ME2; remarks: Two related series, likely one study; GSE112679 named as having lost its labels in 2023; GRAIL CCGA / NHS-Galleri not available.
