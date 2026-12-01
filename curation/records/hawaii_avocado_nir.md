---
unique_name: hawaii_avocado_nir
name: Hawaii avocados, handheld (Felix F-750) and benchtop NIR (Dryad)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Over Time'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2024'
collection_period: Jun 2022 - Jun 2023
problem_type: Multiclass Classification
original_data_state: Other
source_links:
- https://doi.org/10.5061/dryad.98sf7m0rj
- https://doi.org/10.1371/journal.pone.0303532
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: NIR spectra of 931 Hawaii avocados of seven varieties from the island's packing house, for the export check that only Sharwil may pass; a direct, stated use case, but the varieties were bought in different months, so variety and harvest date are confounded.
- Source: Liang et al. (University of Hawaii), "Non-destructive identification of varieties of Hawaii-grown avocados using near-infrared spectroscopy: Feasibility studies using bench-top and handheld spectrometers", PLOS ONE, 2024 (doi 10.1371/journal.pone.0303532); data on Dryad 10.5061/dryad.98sf7m0rj (2024-05-16, CC0): `OO_All199_ave_SNV.xlsx` (bench-top NIRQuest, 199 fruit of 2022, 1,000-2,400 nm, mean of three spots, SNV applied by the authors) and `Felix_2nd_ave.xlsx` (handheld Felix F-750, 732 fruit of 2023, 729-975 nm, "2nd derivative spectra" as the instrument outputs, measured after one, three, six, seven and/or eight days of ripening; the catalogue counts 1,139 rows x 83 bands), plus a README. Dryad methods: "931 avocados were acquired through the only packing house on the Island of Hawaii ... from June 2022 through June 2023"; Sharwil 537, Beshore 52, Yamagata 32, Nishikawa 97, Greengold 129, Cannon ball 43, a Sharwil seedling 41. Previewed: nothing (Dryad file downloads need a token; the methods text read through the Dryad API).
- Use case: the grower or the regulator (USDA-APHIS) must positively identify Sharwil before export; the abstract: variety identification by physical traits "can be erroneous and subjective, and has been disputed by growers"; fit direct (the actor and the decision are named); collection `Samples: Over Time` (harvests from June 2022 to June 2023; whether the files keep the date is open), `Entities: Recur` (a handheld fruit at several ripening days); type `Experimental Results`.
- Split: leaf [L-EXP.item] because [EXP.meets] a new fruit of the varieties the data holds and [EXP.repeated] yes (ripening days of one fruit); open: whether the harvest month ships (a later harvest would be the order and windows step), and which instrument is the task (two files, different fruit, years and states).
- Siblings and duplicates: no record of this data (searched avocado, the DOI; `avocado_sales` and `cropmapil_orchard_type` are other data). Spectral siblings: `mango_dmc_nir` (fruit NIR, AI `TBD -> Yes`, priority 2), `intact_mango_quality_nir`, `cucurbitaceae_fruit_visnir` (item 51 records). External collections: nirs4all (two entries, one per instrument).
- Better data: none found (quick look limited to the Dryad page and the paper).
- Papers and pages: the PLOS ONE paper (abstract read); arXiv 2611.31245.
- Metric: the paper's "total classification rates" (accuracy) for the varieties and for Sharwil against the rest, its only criterion (MET-5); accuracy-only papers have gone to the fallback (`ljubljana_breast_cancer`), so the fallback on probabilities, or for the Sharwil check a binary task (MET-1); inputs none.
- Risks for /add-dataset: variety tracks the harvest month and year (Beshore and Yamagata only in 2022 on the bench-top, Nishikawa and Greengold only in 2023 on the handheld), so a model may read the season (SPLIT-30, a hidden-group probe); the handheld spectra are second derivatives and the bench-top ones SNV-processed (state `processed`, spectra.md); small classes (32-52 fruit); the fruit id for grouping must be in the file (SPLIT-23).
- Priority: gap + (multiclass is thin), use case + (export authentication, stated), source + (PLOS ONE and Dryad), shape 0 (732 handheld fruit, classes of 32-537), risk - (variety confounded with harvest date).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Hawaii avocados, handheld (Felix F-750) and benchtop NIR (Dryad): targets: variety (class), days at room temperature (ripening); handheld 1,139 spectra x 83 bands, benchtop 199 spectra x 445 bands (SNV); access: open (CC0, Dryad 10.5061/dryad.98sf7m0rj); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Two catalogue entries are two instruments of one Dryad deposit. Use case: export variety check (only Sharwil may be exported). Repeat scans per fruit: group by fruit. The benchtop file is SNV-preprocessed.
