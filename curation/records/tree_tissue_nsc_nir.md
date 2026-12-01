---
unique_name: tree_tissue_nsc_nir
name: Tree tissues, non-structural carbohydrates by NIR (Dryad)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Unknown'
- 'Entities: Recur'
- Tiny Data
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2015'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.5061/dryad.jd2cb
- https://doi.org/10.1111/2041-210X.12391
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 180 ground tree-tissue samples (root, stem, branch, leaf) of 73 species with wet-chemistry sugars, starch and total non-structural carbohydrates and a NIR spectrum each; a real lab calibration across species, tiny.
- Source: Ramirez, Posada, Handa, Hoch, Vohland, Messier and Reu, "Near infrared spectroscopy (NIRS) predicts non-structural carbohydrate concentrations in different tissue types of a broad range of tree species", Methods in Ecology and Evolution, 2015 (doi 10.1111/2041-210X.12391); data on Dryad 10.5061/dryad.jd2cb (2015-05-04, CC0): `info_samples.csv` (100 KB), `NSC_data.csv` (14 KB), `spectra_data.csv` (12.9 MB) and the R script. Abstract: "In total, 180 samples from different tree organs (root, stem, branch, leaf) belonging to 73 tree species from tropical and temperate biomes were analysed"; PLSR with CARS; "total NSC (r2 of 0.91, RMSE of 1.34% in external validation)". The catalogue counts 180 x 1,154 bands. Previewed: nothing.
- Use case: an ecophysiology lab replaces the costly NSC assay with NIR for many samples ("procedures for measuring NSC in plant tissue are expensive and time-consuming"); actor a research lab; fit approximate; collection `Samples: Unknown`, `Entities: Recur` (species over tissues); type `Experimental Results`.
- Split: leaf [L-EXP.kind] because [EXP.meets] species the calibration has not seen (the paper's aim is "a general NSC concentration calibration" across species and tissues) and [EXP.kind-key] the species in `info_samples.csv` (to check); open: the enough-groups check on 73 species, whether the item ([L-EXP.random]) is the better reading.
- Siblings and duplicates: no record of this data (searched non-structural, the DOI); `borneo_tree_girdling_leaf_spectra` (this batch) and the EcoSIS leaf records are other plant spectra. External collections: nirs4all (`dryad_tree_tissue_nsc_nir_manual`).
- Better data: none found (quick look limited to the Dryad page and the abstract).
- Papers and pages: the MEE paper (abstract read).
- Metric: RMSE (and r2) in external validation for each NSC fraction, the chemometrics habit, the same as the fallback `rmse` (MET-1); inputs none.
- Risks for /add-dataset: 180 samples (`Tiny Data`, TP-5); three tables joined on a sample id (a join); which fraction is the target (total NSC is the paper's headline); dried and ground tissue, so the spectra are lab readings.
- Priority: gap 0, use case 0 (a research lab), source + (MEE paper and Dryad), shape 0 (180 samples), no listed risk.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Tree tissues, non-structural carbohydrates by NIR (Dryad): targets: sugars, starch, NSC, TG (wet chemistry); regression; 180 samples x 1154 bands; access: open (CC0, Dryad 10.5061/dryad.jd2cb); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Lab-assayed NSC; several tissues and species.
