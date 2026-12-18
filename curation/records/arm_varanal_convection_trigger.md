---
unique_name: arm_varanal_convection_trigger
name: 'ARM constrained variational analysis: deep-convection trigger (SGP, Manaus)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Features: Revised Later'
- Panel Data
original_source: GOV Website
collection_period: 1999-2015 (SGP Jun-Aug 1999-2009; MAO 2014-2015)
domain: environmental science & climate
problem_type: Binary Classification
original_data_state: Other
source_links:
- https://doi.org/10.1029/2020MS002365
- https://arm.gov/research/highlights/1046
- https://www.arm.gov/publications/other/P012312.pdf
- https://doi.org/10.5439/1647300
- https://doi.org/10.5281/zenodo.4086008
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-16):** `TBD -> Yes`, priority 3: an observational, well documented binary task (does deep convection occur in this hour, from the measured and analysed column state) with a paper that defines it, but the features have to be rebuilt from ARM netCDF behind a free sign-in and the analysis closes its moisture budget against the same hour's precipitation that defines the label (leak risk). Found by a data scout as a related observational task while screening `climsim` (not the same target: ClimSim emulates a cloud-resolving model's tendencies).
- Source: ARM constrained variational analysis (VARANAL) continuous large-scale forcing, a DOE ARM value-added product (version 1 Xie et al. 2004, SGP 1999-2011; version 2 Tang et al. 2019, SGP Jan 2004-Aug 2019, doi:10.5439/1647300 RUC and 10.5439/1647174 RAP; MAO from Tang et al. 2016, GoAmazon2014/15). The task was set by Zhang, Lin, Vogelmann et al., "Improving Convection Trigger Functions in Deep Convective Parameterization Schemes Using Machine Learning", JAMES 13(5) e2020MS002365, 2021. Paper Sec. 2: "The data were developed using NWP analyses constrained by the observed surface and top-of-atmosphere measurements using a variational analysis approach"; RUC analyses give the background at SGP, ECMWF analyses at MAO; "Eleven boreal summer seasons (June, July, August) from 1999 to 2009 are used for SGP, and two years of data are used for MAO from 2014 to 2015"; "a time resolution of 1 h for SGP and 3 h for MAO", 25 hPa levels. As used (Table 2): SGP 22,800 hours (1,991 positive, 8.7%; 11 x 92 x 24 = 24,288 possible, so about 1,500 hours missing), MAO 5,840 three-hour steps (935 positive, 16.0%; exactly 2 x 365 x 8). 21 predictors (Table 1): latent and sensible heat flux, surface air temperature and RH, dilute dCAPE, CIN, LCL, and T, q, horizontal advective tendencies of q and of dry static energy, and wind shear averaged over three layers (700-800, 300-700, 200-300 hPa). Label (Sec. 2): "the occurrence of deep convection is determined when the precipitation rate is greater than or equal to 0.5 mm/hour"; precipitation is not among the 21 predictors. The paper's assembled table is not published: its Zenodo deposit (doi:10.5281/zenodo.4086008, CC-BY-4.0) holds only the four CAPE/dCAPE variants per site as bare value columns without timestamps (preview: 22,800 lines per SGP file, 5,840 per MAO file), so the task must be rebuilt from the VARANAL netCDF.
- Use case: a climate or weather modeller decides at each model time step and grid column whether to switch on the deep-convection scheme (the "trigger"); the paper names it ("a trigger to be functional in a large-scale model"); fit approximate, since in use the inputs come from the GCM's own state, not from an observation-constrained analysis. AHDS check (SEL-16, PROV-3): not simulated physics; the state fields are an NWP analysis adjusted to observed surface and top-of-atmosphere budgets, the surface fluxes are measured, and the label is observed precipitation; the same footing as reanalysis-based inputs elsewhere (`geoai_ground_level_no2_estimation_challenge`, `Yes`). Collection: samples over time, hourly (SGP) or three-hourly (MAO), dated by the netCDF time axis; the target exists in the same hour as the features (no delay); two sites recur over thousands of hours; features revised later (version 2 reprocessed 2004-2018 in 2021 to fix a time-shift bug, and a 75 km release followed in 2026); type `Panel Data` (site-hours with a shared calendar; two units).
- Split: leaf `L-ORDER.windows` (Temporal, windows on the time key) because [PAN.when] predicts after the period, [PAN.units] the same sites, [PAN.calendar] a shared UTC calendar, and [ORDER.windows] 11 SGP summers hold three or more season windows; open: whether the use case meets new places rather than later seasons (the paper argues for a "global trigger" and tests on SGP97 and TWP06), which leads to the Place step with only two sites (enough-groups check fails); whether to ship SGP alone or both sites at different resolutions (1 h vs 3 h). The paper's main split is random: "80% of the total samples, randomly drawn, are used for training, and the remaining 20% for testing" (Sec. 4.1), plus a sequential check (Sec. 4.2: first three quarters train, last quarter tested, 2006-06-16 to 2008-08-31 at SGP, 2015-07-02 to 2015-12-31 at MAO). Adjacent hours are near copies, so the random split overstates skill.
- Siblings and duplicates: none (grep over `curation/records/` for varanal, convection, ARM, Southern Great Plains, GoAmazon); `climsim` (`No`, AHDS) is the record this came from. External collections: none found.
- Better data: same source, newer version (PROV-6, a build choice rather than a separate record): VARANAL version 2 at SGP, Jan 2004-Aug 2019, 60 min, RUC then RAP backgrounds (https://www.arm.gov/news/data/post/67922; doi:10.5439/1647300, doi:10.5439/1647174), against version 1's 1999-2011 used by the paper; and a 75 km domain release of 2026 (doi:10.5439/2377036, not read). All months exist, the paper kept June-August. No other public observational dataset of the same label found in a quick look (ARM pages, OSTI, Zenodo).
- Papers and pages: https://doi.org/10.1029/2020MS002365 (accepted manuscript https://www.arm.gov/publications/other/P012312.pdf); https://arm.gov/research/highlights/1046; Xie et al. 2004 (JGR) and Tang et al. 2019 (DOE/SC-ARM-TR-222) for the product; Suhas and Zhang 2014, Song and Zhang 2017 for the 0.5 mm/h threshold.
- Metric: F1, computed "in the Macro-manner" over the two classes (Sec. 3, Eq. 6-7), argued as "a more robust performance metric than either P or R" and the one criterion the triggers are ranked by (MET-5: deliberate); a threshold metric whose threshold the paper does not fix (XGBoost's default), so MET-6 points to the fallback unless the hard on/off decision of a trigger is judged to fix it; inputs none.
- Risks for /add-dataset: (1) leak, LEAK checks: the variational analysis closes each column's moisture and energy budget against the observed surface precipitation of the same hour (Zhang and Lin 1997; ABRFC precipitation among the SGP inputs per TR-222, not read in full), so the horizontal moisture and dry static energy advective tendencies and the dCAPE built from them carry the label's precipitation; the paper's 91% F1 against 79% for dCAPE alone may partly reflect this; same-hour latent heat flux and RH also co-vary with rain. A lagged variant (state at t-1 h predicting convection at t) is the likely fix. (2) Features are derived: layer averages, CIN, LCL and dilute dCAPE (entrainment rate about 1e-3 per m) must be recomputed from profiles, against the Zenodo CAPE values as a check. (3) The two sites differ in resolution and background analysis (RUC vs ECMWF). (4) **How the data is fetched:** ARM Data Discovery (https://adc.arm.gov/discovery/) needs a free ARM user account to download ("A free ARM user account is required", ARM data announcement of 2021-02-16), so a script cannot fetch it without the curator's sign-in: likely `blocked on data` until one exists.
- Priority: gap - (environmental science & climate 10, binary and temporal not thin), use case + (the paper names the GCM trigger decision), source + (ARM product documentation, a JAMES paper), shape + (22,800 + 5,840 rows, 21 features, dated site-hours), risk - (same-hour budget constraint against the label's precipitation; rebuild behind a sign-in).

**Assessment (AI, 2026-12-16):** found by a data scout as a related observational task while screening `climsim` (no better data for ClimSim's own task exists); not screened yet.
