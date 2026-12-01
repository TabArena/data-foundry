---
unique_name: forage_quality_visnir
name: Forage nutritional quality, Vis-NIR and wet chemistry (Harvard Dataverse)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Spectral Data
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- Multi-target
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2024'
collection_period: Apr 2011 - Oct 2019
domain: biology & life sciences
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.7910/DVN/XPNIQY
- https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/XPNIQY
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: 1,112 dried and ground Urochloa humidicola forage samples from CIAT's breeding trials in Colombia, 2011-2019, with Vis-NIR absorbance (400-2,498 nm, 1,050 bands), harvest date and location, and wet-chemistry NDF, ADF, digestibility and crude protein; a stated breeding use case with dated rows.
- Source: Camelo Munevar, Cardoso Arango, Jauregui, Espitia Buitrago and Mazabel Parra (Alliance of Bioversity International and CIAT), "Near-Infrared Spectroscopy and Wet Chemistry Dataset for Forage Nutritional Quality Assessment in Urochloa humidicola", Harvard Dataverse 10.7910/DVN/XPNIQY (deposited 2024-07-09, V3; CC BY 4.0 per the extraction note, the API returned no licence name). As published: "From 2011 to 2019, samples of Urochloa humidicola ... from the breeding program have been harvested ... This data set comprises a total of 1012 samples"; `02a. Fulldata.tab` has 1,112 rows and the columns `Country`, `Location`, `Harvest date`, `FDN`, `FDA`, `DIVMS`, `PC` and 1,050 bands (Dataverse's variable metadata); per-target files NDF 995, ADF 996, IVDMD 995, CP 469 rows; a ReadMe.docx. Previewed: the variable lists only (the files sit behind a Dataverse guestbook form).
- Use case: the breeding programme selects "nutritionally promising genotypes" by NIR because "the laboratory analytical method ... is not cost effective in trials with a large number of plants" (description); fit direct; collection `Samples: Over Time`, `Time: Dated` (`Harvest date`); entities open (no genotype column among the variables read, though the per-target descriptions mention genotype); type `Experimental Results` (field trials of a breeding programme; dated rows stay experimental results, SPLIT-34 rule 3).
- Split: leaf [L-ORDER.windows] because [EXP.meets] the programme scores later harvests (later samples one after another) and [ORDER.order] `Harvest date` is recorded, with nine years for windows; open: the windows check, a genotype or plot key (the place step by `Location` if the use case meets a new site).
- Siblings and duplicates: no record of this data (searched forage, Urochloa, the DOI). Spectral siblings: `perten_cereals_nir`, `grapevine_leaf_traits_nir_wvapol`, `madagascar_organic_resources_visnir` (item 51). External collections: nirs4all (`harvard_dataverse_forage_quality_visnir_manual`).
- Better data: none found (quick look limited to the Dataverse page).
- Papers and pages: the Dataverse record; no paper found that published the data.
- Metric: none found (the Dataverse description reports no model scores; ReadMe not read), so the fallback `rmse` per target (MET-1); inputs none.
- Risks for /add-dataset: access through a guestbook form (no reject; a curator fills it); 1,112 rows against the description's 1,012, to reconcile; one target per task or `Multi-target` (CP on 469 rows only); Spanish column names (`FDN` = NDF, `FDA` = ADF, `DIVMS` = IVDMD, `PC` = CP); repeated genotypes across harvests unseen without a genotype id (SPLIT-23).
- Priority: gap 0, use case + (breeding selection, stated), source + (CIAT on Harvard Dataverse, documented), shape + (1,112 dated rows over nine years and several locations), no listed risk.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Forage nutritional quality, Vis-NIR and wet chemistry (Harvard Dataverse): targets: NDF, ADF, IVDMD, crude protein; regression; several hundred samples (count to confirm) x 1050 bands; access: open (CC BY 4.0, Harvard Dataverse 10.7910/DVN/XPNIQY); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Wet-chemistry references; per-target files (NDF, ADF, IVDMD, CP) suggest different n per target.
