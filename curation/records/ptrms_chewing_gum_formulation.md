---
unique_name: ptrms_chewing_gum_formulation
name: Gum1_s
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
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

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: concentration of one component of an industrial chewing-gum base from 167 PTR-ToF-MS peaks of 267 measurements in 27 batches; a measured-spectrum regression with a natural quality-control use, but small, from a methods paper, and its provenance is only partly documented.
- Source: Granitto, Betta, Khomenko, Pedrotti, Romano, Biasioli, "On the use of TabPFN on mass spectrometry analysis of volatile organic compounds", Scientific Reports 16:164 (online 2025-12-02, doi 10.1038/s41598-025-29128-6); data and notebooks https://github.com/CIFASIS/TabPFN-VOCS (BSD-3-Clause; `datasets/data_reg.json`, 18 MB, a dict per dataset with `IDs` (the batch of each measurement) among its fields; the repository README is one line). The paper compares TabPFN with classical methods on PTR-ToF-MS and GC-MS volatile profiles; the other article text (Nature) was not readable here. As published and as TabBioMed uses it (task #49): 267 x 167, area-normalised peak values, target the percentage of component 1 in the base formulation, 27 batches of technical replicates.
- Use case: a gum manufacturer checks the formulation of a base from a fast headspace fingerprint (quality control); fit approximate (the source frames the task as a method test). Collection: a laboratory measurement series, no dates in the file (`Samples: Unknown`), technical replicates per batch (`Entities: Recur`); the rows are measured mass spectra (`Spectral Data`, in scope as a reading of the sample, SEL-15). Type Experimental Results.
- Split: leaf L-EXP.item (Grouped, `Timeless`, the batch) because [EXP.meets] reads a new formulation or batch and [EXP.repeated] finds replicates per batch; open: 27 batches is few for the enough-groups check, and TabBioMed's five grouped folds should be confirmed against the file's `IDs`.
- Siblings and duplicates: `ptrms_hazelnut_roasting_time` and `ptrms_mortierellaceae_fungal_species` (same repository and paper); `hazelnut_spread_contaminant_detection` (hazelnut spread, other data); the Raman records of draft PR #134 are other spectra. No record of the gum data.
- Better data: none found (only the repository and a web search for the paper were looked at; an earlier publication of the gum measurements was not found).
- Papers and pages: Granitto et al. 2025 (abstract and the repository read; full text not); TabBioMed (task #49, "S/P=1.60" noted there).
- Metric: not found in what was readable (the paper's full text was not); TabBioMed (arXiv 2611.23779, the Zotero item 43, sec. 4 and the released catalog) fixes one metric per problem type for all 94 tasks: ROC-AUC (binary), log loss (multiclass), MSE (regression); inputs the batch id (ships as `IDs`).
- Risks for /add-dataset: original provenance of the gum base data and its concentration label (a company's formulation, how the target was set) is undocumented here (PROV-1); the paper's date is 2025-12-02, check the final version; peaks normalised to a row sum of one (a per-row transform, no LEAK-30); batch ids needed for groups (LEAK-19); few groups.
- Priority: gap 0, use case 0 (approximate), source + (journal paper with open data), shape 0 (267 x 167), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- Gum1_s: regression; 267 x 167; domain Metabolomics. PTR-ToF-MS analysis of chewing gum base material (267 samples, 167 peaks, 27 batches of technical replicates). Regression: predicted value is the percentage concentration of component 1 in the base material formulation. S/P=1.60. Source PTR-ToF-MS peak values are area-normalized to a row sum of one and are retained without an additional logarithmic transformation. Feature scaling is fitted within; access: open (BSD-3-Clause); the paper's use: TabBioMed task #49: Five grouped outer folds test every sample exactly once; primary metric MSE; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: PTR-ToF-MS spectra peaks of an industrial chewing-gum base; 267 x 167, grouped by technical-replicate batch. Spectrum-like features.
