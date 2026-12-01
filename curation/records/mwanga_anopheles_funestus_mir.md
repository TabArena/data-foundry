---
unique_name: mwanga_anopheles_funestus_mir
name: Field An. funestus MIR spectra with sporozoite status (Mwanga et al. 2024)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Spectral Data
- Survey
- 'Samples: Over Time'
- 'Time: Lost'
original_source: Github
year: '2024'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://github.com/MwangaEP/Sporozoite-detection-funestus
- https://doi.org/10.1038/s41598-024-63082-z
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: mid-infrared spectra of 7,178 wild Anopheles funestus caught in Tanzanian households, each with its P. falciparum sporozoite status by ELISA (4,281 mosquitoes, 184 positive) or PCR (2,897, 144 positive); a real surveillance task on field mosquitoes, open on GitHub.
- Source: Mwanga, Kweyamba, Siria, Mshani, Mchola, Makala, Seleman, Abbasi, Mwinyi, González-Jiménez, Waynne, Baldini, Babayan and Okumu, "Reagent-free detection of Plasmodium falciparum malaria infections in field-collected mosquitoes using mid-infrared spectroscopy and machine learning", Scientific Reports 14 (2024), doi 10.1038/s41598-024-63082-z (PMC11130311, abstract and methods read); data and code at github.com/MwangaEP/Sporozoite-detection-funestus (licence file GPL-3.0; the paper: the spectra and code "are deposited ... and available at" the repository). As published (metadata columns streamed, spectra discarded): `Data/Sporozoite_full.csv`, 4,281 rows: `Species` (all AF), `Village` (IK 2,177, IG 1,689, SU 415), `Sporozoite` (Positive 184), `Status` (SF), `ID`, `StoTime` (storage time), then ATR-FTIR absorbance from 3855 cm-1 down in 2 cm-1 steps (Bruker ALPHA II, 4000-400 cm-1, 32 scans per spectrum); `ELISA_df_iv.csv` and `PCR_df_iv.csv` (spectra per reference), PCR Cq files, and two files of another study (`Biological_attr.dat`, `wild_funestus_age.dat`).
- Use case: malaria control programmes estimate the sporozoite rate and the entomological inoculation rate from trapped mosquitoes without reagents (the abstract: "with potential for enhancing surveillance in malaria-endemic regions"); fit direct; collection: CDC light traps in households of five villages of Kilombero and Ulanga, collection dates not reported (`Samples: Over Time`, `Time: Lost`), heads and thoraces scanned after at least five days of drying, then ELISA or PCR on the same specimen (the label with the features); type `Survey` (entomological field sampling).
- Split: leaf [L-PLACE.groups] (Grouped · `UnseenGroup`, the village) because [SUR.meets] mosquitoes from places the collection did not sample and [PLACE.several] three villages in the ELISA file (five in the paper); open: later rounds at the same villages ([SUR.meets] a later round; no dates published, so the Forced step), and whether three villages are enough groups (else [L-PLACE.random], the transfer untested).
- Siblings and duplicates: `anopheles_malaria_nir` (`TBD -> 2nd Tier`, lab-reared An. gambiae on NIR), `drosophila_nir_species_triglyceride` (insect NIR); no duplicate (grep funestus, sporozoite, MwangaEP). External collections: none found.
- Better data: found as better data for `anopheles_malaria_nir`; a quick look found no larger public set of field mosquitoes with infection status.
- Papers and pages: Mwanga et al. 2024; the same group's MIRS papers on mosquito age and blood meals (siblings to check).
- Metric: accuracy against ELISA and PCR after undersampling the negatives (92% and 93%), with confusion matrices and sporozoite-rate estimates: one of several, at the classifier's default threshold (MET-5, MET-6), so the fallback on probabilities (`roc_auc` or `log_loss`, MET-8); inputs none.
- Risks for /add-dataset: two references on two subsets (one task per reference, or the reference as a column; the curator's call); 4.3% positives in the ELISA file (about 37 per test fold of five, TP-8 to check); `StoTime` and scan sessions may separate the classes (a hidden-group probe, SPLIT-30); `ID` repeats (200 repeated values in the ELISA file), so the specimen key is to be found; a GPL-3.0 licence file (a code licence) over the data (a note); `Spectral Data`: spectra.md is the guide (a declared `Spectrum`, ATR-FTIR absorbance, the state to read from the code, CLEAN-26).
- Priority: gap 0, use case + (the paper names surveillance and the EIR), source + (paper with the data on GitHub), shape + (7,178 mosquitoes, villages), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `anopheles_malaria_nir`: 7,178 field-collected mosquitoes from rural Tanzania, ELISA or PCR infection status.
