---
unique_name: rice_amylose_nir
name: Rice flour amylose content, NIR transflection (Data in Brief 2017)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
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
year: '2017'
collection_period: 2012-2015
problem_type: Regression
original_data_state: Other
source_links:
- https://www.sciencedirect.com/science/article/pii/S2352340917305176
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5712058/
- https://doi.org/10.1016/j.dib.2017.09.077
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 168 rice flour samples of a Portuguese breeding programme with the iodine-method amylose content and two FT-NIR spectra each; a real screening task but tiny, and the file's sample metadata (variety, site, season) is not described.
- Source: Sampaio, Soares, Castanho, Almeida, Oliveira and Brites (INIAV, Portugal), "Dataset of Near-infrared spectroscopy measurement for amylose determination using PLS algorithms", Data in Brief 15:389-396, 2017 (CC BY 4.0). As published (PMC5712058): "Sixteen rice varieties ... were grown in three very different micro climates ... along four seasons (2012-2015), providing 168 samples", plus 11 IRRI standard varieties; amylose by ISO 6647-2 (in duplicate); spectra on a Bruker MPA in transflection, 12,000-4,000 cm-1 at 16 cm-1, "For each rice sample two spectra were obtained" (`RawData.mat`); outliers removed by PCA and samples split into calibration and validation; the amylose values and the siPLS predictions in an Excel file. The catalogue's 313 rows x 1,154 bands fit two spectra per sample after outliers (not checked). Previewed: nothing.
- Use case: a rice breeding programme screens lines for amylose (cooking quality) by NIR instead of the iodine assay; the actor is implied by the breeding programme, not stated; fit approximate; collection `Samples: Unknown` (four seasons, but whether the file keeps the season is not stated), `Entities: Recur` (two spectra per sample; varieties over sites and seasons); type `Experimental Results`.
- Split: leaf [L-EXP.item] because [EXP.meets] new samples of breeding lines and [EXP.repeated] yes (two spectra per sample); open: whether variety, site and season ship (new varieties would be [L-EXP.kind], a later season the order and windows step).
- Siblings and duplicates: no other record of this data (searched amylose, the DOI); `perten_cereals_nir` (a nirs4all record of this run) is another grain task. External collections: nirs4all (`data_in_brief_rice_amylose_transflection_nir_matio`) and the AOM panel task `Rice_Amylose_313`, per the extraction notes.
- Better data: none found (web search for open rice amylose NIR datasets: Delwiche et al. 1995, 50 US varieties, and single-kernel studies, no released spectra).
- Papers and pages: the Data in Brief article; arXiv 2611.31245 (catalogue, no per-dataset scores).
- Metric: none stated in the article's text (it shows siPLS fits in figures), so the fallback `rmse` on amylose percent (MET-1); inputs none.
- Risks for /add-dataset: 168 samples (`Tiny Data`, TP-5); the two spectra of one sample must stay together (SPLIT-23, LEAK-17); the sample ids in the .mat must match the Excel's amylose rows (a join); the authors' PCA outlier removal and calibration/validation split are not ours to reuse as features.
- Priority: gap 0, use case 0 (actor implied), source + (Data in Brief), shape 0 (168 samples), risk - (replicate spectra and a join on ids not yet seen).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Rice flour amylose content, NIR transflection (Data in Brief 2017): target: amylose %; regression; 313 samples x 1154 NIR bands; access: open (CC BY 4.0, Data in Brief); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Lab reference amylose; a task of the AOM panel (Rice_Amylose_313).
