---
unique_name: illicit_drugs_portable_nir
name: Illicit drugs and forensic casework samples on five portable NIR spectrometers (UvA figshare)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Unknown'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2022'
collection_period: Unknown
domain: chemistry & material science
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://uvaauas.figshare.com/articles/dataset/Dataset_of_Near-Infrared_Spectral_Data_of_Illicit-Drugs_and_Forensic_Casework_Samples_Analyzed_by_Five_Portable_Spectrometers_Operating_in_Different_Wavelength_Ranges/21252300
- https://api.figshare.com/v2/articles/21252300
- https://doi.org/10.1016/j.dib.2022.108660
- https://doi.org/10.1016/j.forc.2022.100437
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: raw NIR spectra of 430 seized-drug, reference and mixture samples on five instruments (one lab-grade ASD, four portable), with the GC-MS/FTIR-confirmed main component, for on-scene presumptive drug testing by police; a direct use case, but the sample sets are assembled by design and many components have few samples.
- Source: Kranenburg, Weesepoel, Alewijn, Sap, Arisz, van Esch, Keizers and van Asten (University of Amsterdam, Amsterdam Police, Wageningen Food Safety Research, RIVM), "Dataset of near-infrared spectral data of illicit-drugs and forensic casework samples analyzed by five portable spectrometers operating in different wavelength ranges", Data in Brief, 2022 (doi 10.1016/j.dib.2022.108660, PMC9679452); data on UvA figshare 21252300 (2022-10-12, CC BY 4.0, `dataset.zip`, 46.8 MB); research paper Forensic Chemistry 2022, 100437. As published: seven sets, C (17 common drugs), D (38 designer drugs), N (40 negatives and adulterants), PAM (104 seized powders, 2020), K (88 binary cocaine mixtures "in 10 wt% steps", prepared), T (72 intact ecstasy tablets, 2020), P (71 crushed tablets); `metadata.xlsx` gives per sample the main component, the salt form and adulterants; 24 files of replicate scans and 24 of replicate means, one per set and instrument (ASD 350-2,500 nm 2,151 points; NeoSpectra 160; NIRone 201; MicroNIR 125; SCiO 331), "Raw (non processed data"; set K not on the NIRone. Previewed: nothing.
- Use case: police officers identify a seized powder or tablet on scene, where colour spot tests fail on new psychoactive substances (abstract); fit direct for PAM and T, approximate for the prepared sets; collection `Samples: Unknown` (casework of 2020 and older reference material, no dates per row stated), `Entities: Recur` (replicate scans; the same tablets intact in T and crushed in P, per the data article); type `Experimental Results`.
- Split: leaf [L-EXP.item] because [EXP.meets] new seized samples and [EXP.repeated] yes (replicates, a tablet in two forms); open: one instrument per task or the instrument transfer (another instrument is the place step, [L-PLACE.groups]), which sets enter (the K mixtures are a designed calibration), and the class list (main component, or cocaine yes/no as in the authors' earlier work).
- Siblings and duplicates: no record of this data (searched illicit, the figshare id); `ucph_tablets_nir`, `ucph_granules_api_nir` (item 51) are pharmaceutical NIR; `raman_pharmaceutical_ingredients` (draft PR 134) another technique. External collections: nirs4all (`figshare_uva_illicit_drugs_avg_nir`).
- Better data: none found (quick look limited to the data article and figshare).
- Papers and pages: the Data in Brief article (read through PMC); the Forensic Chemistry paper (not read).
- Metric: none found (the data article reports no scores; the Forensic Chemistry paper not read), so the fallback on probabilities (MET-1); inputs none.
- Risks for /add-dataset: many components with one or a few samples (designer drugs, 38 samples), so rare classes need merging or dropping (TP-8); tablets in T and P must share a group (LEAK-17, SPLIT-23); set membership tracks the label (N holds the negatives, K is all cocaine), a shortcut through the packaging (vials against plastic bags) and set (SPLIT-30); five instrument grids, one per task (spectra.md, one grid); casework from police seizures, anonymised and approved for publication (SEL-1 holds on the data article's ethics statement).
- Priority: gap + (multiclass is thin), use case + (on-scene drug testing, stated), source + (data article, research paper, figshare), shape 0 (430 samples, small classes), risk - (sets assembled by design track the label).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Illicit drugs and forensic casework samples on five portable NIR spectrometers (UvA figshare): targets: main component (class), salt form, matrix; 599 samples x 2968 bands (five instruments, sample means); access: open (CC BY 4.0, figshare 21252300); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Real casework plus reference mixtures; five instruments with different ranges; one instrument per task or a multi-instrument table to decide.
