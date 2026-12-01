---
unique_name: western_highveld_soil_nir_mir
name: Western Highveld (South Africa) soil fertility with handheld NIR and MIR (Zenodo)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Spectral Data
- Database Snapshot
- 'Samples: Unknown'
collections:
- https://arxiv.org/abs/2611.31245
original_source: Other
year: '2025'
collection_period: Unknown
domain: environmental science & climate
problem_type: Regression
original_data_state: One Table
source_links:
- https://zenodo.org/records/17510653
- https://zenodo.org/api/records/17510653/files/NWU_NIR_MIR_Dataset.csv/content
- https://doi.org/10.5281/zenodo.17510653
- https://doi.org/10.1111/ejss.70014
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 803 soil samples from cultivated fields of two South African grain cooperatives, each with a handheld NeoSpectra NIR and a Bruker Alpha II MIR spectrum (1,906 positions, 7407-600 cm-1) and six routine fertility results (pH(KCl), P Bray-1, exchangeable K, Ca, Mg, Na); a local soil-testing task whose paper shows that the global library (OSSL) fails in this region.
- Source: Kock (North-West University), "Western Highveld Soil fertility, NIR and MIR spectral data", Zenodo 10.5281/zenodo.17510653, 2025-11-03, CC BY 4.0; it is the source of Kock, Ramphisa-Nghondzweni and Van Zijl, "Development of soil spectroscopy models for the Western Highveld region, South Africa: Why do we need local data?", European Journal of Soil Science, 2024/2025 (doi 10.1111/ejss.70014; MIR only, 979 samples, Cubist, PLSR and random forest). As published (header previewed): one `;`-separated CSV, `Sample Name` (such as `G23-46926`), `pH(KCl)`, `P(Bray 1)`, `K`, `Ca`, `Mg`, `Na`, then `spec.7407` to `spec.600` (NIR 7407-4003 cm-1 and MIR 3997-600 cm-1 in one row); "803 samples collected from cultivated fields managed by NWK Ltd. And GWK Ltd. in the Western Highveld region".
- Use case: a soil-testing laboratory or cooperative serving the region's farmers replaces part of the wet chemistry with spectra to give lime and fertiliser advice; the paper and the university's news piece name farmers and precision agriculture and warn that "farmers could be making decisions based on inaccurate data" without local models; fit direct. Collection: the cooperatives' samples released as one extract with no date per row (the `G23` prefix may encode a year, unchecked); the references from routine lab analysis of the same sample; type `Database Snapshot`.
- Split: [DB.meets] new samples arriving at the laboratory one by one → Order and windows step on an order rebuilt from `Sample Name`, open: whether the prefix is a year or batch and can be checked ([L-ORDER.windows] if three windows); otherwise the Forced step (nothing measurable: [FORCED.reason] answered no by the agent, a forced tag); a use case that maps fields not sampled would reach the Fill-in step instead.
- Siblings and duplicates: `open_soil_spectral_library` (`Yes`: KSSL and other libraries, global soil MIR, the paper's comparison), `lucas_topsoil` (`TBD -> Yes`), `africa_soil_property_prediction_challenge` (`TBD -> 2nd Tier`), `limesoda_precision_liming_soil` (`TBD -> Yes`) (other soil spectra tasks); not part of OSSL per the page; RamanBench records (PR 134) are Raman. No duplicate (grep for 17510653, Highveld). External collections: nirs4all catalogue (arXiv 2611.31245, entry `zenodo_western_highveld_soil_nir_mir`).
- Better data: none found for the region; OSSL (`open_soil_spectral_library`, larger, global) holds the same targets but the paper finds its models "consistently underpredicted" here, so it is not better data for this regional task.
- Papers and pages: Kock et al. (EJSS; abstract and repository summaries: OSSL predictions with RPIQ below 1, local models R2 above 0.76 for pH, Ca and Mg); NWU news "The soil sleuths of the Highveld"; an NWU thesis that combines NIR and MIR (not read).
- Metric: the paper reports R2, RMSE and RPIQ side by side (abstract), no one ranked criterion: the fallback `rmse` per property (MET-5, MET-8); inputs none.
- Risks for /add-dataset: the 979-sample MIR set of the paper against the 803 published here (the published one is the data, PROV-1); NIR and MIR in one row: two spectra, two `Spectrum` groups or one instrument per definition; P Bray-1 and the cations are skewed (target scale, MET-3); `Sample Name` is an ID, not a feature; `Spectral Data`: spectra.md is the guide: ship the spectrum in the source's state as one `Spectrum` group (CLEAN-26), the encodings compared by the benchmark (decision E).
- Priority: gap 0 (environmental science not thin), use case + (the paper names farmers' decisions and local calibration), source + (deposit and journal paper), shape 0 (803 samples, one feature type), no risk counted.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 51: "[2611.31245] Local subspace encoding for spectral prediction: from TabPFN to operator-adaptive calibration" (https://arxiv.org/abs/2611.31245).
- Western Highveld (South Africa) soil fertility with handheld NIR and MIR (Zenodo): targets: pH(KCl), P Bray-1, exchangeable K, Ca, Mg, Na; regression; 803 samples x 1906 bands (NIR + MIR); access: open (CC BY 4.0, Zenodo 17510653); the paper's use: part of the nirs4all catalogue the paper re-analysed (61 regression tasks / 76 classification datasets from a 164-entry snapshot); the paper does not say which entries; per-dataset scores not reported; remarks: Commercial fields; not part of OSSL as far as the page says (check).
