---
unique_name: kepler_koi_disposition
name: 'Kepler Objects of Interest (cumulative KOI table): planet candidate vetting'
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- AI-Filled (Verify)
original_source: GOV Website
domain: physics & astronomy
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://exoplanetarchive.ipac.caltech.edu/
- https://exoplanetarchive.ipac.caltech.edu/docs/API_kepcandidate_columns.html
- https://doi.org/10.3847/1538-4365/aab4f9
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: NASA's cumulative Kepler Objects of Interest table (9,564 KOIs, about 150 columns of transit fits, stellar parameters and centroid diagnostics) with the archive's disposition, a planet-vetting task in the empty physics and astronomy domain; the vetting outputs and `kepler_name` give the label away and must go, and it overlaps the Kepler TCE record of this run.
- Source: NASA Exoplanet Archive (IPAC/Caltech), the `cumulative` KOI table, columns documented at https://exoplanetarchive.ipac.caltech.edu/docs/API_kepcandidate_columns.html; catalog paper Thompson et al., "Planetary Candidates Observed by Kepler. VIII. A Fully Automated Catalog with Measured Completeness and Reliability Based on Data Release 25", ApJS 235, 38 (2018, https://doi.org/10.3847/1538-4365/aab4f9), abstract: "This catalog was created using a tool called the Robovetter which automatically vets the DR25 Threshold Crossing Events". As published (TAP query, 2026-10-31): 9,564 KOIs, 153 default columns; `koi_disposition` ("Exoplanet Archive Disposition") against `koi_pdisposition` ("Disposition Using Kepler Data"): CONFIRMED 2,748 (2,739 of them CANDIDATE by Kepler data), FALSE POSITIVE 4,839 (4,838 FALSE POSITIVE by Kepler data), CANDIDATE 1,977 (unresolved).
- Use case: a vetting team decides which transit signals are planet candidates worth scarce follow-up time; on this table the Robovetter and TCERT made that call, and confirmation came from follow-up. Fit approximate: Kepler's vetting is finished, so the table stands in for vetting a new mission's signals, and CONFIRMED depends on which candidates got follow-up. Target to choose: `koi_pdisposition` (candidate against false positive, all 9,564 labelled, the vetting decision itself) or `koi_disposition` confirmed against false positive (7,587 labelled). Regime grouped by star (`kepid`; multi-planet systems), or temporal by delivery (`koi_delivname`, `koi_vet_date`); to settle.
- Siblings and duplicates: `kepler_dr24_tce_vetting` (`TBD -> Yes`, priority 4; Kepler Q1-Q17 DR24 TCEs with Autovetter labels): a KOI is a TCE that passed vetting, so the units overlap; same mission and vetting task family with other units, another data release and other labels (PROV-7, not a duplicate), and the curator may keep one Kepler task; `tess_toi_disposition` (`TBD -> Yes`, priority 3; TESS, another mission); `first_principles_kepler` (`No`, AHDS; unrelated). External collections: a Kaggle re-upload of this table (nasa/kepler-exoplanet-search-results, 9,564 rows; from memory, not checked in this pass); the awesomedata/apd-core list entry (https://github.com/awesomedata/apd-core/tree/master/core//Physics/NASA-Exoplanet-Archive.yml) moved here from the source links (PROV-12).
- Better data: from the curator's Zotero collection (item 148, awesome-public-datasets); no further search this round.
- Papers and pages: Thompson et al. 2018 (Robovetter completeness and reliability on simulated data); the archive's column documentation and https://exoplanetarchive.ipac.caltech.edu/docs/PurposeOfKOITable.html.
- Metric: none found for a model on this table (Thompson et al. report the Robovetter's completeness and reliability, threshold rates of their own pipeline, not a criterion for this task; the archive pages state none), so the fallback `roc_auc` (MET-1, MET-6, MET-8). Inputs: none.
- Risks for /add-dataset: drop the vetting outputs `koi_score`, `koi_fpflag_nt`, `koi_fpflag_ss`, `koi_fpflag_co`, `koi_fpflag_ec`, `koi_comment` (Robovetter flags as text), `koi_disp_prov`, `koi_vet_stat`, `koi_pdisposition` when the archive disposition is the target, and `kepler_name`, which only confirmed planets carry (LEAK-10); the Robovetter is a published decision tree on metrics, few of them in this table, but the centroid offsets (`koi_dicco_*`, `koi_dikco_*`, `koi_fwm_*`) and SNR feed it, so check that the label is no rule of the shipped columns (SEL-5, TP-4); the transit fit values are measurements of a light curve (SEL-15), while a CNN on the light curves is the later tool (SEL-12, as for the sibling); confirmation favours bright stars that got follow-up (`Selection Bias` to weigh).
- Priority: gap + (physics and astronomy has 0 accepted), use case 0 (no source defines the task on this table; fit approximate), source + (archive column documentation and the DR25 catalog paper), shape + (9,564 KOIs, about 150 columns, star groups), risk - (label-giving columns to drop; overlap with `kepler_dr24_tce_vetting`).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the curator's Zotero collection, item 148: "awesomedata/awesome-public-datasets".
- as published: 9,564 KOIs x 153 columns (TAP query today): 2,748 CONFIRMED, 4,839 FALSE POSITIVE, 1,977 CANDIDATE; transit fit parameters (period, depth, duration, impact, SNR) and stellar parameters; target: koi_disposition (confirmed planet vs false positive; candidates unlabelled); access: open.
- Why: A real, documented astronomy classification with a public table and a published catalog paper; a domain the benchmark lacks.
- Adds: Astronomy. Caveats: drop the vetting outputs koi_score, koi_fpflag_* and koi_pdisposition (leaks); the features are pipeline fits to light curves (SEL-13/14 question); the TESS TOI table (7,651 TOIs, about 2,800 with a final disposition) is a newer, smaller-labelled sibling.

**Assessment (AI, 2026-12-12):** how this record's task differs from `kepler_dr24_tce_vetting` (PROV-7), now that that dataset is binary as well (planet candidate against false positive, forward windows on the KOI number): its unit is a TCE of the one DR24 pipeline run with that run's Data Validation statistics and the star's pre-mission KIC values, and its label is TCERT's human disposition of the Q1-Q12 and Q1-Q16 KOIs (the Autovetter's training set, with every label a rule set or may have set dropped); here the unit is a KOI of the cumulative table with the KOI table's own columns (mostly DR25) and the archive's disposition, for most KOIs the automated DR25 Robovetter's or a follow-up confirmation. The objects overlap: 4,512 of that dataset's 4,527 TCEs match a KOI of the cumulative table, so a build of this record decides the overlap first.

**Assessment (AI, 2026-12-14):** label sources counted on the archive's `cumulative` table (TAP query 2026-12-14): every one of the 9,564 dispositions comes from the DR25 supplemental KOI table (`koi_disp_prov`); `koi_pdisposition` (Kepler data only) is FALSE POSITIVE for 4,847, and 4,753 of them carry a Robovetter false-positive flag, against 12 of the 4,716 candidates; the archive's FALSE POSITIVE (4,839) is that call in all but one row. The question raised by the retirement of `kepler_dr24_tce_vetting` is issue 1 of the review.

CC (2026-12-14, Andrej): retired with `No Good Target / Scientific Discovery` (review issue 1, B: "Retire: No Good Target / Scientific Discovery."; verdict don't ship): the archive's false positives are the DR25 Robovetter's call (4,753 of the 4,847 Kepler-data false positives carry its flags), the same kind of rule-made label its sibling `kepler_dr24_tce_vetting` was retired for on the same day.

## Review

**Outcome:** not added; screened `TBD -> Yes`, priority 3. The sibling `kepler_dr24_tce_vetting` was retired on 2026-12-14 because most of its labels were rule-made; this table's labels come from the DR25 Robovetter, so the same question comes first.

**Main points:** Keep the record, or retire it as its sibling was (issue 1)? Retired 2026-12-14 (B).

**Issues for Andrej:**

1. **Keep the record, or retire it because its false-positive labels are the Robovetter's output?**

   * **Problem:**
     - All 9,564 dispositions come from the DR25 supplemental KOI table; the Kepler-data disposition is FALSE POSITIVE for 4,847 KOIs, and 4,753 of them (98.1%) carry one of the Robovetter's four false-positive flags, against 12 of the 4,716 candidates.
     - The archive's FALSE POSITIVE class (4,839) is that call in all but one row, so under either target the negative class is the output of an automated rule set, the Robovetter (Thompson et al. 2018: "a tool called the Robovetter which automatically vets the DR25 Threshold Crossing Events").
     - The CONFIRMED class (2,748) comes from follow-up, much of it by statistical validation on the same light curves (Rowe et al. 2014, Morton et al. 2016; from memory, not checked); 1,977 candidates stay unresolved.
   * **Background:**
     - `kepler_dr24_tce_vetting` was retired on 2026-12-14 with `No Good Target / Scientific Discovery`: 68% of its labels were set by rules on the inputs it shipped, cannot be told apart from rule-set ones, or are backed by no KOI, and each review round found another layer (its issue 17).
     - The Robovetter is a published decision tree on vetting metrics (LPP, MS statistics, centroid tests, ghost diagnostic and others); which of them the cumulative table carries (the centroid offsets `koi_dicco_*`, `koi_dikco_*`, `koi_fwm_*`, `koi_model_snr`) is not checked, so how far the shipped columns reproduce the rule is open.
     - The table overlaps the retired sibling: 4,512 of its 4,527 TCEs match a KOI here.
   * **Effect on the task:** under A a build has to test first whether the table's columns reproduce the Robovetter's call (a shallow tree on the vetting metrics against the methods), then decide the target (`koi_pdisposition` or confirmed against false positive); under B there is no Kepler task in the benchmark.
   * **Experiments:**

     | Count (cumulative table, 2026-12-14) | Rows |
     |---|---|
     | KOIs | 9,564 |
     | disposition provenance DR25 supplemental table | 9,564 |
     | Kepler-data FALSE POSITIVE / with a Robovetter flag | 4,847 / 4,753 |
     | Kepler-data CANDIDATE / with a Robovetter flag | 4,716 / 12 |
     | archive FALSE POSITIVE / of them Kepler-data FALSE POSITIVE | 4,839 / 4,838 |
     | archive CONFIRMED / CANDIDATE | 2,748 / 1,977 |

   * **Consistency:** the label rule[^q1-sel5] sends a task whose labels a rule set in full to its branches; a table without a genuine predictive target is out[^q1-sel3]. Its sibling was retired on these grounds; the same mission, vetting task and kind of label.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep as screened (implemented) | the record stays `TBD -> Yes`; a build tests first whether the table's columns reproduce the Robovetter's call | the DR25 Robovetter is documented, so the rule-made share can be measured before deciding | the negative class is a rule's output whatever the test shows; likely the sibling's rounds again |
     | B | Retire: `No Good Target / Scientific Discovery` | the record gets `No` with the marker and a CC line | the same ground as the sibling: the label is the vetting pipeline's output, not an observed outcome | loses the last Kepler candidate; the confirmed class does come from follow-up |

   * **Recommendation:** B: the false-positive class is the Robovetter's call in 98% of the rows, the same kind of label the sibling was retired for. **Decision:** A or B?

   **Notes for the AI:** on B, set the record to `No` with `No Good Target / Scientific Discovery` and a CC line, release the claim (no folder exists). On A, leave the record `TBD -> Yes`; the build of `/add-dataset` tests the Robovetter metrics in the table first (a depth-3 tree on them against the methods) and decides the overlap with the retired sibling's TCEs.

   [^q1-sel5]: **SEL-5** (Must): "A label a rule assigns from columns we ship" is no target of its own; where a rule set only part of the labels and those rows can be found one by one, those rows go.
   [^q1-sel3]: **SEL-3** (Must): "A table without a genuine predictive target, such as a scientific-discovery or survey table, is out. Marker: `No Good Target / Scientific Discovery`."

   **Andrej (2026-12-14, change):** Option B: Retire: No Good Target / Scientific Discovery.

   **Resolved (2026-12-14, Andrej):** B, retired with `No Good Target / Scientific Discovery`; the record is `No`, its priority cleared and its claim released; no folder existed.
