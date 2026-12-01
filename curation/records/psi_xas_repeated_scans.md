---
unique_name: psi_xas_repeated_scans
name: XAS denoising data (Aidukas et al., 'Denoising framework for X-ray absorption spectroscopy data', J. Synchrotron Rad. 33, 2026, vl5052)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
- Spectral Data
- Experimental Results
original_source: Other
year: '2026'
collection_period: Unknown
domain: physics & astronomy
problem_type: Other
original_data_state: Other
source_links:
- https://journals.iucr.org/s/issues/2026/03/00/vl5052/index.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): the source's task is denoising X-ray absorption spectra (a few noisy scans to the many-scan average spectrum), a signal-to-signal task with no scalar target, and no data release was found.
- Source: Aidukas, Usmanova, Bejar Haro, Nachtegaal, Clark (Paul Scherrer Institute, SuperXAS beamline; SDSC DataXAS project), "Denoising framework for X-ray absorption spectroscopy data", J. Synchrotron Rad. 33, 658-682 (2026), CC BY 4.0; software XASDenoise (Aidukas, 2025). As described in the curator's note: repeated scans of 261 compounds with hundreds of repeats each (unverified; the article page returns 403 to automated fetch, its PDF too).
- Why out: the abstract presents "a stationarity warping approach that transforms XAS spectra into a domain where they appear stationary", combined with any denoiser (Gaussian processes, a convolutional autoencoder): the output is a spectrum, not a class or a value (SEL-12; SEL-3, no predictive target). A spectrum as an input stays in scope (SEL-15); here it is the output.
- Access: no data availability statement could be read; no Zenodo or GitHub deposit was found (web search for XASDenoise and the authors; the DataXAS project page names no release).
- Siblings and duplicates: none (grep XAS, X-ray absorption). External collections: none.
- Metric: not read (article blocked).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 9: "" ().
- XAS denoising data (Aidukas et al., 'Denoising framework for X-ray absorption spectroscopy data', J. Synchrotron Rad. 33, 2026, vl5052): note group: 'XAS: few scans -> many scans (noise-limited; PSI dataset, 261 compounds with hundreds of repeats each)'; target would be the many-scan average spectrum; spectra, not a table; access: unknown: data release not found (article page returns 403 to automated fetch); the paper's use: listed in the curator's note (no paper use); remarks: Spectrum-to-spectrum denoising (signal output), not a tabular prediction; 261 compounds is from the note, unverified.
