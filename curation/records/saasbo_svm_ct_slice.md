---
unique_name: saasbo_svm_ct_slice
name: SVM benchmark data (SAASBO; 385-feature regression dataset)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Image
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.10198
original_source: UCI
year: '2011'
collection_period: Unknown
domain: medical & healthcare
problem_type: Regression
original_data_state: One Table
source_links:
- https://archive.ics.uci.edu/dataset/206/relative+location+of+ct+slices+on+axial+axis
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Image`, SEL-13): the data inside BO-Arena's SVM problem is UCI's "Relative location of CT slices on axial axis", where every feature is a bin of two histograms computed from the CT image (where the bone structures and the air inclusions lie in polar space) and the target is the slice's position along the body, annotated at landmarks and interpolated between them: image descriptors that recognise what the image shows.
- Source: Graf, Kriegel, Schubert, Pölsterl, Cavallaro (LMU Munich), UCI Machine Learning Repository dataset 206, donated 2011-07-06, CC BY 4.0: 53,500 CT slices from 74 patients (43 male, 31 female), 386 columns (patient id, 384 histogram features, the reference location). Graf et al., "2D image registration in CT images using radial image descriptors", MICCAI 2011, is the method paper (not read). Identity in BO-Arena: its SVM problem comes from SAASBO (Eriksson and Jankowiak, UAI 2021), whose Appendix E.6 reads "We randomly choose 5000 training and 5000 test points from the 385-dimensional 'CT slice' UCI dataset" and links UCI's page (read from arXiv 2103.00349); the BO task tunes 385 length scales and 3 SVR hyperparameters, so the dataset is never a prediction task in that paper.
- Decisive: UCI's page, "The dataset consists of 384 features extracted from CT images" and "Each CT slice is described by two histograms in polar space. The first histogram describes the location of bone structures in the image, the second the location of air inclusions inside of the body." SEL-13 covers features computed from an image to describe its content; the target is the image's own position, read by annotation ("manually annotating up to 10 different distinct landmarks"; "The location of slices in between landmarks was interpolated"), so no measurement of the patient enters (not SEL-15).
- Use case: locating a slice within a scan for image registration, a vision task where image models are the tool.
- Siblings and duplicates: no record of the CT slice data (grep: slice, axial, CT, dataset/206); `bo_arena_run_traces` and `lassobench_dna` (screened today). External collections: OpenML and the Bayesian-optimisation benchmarks (SAASBO, bencher, BO-Arena) carry it.
- Better data: not searched (out of scope).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 22: "BO-Arena: An Evolving Benchmark for High-Dimensional Bayesian Optimisation" (https://arxiv.org/abs/2611.10198).
- SVM benchmark data (SAASBO; 385-feature regression dataset): Underlying data: 385-dimensional regression dataset (from the SAASBO paper, likely UCI 'Relative location of CT slices'); the BO task tunes 385 lengthscales + 3 SVM parameters; access: open; the paper's use: Objective = SVM regression error; best-found value per optimiser; remarks: Identity of the dataset inferred from the 385 dimensions and Eriksson & Jankowiak 2021; the paper does not name it.
