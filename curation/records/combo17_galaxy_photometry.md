---
unique_name: combo17_galaxy_photometry
name: 'COMBO-17 galaxies: 6 R-band/redshift responses vs 23 band magnitudes (Izenman RRR example)'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- Multi-target
- AI-Filled (Verify)
- Expanding Science Catalogue
- 'Samples: Unknown'
collections:
- ScoringBench (multivariate)
domain: physics & astronomy
problem_type: Regression
source_links:
- https://arxiv.org/abs/2306.01521
- https://doi.org/10.1007/978-0-387-78189-1
- https://doi.org/10.1051/0004-6361:20040034
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_rrr_combo17_galaxy_izenman
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`No Good Target / Scientific Discovery`, SEL-3, SEL-5): the responses are COMBO-17 catalogue outputs (R-band photometry, two photometric-redshift estimates and the template fit's chi2) of a fit on the same catalogue's band fluxes, and the absolute-magnitude features are computed with that redshift; a reduced-rank-regression textbook example (Izenman 2008).
- Evidence: rrr `COMBO17.Rd` (https://github.com/cran/rrr/blob/master/man/COMBO17.Rd) and Pintado et al. (arXiv 2306.01521, Sec. 5.2): "the responses are the total R-band magnitude, the aperture difference of the R-band, the central surface brightness in the R-band, two redshift estimates, and the reduced chi-squared value of the best-fitting template galaxy spectrum"; Wolf et al. 2004, A&A 421:913 (https://doi.org/10.1051/0004-6361:20040034) list "photometric redshifts" and "restframe luminosities" as catalogue products.
- A real photo-z task needs spectroscopic redshifts as the target: `happy_teddy_sdss_photo_z` (`TBD -> Yes`) and `desi_bgs_photometric_redshift` (2nd Tier) hold it.
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_rrr_combo17_galaxy_izenman`, family `tabular`, source `cran:rrr/data/COMBO17.rda`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 3438 rows, 23 features, 6 targets (Rmag, ApDRmag, mumax, Mcz, MCzml, chi2red); licence: GPL-3 (CRAN package rrr); COMBO-17 catalogue public (Wolf et al. 2004).
