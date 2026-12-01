---
unique_name: lsst_desc_dc1_photometric_redshift
name: LSST DESC DC1 photo-z data challenge (Schmidt et al. 2020)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2610.39332
original_source: Other
year: '2020'
collection_period: Not applicable (generated)
domain: physics & astronomy
problem_type: Regression
source_links:
- https://doi.org/10.1093/mnras/staa2799
- https://portal.nersc.gov/cfs/lsst/PZ/ (LSST DESC photo-z portal; DC1 file not identified)
- https://github.com/biprateep/lazy-tfm (paper code)
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the LSST DESC DC1 photo-z challenge catalogue is simulated: galaxies of the Buzzard-highres-v1.0 mock on an N-body lightcone, with magnitudes computed from assigned SEDs and Gaussian errors from a model; no galaxy was observed.
- Source: Schmidt et al. (LSST DESC), "Evaluation of probabilistic photometric redshift estimation approaches for The Rubin Observatory Legacy Survey of Space and Time (LSST)", MNRAS 499:1587 (2020; arXiv 2001.03621). Section 2: "we employ an existing simulated galaxy catalogue"; Section 2.1: "Our mock catalogue is derived from the Buzzard-highres-v1.0 catalogue", built on a dark-matter-only N-body simulation; Section 2.2: apparent ugrizy magnitudes computed for "each simulated galaxy" and errors from the model of Ivezic et al. (2008), limited to 0 < z <= 2 and i < 25.3 over about 16.8 square degrees ("We refer to this final set of galaxies as DC1"). As used by the TFM paper in `collections`: 43,486 training and 390,990 test galaxies, i magnitude, five colours and errors, true redshift as the target (run's note).
- Use case: photometric redshifts for LSST galaxies with no spectrum; real, but the rows are mock galaxies whose redshift and photometry come from a simulation's model, so the task measures how well a model learns the generator.
- Siblings and duplicates: real-catalogue records of the same task: `happy_teddy_sdss_photo_z` (`TBD -> Yes`), `desi_bgs_photometric_redshift` (`TBD -> 2nd Tier`), `tian2026_lsdr10_ps1_photometric_redshift`; the DC1 file on the NERSC portal was not identified.
- Better data: the real photo-z records above; the TFM paper cites real-data studies (Izbicki and Rodrigues 2026; Valenca et al. 2026) not followed here.
- Papers and pages: Schmidt et al. 2020; arXiv 2610.39332 (TFMs against bespoke photo-z codes on DC1, CDE loss).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 1: "Tabular Foundation Models Dramatically Outperform Bespoke Photometric Redshift Estimators" (https://arxiv.org/abs/2610.39332).
- LSST DESC DC1 photo-z data challenge (Schmidt et al. 2020): regression (conditional density) of true redshift z in [0,2] from i-band magnitude, 5 colours (u-g, g-r, r-i, i-z, z-y) and their errors; 43,486 train / 390,990 test galaxies, ~12 features; access: open (simulation products on the NERSC portal; exact DC1 file unconfirmed); the paper's use: DC1 fixed train/test split; also a selection-biased train set (35,011, HSC PDR2 spectroscopic selection via RAIL) and random subsets 1k-43k; CDE loss, sigma_IQR, bias, outlier fraction. TabPFN-3.5 CDE loss -15.30 vs best bespoke (CMNN) -11.23; TFMs with 1k context match bespoke on full 43k; remarks: Simulated (Buzzard-based mock catalog, no blending or image systematics): synthetic, not real data. Related real photo-z records: happy_teddy_sdss_photo_z (TBD -> Yes), desi_bgs_photometric_redshift (TBD -> 2nd Tier). The paper cites real-data TFM photo-z studies (Izbicki and Rodrigues 2026; Valenca et al. 2026) that a scout could follow for real catalogues.
