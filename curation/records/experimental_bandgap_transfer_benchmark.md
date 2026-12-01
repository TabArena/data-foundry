---
unique_name: experimental_bandgap_transfer_benchmark
name: 'bandgap-benchmark (Shef-AIRE): DFT -> experimental band gap'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
original_source: Github
year: '2026'
domain: chemistry & material science
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/Shef-AIRE/bandgap-benchmark
- https://arxiv.org/abs/2604.25568
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 1,705 experimental band gaps (0.5-5 eV) re-compiled from three sources and matched to Materials Project structures; a benchmark cut, smaller than the existing `experimental_band_gap_zhuo` for the same target, with structure inputs.
- Source: Wang, Liu, Jungbluth, Ramadan, Oliver, Lu (Sheffield), "Benchmarking bandgap prediction in semiconductors under experimental and realistic evaluation settings" (RealMat-BaG), arXiv 2604.25568 (28 April 2026), earlier an ICLR 2025 workshop paper; GitHub Shef-AIRE/bandgap-benchmark (code MIT; MP structures CC BY 4.0; CIFs zipped or fetched with an MP API key). As published: `data/` JSON of MP ids and gaps, 1,705 experimental values (1,534 train, 171 test) and 60,218 PBE gaps for pretraining. Methods: experimental entries matched to MP by reduced formula, the lowest-formation-energy polymorph taken, ranges dropped, the median of repeats in 0.5-5 eV kept; 1,183 from BandgapDatabase1 (text-mined by ChemDataExtractor, Dong and Cole 2022), 185 from DS2 (Masood et al. 2023, hand-compiled), 337 from Matbench-expt (Zhuo et al. 2018).
- Use case: a materials scientist screens candidate semiconductors for a target band gap before synthesis; fit approximate (no actor named); collection `Samples: Unknown` (the release keeps no dates; BandgapDatabase1 records carry a DOI, but the repo's rows match them only by formula); type `Experimental Results` (a closed compilation).
- Split: leaf [L-EXP.kind] because [EXP.meets] the paper argues random splits overestimate real use and tests chemical systems, periodic groups and crystal systems held out (MatFold) and [EXP.kind-key] the chemical system is computable from the formula; open: none beyond the kind (chemical system against crystal system).
- Siblings and duplicates: `experimental_band_gap_zhuo` (`TBD -> Yes`, priority 3; Matbench expt_gap, 4,604 compositions) shares 337 rows by source and the target; this record adds 1,368 values from two other sources, so it is a different compilation, not a pure duplicate (PROV-4, PROV-6), but most of its new values are text-mined. `materials_project_properties` (DFT, the pretraining side). External collections: none.
- Better data: the existing record `experimental_band_gap_zhuo` (4,604 measured gaps of 2018, the same target and use case, no 0.5-5 eV cut).
- Papers and pages: the RealMat-BaG paper (GNNs pretrained on PBE gaps against LR, SVR, RFR on CGCNN-style averaged descriptors).
- Metric: MRAE (mean relative absolute error), Methods, "Prediction accuracy": "we emphasized MRAE in our experimental setting", the best model per fold chosen by it; MAE and R2 also reported; deliberate (MET-5); inputs none.
- Risks for /add-dataset: inputs are crystal structures (a graph task unless featurised; SEL-12 weighed); text-mined labels (BandgapDatabase1) of uneven quality; the polymorph choice by lowest formation energy assigns a structure the measurement may not have had; the 0.5-5 eV cut is a selection; overlap with `experimental_band_gap_zhuo`; PBE gaps as inputs would be DFT values, fine as features but the transfer framing (pretraining) is not a tabular task.
- Priority: gap 0, use case 0, source + (a paper and a repository), shape + (1,705 materials), risk - (better and overlapping data in `experimental_band_gap_zhuo`, structure inputs).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 9: "" ().
- bandgap-benchmark (Shef-AIRE): DFT -> experimental band gap: note group: 'Fidelity transfer - DFT -> experimental band gap (bias-limited)'; experimental band gap (eV); regression; 1,705 experimental gaps (1,534 train / 171 test) linked to MP structures, plus 60,218 PBE gaps for pretraining; access: open (code MIT; MP structures CC BY 4.0; MP API key for structures); the paper's use: listed in the curator's note (no paper use); related records: `experimental_band_gap_zhuo` (TBD -> Yes (related: Matbench expt_gap, one of this benchmark's experimental sources)); remarks: Experimental gaps compiled from BandgapDatabase1, DS2 and Matbench-expt; structure (CIF) inputs; overlaps the Zhuo/Matbench set.
