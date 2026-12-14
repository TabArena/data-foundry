---
unique_name: alerce_ztf_light_curve_classes
name: 'ALeRCE Light Curve Classifier: labeled set, features and classifications (ZTF)'
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 4
decision_markers:
- Selection Bias
tags:
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- Non-IID (Grouped)
original_source: Other
year: '2020'
collection_period: 2017-2020
domain: physics & astronomy
required_split:
- Grouped (NON-IID)
problem_type: Multiclass Classification
source_links:
- https://doi.org/10.3847/1538-3881/abd5c1
- https://doi.org/10.5281/zenodo.4279623
- https://arxiv.org/abs/2008.03311
- https://arxiv.org/abs/2503.19698
v2_path: datasets/_dev/tabarena-v0pt2/alerce_ztf_light_curve_classes/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: the labelled set and features of the ALeRCE light-curve classifier (ZTF alert stream, 15 classes, about 123,000 labelled sources, 152 features), a production multiclass task whose own model is a balanced random forest on these features; physics & astronomy has no accepted dataset.
- Source: Sánchez-Sáez et al., "Alert Classification for the ALeRCE Broker System: The Light Curve Classifier", The Astronomical Journal 161, 141 (2021; arXiv 2008.03311, August 2020); data on Zenodo 4279623, "The ALeRCE Light Curve Classifier: labeled set, features, and classifications" (2020-11-18, CC BY 4.0), one 1.12 GB tar.gz with three CSVs: the labelled set ("the labeled set described in Section 2.2 of the paper"), features_for_lc_classifier_20200609.csv ("the features computed for the unlabeled ZTF set (up to 2020/06/09)") and the classifier's outputs. Counts from the scout (paper Table 1, not re-read): 123,496 labelled sources (transient 1,718, stochastic 34,713, periodic 87,065) and 152 features (variability features of the ZTF g and r light curves, AllWISE and ZTF colours, galactic coordinates, alert metadata). Labels come from cross-matched catalogs (abstract: Catalina Surveys, Gaia DR2 variable stars, the Million Quasars catalog, among others).
- Use case: the ALeRCE broker classifies every ZTF source with at least six detections and updates the classes daily ("providing updated classifications for sources with new alerts every day", abstract), in preparation for the Rubin Observatory; astronomers then pick follow-up targets from the classes (the scout's reading); fit direct for the broker's classification; regime IID over sources (independent objects, catalog labels), a split by first detection to be checked.
- Siblings and duplicates: `first_principles_leavitt`, `first_principles_supernovae_zg` and `first_principles_supernovae_zr` (all `No`, `AHDS`) use ZTF light curves in other, non-tabular framings; `htru2_2` (TBD -> Yes) is the closest precedent for features extracted from a signal; `sdss_17` (Yes, `Selection Bias`) classifies objects from photometry; the run's other astronomy candidates (`desi_dr1_star_galaxy_quasar`, `sdss_mpajhu_bpt_class`, `happy_teddy_sdss_photo_z`) are other surveys and tasks (PROV-7). No other ALeRCE record (grep: alerce, zwicky). External collections: none found.
- Better data: found by the gap scout for physics & astronomy, next to `first_principles_leavitt` and the two supernovae records; no further search this round. The scout notes a 2025 expansion (arXiv 2503.19698: 219,792 labelled sources, a TDE class) without a confirmed data release.
- Papers and pages: the paper and the Zenodo record above; the ALeRCE Explorer.
- Metric: the paper reports macro-averaged precision and recall at both levels ("macro-averaged precision and recall scores of 0.57 and 0.76" at the bottom level, abstract), threshold metrics side by side with no fixed decision (MET-5, MET-6), so the fallback `log_loss`; inputs none.
- Risks for /add-dataset: the Zenodo features file is described as covering the unlabelled set, so check first that the labelled sources' features ship (otherwise the ALeRCE API); the features are vectorized light curves, so the `Time-series (Classification)` question is judged on the data (SEL-12; the field's own tool is the random forest on these features); catalog labels favour bright, already known sources, so the class mix is not the alert stream's (`Selection Bias`, as on `sdss_17`); missing features coded -999 (from the scout); the classes are hierarchical: ship the 15 classes, the top level being another framing.
- Priority: gap + (physics & astronomy: 0 accepted; multiclass thin), use case +, source +, shape + (about 123,000 sources, 152 features), risk - (the labelled set's features unconfirmed; vectorized series).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through a related task next to `first_principles_leavitt`, `first_principles_supernovae_zg`, `first_principles_supernovae_zr`; the gap scout for physics and astronomy.
- as published: ZTF sources with at least 6 detections in g or r: labeled set of 123,496 sources in 15 classes (transient 1,718; stochastic 34,713; periodic 87,065; paper Table 1), 152 features (124 detection and ...; target: Class among 15 (SNIa, SNIbc, SNII, SLSN, QSO, AGN, Blazar, YSO, CV/Nova, LPV, E, DSCT, RRL, CEP, Periodic-Other), labels cross-matched from independent ...; access: open.
- Why: The production classifier is a balanced random forest on exactly these features, so tabular models are the field's tool; labels come from catalogs independent of the features; large and openly licensed | The supernovae records are one ZTF light curve each (flux vs days after peak, about 240 points, a curve fit, not a ...
- Adds: A large hierarchical multiclass task (15 classes, heavy imbalance). Risks: vectorized light curves (Time-series (Classification) marker, SEL-12 judged per dataset; HTRU2 precedent); the Zenodo text says the features file covers the 'unlabeled ZTF set', so whether the labelled sources' features ship must be checked ...

**Assessment (AI, 2026-11-27):** collection facts set by /add-dataset from the Zenodo files: `Survey` (the ZTF survey's own sources, labelled by cross-match; a survey's data, as `sdss_17`); `Samples: Over Time` and `Time: Dated` (the ZTF object id encodes the year of the first alert: 12,234 ids of ZTF17, 79,917 of ZTF18, 25,529 of ZTF19, 5,816 of ZTF20; light curves up to 2020-06-09); `Entities: Recur` (6,034 pairs of labelled ids within 1.5 arcseconds, one star in two overlapping fields, 11,686 ids, 99.95% with the same class); collection period 2017-2020 from the ids. The split is grouped by the star (`L-FILL.unit`), so `required_split` is `Grouped (NON-IID)`; Random (IID) was screening's guess. The features file holds all 123,496 labelled ids (the screening risk is resolved), and missing features are empty cells, not -999 (only the non-detection placeholders and 3 `sgscore1` values are -999).

**Assessment (AI, 2026-11-29):** review panel (full): ship after changes; disputed: USE-1 and USE-8 (the follow-up use case and the fit reason, a Must gap or wording; the same remedy, made), SPLIT-23 (same-star averaging over test rows rebuilt from the coordinates: a note, a declared context or coarser coordinates; settled as a note), TP-8 (the rarest classes' share of the loss; measured by the mediator, holds); for the curator: issues 1-4. Priority 4: gap +, use case +, source +, shape +, risk - (physics and astronomy and multiclass are thin; the broker's deployed classifier on these features; the open issues are a scope departure from htru2 and a measured selection of catalogued sources, not the rows or the split).

CC (2026-11-30, Andrej): `Selection Bias` marker added (review issue 2, B: "Add the marker."), as on kepler_dr24_tce_vetting: the labelled rows are the ZTF sources an external catalogue lists, the use case classifies the sources no catalogue lists, and the two differ strongly (a classifier separates labelled from unlabelled sources at ROC AUC 0.946, 0.917 without position; median |b| 30 against 7 degrees; median g detections 25 against 13; test rows re-weighted to the stream's predicted class mix score log loss 1.125 against 0.209). The 152 features and `dataset.py` stay.

CC (2026-11-30, Andrej): the declared metric (log_loss) is checked, kept over the paper's tuning criterion (balanced accuracy) (review issue 3, A): "As far as I understand the paper reports multiple metrics and there is no particular reason to use hard metrics, so we go with log loss".

CC (2026-11-30, Andrej): `gal_l` and `gal_b` stay as features, as in the source and the deployed broker (review issue 4, A); the `Selection Bias` marker names the catalogues' sky footprint that carries a small part of their gain (|b| alone gives 0.0093 of their 0.011 log-loss gain).

**Assessment (AI, 2026-11-30):** issues 2-4 applied as marked (`Selection Bias` added; `log_loss` and the galactic coordinates kept; `dataset.py` unchanged). For issue 1 (open), the raw light curves were downloaded from the ALeRCE API for a class-stratified sample of 15,462 labelled objects (all ids of a class up to 1,500; detections up to 2020-06-09) and models compared on the same 3 star-grouped folds x 2 seeds: LightGBM on the 152 features log loss 0.509 and balanced accuracy 0.742; a bidirectional GRU on the light curve 0.795 / 0.625; a 1D-CNN 0.907 / 0.570; either network with the 152 features added 0.618-0.629 / 0.669-0.675. The sequence models do better only on the rarest supernova classes (SNIbc, SLSN).

CC (2026-12-01, Andrej): kept in scope, a stated departure from htru2 (review issue 1, A: "Reply (A): Keep in scope"), on the measured fact that LightGBM on the 152 features beats sequence models on the raw light curves (log loss 0.509 against 0.795 for a GRU and 0.907 for a 1D-CNN on a class-stratified sample of 15,462 objects, 3 star-grouped folds x 2 seeds); the result is now in the scope note of `curation_comments`.

**Assessment (AI, 2026-12-01):** issue 1 applied: the scope note in `curation_comments` gives the sequence-model test; `dataset check` 0 errors, 0 warnings (123,496 rows, 152 features, 9 splits of 3 repeats x 3 folds grouped by star). Issue 5 (open) measured on the 9 shipped splits with LightGBM (hessian floor 1): same-star pooling from the coordinates gains 0.0063 log loss (0.0054-0.0072) over 0.2116; one row per star (the id with most detections; 117,590 rows) or one test row per star leaves no gain (0.0000) with the honest score unchanged on the same rows (0.2085 and 0.2082); coarsening `gal_l`, `gal_b` to 0.1 or 1 degree leaves the twin the nearest test row for 77% and 69% of the ids that have one; no other feature pairs the ids (the nearest test row on the other 150 features is the twin for 1.2%).

**Assessment (AI, 2026-12-01):** issue 5 (open), second round, from the broker's use case. Of the 5,780 stars with two or more labelled ZTF ids, 47% had both ids first alerted in the same year (the year coded in the id) and 53% in different years; every id has at least six detections by the 9 June 2020 cut at which all features are read, so both light curves exist when the broker classifies. In the broker's unlabelled stream (744,875 ids) 9.0% of the ids sit in a same-star pair within 1.5 arcseconds (35,254 pairs), against 9.5% in the labelled set; 2,050 stream ids (0.28%) lie next to a labelled id, the only case where the deployed classifier has trained on the star. The shipped grouped split puts no star on both sides; a random split of ids would put 6.4% of test ids next to their twin in training, and those score 0.253 against 0.272 under the grouped split (LightGBM, hessian floor 1, 3 repeats x 3 folds; overall 0.2099 against 0.2116; ids without a twin 0.204 under both).

**Assessment (AI, 2026-12-01):** issue 5 (open), ways the task definition could carry same-star pooling, measured on the 9 shipped splits (LightGBM, hessian floor 1). As shipped: 0.2116, pooling a star's test ids 0.2053 (gain 0.0062; on the 11,686 multi-id rows 0.278 to 0.212). Star-level features built at the 9 June 2020 cut (the number of the star's ids, 13,626 rows with a sibling once the 2,050 unlabelled stream twins are counted; the 152 features of the sibling with most detections) change the honest score by 0.0003 to 0.0005 (within noise) and leave the pooling gain at 0.0062. One row per star (measured before) scores 0.2085 with no gain left.

CC (2026-12-09, Andrej): issue 5, B ("Reply (B): Declare the star as group context"): a star's ZTF ids are declared group context (`context="all_rows"` on the `sky_object` grouping), so pooling a star's test ids is allowed; the `Potential leak, kept on purpose:` line that forbade it is replaced by a note with the 0.0062 pooling gain and the stream's same-star pairs (9.0%).

**Assessment (AI, 2026-12-09):** issue 5, B applied: `dataset.py` sets `context="all_rows"` (prediction unit stays the row, labels per id), the grouping definition and `known` say a star's other ids are held at the 9 June 2020 cut, and `splits_comment` gives the pooling gain (0.0062, 0.0054-0.0072 over the 9 splits; 0.278 to 0.212 on the 11,686 multi-id rows; star-level features 0.0003) and the stream figures (9.0% of the 744,875 stream ids in a same-star pair against 9.5% labelled; 0.28% next to a labelled id). `dataset check`: 0 errors, 0 warnings, 1 info (`groups_not_clustered`); 123,496 rows, 152 features, 3 x 3 grouped folds, unchanged.

CC (2026-12-09, Andrej): the declared split (grouped on `sky_object`, the ZTF ids of one star within 1.5 arcseconds, 3 folds x 3 repeats; a star's ids declared group context, `all_rows`) is checked, as implemented.

CC (2026-12-09, Andrej): verdict ship; every review issue is resolved, the definition stays as built (15 catalogue classes of `classALeRCE` scored by log loss, 123,496 ZTF ids, 152 features, 3 folds x 3 repeats grouped by star).

CC (2026-12-12, Andrej): issue 6, B ("Reply (B): context=\"none\", a protocol line"): a star's ZTF ids are no longer group context (`context="none"` on `sky_object`), as on kepler_dr24_tce_vetting, since the broker scores each id alone; the definition carries a protocol line (no model step reads a star's other test ids, no transductive learning) and the 0.0062 pooling gain as a fact, with no `Potential leak, kept on purpose:` line, since a read across test rows is no leak.

**Assessment (AI, 2026-12-12):** issue 6, B applied: `dataset.py` sets `context="none"` (prediction unit the row, labels per id), the grouping definition says one prediction reads one id as the broker does, `known` no longer lists a star's other ids, and `splits_comment` and `curation_comments` state the protocol line with the measured worth of the read (0.0062 log loss, 0.0054-0.0072 over the 9 splits; 0.278 to 0.212 on the 11,686 multi-id rows; star-level features 0.0003; stream same-star pairs 9.0% against 9.5% labelled, 0.28% next to a labelled id). `dataset check`: 0 errors, 0 warnings, 1 info (`groups_not_clustered`); 123,496 rows, 152 features, 15 classes, 9 splits (3 repeats x 3 folds grouped by star), unchanged; the honest per-id score is untouched by the context (0.2116).

## Review

**Outcome:** added. The labelled set of the ALeRCE light-curve classifier (Sanchez-Saez et al. 2021, Zenodo 4279623,
CC BY 4.0): 123,496 ZTF sources with at least six detections, 15 catalogue classes, the paper's 152 features, grouped
by star (the ZTF ids of one star in overlapping fields), scored by the fallback log loss. The full review panel
recommends shipping after changes; the changes that needed no decision are made (in `dataset.py`: `use_case` now
sample building, `fit_reason` led by light-curve length, the scope note with the search for light-curve models, the
metric reason rewritten, notes on same-star averaging and the young-stellar-object clusters in `splits_comment`, the
forward branch in `time_basis`, `sgscore1 == 0.5` set to missing, four text fixes, and the `groups_labels_constant`
warning accepted with the split: 3 of 5,780 multi-id groups carry two classes from separate cross-matches). Decided
2026-11-30: the `Selection Bias` marker is added (2), `log_loss` stays (3), `gal_l` and `gal_b` stay (4). Decided
2026-12-01: kept in scope (1, A), on the measured fact that LightGBM on the features beats a GRU and a 1D-CNN on the
raw light curves, now in the scope note. Decided 2026-12-09: a star's ids are declared group context (`all_rows`), so
pooling a star's test ids is allowed (5, B).

Validity:
* SEL-1 and SEL-2 hold: the source's own task and release; SEL-12 holds on its "competitive" clause: LightGBM on the
  features beats the sequence models tested, as on kepler_dr24_tce_vetting and swan_sf_solar_flare (issue 1).
* USE-1 and USE-8 hold after the text fixes: sample building from the class probabilities, fit `approximate`, led by
  the shorter light curves of the sources the broker classifies.
* LEAK-4 and LEAK-37 hold: no feature is a labelling field; the catalogue name and id are dropped; the best single
  feature (`W1-W2`, an infrared colour) reaches macro ROC AUC 0.856. LEAK-16 holds: 0 copies across the 9 splits.
* SPLIT-23, SPLIT-24 and SPLIT-36 hold: one prediction per ZTF id as in the source, `L-FILL.unit`, grouped by star;
  the source's random split of ids was tested first and scores about 0.002 lower, from the twins (0.2099 against
  0.2116 grouped).

Value: TP-3 holds, tuned methods spread; TP-8 holds, the two rarest classes carry 1.3-2.0% of the log loss per split
(mediator, 9 shipped splits; log loss, lower is better):

| Model | log loss, mean | range over 9 splits | SLSN + SNIbc share of the loss |
|---|---|---|---|
| LightGBM, early stopping, subsampling | 0.193 | 0.188-0.202 | 1.3-2.0% |
| LightGBM, hessian floor 1 | 0.211 | 0.203-0.219 | about 2.0% |
| random forest, 500 trees | 0.274 | 0.267-0.283 | about 1.1% |
| class shares | 1.730 | | |

Quality: CLEAN-10 applied to `sgscore1` (7,378 rows at 0.5, ZTF's code for a source missing from the Pan-STARRS1
point-source catalogue). Default LightGBM diverges on this task (log loss 3.0); a hessian floor fixes it (noted).

Better data: the 2025 expansion of the classifier (arXiv 2503.19698) describes about 220,000 labelled ZTF sources
with a TDE class and the same taxonomy; the panel read the paper but did not check whether its labelled set is
released, so it is a lead for the data scout, not an issue.

Weighed: source +, size +, gap + (no physics and astronomy task accepted), deployed tabular use +, selection -
(issue 2).

**Main points:** Settled: kept in scope (1, A), `Selection Bias` added (2), `log_loss` (3), `gal_l` and `gal_b` kept
(4); a star's ids were declared group context on 2026-12-09 (5, B) and set back to `context="none"` on 2026-12-12
(6, B): one prediction reads one id, as the broker does, with a protocol line (no model step reads a star's other
test ids) and the 0.0062 pooling gain stated as a fact, not as a leak. Signed off 2026-12-09: the declared split
(grouped by star, 3 folds x 3 repeats); verdict ship. Nothing is open.

**Issues for Andrej:**

1. **Keep vectorised light curves in scope here, when htru2 went `No`?**

   * **Problem:**
     - The 152 features are a vectorised light curve, and htru2 (summary statistics of a pulsar signal) went `No` as
       the wrong modality without a measurement[^sel12].
     - This record keeps the task on "tabular models are competitive", but no light-curve (sequence) model has been
       tested or published on this labelled set.
   * **Background:** The field's production classifier for this use is a balanced random forest on these features,
     still in the 2025 expansion (about 220,000 sources). The only published comparison by the same team (ATAT,
     Cabrera-Vives et al. 2024, A&A 689, A289) is on the simulated ELAsTiCC set, not ZTF, and gives the transformer
     tabular features as input too. The paper's gradient boosting beat the random forest (0.71 against 0.61 macro F1,
     each on one split; 0.59 is the forest's 20-split mean). The search and the corrected numbers are in
     `curation_comments`.
   * **Effect on the task:** if a sequence model were clearly better on ZTF classes, the benchmark would rank tabular
     methods on a task nobody does in tabular form; the evidence found says the two are close.
   * **Experiments:** published results, macro F1 (higher is better), searched 2026-11-29.

     | Model | Data | macro F1 |
     |---|---|---|
     | ATAT, transformer on light curves plus features | simulated ELAsTiCC, 20 classes | 82.9 ± 0.4 |
     | ALeRCE balanced hierarchical random forest, 429 features | simulated ELAsTiCC, 20 classes | 79.4 ± 0.1 |
     | gradient boosting, the paper's 152 features | this labelled set, one 80/20 split | 0.71 |
     | balanced random forest (deployed), the paper's 152 features | this labelled set, one 80/20 split | 0.61 |

   * **Consistency:** kepler_dr24_tce_vetting (same batch) was kept on a published light-curve CNN against
     LightGBM on its own task; htru2 went `No` without a measurement, and htru2_2 waits with "keep if compared against
     time-series approaches".
   * **Panel:** all agents keep the task in scope; the critic called the missing sequence comparison a gap to fix in
     this round, which the scope note now does.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep in scope (implemented) | the dataset as now; the scope note names the deployed classifier and the near-tie on simulated data | the field's production answer for this use is tabular, five years on | no sequence model tested on this set; a departure from htru2 |
     | B | Out of scope, as htru2 | `No`, `Wrong Domain / Source Modality` | follows htru2 | drops the field's deployed tabular task; no measurement says a sequence model is clearly better |
     | C | Hold for one decision with htru2_2 and kepler | the dataset waits for a cross-dataset decision on vectorised astronomical signals | one answer for three datasets | holds this dataset; only worth it if htru2_2 is due now |

   * **Recommendation:** A: the fact that sets it apart from htru2 is the deployed feature classifier plus a published
     near-tie, recorded in the definition; C only if htru2_2 is due for its own decision now. **Decision:** A, B or C?

   **Notes for the AI:** A leaves `dataset.py` as it is; add a CC line. On B, set the record to `No` with the marker
   `Wrong Domain / Source Modality` and retire the folder. On C, draft the cross-dataset item for the working copy's
   `REVIEW.md` (htru2_2, kepler_dr24_tce_vetting, alerce_ztf_light_curve_classes) for the main session.

   [^sel12]: **SEL-12** (Must): "Data from a non-tabular modality (image, text, audio) is out where modality-specific
     models are clearly better, judged per dataset. Vectorized image, text, audio or time-series data is fine where
     tabular models are competitive." principles.md, "Consistent judgement": like cases alike, an exception names its
     fact.

   **Andrej (2026-11-30, discuss):** Test a sequence model first, then decide

   **Answer (AI, 2026-11-30):**
   * Asked: does a model on the raw light curves beat the tabular model on the 152 features?
   * The light curves are obtainable: the ALeRCE API serves each ZTF id's alert detections (time, band, difference
     and corrected magnitude, error, sign); the paper's Zenodo record holds none. Downloaded for a class-stratified
     sample, every id of a class up to 1,500 per class: 15,462 objects (all 24 SLSN, 94 SNIbc, 328 SNII and 1,272
     SNIa; 1,500 of each large class), all found, cut at 9 June 2020 as the features file (median 55 detections, at
     most 256 kept per object, evenly spaced).
   * Run: on these objects, the same folds for every model, 3 folds grouped by star (`sky_object`) x 2 seeds:
     LightGBM (hessian floor 1) on the 152 features; a two-layer bidirectional GRU and a dilated 1D-CNN on the
     per-detection sequence (time since first detection, gap, band, magnitude minus the object's median, error,
     sign); each network also with the 152 features joined before its head. The networks stop early on a held-out
     tenth of the training stars. Log loss lower is better, balanced accuracy higher; mean of the 2 seeds:

     | Model | Log loss | Balanced accuracy | Log loss, at most 13 detections (1,341 objects) |
     |---|---|---|---|
     | LightGBM, 152 features | 0.509 | 0.742 | 0.777 |
     | GRU, light curve | 0.795 | 0.625 | 1.121 |
     | 1D-CNN, light curve | 0.907 | 0.570 | 1.184 |
     | GRU, light curve + 152 features | 0.618 | 0.675 | 0.788 |
     | 1D-CNN, light curve + 152 features | 0.629 | 0.669 | 0.810 |
     | class shares | 2.530 | 0.067 | |

     LightGBM wins on both seeds and both metrics; the sequence alone is 0.29-0.40 worse in log loss, and with the
     features added the networks still trail LightGBM alone. The sequence models do better only on the rarest
     transients (mean negative log probability of the true class against LightGBM: SNIbc 2.8 against 4.0 and SLSN 3.6
     against 3.8 with the GRU; SNII 0.90 against 1.23 with the GRU and the features), classes of 24 to 328 objects.
   * What the sample covers: a class-balanced draw (so the log loss is not the full task's 0.21), detections only
     (no non-detections and no AllWISE colours, which the features carry), untuned networks of one size. A tuned
     transformer in the style of ATAT may close part of the gap; nothing here shows a sequence model "clearly
     better", the test the rule asks for[^sel12].
   * Options:

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep in scope (implemented) | the dataset as now; the scope note gets this test | measured: the tabular model beats sequence models on the raw light curves, the fact that sets it apart from htru2 | untuned networks, a sample of the set |
     | B | Out of scope, as htru2 | `No`, `Wrong Domain / Source Modality` | follows htru2's call | against the measurement here |

   * Recommendation: A, with this result written into the scope note of `curation_comments` once you decide;
     htru2 went `No` without such a test. **Decision:** A or B?

   **Andrej (2026-12-01, ok):** Reply (A): Keep in scope

   **Resolved (2026-12-01, Andrej):** A as implemented: the task stays in scope, a stated departure from htru2 on the
   measured fact that LightGBM on the 152 features beats a GRU and a 1D-CNN on the raw light curves (log loss 0.509
   against 0.795 and 0.907; 15,462 objects, 3 star-grouped folds x 2 seeds). The scope note in `curation_comments`
   now gives this test; `dataset check` 0 errors, 0 warnings (123,496 rows, 152 features, 9 splits); the record has
   the CC line.

2. **Mark the record `Selection Bias`?**

   * **Problem:**
     - The labelled rows are the ZTF sources an external catalogue lists, while the use case classifies the sources
       no catalogue lists, and the two differ strongly[^selbias].
   * **Background:** The labelled and unlabelled sources come from the same features file (868,371 sources). The
     unlabelled shares are the broker's predicted classes, an estimate of the stream's mix.
   * **Effect on the task:** the scores describe catalogued, well-sampled sources off the galactic plane; the
     probabilities are calibrated to a class mix the broker never meets, and short light curves (the stream's
     median) score about twice the log loss.
   * **Experiments:** the selection, from the features file and the broker's outputs.
     - a LightGBM classifier of labelled against unlabelled sources, 3-fold stratified at random by source (all
       123,496 labelled against 250,000 unlabelled drawn at random, one seed), separates them at ROC AUC 0.946 (0.917
       without position).

     | | Labelled (123,496) | Unlabelled (744,875) |
     |---|---|---|
     | median galactic latitude \|b\| (degrees) | 30 | 7 |
     | median g detections | 25 | 13 |
     | other periodic / RR Lyrae share | 1% / 26% | 32% / 4% (predicted) |

     LightGBM (hessian floor 1), grouped 3-fold, one seed; log loss, lower is better.

     | Measurement | log loss |
     |---|---|
     | all 152 features | 0.209 |
     | test rows re-weighted to the stream's class mix | 1.125 |
     | labelled rows with at most 13 detections / more than 13 | 0.329 / 0.170 |

   * **Consistency:** sdss_17 carries the marker for objects picked for a spectrum; kepler_dr24_tce_vetting (same
     batch) recommends the marker on its own record. The rule's exception for a selection every dataset of the task
     has (only granted loans have an outcome) does not apply: there the use case predicts for the selected group,
     here, as in sdss_17 and kepler_dr24_tce_vetting, it predicts for the unselected sources.
   * **Panel:** all agents recommend the marker.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No marker (implemented) | the gap stays in `fit_reason` and the class-mix note | nothing to change | the record does not flag a measured selection |
     | B | Add the marker | `Selection Bias` on the record; 152 features as now | follows sdss_17; same call as kepler_dr24_tce_vetting; the flag says the score is for catalogued sources | none beyond a marker |

   * **Recommendation:** B, the same call as kepler_dr24_tce_vetting's issue 3: the score describes catalogued,
     well-sampled sources, not the ones the broker classifies. **Decision:** A or B?

   **Notes for the AI:** on B, add `Selection Bias` to the record's tags (store API after a fresh load) and a CC line
   with the tables above; `dataset.py` stays. If the curator takes the marker here and on kepler, draft for the main
   session one sentence for selection.md, "Selection bias": labels from a cross-match with external catalogues, used
   to classify the unmatched sources, take the marker.

   [^selbias]: selection.md, "Selection bias": rows not drawn from the population the use case predicts for, such as
     "objects picked for measurement when the use case predicts for the objects that were not picked", are marked
     `Selection Bias`, a concern flag; the verdict is usually still `Yes` (Andrej, 2026-10-20). USE-8 (Must): write
     how closely the data mirrors the use case.

   **Andrej (2026-11-30, change):** Option B: Add the marker.

   **Resolved (2026-11-30, Andrej):** B. `Selection Bias` is on the record's decision markers, with a CC line that
   carries the tables above; `dataset.py` is unchanged (152 features, the gap stays in `fit_reason` and the class-mix
   note), so no check was re-run.

3. **Score by log loss, or by the paper's tuning criterion (balanced accuracy)?**

   * **Problem:**
     - The paper reports macro precision, recall and F1 side by side but tunes its random forests by macro recall in
       5-fold cross-validation, and a tuning criterion counts as the source's deliberate choice[^met5].
     - The definition keeps the fallback log loss, because astronomers threshold the class probabilities per query and
       the rarest class has 4 to 12 rows per test fold[^met6].
   * **Background:** Macro recall is balanced accuracy: the mean recall over the 15 classes, on the argmax class. With
     4 to 12 superluminous supernovae per test fold, that class's recall moves in steps of 0.08 to 0.25.
   * **Effect on the task:** log loss weights the catalogue's class mix, macro recall weights the 15 classes equally;
     measured, the two rank the tuned models the same, and the log loss is not carried by the large classes.
   * **Experiments:** four tuned models, grouped 3-fold, one seed (domain practitioner); log loss lower is better,
     macro recall higher is better.

     | Model | log loss | macro recall | stream-mix log loss |
     |---|---|---|---|
     | LightGBM, class-balanced | 0.202 | 0.728 | 0.694 |
     | LightGBM | 0.209 | 0.673 | 1.125 |
     | random forest | 0.287 | 0.572 | 1.204 |
     | random forest, class-balanced | 0.301 | 0.566 | 1.287 |

     Share of the log loss by class group (mediator, tuned LightGBM, mean over the 9 shipped splits):

     | Classes | share of the rows | share of the log loss |
     |---|---|---|
     | eclipsing binary, RR Lyrae, quasar | 78% | 39% |
     | other periodic, blazar, AGN | 6% | 38% |
     | the four supernova classes | 1.4% | 3.5-4.8% |

   * **Consistency:** open_soil_spectral_library kept its tuning criterion, a regression error; no precedent yet has
     a threshold tuning criterion with a class of 4 to 12 test rows where the actor uses the probabilities. sdss_17,
     kepler_dr24_tce_vetting and sdss_mpajhu_bpt_class use the multiclass fallback.
   * **Panel:** the claim auditor leans weakly to balanced accuracy (the source's one named criterion, and argmax is
     a fixed decision); the advocate, critic and domain practitioner keep log loss with the rewritten reason.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | `log_loss`, fallback (implemented) | the reason names the tuning criterion and why it is not taken | scores the probabilities astronomers threshold per query; fine-grained on the tiny classes; same ranking as macro recall here | weights the catalogue's class mix, not the stream's |
     | B | `balanced_accuracy`, origin source | the paper's tuning criterion on the argmax class | the source's one named criterion; weights the 15 classes equally, as the paper intends | coarse on SLSN (steps of 0.08 to 0.25); scores a hard label the actor does not use |

   * **Recommendation:** A, recorded as the first case of a threshold tuning criterion set aside for the probabilities.
     **Decision:** A or B?

   **Notes for the AI:** A is implemented (the metric reason rewritten 2026-11-29); add a CC line. On B, declare
   `Metric.source("balanced_accuracy", ...)` with the paper's Sec. 4 tuning sentence as the reference, re-run
   `dataset check`, and add the case to metrics.md's MET-5 cases through the main session.

   [^met5]: **MET-5** (Should): a paper's metric is the source's metric only when it is one deliberate choice: "the
     paper names it as the criterion it ranks, tunes or selects models by"; case open_soil_spectral_library (the
     tuning criterion kept).
   [^met6]: **MET-6** (Should): a threshold metric is declared from a paper only when the source fixes the decision
     and the task acts on hard decisions at that point; it is "coarse on small folds". **MET-8** (Should): prefer the
     probabilities; "a probability serves any threshold and cost a user later picks".

   **Andrej (2026-11-30, ok):** As far as I understand the paper reports multiple metrics and there is no particular
   reason to use hard metrics, so we go with log loss

   **Resolved (2026-11-30, Andrej):** A as implemented: `log_loss`, the fallback, with the rewritten reason;
   `dataset.py` unchanged; the metric's CC line is in the comments.

4. **Keep `gal_l`, `gal_b` as features?**

   * **Problem:**
     - `gal_l`, `gal_b` are features as in the source; a small part of their gain comes from the catalogues' sky
       coverage, which sdss_17 kept only because its marker names that footprint[^sdss].
   * **Effect on the task:** a model may partly learn which catalogue covers a sky region, which does not carry over
     to the unlabelled sources; most of the gain is physics (quasars avoid the disc, young stellar objects and
     long-period variables sit in it).
   * **Experiments:** LightGBM (hessian floor 1), grouped 3-fold, one seed; log loss, lower is better.

     | Features | log loss |
     |---|---|
     | all 152 | 0.209 |
     | \|b\| only in place of both | 0.211 |
     | without `gal_l`, `gal_b` | 0.220 |
     | `gal_l`, `gal_b` alone | 1.21 |

   * **Consistency:** sdss_17 kept its sky position with the marker; kepler_dr24_tce_vetting has no position
     question.
   * **Panel:** all agents keep the coordinates; |b| alone gives 0.0093 of their 0.011 gain, so at most about 0.002
     is footprint.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented) | 152 features as now | the source's and the deployed broker's features; position is real physics | a small part of the gain is catalogue footprint |
     | B | \|b\| in their place | 151 features; log loss 0.209 to 0.211 | removes the longitude footprint; keeps 85% of the gain | departs from the source and the deployed broker |
     | C | Drop both | 150 features; log loss 0.209 to 0.220 | no footprint shortcut | loses real physics (quasars avoid the disc) |

   * **Recommendation:** A if issue 2 is B (the marker names the footprint, as sdss_17); B if issue 2 is A.
     **Decision:** A, B or C?

   **Notes for the AI:** A leaves `dataset.py` as it is. On B, replace `gal_l`, `gal_b` by `abs_gal_b` in `_clean`,
   update the sky-position and same-star notes, re-run `dataset check` and the leak and task probes. On C, drop both
   and do the same.

   [^sdss]: sdss_17's record judgment: the sky position stays; it also carries the footprint of the targeting
     programmes, part of the selection the marker names (Lennart and Andrej).

   **Andrej (2026-11-30, ok):** As implemented (A).

   **Resolved (2026-11-30, Andrej):** A as implemented: `gal_l` and `gal_b` stay (152 features), with the
   `Selection Bias` marker of issue 2 naming the catalogues' footprint, as on sdss_17; `dataset.py` unchanged.

5. **Keep same-star averaging over the test rows open under a note?**

   * **Problem:**
     - `gal_l` and `gal_b` of one star's ZTF ids agree to about 1e-5 degrees, so a participant rebuilds every held-out
       star group from the coordinates exactly.
     - Averaging the predicted probabilities of test rows within 3.5 arcseconds lowers log loss by 0.0048 to 0.0066 on
       all 9 splits (noise about 0.002), the only exploit above noise.
     - The definition keeps this under a `Potential leak, kept on purpose:` note with the group context `none`[^a5-23];
       the panel disputed note, declared context and coarser coordinates, and settled on the note without asking you.
   * **Effect on the task:** an honest per-id model is unaffected; a method that pools a star's test ids gains about
     0.006 log loss, using grouping the declared context excludes.
   * **Background:** issue 4 kept `gal_l` and `gal_b` at full precision (A), so coarsening them would reopen that
     decision; |b| carries 0.0093 of their 0.011 gain.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Note (implemented) | context `none`; the note names the gain and the coordinates as the route | the broker classifies each ZTF id from its own light curve, as the task does | a gap between the declared context and what the data allows, closed only by the note |
     | B | Declare the star as group context | context over a star's ids, so pooling them is allowed | no gap: what the data allows is declared | misstates the use case (the broker scores one id at a time); benchmarks then reward pooling |
     | C | One row per star in the test folds | score only the id with most detections of each multi-id star (about 9.5% of test rows have a same-star partner) | removes the channel in the data | drops test rows; the training side still has them; our own construction |

   * **Recommendation:** A: one prediction per id is what the source and the broker do, and the gain is small and
     named. **Decision:** A, B or C?

   **Notes for the AI:** on A, add a CC line. On B, set the group context in `splits_comment` and the definition, and
   say the scores now allow pooling. On C, keep per star the test id with the most detections, re-run `dataset check`
   and the probes, and report the new test sizes.

   [^a5-23]: **SPLIT-23** (Must): the source's use case, cited, decides what one prediction is (a row or a whole
     group) and what is known about a new group when predicting; the label structure alone does not.

   **Andrej (2026-12-01, discuss):** Ideally we don't want to keep any leaks. What can we do about this?

   **Answer (AI, 2026-12-01):**
   * Asked: options that close same-star pooling in the data rather than by a note, each measured.
   * The route: only the coordinates pair a star's ids. Per feature, the ids of one star share the exact value in at
     most 4.8% of the 5,780 multi-id stars, and the nearest test row on the other 150 features (rank-scaled) is the
     star's other id for 1.2% of the ids that have one. So the pairs are matched through `gal_l`, `gal_b` or not at
     all.
   * Run: LightGBM (hessian floor 1) on the 9 shipped grouped splits (3 repeats x 3 folds). The exploit on the shipped
     data averages the predictions of test rows within 3.5 arcseconds. On coarsened coordinates, it pairs each test
     row with its nearest test row on all features (coordinates as a near-exact key) and averages the two when their
     distance is under a threshold chosen on the training side, where the groups are known. Log loss, lower is
     better; gain = honest minus exploited, mean (range) over the 9 splits:

     | Variant | Rows | Features | Honest log loss | Exploit gain | Twin is the nearest test row |
     |---|---|---|---|---|---|
     | as shipped (A) | 123,496 | 152 | 0.2116 (0.206-0.218) | 0.0063 (0.0054-0.0072) | by coordinates, all |
     | one test row per star, the id with most detections (C) | 123,496; 39,197 tested per fold of 41,165 | 152 | 0.2082 | 0.0000 (at most 0.0002) | no twin in test |
     | one row per star, the id with most detections | 117,590 | 152 | 0.2085 (0.201-0.219) | 0.0000 | no twin |
     | one row per star, each band's features from the id with more detections in it | 117,590 | 152 | 0.2084 | 0.0000 | no twin |
     | `gal_l`, `gal_b` rounded to 0.1 degree | 123,496 | 152 | 0.2117 | attack loses 0.024 | 77% |
     | rounded to 1 degree | 123,496 | 152 | 0.2116 | attack loses 0.050 | 69% |
     | \|b\| in their place | 123,496 | 151 | 0.2127 | attack loses 0.002 | 12% |
     | both dropped | 123,496 | 150 | 0.2223 | 0.0000 | 1% |

   * One row per star and one test row per star close the channel: no test row has a same-star partner, and the gain
     is 0. Their honest scores are on fewer test rows (the shorter twin ids leave); the shipped model scores 0.2082 on
     the same rows, so neither changes the honest score. Taking each band from the id with more detections in it
     gains nothing (0.2084 against 0.2085), and it builds rows the broker never sees.
   * Coarsening hides the pairs from my attack but not from the data: at 0.1 or 1 degree the twin is still the nearest
     test row for 69-77% of the ids that have one. The attack loses only because it cannot tell which rows have a
     twin (precision 12-25%); a better one may not lose. \|b\| keeps a star's ids equal to about 1e-5 degrees, so it
     stays a partial key (not attacked directly). Dropping both closes it at 0.011 log loss, the cost issue 4 weighed.
   * What one row per star changes: the row becomes a star's longest ZTF light curve rather than each id; 5,906 ids
     go (4.8%, the second light curve of a star seen in two fields); every group is one row, so the grouped split
     equals a split of stars and the `task_group_labels_mismatch` warning (3 stars with two classes) goes away; the
     source and the broker classify each id, so this departs from the source's row (SPLIT-23)[^a5b].
   * Options:

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Note (implemented) | context `none`; the note names the 0.0063 gain and the coordinates as the route | every id kept, as the source and the broker | the channel stays open in the data, closed only by the note |
     | B | Declare the star as group context | pooling a star's ids is allowed | no gap between what is declared and what the data allows | misstates the use case (the broker scores one id at a time); rewards pooling |
     | C | One test row per star | score only the id with most detections of each multi-id star; training keeps all ids | closes the channel (gain 0.0000); honest score unchanged; training keeps every light curve | a custom split step of our own; 4.8% of test rows go; test and training rows differ in kind |
     | D | One row per star | keep the id with most detections of each star everywhere (117,590 rows) | closes the channel in the data (gain 0.0000); honest score unchanged; no custom split; the two-class warning goes | 5,906 ids go; the row is a star, not each id as in the source; the second light curve is lost to training |
     | E | Coarsen or drop the coordinates | round to 0.1 or 1 degree, \|b\| only, or drop | rounding and \|b\| keep the honest score (0.2116-0.2127) | rounding does not separate the pairs (69-77% still nearest); dropping costs 0.011 and reopens issue 4 |

   * Recommendation: D: it closes the channel for every row with a one-line change in `_clean`, keeps the honest
     score, and needs no split code; C is the choice if the second light curve should stay in training. A, B and E
     leave the channel open. C and D close in the data a channel that the rule for reading other test rows closes
     by a protocol line, so a confirmed C or D is an exception with the fact above (no signal lost) or a change to
     that rule; london_passenger_mode_choice issue 4 asks the same. **Decision:** A, B, C, D or E?
   * On D, the AI keeps per `sky_object` the id with the most detections (`n_det_1` + `n_det_2`, read before they are
     dropped; ties by `oid`), drops the accepted `task_group_labels_mismatch` warning, rewrites the same-star texts in
     `curation_comments`, `splits_comment`, the grouping definition and `task_summary` (117,590 rows), re-runs
     `dataset check` and the group and leak probes.

   [^a5b]: **SPLIT-23** (Must): the source's use case, cited, decides what one prediction is (a row or a whole group);
     under D one prediction is one star, which the broker meets as one id per field.

   **Andrej (2026-12-01, discuss):** I feel like we are missing something here: We need to stay as close to the use
   case as possible. What would be the temporal order in which samples arrive? Is it natural to observe same stars
   in train and test? If yes, why is this a leak?

   **Answer (AI, 2026-12-01):**
   * Asked: the order in which the broker meets a star's ids, whether a deployed classifier meets stars it was
     trained on, and whether the channel is a leak or a property of the use case.
   * Two different things were mixed up in the earlier turns:
     - train against test (a star seen in training): the shipped split is grouped by star, so no test star is in
       training;
     - test against test (issue 5's channel): two ids of one star both in the same test fold, whose predictions a
       method averages. No label crosses anything; the question is whether the broker holds the twin's light curve
       when it classifies.
   * Order of arrival: a ZTF id is opened at the star's first alert in one field; a second id opens when the star is
     detected in an overlapping field or another read-out channel. Every feature is read at the 9 June 2020 cut, and
     every id has at least six detections by then, so at the moment of classification both ids of a star exist with
     their light curves.
   * Run: the 5,780 labelled stars with two or more ids; the unlabelled stream of the same release (744,875 ids,
     positions from the classifier's output file); LightGBM (hessian floor 1) on the 3 x 3 shipped grouped folds
     against a random split of ids (3 x 3, stratified by class, as the source), same rows:

     | Fact | Value |
     |---|---|
     | stars whose ids were first alerted in the same year (year in the id) | 47% |
     | stars whose second id came in a later year | 53% (18-19: 1,532; 17-18: 737; 18-20: 341) |
     | ids in a same-star pair within 1.5", labelled set | 9.5% (11,686 of 123,496) |
     | ids in a same-star pair within 1.5", unlabelled stream | 9.0% (35,254 pairs) |
     | stream ids next to a labelled id (a star the deployed classifier trained on) | 0.28% (2,050) |
     | test ids whose star is in training, shipped grouped split | 0% |
     | test ids whose star is in training, random split of ids | 6.4% |

     | Test ids | Rows | Grouped split | Random split of ids |
     |---|---|---|---|
     | twin in training under the random split | 7,870 | 0.272 | 0.253 |
     | twin in the same test fold under both | 3,816 | 0.291 | 0.291 |
     | single-id stars | 111,810 | 0.205 | 0.204 |
     | all | 123,496 | 0.2116 | 0.2099 |

   * Train against test: not natural for the use case. The broker trains on the catalogued sources and classifies
     the stream; a stream id whose star is in the training set is 0.28% of the stream, because a star's ids are
     catalogued together or not at all. A random split of ids would show the model its star for 6.4% of test ids and
     score them 0.019 better (0.253 against 0.272). So the grouped split is the one that matches deployment, and it
     stays.
   * Test against test: natural for the use case. The stream holds same-star pairs as often as the labelled set
     (9.0% against 9.5%), and at the cut the broker holds both light curves. Averaging the two is information the
     actor has at the prediction point, so it is no leak[^a5-37]; the deployed broker does not do it (it scores each
     id alone), which is a choice of the source, not a limit of what it knows. The open question is only whether the
     benchmark allows it, which is what option B declares.
   * What this changes against the last answer: D and C remove from the test folds a structure the stream has, so
     they make the test rows less like the broker's input; B keeps every id and makes the declared context match
     what the broker holds.
   * Options (as above, rows unchanged):

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Note (implemented) | context `none`; the note names the 0.0063 gain | every id kept, as the source | calls a use-case property a potential leak; a pooling method is called out for using what the broker holds |
     | B | Declare the star as group context | pooling a star's test ids is allowed; the note says the stream has the same pairs (9.0%) and both light curves exist at the cut | no gap between what is declared and what the actor holds; every id kept; no channel left to police | the source's broker scores one id at a time, so the benchmark allows more than the source did; methods that pool gain up to 0.0063 |
     | C | One test row per star | as above | closes the channel | removes from the test folds a pairing the stream has |
     | D | One row per star | as above | closes the channel; no custom split | 5,906 ids go; removes a pairing the stream has |
     | E | Coarsen or drop the coordinates | as above | rounding keeps the honest score | does not separate the pairs, or costs 0.011 |

   * Recommendation: B: the grouped split already keeps seen stars out, as deployment does, and pooling a star's
     concurrent ids uses information the broker holds at the cut, so declaring it removes the gap without dropping a
     row; this replaces the earlier D, which rested on the source's per-id practice rather than on what the actor
     knows. **Decision:** A, B, C, D or E?
   * On B, the AI sets the group context to the star in the definition and `splits_comment`, rewrites the
     `Potential leak, kept on purpose:` note as a declared context with the stream figures above, and re-runs
     `dataset check`.

   [^a5-37]: **LEAK-37** (Must): an input the actor knows at the prediction point is not a leak. **SPLIT-23** (Must):
     the source's use case decides what is known about a new group when predicting.

   **Andrej (2026-12-01, discuss):** If we know that methods that pool gain, would it make sense to incorporate that
   in the task definition somehow?

   **Answer (AI, 2026-12-01):**
   * Asked: the concrete ways the task definition could carry same-star pooling, what each gives, and whether each
     stays within the rules.
   * Four ways: declare the star as context (B), put star-level features on every row (F, new), merge to one row per
     star (D), or keep the per-id protocol and leave pooling out (A). The star-level features are built at the 9 June
     2020 cut from every ZTF id within 1.5 arcseconds, the unlabelled stream's included: 13,626 labelled ids have a
     sibling (11,686 in the labelled set, and 1,940 more whose only sibling is an unlabelled stream id).
   * Run: LightGBM (hessian floor 1) on the 9 shipped grouped splits. "Pooled" averages the predicted probabilities
     of a star's test ids. Log loss, lower is better; mean (range):

     | Variant | Rows | Honest | Pooled | Pooling gain | Honest gain over A |
     |---|---|---|---|---|---|
     | A: as shipped, 152 features | 123,496 | 0.2116 (0.206-0.218) | 0.2053 | 0.0062 (0.0054-0.0072) | |
     | F1: + number of the star's ids at the cut | 123,496 | 0.2113 | 0.2051 | 0.0062 | 0.0003 (6 of 9 better) |
     | F2: + the 152 features of the sibling with most detections, labelled set only | 123,496 | 0.2111 | 0.2049 | 0.0062 | 0.0005 (7 of 9) |
     | F3: the same from all ids at the cut | 123,496 | 0.2113 | 0.2051 | 0.0062 | 0.0003 (6 of 9) |
     | D: one row per star (measured before) | 117,590 | 0.2085 | 0.2085 | 0.0000 | not comparable (other rows) |

     On the 11,686 multi-id rows alone, pooling takes the log loss from 0.278 to 0.212.
   * Star-level features do not carry the gain: within noise (about 0.002 per split), and pooling still gains the
     same 0.0062 on top. A tree fitted per id does not learn to average two light curves; pooling the predictions
     does. So the only way to put the gain into the task is to allow pooling (B); a feature version would need a
     model step that the definition cannot ship.
   * Against the rules and the use case:

     | Way | Every input held at the cut? | Test-row channel rule[^a5-9] | Entity-leakage rules[^a5-42] |
     |---|---|---|---|
     | A: protocol line, per id | yes | as the rule says: a protocol line, not the data | grouped split, as the rule's entity fix |
     | B: star declared as context | yes: both light curves exist at the cut, and the stream has the same pairs (9.0%) | no channel left: the protocol reads the star's other test ids as declared context | grouped split unchanged; no label moves |
     | F: star-level features | yes, if built from all ids at the cut (F3); F1-F2 count only labelled siblings, which the broker does not limit itself to | changes the data, not the protocol; leaves the channel open (0.0062) | the count is constant within a star, a function of the split key, which the group-id rule treats as the key and leaves out[^a5-33]; sibling features vary within the star and pass |
     | D: one row per star | yes | closes it in the data, which the rule does not ask for | departs: several observations of one unit, each with its own label, are grouped, not cut to one row |

   * Options (A to E as before; F new):

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Note (implemented until 2026-12-09) | context `none`; the protocol forbids pooling | the source's per-id practice | forbids what the broker can do at the cut; a 0.0062 gain left as a channel |
     | B | Declare the star as group context (implemented until 2026-12-12) | pooling a star's test ids allowed; the note gives the 0.0062 gain and the stream's pairs | the gain enters the task as information the actor holds; every id kept; within both rules | allows more than the source's broker did |
     | C | One test row per star | as before | closes the channel | removes a pairing the stream has |
     | D | One row per star | as before | closes the channel | 5,906 ids go; departs from the grouping rule |
     | E | Coarsen or drop the coordinates | as before | rounding keeps the honest score | does not separate the pairs, or costs 0.011 |
     | F | Star-level features on every row | the sibling's features from all ids at the cut (F3) | the definition carries the star | carries none of the gain (0.0003); the channel stays; the count is cut by the group-id rule |

   * Recommendation: B: it is the one way that puts the pooling gain into the task, every input is held at the cut,
     and no channel is left to police; F adds 152 columns for nothing measurable. **Decision:** A, B, C, D, E or F?
   * On B, as in the turn above; the note adds that a pooling method gains 0.0062 (0.278 to 0.212 on the stars with
     two or more ids).

   [^a5-9]: **LEAK-9** (Should): an evaluation leak, where a model can read other test rows, is fixed in the scoring
     or by a protocol line the benchmark checks, not in the data.

   [^a5-42]: **LEAK-42** (Must): several observations of one unit, each with its own label, are grouped; copies of one
     record go down to one row. **LEAK-44** (Should): a later record that holds this record's label carries it
     forward; a sibling's features hold no label.

   [^a5-33]: **LEAK-33** (Must): a group id column is split metadata, never a feature, and a column that is a
     deterministic function of the group key (it does not vary within a group) is treated as the key.

   **Andrej (2026-12-09, change):** Reply (B): Declare the star as group context

   **Resolved (2026-12-09, Andrej):** B: a star's ids are declared group context (`context="all_rows"` on
   `sky_object`; one prediction is still one id), so pooling a star's test ids is allowed. `dataset.py`: the grouping
   definition and `known` say the star's other light curves exist at the 9 June 2020 cut; the `Potential leak, kept
   on purpose:` line in `splits_comment` is replaced by a note with the pooling gain (0.0062; 0.278 to 0.212 on the
   multi-id rows) and the stream's same-star pairs (9.0% against 9.5% labelled). `dataset check`: 0 errors, 0
   warnings; 123,496 rows, 152 features, 3 x 3 grouped folds. CC line in the record.

6. **Set a star's ids back to `context="none"`, as on kepler_dr24_tce_vetting, since the source's broker scores each id alone?**

   * **Problem:**
     - The grouping definition itself says "The source's broker scores each id alone, so the task allows more than it did", while the use case the source cites decides what is known about a group when predicting, and every dataset that declares a group's rows as context has an actor who reads the group together[^a6-23].
     - On the same day, 2026-12-09, kepler_dr24_tce_vetting (same leaf, grouped by star) went from `all_rows` to `none` on your call that transductive reads are not allowed[^a6-kepler].
     - What `all_rows` allows is a test-time average of a star's two light curves, which carry one label: it gains 0.0062 log loss, and no star-level feature built at the cut carries any of it (0.0003).
   * **Reopens:** Issue 5, settled by Andrej on 2026-12-09 as option B (`context="all_rows"`, pooling a star's test ids allowed).
   * **Background:**
     - For `all_rows`: both ids' light curves exist at the 9 June 2020 cut, the unlabelled stream holds same-star pairs as often as the labelled set, and the twin is label-blind, unlike kepler's channel, which came through a count over rows we kept by label.
     - Against: the actor the definition cites, the broker, scores each id from its own light curve and does not read the pair.
     - The rule on reading other test rows closes such a read by a protocol line, not in the data[^a6-leak9]; under `none` the honest score does not move, and the measured gain stays in the notes as an unused channel.
   * **Effect on the task:** under A a method that pools a star's test ids scores better than a per-id classifier as the broker runs it, by about 3% of the log loss; under B the protocol forbids that read and every per-id model scores as now.
   * **Experiments:** LightGBM, log loss over the 9 shipped splits (3 folds x 3 repeats, grouped by star), lower is better; second-round reruns by the claim auditor and the critic on repeat 0 (3 folds), by the task gamer on all 9.

     | Measure | Recorded (2026-12-01) | Second round | Source of the second-round number |
     |---|---|---|---|
     | Gain from averaging a star's test ids | 0.0062 (0.0054-0.0072) | 0.0063 | claim auditor |
     | The same, on the 11,686 ids of stars with two or more ids | 0.278 to 0.212 | 0.279 to 0.212 | claim auditor |
     | Ids in a same-star pair, unlabelled stream against labelled set | 9.0% against 9.5% | 9.01% against 9.47% | claim auditor |
     | Stream ids next to a labelled id | 0.28% (2,050) | 0.28% (2,078) | claim auditor |
     | Star-level features from all ids at the cut | 0.0003 | not rerun | |
     | Group mean of every feature as features (noise floor -0.0018 to +0.0013) | | 0.0014 | task gamer |
     | Group size as a feature | | 0.0008 | task gamer |
     | Averaging within a star, nine models (repeat 0) | | helps every model by 0.003-0.017, changes no ranking | critic |
     | Honest per-id score | 0.2116 | unchanged by the context | mediator |

   * **Consistency:** kepler_dr24_tce_vetting (Andrej, 2026-12-09) closed the same read on a star-grouped astronomy set by the row context; the three datasets that declare `all_rows` (sat11_hand_algo_runtime, protein_model_quality_rf_pcp, huesken_sirna_efficacy) each have an actor who ranks or selects within the group[^a6-cases]. A keeps the one departure from both; B follows them.
   * **Panel:** the precedent checker, who did not read the review, raised it against kepler; the critic recommends B; the advocate concedes B, with A's best case left as an astronomer who sees two ids at one position and a label-blind twin; the devil's advocate and the split auditor found nothing against `all_rows` on the facts (both light curves at the cut, pairs as often in the stream); the mediator rules that the decision falls.
   * **Reflection:** a rule misread: the 2026-12-01 recommendation moved from what the source's actor does to what the actor could hold, while the rule asks for the former and the definition's own sentence recorded the answer; the kepler decision, which applied it the same day, was not set beside this one.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | `all_rows` | a method may pool a star's test ids; the grouping text adds that the twin is label-blind and held at the cut, unlike kepler's | ships as built; the facts behind it hold (both light curves at the cut, pairs as often in the stream) | rewards a read the cited actor does not make (0.0062); two star-grouped astronomy sets with opposite protocols |
     | B | `context="none"` (implemented) | one prediction reads one id; the 0.0062 gain goes back into `splits_comment` as a `Potential leak, kept on purpose:` line with the stream pair figures (the 2026-12-01 state) | the test on the cited actor; one line for both star-grouped sets; the honest score unchanged (0.2116) | forbids a read the stream could support |
     | C | A, with the line written into the rule | as A, plus a cases row under the group-context rule: `all_rows` when the actor reads the group, or when the group's rows are label-blind and held at the cut | makes the line explicit for the next star or object set | widens the rule on one dataset's facts |

     Effort: C needs a rule edit, made in the knowledge files with your confirmation.

   * **Recommendation:** B: the broker the definition cites scores each id alone, and the group-context rule asks what that actor reads, kepler's decision of the same day sets the same protocol line, and no honest gain is lost. If you hold that a label-blind twin is a different case, C. **Decision:** A, B or C?

   **Notes for the AI:** on B, set `context="none"` in the grouping; rewrite the grouping definition (drop "A star's ids are declared context ... the task allows more than it did"; one prediction reads one id, as the broker does) and the last clause of `task_summary.known` (drop "a star's other ZTF ids, whose light curves exist at the same cut"); turn the same-star bullet of `splits_comment` back into a `Potential leak, kept on purpose:` line with the 0.0062 gain (0.0054-0.0072; 0.278 to 0.212 on the multi-id ids), the coordinates as the route, star-level features 0.0003, and the stream pair figures (9.0% against 9.5%; 0.28% next to a labelled id); the potential-leak line gets its own curator line in the record; re-run `dataset check`; record the CC line. On A, add to the grouping definition that the twin is label-blind and held at the cut, unlike kepler's sibling count; record the CC line. On C, as A, and draft the cases row under the group-context rule in `splits.md` for the curator's confirmation, set against kepler_dr24_tce_vetting.

   [^a6-23]: **SPLIT-23** (Must): "The source's use case, cited, decides what one prediction is (a row, or a whole
     group: replicates averaged, any instance positive, the latest row, the best of several candidates) and what is
     known about a new group when predicting; the label structure alone does not."
   [^a6-kepler]: kepler_dr24_tce_vetting, issue 2, Andrej (2026-12-09): "I believe that this is someting that has to
     be fixed through the split such that it is not possible to exploit this leak at test time because we also don't
     allow transductive learning"; resolved as c, row context with sibling summaries computed over the whole run.
   [^a6-leak9]: **LEAK-9** (Should): an evaluation leak, where a model can read other test rows, is fixed in the
     scoring or by a protocol line the benchmark checks, not in the data.
   [^a6-cases]: The cases of SPLIT-23 that set `context="all_rows"`: sat11_hand_algo_runtime (algorithm selection
     runs the fastest of a new instance's candidates), protein_model_quality_rf_pcp (a target's server models are
     ranked together), huesken_sirna_efficacy (a gene's candidate guides are ranked together).

   **Andrej (2026-12-12, discuss):** If I choose B and this becomes a potential leak line, is this even a leak that
   can be exploited? Only leaks of test into train matter and count as a leak kept on purpose, otherwise it wouldn't
   be a leak.

   **Answer (AI, 2026-12-12):**
   * Asked: whether B's `Potential leak, kept on purpose:` line names a real leak.
   * It does not. No label and no test row reaches training: the split keeps a star's ids in one fold (117,590 star
     groups), and the 0.0062 gain comes from averaging the predictions of a star's two unlabelled test ids, which are
     two light curves of one object. It is a read across test rows, which the row context decides, not a leak.
   * A `Potential leak, kept on purpose:` line is for a channel that stays open in the shipped task (a column kept
     with a known risk). Under B nothing stays open: `context="none"` forbids the read, as the protocol line on
     kepler_dr24_tce_vetting does.
   * So B's notes are wrong on that point. On B the definition gets the protocol line (one prediction reads one id,
     no model step uses the star's other test ids) and the measured gain as a fact in the grouping text, and no
     potential-leak line, so no extra curator issue follows. A and C are unchanged.

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | `all_rows` | a method may pool a star's test ids | ships as built | rewards a read the cited broker does not make (0.0062) |
     | B | `context="none"`, a protocol line (implemented) | one prediction reads one id; the grouping text states the 0.0062 a star-level read would gain and the stream pair figures; no `Potential leak` line | the actor test; the same protocol as kepler_dr24_tce_vetting; honest score unchanged (0.2116) | forbids a read the stream could support |
     | C | A, with the line written into the rule | as A, plus a cases row under the group-context rule for label-blind groups held at the cut | the line is explicit for the next object set | widens the rule on one dataset's facts |

   * **Recommendation:** B as restated. The read is not a leak, so the question is only what the cited actor does:
     the broker scores each id alone. **Decision:** A, B or C?

   **Andrej (2026-12-12, discuss):** Reply (B): context="none", a protocol line

   **Resolved (2026-12-12, Andrej):** B as restated in the answer: `context="none"` on `sky_object` (one prediction
   reads one id, as the broker does). `dataset.py`: the grouping definition drops the declared-context sentences;
   `known` drops a star's other ZTF ids; `splits_comment` and the same-star note of `curation_comments` give the
   protocol line (each test id is predicted from the training rows and its own features; no model step reads a
   star's other test ids; no transductive learning) with the read's measured worth as a fact (0.0062 log loss,
   0.0054-0.0072 over the 9 splits; 0.278 to 0.212 on the 11,686 ids of multi-id stars; stream pairs 9.0% against
   9.5%, 0.28% next to a labelled id). No `Potential leak, kept on purpose:` line and no new issue: a channel only a
   method reading other test rows can use is no leak (the original notes asked for one; departed from on purpose).
   `dataset check`: 0 errors, 0 warnings, 1 info (`groups_not_clustered`); 123,496 rows, 152 features, 3 x 3 folds
   grouped by star, unchanged.

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: issue 5 B falls (issue 6: the
broker the definition cites scores each id alone, and kepler_dr24_tce_vetting went to `none` the same day); issues 1
to 4, the split, the rows, the target and the cleaning stand; the metric stands, but its reason is refuted (on nine
models plain and class-balanced log loss do not rank the same) and is rewritten: plain log loss ranks six models
identically on all 9 splits, while the class-balanced score flips 9 of 15 pairs; numbering the group ids in a
random order is proposed as a cleaning change; the rest are text fixes (the disputed AGN/QSO labels, the recoverable mean
magnitude, the failed fits). First round: ship after changes (mediator). Tier full: seven evidence agents, the advocate and the critic with
one rebuttal each, the mediator. Claim audit: the data claims hold (counts, classes, files, licence, checksum, groups,
copies); 1 refuted at Should level (the metric reason skipped the paper's tuning criterion; rewritten, issue 3), 3
text claims refuted and 1 comparison qualified (all fixed), 2 untested. Blind review: include with small changes; its
main concern, the catalogue-defined labelled set, is issue 2; its proposal to drop the 6 rows of the 3 two-class
groups is not taken (labels are per id; the warning is accepted). Task gamer: one exploit above noise, averaging the
predictions of one star's test rows rebuilt from the coordinates (0.0048-0.0066 log loss, about 3%), noted and kept.
Agreed: the leaf and grouping, the marker (issue 2) and keeping the coordinates (issue 4), `sgscore1` 0.5 to missing, the text fixes
(made). Disputed and settled by the mediator: whether `use_case` and `fit_reason` were a Must gap (same remedy, made),
the same-star averaging (a note, not a declared context or coarser coordinates), TP-8 (measured, holds). For the
curator: scope (issue 1), marker (issue 2), metric (issue 3), coordinates (issue 4).

<details><summary>Mediator</summary>

**Mediator: `alerce_ztf_light_curve_classes`**

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL-1 holds; SEL-12 holds on the deployed-classifier fact, a stated departure from htru2 (issue 1);
  USE-1 holds once use_case says sample building; USE-5 holds; USE-8 holds once fit_reason leads with light-curve
  length; Selection Bias marker recommended (issue 2); LEAK-4/LEAK-37 hold (best single feature W1-W2, AUC 0.856);
  LEAK-16 holds (0 copies); SPLIT-23 holds (one prediction per ZTF id, as the source), the same-star averaging gain
  noted; SPLIT-24/SPLIT-36 hold (L-FILL.unit grouped by star; the source's random split tested first, 0.2094 vs 0.2090).
Value: TP-3 holds (tuned methods 0.193-0.274); TP-8 holds, measured: SLSN + SNIbc carry 1.3-2.0% of the log loss.
Quality: CLEAN-10 sgscore1 = 0.5 to missing (a documented "not in the PS1 catalogue" value); six text fixes.
Weighed: source +, size +, deployed tabular use +, selection gap - (marker).
For the curator: issue 1 (SEL-12 departure from htru2), issue 2 (marker, with the coordinates), issue 3 (metric).
```

**Decisive check (TP-8, run by the mediator)**

The open check both sides named was the share of the log loss carried by the rarest classes. I ran it on the 9
shipped splits from the participant kit, with three models:

* `lgbm_es`: LightGBM, lr 0.05, 63 leaves, column and row subsampling, L2 1, hessian floor 1, early stopping on a
  grouped 10% inner split;
* `lgbm_h1`: the panel's LightGBM with the hessian floor;
* `rf`: a random forest, 500 trees, min leaf 2.

| Model | log loss, mean (range over 9 splits) |
|---|---|
| lgbm_es | 0.193 (0.188-0.202) |
| lgbm_h1 | 0.211 (0.203-0.219) |
| rf | 0.274 (0.267-0.283) |

Each class's share of the summed test log loss, mean over the 9 splits (range for the rare classes):

| Class | Rows | lgbm_es | lgbm_h1 | rf |
|---|---|---|---|---|
| SLSN (4-12 per test fold) | 0.02% | 0.35% (0.18-0.66) | 0.36% | 0.30% |
| SNIbc (26-37 per test fold) | 0.08% | 1.41% (1.07-1.70) | 1.65% | 0.76% |
| SNII | 0.27% | 1.73% | 2.05% | 1.39% |
| SNIa | 1.03% | 0.71% | 0.85% | 1.80% |
| Periodic-Other | 1.02% | 13.6% | 13.3% | 8.9% |
| Blazar | 1.03% | 10.2% | 10.0% | 6.6% |
| AGN | 3.78% | 13.9% | 13.0% | 10.9% |
| E | 30.7% | 14.9% | 14.9% | 20.7% |
| RRL | 26.3% | 15.1% | 13.7% | 18.8% |
| QSO | 21.2% | 8.9% | 9.2% | 10.0% |
| LPV | 11.4% | 1.1% | 1.2% | 3.1% |
| CEP, DSCT, CV/Nova, YSO | 0.5-1.4% each | 3.3-5.7% each | | |

* SLSN and SNIbc together carry 1.3-2.0% of the loss per split (lgbm_es); all four supernova classes 3.5-4.8%.
  That is the mic pattern (0.7% of rows, 4.8% of the loss: kept), not alvin's (51-54%: `Too Small`). TP-8 holds;
  no `Too Small`.
* A side fact for issue 3: the log loss is not dominated by the large classes. E, RRL and QSO are 78% of the rows
  and carry 39% of the loss; Periodic-Other, Blazar and AGN, 6% of the rows, carry 38%.
* The tuned LightGBM (0.193) beats the panel's best (0.202): more spread between methods (TP-3).

**Scope note (SEL-12): published sequence-model comparisons**

Searched 2026-11-29. **No published comparison of a light-curve (sequence) model on the ALeRCE labelled set of
Sanchez-Saez et al. (2021) was found.** The nearest:

* ATAT (Cabrera-Vives et al., A&A 689, A289, 2024; arXiv 2405.03078), by the ALeRCE team: a transformer on light
  curves plus tabular features reaches macro F1 82.9 ± 0.4 on 20 classes, against 79.4 ± 0.1 for ALeRCE's balanced
  hierarchical random forest on 429 features. The data is the simulated ELAsTiCC set (LSST-like), not ZTF. The paper
  says ALeRCE had not beaten tree ensembles with deep learning before this work.
* The 2025 expansion of the classifier (arXiv 2503.19698; about 220k labelled ZTF sources) still runs the balanced
  random forest in production.
* Madarasz et al. (A&A 715, A291, 2026; arXiv 2610.29412) learn light-curve embeddings on 37,006 ZTF sources (another
  labelled set, 14 classes; 77.1% balanced accuracy), with no comparison against the ALeRCE features on the ALeRCE set.

Reading: the light-curve models are close to the feature classifier, not clearly better (3.5 F1 points on simulated
data, with tabular features in the input). That supports "tabular models are competitive", not "better", which is
the wording the kepler_dr24_tce_vetting mediator used.

**Changes to make now (no decision needed)**

1. **`use_case`** (USE-1): sample building (selecting samples of variable stars, AGN and quasars from the class
   probabilities), not "pick follow-up targets". Both sides agree; the practitioner says follow-up runs on the early
   and stamp classifiers.
2. **`fit_reason`** (USE-8): lead with light-curve length: labelled median 25 g detections against 13 in the stream;
   rows with ≤ 13 detections score log loss 0.33 against 0.17 (DSCT recall 0.08 against 0.73); then the class mix;
   say the in-plane rows score better (0.147 at |b| < 10° against 0.222), so position is not the gap; add that the
   supernovae are scored on full light curves. Keep `approximate`. The dispute (Must gap or wording) changes no
   remedy, so it is settled as a text fix.
3. **`curation_comments`, scope sentence** (SEL-12, EV-4): correct "0.71 against 0.59" to "0.71 on one split against
   0.61 for the balanced RF on one split (0.59 is its 20-split mean)"; add the search result above (no sequence-model
   comparison on this set; ATAT 82.9 vs 79.4 on simulated ELAsTiCC; production still a balanced RF in 2025).
4. **`metric` reason** (MET-5, MET-6, MET-8): name the paper's tuning criterion (macro recall, 5-fold CV) and say why
   it is not taken: the actor thresholds class probabilities per query (MET-8); SLSN has 4-12 rows per test fold, so
   its recall moves in steps of 0.08-0.25 (MET-6); log loss and macro recall rank four tuned models the same; log
   loss weights the catalogue's class mix, though the rare-ish classes carry 38% of it (table above). Drop "the paper
   fixes no decision" (argmax is a fixed rule). Applies under issue 3 option A, the recommendation.
5. **`splits_comment`, same-star averaging** (SPLIT-23, LEAK-42): averaging the predictions of test rows within 3.5"
   (rebuilt exactly from `gal_l`/`gal_b`) gains 0.0048-0.0066 log loss on all 9 splits (noise about 0.002). Accepted:
   the source classifies each ZTF id from its own light curve, so one prediction is one id and `context="none"` stays;
   name the coordinates as the route. Not declaring the context and not coarsening the coordinates, see below.
6. **`splits_comment`, YSO clusters**: 540 of 541 YSOs with a neighbour under 1′ share the class (star-forming
   regions); they help a test YSO under fill-in as they help an unlabelled one.
7. **`time_basis`**: one clause on why the daily-stream (forward) branch is not taken: every feature is read at the
   9 June 2020 cut, so no row holds a source as of its first classification; forward vs contemporaneous 0.293 / 0.276
   (ZTF19), a partial reading on two id years.
8. **`sgscore1 == 0.5` to missing** (CLEAN-10): 7,378 rows (6.0%) against 0.12% in the band around it. The meaning is
   now documented: ZTF assigns 0.5 to a PS1 source absent from the point-source catalogue (arXiv 2012.01544; bright
   variable stars often get it, arXiv 2001.01409). The missing flag keeps the information. Both sides agree.
9. **Text fixes** (writing): the magnitude-exclusion reason (the paper gives it for the mean magnitude only; the
   notebook drops min/first with no reason); "2% to 39%" → "up to 39%" (11 features are never missing); the
   dropped-columns note: `n_non_det_after_fid` and kin carry part of the timing and are kept (Spearman 0.53 with
   `delta_mjd_fid`).
10. **Accept `groups_labels_constant`** (builder issue 4 A): 3 of 5,780 multi-id groups carry two classes from separate
    cross-matches; `per_sample` is the truth (emscad, allstate). The blind reviewer's "drop the 6 rows" is a fix of
    our own invention (TP-6). Everyone else agrees.

Not in the repository: the builder report's "smallest SLSN test fold 8" is 4.

**Issues for the curator, ranked**

**1. SEL-12: vectorised light curves in scope here, when htru2 went `No` (P2, Must; consistency)**

* **Problem:** the features are a vectorised light curve. htru2 (summary statistics of a pulsar signal) went `No`,
  `Wrong Domain / Source Modality`, without a measurement; this record keeps the task on "tabular is competitive".
* **Evidence for keeping:** the field's production classifier for this exact use is a balanced RF on these
  features, still in 2025 (219,792 sources). The only published sequence-vs-features comparison by the same team
  (ATAT, simulated ELAsTiCC) puts the transformer 3.5 macro-F1 points ahead, with tabular features in its input.
* **Evidence against:** no sequence model was tested on this labelled set; kepler cited a CNN on its own task.
* **Both sides:** agree to keep; the critic wants the evidence written in this round (change 3 does that).
* **Recommendation:** (a) keep in scope; the fact that sets it apart from htru2 is the deployed feature classifier
  plus a published near-tie, recorded as such. (c) a cross item with htru2_2 and kepler only if htru2_2 is due now.
* **Decision:** (a) or (c)?

**2. `Selection Bias` marker, decided with keeping `gal_l`/`gal_b` (selection.md "Selection bias", USE-8; Weigh)**

* **Problem:** the labelled rows are the ZTF sources an external catalogue lists; the use case classifies the
  unlisted ones.
* **Evidence:** labelled vs unlabelled adversarial ROC AUC 0.946 (0.917 without position); median |b| 30° vs 7°;
  median g detections 25 vs 13; Periodic-Other 1% vs 32% (predicted), RRL 26% vs 4%; re-weighting the test rows to
  the stream's mix moves log loss 0.209 → 1.125.
* **Coordinates:** dropping them costs 0.011; |b| alone gives 0.0093 of that, so at most about 0.002 is catalogue
  footprint. sdss_17 kept its position because the marker names the footprint; without the marker that reasoning
  does not carry over.
* **All agents agree:** B (marker) and keep the coordinates. Same recommendation as the sibling
  kepler_dr24_tce_vetting (its issue 3, B); decide both alike.
* **Decision:** marker B, coordinates A? (The marker goes on only on your word.)

**3. Metric: `log_loss` with a rewritten reason, or the paper's tuning criterion (MET-5, Should)**

* **Problem:** the paper tunes by macro recall (5-fold CV). MET-5 counts a tuning criterion as a deliberate choice;
  open_soil_spectral_library kept one on that ground.
* **For `log_loss` (advocate, critic, practitioner):** probabilities thresholded per query (MET-8); SLSN 4-12 rows
  per fold makes recall coarse (MET-6); the ranking of four tuned models is the same under both; the log loss is not
  carried by the large classes (39% from the 78% of rows in E/RRL/QSO).
* **For `balanced_accuracy` (claim auditor, weakly):** the source's one named criterion; argmax is a fixed decision.
* **Fact that sets it apart from open_soil:** a threshold metric with a class of 4-12 test rows, where the actor uses
  the probabilities. No precedent yet has a threshold tuning criterion.
* **Recommendation:** A, keep `log_loss` with change 4, recorded as the first case of this kind.
* **Decision:** A (`log_loss`) or B (`balanced_accuracy`, origin source)?

**Disputed points settled here**

| Point | Advocate | Critic | Settled |
|---|---|---|---|
| `fit_reason`/`use_case`: Must gap or wording | wording | Must gap | Same remedy either way (changes 1-2); text fix now. |
| Same-star averaging: note, declare context, or coarsen | note or declare context | note naming the coordinates; never declare | SPLIT-23 (Must): the source classifies each id on its own, so one prediction is one id and declaring `all_rows` would misstate the use case. Note (change 5). Coarsening the coordinates: our own invention (TP-6), costs physical signal; not taken. |
| TP-8 | open | open | Measured above: holds. |

**Task gamer's exploits, mapped**

| Exploit | Rule | Known? | Gain | Action |
|---|---|---|---|---|
| Averaging over test rows of one star, rebuilt from position | SPLIT-23, LEAK-42 | new (no `Potential leak, kept on purpose:` note covers it) | 0.0048-0.0066 (about 3%) | note, change 5 |
| Labels of training neighbours within 60" | LEAK-37 (position kept) | covered by the coordinates note | none (±0.001) | none |
| Group size rebuilt over all rows | LEAK-30 (transductive) | new | none | none |

**Agreed facts**

* 123,496 rows, 15 classes, 152 features: the paper's set, Zenodo 4279623, CC BY 4.0, md5 checked; ≥ 6 detections.
* Labels from external catalogues; no feature is a labelling field; catalogue name and id dropped; best single feature
  `W1-W2` AUC 0.856; one-feature model 1.17 vs 0.21 full; missing indicators alone 1.48.
* 0 exact copies across 9 splits; 6,034 same-star pairs grouped (99.95% same class); grouped 0.2090 vs random 0.2094.
* `L-FILL.unit`: unlabelled sources are not later (ZTF20 1.2% vs 4.7%) and are scattered (88% within 0.5° of a
  labelled one).
* Default LightGBM diverges (3.0); a hessian floor fixes it: a model-side challenge, noted.
* Selection gap as in issue 2; `sgscore1` 0.5 spike as in change 8.
* The 2025 expanded set (~220k) is a lead for the data scout, not a reason to hold this one.

**Consistency with precedent**

* Followed: sdss_17 (marker, position kept with the marker, multiclass `log_loss` fallback); kepler_dr24_tce_vetting
  (same batch: marker recommended, `L-FILL.unit` grouped by star, SEL-12 "competitive, not better"); emscad and
  allstate (`groups_labels_constant` accepted); mic (TP-8 keep at a few % of the loss).
* Departures, each with its fact: sdss_17's temporal split (here every feature is read at one cut, so a forward split
  replays no real time: change 7); htru2's `No` (issue 1: deployed feature classifier, published near-tie);
  open_soil's tuning criterion (issue 3: threshold metric on 4-12-row classes, probabilities used).
* If the curator takes the marker on both batch peers, a sentence in selection.md (labels from a cross-match with
  external catalogues, used to classify the unmatched sources, take the marker) would cover fermi and chandra later.

</details>

<details><summary>Claim audit</summary>

**Claim auditor: `alerce_ztf_light_curve_classes`**

Verdict: the data claims hold. One claim is refuted at Should level: the metric reason does not deal with MET-5. The paper does tune by one criterion. Four small text claims are wrong. No leak, copy or split defect turned up. I also covered the verifier's role: the counts, files, licence and md5 were re-checked against the source.

Tests ran on the shipped participant kit (`data.parquet`, `splits.parquet`, `score.py`), the raw Zenodo files, the source training notebook and the paper (arXiv 2008.03311v2, HTML).

**Claims table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 23 | Fallback `log_loss`: the paper reports macro P/R/F1 side by side; macro recall is a threshold metric with no fixed decision | `metric` reason | Read paper Sec. 4 and MET-5 | **refuted (reasoning incomplete)** | The paper picks hyper-parameters "with k=5 folds and using the 'macro-recall' as target score". MET-5 counts the tuning criterion as a deliberate choice (open_soil_spectral_library precedent). The decision is the argmax of the balanced RF, a fixed rule with no threshold to pick | MET-5, MET-6, MET-8 |
| 3, 11, 13 | 123,496 labelled ids, all in the 868,371-row features file, one row each | task_summary, curation_comments | Count raw files | holds | labels 123,496 unique oids; features 868,371 unique; 123,496 of 123,496 found | PROV-13 |
| 4, 19 | 15 bottom-level classes | task_summary | value_counts | holds | E 37,901 ... SLSN 24; 15 classes | USE-5 |
| 5, 14 | The paper's 152 features: the notebook drops 29 columns + `Mean_1/2`; galactic coordinates are features | curation_comments | Notebook `rm_nd_cols`; column count | holds | 184 columns − oid − 29 − 2 = 152 shipped; the paper says "a total of 152 features" incl. `gal_b`, `gal_l` | PROV-8 |
| 14 (detail) | "the mean, minimum and first magnitudes, which the paper leaves out so the model does not learn the magnitude distribution of each class's catalogues" | dataset.py comment, curation_comments | Paper text | **refuted (wording)** | The paper gives that reason only for the mean magnitude. The notebook drops min/first with no stated reason | writing |
| 12 | ≥ 6 detections in g or r | curation_comments | `n_det_1/2` of labelled rows | holds | 0 rows with < 6 in both bands | USE-3 |
| 15 | Empty cells 2%–39% per feature | curation_comments | Missing share per shipped feature | **refuted (minor)** | Range 0%–39.2%; 11 features are never missing (`Power_rate_*`, `gal_l`, `gal_b`, ...) | writing |
| 15 | -999 placeholders: non-detection columns 4–31 per column, `sgscore1` 3, set missing; no others | curation_comments | Raw ≤ −100 and == −999 per column; shipped after `_clean` | holds | Raw: non-detection columns 4–31, `sgscore1` 3; shipped: 0 cells == −999. Remaining ≤ −100 values sit only in `MHPS_ratio_1/2` (337/945). These are real numeric outputs, not placeholders: continuous values, 85–93% LPV, made by the same code for unlabelled sources. `Harmonics_mag_*` reaches ≥ 1e5 in about 4,000 rows (fit blow-ups that follow the class shares). Information only | CLEAN, LEAK-39 |
| 16, 21 | 6,034 pairs within 1.5″ (11,686 ids); 6,042 within 5″; 99.95% same class; 3 differ (2 E/RRL, 1 AGN/Blazar); 117,590 groups, 111,810 singletons, 5,780 multi, max 4, 3 two-class | curation_comments, grouping | KD-tree on raw ra/dec; shipped groups | holds | Exactly as claimed (1.0″: 6,016; 3″: 6,038; 5″: 6,042). 98.3% of pairs share the catalogue and its id | LEAK-16..21, 42..44 |
| 16 | The twin id does not help (0.209 grouped vs 0.209 by id) | curation_comments | Not re-run | untested | Builder's experiments2; group probe gap −0.003 agrees | — |
| 17a | Default LightGBM diverges (3.0 / 0.85); hessian floor 1 gives 0.21 / 0.94 | curation_comments | Refit on split r0f0 | holds | default 3.004 / acc 0.854; floor 1: 0.213 / 0.941 | — |
| 17b | Galactic coordinates alone 1.21 vs 1.73 dummy; without them 0.220 vs 0.209 | curation_comments | Refit on r0f0 | holds | gal only 1.206; without 0.224 vs 0.213; dummy 1.728 | — |
| 17b (mechanism) | "the stars' catalogues cover their own parts of the sky" | curation_comments | Crosstab catalogue × class, dec range | holds (partly) | CRTSsouth only dec < −20; GAIADR2VS gives only LPV/RRL; `Periodic-Other` comes only from CRTS (1,255 of 1,256) | — |
| 8, 17 | Labelled set not brighter; off the plane; longer light curves; adversarial AUC 0.95/0.92; class shares differ | fit_reason, curation_comments | the builder's selection measurement re-read against the paper | holds | Median r 16.55 vs 16.23 (fainter); \|b\| 30.3 vs 6.8; g detections 25 vs 13. The paper (Sec. 5.3.2) says unlabelled candidates are "similar or fainter" | SEL, USE-8 |
| 18 | The paper's GBM bottom macro F1 0.71 vs 0.59 | curation_comments | Paper | holds, not like for like | GBM 0.71 is one 80/20 split; BRF 0.59 is a mean over 20 splits; the deployed BRF on one split is 0.61. The paper still picks the BRF as "less biased towards the most populated classes" | SEL-12 |
| 21 | The paper split ids at random 80/20, stratified | grouping | Paper and notebook | holds | `train_test_split(test_size=0.2, stratify=Y_original)` | — |
| 22 | Grouped 3-fold, stratified, star on one side | splits_comment | Group overlap per fold | holds | 9 splits (3×3), 0 shared groups, 0 shared rows, 15 classes in every test fold | SPLIT |
| — | Smallest class per test fold 8 rows | builder report checklist | Count SLSN per test fold | **refuted (minor)** | 4 to 12 (r1f2: 4; r2f2: 6). Stratification of a group split is not exact for 24 rows. Log loss still computes | TP, MET-2 |
| MET-2 | Metric computable on every fold | — | Dummy (training class shares) through `score.py` | holds | 1.723–1.737 on all 9 splits | MET-2 |
| 25 | Id years ZTF17 12,234 / 18 79,917 / 19 25,529 / 20 5,816 | record | Count oid prefixes | holds | exact | — |
| 9, 10 | Zenodo 4279623, CC BY 4.0, 1.12 GB, md5 f0c8…e4 | sources, download | Zenodo API | holds | `cc-by-4.0`, 1,121,636,335 bytes, `md5:f0c8c47fb530613718a3cf0c4678a3e4`, published 2020-11-18 | PROV-8, EV-4 |
| 23 (detail) | Values in "Table 4"; abstract 0.57 / 0.76 | metric reason | Paper | holds (abstract); table number untested | Abstract: 0.57 and 0.76; Sec. 6.1 adds F1 0.59. My text extraction did not show table numbers | — |
| implicit | No copies across the split | — | Exact duplicate feature vectors (rounded 1e-6) | holds | 0 duplicate rows | LEAK-16 |
| implicit | Features known at the prediction point | — | Reasoning | holds, with a gap for transients | Every feature comes from the light curve at the 9 June 2020 cut. For the 1,718 supernovae (TNS labels) that cut holds the full rise and fall. The broker sees a partial curve when it decides on a live transient. This sits inside the existing "not tested: sources found later" note | USE-3 |
| implicit | `rb`/`sgscore1` are not proxies of the label set | — | Drop both, refit r0f0 | holds | 0.217 vs 0.213 | LEAK-4 |

**Refuted and untested, ranked**

1. **Metric reason skips MET-5's tuning criterion (Should).** The paper reports P/R/F1 side by side. It also names one criterion it selects models by: macro recall, 5-fold CV. MET-5 calls that a deliberate choice, and open_soil_spectral_library kept a source's tuning criterion on exactly that ground. The MET-6 argument ("no fixed decision") is weak here. The BRF predicts the argmax and the Explorer shows that class. Multiclass argmax has no 0.5-style threshold to pick. What changes: macro recall (`balanced_accuracy`) weights the 15 classes equally. That is the paper's stated intent (balanced RF, "less biased towards the most populated classes"). `log_loss` weights by row, and E, RRL and QSO are 78% of the rows. On one split, LightGBM scores log loss 0.213 and balanced accuracy 0.684, so the two metrics measure different things here. Against B: SLSN has 4–12 test rows per fold, so its recall moves in steps of 0.08–0.25, and the broker also publishes probabilities that people threshold for samples (MET-8).
   - Options: **A** keep `log_loss` and rewrite the reason to say why the tuning criterion is not taken (the probabilities are used for samples, small classes make recall coarse, MET-8). **B** declare `balanced_accuracy`, origin `source` (MET-5, open_soil precedent).
   - Recommendation: B, weakly. It is the source's one named criterion, and a fixed argmax decision meets MET-6. A is defensible only if the reason is rewritten as in A. The curator decides.
2. **Magnitude-exclusion reason over-attributed (writing).** The comment and `curation_comments` say the paper drops the mean, minimum and first magnitudes to avoid learning catalogue magnitude distributions. The paper says this only for the mean magnitude. Remedy: "the mean magnitude, which the paper leaves out so ... (Sec. 3); the minimum and first magnitudes, which the notebook drops with it".
3. **"2% to 39% of the objects per feature" (writing).** 11 features are never missing. Remedy: "up to 39%".
4. **"0.71 against 0.59" (writing).** The numbers are correct, but the GBM figure is one split and the BRF figure is a 20-split mean (the deployed BRF on one split is 0.61). Remedy: add "on one split" or quote 0.61.
5. **Builder checklist "smallest class in a test fold 8 rows".** It is 4 (SLSN, repeat 1 fold 2). The builder report is the only place it appears, so nothing in the repository changes. The curator should know SLSN folds are this thin under either metric.
6. **Untested:** the "Table 4" number; the twin-id experiment (not re-run; the group probe agrees); the "~1e-5 deg" coordinate agreement of pairs.

Information only, no change proposed: `Periodic-Other` comes only from CRTS, while the broker predicts it for 32% of the unlabelled stream. QSO/AGN/Blazar are separated by catalogue (MILLIQUAS, Oh2015, RomaBZCAT). Both points support issue 1 (`Selection Bias`) of the builder's draft and issue 2's footprint mechanism. Band missingness follows class (g band empty for 35% of YSO and 32% of SNIbc against 4% of RRL). That is physical (red or short-lived sources), and the leak probe's missing-indicator AUC is ≤ 0.63.

</details>

<details><summary>Column audit</summary>

**Column audit: `alerce_ztf_light_curve_classes`**

**Verdict:** no leak. The 152 features are the paper's feature set. Each is computed from the ZTF light curve or the alert at the 9 June 2020 cut, or read from a survey older than the cut (AllWISE, Pan-STARRS1). The broker holds every one of them for an unlabelled source. No feature is the field that set a label. Four findings need a curator decision; none blocks shipping.

Prediction point (definition): a ZTF source with at least six detections, light curve read on 9 June 2020, not listed in any catalogue; the broker assigns a class. Source of the feature meanings: Sanchez-Saez et al. (2021), Sec. 3 and Tables 2-3 (arXiv 2008.03311v2). Models: LightGBM with `min_sum_hessian_in_leaf=1`, repeat 0 of the shipped splits (3 grouped folds), out-of-fold log loss. Baseline with all 152 features: 0.2092.

**Files**

The Zenodo tar holds three CSVs. The definition reads the labelled set and the features file. It leaves out the third file, the classifier's outputs for the 744,875 unlabelled sources, and gives a reason: it is model output with no label. No other file exists, so no file is missing.

**Columns, by block**

| Columns | Meaning (paper) | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| Variability statistics per band (`Amplitude`, `AndersonDarling`, `Autocor_length`, `Beyond1Std`, `Con`, `Eta_e`, `ExcessVar`, `Gskew`, `LinearTrend`, `MaxSlope`, `Meanvariance`, `MedianAbsDev`, `MedianBRP`, `PairSlopeTrend`, `PercentAmplitude`, `Q31`, `Rcs`, `Skew`, `SmallKurtosis`, `Std`, `StetsonK`, `Pvar`, `delta_mag_fid`; `_1` = g, `_2` = r) | statistics of the difference-flux light curve | yes, from the light curve at the cut | float. Missing 7.5% (g) and 16% (r) where a band has fewer than 6 detections. Grids (`PairSlopeTrend` in steps of 1/30, `Autocor_length` integer) are definitional. | fine | USE-3 |
| Damped random walk and structure function (`GP_DRW_sigma/tau`, `IAR_phi`, `SF_ML_amplitude/gamma`, `ExcessVar`) | stochastic-variability fits | yes | float. `SF_ML_*` sit at the fit's lower bound, -0.5, in 12-13% of rows: 50% of QSO and 17% of AGN, 1-3% of the other classes. `IAR_phi` sits at bound 0 or 1. Up to 1,091 rows have `GP_DRW_tau` at 1e3 or more. | fine: fit bounds of the same code for every source, and an unlabelled QSO hits them the same way | LEAK-39 (not met) |
| Mexican-hat power spectrum (`MHPS_low/high/ratio`) | variance at long and short time scales | yes | float. `MHPS_ratio` spans -1e14 to 1e17. Negative values in 1.2% (g) of rows, a ratio of two noise-subtracted variances. | fine (scale), see problem 4 | CLEAN-11 |
| Period block (`Multiband_period`, `Period_fit`, `delta_period`, `Power_rate_*`, `Psi_CS`, `Psi_eta`, `Harmonics_mag_1..7`, `Harmonics_phase_2..7`, `Harmonics_mse`) | multiband periodogram, its power at period ratios, folded-curve statistics, 7-harmonic fit | yes | float. In 12.8% of rows `Harmonics_mag_1_1` exceeds 100 mag, up to 2e13, at short trial periods (median 0.69 d). `Power_rate_2/3/4` equal 1 together in 4.1% of rows, at periods near 1 day (the daily alias). `Psi_CS` = 0.5 and `Psi_eta` = 4 together in 0.5%. | fine as published, see problem 4 | CLEAN-11 |
| Supernova parametric model (`SPM_A/beta/gamma/t0/tau_rise/tau_fall/chi`) | Villar-style SN light-curve fit | yes | float. Values at the fit bounds (1, 100, ±50) for every class. `SPM_chi` exceeds 1e3 in 5.6% of rows, mostly CEP/CV/LPV, where the model is a bad fit. | fine | LEAK-39 (not met) |
| Non-detections before the first detection (`n_non_det_before_fid`, `dmag_first_det_fid`, `dmag_non_det_fid`, `last/max/median_diffmaglim_before_fid`) | depth and count of upper limits before the first alert | yes | float. Missing 31-39% where no limit precedes the first detection, more often for sources found at survey start (RRL 56%). The builder already set the -999 limits to missing: 0 values at or below -99 remain (4-31 per column in raw). | fine | CLEAN-10 (done) |
| Non-detections after the first detection (`n_non_det_after_fid`, `max/median_diffmaglim_after_fid`) | count and depth of upper limits since the first alert, up to the cut | yes, at the cut | float, no placeholders | fine, but the text needs a fix (problem 3) | LEAK-10 (not met), writing |
| ZTF colours (`g-r_max`, `g-r_mean`, `g-r_max_corr`, `g-r_mean_corr`) | colours from the difference and the corrected light curves | yes | float. `_corr` is missing 74% for SNII and 3-10% overall, because it exists only when the alert sits on a reference source (distnr < 1.4"). That is physical: a SN is offset from its host. | fine | USE-3 |
| AllWISE colours (`W1-W2`, `W2-W3`, `r-W3`, `r-W2`, `g-W3`, `g-W2`) | colours from the AllWISE counterpart (2" match) and ZTF | yes: AllWISE (2013) predates ZTF | float. Missing 69-89% for SNe (no IR counterpart at the transient). | fine, not a labelling criterion (problem 2) | LEAK-4/SEL-5 tested |
| `sgscore1` | Pan-STARRS1 star/galaxy score of the nearest source | yes (PS1 catalogue of 2018) | float. The builder set -999 to missing for 3 rows. **0.5 is a spike:** 7,378 rows (6.0%) against 0.12% in 0.49-0.51 without 0.5. It reaches LPV 38%, SNII 31%, SNIbc 30%, SNIa 22%, CEP 15%, under 2% for QSO/AGN. | proxy value, see problem 1; also the AGN/QSO morphology (problem 2) | CLEAN-10 |
| `rb` | median real-bogus score of the alerts | yes | float, no placeholders | fine | USE-3 |
| `positive_fraction` | share of detections brighter than the template | yes | float | fine | USE-3 |
| `gal_l`, `gal_b` | galactic coordinates | yes (position) | float | kept as in the source; part of the signal is catalogue footprint (problem 2) | LEAK-37, SEL bias |
| `sky_object` | group id (ZTF ids within 1.5") | n/a | categorical, split metadata, not a feature | fine | LEAK-33 |
| `classALeRCE` | catalogue class, 15 levels | target | categorical | fine | USE-5 |

Dropped columns, checked: `oid`, `ra`, `dec`, `source` and `id_source` are the labelling catalogue's name and id, a direct proxy of the class (the crosstab is near one-to-one), so dropping them is right. The source dropped `n_det`, `n_pos/neg`, `first/mean/min_mag`, `W1..W4` magnitudes, `iqr`, `delta_mjd_fid`, `last_mjd_before_fid`, `MHPS_non_zero`, `MHPS_PN_flag`, `MHAOV_Period`, `g-r_ml` and `Mean`. No feature is computed after the cut: every feature comes from the 20200609 features file or a survey older than ZTF, and the raw has no per-object date beyond the id year. Dtype probe: 0 of 152 flagged, and I agree. Not temporal, so no missing-by-period check applies.

**Problems, ranked**

**1. `sgscore1` = 0.5 is a "no score" code, not a 50% star probability (CLEAN-10, Should)**

- **Evidence:** 6.0% of rows are exactly 0.5, against 0.12% in the band around it. The code clusters in classes PS1 cannot score: bright saturated LPV and Cepheids (38%, 15%), and SNe whose nearest PS1 source is ambiguous (22-31%).
- **Effect:** it is not a leak, because an unlabelled source gets the same code. But a model reads 0.5 as "as likely star as galaxy", which sits between the QSO (median 0.99) and AGN (0.07-0.41) values the feature exists to separate. A tree splits it off. A linear or kNN model is misled.
- **Remedy (mildest):** set `sgscore1 == 0.5` to missing, as for -999. The missingness keeps the information.
- **Open point:** the score's documentation (Tachibana & Miller 2018) should be read to confirm the meaning of 0.5 before acting. The spike alone shows it is a code, but not what it stands for.
- **Decision:** set to missing, or keep with a note?

**2. Features that touch the labelling: measured, none circular (LEAK-4 / SEL-5, Must, test result)**

The prompt's concern: the features would re-derive the catalogues' labels.

| Test | Result |
|---|---|
| `sgscore1` alone, QSO vs AGN (MILLIQUAS Q vs A is host-dominated vs core-dominated, i.e. morphology) | ROC AUC 0.914. AGN from Oh2015 (SDSS galaxies) median score 0.07, MILLIQUAS A 0.41, QSO 0.99 |
| drop `sgscore1` | log loss 0.2134 vs 0.2092; AGN recall 0.70 vs 0.74 |
| `W1-W2` alone, QSO vs rest | AUC 0.985 |
| `W1-W2` / `W2-W3` alone, YSO vs rest (SIMBAD YSOs may include IR-selected candidates) | AUC 0.67 / 0.55 |
| drop the six WISE colours | 0.2451 vs 0.2092 (Blazar recall 0.41 vs 0.57) |

- **QSO and AGN:** `sgscore1` measures the property that splits these two classes, but from another survey (PS1, not SDSS), and the rest of the features still separate them. Per LEAK-37 and SEL-5 it stays; it is not a rule the label is read from.
- **QSO and WISE:** `W1-W2` is the standard IR quasar colour. ALeRCE used MILLIQUAS's confirmed classes (Q, A, B; paper Table 1), not its photometric candidates. I did not open MILLIQUAS's documentation in this run, so whether any of those confirmed labels were picked by WISE colour is not tested. The 0.985 AUC is physics unless that turns out to be so.
- **YSO:** the colours separate YSO weakly, so even if SIMBAD includes IR-selected YSO candidates, the colours do not re-derive the label.
- **Verdict:** no change.

**3. The note on dropped columns over-generalises; `n_non_det_after_fid` carries part of the time span (writing; LEAK-10 not met)**

- **The note:** `curation_comments` says the time span, `n_det` and absolute MJD are left out because they "depend on when ZTF found the source and on the date of the data cut".
- **The kept counts:** the six `*_after_fid` columns depend on the same two dates. `n_non_det_after_fid` has Spearman 0.53/0.55 with the dropped `delta_mjd_fid` and -0.57 with `last_mjd_before_fid`.
- **SNe:** they have 3-4 non-detections after the first alert, against 17-41 for the other classes. Alerts stop once a transient fades, and non-detections arrive only in the alerts' 30-day history.
- **Worth:** dropping the six columns moves log loss from 0.2092 to 0.2121. That is small, and it is all signal the broker holds at the cut, so no leak.
- **Remedy:** text only. Say the source dropped those columns, and that the after-first-detection counts it keeps carry part of the same timing.

**4. Impossible magnitudes from degenerate fits kept as published (CLEAN-11, Should; question)**

- **Evidence:** in 12.8% of rows `Harmonics_mag_1_1` exceeds 100 mag (up to 2e13), across all classes (3.7%-38%). `MHPS_ratio` reaches ±1e14-1e17, `SPM_chi` exceeds 1e3 in 5.6% of rows, and `GP_DRW_tau` exceeds 1e4 in 0.04%.
- **Cause:** the source's feature code gives the same output for an unlabelled source, so this is no class-specific recording (LEAK-39 not met), and the source's random forest uses them as they are.
- **Effect:** none for trees. Linear and NN models need the benchmark's scaling.
- **Recommendation:** keep as published (CLEAN-2: leave scaling to the pipeline), with one line in `curation_comments` naming the blow-ups.
- **Decision:** a curator who prefers CLEAN-11 could set harmonic amplitudes above, say, 10 mag to missing. That would be a judgement on a fit failure, not a fix to a recording error.

**5. Galactic coordinates: most of the gain is physical, a small part is catalogue footprint (selection; no rule broken)**

| Position features | log loss | bal. acc. | YSO recall |
|---|---|---|---|
| `gal_l` + `gal_b` (shipped) | 0.2092 | 0.672 | 0.86 |
| \|b\| only | 0.2109 | 0.669 | 0.83 |
| `gal_b` only (no `gal_l`) | 0.2127 | 0.673 | 0.83 |
| none | 0.2202 | 0.664 | 0.78 |

- **Footprint:** within one class, position tells which catalogue labelled the source. E: 0.937 accuracy against a majority share of 0.731. CEP: 0.932 against 0.654. RRL: 0.635 against 0.597. LPV, AGN and Blazar show none.
- **Physics:** \|b\| alone (disc vs halo vs extragalactic) recovers 0.0093 of the 0.0110 gain.
- **Bound:** at most about 0.0017 is longitude-specific, which is where the footprint can sit.
- **Recommendation:** this supports the builder's issue 2 option A (keep, as in the source). If the curator wants no footprint at all, replacing both columns with \|b\| is the milder remedy than dropping both: it keeps 85% of the gain.

</details>

<details><summary>Split audit</summary>

**Split auditor: `alerce_ztf_light_curve_classes`**

**Verdict: right with notes.** The grouped fill-in split (`L-FILL.unit`, `RetrospectiveFillIn`, grouped by
`sky_object`) is the leaf I reach from the record, the stricter twin of the source's own split, and holds under sky
blocks. The notes: young stellar objects cluster in star-forming regions (a hidden spatial group for one class), the
forward test by id year mostly measures a shift in the class mix, and the time-basis line should carry what was measured.

**Tree walk (SPLIT-36)**

| Question | Answer | Evidence |
|---|---|---|
| Collection type | `Survey` (ZTF's own sources, labelled by catalogue cross-match) | record |
| [SUR.meets] | sources the survey observed but no catalogue labels, at the same data cut → Fill-in step | the paper classifies the 744,875 unlabelled sources of the same 9 June 2020 features file |
| [FILL.later] | **no**: the unlabelled sources are not later | first-alert year from the id: ZTF20 is 1.2% of the unlabelled vs 4.7% of the labelled; ZTF19 14.7% vs 20.7%. Catalogue labels mostly predate ZTF (only TNS supernovae, 1,793 rows, arrive after detection) |
| [FILL.scattered] | **scattered** | 88% of unlabelled sources have a labelled source within 0.5 deg, 99.4% within 1 deg; tiles of ~33 sq deg with no labelled source hold 0.0003% of them |
| [FILL.units] | yes: one star has 2-4 ZTF ids (5,780 groups, 11,686 rows) and the use case meets new stars | builder's pair check, 99.95% same class |
| Leaf | **`L-FILL.unit`**, the leaf the definition names | |

Not tested, and the time basis says so: sources ZTF finds after the cut (the broker's live stream). That is a forward
use the data cannot replay, since every feature is read at one cut.

**Source's split**

The source's training notebook (`training.ipynb`) splits by id at random: `train_test_split(..., test_size=0.2,
stratify=Y_original)`, one 80/20 split. Ours is the same draw with the ids of one star kept together, in 3x3 folds
(SPLIT-24). The guard costs nothing (builder: 0.2094 by id vs 0.2090 grouped), so this is the source's task
with a guard added. That fits the rule to take the source task first.

**Sky-region clustering (catalogue fields)**

Nearest labelled neighbour in another `sky_object`, class and catalogue agreement (chance 0.22 for both):

| Separation | rows | same class | same catalogue |
|---|---|---|---|
| < 1 arcmin | 1,458 | 0.72 | 0.76 |
| 1-5 arcmin | 16,504 | 0.51 | 0.62 |
| 5-15 arcmin | 59,982 | 0.46 | 0.55 |
| 15-60 arcmin | 45,283 | 0.41 | 0.49 |

The broad agreement is the catalogue footprints (the majority class of each ~33 sq deg tile is right for 56% of rows,
against 31% globally). The close pairs are mostly young stellar objects: 540 of 541 YSO rows with a neighbour under
1 arcmin share the class, and 156 of the 1,740 YSOs sit in 20 clusters of 5 or more within 1 arcmin of each other
(star-forming regions; SIMBAD is their only catalogue).

LightGBM (`min_sum_hessian_in_leaf=1`, as the builder's experiments), 3 folds, one seed, log loss (lower is better):

| Split | all 152 features | without `gal_l`, `gal_b` | balanced accuracy (all) | YSO log loss |
|---|---|---|---|---|
| shipped, by `sky_object` (repeat 0) | 0.2124 | 0.2223 | 0.678 | 0.52 |
| grouped by 1-degree cell (35,912 cells) | 0.2129 | n/a | n/a | 0.70 |
| grouped by ~33 sq deg tile (556 tiles) | 0.2197 | 0.2278 | 0.660 | 0.91 |
| grouped by 60-degree longitude sector (6, folds 18-54% test) | 0.2471 | 0.2598 | 0.646 | n/a |

The tile split costs 0.007 in log loss. About 0.0055 of that is the YSOs alone: 1.4% of the rows, whose log loss
goes from 0.52 to 0.91. Every other class moves by less than 0.1, except the tiny SLSN (24 rows) and SNIbc classes.
The sector split's folds are very unequal, so its 0.247 mixes the training size with the sky shift. Treat it as a
stress test only.

Reading: under fill-in the broker classifies unlabelled sources inside the same sky, so a test YSO whose neighbour in
Taurus is in training is what the use case meets. The sky-block split answers a different question (a region with no
labels), and 0.0003% of the unlabelled sources live in such a region. The real gap is density: 54% of the unlabelled
sources sit in tiles where labelled sources are under 5% of all sources (the galactic plane). That is draft issue 1's
`Selection Bias`, not a split question.

**Forward by id year (draft issue 3)**

The id year is the year of first alert and decides the class mix, not a time of prediction:

| Id year | rows | largest classes |
|---|---|---|
| ZTF17 | 12,234 | E 53%, RRL 32% |
| ZTF18 | 79,917 | E 35%, RRL 29%, LPV 15%, QSO 11% |
| ZTF19 | 25,529 | QSO 50%, RRL 20%, E 12% |
| ZTF20 | 5,816 | QSO 85%, SNIa 5% |

A forward split would test a fold that is mostly quasars on a training side that is mostly periodic stars. The
builder's contemporaneous control removes that mix and leaves +6% (ZTF19, 0.293 vs 0.276) and +2% (ZTF20). That is
a reading on two periods, so SPLIT-32 counts it as partial (it asks for the newest three; ZTF18 is the third). I
agree with recommendation A.

**Problems, ranked**

1. **YSO spatial clusters (weigh; LEAK-42/43, SPLIT-24).** A hidden group for one class: the link is far above chance
   (540/541 same class under 1 arcmin), the label travels with it, and it is worth 0.4 in YSO log loss under sky
   tiles. It is not a leak for the fill-in use case, since unlabelled YSOs in the same regions get the same help.
   - Options: A, keep the split and add one sentence to the `splits_comment` (mildest; my recommendation). B, group
     by 1-degree cell (cost 0.0005 overall, YSO 0.52 → 0.70), which tests YSOs outside known star-forming fields.
     B departs from the use case for 1.4% of the rows.
2. **Time basis omits the measured reading (writing, SPLIT-32).** The line says what is not tested but not that the
   unlabelled sources are not later (ZTF20 1.2% vs 4.7%) nor the forward vs contemporaneous numbers. Remedy: add one
   clause with both numbers, and call the year reading partial (two periods).
3. **Draft issue 3's option B (information).** Its con should say the id year moves the class mix several-fold (table
   above), so a forward split mostly tests the class shift.

The grouping key itself is correct. `sky_object` is rebuilt exactly from positions at 1.5 arcsec, a true unit (one
star), not a similarity cluster. The 5-arcsec check (6,042 vs 6,034 pairs) shows the radius does not matter. The
`groups_labels_constant` warning (3 catalogue disagreements) is inherent to per-id cross-matching. Accept it as
proposed.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: `alerce_ztf_light_curve_classes`**

Role: an astronomer at an alert broker (ALeRCE) who classifies new ZTF variable sources and builds samples from the
classes for follow-up and catalogues.

**Fit: approximate (agree with the definition).** These are the broker's own training rows, features and classes, so
the task is the one I run. But a test row is a catalogued, well-sampled, off-plane source, and the sources I actually
classify are not like that. The bigger gap is light-curve length, not sky position.

**1. Do I have these inputs when I classify?**

* Yes, all 152. The variability, period and SN-model fits come from the alert light curve. The colours come from ZTF
  and the AllWISE cross-match, `sgscore1` from Pan-STARRS, `rb` from the alerts, and `gal_l`/`gal_b` from the position.
  Each is in the broker's database when the classifier runs (USE-3, USE-6).
* Galactic coordinates: I always have them and they are real physics (quasars avoid the disc, YSOs and LPVs sit in it).
  They are not harder at low latitude in this data: the |b| < 10 deg rows score log loss 0.147 against 0.222 off the
  plane (table B). I keep them, as the builder recommends in issue 2 (A).
* I always have the detection count and the time span, but they are dropped because they depend on the data cut. That
  is the source's choice and I agree with it: a model should not learn "long light curve = catalogued class".
* Nothing the actor lacks is in the features. The catalogue name (`source`) is correctly dropped.

**2. Is the target what I act on?**

* Mostly. I act on the bottom-level class probabilities. In the explorer and API we query "class X with probability
  above p" to build samples (AGN/QSO candidates, periodic-variable catalogues). That is a probability per class, not
  one hard label.
* The label is a catalogue cross-match. It is a proxy for the true class, with each catalogue's own purity. It is
  still the standard ground truth of the field (USE-5 holds).
* The supernova classes are not a follow-up decision. The labelled SNe have their full light curves at the June 2020
  cut, while follow-up is decided within days of discovery, with a few detections and by the broker's stamp and early
  classifiers. The `use_case` text "astronomers pick follow-up targets" overstates this classifier's role. Its real
  uses are sample building and the class of variable and stochastic sources (77% of the labelled set is E, RRL or QSO).

**3. Does a row match my decision, and is the test data what I face?**

One row is one ZTF id classified once, which matches what I do (the broker classifies each id). The test rows are
not what I face. Measured with the shipped scheme (LightGBM with the hessian floor, grouped 3-fold on `sky_object`,
one seed):

**A. Class mix.** The labelled set is 31% E, 26% RRL and 21% QSO. The broker's predicted stream is 32%
Periodic-Other, 20% LPV, 11% YSO, 4% RRL and 3% QSO (builder's selection measurement). Periodic-Other is 1% of the
labelled rows, and the honest model recalls only 0.31 of them. Re-weighting the test rows to the stream's mix moves
the log loss from 0.209 to 1.125. Re-weighting the probabilities to the stream's prior as well brings it back to
0.488. So the shipped probabilities are calibrated to a class prior I never meet.

**B. Light-curve length.** This is the gap that matters most. The median unlabelled source has 13 g detections; the
median labelled source has 25.

| Subset of the labelled rows | n | log loss | accuracy |
|---|---|---|---|
| ≤ 13 detections (max of g, r) | 30,142 | 0.329 | 0.908 |
| > 13 detections | 93,354 | 0.170 | 0.952 |
| \|b\| < 10 deg | 21,883 | 0.147 | 0.962 |
| \|b\| ≥ 10 deg | 101,613 | 0.222 | 0.936 |

| Class recall, honest model | ≤ 13 det | > 13 det |
|---|---|---|
| DSCT | 0.08 | 0.73 |
| CEP | 0.11 | 0.56 |
| Periodic-Other | 0.14 | 0.42 |
| Blazar | 0.35 | 0.62 |
| CV/Nova | 0.52 | 0.77 |
| RRL | 0.90 | 0.98 |

The periodic classes fall apart on short light curves, because the period cannot be measured. Most of the stream is
short light curves, so benchmark scores are optimistic for my use. This is a statement about the absolute level.
Whether it changes which method ranks first is not tested here.

**C. Time.** Every feature is read at one data cut (9 June 2020). That matches the paper's batch classification of the
same period, so I agree with `L-FILL.unit` (builder's issue 3 A).

**4. Would I use this model?**

Yes, for sample building, after re-weighting to the stream's prior. I would trust it for E, LPV, RRL, QSO and SNIa
(recall ≥ 0.95). I would not trust it for DSCT, CEP or Periodic-Other on short light curves. SNIbc (recall 0.04) and
SLSN (24 objects in total; at most 8 in a test fold) are too small to score anything. What would make me trust a
benchmark result is a stable ranking of methods on the minority classes, which is where the classes differ.

**5. Does `log_loss` score my decision?**

**Partly.** Log loss weights classes by the labelled mix: E, RRL and QSO (78% of the rows) dominate it, and the classes
I care about most in the stream count very little. The paper tunes by macro recall for that reason, and uses a
balanced random forest. I measured whether the choice changes the winner on the same folds:

| Model | log loss | macro recall | macro F1 | macro OvR AUC | stream-mix log loss |
|---|---|---|---|---|---|
| LightGBM, class-balanced | **0.202** | **0.728** | **0.745** | 0.9886 | **0.694** |
| LightGBM | 0.209 | 0.673 | 0.718 | **0.9898** | 1.125 |
| random forest | 0.287 | 0.572 | 0.627 | 0.9867 | 1.204 |
| random forest, class-balanced | 0.301 | 0.566 | 0.623 | 0.9875 | 1.287 |
| class shares | 1.729 | 0.067 | 0.031 | 0.500 | 3.125 |

* Log loss, macro recall and the stream-weighted log loss rank the four models the same way. Declared log loss
  therefore picks the model the paper's criterion would pick.
* Log loss compresses the gap that matters to me. Balanced against plain LightGBM differ by 0.007 in log loss, but by
  0.055 in macro recall and by 0.43 in stream-mix log loss.
* Macro OvR ROC AUC sits at the ceiling (0.987 to 0.990) and orders the models differently, so it is no better.
* Class-balanced log loss is dominated by SLSN and SNIbc (24 and 94 objects), so it is too noisy to recommend.
* The metric I would pick myself: macro recall, the paper's tuning criterion. It is prior-invariant, which suits a
  stream whose mix differs several-fold. But it is a threshold metric whose decision the paper never fixes (argmax),
  so MET-6 and MET-8 point to the fallback. My measurement shows the fallback ranks the same way here (MET-1, MET-10:
  resolution, ceiling).
* Verdict: keep `log_loss`. Add one sentence to the metric reason saying it weights classes by the catalogue mix, not
  the stream's, and that it ranked these four models the same as macro recall.

**Gaps between the dataset and the real decision, ranked**

1. **Short light curves under-represented** (median 25 against 13 g detections). Log loss doubles (0.17 → 0.33) on
   the labelled rows that look like the stream, and the pulsator classes collapse. This is the main reason the fit
   is approximate, and `fit_reason` already names it ("longer light curves").
2. **Class mix and prior** (Periodic-Other 1% against 32%, YSO 1.4% against 11%, RRL 26% against 4%). Probabilities are
   calibrated to the catalogue prior, and stream-weighted log loss is 1.13 against 0.21. I support the builder's issue 1
   (B): add the `Selection Bias` marker. The data I want to evaluate on (unlabelled stream sources) is not the data
   that ships.
3. **SN classes are not the follow-up decision.** They are scored on full light curves at the cut, not at discovery.
   This is small in rows (1.4%), but the use-case text implies otherwise.
4. **Catalogue labels as truth.** Each catalogue has its own purity; this is accepted practice in the field and no
   reason to change the task.

**What an expert would change**

* Reword `use_case`: "...classifies every ZTF source with at least six detections; astronomers select samples of
  variable stars, AGN and quasars from the class probabilities". Drop "pick follow-up targets", which belongs to the
  early and stamp classifiers.
* Add `Selection Bias` to the record (builder issue 1 B), with the detection-count table above as the evidence.
* Keep `gal_l` and `gal_b` (issue 2 A) and keep the split (issue 3 A).
* Optionally, one sentence in the class-mix bullet: on sources with ≤ 13 detections, the stream's median, log loss is
  0.33 against 0.17.
* Lead for the data scout: Pavez-Herrera et al. (2025, arXiv:2503.19698) describe an expanded labelled set of 219,792
  sources with a TDE class. Whether it is public is not checked.

**Sources**

* Sánchez-Sáez et al. 2021, AJ 161, 141 (arXiv:2008.03311): BRF, two levels, macro precision/recall, ≥ 6 detections,
  868,371 sources classified at 2020-06-09.
* Pavez-Herrera et al. 2025, arXiv:2503.19698 (TDE expansion; 219,792 labelled sources; BRF).
* The builder's selection measurement (stream mix, detection counts, |b|).
* My run: LightGBM
  `min_sum_hessian_in_leaf=1`; RF with 300 trees and -999 fill as in the source; `StratifiedGroupKFold(3)` on
  `sky_object`, seed 0). The shipped `splits.parquet` row order does not match the definition's frame, so I used the
  same scheme on the definition's frame.
* Rules: USE-3, USE-5, USE-6, USE-8; MET-1, MET-5, MET-6, MET-8, MET-10.

</details>

<details><summary>Blind review</summary>

**Blind review: alerce_ztf_light_curve_classes**

Reviewer saw only the clean room (`data.parquet`, `task.md`) and the public sources (arXiv 2008.03311, Zenodo 4279623, arXiv 2503.19698).

**Verdict**

**Include with small changes**: a real, well-documented, non-trivial 15-class task (the ALeRCE light-curve classifier labeled set, CC BY 4.0) with the right grouping; the changes are to drop 3 objects with conflicting labels and to state the labeled-set bias and the rare-class noise.

**What the task is**

ALeRCE, a ZTF alert broker, classifies every ZTF object with at least 6 detections into 15 classes (SNIa/SNIbc/SNII/SLSN, QSO/AGN/Blazar/YSO/CV-Nova, LPV/E/DSCT/RRL/CEP/Periodic-Other). Astronomers use these classes to pick objects for spectroscopic follow-up and to build catalogues. This is a real, deployed use. The table matches the paper: 123,496 rows, the class counts in Table 1 exactly (E 37,901 ... SLSN 24), and 152 features plus target and group id.

**Experiments**

3-fold grouped CV by `sky_object` (StratifiedGroupKFold), all 123,496 rows.

| Model / features | acc | balanced acc | macro F1 | log loss |
|---|---|---|---|---|
| HGB, class_weight=balanced, all 152 | 0.914 | 0.735 | 0.697 | 0.281 |
| LightGBM lr 0.03, min_child 40, balanced, all | 0.942 | 0.714 | 0.744 | 0.206 |
| LightGBM defaults (lr 0.05, 63 leaves), all | 0.833 | 0.535 | 0.478 | 3.976 |
| HGB, same model, random (ungrouped) 3-fold | 0.909 | 0.737 | 0.689 | 0.297 |
| HGB, context only (colors, WISE, sgscore, rb, position; 14 cols) | 0.810 | 0.632 | 0.515 | 0.580 |
| HGB, light-curve features only | 0.847 | 0.644 | 0.582 | 0.489 |
| HGB, 7 features (2 periods, g-r, 2 WISE colors, gal_b, sgscore1) | 0.810 | 0.644 | 0.513 | 0.582 |
| HGB, missingness indicators only | 0.180 | 0.211 | 0.121 | 2.247 |

Per-class F1 (HGB grouped): LPV 0.99, RRL 0.95, QSO 0.94, E 0.93, SNIa 0.92, YSO 0.87, AGN 0.75, CV/Nova 0.74, SNII 0.72, DSCT 0.64, Blazar 0.64, CEP 0.54, Periodic-Other 0.38, SNIbc 0.25, SLSN 0.19. Paper (balanced hierarchical RF, 80/20 stratified): bottom-level macro precision 0.57, recall 0.76, F1 about 0.59.

Signal is strong, not trivial; light curve and context features each carry part of it and combine; missingness alone carries little. Fold spread is small (balanced acc 0.73-0.74).

**Concerns, most serious first**

1. **Labeled set is a biased, catalogue-defined sample (moderate; inherent).** Labels come from cross-matches with ASAS-SN, CRTS, LINEAR, Gaia DR2, TNS, MILLIQUAS, ROMABZCAT, Oh2015, SIMBAD and a CV compilation (paper Table 1). These catalogues have their own footprints and depth, so labeled objects are brighter and more nearby than the unlabeled ZTF stream; the paper itself excluded mean magnitude "to avoid ... any bias in the labeled set magnitude distribution" and says AGN/QSO results "are likely related with incorrect labels" (Appendix C.1, read via summary). A benchmark score measures agreement with catalogue labels on that sample, not deployment accuracy. Position (`gal_l`, `gal_b`) is an author feature and physically meaningful (Galactic plane vs extragalactic), but it can also pick up catalogue footprints; `gal_b` was 2nd in gain importance. Dropping position changed little (default-LGB run: macro F1 0.468 vs 0.478), so I would keep it. Change: state the bias in the README; no data change.

2. **Repeated objects and 3 conflicting labels (small).** 117,590 objects for 123,496 rows; 5,656 objects have 2 rows, 122 have 3, 2 have 4. Rows of one object differ in 138 of 152 columns on median and often have one band each, so they look like separate ZTF object ids (per field/filter) for the same source, not copies. Grouping by `sky_object` is the right answer; with only ~5% repeated objects, grouped and random CV give the same score (bacc 0.735 vs 0.737). Three objects carry two different classes: star_015756 (E and RRL), star_006194 (RRL and E, periods 0.285 vs 0.164 d), star_075450 (Blazar and AGN). Change: drop those 6 rows or keep one label per object; also no exact feature duplicates across objects and no shared positions (checked at 1e-4 deg).

3. **Very rare classes make macro metrics noisy (moderate for scoring).** SLSN has 24 rows, SNIbc 94, CEP 618; a 3-fold test fold holds ~8 SLSN. F1 for SLSN (0.19) and SNIbc (0.25) will swing between seeds and methods. Change: prefer log loss or a class-weighted metric as primary, and do not report per-class SLSN results; keeping 15 classes is fine because the source task defines them.

4. **Newer, larger labeled set exists (information).** arXiv 2503.19698 (ALeRCE TDE expansion, 2025) uses 219,792 labeled sources with 176 features and the same taxonomy plus TDE ("The labels we use here are identical to the ones used in the previous version, with the addition of the TDE subclass"; Blazar redefined to exclude FSRQs). I could not check whether that labeled set and its features are public. If it is, it is the better version of the same task (more transients: SNIa 2,914, SLSN 121). Change: check availability; otherwise keep the 2020 set.

5. **Features computed on full light curves to 2020-06-09 (small).** Transient features (SPM fit with rise and fall, `n_non_det_after_*`) use the whole light curve, so the task is "classify an object with its full history", not early alert classification. That is what the paper's classifier does, so it is honest for this use; just say so.

6. **Heavy-tailed features break default boosting (note, not a flaw).** `Harmonics_mag_*` reach thousands, `delta_period` 500, etc. Default LightGBM (lr 0.05, 63 leaves) diverged: log loss 3.98, balanced acc 0.535, worse than a 14-column context-only model. Tuned LightGBM and HGB are fine. This is a fair benchmark challenge, but expect unstable baselines; no change needed.

7. **Preparation (fine).** 152 float features, target categorical, group id categorical with anonymised names `star_*` for every class (including QSOs and SNe). Missing values are structural (band not observed, no non-detections before first detection: up to 39%) and left as NaN, which is right. No training weight column is defined. Anonymising the ZTF object id means a reader cannot look objects up; harmless for modelling.

**Could not check**

- Whether `sky_object` merges ZTF ids by position (I infer it from one-band rows and near-identical positions, e.g. star_015756 at 259.0474/72.4390 vs 259.0477/72.4390).
- Whether the 2025 labeled set is public.
- The labeled-set CSV in the 1.1 GB Zenodo archive (not downloaded), so I did not verify feature values against the source row by row.
- Appendix C/D of the 2021 paper verbatim (feature and label-bias details read via summary only).

</details>

<details><summary>Task gamer</summary>

**Task gamer: alerce_ztf_light_curve_classes**

**Verdict:** the task can barely be gamed. The only gain beyond noise comes from averaging predictions over rows of the same sky position in the test set. That gain is 0.006 log loss (about 3% of the score), and it uses group context the task forbids. Sky-neighbour labels, group size, formats and missingness add nothing beyond what an honest model already gets.

Setup: 123,496 rows, 117,590 `sky_object` groups (5,780 groups have 2-4 rows), 15 classes, log loss.

Honest model: LightGBM multiclass with 250 rounds, lr 0.08, 31 leaves, min_child_samples 40, L2 1 and max_bin 63. It did not diverge.

| Model | Mean log loss | Range | Splits |
|---|---|---|---|
| Honest LightGBM | 0.2100 | 0.2035-0.2212 | 9 |
| Class prior | 1.730 | — | 9 |
| Larger model (700 rounds, lr 0.04, 63 leaves) | 0.242 | — | 3 (r0) |

The larger model was worse, so it does not replace the baseline.

Noise: adding a random column moved the score by +0.0020, +0.0005 and -0.0007 on r0f0-f2. Gains under about 0.002 are noise.

**Exploits ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Average the predicted probabilities over test rows within 3.5" of each other (this rebuilds the held-out `sky_object` group; the result is identical to averaging over the true group) | attacks2.py | 0.2100 (9 splits) | 0.2040 | -0.0060 (-0.0048 to -0.0066) | Partly. A live broker could merge the oids of one source, but the task declares group context `none`, so the gain uses information outside the task. | Score one row per group, or collapse multi-oid groups to one row (or the oid with most detections). Alternatively declare the group context and accept it. |
| 2 | Add the labels of training rows within 60" on the sky (class fractions of the 10 nearest, count, distance) | attacks.py | 0.2106 (r0) | 0.2109 | +0.0002, -0.0002, -0.0010 (nothing) | It would have the labelled set, but this is no flaw here | none needed |
| 3 | Add group size rebuilt from positions over all rows (rows within 3.5") | attacks.py | 0.2106 (r0) | 0.2111 | +0.0008, +0.0009, -0.0001 (nothing) | No (a test-set statistic) | none needed |

**Flaws that hurt an honest model**

None found.

- Keeping one row per group in training was slightly worse than using all rows: 0.2134 against 0.2106 on r0. The duplicate oids are useful training data.
- The larger model was worse (0.242).

**Findings**

**1. Same-source averaging.** About 9.5% of test rows have another test row of the same source within 3.5". All within-group separations are at most 3.0", and only 8 rows have a row of another group within 3". This means position alone rebuilds the groups exactly: averaging over the rebuilt groups gives the same score as averaging over the true groups, to within 0.00004.

These groups are the same star seen under two or three ZTF oids, for example in overlapping fields. Averaging their noisy feature-based predictions lowers log loss by 0.0048-0.0066 on every split, two to three times the random-column spread.

The multi-oid rows are also not random. E makes up 56% of rows in 2-row groups (28% in 1-row groups), and LPV and QSO almost never appear in multi-row groups. The likely cause is how each source catalogue was cross-matched, but group size alone scores only 1.70 against the prior's 1.73 and adds nothing to the full model.

Mildest fix: keep the grouped split and either score one prediction per group, or ship one oid per source.

**2. Sky position.** Position is signal, not an exploit. `gal_l`/`gal_b` alone score 1.27-1.28 against the prior's 1.73. Removing them worsens the honest model by 0.009-0.012 (0.2106 to 0.2214 on r0).

The source paper uses both as features, and a deployed classifier has them. Part of their value may come from the footprints of the labelling catalogues (CRTS, LINEAR, ASAS-SN, Gaia) rather than from astrophysics. A footprint-held-out split would decide this; it is not needed for this task.

Labels of nearby training rows add nothing beyond position (finding 2 in the table), even though the nearest other-group row within 60" shares the label 72% of the time.

**3. Missingness.** Missingness is physical, not a recording artefact. Missing-value indicators alone score 1.48, against the prior's 1.73 and the full model's 0.21.

The pattern is driven by:
- AllWISE non-detection: W1-W2 is missing for 69-83% of SNe, 38% of CV/Nova and 20% of RRL, against 1-2% of E, QSO and LPV. Faint, transient and halo objects are what WISE misses.
- Band coverage: about 16% of rows have no r-band features.

A deployed model sees the same gaps.

**Attacks that found nothing**

| Attack | Result |
|---|---|
| Row order: next-row label agreement | 0.221, against 0.223 expected by chance |
| Number formats | Low-precision columns are inherently discrete: counts (`n_non_det_*`), fractions (`Beyond1Std`, `PairSlopeTrend`, `positive_fraction`), `Con`, `Pvar`, `Autocor_length`. |
| Sentinel values | -0.5 in `SF_ML_*` (about 12% of rows) and 1.0 in `sgscore1` (24k rows) are fit-failure or catalogue values the deployed pipeline also produces. |
| Copies across the split | Only 8 rows have a different-group row within 3"; all 8 share the label, which is negligible. |
| Group size from all rows | Covered under exploit 3 |
| Sky kNN labels | Covered under exploit 2 |

**Sources and what I could not check**

- The labelled set comes from catalogue cross-matches (Sánchez-Sáez et al. 2021, arXiv 2008.03311). arXiv 2503.19698 is an expanded version (TDE class, about 220k sources) that uses random 80/20 splits without grouping. I found no leak or "magic feature" discussion for this set.
- Looking the rows up in the published Zenodo labelled set (by position) would recover the labels. Every public dataset allows this, so it is not ranked.
- I did not compare the kit with the Zenodo file column by column, so I cannot say what the preparation rounded or filtered.
- Exploits 2-3, the missingness and position models and the dedup check ran on the 3 folds of repeat 0 only. The honest model and exploit 1 ran on all 9 splits.

</details>

<details><summary>Precedents</summary>

**Precedent check: alerce_ztf_light_curve_classes (2026-11-29)**

Inputs: the decision register (7,155 decisions, 41 flags; no flag names this dataset, SEL-12, SPLIT-37 or the
`Selection Bias` marker), the Cases of selection.md, metrics.md, splits.md and split_tree.md, the astronomy peers
(sdss_17, sdss_dr17_star_galaxy_quasar, desi_dr1_star_galaxy_quasar, fermi_4fgl_dr4_source_classes,
chandra_csc_xray_source_classes, htru2, htru2_2, magic_gamma_telescope), the batch peer kepler_dr24_tce_vetting (its
builder report and precedent check), the definition and the builder's four draft issues. No file was changed.

**Summary**

| # | Decision (builder's draft) | Verdict | Closest precedents |
|---|---|---|---|
| 1 | `Selection Bias` marker (issue 1, B) | consistent | sdss_17 (`Yes`, marker, Lennart + Andrej; selection.md names it for "objects picked for measurement"); kepler_dr24_tce_vetting (same batch, B recommended, precedent check: consistent) |
| 2 | Keep `gal_l`, `gal_b` although they carry catalogue footprints (issue 2, A) | consistent, and tied to issue 1 | sdss_17 record judgment: "the sky position stays ... it also carries the footprint of the targeting programmes, part of the selection the marker names" |
| 3 | `L-FILL.unit`, not forward by id year (issue 3, A) | departs from sdss_17 (temporal by year) with a stated reason | sdss_17 (`L-ORDER.windows`, 2026-11-11/12, Andrej); kepler_dr24_tce_vetting (`L-FILL.unit`, same batch); leaf examples boreal_postfire_lichen_biomass, diamonds |
| 4 | Accept `groups_labels_constant` (issue 4, A) | consistent | emscad (2 of 4,441 posters with both labels), allstate_claim_prediction_challenge_1m |
| 5 | `log_loss` fallback, 15 classes, paper tunes by macro recall | consistent, with a stated reason | MET-5 tuning-criterion clause (open_soil_spectral_library); MET-6 (covertype kept accuracy only for hard labels per map cell); sdss_17, kepler, sdss_mpajhu_bpt_class (multiclass fallback) |
| 6 | In scope under SEL-12: features of light curves | departs from htru2 with a stated reason, weaker than kepler's | htru2 (`No`, `Wrong Domain / Source Modality`, `Time-series (Classification)`, Lennart); htru2_2 (`TBD -> Yes`); kepler_dr24_tce_vetting |
| - | SPLIT-37 (catalogue split keys) | does not apply | SPLIT-37: "A survey's data releases are not a catalogue (sdss_17)"; the record carries `Survey`; the external catalogues only give labels, the rows are ZTF sources |

**1. `Selection Bias` marker: consistent**

* selection.md, "Selection bias", names this pattern with sdss_17 as its example: objects picked for measurement
  (here: listed by an external catalogue) while the use case predicts for the objects not picked. The measured gap is
  larger than kepler's: labelled against unlabelled AUC 0.946 here (0.917 without position) against 0.898 there;
  median |b| 30 against 7 degrees; RR Lyrae 26% against a predicted 4%.
* **The counterweight is the "No marker when" clause:** "the selection is how the label comes to exist, so every
  dataset of the task has it" (granted loans, angiography). Every ZTF classification label also exists only through a
  cross-match. sdss_17 has the same property, since a spectroscopic class needs a spectrum, and it carries the marker.
  So the clause has been read narrowly: it applies where the use case is defined on the selected group, and here
  the use case is the unlabelled sources.
* The screened astronomy peers fermi_4fgl_dr4 and chandra_csc carry the marker for the same pattern. Their screening
  is AI and not yet verified, so they add no weight.
* **Batch consistency:** decide alerce and kepler_dr24_tce_vetting (issue 2) alike.
* By the house rule the marker goes on only on the curator's word.

**2. Galactic coordinates kept: consistent**

* sdss_17 kept `alpha`, `delta` after measuring that position lowers the random-split loss (0.353 to 0.331) and raises
  the by-year loss (0.491 to 0.506), because "it teaches the sky footprints of past programmes". The plate was dropped
  because it does not exist before targeting. A position does exist before targeting, and the footprint was left to
  the marker.
* Here the facts match: position exists for every unlabelled source, and the source and the broker use it. Dropping
  it costs 0.011 (0.209 to 0.220).
* So A follows sdss_17, provided issue 1 goes B. With A on issue 1 (no marker), nothing on the record names the
  footprint, and the sdss_17 reasoning does not carry over. The curator should decide issues 1 and 2 together.

**3. Split: departs from sdss_17, with a stated reason**

* **The pair.**
  * sdss_17 is a `Survey` with `Samples: Over Time` and `Time: Dated`, like this record. It went to the order step
    (SUR.meets: "the surveyed population at a later round"). Reason: "a classifier in use is trained on the spectra
    taken so far and labels objects the survey has not yet observed". The cost was large (0.331 random against 0.506
    by year).
  * Here the `use_case` text says the broker "classifies every ZTF source ... and updates the classes daily", which
    reads as the same later-arrival branch.
* **What sets this case apart** is written in `time_basis` and issue 3, and the data shows it:
  * Every feature is computed at one cut (9 June 2020). A ZTF19 source's row is not its state when the broker first
    classified it.
  * The id year is the first alert, not the time of a decision.
  * The labels come from external catalogues and are not dated by ZTF.
  * The SDSS label and its features both arrive on the dated night of the spectrum, so a forward split there
    reproduces a real time of prediction. Here it would not.
* This is a reasonable departure (SPLIT-32 needs a time key that orders the actor's knowledge). The small drift (0.293
  against 0.276) is not the argument; see the tension row "The right split against the score" (forest_fires).
* **Wording to fix (editor):** the definition's `time_basis` should say in one clause why the daily-stream branch is
  not taken: no row holds a source's features as of its first classification. Today it says only "Not tested: sources
  ZTF finds later". The forward reading also covers only two id years, where SPLIT-32 reads the newest three, so it is
  a partial reading.
* **Sky regions:** the unlabelled sources sit mostly in the galactic plane, which raises whether FILL.scattered is
  really "scattered". sdss_17 measured a 10-degree sky-cell split (0.354) and did not choose it, leaving the footprint
  to the marker. Keeping `L-FILL.unit` follows that. The split auditor may want "sources in the galactic plane" added
  to the "Not tested" sentence.
* **Agreement with kepler:** kepler_dr24_tce_vetting takes the same leaf with the same kind of reason (grouped by
  star, stricter than the source's random split). The source's random 80/20 split of ids was tested first: scores are
  equal (0.2094 against 0.2090), and grouping guards the 6,034 same-star pairs.

**4. `groups_labels_constant` accepted: consistent**

* emscad accepts the same warning for 2 of 4,441 posters with labels assigned per client. allstate accepts it for
  labels per vehicle-year.
* Here 3 of 5,780 multi-id groups have conflicting labels, from separate cross-matches per id. Same reasoning, no
  departure.

**5. Metric: consistent, with a stated reason**

* MET-5 counts a tuning criterion as a deliberate choice (open_soil_spectral_library: the tuning criterion was kept).
  The paper tunes by macro recall, so read alone, MET-5 points to `balanced_accuracy` from the source.
* The definition then applies MET-6: macro recall is a threshold metric, and the paper fixes no decision beyond the
  argmax, while the broker publishes probabilities. covertype kept accuracy only because hard labels per map cell are
  the decision. hiva_agnostic kept BER under MET-4, a competition, which does not apply here.
* No precedent yet has a tuning criterion that is a threshold metric. The definition's reason names both the tuning
  and MET-6, which is what a first case should do.
* For a multiclass fallback with tiny classes (SLSN 24, 8 per test fold), `log_loss` matches sdss_17, kepler and
  sdss_mpajhu.
* No item raised.

**6. Scope (SEL-12): departs from htru2, with a reason weaker than kepler's**

*Consistency check, 2026-11-29: are vectorised light curves in scope here when htru2 was not?*

* **Problem:**
  * htru2 (`No`, Lennart) is candidate classification from summary statistics of a signal. It was marked
    `Wrong Domain / Source Modality` and `Time-series (Classification)` with no measurement. htru2_2 stays
    `TBD -> Yes`, with Lennart leaning to keep it "if compared against time-series approaches".
  * This record is kept on SEL-12's "tabular models are competitive". The evidence is that the broker's production
    classifier is a random forest on these features, and the paper's gradient boosting beat it (bottom-level macro F1
    0.71 against 0.59). Both are tabular. No comparison with a light-curve model is cited.
  * kepler_dr24_tce_vetting, in this batch, made the same call and cited a light-curve CNN (0.988, on another split)
    against LightGBM at 0.996.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Keep in scope. The distinguishing fact: the field's deployed classifier for this exact use runs on these features (SEL-12 is "judged per dataset"). Add a sentence to `curation_comments` naming that no sequence-model comparison on this labelled set was checked. | The deployed tool is the strongest evidence of "competitive". Consistent with kepler. | Weaker than kepler: htru2's field also used feature classifiers. |
  | b | Before deciding, look up a published light-curve model on the ALeRCE labelled set and cite it (EV-4, context only) | Puts alerce on kepler's footing and answers htru2_2's open question in the same terms | One more lookup |
  | c | Decide htru2_2, kepler and alerce together as one cross item on vectorised astronomical signals | One answer for three datasets; htru2 can be reconsidered on the same test | Holds this dataset until the cross item is settled |

* **Recommendation:** b, then a. The case is likely in scope, but the record should carry the same kind of evidence
  that kept kepler. Use c only if htru2_2 is due for its own decision now.

Rule: **SEL-12** (Must): non-tabular data is out where modality-specific models are clearly better, judged per
  dataset; vectorised time-series data is fine where tabular models are competitive. principles.md, "Consistent
  judgement": like cases alike, an exception names its fact.

**Drift and amendments**

* No drift for this curator on the rules touched here.
* No third exception of a kind: alerce is the second recent use of the narrow reading of "No marker when" (after
  kepler), and sdss_17 the first.
* If the curator takes the marker on both batch peers, a sentence in selection.md is worth adding: labels from a
  cross-match with external catalogues, used to classify the unmatched sources, take the marker. Then fermi and chandra
  follow without a new argument each time.

</details>

<details><summary>Advocate</summary>

**Advocate: `alerce_ztf_light_curve_classes`**

**Position: ship as defined (`Yes`), with the `Selection Bias` marker and a handful of text fixes.** No panel agent
found a leak, a copy across the split or a wrong split key. The blind reviewer, who never saw our notes, reached
"include with small changes" on its own. Every real problem the panel found has a fix short of exclusion, and most
are one sentence of text.

**1. The labels are independent of the features, and nothing leaks (LEAK-4, LEAK-37, USE-5; Must)**

* **Evidence:** the labels come from external catalogues (ASAS-SN, CRTS, Gaia, TNS, MILLIQUAS, ...). The features are
  computed by ALeRCE's own code from the ZTF light curve, plus AllWISE and Pan-STARRS colours. All of those sources
  predate the 9 June 2020 cut. The column auditor checked all 152 columns: the broker holds every one for an
  unlabelled source, and none is the field a label was read from. The catalogue name and id, which map almost
  one-to-one onto the class, are dropped.
* **Strongest single feature:** `W1-W2` reaches macro AUC 0.856. A one-feature model scores log loss 1.17, against
  0.28 for the full model. Missingness indicators alone score 0.63 AUC (leak probe) and log loss 1.48 (task gamer).
* **Probes:** 0 exact copies across any of the 9 splits. 0 of 152 columns flagged by the dtype probe. The fills sit
  at fit bounds and come from the same code for every class (LEAK-39 not met).
* **The closest thing to circularity:** `sgscore1` separates QSO from AGN at AUC 0.914. It is measured by another
  survey (PS1, not SDSS), and dropping it costs only 0.004 in log loss. LEAK-37 keeps an input the actor holds.
* **Why it matters:** this is the validity core (P1-P5). The critic can only move the dataset to `No` by finding a
  failure here, and none of the seven reports found one.

**2. The task and the split are the source's own, with a guard added (SPLIT-36 Should, SPLIT-24 Must, PROV-8 Must)**

* **Same task as the source:** the 123,496 rows, the 15 classes (counts match Table 1 exactly), the 152 features and
  the ≥ 6-detection rule are the paper's. The claim auditor confirmed each against the Zenodo release (md5, CC BY 4.0).
* **Split:** the paper's split is a random 80/20 draw by id. Ours is the same draw with the 2-4 ZTF ids of one star
  kept together, which is a true unit at 1.5″ (99.95% of pairs share a class). The guard costs nothing: 0.2094 random
  against 0.2090 grouped. That is the "source task first" rule satisfied, not departed from.
* **Leaf:** the split auditor walked the tree blind and reached `L-FILL.unit`. Two facts drive it. The unlabelled
  sources are not later (ZTF20 is 1.2% of the unlabelled against 4.7% of the labelled). They are also scattered (88%
  have a labelled source within 0.5°).
* **Against a forward split:** every feature is read at one cut, so a forward split by id year reproduces no real
  time of prediction. The precedent checker calls this the reason the sdss_17 departure is justified, since the SDSS
  label and its features arrive on a dated night and these do not. A forward split would also mostly test a shift in
  class mix: ZTF20 is 85% QSO, ZTF17 is 53% E.
* **Remedy for the one gap found:** add one clause to `time_basis` (split auditor's problem 2, precedent checker's
  wording item). It should say that no row holds a source's features as of its first classification, give the forward
  and contemporaneous numbers (0.293 vs 0.276), and call that a partial reading.

**3. The task is worth benchmarking, and methods spread on it (TP-3 Must, TP-2 Should, TP-8 Must)**

* **Skill:** the random forest reaches +0.838 over the class shares, beating them on every split. The single best
  feature is far behind (1.17 against 0.28).
* **Spread between tuned methods** (domain practitioner, same folds):
  * class-balanced LightGBM: log loss 0.202, macro recall 0.728
  * plain LightGBM: log loss 0.209, macro recall 0.673
  * random forest: log loss 0.287
  * Default LightGBM diverges (3.0), and a hessian floor fixes it. That is a real challenge for runners, not a data
    flaw.
  * TP-3: tuned methods spread, so keep.
* **Small classes:** SLSN (24 rows, 4-12 per test fold) and SNIbc (94) are the source's own labels. TP-8: a short
  class is a question about that class, not about the task.
* **Concession:** nobody measured the share of the log loss that these two classes carry, which is TP-8's test. With
  0.1% of the rows, a share near 51%, as in alvin, would be surprising. One count from the existing out-of-fold
  predictions settles it, and the curator should ask for it before closing.

**4. In scope under SEL-12: the field's deployed classifier for this exact use is tabular (SEL-12, Must)**

* **Evidence:**
  * The broker's production classifier is a balanced random forest on exactly these features.
  * The paper's gradient boosting beat it. The claim auditor notes this comparison is not like for like: 0.71 is
    bottom-level macro F1 on one split, against 0.59 as a mean over 20 splits (0.61 for the deployed model on one
    split).
  * The 2025 expansion (Pavez-Herrera et al., 219,792 sources) still classifies with the balanced random forest. So
    five years on, the field's own production answer for this task is still tabular.
* **Why this outranks htru2:** htru2 got `Wrong Domain` with no measurement (precedent checker). SEL-12 is "judged per
  dataset", and a deployed tabular model for the exact use case is the strongest evidence of "competitive" there is.
* **Concession:** the record cites no comparison with a sequence model on this labelled set, which kepler does. The
  mildest remedy is the precedent checker's option b. Look up one published light-curve model on the ALeRCE labelled
  set and cite it (EV-4, context only). Failing that, add a sentence that no such comparison was checked. Neither
  holds the dataset.

**5. The selection is real; the remedy is a marker, not exclusion (selection.md "Selection bias"; USE-8 Must)**

* **Evidence:** the labelled and unlabelled sources differ strongly.
  * An adversarial classifier separates them at AUC 0.946.
  * Median |b| is 30° against 7°.
  * The class mix differs several-fold: Periodic-Other is 1% of the labelled rows against 32% of the stream.
  * Short light curves (≤ 13 detections) score log loss 0.33 against 0.17 (domain practitioner).
* **This does not reach validity:** selection.md says the marker is a concern flag and "the verdict is usually still
  `Yes`". sdss_17 is the template: `Yes`, marker, position kept.
* **The fit is already written:** `fit_reason` calls the fit "approximate" and names the gap, after the 11-29 fix.
  That meets USE-8.
* **Remedy:** builder issue 1 B (add the marker). The builder, the domain practitioner and the precedent checker all
  recommend it. Decide it together with kepler_dr24_tce_vetting.
* **Galactic coordinates (issue 2 A):** keep them, which is consistent with sdss_17 once the marker is on.
  * Dropping them costs 0.011 in log loss.
  * |b| alone recovers 0.0093 of that gain, so at most about 0.0017 is footprint (column auditor).
  * The deployed broker uses position.

**6. `log_loss` scores the decision the actor takes (MET-1 Must, MET-8 Should, MET-6 Should, against MET-5 Should)**

* **The objection:** the claim auditor holds that MET-5 points to macro recall, the paper's tuning criterion. I
  concede that the current reason does not deal with that clause.
* **What the actor does:** the practitioner builds samples by querying "class X with probability above p". That is a
  decision on the probabilities at a threshold the user picks per query. MET-8 says a probability "serves any
  threshold and cost a user later picks", and MET-1 asks the metric to score the real decision.
* **Small folds:** MET-6 lists "coarse on small folds" as a reason against threshold metrics. With 4-12 SLSN per
  fold, that class's recall moves in steps of 0.08-0.25.
* **Measured:** log loss, macro recall and stream-weighted log loss rank the four tuned models identically (domain
  practitioner). The choice changes no winner here (MET-10).
* **Remedy:** the claim auditor's option A. Rewrite the metric reason to name the tuning criterion and say why it is
  not taken: probabilities are thresholded per query, the folds are coarse, the ranking is identical. Add that log
  loss weights classes by the catalogue mix.

**7. Everything else is a cheap quality fix (principles: validity, then value, then quality; remedy ladder)**

None of these touches validity. Each is fixed by its mildest remedy.

* **`sgscore1` = 0.5 spike** (6.0% of rows against 0.12% around it). This is a CLEAN-10 code. Set it to missing as
  was done for -999, after reading Tachibana & Miller 2018 to confirm what 0.5 means (column auditor).
* **Text fixes:**
  * The magnitude-exclusion reason: only the mean magnitude is the paper's own reason.
  * "Up to 39%" missing.
  * "0.71 on one split".
  * The dropped-column note should say that the `*_after_fid` counts carry part of the timing.
  * One sentence on the YSO clusters in `splits_comment`.
  * The `use_case` reword: sample building, not "pick follow-up targets".
* **The 3 two-class groups:** the blind reviewer would drop them. I would keep them and accept the
  `groups_labels_constant` warning (issue 4 A). They are real catalogue disagreements under per-id labelling, the
  same as emscad and allstate. Dropping them would be a fix of our own invention (TP-6).
* **Same-source averaging** (task gamer):
  * The only exploit found gains 0.006 (about 3%), and only by pooling predictions over test rows of one star.
  * The task declares group context `none`, so this is a protocol question, not a data flaw.
  * Mildest remedy: a note in `splits_comment`, or declare the group context. Do not collapse rows: keeping all ids
    in training helps (0.2106 against 0.2134 with one per group).
* **The larger ALeRCE set** (2025, about 220k): its public status is unchecked. TP-6 says a valid task stays. Pass
  it to the data scout.

**Judgment record (advocate's reading):**

```text
Verdict: ship after changes.
Validity: SEL-12 holds (deployed tabular classifier; cite a sequence comparison); USE-5 holds; LEAK-4/LEAK-37 hold
  (no circular feature; best single feature 0.856 AUC); SPLIT-24/SPLIT-36 hold (L-FILL.unit, grouped by star).
Value: TP-3, tuned methods spread (0.202-0.287); TP-8 to confirm with one loss-share count for SLSN/SNIbc.
Quality: CLEAN-10 sgscore1 0.5 -> missing; metric reason rewritten (MET-5 vs MET-6/8); five text fixes.
Weighed: source +, size +, real deployed use +, selection gap - (marker).
For the curator: issue 1 B with issue 2 A (decide with kepler); metric reason rewrite; sgscore1 0.5.
```

</details>

<details><summary>Critic</summary>

**Critic: `alerce_ztf_light_curve_classes`**

**Position: ship only after changes.** Nothing found calls for exclusion. The task is real, the labels are
independent of the features, and no leak or copy crosses the split. Two points are Must-level gaps in what the record
claims: the evidence for scope, and the use case and its fit. Each has a text remedy. The rest are Should-level fixes.
Points run from most fundamental to least.

**1. Scope rests on a tabular-vs-tabular comparison, and its numbers are not like for like (SEL-12, Must)**

- **Problem:** the features are a vectorised light curve. The definition keeps the task under SEL-12 ("tabular
  models are competitive") with two facts: the broker's random forest, and the paper's GBM at macro F1 0.71 against
  0.59. Both models are tabular, so neither shows that tabular is competitive with a light-curve model.
- **Evidence:** claim auditor: 0.71 is one 80/20 split and 0.59 is a mean over 20 splits; the deployed BRF on one
  split scores 0.61. The precedent checker finds the reason weaker than kepler_dr24_tce_vetting's, which cited a
  light-curve CNN. htru2, a summary-statistics signal task, went `No` with `Wrong Domain / Source Modality` and no
  measurement.
- **Effect:** if a sequence model clearly beats these features on ZTF classes, the benchmark ranks tabular methods on
  a task nobody would do in tabular form.
- **Remedy (mildest):** cite a published light-curve (sequence) model result on ALeRCE or ZTF labelled data in
  `curation_comments` (EV-4, context only), as kepler did. If none exists, say so, and let the deployed production
  classifier carry the case (precedent option b, then a). Correct the comparison to "0.71 on one split against 0.61
  for the BRF on one split".

**2. The use case overstates the decision, and the fit reason leaves out the largest gap (USE-1, USE-8, Must)**

- **Problem:** `use_case` says astronomers "pick follow-up targets". The domain practitioner says the early and
  stamp classifiers make follow-up decisions, within days of discovery and from a few detections. This classifier
  builds samples of variable and stochastic sources. The labelled supernovae are scored on full rise-and-fall light
  curves at the June 2020 cut (claim auditor, blind reviewer point 5).
- **Evidence (practitioner, shipped scheme):** the stream's median source has 13 g detections; the labelled median
  has 25.
  - On labelled rows with ≤ 13 detections, log loss is 0.329 against 0.170.
  - Recall on short light curves falls to 0.08 for DSCT (0.73 on long ones), 0.11 for CEP and 0.14 for
    Periodic-Other.
  - `fit_reason` names "longer light curves" without numbers and leads with sky position. Off the plane, the score is
    actually *worse*: 0.222 against 0.147 at |b| < 10°.
- **Remedy:** reword `use_case` to sample building ("astronomers select samples of variable stars, AGN and quasars
  from the class probabilities") and drop follow-up. In `fit_reason`, put light-curve length first, with the
  0.33 / 0.17 reading. Keep `approximate`.

**3. The test rows are a measured, strongly selected subset of what the broker classifies (selection.md "Selection bias"; USE-8, Must)**

- **Evidence:**
  - Labelled vs unlabelled sources separate at ROC AUC 0.946 (0.917 without position).
  - The class mix differs several-fold: Periodic-Other 1% against 32% predicted, YSO 1.4% against 11%, RRL 26% against
    4%.
  - Re-weighting the test rows to the stream's mix moves log loss from 0.209 to 1.125 (practitioner).
  - Periodic-Other comes only from CRTS (1,255 of 1,256; claim auditor).
- **Effect:** benchmark scores describe catalogued, well-sampled sources. The probabilities are calibrated to a prior
  the broker never meets.
- **Remedy:** the `Selection Bias` marker (builder issue 1 B), as for sdss_17 and the batch sibling kepler.
- **Coupling:** decide this together with issue 2. The precedent for keeping `gal_l`/`gal_b` (sdss_17) holds only
  because the marker names the footprint. With issue 1 A, the footprint gain is flagged nowhere.

**4. Galactic coordinates rebuild the held-out groups, and averaging over them beats the declared context (SPLIT-23, Must; LEAK-42)**

- **Problem:** `context="none"`, and `ra`/`dec` are dropped. But `gal_l`/`gal_b` of one star's ids agree to about
  1e-5°, so a participant rebuilds every test group from them.
- **Evidence (task gamer):**
  - Averaging the predictions within 3.5" gives the same score as averaging over the true groups, to within 0.00004.
  - It improves log loss by 0.0048 to 0.0066 on all 9 splits. The noise floor is about 0.002.
  - This is the only exploit above noise, and it uses information the declared context excludes.
- **Remedy (mildest first):**
  - **A:** one sentence in `splits_comment` that names the gain and why it is accepted (a live broker could merge one
    source's oids).
  - **B:** round `gal_l`/`gal_b` to a cell coarse enough that one cell holds several sources. This must be measured
    first, because the physical signal sits in |b| (0.0093 of the 0.0110 gain; column auditor).
  - I ask for A at least. A silent gap between the declared context and what the data allows is the problem.

**5. The metric reason dismisses the paper's named tuning criterion on a weak argument (MET-5, MET-6, Should)**

- **Problem:** the paper tunes by macro recall in 5-fold CV. Under MET-5 that is a deliberate choice; the
  open_soil_spectral_library precedent kept a tuning criterion on the same ground. The reason sets it aside under
  MET-6 because the paper "does not fix the decision". Multiclass argmax is a fixed rule, though, with no 0.5-style
  threshold to choose (claim auditor).
- **Effect:**
  - `log_loss` weights by row. E, RRL and QSO are 78% of the rows.
  - Class-balanced against plain LightGBM: log loss differs by 0.007, macro recall by 0.055 (practitioner).
- **Counter-evidence I accept:** on four models, log loss and macro recall rank the same way (practitioner). SLSN
  has 4 to 12 rows per test fold, so its recall moves in steps of 0.08 to 0.25.
- **Remedy (mildest):** keep `log_loss`, but rewrite the reason around these facts instead of the "no fixed
  decision" claim:
  - the ranking agreement;
  - the coarse SLSN folds;
  - the probabilities are what samples are built from (MET-8);
  - one sentence that log loss weights the catalogue mix, not the stream's.
- If the curator reads MET-5 literally, use `balanced_accuracy` from the source.

**6. `sgscore1 = 0.5` is a code, not a probability (CLEAN-10, Should)**

- **Evidence (column auditor):** 7,378 rows (6.0%) are exactly 0.5, against 0.12% in the 0.49 to 0.51 band
  without 0.5.
  - The code clusters in classes PS1 cannot score: LPV 38%, SNII 31%, SNIa 22%, CEP 15%, against under 2% for
    QSO/AGN.
  - The value 0.5 sits between the QSO (0.99) and AGN (0.07 to 0.41) values the feature exists to separate. A
    linear or kNN model reads it as a real middle value.
- **Remedy:** confirm the meaning in Tachibana & Miller (2018), then set it to missing, as was done for -999. The
  missing flag keeps the information.

**7. Text that does not match the data or the source (writing, Should)**

- The magnitude exclusion is over-attributed. The paper gives the catalogue-magnitude reason for the mean magnitude
  only; the notebook drops min/first with no reason given (claim auditor).
- "2% to 39% of the objects per feature" is wrong: 11 features are never missing. Write "up to 39%".
- The dropped-columns note says time-span columns are dropped because they depend on the cut. But
  `n_non_det_after_fid` carries the same timing (Spearman 0.53 with `delta_mjd_fid`; supernovae have 3 to 4 against
  17 to 41). Say it is kept (column auditor).
- `time_basis` does not say why the daily-stream (forward) branch is not taken. Add: no row holds a source's
  features as of its first classification; unlabelled ZTF20 is 1.2% against 4.7% labelled; forward against
  contemporaneous is 0.293 / 0.276, a partial reading on two id years (split auditor, precedent checker).
- `splits_comment`: add a sentence on the YSO clusters in star-forming regions (540 of 541 same class under 1′).
  They help a test YSO under fill-in as they help an unlabelled one.
- Builder report: the smallest SLSN test fold is 4 rows, not 8.

Not raised: the `groups_labels_constant` acceptance, the `L-FILL.unit` leaf, and keeping `gal_l`/`gal_b` (given
point 3). The evidence supports the builder on these. The 2025 expanded labelled set (Pavez-Herrera et al.,
219,792 sources) is a lead for the data scout, not a reason to hold this one.

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate rebuttal: `alerce_ztf_light_curve_classes`**

**Where we stand:** the critic and I agree on the verdict: ship after changes, and nothing calls for exclusion. We
also agree on the leaf, the grouping key, the warning acceptance, keeping `gal_l`/`gal_b` with the marker, and
keeping `log_loss`. Two things are still disputed:

* whether points 2 and 4 are Must gaps or wording fixes;
* option B of point 4.

| # | Critic's point | Answer | What follows |
|---|---|---|---|
| 1 | Scope evidence is tabular vs tabular (SEL-12) | **Concede.** My point 4 made the same concession. | Cite a published sequence model on ALeRCE or ZTF labels, or state that none was checked. Correct the comparison to "0.71 on one split against 0.61 for the BRF on one split". |
| 2 | Use case overstates the decision; fit reason misses the largest gap | **Concede the text, dispute "Must gap"** | Reword `use_case` to sample building, and put light-curve length first in `fit_reason` (0.33 vs 0.17). |
| 3 | Selection Bias marker | **Agree** (my point 5) | Issue 1 B, decided with issue 2 A and with kepler. |
| 4 | Coordinates rebuild the held-out groups (SPLIT-23) | **Concede A, dispute B** | One sentence in `splits_comment` naming the 0.005 to 0.007 gain and why it is accepted. No rounding. |
| 5 | Metric reason | **Agree** (my point 6, same remedy) | Rewrite the reason: ranking agreement, coarse SLSN folds, probabilities used for samples (MET-8), and that log loss weights the catalogue mix. |
| 6 | `sgscore1` = 0.5 | **Agree** | Confirm the code's meaning in Tachibana & Miller 2018, then set it to missing. |
| 7 | Text fixes | **Agree, all six** | The builder-report correction (smallest SLSN fold 4, not 8) touches no repository file. |

**2. Why the use-case point is wording, not a Must failure**

The use case is valid: the actor, the inputs and the target all hold (USE-1).

* The practitioner says they would use this model for sample building.
* All 152 inputs are held at the prediction point.
* The target is the field's standard ground truth.

USE-8 asks that the fit be written. `fit_reason` already says "approximate" and names "longer light curves".

The critic's measurements improve that text:

* Light-curve length is the largest gap.
* Rows at |b| < 10° score *better* (0.147 against 0.222), so sky position should not lead. I concede that ordering.

None of this changes the task or the rows. Under the ladder this is "fix the definition" at its mildest: two strings.

Dropping "follow-up targets" from the use case is right. The supernova rows (1.4%) are scored on full light curves,
and that belongs in the fit text too.

**4. Why option B (coarsening the coordinates) should not be taken**

* **The gain is small and not a data flaw.** It is 0.0048 to 0.0066 (about 3%), it needs pooling over other test
  rows, and the label does not travel through position: neighbours' labels add nothing (task gamer, exploit 2).
* **B departs from the source.** It changes a feature the paper and the deployed broker use, to block a test-time
  protocol trick. That is a fix of our own invention (TP-6). It also costs physical signal before anyone has measured
  how much.
* **Option A closes the critic's real complaint,** which is the silent gap between the declared context and what the
  data allows. A note names it.

  The alternative is to declare the group context. A live broker can merge one source's oids, so declaring it is
  defensible. It is the curator's choice between A and that, never B.
* **On the rule:** SPLIT-23 holds once that gap is either written down or declared. The groups never cross the split
  (0 shared groups in all 9 splits).

**Net**

Both briefs converge on the same list of changes:

* the marker;
* the `use_case` and `fit_reason` rewording;
* a scope citation;
* the metric reason;
* the `sgscore1` fix;
* six text fixes;
* a context note.

One open item from my brief still stands: the TP-8 loss-share count for SLSN and SNIbc.

</details>

<details><summary>Critic rebuttal</summary>

**Critic rebuttal: `alerce_ztf_light_curve_classes`**

The advocate and I end at the same verdict: ship after changes, with the `Selection Bias` marker. We still disagree
on two points: whether the current `fit_reason` meets USE-8, and how the group-context gain should be handled.

| Advocate point | Response | Why |
|---|---|---|
| 1. Labels independent, no leak | **Concede** | My brief raised no leak. The `sgscore1` QSO/AGN reading (AUC 0.914, drop costs 0.004) is LEAK-37, not circularity. |
| 2. Source task and split with a guard | **Concede** | Same reading as mine. The `time_basis` clause is my point 7. |
| 3. Worth benchmarking; TP-8 count open | **Concede**, and I support the count | Tuned methods spread from 0.202 to 0.287. The SLSN/SNIbc loss share is unmeasured. It should come from the existing out-of-fold predictions before the issue closes. |
| 4. SEL-12 holds via the deployed tabular classifier | **Concede in part** | The 2025 expansion still uses the balanced random forest, and that strengthens the case. It still shows tabular against nothing; the comparison SEL-12 asks for is tabular against a sequence model. We agree on the remedy: precedent option b (cite a sequence-model result), else a sentence that none was checked. This holds no data, but it is a Must-level evidence gap, so it should be fixed in this round and not left for later. |
| 5. Selection: marker; "the fit is already written" | **Concede the marker, dispute the fit claim** | `fit_reason` meets USE-8 in form only. It leads with sky position, but off the plane is where the model does *better*: 0.222 at \|b\| ≥ 10° against 0.147 at \|b\| < 10° (practitioner, table B). It names "longer light curves" without numbers, yet that is the largest measured gap: 0.33 against 0.17, and DSCT recall 0.08 against 0.73. USE-8 asks for how closely the data mirrors the use case, so the text should lead with the gap that moves the score. Remedy unchanged: reorder `fit_reason` and add the numbers. |
| 6. `log_loss` with a rewritten reason | **Concede** | My remedy was the same rewrite (claim auditor A). I add one fact for the reason: the per-query probability threshold the practitioner describes is the MET-8 argument. "The paper fixes no decision" is not, because argmax is a fixed rule. |
| 7. Quality fixes | **Concede** the list, `sgscore1`, the `use_case` reword and keeping the 3 two-class groups | All match my points 6 and 7. |
| 7. Same-source averaging: "a protocol question, not a data flaw"; note or declare the context | **Dispute part of it** | The note is the right remedy, and I agree not to collapse rows (0.2106 against 0.2134). I do not accept declaring the group context. The broker classifies each id from its own light curve (`grouping.definition`), so `context="all_rows"` would misstate the use case (SPLIT-23). The gain exists because the shipped `gal_l`/`gal_b` rebuild the groups to about 1e-5°. That is a property of the data as shipped, so the note should name the coordinates as the route, not only the protocol. |

Still open: the TP-8 loss-share count, the sequence-model citation for SEL-12, and the `fit_reason` reorder. No new
points.

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

**Recommendation: ship after changes.** One issue for the curator (the group context, issue 5 reopened; both sides
agree on `none`). The metric dispute is settled by the measurement in favour of plain log loss, by the critic's own
condition, so it is a rewritten reason, not an issue. The rest is a cleaning change and text.

**Facts**

**The metric dispute: plain against class-balanced log loss on all 9 shipped splits**

The critic's table (9 models, repeat 0 only, pooled out-of-fold) gives Kendall tau 0.44 between the two scores. The
advocate disputes that the balanced score can resolve models at all, given SLSN's 4 to 12 test rows per fold. Both
named the same decisive check, and the critic said: "b if the 9-split check shows stable ranks, otherwise a". I ran
it: six models (the critic's top three LightGBMs, logistic regression with and without class weights, balanced random
forest; LightGBM at learning rate 0.1 and 200 trees), each scored per split. Balanced = the mean over the 15 classes
of each class's mean log loss on the split's test rows.

| Model | Plain, mean (SD over 9 splits) | Rank plain, per split | Balanced, mean (SD) | Rank balanced, per split |
|---|---|---|---|---|
| LightGBM regularised, class-weighted | 0.196 (0.0045) | 1 on 9 of 9 | 1.197 (0.066) | 1 on 7, 2 on 2 |
| LightGBM regularised | 0.200 (0.0059) | 2 on 9 of 9 | 1.434 (0.057) | 2 to 5 |
| LightGBM, hessian floor 1 | 0.212 (0.0046) | 3 on 9 of 9 | 1.529 (0.070) | 5 or 6 |
| logistic regression | 0.280 (0.0056) | 4 on 9 of 9 | 1.436 (0.080) | 2 to 6 |
| balanced random forest | 0.319 (0.0061) | 5 on 9 of 9 | 1.557 (0.194) | 3 to 6 |
| logistic regression, class-weighted | 0.605 (0.0079) | 6 on 9 of 9 | 1.316 (0.140) | 1 to 4 |

| Stability | Plain | Balanced |
|---|---|---|
| Kendall tau between splits (36 pairs), mean / lowest | 1.00 / 1.00 | 0.58 / 0.20 |
| Model pairs whose order flips between splits (of 15) | 0 | 9 |
| SD of a paired difference against its mean gap | 0.002-0.007 against gaps of 0.004-0.41 (every pair 9 of 9 one way) | 0.026-0.20 against gaps of 0.002-0.36 (e.g. LightGBM regularised vs logistic regression: gap 0.002, SD 0.079, 6 of 9) |
| Plain vs balanced, tau per split | | -0.07 to 0.47 (mean ranking 0.33) |

* **The volatility is the rare classes.** SLSN's per-class loss runs 2.0 to 10.7 across splits and models (balanced
  random forest SD 3.2). It enters the balanced score with weight 1/15, which equals the 7,000-row classes.
  Without SLSN the balanced SD falls to 0.025-0.055, and class-weighted logistic regression comes first on 7 of 9
  splits.
* **The balanced score rewards the uniform prior a model is trained on.** Under a label-dependent weight w_y, the
  expected score is minimised by q_k proportional to w_k p_k, not by the true probabilities p_k. So class-balanced
  log loss is strictly proper only for probabilities under a uniform class prior. A model that reports calibrated
  catalogue-mix probabilities is penalised. This is why class-weighted logistic regression, worst on plain log loss
  (0.605), comes second (the advocate's point i). Neither prior is the stream's (1.046 to 1.125).
* **The recorded reason is refuted either way.** The metric reason says "log loss and macro recall rank four tuned
  models ... the same". That held for those four. On nine models the critic shows it does not (tau 0.44). The
  sentence goes.
* **Reading.** Plain log loss separates every pair of models on every split. The balanced score orders them
  differently from split to split, and the top model changes on 2 of 9. MET-4 names "resolves models poorly" as
  evidence to overrule a metric. MET-5's tuning clause points at macro recall, a threshold metric (MET-6), not at a
  class-balanced log loss. That would be a metric from context, the first of its kind in the collection (MET-11).
  The nearest Cases row, asp_potassco_classification under MET-17, keeps the per-row score where each row is a
  decision of its own and notes the imbalance. Here each id is one decision of the broker. By the critic's own
  condition, the check gives a.

**The other facts (agreed, no experiment needed)**

* **Group context.** Both ids exist at the cut, the stream has same-star pairs at 9.0% against 9.5%, and the twin is
  label-blind (claim auditor 9.01% / 9.47%; pooling gain 0.0063). But the definition says "The source's broker
  scores each id alone". The three `all_rows` Cases under SPLIT-23 each have an actor who reads the group together.
  Kepler, same leaf, same curator, same day, went to `none` ("we also don't allow transductive learning"). No
  honest gain is lost: star-level features from all ids at the cut gain 0.0003 (F3), and the honest score stays
  0.2116.
* **`sky_object` order.** `factorize(first_oid, sort=True)`: the number follows the first-alert year, and its class
  mix runs from 54% EB (decile 0) to 76% QSO (decile 9). As a feature it gains -0.00005 (devil's advocate) and 0.0007
  (task gamer, noise floor -0.0018 to +0.0013).
* **AGN/QSO.** Appendix C.1: 2,420 labels inconsistent with SIMBAD (17% of AGN, 6% of QSO). The pair is 21.9% of the
  log loss. Merging the two in scoring lowers every model's loss by 0.04-0.06 and changes no rank among nine.
* **Mean magnitude.** `Std / Meanvariance` returns the source's `mean_mag` to 1e-15 on every row with a light curve.
  The source's classifier has the same columns, so the task is the source's (SEL-1). Fit failures (harmonic
  amplitudes to 2.2e13 mag on 8.4% of rows, `MHPS_ratio` to 1e17) are as in the source.
* **Leak probe** (landed after the panel): no exact copies across 9 splits. No single feature dominates (best single
  W1-W2, below the 152-feature model). The missing-pattern and format probes show nothing beyond the known
  physical patterns (no reference source under a transient, single-band sources).

**Past decisions**

| Decision | Ruling | Basis |
|---|---|---|
| Issue 1 A: keep vectorised light curves in scope (SEL-12) | **stands** | Not rerun (needs the API light curves). LightGBM 0.509 against GRU 0.795 / CNN 0.907 is far beyond tuning noise. Consistent with kepler and swan_sf. The "departure from htru2" cites a duplicate rejection (`htru2` is `No` as a copy of `htru2_2`): text fix 7. |
| Issue 2 B: `Selection Bias` | **stands** | AUC 0.946 reread. Consistent with sdss_17 and kepler. |
| Issue 3 A: plain `log_loss` | **stands**; its reason is refuted and is rewritten | Tried: class-balanced log loss on 9 splits (Facts). Plain ranks six models identically on 9 of 9 splits. Balanced flips 9 of 15 pairs, split-to-split tau 0.58, and rewards a uniform-prior model. The "four tuned models rank the same" sentence fails on nine models (critic, tau 0.44): text fix 1. MET-4 (resolution), MET-6, MET-8. |
| Issue 4 A: `gal_l`, `gal_b` kept | **stands** | Ablation -0.0095 (task gamer, 9 of 9). The sky-kNN gain (0.0047) is 72% YSO, already disclosed. |
| Issue 5 B: a star's ids declared context (`all_rows`) | **falls** | SPLIT-23 lets the cited use case decide what is known about a group. The definition says the cited actor (the broker) scores each id alone, so the rule's test gives `none`. Kepler, the same leaf, closed the same read on the same day. See issue 1. |
| Split `L-FILL.unit`, grouped by star, 3 x 3 | **stands** | 0 stars across sides in 9 splits. 1° tiles +0.0013, 5° tiles +0.006 (almost all YSO, disclosed). |
| Rows (all 123,496, 3 two-class groups kept), target (15 classes), 152 columns, cleaning (-999, `sgscore1 = 0.5` to missing), accepted warning `task_group_labels_mismatch` | **stand** | No report argues a change. The AGN/QSO boundary is a note (below), not a target change. |

**Overlooked problems and new findings**

| Finding | From | Ruling |
|---|---|---|
| Group context `all_rows` against the broker's per-id scoring and the kepler decision of the same day | precedent checker, devil's advocate, critic, advocate (concedes) | Needs the curator: issue 1 (reopens issue 5; a protocol change of the task). |
| `sky_object` numbered in first-oid order, which carries the discovery year and the class mix; `star_` prefix wrong for QSOs and SNe | column auditor, task gamer, blind reviewer | Change without a decision: number the groups in a seeded random order and use the prefix `source_`. Rows, features and the grouping stay. It gains nothing as a feature, and the debate agrees. Re-run `dataset check`, since the fold draw over the renumbered groups may change. |
| AGN/QSO labels disputed by the source (2,420; 21.9% of the log loss) | devil's advocate, blind reviewer, domain practitioner | Not an issue: a note (text fix 3). Merge or drop changes no ranking or needs a cross-match we do not hold. Both sides take A. |
| Mean magnitude recoverable; failed fits kept as numbers | column auditor | Not an issue: text (fixes 4, 5). As in the source (SEL-1, minimal preprocessing). |
| Class weighting of the metric | domain practitioner, critic | Measured (Facts): plain stands, and both sides' conditions now give a. Text fix 1. |
| The 2025 labelled set (219,792 sources) | blind reviewer, devil's advocate, domain practitioner | Not an issue: no data release found. A scout lead already in the record. |
| Default LightGBM diverges (log loss about 3.4) | task gamer | Known: already in `curation_comments`. |

**Task gamer's exploits**

| # | Exploit | Gain (log loss) | Rule | Note / warning | New or known |
|---|---|---|---|---|---|
| 1 | Sky-kNN of training labels | 0.0047 (9 of 9) | LEAK-38 / fill-in reading; split by star (SPLIT-24) | `splits_comment` YSO bullet, sky-tile figures | Known. 72% of it is YSO clustering, which a deployed classifier sees under fill-in. The size matches the note. |
| 2 | Group mean of every feature | 0.0014, at the noise edge | SPLIT-23 (allowed only under `all_rows`) | pooling note | Known (F3 0.0003). Under issue 1 b it is not allowed by protocol. |
| 3 | Group size | 0.0008, noise | LEAK-33 (a function of the group key) | none | Not an issue |
| 4 | `sky_object` number as a feature | 0.0007, noise | LEAK-33 | none | New: the cleaning change above |
| 5 | Labelled-object sky density | 0.0014, noise edge | `Selection Bias` footprint | marker | Known |
| - | Row order, exact copies | none | LEAK-24, LEAK-16 | - | Not an issue (leak probe: 0 copies) |

**Issues for the writer**

**Issue 1 (issue 5 reopened): Set the star's ids back to `context="none"`, as kepler_dr24_tce_vetting, since the source's broker scores each id alone?**

- **Problem (lead fact).** The grouping definition says "The source's broker scores each id alone, so the task
  allows more than it did". SPLIT-23 (Must) lets the cited use case decide "what is known about a new group when
  predicting". Each `all_rows` case under it (sat11_hand_algo_runtime, protein_model_quality_rf_pcp,
  huesken_sirna_efficacy) has an actor who reads the group together. On 2026-12-09 the same curator set
  kepler_dr24_tce_vetting (same leaf L-FILL.unit, grouped by star) to `none`: "we also don't allow transductive
  learning".
- **Reopens.** Issue 5, B (Andrej, 2026-12-09): `context="all_rows"`, pooling a star's test ids allowed.
- **Evidence.** For `all_rows`: both light curves exist at the 9 June 2020 cut, the stream has pairs as often (9.01%
  against 9.47%), and the twin is label-blind, unlike kepler's label-filtered count. Against: the actor does not read
  the pair. The gain is a test-time ensemble over two light curves of one label (0.0062; 0.278 to 0.212 on the
  11,686 multi-id rows), and no star-level feature built at the cut carries any of it (F3 0.0003). LEAK-9 closes a
  read of other test rows by a protocol line. Both sides take b.
- **Options.**

  | Option | What | For | Against |
  |---|---|---|---|
  | a (implemented) | `all_rows`; add to the grouping text that the twin is label-blind and held at the cut, unlike kepler's | the fact is real; ships as built | rewards a read the cited actor does not make (0.0062); two star-grouped astronomy sets with opposite protocols |
  | b | `context="none"`; the 0.0062 back as a `Potential leak, kept on purpose:` line (the 2026-12-01 state), with the stream pair figures | SPLIT-23's test on the cited actor; one line for both star sets; LEAK-9; the honest score unchanged (0.2116) | forbids a read the stream could support |
  | c | a or b, plus a SPLIT-23 Cases row naming the test (the actor reads the group, or the group's rows are label-blind and held at the cut) | makes the line explicit for the next star or object set | a rule edit, through the main session |

- **Recommendation: b.** If the curator holds that a label-blind twin is a different case, a with c.
- **Numbers (recorded vs second round).** Pooling gain 0.0062 (0.0054-0.0072) vs 0.0063; stream pairs 9.0% vs 9.5%
  against 9.01% vs 9.47%; star-level features 0.0003-0.0005 vs group mean 0.0014 (task gamer); honest 0.2116 both.
- **Reflection.** A rule misread. The 12-01 recommendation moved from "what the source does" to "what the actor
  could hold". SPLIT-23 asks for the former, and the definition's own sentence recorded the answer. The kepler
  decision, which applied it the same day, was not set beside this one.
- **Rules.** SPLIT-23 (Must), LEAK-9, LEAK-33.
- **On b, the follow-on.** The pooling note in `splits_comment` returns to a `Potential leak, kept on purpose:`
  bullet, which gets its own curator line (the potential-leak-notes convention). The group-mean exploit (0.0014)
  is then outside the protocol too.

**Items for the main session (rules, not dataset issues)**

1. Only if issue 1 a or c is taken: a SPLIT-23 Cases row for a label-blind group held at the cut, set against
   kepler_dr24_tce_vetting.

**Text fixes (no decision)**

1. Metric reason: drop "log loss and macro recall rank four tuned models ... the same". Replace with: on nine
   models, plain and class-balanced log loss rank at tau 0.44 (critic, repeat 0). On all 9 splits, plain log loss
   ranks six models identically on every split, while the balanced score flips 9 of 15 pairs (split-to-split tau
   0.58, lowest 0.20), driven by SLSN (4-12 test rows, per-class loss 2-11). Under a uniform class prior the balanced
   score also rewards that prior: class-weighted logistic regression is 6th of 6 on plain and 2nd on balanced. Keep
   the 1.125 stream-mix figure, labelled as the stream's mix, not class balance.
2. `splits_comment` and the curation note: "The source's random split of ids scores the same (0.2094 against 0.2090
   grouped)" and "0.209 grouped by star and 0.209 by id" become the record's 0.2099 random against 0.2116 grouped
   (random about 0.002 lower, from the twins; claim auditor 0.2088 against 0.2130).
3. A curation note on the AGN/QSO labels: Appendix C.1's 2,420 inconsistent with SIMBAD (17% of AGN, 6% of QSO). The
   pair is 21.9% of the log loss, and merging it in scoring changes no model's rank.
4. Mean magnitude (header comment and `curation_comments`): "left out" becomes "not a column, but recoverable
   exactly as `Std / Meanvariance` (and tracked by `SPM_A`), as in the source's classifier".
5. A fit-failure note: harmonic amplitudes to 2.2e13 mag (8.4% of rows above 1e3), `MHPS_ratio` to 1e17,
   `GP_DRW_tau` to 2.5e7 d, kept as in the source. Harmless to trees; scaled or neural models need a clip.
6. "agree to about 1e-5 degrees" (grouping, `splits_comment`, curation note): about 1e-4 degrees (median 5.8e-5,
   99% under 2e-4; 0.2 arcsec).
7. Scope note: cite SEL-12's "competitive" clause with kepler and swan_sf, not a "departure from htru2" (`htru2` is
   a duplicate rejection).
8. "540 of the 541 YSOs": 656 of 657, nearest labelled id of another star within 1 arcminute (state the definition).
9. The outputs file holds all 868,371 ids, not "the unlabelled objects" only. The `sgscore1 = 0.5` range for
   supernovae "22-31%" leaves out SLSN (4%, 1 of 24).
10. Whatever issue 1 decides: the `sky_object` renumbering (above) changes the group ids in `splits_comment`
    examples, if any, and the fold draw. Re-run `dataset check`.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

Verdict: **ship stands.** No decision falls. One overlooked problem confirmed (AGN/QSO label disagreement carries about a fifth of the metric; the definition never says so). The isolated reviewers' attacks were tested; none holds as a finding.

Model: regularised LightGBM (lr 0.05, 400 trees, min_child_samples 50, lambda 5, col/row subsample 0.7/0.8; the task gamer's baseline), shipped splits repeat 0 (3 star-grouped folds), out-of-fold predictions over all 123,496 rows. Base log loss 0.1943.

**Part 1: overlooked problems**

**1. AGN vs QSO labels: the source flags them as inconsistent, and that pair is 22% of the log loss (confirmed)**
* **Fact (source).** Sanchez-Saez et al. 2021, Appendix C.1 (read on ar5iv): of 26,168 QSOs (all MILLIQUAS "Q"), 1,590 (6%) are Seyfert/AGN in SIMBAD; of 4,667 AGNs (Oh2015 + MILLIQUAS "A"), 830 (17%) are QSO in SIMBAD: "2420 sources in the labeled set with inconsistent classification in MILLIQUAS and SIMBAD". The main text: AGN/QSO results "are likely related with incorrect labels". The authors attribute it to "the difficulty of making strict cuts to separate AGNs and QSOs". The split is a morphology convention (host- vs core-dominated): `sgscore1` alone separates QSO from AGN at ROC AUC 0.914 (first-round column audit).
* **Test.** AGN+QSO+Blazar are 26% of rows and carry 34% of the log loss. 33% of the total loss is confusion *inside* that group (probability on the wrong stochastic class); confusion within the AGN/QSO pair alone is **21.9% of the total loss**. Argmax: 1,149 AGN predicted QSO (25% of AGN), 759 QSO predicted AGN. Per-row loss: AGN 0.739, QSO 0.087.
* **Effect.** About a fifth of the score measures agreement with MILLIQUAS's Q/A convention, where the source itself shows 8% of those labels disputed (17% of AGN). Log loss still ranks fine (noise adds a floor; it rewards calibrated hedging, not a wrong model), so this does not flip issue 3. It is a fact a benchmark user should have, and the definition does not state it.
* **Options.** (A) Keep; add a curation_comments note with the appendix numbers and the 22% share. Pro: one line, no task change. Con: none. (B) Merge AGN and QSO into one class. Pro: removes the disputed boundary. Con: departs from the paper's 15 classes and the broker's taxonomy, loses a real science distinction, changes the task. (C) Drop the 2,420 inconsistent rows. Pro: cleaner labels. Con: needs a SIMBAD cross-match we do not hold; selects on label agreement (removes hard cases).
* **Recommendation: A.**
* **Reflection.** Evidence existed but was not carried: the first-round blind reviewer quoted Appendix C.1 ("read via summary"), and the column auditor measured the morphology split, but no issue asked what share of the metric this pair holds, and issue 3 weighed only class shares. A question nobody asked.

**Looked at, sound**
* **`sky_object` numbering ordered by class.** It is `factorize(min oid, sort=True)`, so it follows the ZTF id, which encodes the first-alert year (QSO 48% ZTF19 / 19% ZTF20, SNe ~75% 2019-20, E 75% ZTF18). Added as a numeric feature: gain -0.00005 (0.1943 to 0.1944; task gamer 0.0007 over 9 splits, within noise). Task.md says the group column is not a feature. Renaming to random tokens is cosmetic, optional.
* **Sky-neighbour labels (task gamer, 0.0047).** Reproduced: 0.1943 to 0.1896, gain 0.0047. Decomposed by true class: **72% of the gain is YSO** (1.4% of rows), E 14%, Blazar 10%, the rest near zero or negative. So it is mostly young stellar objects clustering in star-forming regions, which the definition already names and accepts under fill-in (540 of 541 YSO with a labelled neighbour under 1 arcmin share its class), not catalogue footprints. The non-YSO part is about 0.0013, at the noise edge (gamer's noise floor -0.0018 to +0.0013).
* **Default LightGBM diverges (~3.4 log loss).** Already in curation_comments (hessian floor note). A harness concern, not a definition defect.
* **Larger 2025 labelled set (Pavez-Herrera et al. 2025, A&A 696, A153; 219,792 sources, 176 features, TDE class).** arXiv HTML has no data-availability statement, Zenodo or GitHub link; web search finds only the 2020 Zenodo record (A&A page returned 403). Still unreleased as far as checked: a scout lead, not better data in hand. Same catalogues plus 60 TDEs, so it would not fix issue 1 below.
* **Labels independent of the features.** Every catalogue (crosstab of `source` x class) is external to ZTF (CRTS, LINEAR, ASAS-SN, Gaia DR2, MILLIQUAS, Oh2015, RomaBZCAT, SIMBAD, TNS, CV list); no ZTF-derived variable catalogue. Sound.
* **Leak probe**: still not landed at writing; not re-run.

**Part 2: decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict |
|---|---|---|---|---|---|
| Issue 5 B: star's ids declared context (`all_rows`) | Andrej 12-09 | the broker scores each id alone; pooling grants more than the source did | group-mean features (gamer) and id-number feature; reread stream facts | pooling 0.0062; gamer group-mean 0.0014, group size 0.0008 | stands: both light curves exist at the cut, stream has pairs as often (9.0% vs 9.5%); nothing beyond pooling is exploitable |
| Issue 1 A: keep vectorised light curves (departure from htru2) | Andrej 12-01 | networks untuned, detections only, class-balanced sample | not re-run (needs API light curves); reread | LightGBM 0.509 vs GRU 0.795 / CNN 0.907 | stands: the margin is far beyond tuning noise; deployed broker is a forest on these features |
| Issue 2 B: `Selection Bias` | Andrej 11-30 | none strong | reread | AUC 0.946 | stands |
| Issue 3 A: log loss over balanced accuracy | Andrej 11-30 | label-noisy AGN/QSO pair carries much of log loss | loss decomposition | "6% rows carry 38%" vs mine AGN+Blazar+Periodic-Other 38.4%; AGN/QSO within-pair 21.9% | stands (balanced accuracy weights AGN equally and is no less exposed); add the noise note (overlooked 1) |
| Issue 4 A: keep `gal_l`, `gal_b` | Andrej 11-30 | footprints | sky kNN decomposition | gamer drop-position -0.0095 vs recorded -0.011; kNN gain 72% YSO | stands |
| Rows: all 123,496, 3 two-class groups kept | build | drop mixed groups | - | 6 rows | stands (negligible) |
| Target: 15 bottom classes | build | merge AGN/QSO | see overlooked 1 | - | stands, option B there |
| Columns: source's 152; `n_non_det_after_fid` kept | build | carries timing | id-year proxy adds nothing | 0.003 recorded | stands |
| Cleaning: -999, `sgscore1 == 0.5` to missing | build | - | - | - | stands |
| Split: grouped by star, 3x3, fill-in | build/12-09 | sky-tile split | gamer: 2 test rows within 1 arcsec of training | YSO 0.52 to 0.91 | stands |
| Accepted warning `task_group_labels_mismatch` | build | - | - | 3 of 5,780 | stands |

No decision is weakened or falls, so no per-decision reflections beyond overlooked 1.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

Position: **ship.** The task (source rows, source labels, source features, star-grouped fill-in split, log loss) holds
on every count the claim auditor re-ran. I defend issues 1, 2, 3 and 4 and the build choices. I concede issue 5
(`all_rows`) to `context="none"`, and I concede text fixes and two notes.

**1. Issue 5, same-star context `all_rows`: concede to `none` (precedent checker's b)**

* **What still holds.** The facts behind B reproduce: both ids' light curves exist at the 9 June 2020 cut; the stream
  has same-star pairs about as often as the labelled set (9.01% vs 9.47%, claim auditor); the twin is label-blind,
  unlike kepler's channel (shipped rows counted after a label filter). The split auditor finds `all_rows` consistent
  with SPLIT-23's "what is known about a new group". Pooling gains 0.0063 (claim auditor); nothing else of the group
  is exploitable (group mean 0.0014, group size 0.0008, id number 0.0007, all at the noise edge; task gamer).
* **Why I cannot hold it.** SPLIT-23 (Must) lets the *cited* use case decide. The definition itself says "the
  source's broker scores each id alone, so the task allows more than it did". The three `all_rows` cases in the
  SPLIT-23 table (sat11, protein, huesken) each have an actor who reads the group together; the broker does not. On
  the same day the same curator closed kepler's read with "we also don't allow transductive learning", and
  LEAK-9 (Should) puts the line at the protocol: a model reads the training side and each test row. Under `none`
  the honest score does not move (0.2116), and the 0.0062 stays in the notes as a measured, unused channel.
* **Best case left for `all_rows`.** An astronomer building a sample can see that two ids sit at one position, and
  the twin is label-blind. If the curator holds that, take a with c (a SPLIT-23 cases row naming the label-blind
  test), so the line is explicit for the next star dataset. I would not recommend it.

**2. `sky_object` numbered in oid order: renumber, no decision needed**

* As a feature it gains nothing: -0.00005 (devil's advocate), 0.0007 within a noise floor of -0.0018 to +0.0013
  (task gamer). It is the group column, not a feature, and the kit's rows are shuffled (Spearman 0.0002).
* Still, it ships with the data and carries the discovery time the definition drops on purpose (`delta_mjd_fid`).
  Hashing the numbers (and the blind reviewer's `star_` to `source_` prefix, since QSOs and SNe are not stars) costs
  nothing and changes no score. With point 1 conceded the read is closed anyway; renumbering is a clean-up the
  mediator can make without the curator.

**3. AGN/QSO disputed labels: keep 15 classes, add the note (devil's advocate's A)**

* SEL-1 (the source's own task) and the paper's taxonomy: AGN vs QSO (host- vs core-dominated) is the broker's
  class boundary, and `sgscore1` alone separates them at ROC AUC 0.914, so the class carries physical signal, not
  only convention.
* Merge (B) changes the source's task and drops a distinction users query; drop (C) needs a SIMBAD cross-match we do
  not hold and selects on label agreement, removing the hard cases (the kind of label-based row selection kepler's
  rows were dropped *for*, not by).
* Concede the fact: Appendix C.1's 2,420 inconsistent sources (17% of AGN, 6% of QSO) and the pair's 21.9% share of
  the log loss belong in `curation_comments`. Label noise adds a floor; a strictly proper score still ranks a
  calibrated model above a wrong one (MET-8), and balanced accuracy weights AGN no less.

**4. Metric: plain `log_loss` stands (issue 3 A)**

* MET-8 (Should) and MET-5: the paper reports several metrics and fixes no decision; the user thresholds per query,
  so probabilities serve the use case. Four tuned models rank the same under log loss and macro recall.
* Against a class-balanced weight: SLSN has 4 to 12 test rows per fold (claim auditor), SNIbc about 30. Weighting
  each class equally makes 8 supernovae count as much as 13,000 eclipsing binaries, so the fold score would hang on a
  handful of rows; that is a resolution problem (MET-4's reason to overrule a metric that separates models poorly).
* The 1.125 figure is re-weighting to the *stream's predicted* mix, not class balance, and it uses the broker's
  outputs as the prior (the domain practitioner rejects that option too). It is a `Selection Bias` fact, already
  in the record.
* Concede: the domain practitioner's re-ranking check (five model families, with and without class weights, 9
  splits) is cheap and decisive; if balanced log loss re-ranks them, the curator should see it. Until then a: keep,
  and state the 1.125 figure and the per-class row counts in the metric reason.

**5. Mean magnitude and failed fits: concede both as text, no task change**

* `Std / Meanvariance` returns `mean_mag` to 1e-15 (column auditor). The source's classifier has the same 152
  features, so the task is the source's (SEL-1); the comment that the magnitude is "left out" is wrong and should say
  it is recoverable, as in the source. Dropping `Meanvariance` departs from the source and is incomplete (`SPM_A`
  tracks brightness at Spearman -0.9).
* Harmonic amplitudes to 2.2e13 mag, `MHPS_ratio` to 1e17: fit failures as in the source's file, informative
  (1-day alias, LPV/QSO-heavy). Minimal preprocessing: keep, add one note for scaled or neural models.

**6. Text slips: concede all**

* `splits_comment` and the Review's validity line: "random 0.2094 vs grouped 0.2090" has the sign reversed; use the
  record's own 0.2099 vs 0.2116 (random about 0.002 lower, from the twins).
* "Coordinates agree to about 1e-5 deg": median 5.8e-5, 99% under 2e-4; write "about 1e-4 deg (0.2 arcsec)". The
  pairing argument is unaffected.
* YSO neighbours "540 of 541": state the neighbour definition, or the reproduced 656 of 657.
* The outputs file holds all 868,371 ids, labelled included; the "22-31%" `sgscore1 = 0.5` range leaves out SLSN.
* "Departure from htru2": htru2 is `No` as a duplicate of `htru2_2`, still undecided (precedent checker); cite that,
  and lean on kepler and swan_sf (measured SEL-12 keeps) instead.

**7. Decisions that stand untouched**

* Issue 1 A (SEL-12, Should): LightGBM 0.509 vs GRU 0.795 and CNN 0.907, a margin far beyond tuning noise; the
  deployed broker is a forest on these features. Consistent with kepler and swan_sf.
* Issue 2 B (`Selection Bias`): AUC 0.946; consistent with sdss_17, kepler.
* Issue 4 A (`gal_l`, `gal_b`): worth 0.0095; the sky-kNN gain (0.0047) is 72% YSO clustering, which a deployed
  classifier also sees under fill-in; consistent with sdss_17.
* Split `L-FILL.unit`, grouped by star (SPLIT-36, SPLIT-24): 0 stars across sides in 9 splits; 1° sky tiles cost
  0.0013, 5° tiles 0.006, almost all YSO, already noted.
* Rows, target, cleaning, accepted warning: no report argues a change.

**Rebuttal**

Read the critic's opening brief and its re-ranking table. No new compute.

| Critic's point | Answer | Why |
|---|---|---|
| 1. `all_rows` to `none` (b) | **Concede** | Same as my point 1. SPLIT-23 (Must) asks what the cited actor reads, and the broker scores each id alone. |
| 2. Renumber `sky_object` | **Concede** | Same as my point 2. It is a cleaning fix and needs no decision. |
| 3. AGN/QSO note (A) | **Concede**, with one added fact | The critic's run shows that merging AGN and QSO in scoring changes no model's rank among the nine. So the disputed boundary adds a floor to the score but does not re-rank models. The note is enough. |
| 4. Metric: reopen, recommend b | **Concede the reopen; dispute the recommendation** | Conceded: the reason "four tuned models rank the same" is false on nine models (Kendall tau 0.44), so it must be rewritten either way. Disputed, for three reasons. (i) Most of the swaps are models trained with class weights. Class-weighted logistic regression goes from 8th to 2nd, and its plain loss of 0.605 is worse than plain logistic regression's 0.280. So the balanced score mainly rewards training on the same uniform prior it scores with, more than better class separation. (ii) Both scores put the same model first (class-weighted regularised LightGBM). (iii) The volatility argument stands and is still unmeasured: SLSN has 4 to 12 test rows per fold, and the critic's run has only one repeat with no fold-level numbers. My recommendation stays a (plain log loss, reason rewritten with the critic's table). b is a reasonable second-curator call on MET-5's tuning clause, and the case for it is stronger if a per-fold SD of the balanced score turns out smaller than the gaps between models. |
| 5. `mean_mag` comment and fit failures (a) | **Concede** | Same as my point 5. |
| 6. Text slips | **Concede** | Same as my point 6. One item added: the "rank the same" sentence in the metric reason. |
| 7. htru2 wording | **Concede** | Same as my point 6, last bullet. Issue 1 stands on its own measurement. |

Still in dispute: only point 4's recommendation (a against b). The facts behind it are agreed.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

New evidence: 9 models on the shipped repeat 0 (3 star-grouped folds), out-of-fold over all 123,496 rows; each scored
by plain log loss, class-balanced log loss (mean over classes of the class's mean loss = row weight 1/n_class),
log loss with AGN and QSO merged, pooled within `sky_object`, and macro recall.

| Model | plain | class-balanced | AGN+QSO merged | pooled | macro recall | rank plain / balanced / macro recall |
|---|---|---|---|---|---|---|
| LightGBM regularised, class-weighted | 0.191 | 1.176 | 0.147 | 0.186 | 0.727 | 1 / 1 / 1 |
| LightGBM regularised | 0.194 | 1.394 | 0.152 | 0.189 | 0.679 | 2 / 3 / 3 |
| LightGBM hessian floor 1 | 0.213 | 1.530 | 0.171 | 0.207 | 0.673 | 3 / 6 / 4 |
| logistic regression | 0.280 | 1.421 | 0.238 | 0.273 | 0.592 | 4 / 5 / 5 |
| random forest | 0.288 | 1.561 | 0.242 | 0.285 | 0.550 | 5 / 7 / 7 |
| random forest, balanced | 0.310 | 1.409 | 0.264 | 0.306 | 0.573 | 6 / 4 / 6 |
| extra trees | 0.360 | 1.713 | 0.310 | 0.357 | 0.488 | 7 / 8 / 8 |
| logistic regression, class-weighted | 0.605 | 1.322 | 0.541 | 0.588 | 0.691 | 8 / 2 / 2 |
| kNN 50 | 0.809 | 5.348 | 0.720 | 0.774 | 0.352 | 9 / 9 / 9 |

Kendall tau plain vs class-balanced 0.44 (9 models). Plain, merged and pooled give the same order on all nine.

**1. Group context `all_rows` should go to `none` (issue 5 B weakened; recommend reopen)**

* **Decisive fact:** the definition itself says "The source's broker scores each id alone, so the task allows more
  than it did" (`grouping.definition`). SPLIT-23 (Must) lets the cited use case decide what is known about a group;
  every `all_rows` case under it (sat11, protein_model_quality, huesken) has an actor who reads the group together.
  Here the cited actor does not.
* **Same-day precedent:** kepler_dr24_tce_vetting, same leaf L-FILL.unit, grouped by star, 2026-12-09: Andrej moved
  `all_rows` to `none`, "we also don't allow transductive learning", and kept the honest sibling information as
  summaries computed over the whole run. LEAK-9: the benchmark's protocol reads the train side and each test row's
  own features only.
* **Alerce's analogue of kepler's c was measured and carries nothing:** sibling features from all ids at the cut
  (F3) gain 0.0003; the 0.0062 pooling gain is a test-time ensemble over two light curves of one label, i.e. a read
  of other test rows. Kepler's closing cost nothing because the summaries kept the honest gain; here closing costs
  nothing because there is no honest gain to keep (claim auditor 0.0063; my run: pooling helps every model by
  0.003-0.017 and changes no ranking).
* **What holds for B (conceded):** the twin is label-blind, exists at the cut, and the stream has pairs as often
  (9.0% vs 9.5%); kepler's channel came through a label-filtered count. That is a real difference, but SPLIT-23
  asks what the actor reads, not what exists.
* **Options:** (a) keep `all_rows` and write the label-blind distinction into the grouping text; (b) `context="none"`,
  the 0.0062 kept as a `Potential leak, kept on purpose:` / protocol note (the 2026-12-01 state); (c) b or a plus a
  SPLIT-23 Cases row naming the test (actor reads the group, or label-blind group rows held at the cut).
  **Recommend b.** Reflection: the 12-01 recommendation switched from "what the source does" to "what the actor
  holds"; SPLIT-23 names the former, and kepler's decision the same day applied it.

**2. Renumber `sky_object` randomly (new; cheap either way)**

* `factorize(first_oid, sort=True)`: numbers follow the ZTF id, which encodes first-alert year; class mix by decile
  runs from 54% EB (decile 0) to 76% QSO (decile 9) (column auditor). It carries the discovery-date information the
  definition drops on purpose (`delta_mjd_fid`).
* Gain as a feature is within noise (gamer 0.0007, DA -0.00005): conceded, it is not a leak today. But under
  `all_rows` the group column is declared context a method may read, and any shipped column ordered by class is a
  trap for a future model. Blind reviewer: the `star_` prefix is wrong for QSOs and SNe.
* **Options:** (a) keep; (b) number groups in a seeded random order (one line in `_clean`), optionally prefix
  `source_`. **Recommend b** whatever point 1 decides; it is a cleaning fix (no task change), so it can go in
  without a decision if the mediator agrees.

**3. AGN/QSO disputed labels: note, not merge or drop (concede DA's A)**

* Source Appendix C.1: 2,420 labels inconsistent with SIMBAD (17% of AGN, 6% of QSO); the pair is 21.9% of the
  log loss (DA). My run: merging AGN+QSO in scoring lowers every model's loss by 0.04-0.06 but leaves the order of
  all nine models unchanged, so the disputed boundary adds a floor, not a re-ranking.
* **Options:** (A) note with the appendix numbers and the 22% share; (B) merge to 14 classes (departs from the paper
  and the broker; loses a science distinction); (C) drop the 2,420 (needs a SIMBAD cross-match we do not hold;
  selects on label agreement). **Recommend A**; it is a new curation note, not a decision change.

**4. Metric: the recorded evidence for plain log loss does not hold on a wider model set (issue 3 A weakened; reopen)**

* **Decisive fact:** the metric reason says "log loss and macro recall rank four tuned models the same". On nine
  models they do not: class-weighted logistic regression is 8th of 9 on plain log loss and 2nd on macro recall and
  on class-balanced log loss; balanced RF 6th vs 4th; Kendall tau plain vs balanced 0.44. Class-balanced log loss
  orders the nine almost exactly as the paper's tuning criterion (macro recall) does, and stays a proper score.
* MET-5: the paper "tunes the random forests' hyper-parameters by macro recall in a 5-fold cross-validation"
  (claim auditor, verified), which is one of MET-5's named marks of a deliberate choice; the precedent checker calls
  the departure stated but notes Andrej's CC ("multiple metrics") understates it. MET-6/MET-8 argue against a hard
  metric, not against class weighting.
* Plain log loss weights the catalogues' mix (EB+RRL+QSO 78% of rows), which neither the stream (1.125 / 1.046
  reweighted) nor a one-class-per-query user faces (domain practitioner).
* **Against balanced (stated):** it is volatile: SLSN has 24 rows (4-12 per test fold), so one confident miss moves
  the score; values 1.2-1.5 vs 0.19-0.31 show the rare classes dominate. My run is one repeat.
* **Options:** (a) plain `log_loss` (implemented), the reason rewritten to drop the "rank the same" claim and give
  this table; (b) `log_loss` with a class-balanced scoring weight (1/n_class), origin context, citing the paper's
  macro tuning; (c) stream-mix weights (not recommended: uses the broker's own outputs). **Recommend b**; if the
  curator weighs the SLSN volatility higher, a with the rewritten reason. Either way the current reason is wrong.

**5. `mean_mag` comment and failed fits: text, not task (concede the task stays)**

* `Std / Meanvariance` returns the dropped mean magnitude to 1e-15 on every row with a light curve (column
  auditor); SPM_A tracks it too. The comment's reason ("so the model does not learn the magnitude distribution")
  is false as written. Same in the source's classifier, so the task is as published.
* Harmonic amplitudes to 2.2e13 mag on 8.4% of rows, MHPS ratios to 1e17, GP_DRW_tau to 2.5e7 d: fit failures kept
  as in the source; harmless to trees, damaging to scaled models.
* **Options:** (a) rewrite the mean-magnitude bullet (recoverable, as in the source) and add a fit-failure note;
  (b) also drop `Meanvariance_*` (incomplete: SPM_A stays); (c) set Harmonics_mag > 10 mag to missing.
  **Recommend a**, text fixes.

**6. Text slips (text-fix list, no decision)**

* `splits_comment` and a curation note: "The source's random split of ids scores the same (0.2094 against 0.2090
  grouped)" has the sign reversed against the record's own issue 5 numbers (0.2099 random vs 0.2116 grouped) and
  the claim auditor (0.2088 vs 0.2130; twins 0.261 vs 0.279). Random scores ~0.002-0.004 lower, from the twins.
* "agree to about 1e-5 degrees" (grouping, splits_comment, curation note, issue 5 evidence): median 5.8e-5, 99%
  2.0e-4 deg; say ~1e-4 (0.2 arcsec).
* "540 of the 541 YSOs": not reproduced (656 of 657 under nearest labelled other star within 1'); state the
  neighbour definition.
* Outputs file "for the unlabelled objects" holds all 868,371 ids; sgscore1 = 0.5 "supernovae 22-31%" omits SLSN
  (4%); the metric reason's "four tuned models rank the same" (point 4).

**7. The htru2 departure is overstated (issue 1 A stands; text)**

* Precedent checker: `htru2` is `No` as a duplicate of `htru2_2`, which is still undecided, so "departure from
  htru2" cites a duplicate rejection (not precedent). Issue 1 stands on its own measurement (LightGBM 0.509 vs GRU
  0.795 / CNN 0.907) under SEL-12's "competitive" clause, as kepler and swan_sf did. Fix: cite SEL-12 and kepler /
  swan_sf, drop the htru2 departure wording.

Decisions conceded as standing: issue 1 A (measured margin), issue 2 B (`Selection Bias`, AUC 0.946), issue 4 A
(`gal_l`/`gal_b`; kNN gain 72% YSO, disclosed), rows, target, cleaning, split leaf.

**Rebuttal**

The advocate concedes points 1, 2, 3, 5, 6 and 7 on the same options I recommend: context `none` (b), renumber
`sky_object`, an AGN/QSO note (A), text plus a note for the mean magnitude and the failed fits, the text fixes, and
issue 1 standing on SEL-12 with kepler and swan_sf. Points 1 to 3 and 5 to 7 are agreed.

**Point 4, the metric, is still disputed.**
* The advocate keeps "four tuned models rank the same" and says the re-ranking check would decide. That check ran
  (opening table). On nine models the claim fails:
  * Kendall tau between plain and class-balanced log loss is 0.44.
  * Class-weighted logistic regression is 8th of 9 on plain log loss but 2nd on balanced log loss and 2nd on macro
    recall. Balanced random forest is 6th on plain and 4th on balanced.
  * So the reason given for issue 3 A is false as written. Under a, the curator still has to rewrite it.
* I concede the volatility point in part. SLSN has 4 to 12 test rows per fold, and my run used one repeat. If the
  balanced score's spread across the 9 splits swamps the gaps between models, MET-4's resolution argument wins and a
  stands, with a corrected reason.
* Decisive check for the mediator (short): score both metrics on all 9 splits for the top 4 models above.
  Measure the per-split SD of each metric, the pairwise rank agreement, and whether the order changes from repeat to
  repeat.
* The advocate is right that 1.125 is a stream-mix figure, not class balance. My case for b rests on the paper's
  macro-recall tuning (MET-5's "tunes ... by") and on the ranking evidence above, not on 1.125.
* Recommendation unchanged: b if the 9-split check shows stable ranks, otherwise a. Under either option the metric
  reason must be rewritten.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict**

Nothing that changes the task. Every load-bearing claim reproduces within a few thousandths. Two small text
inaccuracies (within-star coordinate agreement, random vs grouped score) and one count not reproduced (YSO neighbours).

Models: LightGBM 4.7.0, `min_sum_hessian_in_leaf=1`, 100 rounds, declared split repeat 0 (3 grouped folds) unless stated.

**Table (claim numbers from the claim list)**

| # | claim | test | result | evidence |
|---|---|---|---|---|
| 3, 9, 11 | 123,496 labelled, all found one row each; features file 868,371 | count rows / unique oid / join | holds | 123,496 unique; 868,371; 123,496 found |
| 35 | 1,718 / 34,713 / 87,065 per top class | class counts | holds | exact |
| 20 | EB 31%, RRL 26%, QSO 21%, 24 SLSN | class shares | holds | 30.7 / 26.3 / 21.2%, 24 |
| 10 | label catalogues | `source` column | holds | CRTS N/S, Gaia DR2, MILLIQUAS, ASAS-SN, LINEAR, TNS, SIMBAD, Oh2015, RomaBZCAT, CV list |
| 5, 12, 21 | 152 features = paper's | count; paper Sec. 3 | holds | 152 shipped; paper "uses a total of 152 features" |
| 12 | paper leaves mean magnitude out for catalogue bias | paper text | holds | "excluded the mean magnitude ... to avoid that any bias in the labeled set magnitude distribution" |
| 13 | Spearman 0.53 n_non_det_after_fid vs delta_mjd_fid | recompute | holds | 0.534 (g), 0.554 (r) |
| 15 | missing up to 39%, 11 never | per-column NaN share | holds | 0.392; 11 |
| 15 | non-detection placeholders 4-31 per column; sgscore1 -999 for 3 | count `< -100`, `== -999` | holds | 4-31; 3 |
| 15 (implied) | no other -999 placeholders remain | shipped cells <= -900 | holds | 522 cells, all in `MHPS_ratio_1/2`, distinct values (heavy-tailed ratio, raw has no -999), not a code |
| 16 | sgscore1 = 0.5 for 7,378 (6.0%) vs 0.12% in band; LPV 38%, SNe 22-31%, QSO/AGN < 2% | counts | holds | 7,378 (5.97%); 0.119%; LPV 38.4%, SNIa 22.1, SNIbc 29.8, SNII 31.1, QSO 0.4, AGN 0.6 (SLSN 4.2%, outside the "22-31%" range, 1 of 24) |
| 16 | 0.5 is ZTF's code for PS1 source not in PSC | arXiv 2012.01544 | holds | "For PS1 sources that are not in the PS1 PSC, ZTF reports a probability score =0.5" |
| 17, 27 | 6,034 pairs at 1.5", 6,042 at 5"; 117,590 groups, 111,810 single, 5,780 multi (11,686 rows), max 4; 3 two-class | KD-tree on ra/dec; groupby | holds | exact on all |
| 17, splits_comment | galactic coordinates of a star's ids agree to about 1e-5 deg | within-pair \|db\| and sky separation | **refuted (magnitude only)** | median \|db\| 5.8e-5 deg, 90% 1.3e-4, 99% 2.0e-4 (separation median 5.8e-5 deg = 0.2"): about 6x the stated value; still far below any neighbour, so the pairing-through-coordinates argument stands |
| 18 | untuned LightGBM diverges: log loss 3.0, acc 0.85 | default LGBM fold 0 | holds | 3.21 / 0.850 |
| 17, 22, 46 | floor 1 gives ~0.209-0.21, acc 0.94 | grouped repeat 0 | holds | 0.213 / acc 0.940 / balanced acc 0.673 (claim 51: macro recall 0.673) |
| 19, 40 | gal only 1.21 vs class shares 1.73; without gal 0.220 vs 0.209 | refit | holds | 1.211 / 1.730; 0.223 vs 0.213 (gain 0.010) |
| 20, 8 | median g dets 25 vs 13; r mean mag 16.6 vs 16.2; \|b\| 30 vs 7 | features file | holds | 25 vs 13; 16.55 vs 16.23; 30.3 vs 6.8 |
| 20, 8 | <= 13 dets: log loss 0.33 vs 0.17; DSCT recall 0.08 vs 0.73; plane 0.147 vs 0.222 | OOF by subset | holds | 0.333 vs 0.174 (30,142 rows); 0.05 vs 0.72; 0.150 vs 0.227 |
| 20 | broker's predicted classes: other periodic 32%, YSO 11%, RRL 4%, QSO 3% | outputs file | holds in direction, not exactly tested | the "unlabeled_set" outputs file has 868,371 rows (labelled ids included); over all: OP 28%, YSO 9.8%, RRL 6.8%, QSO 5.0%; the claimed unlabelled-only shares are consistent |
| 38 | stream-mix log loss 1.125 | per-class OOF loss reweighted by predicted shares | holds in direction | 1.046 (weights from all 868,371 ids, not unlabelled only) |
| 26, 36 | ZTF17-20: 12,234 / 79,917 / 25,529 / 5,816; first-alert 2020: 4.7% labelled vs 1.2% unlabelled | id prefix | holds | exact; 4.71% vs 1.19% |
| 27, 29, 43 | stream same-star pairs 9.0% vs 9.5% (35,254 pairs); 2,050 stream ids (0.28%) next to a labelled id | KD-tree on gal_l/gal_b of all 868,371 (no ra/dec in features file) | holds | 9.01% vs 9.47%; 35,282 pairs; 2,078 ids (0.28%) |
| 29, 43, 50 | pooling gain 0.0062; multi-id rows 0.278 -> 0.212 | average OOF probabilities within `sky_object` | holds | 0.0063; 0.279 -> 0.212 |
| 28 | the source's random split scores the same (0.2094 vs 0.2090 grouped) | stratified 3-fold by id vs grouped repeat 0 | **weakened** | random 0.2088 vs grouped 0.2130; multi-id rows 0.261 vs 0.279. Random scores lower, as claim 49 itself says (0.2099 vs 0.2116); the 0.2094 vs 0.2090 sentence in splits_comment has the sign the other way and conflicts with the record's own numbers |
| 30 | 540 of 541 YSOs with a labelled neighbour < 1' share its class | nearest labelled id of another star within 1' | **count not reproduced**, substance holds | 657 YSOs with such a neighbour, 656 nearest same class. The neighbour definition behind 541 is not written down |
| 31 | SLSN 4-12 per test fold | declared splits | holds | [8, 8, 8, 8, 12, 4, 7, 11, 6] |
| 31 | EB+RRL+QSO 78% of rows carry 39% of log loss; OP+blazar+AGN 6% carry 38% | per-class share of OOF loss | holds | 78.2% rows / 37.4%; 5.8% rows / 36.1% |
| 31 | paper reports macro precision 0.57 / recall 0.76 bottom level; tunes by macro recall in 5-fold CV | paper (arXiv 2008.03311) | holds | abstract 0.57 / 0.76; "K-Fold ... k=5" scored by macro-recall |
| 21 | GB macro F1 0.71 one split vs BRF 0.61 one split; 0.59 20-split mean | paper | holds | 0.71; 0.61; 0.59 +- 0.01 |
| 27 | source splits 80/20 stratified random | paper | holds | 20 ShuffleSplit 80/20, stratified |
| 24 | Zenodo 4279623, 1.12 GB, md5, CC BY 4.0, 2020 | Zenodo page | holds | md5 f0c8c47f...e4, CC BY 4.0, 2020-11-18 |
| 53 | LEAK-16: no copies across splits | exact duplicate feature rows | holds | 0 duplicate rows |
| splits | grouping held in every split; 3 x 3 | check declared splits | holds | disjoint in all 9 |

Untested (cost, not doubt): claim 22/47 sequence-model test (API download + GPU); claim 26 forward vs
contemporaneous by year; claim 43 coordinate-coarsening variants; claim 52 early stopping / RF numbers; claim 20
AUC 0.95 labelled vs unlabelled; claim 13 "dropping them costs 0.003".

Implied claims: target is the real-world target (catalogue class; same labels the source trains on) - holds; split is
the use case's (unlabelled sources of the same period, stars not shared) - holds (0.28% of the stream sits next to a
labelled star). The time probe's `sorted_by_target` flag is about the raw file's order; the split is shuffled.
Metric: fallback log loss is computable on every fold, its reason's numbers reproduce, and the source's metrics and
tuning criterion are as stated.

**Refuted / weakened, ranked, with the mildest remedy**

1. splits_comment and curation note "the source's random split scores the same (0.2094 against 0.2090 grouped)" /
   "0.209 grouped by star and 0.209 by id": random-by-id scores about 0.002-0.004 lower (here 0.2088 vs 0.2130;
   multi-id rows 0.261 vs 0.279), as the record's own claim 49 (0.2099 vs 0.2116) says. Remedy: replace the
   sentence with the 0.2099 vs 0.2116 numbers ("random is about 0.002 lower, from the twins"). Text only.
2. "galactic coordinates agree to about 1e-5 degrees within a star" (curation note, grouping, splits_comment):
   median 6e-5 deg, 99% under 2e-4 deg. Remedy: "agree to about 1e-4 degrees (0.2 arcsec median)". Text only.
3. "540 of the 541 [YSOs] with a labelled neighbour under 1 arcminute share its class": my count is 656 of 657 for
   the nearest labelled id of another star; same conclusion. Remedy: state the neighbour definition or the
   reproduced count.
4. Minor wording: the outputs file "for the unlabelled objects" holds all 868,371 ids (labelled ones included);
   the sgscore1 = 0.5 share for supernovae "22-31%" leaves out SLSN (4%, 1 of 24).

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Files**
The Zenodo tar holds three files; all are on disk and accounted for: labelled set and features file read; the
unlabelled-set classifier outputs left out with a stated reason (source model output, no label). No finding.

**Verdict**
No timing leak: every one of the 152 features is computed from the ZTF light curve / alerts at the 9 June 2020 cut or
from pre-existing catalogues (AllWISE, PS1 star-galaxy score); the label comes from external catalogues the feature
code never reads; the catalogue name/id columns are dropped. The dtype probe flags 0 of 152. Three findings, none of
them a leak in the timing sense; ranked below.

**Column table (by family; 152 features, all float64)**

| columns | meaning | known at prediction? | dtype and cleaning | verdict |
|---|---|---|---|---|
| Amplitude, AndersonDarling, Autocor_length, Beyond1Std, Con, Eta_e, ExcessVar, Gskew, LinearTrend, MaxSlope, MedianAbsDev, MedianBRP, PairSlopeTrend, PercentAmplitude, Q31, Rcs, Skew, SmallKurtosis, Std, StetsonK (_1 g, _2 r) | FATS-style variability statistics of each band's light curve | yes (light curve to the cut) | numeric; missing 7.4% (g) / 16.4% (r) = band with < 6 detections; ranges plausible | fine |
| Meanvariance_1/_2 | Std / mean magnitude | yes | numeric | fine as a feature, but see finding 1: with Std it returns the dropped mean magnitude exactly |
| GP_DRW_sigma/tau, IAR_phi, SF_ML_amplitude/gamma, Pvar, ExcessVar | stochastic-variability model fits | yes | numeric; GP_DRW_tau up to 2.5e7 days (32+20 rows >1e5), SF_ML pinned at fit bounds (-0.5, 15, 3) | fine (fit bounds/failures as in source; see finding 2) |
| Multiband_period, Period_fit, delta_period_1/2, Power_rate_* , Psi_CS, Psi_eta | periodogram period, its false-alarm/fit, band-period differences, power ratios, folded-curve stats | yes | numeric, Multiband_period / Period_fit never missing | fine |
| Harmonics_mag_1..7, Harmonics_phase_2..7, Harmonics_mse (_1/_2) | Fourier-series fit at the period | yes | numeric; **amplitudes up to 2.2e13 mag**, 10,333 rows (8.4%) with Harmonics_mag_1_1 > 1e3 | cleaning question, finding 2 |
| MHPS_low/high/ratio | Mexican-hat power spectrum (two time scales) | yes | numeric; MHPS_ratio from -6e14 to 1.3e17 (ratio of near-zero powers) | as in source; finding 2 |
| SPM_A, beta, chi, gamma, t0, tau_rise, tau_fall | supernova parametric model fit to difference flux | yes | numeric; t0 clipped at +-50, beta/tau at 1/100 (fit bounds); SPM_chi to 1.2e7 | fine; SPM_A tracks brightness (Spearman -0.89/-0.92 with mean mag), see finding 1 |
| delta_mag_fid, positive_fraction | magnitude range; share of positive difference fluxes | yes | numeric | fine |
| n_non_det_before_fid, n_non_det_after_fid | non-detection counts before / after first detection | yes, but carries discovery timing (median after-fid: SNe 1-4, stars 17-51) | numeric counts | fine; timing caveat already stated in curation_comments (Spearman 0.53 with dropped delta_mjd_fid) |
| dmag_first_det_fid, dmag_non_det_fid, last/max/median_diffmaglim_before_fid, max/median_diffmaglim_after_fid | depth of non-detections, rise at first detection | yes | -999 placeholders set to missing (none <= -99 left); missing 31-39% = no non-detection before first detection | fine |
| g-r_max, g-r_mean, g-r_max_corr, g-r_mean_corr | ZTF colours (raw and reference-corrected) | yes | missing of _corr 58-74% for SNe vs 3-27% others (no reference source under a transient) | fine (physical, not recording artefact) |
| W1-W2, W2-W3, r-W2, r-W3, g-W2, g-W3 | AllWISE colours and ZTF-AllWISE colours | yes (AllWISE predates) | missing 69-83% for SNe (host too faint/no match) | fine |
| gal_l, gal_b | galactic coordinates | yes | numeric | fine for timing; footprint signal disclosed in comments |
| sgscore1 | PS1 star-galaxy score | yes | -999 and 0.5 code set to missing (6.0%); checked | fine |
| rb | median real-bogus score of alerts | yes | numeric 0.56-0.97 | fine |
| sky_object (group, not a feature) | star id over ids within 1.5" | n/a | numbered in oid order: see finding 3 | question |

No constant or near-constant column; no pair of identical columns; no value <= -99 left in any feature.

**Problems, ranked**

1. **The dropped mean magnitude is in the features exactly** (claim consistency, not a leak). `Std_b / Meanvariance_b`
   equals the source's `mean_mag_b` to 1e-15 on all 114,297 (g) and 103,301 (r) rows with a light curve
   (corr 1.00000, |diff| p95 7e-15). `curation_comments` says the mean magnitude is "left out" so the
   model "does not learn the magnitude distribution of each class's catalogues"; that reason does not hold, since
   any model that forms a ratio (or a tree splitting on both) has it. `SPM_A` also tracks it (Spearman -0.89/-0.92).
   The source's classifier has the same property (it uses Std and Meanvariance), so the task is as in the source.
   Mean magnitude is known at the prediction point; the concern is only catalogue selection, and the comments already
   find the labelled set not brighter (16.6 vs 16.2). Options: (a) keep, rewrite the bullet to say the mean magnitude
   is recoverable from Std/Meanvariance as in the source's classifier (recommended: mildest, matches source);
   (b) drop Meanvariance_1/_2 (departs from the source; SPM_A still carries brightness, so incomplete).
2. **Failed-fit values kept as numbers** (cleaning question, `cleaning_features.md` impossible values). Harmonic
   amplitudes reach 2.2e13 mag; 10,333 rows (8.4%) have Harmonics_mag_1_1 > 1e3, mildly LPV- and QSO-heavy (LPV 18%
   vs 11% overall, QSO 25% vs 21%; median Multiband_period 0.99 d vs 0.31 d, i.e. the 1-day alias; follow-up). Also
   MHPS_ratio +-1e14-1e17, GP_DRW_tau to 2.5e7 d, SPM_chi to 1.2e7. As in the source's features file and its random
   forest; harmless to trees, damaging to scaled/neural models. Options: (a) keep as in source, add one note that
   these are fit failures (recommended: the failure pattern carries class information and the source keeps it);
   (b) set Harmonics_mag > some bound (e.g. > 10 mag) to missing, which loses nothing for trees given the missing flag.
3. **`sky_object` numbering encodes discovery time and class.** Groups are numbered by their first oid, and ZTF oids
   are issued in time (deciles of the number: 0 = ZTF17, 1-6 = ZTF18, 8 = ZTF19, 9 = ZTF19/20); the class mix by
   decile runs from 54% eclipsing binaries (decile 0) to 76% quasars (decile 9). It is the group
   column, "not a feature", and the kit's rows are shuffled (row order vs sky_object Spearman 0.0002), so only a
   method reading the group under `context=all_rows` could use the number; it carries the discovery-date information
   the definition drops on purpose (`delta_mjd_fid`, `last_mjd_before_fid`). Remedy (mildest): number groups in a
   hashed or random order instead of oid order.

Nothing found for: proxy codes left (all -999 handled), reversed encodings, ordinal codes (none), post-outcome fields,
label-encoding ids (oid, source, id_source dropped), unused files.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict: right with notes**

**Tree walk (SPLIT-36)**

| Question | Answer | Evidence |
|---|---|---|
| Collection type | Survey (record tag) | ZTF's own sources, labelled by cross-match with catalogues |
| [SUR.meets] | sources the survey observed that the catalogues did not label, inside what it covered → **Fill-in step** | use case and time basis: the paper classifies the 868,371 ids of the same 9 June 2020 cut |
| [FILL.later] | no | the unlabelled ids are not later: first-alert year 2020 for 1.2% of them against 4.7% of the labelled ids (time basis) |
| [FILL.scattered] | scattered | the unlabelled sources lie among the labelled ones on the sky. They sit closer to the plane (median \|b\| 7 against 30), but the data has plane rows. This is covariate shift (`Selection Bias`), not a missing place |
| [FILL.units] | yes | one star gets several ZTF ids (5,780 groups, 11,686 rows). The 1.5″ link is calibrated (SPLIT-24): 6,034 pairs within 1.5″ against 6,042 within 5″, and 99.95% of pairs share the class. The use case meets new stars: only 0.28% of stream ids lie next to a labelled id |
| Leaf | **L-FILL.unit**, Grouped · `RetrospectiveFillIn` | same as `split_leaf`, the grouping and `required_split` |

**Shipped split, measured**

| Fact | Value |
|---|---|
| Repeats × folds | 3 × 3 |
| Test sizes | 41,126 to 41,223 |
| Stars on both sides | 0 in all 9 splits |
| Smallest class count in a test fold | 4 (SLSN) |

| Split (LightGBM, min_sum_hessian 1, 400 trees, 3 folds) | Log loss | Accuracy | YSO log loss |
|---|---|---|---|
| Shipped, star-grouped (repeat 0) | 0.2274 | 0.9445 | 0.434 |
| Sky tiles 1° (35,912 tiles) | 0.2287 | 0.9441 | 0.583 |
| Sky tiles 5° (1,968 tiles) | 0.2335 | 0.9427 | 0.845 |

The star-grouped and 1° splits differ by 0.0013. The 5° split costs 0.006, and almost all of it is the young stellar
objects: 1,740 rows × 0.41 ≈ 0.0058 of the 0.006. The superluminous and Ibc supernovae move too, but they hold 24 and
about 100 rows.

**Findings, ranked**

1. **Hidden spatial groups: only the young stellar objects, and already disclosed (note).**
   - The nearest labelled other star often carries the same class, well above chance:

     | Distance to nearest other star | Rows | Same class | Chance |
     |---|---|---|---|
     | 10–60″ | 1,295 | 70% | 15% |
     | 60–300″ | 15,117 | 52% | 21% |

     YSOs carry the strongest version: 99.8% at 10–60″ (448 rows) and 96% at 1–5′ (723 rows).
   - The `splits_comment` already states this cue and its sky-tile cost (0.52 to 0.91). My run gives 0.43 to 0.85.
   - Under fill-in, an unlabelled source in a star-forming region can use the same cue, and the broker predicts YSO for
     11% of the stream. So the cue is not a split error.
   - It is still unknown whether an unlabelled source next to catalogued YSOs is often *not* a YSO, since the
     catalogue passed over it. That question belongs under `Selection Bias`. Mildest remedy: none for the split. The
     current note is enough.
2. **The later stream is untested (note, inherent to the leaf).** The use case updates classes daily for newly found
   sources with shorter light curves. Every feature is read at a single cut, so a forward split cannot be built
   honestly. The time basis names this as untested, as SPLIT-32 asks. No action.
3. **`sorted_by_target` in the time probe is harmless.** It reads the raw labels file, which is sorted by class.
   `_clean` re-sorts by `oid`, and the folds are random over stars, so the raw order never reaches a split.
4. **Same-star context (`all_rows`) fits SPLIT-23.** Both ids exist at the cut, and the stream has same-star pairs as
   often as the labelled set (9.0% against 9.5%). Nothing found against it.
5. **No temporal checks apply.** This is not a temporal split, and the later-rows probe skipped it.

Attacks that found nothing: no stars on both sides; the group probe's IID-vs-grouped gap is -0.007 (noise); the link
does not chain beyond 1.5″ in a way that matters.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

**Actor.** I am an astronomer who uses the ALeRCE broker. Each day the light-curve classifier assigns class probabilities to every ZTF source with at least six detections. I query one class above a probability cut and use the result to build a sample: variable stars or AGN for a population study, or supernova candidates for a photometric sample or for spectroscopic follow-up. The broker team is the second actor: it retrains the classifier and decides when the classes are good enough to publish.

**Fit: approximate (agrees with the declared `fit="approximate"`)**

The rows, labels, features and model are the broker's own. The labelled rows differ from the sources I meet in two ways: they have longer light curves, and they come from catalogues with their own class mix and sky footprint. `fit_reason` names both gaps with numbers, which is what USE-8 asks for when a selection the setting does not share is present. USE-9 offers no direct alternative: "classify catalogue-listed sources" is not a decision anyone makes, because those sources are already labelled.

**Questions 1-5**

1. **Inputs.** I hold every feature at the cut. Each one is computed from the ZTF light curve, the alerts' real-bogus score, the PS1 star-galaxy score, AllWISE colours or galactic position, and none reads the catalogue label (USE-3, USE-6). The catalogue that gave the label (`source`, `id_source`) is dropped, as it should be. The broker always has some inputs that are missing here: the stamp classifier's output and host-galaxy context, such as the distance to the nearest source, which the 2025 classifier added. Neither is a leak, and their absence does not change the task. Light-curve length is the real input gap: the stream median is 13 g detections, the labelled median 25.
2. **Target.** I act on the class probability of one class at a time. Fifteen probabilities are what I consume (USE-5). For the transients, a supernova specialist acts on the class early, within days of discovery, to trigger spectroscopy. Here a supernova is classified from its full light curve up to 9 June 2020, so that use is served only for a photometric sample built after the fact. `fit_reason` already says "the supernovae are scored on full light curves". It stays a note, not a new gap.
3. **Row and test set.** One row is one ZTF id, the unit the broker classifies. A grouped-by-star test set of sources from the same period stands for the period's unlabelled sources (fill-in). Per the definition's notes, I would not face same-star leakage: only 0.28% of stream ids neighbour a labelled id. The test set is not the faint, short-light-curve, plane-heavy stream I actually query. That is the named gap.
4. **Would I use it?** Yes. This feature set and random forest are what the broker ran in production, and the 2025 update keeps the same design with more features. I would distrust the model in two places. Delta Scuti recall falls to 0.08 on short light curves. QSO, AGN and Blazar labels partly encode the catalogues' definitions and footprints: AGN come from SDSS spectroscopy (Oh et al. 2015), so some of their separation reflects the catalogues rather than physics. The `Selection Bias` marker and the kept `gal_l`/`gal_b` note cover the latter.
5. **Metric: partly.** A proper probability score fits my threshold-per-query use (MET-8), and the paper picks no single criterion (MET-5). Hard-label macro recall is the wrong choice here (MET-6). The gap is in the class weighting. Log loss averages over the catalogues' class mix: eclipsing binaries, RR Lyrae and quasars make up 78% of the rows. That mix is an accident of which catalogues exist, not the mix I query or the stream's. The record states that re-weighting the test rows to the stream's predicted mix moves log loss from 0.209 to 1.125, so the weighting is not a small detail. I query one class at a time, and the paper tuned by macro recall because of exactly this imbalance. What I would choose is a class-balanced log loss: each class gets equal weight through a scoring-only row weight of 1/n_class, which `log_loss` already supports.
   Options for the curator:
   - (a) keep plain `log_loss`. The record measured that it ranks four tuned models the same as macro recall. That is weak evidence, because four models from two families cover a narrow range.
   - (b) declare `log_loss` with a class-balanced scoring weight, origin context, citing the paper's macro tuning.
   - (c) re-weight to the stream's predicted mix. Not recommended: it uses the broker's own outputs as the prior.

   Recommendation: (b) if a check on the 9 splits shows that it changes the ranking of a wider model set (LightGBM, RF, balanced RF, logistic regression, kNN, with and without class weights). Otherwise (a), with the 1.125 figure stated in the metric reason. This is a question, not a finding, until that check runs.

**Gaps ranked by how much they change the task**

1. **Light-curve length.** Labelled sources have longer curves than the stream (log loss 0.33 against 0.17 at 13 or fewer detections). This is named in the fit, and it is the main reason the fit is approximate.
2. **Class mix and catalogue footprint.** These are named (`Selection Bias`). They interact with the metric's class weighting (point 5).
3. **Supernovae on full light curves.** The early follow-up decision is not tested. This is named in the fit.
4. **QSO/AGN/Blazar labels partly reflect the catalogues' definitions.** This is a label-semantics caveat. It belongs inside the `Selection Bias` reading and is not a separate issue.

**What an expert would change**

Only the metric weighting (point 5) is open. An expert might also report the hierarchical top level (transient, stochastic, periodic) as a secondary view, but shipping the 15 classes is right. Nothing in the inputs, rows or split needs to change.

**Sources**

- Sanchez-Saez et al. 2021, AJ 161, 141 (as cited in the definition and the record).
- arXiv 2503.19698, abstract page: 219,792 labelled sources, 24 new features including the distance to the nearest source; no data release named. The better data is therefore still not available.
- Zenodo 4279623, via `download_description`.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: include, after small fixes.** This is a real, widely used task: ALeRCE classifies ZTF light curves into 15 classes. The data match the published labeled set (Sanchez-Saez et al. 2021, AJ 161, 141). It is hard but learnable, and it has no leak I could find.

**What I checked**
- **Size:** 123,496 rows. The 1,718 transient + 34,713 stochastic + 87,065 periodic sources in the paper's Table 1 add up to exactly this. Each row has 152 features; the paper lists 152.
- **Classes:** the 15 classes match the paper. Zenodo 4279623 is CC BY 4.0.
- **Groups:**
  - 117,590 `sky_object` groups; 5,780 of them hold 2 to 4 rows.
  - Rows in the same group share a sky position (median separation about 0.3 arcsec) and have identical WISE colours and sgscore.
  - So a group is one astrophysical source with several ZTF object IDs. That is a real duplication, and grouping handles it correctly.
  - Only 3 groups mix labels.
- **Values:** no exact duplicate rows, and the paper's -999 placeholders are already turned into NaN.

**Results**
LightGBM, 3-fold, class-balanced weights. Means over the 3 folds of one split each, so roughly ±0.01 is noise.

| Setup | Balanced acc | Macro F1 | Accuracy |
|---|---|---|---|
| All features, grouped split | 0.699 | 0.742 | 0.945 |
| All features, random split | 0.695 | 0.733 | 0.946 |
| Position + WISE + sgscore + rb only | 0.518 | 0.531 | 0.866 |
| All but gal_l/gal_b | 0.693 | 0.739 | 0.943 |
| Light-curve features only | 0.640 | 0.690 | 0.925 |
| Non-detection features only | 0.319 | 0.319 | 0.693 |

The paper reports macro F1 0.59 for its balanced random forest at the 15-class level. Our higher figure is plausible for boosting.

**Concerns, most serious first**
1. **Accuracy says almost nothing here.**
   - Finding: three classes (E, RRL, QSO) make up 78% of rows, and plain accuracy is about 0.945 whatever the model. The skill lies in the rare classes: SLSN has only 24 rows (about 8 per test fold) and SNIbc 94.
   - Change: score with macro F1 or balanced accuracy, or log loss with class weights, as the source does. Keep the 15-class target. Do not merge classes, because SLSN is a real science class.
2. **QSO vs AGN labels are inconsistent.**
   - Finding: the paper's Appendix C.1 found 2,420 sources whose AGN/QSO class disagrees with SIMBAD; the two labels come from different catalogue conventions. Periodic-Other is a catch-all class.
   - Change: state both as known label noise in the task description. Removing them is not needed.
3. **Context features are not a leak, but users should know about them.**
   - Finding: WISE colours, sgscore1 and galactic latitude are the top features, and alone they reach macro F1 0.53. They are real, and every ALeRCE user has them at prediction time. They separate galactic from extragalactic sources, and supernovae from point sources.
   - Change: none; describe them as catalogue context.
4. **Selection differs from real use.**
   - Finding: the labels come from catalogues, which favour brighter and better-studied sources. Supernova features are computed on the light curve up to a fixed snapshot date, not at an early alert stage.
   - Change: say the task is "classify a source with at least 6 detections in one band", not early alert classification.
5. **A larger labeled set exists.**
   - Finding: the 2025 TDE update (arXiv 2503.19698) has 219,792 labeled sources, 176 features and a TDE class.
   - Change: check whether its data are public. If they are, prefer them or add them as a separate task. I found no Zenodo record for them.
6. **Minor points.**
   - Single-band sources: 16% of rows have no r-band features and 7% no g-band features. That is a real pattern, and the NaN handling is fine.
   - Placeholder values: SF_ML_amplitude = -0.5 on 12% of rows. This is a fit placeholder, which tree models can use.
   - Naming: every group id carries the prefix "star_", which is misleading for QSOs and supernovae. Rename it to `source_`.

**What I could not check**
- I did not download the 1.1 GB Zenodo archive. I matched rows and classes against the paper, not value by value.
- I could not verify how the ZTF object IDs were merged into sky_object; I inferred it from the coordinates.
- I could not confirm the data availability of the 2025 set.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict: not meaningfully gameable**
No exploit gives more than a small gain. The only gain clearly above the noise floor is a sky-neighbour-label feature: -0.0047 log loss (about 2.4%), better on 9 of 9 splits. The row order, the ids, duplicates and group structure give nothing usable.

**Baseline (log_loss, lower is better; mean of 9 splits)**
- LightGBM with default settings diverges: 2.77-5.13 on every split, mean 3.43. Multiclass LightGBM at learning rate 0.1 with 15 imbalanced classes (24 SLSN) becomes overconfident.
- LightGBM, lightly regularised (lr 0.05, 400 trees, min_child_samples 50, lambda 5, column and row subsampling 0.7/0.8), used as the baseline: 0.1945. Per split: 0.1953 0.1884 0.1993 0.2045 0.1886 0.1907 0.1896 0.1954 0.1988.
- Noise floor (one added random column): gain -0.0018 to +0.0013, mean -0.0001.

**Exploits (gain over the baseline, x1e-3; positive = better)**
| Attempt | r0f0 | r0f1 | r0f2 | r1f0 | r1f1 | r1f2 | r2f0 | r2f1 | r2f2 | mean | Kind |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Group id number (`sky_object` suffix) | 0.7 | -1.0 | 0.1 | 1.2 | 1.9 | 0.6 | 1.5 | 0.6 | 1.0 | 0.7 | id leak, within noise |
| Group size (number of ZTF sources at the position) | 1.1 | -0.6 | 0.4 | 1.3 | 2.0 | 0.7 | 0.8 | 0.9 | 0.8 | 0.8 | allowed (all_rows), within noise |
| Group mean of every feature | 0.7 | 1.4 | 1.7 | 1.3 | 2.1 | 1.3 | 2.0 | 0.5 | 1.6 | 1.4 | legitimate (all_rows), at the noise edge |
| Sky density of labelled training objects, no labels | 1.5 | 0.4 | 1.5 | 2.3 | 1.3 | 0.7 | 1.3 | 0.9 | 2.2 | 1.4 | selection footprint, at the noise edge |
| Sky kNN labels (class fractions of the 20 nearest training objects, nearest class and distance) | 6.0 | 3.9 | 4.1 | 5.1 | 4.6 | 4.4 | 3.4 | 5.9 | 5.1 | 4.7 | mild exploit (see below) |
| Everything combined | 8.3 | 4.8 | 5.8 | 8.0 | 6.3 | 5.3 | 5.9 | 7.2 | 7.3 | 6.6 | mostly the kNN |
| Drop gal_l/gal_b (ablation) | -8.7 | -12.3 | -9.5 | -9.5 | -8.2 | -9.4 | -8.8 | -11.0 | -8.7 | -9.5 | position is worth 0.0095 |

**Other checks (no gain)**
- Row order is shuffled: the class mix is flat across row blocks.
- No duplicate feature rows. Only 3 groups hold more than one class.
- The grouping holds up: in split r0f0, only 2 test rows have a training row within 1 arcsec, and none between 1 and 5 arcsec. 106 test rows have their nearest training row at 5-30 arcsec, and 84% of those share its class. These are close pairs (wide binaries, cluster members, or a source split just outside the matching radius). They are too few to matter.
- The group id number is strongly ordered by class: QSO and SNe have high numbers, eclipsing binaries low. This looks like the ids follow the source's object order. The model gains nothing from it, because the features already carry the same information.

**Is the sky kNN a real exploit?**
A deployed classifier also has the labelled catalogue, so neighbour labels are available at prediction time. The gain, however, comes from the footprints of the catalogues the labels were cross-matched from: neighbours at 2-10 arcmin share the class 49% of the time, against a 43% base rate. Those footprints would not hold for an arbitrary new ZTF source. I count it as a mild selection exploit worth about 0.005. It does not change model rankings much.

**What the task owner should change**
1. Rename `sky_object` to random tokens. It is not a feature, but its numbers are ordered by class and they ship with the data.
2. Document that the default LightGBM diverges on this task (log loss of about 3.4), so benchmark baselines need regularisation or early stopping.
3. Optional: gal_l/gal_b are worth 0.0095 and partly encode the labelled-set footprint. Keep them, since galactic latitude is real astrophysics, but note this in the task description. No split change is needed.

</details>

<details><summary>Second round 2026-12-12: Precedents</summary>

Unanchored: the review, the decisions and the debate were not read. The decision register (7,321 decisions, 108 flags) flags nothing for this dataset.

**Verdict per decision**

| # | Decision (as shipped) | Result | Closest precedents |
|---|---|---|---|
| 1 | Grouping `context="all_rows"`: a star's other test ids may be pooled (CC 2026-12-09) | **departs, reason stated but not tested against the nearest case** | kepler_dr24_tce_vetting issue 2 (Andrej, 2026-12-09, same day): `all_rows` replaced by `context="none"` plus sibling summaries computed over the whole run, his words "we also don't allow transductive learning". all_rows cases in splits.md SPLIT-23 table: sat11_hand_algo_runtime, protein_model_quality_rf_pcp, huesken_sirna_efficacy (Lennart, 2026-11-05). In each of them the cited actor reads the group together |
| 2 | Kept in scope under SEL-12 (vectorised light curves), CC 2026-12-01 | consistent | kepler_dr24_tce_vetting (SEL-12 departure from htru2, measured); swan_sf_solar_flare (Andrej, 2026-12-09: a 1D-CNN is within 0.0001 of LightGBM, so in scope); the text of SEL-12 itself ("vectorized ... time-series data is fine where tabular models are competitive"). The "departure from htru2" counts for less than the record says: `htru2` is `No` as a duplicate of `htru2_2` (Comments: "Duplicate of htru2_2"), and `htru2_2` is still `TBD -> Yes` and undecided |
| 3 | `Selection Bias` marker (CC 2026-11-30) | consistent | kepler_dr24_tce_vetting (Andrej, 2026-12-01: labelled = earlier-vetted, use case = unlabelled); sdss_17, sdss_dr17_star_galaxy_quasar, desi_dr1_star_galaxy_quasar (all marked) |
| 4 | `log_loss` fallback over the paper's macro-recall tuning criterion (CC 2026-11-30) | departs from MET-5's tuning clause, with a stated reason | MET-5 counts a criterion that a paper tunes by as deliberate (open_soil_spectral_library kept its tuning RMSE). Macro recall, however, is a threshold metric, and the definition's reason cites MET-6 (the source fixes no decision; astronomers threshold per query) and MET-8, and measures that the ranking agrees. That follows MET-6's cases (heart_disease, credit_approval) and the multiclass fallbacks of kepler_dr24_tce_vetting (2026-12-12) and sdss_dr17_star_galaxy_quasar (2026-11-26). Andrej's CC wording ("reports multiple metrics") understates the tuning clause. The definition's reason is the one that holds, and it is sound |
| 5 | `gal_l`, `gal_b` kept as features (CC 2026-11-30) | consistent | sdss_17 (Lennart, 2026-10-01: "position + u..z" photometric task). The selection footprint is named by the marker, as on sdss |
| 6 | Split leaf `L-FILL.unit`, `RetrospectiveFillIn`, grouped by star | consistent with the tree; departs from sdss_dr17 with a stated reason | Tree: Survey → people/places not sampled → Fill-in → FILL.later "no" (unlabelled ids are not later: first-alert year 2020 for 1.2% of unlabelled against 4.7% of labelled) → scattered, units with several rows → L-FILL.unit. kepler_dr24_tce_vetting is in the same leaf, grouped by star. sdss_dr17_star_galaxy_quasar and sdss_17 (Survey, `Samples: Over Time`) went temporal (Andrej, 2026-11-11/25). The fact that sets alerce apart: its labels come from external, mostly older catalogues and every feature is read at one cut, whereas SDSS labels arrive with each dated spectrum. The time basis states this and measures forward against contemporaneous (0.293 vs 0.276) |
| 7 | Both ids of a star kept (not deduplicated) | consistent | sdss_dr17 drops exact position duplicates, which are repeated spectra of one photometric object with identical features. Alerce's twins are separate ids with separate light curves, each classified by the broker. SPLIT-26 says to keep the source's rows |
| 8 | Placeholders (-999, `sgscore1 == 0.5`) set to missing | consistent | cleaning_features.md sentinel handling; source-documented code (arXiv 2012.01544) |

No drift on 2-8. Nothing is a third exception of a kind: SEL-12 keeps are applications of the rule's own
"competitive" clause, not exceptions to it.

**Reflection prompt for decision 1**

**Allow pooling a star's test ids (`all_rows`) here, when kepler_dr24_tce_vetting closed the same read on the same day?**

**Problem:**
- On 2026-12-09 Andrej set kepler_dr24_tce_vetting (same leaf L-FILL.unit, grouped by star) to `context="none"`, writing
  "we also don't allow transductive learning". The same day he declared alerce's star ids `all_rows`, so a method may
  read a star's other test rows.
- SPLIT-23 lets the cited use case decide what is known about a group. This definition says itself that "the
  source's broker scores each id alone, so the task allows more than it did". The three all_rows cases (sat11, protein,
  huesken) each have an actor who reads the group together.
- The stated reason is a fact: both light curves exist at the 9 June 2020 cut, and the stream has same-star pairs at
  9.0% against 9.5%. Kepler's star siblings also existed in the run, though. The difference that is written down
  elsewhere: kepler's channel came from rows we dropped by label (a count that leaked the label), while alerce's
  twin is label-blind. On the other hand, kepler's honest sibling information was moved into row features, and here
  star-level features recover none of the pooling gain (0.0003 of 0.0062), so pooling is close to a test-time ensemble
  over two noisy views of one label.

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep `all_rows`, and write the distinguishing fact into the grouping definition: the twin is a label-blind light curve that the broker holds at the cut, unlike kepler's label-filtered siblings | ships as built; the fact is real | a method that reads test rows is rewarded (0.0062) for a read the source's broker does not make |
| b | `context="none"`, as on kepler: pooling is off by protocol, and the 0.0062 note stays as a measured, unused channel | one rule for both star-grouped astronomy sets; matches LEAK-9's protocol (only the train side and each test row's own features) | drops a read the stream could support; the honest score is unchanged (0.2116) |
| c | Record the pair as a Cases row under SPLIT-23 that names the test (all_rows only when the actor reads the group, or when the group's rows are label-blind and held at the cut) | makes the line explicit for later star or object datasets | a rule edit, which is the curator's call |

**Recommendation:** b. The use case cited (the broker) scores each id alone, which is the SPLIT-23 test. The kepler
decision of the same day sets the protocol line. The honest score does not move. If the curator holds that a
label-blind twin is a different case, take a, together with c.

Rules: **SPLIT-23** (Must): the source's use case, cited, decides what one prediction is and what is known about a new group. **LEAK-9** (Should): a model that reads other test rows is an evaluation leak, closed by the protocol line.

**Not checked**
- The leak probe was still running. No precedent finding depends on it.

</details>
