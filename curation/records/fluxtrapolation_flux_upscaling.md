---
unique_name: fluxtrapolation_flux_upscaling
name: FLUXtrapolation (hourly ET, GPP and NEE of 207 FLUXNET towers, 2015-2022, flux upscaling benchmark)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Non-IID (Grouped)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2026'
collection_period: 2015-2022
domain: environmental science & climate
required_split:
- Grouped (NON-IID)
problem_type: Regression
original_data_state: Other
source_links:
- https://doi.org/10.7910/DVN/Q1MPVG
- https://github.com/anyafries/FLUXtrapolation
- https://anyafries.github.io/FLUXtrapolation-leaderboard/index.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-15):** `TBD -> Yes`, priority 3: hourly ET, GPP and NEE at 207 eddy-covariance towers
(2015-2022) from 13 weather, satellite and vegetation-type inputs, processed with the FLUXCOM-X pipeline and published
with fixed site-held-out splits for flux upscaling; the same task as `carbonfluxbench_flux_tower_upscaling` at another
resolution, with clustered towers and partitioned targets to settle.
- Source: Fries, Nelson, Jung, Reichstein, Peters, "FLUXtrapolation: A benchmark on extrapolating ecosystem fluxes",
  NeurIPS 2026 Evaluations and Datasets track (ETH Zürich and MPI for Biogeochemistry Jena; full text read
  2026-12-15). Data on Harvard Dataverse doi:10.7910/DVN/Q1MPVG (deposited 2026-05-05, version 1.0, CC BY 4.0,
  depositor U. Weber, MPI-BGC), code and leaderboard on GitHub anyafries/FLUXtrapolation. As published: 207 CSV files,
  one per site, 2.92 GB, all in one schema of 34 columns: `time` (hourly), 7 meteorological inputs (TA, VPD, SW_IN and
  four potential-radiation terms), 5 VIIRS inputs (LST_Day, LST_Night, EVI, NIRv, NDWI_SWIR2), the plant functional
  type one-hot over 14 classes, the targets NEE, GPP and ET, `qc_mask`, `tower_lat`, `tower_lon`, `year` (Table 2).
  Measured on `AU-Cum.csv` (downloaded 2026-12-15): 70,128 rows, the full hourly grid of 2015-2022 with no missing
  cell, `qc_mask` true on 56.9% of the hours; GPP has no exact zero, ET 0.7%. By file size, about 8.6M site-hours in
  all, of which about half pass `qc_mask`.
- Use case: Sec. 1: "producing global flux estimates requires predicting fluxes at locations without towers, a task
  known as upscaling"; Sec. 2: the global products "play an important role in both carbon-cycle science and
  climate-policy monitoring" (FLUXCOM-X for European forest-carbon monitoring). Actor: a team such as FLUXCOM-X building
  a gridded flux product for the years the towers cover, from inputs available everywhere (Appendix A: "meteorology
  from reanalysis such as ERA5, PFT from satellite land-cover maps"). Fit approximate: the tower's own meteorology
  stands in for reanalysis, and a tower footprint for a grid cell. The paper's temporal scenario (later years at known
  towers) is a second, milder use case. Collection `Samples: Over Time`, `Time: Dated` (`time` on every row),
  `Entities: Recur` (each tower over up to 8 years); no target tag, since the flux is of the same hour as the inputs;
  type `Panel Data` (towers at hourly occasions, identified by the file name).
- Split: leaf [L-FILL.whole] because [PAN.when] fill in the covered period (locations with no tower in those years),
  [FILL.later] no (unmeasured places, not later labels), [FILL.scattered] whole units (a site with no tower), [FILL.key]
  yes (the site id from the file name, and coordinates). The source's own splits agree: `spatial-easy40` holds out 40
  random sites and `TA40` the 40 warmest sites, with 20 validation sites each, as fixed lists in `dataloader.py`; the
  repository also has `spatial-easy40-v2`, a re-draw of the 40 test sites (seed 20260726) that is not in the paper.
  Open: the same-time check, for co-located towers (below); which of the source's splits a definition ships.
- Siblings and duplicates: `carbonfluxbench_flux_tower_upscaling` (CarbonBench, `TBD -> Yes`, priority 2, curator CC
  2026-10-30): the same upscaling task from FLUXNET-type towers, held out by site, but daily, about 474 sites over
  2000-2024, GPP, RECO and NEE (no ET), about 150 ERA5-Land and MODIS inputs. The tower sets overlap (the site overlap
  is not measured). Not a `Duplicate`: another source, another resolution and other inputs (PROV-4); the curator
  decides whether one enters or both. Searched the records for flux, FLUXNET, eddy, evapotranspiration, FLUXCOM and
  the DOI: no other record. External collections: none found.
- Better data: none found that is better on both counts. CarbonBench has more sites and years but is daily and has no
  ET; this record has hourly ET, fixed published splits and the FLUXCOM-X quality control. Not screened, but named in
  the paper's related work: CarbonSense (Fortier et al., ICLR 2025) and the FLUXNET2015-based ET benchmark of Li et al.
  (ESSD 2025, 2000-2022), both without fixed splits (Sec. 1.1).
- Papers and pages: the NeurIPS 2026 paper; the GitHub README and leaderboard; the FLUXCOM-X papers it adapts (Nelson et
  al., Biogeosciences 2024; Jung et al., Biogeosciences 2020); the data citations of the 207 sites (Table 3).
- Metric: RMSE per test site or site-year (Eq. 1), summarised by the median and the 90th percentile over domains, at
  six temporal scales (hourly, weekly, seasonal, anomalies, interannual variability, site mean; Appendix C), and a skill
  score against linear regression averaged over scenario and scale (Sec. 4). The paper calls the skill score "a compact
  summary, but not as a stand-alone evaluation metric": one of several, so the fallback `rmse` (MET-5). A per-site score
  needs the site id as a scoring column (MET-2), and the aggregated scales need `time`.
- Risks for /add-dataset:
  - Co-located towers: many sites come in clusters a few kilometres apart (US-Tw1/Tw3/Tw4, US-Ro1 to Ro6, US-CF1 to
    CF4, US-ICh/ICs/ICt, the US-BZ sites, CA-TP1/TP3/TPD, US-HB1 to HB3, the four RCEW sites, ES-LM1/LM2, IT-MtM/MtP,
    RU-Fy2/Fyo, US-Ho1/Ho2, among others). They share the hour's weather, so a held-out site's neighbour in training
    carries much of its target (the same-time check of SPLIT-32 and [L-FILL.whole]). Options: group by tower cluster
    (coordinates within a radius) rather than by site, or keep the source's site lists and say so in the group basis.
    Not measured.
  - Targets (USE-5): NEE is measured; GPP is partitioned from NEE with the night-time method (Appendix A.1), a model of
    respiration from air temperature, so GPP carries a function of TA by construction; ET comes from the latent heat
    flux. All three are gap-filled with marginal distribution sampling, and `qc_mask` marks the hours with a measured
    value and days that pass the consistency checks. The code trains only on `qc_mask` hours but scores the test set on
    every hour, gap-filled values included (`dataloader.py`, `_build_site_blocks`). Testing on `qc_mask` rows only is
    the cleaner choice.
  - Three targets: the paper treats ET, GPP and NEE as separate tasks; a definition picks one or ships one per target.
  - Inputs: the 5 VIIRS columns are indices and temperatures averaged over a 1 km radius around the tower, numbers and
    not images, the same call as CarbonBench's MODIS columns (SEL-13 against SEL-15 and SEL-2). Meteorology and remote
    sensing are gap-filled, the long meteorological gaps from ERA5 (Appendix A.1), so some inputs are themselves
    estimates. `tower_lat` and `tower_lon` identify the site: keep or drop is a choice of the definition (a tower's
    coordinates are known at a grid cell too).
  - Size: about 8.6M hours (about 4M to 5M with `qc_mask`), above the row budget: subsample, or aggregate to daily
    means (which would bring it close to CarbonBench).
  - Fetching: open, one file per site through the Dataverse API, no sign-in.
- Priority: gap 0 (environmental science and climate holds 10 accepted datasets, regression and grouped are not thin),
  use case + (the paper names global upscaling for carbon-cycle science and policy monitoring), source + (a NeurIPS
  dataset paper with the FLUXCOM-X team, data on Dataverse under CC BY 4.0), shape + (207 towers, hourly, 8 years, three
  targets, fixed site splits), risk - (co-located towers, partitioned and gap-filled targets, the satellite-input call,
  the overlap with CarbonBench).
- Not checked: the site overlap with CarbonBench; how many towers sit within a few kilometres of another; `qc_mask` and
  the date range of every site other than AU-Cum; the leaderboard's entries. Licence: CC BY 4.0, and users must cite
  the 207 site datasets under the FLUXNET data policy (Appendix A).

## Reference

Fries A., Nelson J. A., Jung M., Reichstein M., Peters J. (2026). FLUXtrapolation: A benchmark on extrapolating
ecosystem fluxes. Advances in Neural Information Processing Systems (NeurIPS 2026), Track on Evaluations and Datasets.
Data: Weber U. (2026). FLUXtrapolation. Harvard Dataverse, doi:10.7910/DVN/Q1MPVG.
