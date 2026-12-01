---
unique_name: ptrms_hazelnut_roasting_time
name: Noc_s
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Tiny Data
- 'Samples: Unknown'
- 'Entities: Recur'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.23779
original_source: Github
year: '? (2025)'
problem_type: Regression
source_links:
- https://github.com/CIFASIS/TabPFN-VOCS
- https://doi.org/10.1038/s41598-025-29128-6
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: roasting time of hazelnut paste from 380 PTR-ToF-MS peaks, 72 measurements in 24 batches; a real process-control question (roast degree) but tiny, from a methods paper's data, and the roasting experiment is documented elsewhere.
- Source: Granitto et al., Scientific Reports 16:164 (2025-12-02, doi 10.1038/s41598-025-29128-6), data https://github.com/CIFASIS/TabPFN-VOCS (BSD-3-Clause, `datasets/data_reg.json`, a dict per dataset with the batch `IDs`); the measurements come from the FEM / University of Trento hazelnut work: Mazzucotelli et al. roasted kernels from different geographical origins (Italy, Turkey) to paste "at varying times and temperatures" and profiled volatiles with PTR-ToF-MS, GC-IMS and GC-MS (2023-2024 papers, not read). As used (TabBioMed task #54): 72 x 380, target roasting time.
- Use case: a hazelnut processor monitors the roast degree from the headspace fingerprint; fit approximate. Collection: an experimental series (three origins, several roast times and temperatures), no dates in the file (`Samples: Unknown`), technical replicates per batch (`Entities: Recur`); the rows are measured mass spectra (`Spectral Data`, SEL-15). Type Experimental Results.
- Split: leaf L-EXP.item (Grouped, `Timeless`, the batch) because [EXP.meets] reads a new roast batch and [EXP.repeated] finds replicates; open: 24 batches over three origins, an origin-held-out cut is a Place step question.
- Siblings and duplicates: `ptrms_chewing_gum_formulation`, `ptrms_mortierellaceae_fungal_species` (same repository); `hazelnut_spread_contaminant_detection` and its duplicate record (hazelnut spread contaminants, a different measurement). No record of the roasting data.
- Better data: none found; the underlying Mazzucotelli et al. hazelnut paste data (PTR-ToF-MS with GC-IMS) is the original source and the add stage should look whether it is open (not searched beyond the TabPFN-VOCS repository and a web search for the paper).
- Papers and pages: Granitto et al. 2025; Mazzucotelli et al. (found by search, not read); TabBioMed (food science rather than biomedical).
- Metric: not found in the readable material; TabBioMed (arXiv 2611.23779, the Zotero item 43, sec. 4 and the released catalog) fixes one metric per problem type for all 94 tasks: ROC-AUC (binary), log loss (multiclass), MSE (regression); inputs the batch id (`IDs`).
- Risks for /add-dataset: 72 rows (TP-5 for the folds, grouped by 24 batches); roasting time and temperature are confounded in the design (a temperature column may be absent); origin as a hidden group; original source undocumented here (PROV-1).
- Priority: gap 0, use case 0, source + (journal paper with open data), shape 0, risk - (tiny, 72 rows).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- Noc_s: regression; 72 x 380; domain Metabolomics. PTR-ToF-MS analysis of hazelnut paste (Corylus avellana L.) from different geographical origins, roasted at varying times and temperatures (72 samples, 380 peaks, 24 batches of technical replicates). Regression: predicted value is the roasting time. S/P=0.19. Experimental details in Mazzucotelli et al. Source PTR-ToF-MS peak values are area-normalized to a row sum of one and are retained without a; access: open (BSD-3-Clause); the paper's use: TabBioMed task #54: Five grouped outer folds test every sample exactly once; primary metric MSE; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: PTR-ToF-MS of hazelnut paste (Mazzucotelli et al.), 72 x 380; tiny n; food science rather than biomedical.
