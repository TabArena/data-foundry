---
unique_name: cuplr_wgs_tissue_of_origin
name: CUPLR WGS feature table (Hartwig + PCAWG, Nguyen et al. 2022)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Entities: Recur'
- Many features
original_source: Other
year: '2022'
collection_period: Unknown
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://pubmed.ncbi.nlm.nih.gov/35817764/
- https://doi.org/10.5281/zenodo.5939805
- https://doi.org/10.1038/s41467-022-31666-w
- https://github.com/UMCUGenetics/CUPLR
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: an open CC BY 4.0 table of 7,552 tumours x 4,131 genome-wide mutation features with the cancer type, published as the training data of a tissue-of-origin classifier for cancers of unknown primary.
- Source: Nguyen, Van Hoeck and Cuppen, "Machine learning-based tissue of origin classification for cancer of unknown primary diagnostics using genome-wide mutation features", Nature Communications (2022), https://doi.org/10.1038/s41467-022-31666-w (PMC9273599); data "The extracted features for each sample and used to develop CUPLR are available at 10.5281/zenodo.5939805" (Data availability). Zenodo record "CUPLR features, HMF and PCAWG samples" (2022-02-01, CC BY 4.0), one 29 MB file `HMF_PCAWG.cuplr_features.txt.gz` (downloaded as a preview): 7,552 rows x 4,132 columns: `response` (the cancer type) and 4,131 features (3,071 regional mutational density bins, 812 gene alterations, 82 chromosome-arm copy numbers, 79 mutational signatures, 46 fusions, 25 SV types, 9 viral insertions, mutational load, genome properties, gender). Rows: 4,901 HMF (Hartwig, metastatic) and 2,650 PCAWG (primary) samples; 48 cancer types, from Breast 1,083 to classes of 1-6, plus `Unknown` 148 (the CUP cases); 49 distinct values in all.
- Use case: a pathologist or molecular tumour board assigns the primary site of a cancer of unknown primary from the whole-genome sequencing already done for treatment (the paper: CUPLR "distinguishes 35 cancer (sub)types", ~90% recall and precision, applied to 141 Hartwig CUP patients). Fit direct; collection: patients enrolled over years (Hartwig CPCT-02, PCAWG member projects), no date in the release; the cancer type is the diagnosis known for the labelled patients; type Clinical Study (SPLIT-34 rule 5); the paper says 4,902 Hartwig samples came from 4,572 patients, so patients recur.
- Split: leaf L-FORCED.groups (Grouped · `ForcedGroupedFromTemporal`, by patient) because the use case meets later patients [CLI.meets], the rows carry no date [CLI.dated], and no order is checked [ORDER.order]; open: whether Hartwig's sample ids (HMF00xxxx, issued in sequence?) give a rebuilt order [ORDER.order], the patient key (an HMF id's letter suffix marks a patient's further samples: 304 HMF stems carry more than one sample in the preview), and whether the two cohorts make a place step (metastatic vs primary: two groups only).
- Siblings and duplicates: `aacr_genie_cancer_type_from_panel` (this run; targeted-panel mutations, 30-40k tumours, registration-only) and `tcga_pancancer_tumor_type` (draft PR 67; TCGA) are the same kind of task from other data (PROV-7: distinct sources); `treehouse_pediatric_tumor_type` is RNA-based. No duplicate. External collections: none found.
- Better data: GENIE (record `aacr_genie_cancer_type_from_panel`) has more tumours but panel features and no redistribution; not better for a WGS task. No larger open WGS table found (quick look: the CUPLR paper's data section and Zenodo).
- Papers and pages: the CUPLR paper and GitHub (code, figures); Jiao et al. 2020 (PCAWG tumour-type classifier) uses PCAWG alone.
- Metric: the paper reports recall, precision and top-2 recall per class and micro-averaged, by cross-validation and on a 10% held-out set (674 samples) (Results); several side by side, none named the criterion, so the fallback log loss (MET-5, MET-8). Inputs none.
- Risks for /add-dataset: drop `Unknown` (the CUP cases, no label) and decide the rare classes (48 types against the paper's 35 (sub)types: TP-5, TP-8); a patient's several samples must stay on one side (LEAK-17); HMF and PCAWG were called by different pipelines, so cohort and class are tied (metastatic vs primary; LEAK-13, `Class-dependent Recording` to check); `gender` is a direct class cue for breast, prostate, ovarian (fair input, the clinic knows it); PCAWG raw data is controlled, the features are open.
- Priority: gap + (multiclass is thin), use case + (CUP diagnostics, stated by the source), source + (paper, Zenodo, code), shape + (7,552 x 4,131, numeric and boolean, patients recur), risk - (cohort-tied pipelines, patient repeats).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- CUPLR WGS feature table (Hartwig + PCAWG, Nguyen et al. 2022): Cancer type / tissue of origin from genome-wide mutation features; multiclass; 6,756 tumours; access: open (CC BY 4.0 on Zenodo per the proposal; Zenodo id not given); the paper's use: Proposal only, no experiments: named as WGS comparison table for D1; remarks: Zenodo record not linked in the proposal; locate it from the CUPLR paper/GitHub.
