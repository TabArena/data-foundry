---
unique_name: energetic_materials_decomposition_temperature
name: Decomposition temperature of energetic compounds (Wespiser & Mathieu 2023, curated by Pandey & Roy 2024) / Crystal density from the Crystallography Open Database (Wespiser & Mathieu 2023, curated by Pandey & Roy 2024)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2611.14462
original_source: Other
domain: chemistry & material science
problem_type: Regression
source_links:
- https://doi.org/10.1039/d4ya00215f
- https://doi.org/10.1002/prep.202200264
- https://www.crystallography.net/cod/
- https://doi.org/10.1107/S0021889809016690
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: decomposition temperatures (DSC, K) of 565 energetic compounds compiled from the literature, SMILES only, plus a second, larger set in the same record (crystal densities of 12,792 organic crystals from the Crystallography Open Database) that should be its own record; small, multi-source and noisy, and the topic (energetic materials) needs the curator's ethics call (SEL-1).
- Source: Wespiser and Mathieu, "Application of Machine Learning to the Design of Energetic Materials: Preliminary Experience and Comparison with Alternative Techniques", Propellants Explos Pyrotech 48:e202200264 (2023), doi 10.1002/prep.202200264 (not read; per arXiv 2611.14462 it "compiles 671 differential scanning calorimetry (DSC) measurements from the literature" and 13,351 COD entries for organic compounds); curated by Pandey and Roy, "Predicting the performance and stability parameters of energetic materials (EMs) using a machine learning-based q-RASPR approach", Energy Adv 3:1293-1306 (2024), doi 10.1039/d4ya00215f (full text and SI not read: rsc.org returned 403), which removed duplicates and mixtures (565 compounds, 656 in that paper being a typo per arXiv 2611.14462) and averaged duplicate COD entries (12,805). As used by arXiv 2611.14462: "Each compound is described by its SMILES string only, and the target is its decomposition temperature, given in kelvin"; "the data of Pandey and Roy (2024) do not contain any experimental features, so we do not know the source of each observation". The density set: COD (Gražulis et al., J Appl Cryst 2009, doi 10.1107/S0021889809016690), densities "calculated from crystal structures obtained via X-ray crystallography", only about 9% of compounds energetic.
- Use case: a chemist screens candidate energetic compounds for thermal stability (heat resistance) before synthesis; Pandey and Roy name screening databases, assessing new compounds and designing heat-resistant energetic materials (abstract, from the search summary); fit direct for new molecules, approximate for the noise of mixed DSC protocols; collection: literature values compiled over years with the source of each row dropped in the curated file, `Samples: Unknown` (whether Wespiser and Mathieu's compilation keeps references or years is unknown), target measured with the compound; type Expanding Science Catalogue (a cut of the literature; the COD is a growing database).
- Split: leaf L-FAMILY.key (Grouped · `UnseenGroup`, the scaffold) likely, because CAT.next-items is yes (new compounds) and CAT.entry-date is no for the curated file (no date or reference per row), so the family-key step with a scaffold from the SMILES; open: whether Wespiser and Mathieu's file keeps a reference per value (an entry date, CAT.entry-date), and Pandey and Roy's own train/test split, which arXiv 2611.14462 also reports (SPLIT-5, a claim).
- Siblings and duplicates: `energetic_materials_impact_sensitivity` (same Zotero item, a distinct target, PROV-7); no other record (grep energetic, decomposition temperature, crystal density, Crystallography Open Database, prep.202200264, d4ya00215f). External collections: arXiv 2611.14462 (the Zotero item).
- Better data: none confirmed (quick look: arXiv 2608.23874, "Differential Learning for Robust Prediction of Thermal Stability with Application to Energetic Materials", uses a heterogeneous multi-laboratory thermal-stability set whose size and release the abstract does not give; worth a look by the curator). For the density part, the full COD (over 500,000 structures) is the larger parent.
- Papers and pages: Wespiser and Mathieu 2023; Pandey and Roy 2024 (q-RASPR, R2 0.64 for decomposition temperature on training); arXiv 2611.14462 (TabPFN v3.5 RMSE 48.8 K, R2 0.701, against q-RASPR 55.2 K on Pandey and Roy's split; density 0.0314 g/cm3).
- Metric: Pandey and Roy report several QSPR validation metrics (R2 and others, by the abstract; text not read), so no single deliberate one is known: the fallback `rmse` (MET-5, MET-8); arXiv 2611.14462 ranks by RMSE; inputs none.
- Risks for /add-dataset: SEL-1, a dual-use domain (energetic materials); split the record: the COD density set (12,792 compounds, 91% not energetic) is a different dataset and task from the 565 decomposition temperatures (PROV-7); data access unverified (the RSC SI returned 403; the Wiley SI not checked); DSC onset against peak temperatures and heating rates mixed across sources (USE-5, target definition); SMILES only, so the features are what the definition computes (molecules.md).
- Priority: gap 0 (chemistry & material science, regression not thin), use case + (the source names the screening of heat-resistant energetic materials), source + (two papers trace the compilation), shape 0 (565 compounds, SMILES only), risk - (the SEL-1 question and a second dataset bundled in the record).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 27: "Accurate predictions of properties of energetic materials with tabular foundation models" (https://arxiv.org/abs/2611.14462).
- Decomposition temperature of energetic compounds (Wespiser & Mathieu 2023, curated by Pandey & Roy 2024): DSC decomposition temperature (K); regression; 565 compounds, SMILES only; access: open per the publications' SI (not checked); the paper's use: 10x repeated 10-fold CV and Pandey & Roy's train/test split; RMSE; TabPFN v3.5 48.8 K (R2 0.701) vs q-RASPR 55.2 K; remarks: SMILES only (descriptors computed by the authors); multi-source measurements, noisy; small. Dual-use topic.
- Crystal density from the Crystallography Open Database (Wespiser & Mathieu 2023, curated by Pandey & Roy 2024): crystal density (g/cm3); regression; 12,792 compounds after averaging duplicates, SMILES only; access: open; the paper's use: 10x repeated 10-fold CV and Pandey & Roy split; RMSE; TabPFN v3.5 0.0314 g/cm3 (R2 0.973) vs q-RASPR 0.0470; remarks: Density derived from X-ray structures (a measurement, but computed from cell volume); only about 9% of compounds are energetic. The full COD is far larger; the 13,351-entry compilation is Wespiser & Mathieu's.
