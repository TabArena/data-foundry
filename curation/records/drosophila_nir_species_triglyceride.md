---
unique_name: drosophila_nir_species_triglyceride
name: Wild-caught Drosophila, NIR for species identity and triglyceride level (Dryad)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Over Time'
- Tiny Data
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2019'
collection_period: Feb 2017 - Mar 2017
domain: biology & life sciences
original_data_state: Other
source_links:
- https://doi.org/10.5061/dryad.324ch00
- https://doi.org/10.1002/ece3.4847
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: raw Vis-NIR spectra of single wild-caught Drosophila with a species label (PCR) or a triglyceride level (assay), each on a different set of about 100-170 flies; real but tiny, two tasks on disjoint flies.
- Source: Aw and Ballard (UNSW Sydney), "Near-infrared spectroscopy for metabolite quantification and species identification", Ecology and Evolution 9:1336-1343, 2019 (doi 10.1002/ece3.4847); data on Dryad 10.5061/dryad.324ch00 (2019-02-06, CC0, `NIRS.zip`, 2.3 MB, "Raw NIR spectra for triglyceride quantification and species identification"). As published (PMC6374719): flies "collected in Rosebery, NSW, Australia, on six different days (27 February 2017-8 March 2017)", scanned alive with an ASD LabSpec 5000, 350-2,500 nm at 1 nm (2,151 bands), 50 spectra averaged per fly; "It was not possible to complete both assays on a single fly": the triglyceride model used 65 calibration flies and an independent set, the species models 94 flies (50 males, 44 females) and an independent set. The catalogue counts 266 spectra. Previewed: nothing.
- Use case: an entomology lab screens individual live insects for species or fat reserve without destroying them ("a high throughput screening method", abstract); actor a research lab; fit approximate; collection `Samples: Over Time` (six collection days; whether the file keeps the day is open); type `Experimental Results`.
- Split: leaf [L-EXP.random] because [EXP.meets] new flies of the two species and [EXP.repeated] no (one averaged spectrum per fly); open: the collection day and sex in the file (sex was a modelling factor), and what `sample_group_code` encodes (extraction note).
- Siblings and duplicates: no record of this data (searched drosophila, the DOI); `anopheles_malaria_nir` (insect NIR with a lab reference, this batch) is the closest sibling. External collections: nirs4all (`dryad_drosophila_spc_nir_manual`).
- Better data: none found (quick look limited to the Dryad page and the paper).
- Papers and pages: the Ecology and Evolution paper; arXiv 2611.31245.
- Metric: R2 for triglyceride and classification accuracy at a PLS cut-off of 1.5 for species, one of several reported, so the fallback (`rmse`; `roc_auc` for species) (MET-1, MET-6: the cut-off is the PLS-DA habit, not a decision's threshold); inputs none.
- Risks for /add-dataset: about 65-150 labelled flies per task (`Tiny Data`, TP-5, TP-8; a class count per fold to check for species); the problem type depends on the task chosen (binary species or regression triglyceride), so it is left empty; GRAMS or ASD files may need a reader; the CO2 sedation and collection day as batch effects (SPLIT-30).
- Priority: gap 0, use case 0 (a research lab's screening), source + (paper and Dryad), shape 0 (tiny), risk - (two tasks of about 100-170 flies each).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Wild-caught Drosophila, NIR for species identity and triglyceride level (Dryad): targets: species / sample group (class), triglyceride (regression, if in the deposit); 266 spectra x 2151 bands; access: open (CC0, Dryad 10.5061/dryad.324ch00); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Live insects scanned; check what sample_group_code encodes and whether the triglyceride assay values are in the files.
