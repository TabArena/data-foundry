---
unique_name: anopheles_malaria_nir
name: Anopheles gambiae, NIR detection of Plasmodium falciparum infection (Harvard Dataverse)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2018'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.7910/DVN/YD34OX
- https://doi.org/10.1186/s12936-019-2719-9
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: NIR spectra of about 560 lab-colony Anopheles gambiae fed P. falciparum gametocytes, with qPCR infection and parasite load; a real surveillance task, but lab-reared, the uninfected controls come from separate feeding cups, and a much larger field dataset exists.
- Source: Maia, Kapulu, Muthui, Wagah, Fergusson et al. (Oxford, KEMRI-Wellcome, Glasgow), "Detection of Plasmodium falciparum infected Anopheles gambiae using near-infrared spectroscopy", Malaria Journal 18:85, 2019 (doi 10.1186/s12936-019-2719-9, PMC6423776); data on Harvard Dataverse 10.7910/DVN/YD34OX (2018-12-14): the spectra as GRAMS `.spc` files in a zip, `Calibration dataset.tab` (365 rows: `actual`, `feed`, `age`, `sampleid`, `parasite_load`, `Stage`) and `Validation dataset.tab` (197 rows), the GRAMS calibrations and a codebook (variable lists from Dataverse metadata). Paper: "750 Anopheles gambiae (Keele strain) mosquitoes were fed ... through standard membrane feeding assay" on three occasions; scanned at 7 (oocyst) or 14 (sporozoite) days; "All uninfected mosquitoes were from the group that had been fed blood without viable gametocytes"; random train/test assignment balanced by age. Previewed: the variable lists only (files behind a Dataverse guestbook).
- Use case: vector-control programmes screening mosquito populations for infection rates ("Large-scale surveillance of mosquito populations", abstract); fit approximate (lab strain; the authors: "Further research is needed to evaluate how the method performs in the field"); collection `Samples: No Time Dimension` (three designed feeds, no dates); type `Experimental Results`.
- Split: leaf [L-EXP.random] because [EXP.meets] new mosquitoes and [EXP.repeated] no (one scan per mosquito); open: a hold-out by feed round (three feeds, [L-EXP.kind] is too few groups), and whether oocyst and sporozoite are one task or two.
- Siblings and duplicates: no record of this data (searched anopheles, mosquito, the DOI); `drosophila_nir_species_triglyceride` (this batch) is the closest insect-NIR sibling. External collections: nirs4all (`harvard_dataverse_malaria_anopheles_gambiae_nir`).
- Better data: https://github.com/MwangaEP/Sporozoite-detection-funestus (Mwanga et al., Scientific Reports 14, 2024, doi 10.1038/s41598-024-63082-z): mid-infrared spectra of 7,178 field-collected An. funestus from rural Tanzania with sporozoite status by ELISA (4,281) or PCR (2,897), against about 560 lab mosquitoes here; the same target (infectious or not) for the same surveillance use, on wild mosquitoes; no record yet.
- Papers and pages: Maia et al. 2019; Mwanga et al. 2024 (data availability read).
- Metric: sensitivity, specificity and accuracy at the PLS cut-off, one of several (MET-1, MET-6: the cut-off is the PLS-DA habit), so the fallback on probabilities; inputs none.
- Risks for /add-dataset: infected and uninfected mosquitoes come from different cups of each feed (a batch that tracks the label, SPLIT-30, a hidden-group probe on `feed` and cup); GRAMS `.spc` files need a reader and a join to the tables on `sampleid`; about 230 oocyst-stage and 140 sporozoite-stage mosquitoes in the calibrations (small); guestbook access.
- Priority: gap 0, use case 0 (approximate: lab strain), source + (paper and Dataverse), shape 0 (about 560 mosquitoes), risk - (better data found; cup confound).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Anopheles gambiae, NIR detection of Plasmodium falciparum infection (Harvard Dataverse): targets: oocyst / sporozoite infection (class) or parasite load; count to confirm x 2151 bands; access: open (CC BY 4.0, Harvard Dataverse 10.7910/DVN/YD34OX); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Reference from dissection/ELISA; check sample count and whether the published validation sets are separate batches.
