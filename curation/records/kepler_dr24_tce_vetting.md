---
unique_name: kepler_dr24_tce_vetting
name: Kepler Q1-Q17 DR24 threshold-crossing events with Autovetter training labels
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 4
decision_markers:
- Selection Bias
tags:
- AI-Filled (Verify)
- Survey
- 'Samples: One Moment'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: GOV Website
year: '2015'
collection_period: 2009-2013
domain: physics & astronomy
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://doi.org/10.1088/0004-637X/806/1/6
- https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=q1_q17_dr24_tce
- https://exoplanetarchive.ipac.caltech.edu/docs/API_tce_columns.html
v2_path: datasets/_dev/tabarena-v0pt2/kepler_dr24_tce_vetting/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: NASA's Kepler Q1-Q17 DR24 threshold-crossing events with the Autovetter's training labels (planet candidate, astrophysical false positive, non-transiting phenomenon), the table a random forest was built on; it fills the empty physics and astronomy domain, but how the labels relate to the diagnostic columns, and the light-curve CNNs later trained on the same signals, need a look.
- Source: NASA Exoplanet Archive (IPAC/Caltech for NASA), table `q1_q17_dr24_tce`, documented at API_tce_columns.html (117 database columns in 13 groups: transit fit, stellar parameters, trapezoid fit, weak-secondary test, light-curve and pixel vetting statistics, ghost diagnostic, rolling-band histogram, bootstrap, Autovetter outputs). Counts from the scout's TAP query (2026-10-30, not repeated): 20,367 TCEs on 12,669 stars, 15,737 labelled (PC 3,600, AFP 9,596, NTP 2,541), 4,630 UNK. The method paper is McCauliff et al. 2015 (ApJ 806, 6; arXiv 1408.1496) on the Q1-Q12 TCEs ("18,406 transit-like features"); the DR24 Autovetter catalog applies it later (its own document not read). `av_training_set`: "If the TCE was included in the training set, the training label encodes what is believed to be the "true" classification."
- Use case: after the pipeline flags a periodic signal, the vetting team decides whether it becomes a planet candidate for follow-up; McCauliff et al. (abstract): "Vetting candidate signals manually by inspecting light curves and other diagnostic information is a labor intensive effort", so a classifier on the attributes does it. Fit direct. Regime grouped by star (several TCEs per KIC target; USE-10); Kepler data of 2009-2013.
- Siblings and duplicates: `kepler_koi_disposition` and `tess_toi_disposition` (candidates of this run: the KOI table's confirmed versus false-positive disposition, and TESS's TOI table; same mission family with other units and labels, PROV-7, though the curator may want one Kepler task); `first_principles_kepler` (No, AHDS: six planets fit by Kepler's third law); `apokasc3_red_giant_mass` (another Kepler-derived candidate, another task). External collections: none found.
- Better data: from the gap scout for physics and astronomy, listed next to `first_principles_kepler` as a related task, not as better data for it.
- Papers and pages: McCauliff et al. 2015 (random forest, "overall error rate of 5.85%"); Shallue and Vanderburg 2018 (AJ 155, 94) trained a CNN on the light curves of Kepler TCEs and report that "98.8% of the time it ranks plausible planet signals higher than false-positive signals"; that they used these DR24 labels is from memory, to verify.
- Metric: McCauliff et al. report an overall and a per-class error rate, threshold metrics without a fixed decision (MET-6), so the fallback `log_loss` for three classes (MET-8); a binary planet-candidate framing would take `roc_auc`.
- Risks for /add-dataset: drop the Autovetter outputs (`av_pred_class`, `av_vf_*`, `av_pp_*`; LEAK-10); the AFP and NTP labels came from TCERT and other diagnostics, so some vetting statistics may have set the label (SEL-5, LEAK-10; read the Autovetter document); SEL-12 and SEL-13: the attributes are fits and statistics computed from light curves and pixel data, and a CNN on the light curves is the later state of the art, so check that tabular models stay competitive on this table (the field's own tool here was a random forest; transit depth, period and centroid offsets read as measurements under SEL-15); UNK rows go.
- Priority: gap + (physics & astronomy has 0 accepted, multiclass is thin), use case +, source + (NASA archive with column documentation and a method paper), shape + (15,737 labelled TCEs, over 100 numeric attributes, grouped by star), risk - (labels and diagnostics; the light-curve modality).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through a related task next to `first_principles_kepler`; the gap scout for physics and astronomy.
- as published: Threshold-crossing events (periodic transit-like signals) on Kepler target stars: 20,367 TCEs on 12,669 stars x 158 columns; 15,737 labelled (PC 3,600, AFP 9,596, NTP 2,541) on 9,865 stars, 4,630 ...; target: av_training_set: planet candidate (PC), astrophysical false positive (AFP) or non-transiting phenomenon (NTP); PC labels from TCERT dispositions, AFP and NTP ...; access: open.
- Why: NASA mission data with a paper-defined three-class task that the source solved with a random forest on these attributes (a tabular tool); expert labels; open archive table | The real, decision-bearing task on Kepler orbital data (period, transit fit, stellar parameters); the record's Kepler's-third-law fit (6 ...
- Adds: Multiclass (thin, 24 of 173) in physics and astronomy (0 accepted); grouped by star (several TCEs per KIC star). Risks: drop the av_* model outputs (av_pred_class, vote fractions, posteriors); check which diagnostic columns TCERT read to set the label (leak); the data is dated (2009-2013) although the task continues ...

**Assessment (AI, 2026-11-27):** collection facts set from the source and the raw table (SPLIT-32, SPLIT-34): `Survey` (Kepler's photometric survey of one field; the TCE table is one data release of it, as sdss_17's releases are a survey); `Samples: One Moment` (all 20,367 TCEs come from one pipeline run, Q1-Q17 DR24 on data of May 2009 to May 2013, delivered together and classified at once; the table dates no TCE); `Target: Varying Delay` (the training labels come from TCERT vetting campaigns after each run, Q1-Q12 and Q1-Q16 KOI tables matched by ephemeris, KSCI-19091 section 6.1); `Entities: Recur` (12,669 stars, 4,360 of the 9,865 labelled ones with 2 to 8 TCEs); collection period 2009-2013 (the quarters of data the run searched).

**Assessment (AI, 2026-11-27):** review panel (full): ship after changes; disputed: SEL-5 (the label-rule inputs kept by a reading of the rule or by an amendment for rules that set part of the labels), LEAK-10 (the agreed recount of `tce_count_on_star` does not remove the unlabelled-sibling signal); for the curator: issues 1-3. Priority 4: gap +, use case 0, source +, shape +, risk 0 (physics and astronomy and multiclass are thin; the fit is approximate, labels from earlier vetting and partly rules; the open issues change notes, a marker or a rule's text, not the rows or the split).

**Assessment (AI, 2026-12-01):** review issue 1 (retire for the label rules?), measured with untuned LightGBM, 3 star-grouped folds x 3 seeds: rules on shipped columns set at most 571 of the 15,737 labels (3.6%: 135 radius relabels, 171 MES-ratio, 265 period-459 days), at most 1,740 (11.1%) if the bootstrap rule, which read a later version of the shipped `boot_fap`, set every non-transiting label in its region; the rest are TCERT's human dispositions and two external contaminator lists. All rows 0.262 log loss, macro ROC AUC 0.976; rule inputs dropped 0.289, 0.968; the 1,389 rows over 25 Earth radii or at 455-465 days dropped 0.286, 0.973 on 14,348 rows (0.281 for the full model on the same rows); a depth-3 tree 0.878 on all features, 0.812 on the rule columns only. Retirement is not what the label-rule rule gives here; the options are in the issue, nothing changed in the definition.

CC (2026-12-01, Andrej): the TCEs whose class a label rule fixed in full are dropped (review issue 1, D: "Drop the rows the rules made in full."): planet radius over 25 Earth radii (1,193) and a period of 455 to 465 days (215), 1,389 together; all inputs stay. He also asked to check that no other rule sets labels and that the other labels are honest; the remaining partly rule-made sources are issue 6.

CC (2026-12-01, Andrej): `Selection Bias` marker added (review issue 3, B: "Add the marker."): the labelled TCEs are the bright, earlier-vetted ones, the use case classifies the fainter unlabelled ones; the verdict stays `Yes`.

**Assessment (AI, 2026-12-01):** issue 1 D applied in `dataset.py`: 14,348 rows (planet candidate 3,600, false positive 8,569, non-transiting 2,179) on 9,062 stars, 91 features, 9 grouped splits, smallest class per test fold 684; `dataset check` 0 errors, 0 warnings. Task probe: LightGBM log loss 0.258 (macro ROC AUC 0.973) against dummy 0.940, linear 0.434, best single feature 0.698; leak probe: depth-2/3 tree 0.815/0.882 against 0.972, no exact copies; group probe: IID-grouped gap 0.002. Remaining label sources, from KSCI-19091 section 6, McCauliff et al. 2015 section 4 and Mullally et al. 2015: TCERT's human dispositions (two or more vetters per event; the Q1-Q16 centroid test by an automatic rule system, audited by vetters where undecided), and three partly rule-made sources counted on the shipped rows: MES ratios under 0.5 (134 rows: 64 non-transiting, 70 false positives), `boot_fap` over 1e-11 (1,620: 990, 625, 5 candidates), the RR Lyrae ephemeris match (281 rows at 0.5661-0.5676 days on 278 stars: 266 non-transiting, 15 false positives); none sets its region's class in full. A scan of every numeric feature for a one-class run in sorted order found only the RR Lyrae period (249 in a row; shuffled labels 16-21) and the long-period tail (59 non-transiting and 1 candidate above 544 days). Dropping the RR Lyrae rows gives 0.2905 (from 0.2861, untuned LightGBM, 3 star-grouped folds x 3 seeds), dropping all three regions 0.3056 on 12,335 rows with 881 non-transiting left. The dropped rule-made siblings add nothing over the shipped columns (0.2861 to 0.2858).

**Assessment (AI, 2026-12-09):** review issues 2 and 4 answered (both open), untuned LightGBM, 3 star-grouped folds x 3 seeds on the 14,348 shipped TCEs. Issue 2: no star is split across folds, so the unlabelled-sibling count of a test star comes only from its other test rows; `context="all_rows"` is what permits that read. Row features 0.2861 log loss, with the channel 0.2637; with sibling-period features computed over all 20,367 TCEs of the run 0.1652, and the channel then adds nothing (0.1652); dropping the count and the planet number makes it larger (0.3214 to 0.2761). Issue 4: 1,588 shipped TCEs sit on a star whose parameters came from spectroscopy, asteroseismology or a transit fit (planet candidate 1,310 of 3,600, false positive 228 of 8,569, non-transiting 50 of 2,179; 1,438 on stars with a KOI); the stellar errors tell them at ROC AUC 0.999, and after dropping the values and errors the limb-darkening coefficients, planet radius, semi-major axis and equilibrium temperature still do at 0.990; dropping all 18 stellar and derived columns costs 0.0041 (0.2861 to 0.2902) and leaves 0.912, from columns that use no stellar catalogue. The pre-mission Kepler Input Catalog (Brown et al. 2011) is public at MAST for all 12,669 stars (Teff missing for 1,222); in its place 0.2885.

CC (2026-12-09, Andrej): every sample whose label a deterministic rule set is dropped (review issue 6: "We don't want any samples that are set by deterministic rules. This is a rule and you should follow it"): the non-transiting TCEs the MES-ratio, bootstrap and RR Lyrae rules set (1,319) and those that cannot be told apart from them (541 without a known 9.3 bootstrap), 1,860 together; the false positives and candidates in their regions stay.

CC (2026-12-09, Andrej): the run's stellar block is replaced by the pre-mission Kepler Input Catalog (review issue 4, d: "Replace by the pre-mission KIC"): the four stellar values and errors, the limb-darkening coefficients, `tce_prad`, `tce_sma`, `tce_eqt` and their errors dropped; KIC Teff, log g, [Fe/H], radius and a planet radius from `tce_ror` and the KIC radius added.

CC (2026-12-09, Andrej): row context and sibling summaries from the run (review issue 2, c: "Row context and sibling summaries from the run"): `context="none"`; four summaries of the star's other TCEs computed over all 20,367 run TCEs, labelled or not (the fifth, their number, is `tce_count_on_star` minus one).

**Assessment (AI, 2026-12-09):** review issues 6, 4 and 2 applied in that order; `dataset check` 0 errors, 0 warnings (two accepted: the same-period sibling value, 6,946 of 6,953 false positives; labels per TCE): 12,488 rows (planet candidate 3,600, false positive 8,569, non-transiting 319) on 7,712 stars, 82 features, 9 grouped splits, smallest class per test fold 85. Issue 6: of 2,179 non-transiting TCEs, MES region 64, RR Lyrae window 266, either bootstrap over 1e-11 1,028, no DR25 match 541; 319 kept. Issue 4: a follow-up star (1,540 TCEs) is told from the rest at ROC AUC 0.9998 by the old stellar block, 0.721 by the five KIC columns (0.566-0.606 within a class), 0.941 by all shipped columns (0.920 without the KIC ones, light-curve statistics). Untuned LightGBM, 3 star-grouped folds x 3 seeds: 0.2507 log loss after issue 6 (old columns), 0.2552 with the KIC values, 0.1699 with the sibling summaries (macro ROC AUC 0.993); the unlabelled-sibling channel adds nothing (0.1697). Probes: random forest 0.118, linear 0.132, dummy 0.708; depth-2/3 tree 0.913/0.972 against 0.993 (issue 8); group gap 0.001. Issue 5 answered: 2,391 shipped false positives have a cross-star ephemeris twin (dropping them 0.1778 on 10,097 rows; family grouping 0.1702). New issues 7 (319 non-transiting labels) and 8 (sibling summaries and the shallow tree).

CC (2026-12-12, Andrej): the false positives with a cross-star twin are dropped (review issue 5, C: "Drop the false positives with a cross-star twin"): TCEs of the run on different stars with the period within 0.01% and the epoch within 2 hours are linked into families over all 20,367 run TCEs, and the labelled false positives in a family spanning two or more stars go (2,391), as labels the eclipsing-binary contaminator match set or may have set.

CC (2026-12-12, Andrej): three classes with the 319 non-transiting labels no rule set, as implemented (review issue 7, A).

**Assessment (AI, 2026-12-12):** issue 5 C applied: 10,097 rows (planet candidate 3,600, false positive 6,178, non-transiting 319) on 6,552 stars (1,160 lose all their labelled TCEs), 82 features, 9 grouped splits, smallest class per test fold 98; `dataset check` 0 errors, 0 warnings (the two accepted ones restated with the new counts). Untuned LightGBM, 3 star-grouped folds x 3 seeds: 0.1778 log loss (macro ROC AUC 0.995), 0.2922 without the sibling summaries; planet candidate against false positive 0.1224. Task probe (5 of 9 splits): random forest 0.116, linear 0.130, LightGBM 0.164, best single feature (`siblings_within_1pct_period`) 0.315, dummy 0.777; leak probe depth-2/3 tree 0.902/0.975 against 0.995, no exact copies; group probe gap 0.000. 138 shipped TCEs remain in a family across stars (96 candidates, 42 non-transiting), 0.1% of test TCEs have a twin in training. Issue 8 answered (open): no document names a same-period label rule for the training labels (KSCI-19091 section 6, Rowe et al. 2015 section 3, Mullally et al. 2015 section 5; the deterministic rule is the later DR24 Robovetter's, Coughlin et al. 2016 section 3), but 5,109 of the 6,178 shipped false positives match no KOI of the archive's Q1-Q12, Q1-Q16, DR24 or cumulative tables, and 4,987 of them have a sibling within 1% in period, so their label most likely came from the same-period relation the summaries encode; a rule classifier on the published Robovetter thresholds scores 0.250 log loss against 0.120 for logistic regression (3 classes).

CC (2026-12-12, Andrej): the false positives that no KOI backs are dropped (review issue 8, C: "Drop the false positives that no KOI backs"): a labelled false positive stays only if it matches a KOI of its star (period within 0.1%, epoch within 6 hours) in the archive's Q1-Q12, Q1-Q16, Q1-Q17 DR24 or cumulative KOI tables, now a source file of the definition; 5,109 dropped, most of them TCEs next to a sibling at the same period whose label most likely came from that relation; the sibling summaries stay.

**Assessment (AI, 2026-12-12):** issue 8 C applied: 4,988 rows (planet candidate 3,600, false positive 1,069, non-transiting 319) on 4,040 stars (2,512 lose all their labelled TCEs), 82 features, 9 grouped splits, every test fold with at least 90 of each class; `dataset check` 0 errors, 0 warnings (the accepted pure-value warning no longer fires and was removed; the label-mismatch one restated: 29 of 648 multi-TCE stars carry two classes). `siblings_within_1pct_period` now flags 470 TCEs (463 false positives, all KOI-backed, 7 planet candidates). 3 star-grouped folds x 3 seeds, log loss with / without the summaries: untuned LightGBM 0.3133 / 0.3731, logistic regression 0.214 / 0.256, depth-3 tree 0.317 / 0.352; the best rule on published Robovetter thresholds 0.463. Task probe (9 of 9 splits): random forest 0.197, linear 0.225, LightGBM 0.285, best single feature 0.585, dummy 0.742; leak probe depth-2/3 tree macro ROC AUC 0.800/0.916 against 0.985, no exact copies; group probe gap 0.000. New issue 9 (three classes or two, now that every false positive is a KOI).

CC (2026-12-12, Andrej): issue 9, three classes, as implemented (A).

CC (2026-12-12, Andrej): the declared metric (`log_loss` on the three class probabilities, the fallback: the source reports threshold metrics without one chosen or a cost per confusion) is checked.

CC (2026-12-12, Andrej): the declared split (grouped by star, `kepid`, 3 folds x 3 repeats; at least 90 TCEs of each class per test fold) is checked.

CC (2026-12-12, Andrej): verdict ship; every review issue is resolved, the definition stays as built (three Autovetter training classes scored by log loss, 4,988 TCEs on 4,040 stars, 82 features, grouped by star, 3 folds x 3 repeats).

## Review

**Outcome:** added. NASA's Kepler Q1-Q17 DR24 threshold-crossing events with the Autovetter's training labels (NASA
Exoplanet Archive, `q1_q17_dr24_tce`): 4,988 labelled events on 4,040 stars after every label a rule set or may
have set was dropped (1,389 on 2026-12-01, 1,860 non-transiting on 2026-12-09; on 2026-12-12 2,391 false positives
with a cross-star twin and 5,109 that no KOI backs), 3 classes (planet candidate 3,600, astrophysical false positive
1,069, non-transiting phenomenon 319), 82 features with the pre-mission KIC values in place of the run's stellar
block and four sibling summaries under a row context, grouped by star, scored by the fallback log loss; marked
`Selection Bias`. Settled: 1 (D), 2 (c), 3 (B), 4 (d), 5 (C), 6 (rule-set labels dropped), 7 (A), 8 (C). Open:
three classes or two, now that every false positive is a KOI (9).

Validity:
* SEL-1 and SEL-2 hold: the source's own task (a random forest on these attributes), open NASA data; SEL-12 holds: on the
  attributes, planet candidate against the rest reaches ROC AUC 0.996 grouped by star, so the table is not a weak
  stand-in for the light curves.
* USE-1 and USE-8 hold with an approximate fit; `fit_reason` now names the 459-day rule and the absent Autovetter
  statistics (its ranks 1, 2, 6-10 and 14).
* SEL-5 and LEAK-4 triggered: the rows two label rules set in full are dropped, their inputs kept (issue 1, D); the
  non-transiting labels three more rules set or may have set are dropped (issue 6), and the false positives the
  eclipsing-binary match set or may have set, those with a twin on another star (issue 5, C), and the 5,109 false
  positives that no KOI backs, 4,987 of them next to a same-period sibling whose relation most likely set the label
  (issue 8, C).
* LEAK-10 triggered three times: the provenance codes are dropped; the run's stellar block, which carries the
  follow-up of vetted stars, is replaced by the pre-mission KIC (issue 4, d); the unlabelled-sibling channel is
  closed by the row context (issue 2, c). LEAK-42: the twins across stars went with their false positives (issue 5,
  C); 0.1% of the test TCEs still have a twin in training.
* USE-10 and SPLIT-32 hold: grouped by star, `L-FILL.unit`, `RetrospectiveFillIn`.

Value: TP-2 and TP-4 hold: after issue 8's drop (4,988 rows, 82 features) the task probe on all 9 splits gives
random forest 0.197 log loss, linear 0.225, LightGBM 0.285, best single feature 0.585, dummy 0.742; a depth-3 tree
reaches macro ROC AUC 0.916 against 0.985 (log loss 0.317 against 0.214 for logistic regression, 3 star-grouped folds
x 3 seeds), the best rule on the published Robovetter thresholds 0.463; smallest class per test fold 90; group probe
IID-grouped gap 0.000. After issue 5's drop (10,097 rows): random forest 0.116, linear 0.130, LightGBM 0.164, dummy
0.777; after the 2026-12-09 changes (12,488 rows): 0.118, 0.132, 0.140, 0.708. Earlier, untuned, on the shipped
grouped splits after
the review's changes and before issue 1's drop (91 features; task probe on 5 of the 9 splits, the trees on 3):

| Model | log loss (lower is better) | macro ROC AUC |
|---|---|---|
| LightGBM (task probe, 5 of 9 splits, after the placeholder fixes) | 0.244 | 0.976 |
| random forest | 0.293 | 0.969 |
| linear | 0.439 | 0.914 |
| best single feature (`tce_chisq2` on 4 of 5 splits) | 0.705 | 0.777 |
| depth-3 tree | | 0.875 |
| dummy | 0.934 | 0.500 |

Features over a star's other events of the run, which the task allows, halve the log loss (0.228 to 0.100, strong
model against the untuned one, on the 9 shipped splits before the placeholder fixes).

Quality: CLEAN-10 applied to three more placeholder blocks (the weak-secondary test not computed, the failed fits'
odd-even statistic and transit count, stellar errors all 0).

Weighed: source +, size +, gap + (no physics and astronomy task accepted), selection - (issue 3).

**Main points:** Nothing is open. Settled 2026-12-12: three classes kept now that every false positive is a KOI (9, A), the false
positives with a cross-star twin dropped (5, C), three classes with 319 non-transiting labels (7, A), the 5,109 false
positives that no KOI backs dropped (8, C); 2026-12-09: row context
with sibling summaries (2), the pre-mission KIC in place of the stellar block (4), the rule-set non-transiting labels
dropped (6); 2026-12-01: 1 and 3. Signed off 2026-12-12: the declared metric (log loss), the declared split (grouped
by star, 3 folds x 3 repeats); verdict ship.

**Issues for Andrej:**

1. **Keep the inputs of the four label rules, and on what grounds?**

   * **Problem:**
     - At most about 570 labels were set by rules on columns we ship: 135 candidates over 25 Earth radii relabelled
       false positive, 171 events with both MES ratios under 0.5 added as non-transiting (91 of them carry that
       label, 80 are false positives) and 265 with the spurious 459-day period added as non-transiting (215 labelled
       events lie in the shipped 455-465-day window, all non-transiting); the rule regions hold 3,133 rows (19.9%).
     - When a rule set some labels from columns we ship, we normally drop those columns and test what the rest
       predicts[^sel5]; here the inputs include
       the planet radius and the period, which no vetting task does without.
     - Both sides keep the inputs; they differ on whether that is our reading of the rule or needs a written
       amendment[^must].
   * **Background:** The radius and 459-day regions are set by the rules in full (no planet candidate over 25 Earth
     radii; 215 of 215 events at 455-465 days non-transiting), the bootstrap and MES regions are not. The bootstrap rule
     used the 9.3 pipeline's bootstrap, not the shipped `boot_fap` (247 unlabelled events lie above 1e-11 on it). The
     ephemeris-match rule (1,437 false positives, 210 non-transiting) matched external lists of contaminating stars;
     its footprint is the twins across stars, noted and kept as natural. `dataset.py` names all four regions and their
     counts.
   * **Effect on the task:** a model partly re-derives the rules, but little: explicit rule flags add almost nothing
     over the features (below), and no shallow tree carries the target.
   * **Experiments:** untuned LightGBM, grouped by star; log loss, lower is better.

     | Measurement | log loss | Runs |
     |---|---|---|
     | radius region (out of fold) | 0.085 | 3 folds x 3 seeds |
     | region of any rule | 0.321 | 3 folds x 3 seeds |
     | outside every rule region | 0.249 | 3 folds x 3 seeds |
     | all features (out of fold, before the placeholder fixes) | 0.260 | 3 folds x 3 seeds |
     | without `tce_prad`, `tce_prad_err`, 4 bootstrap, `tce_rsnrmes` | 0.285 | 3 folds x 3 seeds |
     | explicit rule flags added, untuned | 0.2281 to 0.2245 | the 9 shipped splits |
     | explicit rule flags added, strong model | 0.1000 to 0.0998 | the 9 shipped splits |

     A depth-3 tree reaches macro ROC AUC 0.875 against 0.976 for all features.
   * **Consistency:** Every case of the rule so far had a rule that sets a whole label or class (account_debt_south_africa
     inputs dropped; the NEWS2 health-risk table and audiology_diagnosis retired `Trivial`; biomechanical_orthopaedic
     retired). The closest kept case is thyroid_discordant (Andrej, 2026-11-12): the label is a reading of five tests,
     shallow trees well below the methods, decided under the shallow-tree test, not as an exception. This is the first
     case of a rule that sets part of the labels.
   * **Panel:** The advocate takes the reading of thyroid_discordant (no shallow rule carries the target, and every
     earlier case set a whole label); the critic asks for the amendment, since the radius and period regions do meet
     the rule's text within the region and the next vetting catalogue needs a written answer. The mediator keeps the
     inputs and leans to the amendment; only the curator amends a rule.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, as a reading of the rule (implemented) | 91 features as now; the decision cites thyroid_discordant and the shallow-tree test | matches the one kept precedent; no rule text changes | the reading is ours; the rule's text does not say "in full" |
     | B | Drop the rule inputs | 84 features: drops `tce_prad`, `tce_prad_err`, the 4 bootstrap statistics and `tce_rsnrmes`; log loss 0.260 to 0.285 | follows the first step literally for the radius, bootstrap and MES rules | loses the planet radius; the period and MES inputs stay, so it does not complete the rule either |
     | C | Keep, and amend the rule | 91 features as now; the rule gains a clause: a rule that sets part of the labels is tested by the shallow-tree test on the whole task, the inputs stay when no shallow rule carries it, and the notes name each rule region and its score | a written answer for the next partly rule-made vetting or survey catalogue | an amendment drawn from one dataset |

   * **Recommendation:** C, the mediator's lean: the radius and period regions meet the rule's text within the
     region, so a written clause is cleaner than a reading; A is the same dataset with the reasoning left in this
     record. **Decision:** A, B or C?

   **Notes for the AI:** A and C leave `dataset.py` as it is; add a CC line to the record. On C, the amendment text is
   drafted for the main session (SEL-5 gains the partial-rule clause and kepler_dr24_tce_vetting as its case); only
   the curator's word puts it into `selection.md`. On B, add `tce_prad`, `tce_prad_err`, `*BOOTSTRAP` and
   `tce_rsnrmes` to `drop_columns` in `_clean`, drop the bootstrap and `tce_rsnrmes` lines of the placeholder block,
   rewrite the label-rule bullet, re-run `dataset check` and the task and leak probes.

   [^sel5]: **SEL-5** (Must): a label a rule assigns from columns we ship: drop the rule's inputs first and test what
     the rest predicts. **LEAK-4** (Must): a depth-2 or depth-3 tree on the label's defining columns shows whether the
     target is a rule.
   [^must]: principles.md, "Exceptions and amendments": "A Must has no exceptions: only a higher-ranked Must overrides
     it, and anything else is an amendment." The builder's first draft kept the inputs "as an exception", withdrawn.

   **Andrej (2026-12-01, discuss):** To me this sounds like a case for retirement. If the target was set by deterministic rules on the features, we treat it as deterministic and retire usually. Why didn't you see that? Or am I wrong?

   **Answer (AI, 2026-12-01):** the review saw the rules, but it did not put retirement on the table or say why it
   does not follow; that was a miss. On the numbers, you are right for two regions and not for the task.
   - **Asked:** is the target set by deterministic rules on the features, so that we retire it as in the earlier
     rule cases?
   - **Where the labels come from** (the DR24 Autovetter document, KSCI-19091 section 6; McCauliff et al. 2015
     section 4 for the method's first, Q1-Q12 training set, which used only human dispositions):
     - planet candidate (3,600): the Kepler vetting team's (TCERT) dispositions in the cumulative KOI table, from the
       manual Q1-Q12 and Q1-Q16 vetting, matched by ephemeris; the one rule is that a candidate over 25 Earth radii
       became a false positive (135 relabelled);
     - false positive (9,596): TCERT's false positives, the 135 relabelled candidates, and up to 1,437 events matched
       to an external list of eclipsing-binary contaminators (added "if they were not already included among the TCERT
       false positives"), so at least 8,024 are TCERT's own;
     - non-transiting (2,541): up to 1,790 events TCERT's vetters called "not KOIs" in Q1-Q12 (in that triage two or
       more vetters saw each event, McCauliff et al.), KOIs TCERT flagged not-transit-like, 210 matched to an external list of
       RR Lyrae contaminators, and three rules: the 459-day period (265), both MES ratios under 0.5 (171) and the
       bootstrap false-alarm test at 1e-11 of the 9.3 pipeline (count not given).
     - The document does not give the counts after overlaps, so the human share is a bound: rules on columns we ship
       set at most 571 labels (135 + 171 + 265, 3.6%); if the bootstrap rule set every non-transiting label in its
       region of the shipped `boot_fap` (1,169), at most 1,740 (11.1%). The external lists (up to 1,647) read no
       shipped column. The rest, at least about 85%, are human vetting decisions.
   - **What the rules decide:** the period region (215 rows at 455-465 days, all non-transiting) is rule-made in
     full. The radius region (1,193 rows) is rule-made in that it can hold no planet candidate; which of false
     positive (1,027) and non-transiting (166) a row is was not set by the radius. The MES region (171 rows: 91
     non-transiting, 80 false positive) and the bootstrap region (1,807 rows: 1,169, 633, 5) are mixed.
   - **The precedents:** we retired when a rule set the whole label: NEWS2 (the published score is the label),
     `audiology_diagnosis` (the hearing-loss type is read off the audiogram we ship), `biomechanical_orthopaedic`
     (spondylolisthesis by the slip we ship), the first two `Trivial`, the rule beating or matching the methods. We kept
     when the rule's part was dropped or did not carry the target: `account_debt_south_africa` (the inputs dropped,
     the rest shipped) and `thyroid_discordant` (the label a reading of five tests, shallow trees well below the
     methods). The label-rule rule itself does not say retire: drop the rule's inputs and test the rest; ship without
     them when the rest is a real task; retire only when the rest has no signal, too few features are left, or the
     rule beats the methods.
   - **Measured** (untuned LightGBM, 3 star-grouped folds x 3 seeds; dummy log loss 0.934):

     | Setting | Rows | log loss | macro ROC AUC |
     |---|---|---|---|
     | all rows, all 91 features (implemented) | 15,737 | 0.262 | 0.976 |
     | the same model, scored outside the radius and 459-day regions | 14,348 | 0.281 | 0.973 |
     | radius and 459-day rows dropped (D) | 14,348 | 0.286 | 0.973 |
     | radius, 459-day and MES rows dropped | 14,214 | 0.284 | 0.973 |
     | rule inputs dropped, 84 features (B) | 15,737 | 0.289 | 0.968 |
     | depth-3 tree, all features | 15,737 | 0.533 | 0.878 |
     | depth-3 tree, the rule columns only (radius, period, `boot_fap`, the MES statistics) | 15,737 | 0.659 | 0.812 |
     | outside every rule region (the review's run, all features) | | 0.249 | |

   - **Reading:** none of the retirement grounds holds. Without the rule inputs the rest predicts nearly as well
     (0.289 against 0.262, 0.968 against 0.976 macro AUC); the rules on their own columns reach 0.812, far below the
     methods; outside every rule region the task is as hard as on all rows. The rules shape 3.6% to 11.1% of the
     labels, not the target. Where you are right: the period region, and the radius region's exclusion of planet
     candidates, are rule-made in full, and a model gets those 1,389 rows (8.8%) almost free (log loss 0.085 in the
     radius region). Dropping them costs little (0.286 against 0.281 for the full model on the same rows).
   - **What the review weighed, and missed:** it counted the rule regions and measured them, and it asked only
     whether the inputs stay as a reading or by an amendment (A or C). It did not test the rule's retirement grounds
     in the issue, and it did not offer the rows the rules made in full as a choice. Both are below.
   - **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, as a reading of the rule (implemented) | 15,737 rows, 91 features | the task as the Autovetter was trained; 0.262 | keeps 1,389 rows whose class a rule fixed; our reading |
     | B | Drop the rule inputs | 84 features: no `tce_prad`, `tce_prad_err`, bootstrap statistics, `tce_rsnrmes`; 0.289 | the rule's first branch, literally | loses the planet radius, a vetter's first read; the period stays, so the 459-day rows stay free |
     | C | Keep, and amend the rule | as A, plus a partial-rule clause in the rule | a written answer for the next catalogue | an amendment from one dataset |
     | D | Drop the rows the rules made in full | 14,348 rows (radius over 25 Earth radii or period 455-465 days, 1,389 dropped), 91 features; 0.286 | removes exactly the labels a rule fixed; keeps every input for the human-vetted rest | the model never sees giant-radius or 459-day events, which a vetter's rule settles anyway; MES and bootstrap rows stay |
     | E | Retire (`Trivial`) | out of the benchmark | | no ground holds: the rest carries the task (0.289) and the rules reach 0.812 against 0.976 |

   - **Recommendation:** D: it removes the part you object to, the labels a rule set in full, and leaves a task
     labelled by people (with the mixed MES and bootstrap regions noted), at a cost of 0.005 log loss on the same
     rows; no rule reading or amendment is needed. A stays defensible. Not E. **Decision:** A, B, C, D or E?

   **Notes for the AI:** on D, drop in `_clean`, before the column drops, the rows with `tce_prad` over 25 or
   `tce_period` from 455 to 465 days (1,389), rewrite the label-rule bullet, `task_summary` and every count (rows,
   classes, stars, smallest class per fold), re-run `dataset check` and the task, leak and group probes, add a CC
   line. On B, as the notes above say.

   **Andrej (2026-12-01, discuss):** Reply (D): Drop the rows the rules made in full.

   Also double check whether this is the only case of rule based target setting and make sure that the other samples targets are honest measurements

   **Resolved (2026-12-01, Andrej):** D, the TCEs whose class a label rule fixed in full are dropped.
   - `dataset.py`: `_clean` drops, on the raw values and before the column drops, the labelled TCEs with `tce_prad`
     over 25 or `tce_period` from 455 to 465 days (1,389: 1,027 false positives, 362 non-transiting; 803 stars lose
     all their labelled TCEs); every input stays. The label-rule bullet, `task_summary` (row, label, changes, fit),
     the counts in the notes and the grouping were rewritten; figures not measured again are dated "before the
     rule-made drop".
   - Check: 0 errors, 0 warnings; 14,348 rows (planet candidate 3,600, false positive 8,569, non-transiting 2,179) on
     9,062 stars, 91 features, 9 grouped splits, smallest class per test fold 684.
   - Probes: task probe LightGBM log loss 0.258, macro ROC AUC 0.973 (dummy 0.940, linear 0.434, best single feature
     0.698); leak probe depth-2/3 trees 0.815/0.882 against 0.972, no exact copies; group probe IID-grouped gap 0.002.
     The dropped siblings stay counted in `tce_count_on_star` and add nothing over the shipped columns (0.2861 to
     0.2858, untuned LightGBM, 3 star-grouped folds x 3 seeds).
   - The second part (other rule-made labels, and how the rest were made) is checked in issue 6: three label sources
     still act on what the shipped columns show, none sets its region's class in full; the rest are the vetting
     team's dispositions.

2. **Keep the star's full TCE count, with a note on the unlabelled-sibling signal?**

   * **Problem:**
     - Dropping the 4,630 unlabelled events while the star stays visible tells a participant how many of a star's
       events went unlabelled: compare the star's labelled rows with `tce_count_on_star` or with `tce_plnt_num`.
     - Stars with such an unlabelled sibling hold 7% planet candidates, against 25% without one, so it is a fact about
       how the training set was built, not about the signal[^leak10].
     - The fix both sides agreed (count over the labelled rows only) does not remove it: gaps in `tce_plnt_num` show
       the missing siblings anyway.
   * **Effect on the task:** an untuned model gains 0.022 log loss from it; a model with features over the star's
     other periods, which the task allows, gains nothing.
   * **Experiments:** untuned LightGBM (random_state 0) on the 9 shipped splits; log loss, lower is better.

     | Features | mean log loss | range over splits |
     |---|---|---|
     | shipped (count over all 20,367 TCEs; before the placeholder fixes) | 0.2281 | 0.213-0.248 |
     | shipped + the unlabelled-sibling count | 0.2060 | 0.188-0.228 |
     | count recounted over the labelled rows | 0.2060 | 0.187-0.229 |
     | recount + planet-number gap | 0.2054 | 0.187-0.228 |
     | recount, `tce_plnt_num` dropped | 0.2112 | 0.192-0.236 |
     | `tce_count_on_star` dropped | 0.2465 | 0.224-0.268 |
     | count and `tce_plnt_num` dropped | 0.2681 | 0.250-0.287 |
     | strong model with sibling-period features, without / with the sibling count | 0.1000 / 0.1001 | |

   * **Consistency:** pricing_game_2017_french_mtpl ships `client_n_vehicles`, a count over the group; `tce_nkoi` (a
     count of the star's vetted objects) was dropped here as the outcome the label is read from.
   * **Panel:** The advocate and the critic both proposed the recount; the mediator's run showed it keeps the full
     gain, so it was not applied.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the full-run count, with the note (implemented) | 91 features; a `Potential leak, kept on purpose` bullet with the numbers above | the archive's documented meaning and the Autovetter's third attribute; the mildest | a weak transductive signal stays (0.022 untuned) |
     | B | Recount over the labelled rows | the same column, counted after the drop | none found | the same signal in full; the documented meaning lost |
     | C | Drop `tce_count_on_star` and `tce_plnt_num` | 89 features; log loss 0.268 | removes the columns that show it most directly | costs 0.04; a participant still rebuilds the labelled count from the group (0.211) |

   * **Recommendation:** A: a weak signal that no column choice removes, measured and noted, and gone under a strong
     honest model[^leak30]. **Decision:** A, B or C?

   **Notes for the AI:** A is implemented (the bullet "Potential leak, kept on purpose (unlabelled siblings)" in
   `curation_comments`). On B, compute `tce_count_on_star` after the `av_training_set` filter and reword the bullets
   on `tce_nkoi` and on the siblings. On C, add `tce_count_on_star` (and remove its line in `_clean`) and
   `tce_plnt_num` to the drops, update `task_summary.changes`, re-run `dataset check` and the task and leak probes.

   [^leak10]: **LEAK-10** (Must): a feature holds only what existed at the prediction point and never gives the target
     away; which events were vetted is the earlier vetting's outcome.
   [^leak30]: **LEAK-30** (Must when strong, Should when weak): a weak transductive leak is kept with a `Potential
     leak, kept on purpose:` note.

   **Andrej (2026-12-09, discuss):** I believe that this is someting that has to be fixed through the split such that it is not possible to exploit this leak at test time because we also don't allow transductive learning. How can we achieve that?

   **Answer (AI, 2026-12-09):** the star split already keeps the channel out of the training side; it is usable only
   because the definition lets a model read a test star's other test rows (`context="all_rows"`). Setting the context
   to the row and shipping the star's sibling summaries computed by the definition over the whole run closes it and
   keeps the honest gain.
   - **Asked:** how the split (or the count) can make the unlabelled-sibling channel unusable at test time, since
     transductive learning is not allowed.
   - **What the count holds:** `tce_count_on_star` is the number of TCEs the DR24 run found on the star, counted in
     `_clean` over all 20,367 TCEs before any label filter: label-blind, and the same for every row of a star. The
     channel is the difference between it and the star's shipped rows. 2,194 of the 14,348 shipped TCEs sit on a star
     with a TCE we do not ship (1,853 with an unlabelled one, 367 with one dropped as rule-made in issue 1); they are
     6.7% planet candidates against 28.4% on the other stars.
   - **What the split does:** grouped by star, no star is split across folds (0 of 9,062 in the folds below), so the
     training side never holds a row of a test star. The number of a test star's shipped rows can only be counted from
     the other test rows of that star. A model that reads the training side and each test row's own features, the
     benchmark's protocol, cannot form it.
   - **Why it is usable now:** the definition declares `context="all_rows"` ("features over a star's events are
     allowed"), which permits exactly that read of the star's other test rows; it was set because a vetter sees all of
     a star's TCEs. While the context allows it, no split closes the channel; a recount or a drop of the count does
     not either (below).
   - **Measured** (untuned LightGBM, 3 star-grouped folds x 3 seeds, 14,348 TCEs; dummy 0.940):

     | Setting | What a model reads | log loss | macro ROC AUC |
     |---|---|---|---|
     | row features (91) | each row only | 0.2861 | 0.9725 |
     | + the channel (run count minus the star's shipped rows) | the star's other test rows | 0.2637 | 0.9771 |
     | + sibling-period features from the shipped rows | the star's other test rows | 0.1646 | 0.9956 |
     | + those and the channel | the star's other test rows | 0.1637 | 0.9957 |
     | + sibling-period features computed over all 20,367 run TCEs (c) | each row only | 0.1652 | 0.9961 |
     | + those and the channel | the star's other test rows | 0.1652 | 0.9960 |
     | `tce_count_on_star` and `tce_plnt_num` dropped (89) | each row only | 0.3214 | 0.9640 |
     | the same + the star's shipped-row count | the star's other test rows | 0.2761 | 0.9762 |
     | complete stars only (12,154 rows, 7,709 stars), row features (d) | each row only | 0.2824 | 0.9784 |
     | complete stars only, + sibling-period features | the star's other test rows | 0.1813 | 0.9955 |

     The sibling-period features are five summaries of the star's other TCEs: their number, the log ratio of the
     nearest period, its distance to a whole-number ratio, that sibling's MES over the row's, and the number within 1%
     in period. Seed-to-seed spread 0.0002 to 0.005.
   - **Reading:** the channel is worth 0.022 to a row-only model and nothing once sibling summaries are in (0.1646 to
     0.1637, within the spread); computed over the whole run, the summaries leave it no value even if a model read the
     group (0.1652 both). Dropping the count and the planet number doubles the channel (0.045), because the star's
     shipped-row count then stands in for the star's size. Keeping only complete stars removes it from the data but
     drops 15% of rows, most of them false positives on multi-TCE stars (planet candidates 28.4% against 25.1%).
   - **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep `all_rows`, with the note (implemented until 2026-12-09) | 91 features; a model may read a test star's other rows | the vetter's view of the star | the channel stays usable, 0.022 for a row model; reading test rows is what the protocol forbids |
     | b | Row context | `context="none"`; features unchanged | closes the channel by protocol; nothing computed by us | the honest sibling read goes too: the best row model stays at 0.286, against 0.165 with sibling summaries |
     | c | Row context and sibling summaries from the run (implemented) | `context="none"`; the five summaries above computed in `_clean` over all 20,367 run TCEs, labelled or not (96 features) | closes it by protocol, and the channel is worth nothing even if read (0.1652 both); keeps the honest gain | five columns of our making, though of the kind the Autovetter used (its first and third attributes) and `tce_count_on_star` already is |
     | d | Complete stars only | drop the 2,194 rows on stars with a TCE we do not ship; `all_rows` stays | no channel left in the data | 15% of rows, the multi-TCE stars the sibling read helps most; class mix moves |
     | e | Recount or drop the count | the count over shipped rows, or no count and no planet number | none | the channel stays (recount) or doubles (0.3214 to 0.2761) |

   - **Recommendation:** c: the training side already holds no row of a test star, the row context forbids the
     transductive read, and the summaries computed over the whole run give every model what the vetter legitimately
     has, so nothing is lost. b if you want no columns of our making (the strong models then lose the sibling read).
     **Decision:** a, b, c, d or e?

   **Notes for the AI:** on b, set `context="none"` in the grouping and reword `task_summary.known`, the grouping
   definition and the two sibling bullets of `curation_comments`. On c, also add the five summaries in `_clean`
   before the label filter, over all TCEs of the run (as `tce_count_on_star`), name them in `task_summary.changes` and
   a bullet, re-run `dataset check` and the task, leak and group probes. On d, drop the rows of stars whose run count
   exceeds their shipped rows after the rule-made drop, rewrite every count.

   **Andrej (2026-12-09, change):** Reply (c): Row context and sibling summaries from the run

   **Resolved (2026-12-09, Andrej):** c, a model reads one TCE at a time and the star's other TCEs reach it only as
   summaries computed over the whole run.
   - `dataset.py`: the grouping's `context` is `"none"`; `_clean` computes, over all 20,367 TCEs of the run before any
     row is dropped, `sibling_nearest_period_log_ratio`, `sibling_nearest_period_ratio_offset`,
     `sibling_nearest_mes_ratio` and `siblings_within_1pct_period`. The fifth summary of the answer, the number of
     the star's other TCEs, is `tce_count_on_star` minus one, so the count stays and stands for it (4 new columns
     instead of the answer's 5; the raw count is not dropped). `task_summary` (row, known, changes), the grouping
     definition and the two sibling bullets of `curation_comments` were rewritten.
   - Measured after issues 6 and 4 (untuned LightGBM, 3 star-grouped folds x 3 seeds, 12,488 TCEs): 0.2552 log loss
     without the summaries, 0.1699 with them (macro ROC AUC 0.993); the unlabelled-sibling count adds nothing over
     them (0.1697), and dropping `tce_count_on_star` changes nothing (0.1698). 2,293 shipped TCEs sit on a star with
     a TCE we do not ship (7% planet candidates against 34%); under the row context no model can count them.
   - Check warning accepted, with this decision: `siblings_within_1pct_period` of 1 to 3 holds 6,953 TCEs, 6,946 of
     them false positives (two TCEs at one period are an eclipsing binary's primary and secondary or their
     residuals; the Autovetter's first attribute is the same comparison). It makes the task much easier: issue 8.

3. **Mark the record `Selection Bias`?**

   * **Problem:**
     - The labelled events are the brighter, earlier-vetted ones; the 4,630 events the use case classifies are fainter
       and mostly noise, so the test folds stand for the labelled population, not the deployed one[^selbias].
     - A classifier tells labelled from unlabelled events apart at ROC AUC 0.898 (grouped by star).
   * **Experiments:** the 15,737 labelled events against the 4,630 unlabelled ones of the same run; a LightGBM
     classifier of labelled against unlabelled, grouped by star, separates them at ROC AUC 0.898.

     | | Labelled (15,737) | Unlabelled (4,630) |
     |---|---|---|
     | median MES | 12.7 | 9.6 |
     | called non-transiting by the Autovetter | n/a | 78% |
     | on a star with no labelled event | n/a | 72% |

   * **Consistency:** sdss_17 carries the marker for objects picked for a spectrum[^sdss]; the batch peer
     `alerce_ztf_light_curve_classes`, labelled by cross-match, names the same marker in its risks; the screened
     fermi_4fgl_dr4_source_classes and chandra_csc_xray_source_classes have the same pattern. The rule's exception for
     a selection every dataset of the task has (only granted loans have an outcome) does not apply: there the use case
     predicts for the selected group, here, as in sdss_17 and alerce_ztf_light_curve_classes, it predicts for the
     unselected events.
   * **Panel:** the builder, advocate, critic, domain practitioner and precedent checker all recommend the marker.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No marker (implemented) | the gap stays in the notes and the time basis | nothing to change | the record does not flag a known selection |
     | B | Add the marker | `Selection Bias` on the record; `fit_reason` already names the gap | follows sdss_17; the flag says the score is for the bright, vetted events | none beyond a marker |

   * **Recommendation:** B: the score describes the bright, already-vetted events, not the ones the use case
     classifies. **Decision:** A or B?

   **Notes for the AI:** on B, add `Selection Bias` to the record's tags (store API after a fresh load) and a CC line;
   the verdict stays `Yes`. Open a `Selection Bias` issue in the alerce record's own review.

   [^sdss]: sdss_17's marker, decided by Lennart and Andrej.
   [^selbias]: selection.md, "Selection bias": rows not drawn from the population the use case predicts for are marked
     `Selection Bias`, a concern flag; the verdict is usually still `Yes` (Andrej, 2026-10-20).

   **Andrej (2026-12-01, change):** Option B: Add the marker.

   **Resolved (2026-12-01, Andrej):** B, `Selection Bias` added to the record's decision markers; the verdict stays `Yes`;
   `dataset.py` unchanged (`fit_reason` and the selection note already name the gap). The alerce record already
   carries the marker from its own review (2026-11-30).

4. **Keep the stellar values and errors, which still show follow-up spectroscopy of a star?**

   * **Problem:**
     - Stars with spectroscopic parameters (provenance `SPE`) are 82% planet candidates among the labelled TCEs
       (1,303 of 1,585) against 23% overall, because follow-up was ordered after an earlier vetting of the star.
     - The four provenance codes are dropped, but the four stellar errors alone still tell an `SPE` star from the rest
       at ROC AUC 0.999 (with the values and limb-darkening coefficients 0.9998).
     - The definition keeps them under a `Potential leak, kept on purpose:` note[^k4-10]; the panel applied it without
       asking you.
   * **Effect on the task:** small: shipped 0.2596 log loss, without the codes 0.2618, without the codes and the
     errors 0.2613; the stellar values and errors alone score 0.776 (PC ROC AUC 0.878).
   * **Consistency:** `tce_nkoi` was dropped on the same mechanism (an earlier vetting of the star); kickstarter
     `staff_pick` and ecoli_proteins `aac` were dropped as outcomes of an earlier judgment.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep values and errors with the note (implemented) | provenance codes dropped, the rest as now | the Autovetter used the stellar values (ranks 41 and 54); cost of the marker about 0.002 | the follow-up marker stays readable from the errors |
     | B | Drop the four stellar errors too | values stay, errors go | no measured cost (0.2618 to 0.2613); removes the strongest route | not measured whether the values alone still show `SPE` |
     | C | Drop the stellar values and errors | no stellar parameters | closes the route | removes inputs the vetters and the Autovetter read; cost not measured |

   * **Recommendation:** A: the marker carries about 0.002 log loss, and the values are what a vetter reads; B if you
     want the route narrowed at no measured cost. **Decision:** A, B or C?

   **Notes for the AI:** on A, add a CC line. On B, drop `tce_steff_err`, `tce_slogg_err`, `tce_smet_err`,
   `tce_sradius_err` (both signs if split), measure how well the values alone recover `SPE`, re-run `dataset check` and
   the probes. On C, drop the values too and measure the cost on the grouped folds before applying.

   [^k4-10]: **LEAK-10** (Must): a feature holds only what existed at the prediction point and never gives the target
     away; attributes looked up after the outcome go unless the data shows they did not change.

   **Andrej (2026-12-09, discuss):** This is a serious issues that should never ever be kept and may even disqualify the dataset from addition entirely. You treated this kind of leaks to lightly so far.

   **Answer (AI, 2026-12-09):** agreed: the stellar block carries the vetting outcome on 1,588 rows, the earlier
   review understated it (it measured only the four errors, not the columns computed from the values), and it can be
   removed in full for 0.002 to 0.004 log loss, so neither keeping it nor retiring the dataset follows.
   - **Asked:** what exactly the stellar values and errors carry, how the label reaches them, on how many rows and by
     class; what removing the channel costs and whether it is fully removed; whether pre-vetting values exist; whether
     any other kept column carries a post-vetting update.
   - **What they carry:** the run's stellar parameters come from the stellar catalogue the DR24 pipeline was given,
     which refit every star through isochrones (radius provenance `DSEP` for 98% of shipped rows) from the best input
     the star had: KIC photometry, recalibrated photometry (`PHO`), spectroscopy (`SPE`), asteroseismology (`AST`) or
     the stellar density from a transit fit (`TRA`, log g only), per parameter in the dropped `*_prov` columns.
   - **How the label reaches them:** the label of a planet candidate or false positive is the vetting team's
     disposition of the KOI it matches. Becoming a KOI is what ordered follow-up spectroscopy and short-cadence
     photometry (hence asteroseismology), and a transit density exists only for a KOI's fit; the catalogue then
     adopted those values, before the DR24 run but after and because of the vetting the label comes from. The source
     codes show it: the spectroscopic sources with most stars (`SPE57` to `SPE60`, `SPE8`, `SPE18`) and `AST8` hold only
     stars with a KOI (100% each, against 52.5% of the run's 12,669 stars), while `SPE4`, `SPE14` and `AST54`, survey
     sources, hold 6.5% to 11%. For the use case, a star never vetted, such values are rare: 172 of the 3,310 unlabelled
     TCEs on stars without a labelled TCE (5.2%) have one.
   - **Rows:** 1,588 shipped TCEs sit on a star with any parameter from spectroscopy, asteroseismology or a transit
     fit, 1,438 of them on a star with a KOI.

     | Class | Rows with follow-up values | Of the class |
     |---|---|---|
     | planet candidate | 1,310 | 36.4% of 3,600 |
     | astrophysical false positive | 228 | 2.7% of 8,569 |
     | non-transiting phenomenon | 50 | 2.3% of 2,179 |

   - **Which columns still show it:** out-of-fold LightGBM telling a follow-up star from the rest (3 star-grouped
     folds), ROC AUC over all rows and within each class (within a class the label cannot explain it):

     | Columns | ROC AUC | within planet candidates / false positives / non-transiting |
     |---|---|---|
     | the four stellar errors | 0.999 | 1.000 / 0.998 / 0.989 |
     | the four stellar values | 0.903 | 0.886 / 0.807 / 0.785 |
     | limb-darkening coefficients (from Teff, log g, [Fe/H]) | 0.798 | 0.709 / 0.649 / 0.685 |
     | `tce_eqt`, `tce_sma`, `tce_period` | 0.773 | 0.609 / 0.575 / 0.576 |
     | `tce_prad`, `tce_ror` (their ratio is the stellar radius) | 0.702 | 0.548 / 0.595 / 0.602 |
     | all 91 shipped | 1.000 | 1.000 / 0.999 / 0.994 |
     | shipped without values and errors (83) | 0.990 | 0.993 / 0.966 / 0.964 |
     | shipped without the 18 stellar and derived columns (73) | 0.912 | 0.877 / 0.730 / 0.705 |
     | the same, without the transit-shape fit too (65) | 0.909 | 0.875 / 0.705 / 0.725 |
     | the 73 + the pre-mission KIC values and a KIC planet radius | 0.931 | 0.914 / 0.776 / 0.786 |
     | pre-mission Kepler magnitude alone | 0.574 | 0.606 / 0.653 / 0.631 |

     Dropping the values and errors does not remove it: the limb-darkening coefficients, the planet radius, the
     semi-major axis and the equilibrium temperature are computed from them. Without all 18, what is left uses no
     stellar catalogue value; it shows who was chosen for follow-up (bright stars: the pre-mission magnitude alone
     reaches 0.61 to 0.65 within a class, and the light-curve statistics follow brightness), not a value the follow-up
     changed.
   - **What removing it costs** (untuned LightGBM, 3 star-grouped folds x 3 seeds, 14,348 TCEs):

     | Columns | Features | log loss | macro ROC AUC |
     |---|---|---|---|
     | as shipped (a) | 91 | 0.2861 | 0.9725 |
     | values and errors dropped (b) | 83 | 0.2851 | 0.9720 |
     | values, errors, limb darkening, `tce_prad`, `tce_sma`, `tce_eqt` and their errors dropped (c) | 73 | 0.2902 | 0.9715 |
     | c + pre-mission KIC Teff, log g, [Fe/H], radius and `tce_ror` x KIC radius (d) | 78 | 0.2885 | 0.9719 |
     | c + the four KIC values only | 77 | 0.2873 | 0.9721 |
     | the 18 stellar columns alone | 18 | 0.5757 | 0.8560 |

     On the 1,588 follow-up rows the stellar block is worth 0.037 (0.190 shipped against 0.227 under c, seed 0); on
     the other rows 0.001 (0.304 against 0.305). Its whole value sits on the rows the vetting reached.
   - **Values from before the vetting:** the Kepler Input Catalog (Brown et al. 2011), built before launch for target
     selection, is public at MAST (the KIC search by Kepler id, a CSV of Teff, log g, [Fe/H], radius and Kepler
     magnitude); downloaded for all 12,669 stars of the run: Teff missing for 1,222 stars (1,334 shipped rows), no
     uncertainties. It is a replacement, not the run's input: the DR24 values differ from it on 99.9%
     of rows even where their provenance says KIC (median 220 K in Teff), through the refit. The archive's other
     stellar deliveries (Q1-Q12, Q1-Q16, DR25) are compilations of the same kind and were not checked star by star.
   - **Every other kept column** (the issue 5 columns are `tce_period` and `tce_time0bk`; the issue 6 columns the MES
     statistics and the bootstrap):

     | Columns | What they are computed from | Post-vetting update? |
     |---|---|---|
     | `tce_steff`, `tce_slogg`, `tce_smet`, `tce_sradius` and their errors (8) | the run's stellar catalogue | yes, this issue |
     | `tce_ldm_coeff1` to `4` | Teff, log g, [Fe/H] of that catalogue | yes, inherited (0.798) |
     | `tce_prad`, `tce_sma`, `tce_eqt` and their errors (6) | the transit fit with the catalogue's radius, mass and Teff | yes, inherited (0.70 to 0.77) |
     | `tce_ror`, `tce_dor`, `tce_impact`, `tce_incl` and their errors (8) | the light-curve fit, with the limb darkening above | no route of their own: without them the rest scores the same (0.912 to 0.909) |
     | `tce_period`, `tce_time0bk`, `tce_duration`, `tce_ingress`, `tce_depth` and their errors (10); `tce_num_transits`, `tce_max_sngle_ev`, `tce_max_mult_ev`, `tce_model_snr`, `tce_model_dof`, `tce_model_chisq`, `tce_full_conv`, `tce_rsnrmes`, `tce_robstat`, `tce_chisq1`, `tce_chisq2`, `tce_dof1`, `tce_dof2`, `tce_bin_oedp_stat` (14) | the run's light curves | none documented; computed by the run's pipeline from its own data |
     | `tce_mesmad`, `tce_minmes`, `tce_minmesd`, `tce_maxmes`, `tce_maxmesd`, `tce_rminmes`, `tce_rmesmad` (7); `boot_fap`, `boot_mesthresh`, `boot_mesmean`, `boot_messtd` (4) | the run's light curves | none documented (issue 6 is about the labels set from them, not their timing) |
     | `tce_fwm_*` (13), `tce_dicco_*` (6), `tce_dikco_*` (6) | the run's pixel data; `tce_dikco_*` against the star's KIC position | none documented; the KIC position is pre-mission |
     | `ra`, `dec` | the KIC position | no, pre-mission |
     | `tce_quarters` | which quarters of data reached the search (target list, failed module) | no update of the value found; stars with a KOI started after Q1 more often (18.6% against 6.6% of stars) and miss Q17 more often (6.0% against 3.8%), the opposite of a list that kept KOI hosts; it tells a follow-up star at 0.559 |
     | `tce_plnt_num`, `tce_count_on_star` | the run's detection order and count | no; their channel is issue 2's |

   - **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep with the note (implemented until 2026-12-09) | 91 features | none left once measured | 1,588 rows carry the vetting outcome; the stellar block's worth sits on them (0.037 there, 0.001 elsewhere) |
     | b | Drop the stellar values and errors | 83 features; 0.2851 | the direct route goes at no cost | not removed: the derived columns still tell a follow-up star at 0.990 |
     | c | Drop the stellar block | 73 features: values, errors, limb darkening, `tce_prad`, `tce_sma`, `tce_eqt` and errors; 0.2902 | no column uses the catalogue any more; one file, no new source | loses the planet radius and the star's type, which a vetter reads; 0.004 |
     | d | Replace by the pre-mission KIC (implemented) | c, plus the KIC Teff, log g, [Fe/H] and radius and a planet radius `tce_ror` x KIC radius; 78 features; 0.2885 | values that existed before any vetting, for every star; keeps a planet radius and the star's type | a second source file (MAST KIC); Teff missing on 1,334 rows; not the values the run used |
     | e | Retire (`Data Quality Issue`, as iranian_churn's leak) | out of the benchmark | | the channel can be removed in full for 0.002 to 0.004; the leak retirement ground (no common prediction point) does not hold |

   - **Recommendation:** d: it removes every column that used the catalogue and gives back the star's parameters as
     they stood before the mission, at 0.0024 log loss; c if you prefer one source file and no columns of our making
     (0.0041). Not a or b, and not e. **Decision:** a, b, c, d or e?

   **Notes for the AI:** on c, add the four stellar values and errors, `tce_ldm_coeff1` to `4`, `tce_prad`,
   `tce_prad_err`, `tce_sma`, `tce_sma_err`, `tce_eqt` and `tce_eqt_err` to the drops (and the stellar-error
   placeholder lines), keep `tce_prad` for the rule-made mask on the raw values, replace the `Potential leak, kept on
   purpose:` bullet on the stellar values with a dropped bullet and the table above, update `task_summary.changes` and
   `fit_reason`, re-run `dataset check` and the task and leak probes. On d, also add the MAST KIC file as a second
   source (KIC search by Kepler id, 32 requests of 400 ids, in `download_description`) and join it on `kepid`.

   **Andrej (2026-12-09, change):** Reply (d): Replace by the pre-mission KIC

   **Resolved (2026-12-09, Andrej):** d, the run's stellar block is replaced by the pre-mission Kepler Input Catalog.
   - `dataset.py`: the four stellar values and errors, `tce_ldm_coeff1` to `4`, `tce_prad`, `tce_sma`, `tce_eqt` and
     their errors (18 columns) are dropped (the stellar-error placeholder lines go with them; the rule-made mask still
     reads the raw `tce_prad`); the KIC file of MAST is a second source, joined on `kepid`: `kic_teff`, `kic_logg`,
     `kic_feh`, `kic_radius` (missing for the 611 stars the KIC gives none, 1,141 shipped TCEs) and
     `kic_planet_radius` = `tce_ror` x KIC radius x 109.1. The `Potential leak, kept on purpose:` bullet became a
     dropped bullet with the figures below; `task_summary` (row, known, changes, fit) rewritten.
   - The AUC test, on the 12,488 TCEs shipped after issue 6 (out-of-fold LightGBM telling a star with spectroscopic,
     asteroseismic or transit-fit parameters from the rest, 3 star-grouped folds; 1,540 such TCEs: planet candidate
     1,310, false positive 228, non-transiting 2):

     | Columns | ROC AUC | within planet candidates / false positives |
     |---|---|---|
     | the old stellar block (18) | 0.9998 | 1.000 / 0.999 |
     | the five KIC columns | 0.721 | 0.606 / 0.566 |
     | all shipped columns (82) | 0.941 | 0.920 / 0.800 |
     | shipped without the KIC columns (77) | 0.920 | 0.882 / 0.737 |

     The stellar columns no longer show the follow-up: the KIC values predate the vetting, and within a class they
     reach what the pre-mission Kepler magnitude alone did (0.61 to 0.65, the answer above): follow-up went to bright
     stars. The other shipped columns still tell a follow-up star at 0.920 (0.882 within planet candidates), as the
     73 non-catalogue columns did before (0.912; the sibling summaries add multi-TCE stars); they are light-curve
     statistics of the run that follow brightness and the choice of targets, not a value the follow-up changed.
   - Cost (untuned LightGBM, 3 star-grouped folds x 3 seeds, the 12,488 TCEs): 0.2507 log loss with the old block,
     0.2552 with the KIC values (macro ROC AUC 0.970 and 0.968).

5. **Keep the cross-star ephemeris twins split by star only?**

   * **Problem:**
     - 3,063 labelled TCEs have a labelled twin on another star (period within 0.01%, epoch within 2 hours), a
       contaminating star's signal seen on its neighbours, and twin labels agree for 99.1% of pairs (55.7% expected).
     - 16.2% of test TCEs have a twin in training, and holding out whole ephemeris families raises log loss from 0.260
       to 0.340 (on linked TCEs from 0.219 to 0.616).
     - The definition keeps the star split under a `Potential leak, kept on purpose:` note, read as a natural
       overlap[^k5-42]; the blind reviewer asked for family grouping and the panel settled it without asking you.
   * **Effect on the task:** under the star split a model reads a twin's label for about one test TCE in six; the use
     case has the same help, since 14.3% of the unlabelled TCEs it classifies have a labelled twin and vetters matched
     ephemerides across the run.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Star split with the note (implemented) | groups by star; twins may sit on both sides | the deployed rate (16.2% vs 14.3%); vetters use such matches | part of the twin labels come from the ephemeris-match rule, so the help partly echoes a label rule |
     | B | Group by star and ephemeris family | 8,001 groups; a family stays on one side | tests a TCE without a labelled twin; LightGBM 0.340 | tests a case the use case rarely has; harder by 0.08 log loss for that reason |

   * **Recommendation:** A: the test matches the share of twins the vetting team meets. **Decision:** A or B?

   **Notes for the AI:** on A, add a CC line. On B, build the families as in the split audit (period within 0.01%,
   epoch within 2 hours, connected components with the star), declare them as the grouping, re-run `dataset check`
   and the probes.

   [^k5-42]: **LEAK-42** (Must): repeats of a unit the data does not record get a verdict; "natural" (distinct units
     that look alike) keeps the split, and the notes give the share of test rows with a look-alike in training.

   **Andrej (2026-12-09, discuss):** You say "echoes the label rule" - if there is a label rule, why would we even predict?

   **Answer (AI, 2026-12-09):** the rule here is the ephemeris match to eclipsing-binary contaminators; it decides its
   false positives outright, those rows were not dropped by issue 1 (D) or by issue 6, and for them a prediction
   only repeats the match. Under your instruction of issue 6 they would go too; that is a new choice, below.
   - **Asked:** what the label rule is, which rows it decides, and whether the issue is about rows a rule decides or a
     column that echoes a rule's input.
   - **The rule** (KSCI-19091 section 6.3): 1,437 TCEs whose period and epoch matched a known contaminating
     eclipsing binary (a bright star whose light leaks onto neighbouring targets) were labelled false positive and
     added where TCERT had no label; TCERT's own Q1-Q16 vetting also marked KOIs false positive by ephemeris match.
     Its inputs are the TCE's period and epoch (shipped) and an external contaminator list (not shipped).
   - **Which rows:** it decides rows outright (the false positives it added carry no other label source), not a
     column. Issue 1 (D) dropped only the radius and 459-day rows; issue 6 only the three rules that add
     non-transiting labels. So these rows are still shipped, and the twins issue 5 describes are their footprint: a
     model reads a twin's label because the match gave both the same one.
   - **Measured** on the 12,488 TCEs shipped after issues 6, 4 and 2 (twins: another TCE of the run on another star,
     period within 0.01%, epoch within 2 hours; untuned LightGBM, 3 star-grouped folds x 3 seeds):

     | Setting | Rows | log loss | macro ROC AUC |
     |---|---|---|---|
     | as shipped, star split (A) | 12,488 | 0.1699 | 0.993 |
     | grouped by star and ephemeris family, 6,677 groups (B) | 12,488 | 0.1702 | 0.994 |
     | false positives with a cross-star twin dropped (C) | 10,097 | 0.1778 | 0.995 |

     2,529 shipped TCEs have a twin (false positive 2,391, planet candidate 96, non-transiting 42); 12.1% of the test
     TCEs have a twin in training. Which of the 2,391 the contaminator rule labelled and which TCERT labelled cannot
     be told apart (TCERT's matches are rules too). The twin test finds only contaminators that are themselves TCEs
     of the run, so it is a lower bound of the rule's rows.
   - **Why predict at all:** for the rule's rows we would not; the rest of the labels (the candidates, TCERT's other
     false positives and the 319 non-transiting labels left) are the vetters' readings of the reports.
   - **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Star split with the note (implemented until 2026-12-12) | 12,488 rows; twins may sit on both sides | no further loss | keeps up to 2,391 labels a deterministic match set or may have set |
     | B | Group by star and ephemeris family | 6,677 groups; 0.1702 | no twin crosses the split; costs nothing now | the rule's labels stay in the data |
     | C | Drop the false positives with a cross-star twin (implemented) | 10,097 rows on 6,552 stars (2,391 dropped); 0.1778 | follows the issue-6 instruction: no label a rule set or may have set; the twin channel goes with them | 28% of the false positives; a lower bound of the rule's rows |

   - **Recommendation:** C: it is the instruction of issue 6 applied to the fourth deterministic source, and the
     task keeps 10,097 rows; B if you read the match as the vetters' own evidence rather than a label rule.
     **Decision:** A, B or C?

   **Notes for the AI:** on C, compute the twin families in `_clean` over all run TCEs before the label filter (as
   in the answer), drop the labelled false positives in a family spanning two or more stars, rewrite the counts, the
   twin bullet and `splits_comment`, re-run `dataset check` and the probes. On B, declare star-and-family groups.

   **Andrej (2026-12-12, change):** Reply (C): Drop the false positives with a cross-star twin

   **Resolved (2026-12-12, Andrej):** C, the labelled false positives with a twin on another star are dropped.
   - `dataset.py`: `_twin_family_stars` links, over all 20,367 TCEs of the run before the label filter, TCEs on
     different stars whose periods agree within 0.01% and epochs within 2 hours (modulo the period) into families
     (connected components); `_clean` drops, after issue 6's drop, the labelled false positives in a family spanning
     two or more stars: 2,391, as the answer counted. The twin bullet of `curation_comments` became a dropped bullet;
     `splits_comment`, `task_summary` (row, fit), the grouping definition, the two accepted warnings and every count
     of the notes were rewritten (the placeholder, KIC and sibling counts on the 10,097 rows; figures not measured
     again are dated "before the twin drop").
   - Check: 0 errors, 0 warnings (the two accepted warnings restated: `siblings_within_1pct_period` 1 or more holds
     5,457 TCEs, 5,450 false positives; 86 of 2,748 stars with two or more TCEs carry two classes); 10,097 rows
     (planet candidate 3,600, false positive 6,178, non-transiting 319) on 6,552 stars (1,160 lose all their labelled
     TCEs), 82 features, 9 grouped splits, smallest class per test fold 98.
   - Measured (untuned LightGBM, 3 star-grouped folds x 3 seeds): 0.1778 log loss, macro ROC AUC 0.995, as the answer
     predicted. Task probe (5 of 9 splits): random forest 0.116, linear 0.130, LightGBM 0.164, best single feature
     0.315, dummy 0.777; leak probe: depth-2/3 tree 0.902/0.975 against 0.995, no exact copies; group probe:
     IID-grouped gap 0.000. 138 shipped TCEs stay in a family across stars (96 planet candidates, 42 non-transiting;
     their twins are unlabelled or dropped false positives), 16 with a shipped twin; 0.1% of the test TCEs have a
     twin in training, so the star split needs no family grouping.

6. **Keep the three label sources that still act on what the shipped columns show?**

   * **Problem:**
     - After issue 1's drop, 2,013 of the 14,348 shipped TCEs (14%) sit where a label rule or an automatic match
       added labels: the RR Lyrae ephemeris match (281 TCEs at 0.5661-0.5676 days on 278 stars: 266
       non-transiting, 15 false positives), the MES-ratio test (134: 64 non-transiting, 70 false positives) and the
       bootstrap test (1,620 with `boot_fap` over 1e-11: 990 non-transiting, 625 false positives, 5 candidates).
     - None sets its region's class in full, unlike the two dropped in issue 1: each rule added a label only where
       TCERT had none ("if they were not already included"), and the bootstrap rule read the 9.3 pipeline's
       bootstrap, not the shipped `boot_fap`.
     - The labels there are part rule, part human, and the source does not give the split after overlaps[^sel5b].
   * **Background:** where the other labels come from (KSCI-19091 section 6; McCauliff et al. 2015 section 4;
     Mullally et al. 2015):
     - planet candidates (3,600) and TCERT false positives: the Q1-Q12 and Q1-Q16 KOI catalogues; each KOI's light
       curve read by at least two vetters, a third on disagreement; in Q1-Q16 the centroid test was an automatic
       rule system, with two vetters auditing what it could not decide, and ephemeris matches marked 960 KOIs false
       positive. Human judgments on the vetting reports, not measurements.
     - non-transiting: up to 1,790 events TCERT's vetters unanimously rejected in the Q1-Q12 triage, and KOIs TCERT
       flagged not transit-like.
     - eclipsing-binary contaminators: 1,437 TCEs ephemeris-matched to a contaminating star, added as false
       positives where TCERT had none; they are the twins across stars of issue 5 (in families of five or more
       shipped TCEs: 778 rows, 402 in one-class families).
   * **Data check:** a scan of every numeric feature for the longest one-class run in sorted order (shuffled labels
     give 16 to 21) finds only the RR Lyrae period (249 non-transiting in a row) and the long-period tail (59
     non-transiting and 1 candidate above 544 days, no documented rule; long periods have few transits). The
     centroid offsets give runs of 67 to 83 false positives at their extremes, the signal the vetters read.
   * **Effect on the task:** untuned LightGBM, 3 star-grouped folds x 3 seeds, out of fold: log loss 0.814 in the
     MES region, 0.490 in the bootstrap region, 0.254 elsewhere; these regions are harder, not free.
   * **Experiments:**

     | Rows | Rows left | Non-transiting left | log loss | macro ROC AUC |
     |---|---|---|---|---|
     | all shipped (A) | 14,348 | 2,179 | 0.2861 | 0.9725 |
     | RR Lyrae window dropped (B) | 14,067 | 1,913 | 0.2905 | 0.9711 |
     | RR Lyrae, MES and bootstrap regions dropped (C) | 12,335 | 881 | 0.3056 | 0.9647 |

   * **Consistency:** issue 1 (D) dropped only the regions a rule set in full; `thyroid_discordant` kept a label read
     from tests the shallow-tree test did not carry. Here the depth-3 tree reaches macro ROC AUC 0.882 against 0.972.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, with the note (implemented until 2026-12-09) | 14,348 rows; the label-rule note names the three sources and their counts | the line issue 1 drew (only regions a rule set in full go); keeps the non-transiting class | about 14% of rows carry labels partly set by a rule or a match |
     | B | Drop the RR Lyrae window | 14,067 rows (281 dropped) | removes the one remaining group a period alone picks out (95% one class) | 15 false positives in it are TCERT's; 0.004 log loss |
     | C | Drop all three regions | 12,335 rows (2,013 dropped) | only labels no rule touched | removes 60% of the non-transiting class (881 left) and most of TCERT's events in the regions too |
     | D | Drop the labels each rule set, and those that cannot be told apart (implemented) | 12,488 rows: the 1,860 non-transiting TCEs in a rule's region or without a known 9.3 bootstrap go; the false positives and candidates in the regions stay | no label a rule set or may have set stays; TCERT's labels in the regions stay | 319 non-transiting left (issue 7); a second file (DR25) to find the bootstrap's labels |

   * **Recommendation:** A: no region is set in full, the regions are the hardest part of the task, and C would gut
     the non-transiting class; B if the RR Lyrae window counts as made in full for you. **Decision:** A, B or C?

   **Notes for the AI:** A is implemented (the bullet "Note: three label sources still act on what the shipped
   columns show" in `curation_comments`); add a CC line. On B, add `tce_period` from 0.5660 to 0.5676 days to the
   `rule_made` mask in `_clean`, rewrite the two label-rule bullets and the counts, re-run `dataset check` and the
   task, leak and group probes. On C, also the MES-ratio region (`tce_robstat` and `tce_model_snr` over
   `tce_max_mult_ev` both under 0.5) and `boot_fap` over 1e-11, the same re-runs.

   [^sel5b]: **SEL-5** (Must): a label a rule assigns from columns we ship: drop the rule's inputs first and test what
     the rest predicts. **LEAK-4** (Must): a depth-2 or depth-3 tree on the label's defining columns shows whether the
     target is a rule.

   **Andrej (2026-12-09, discuss):** We don't want any samples that are set by deterministic rules. This is a rule and you should follow it

   **Resolved (2026-12-09, Andrej):** the samples whose label one of the three rules set are dropped, and those that
   cannot be told apart from them; no option of the table matched exactly, so the instruction is implemented as row
   D (A, B and C drop whole regions, false positives included, which the rules did not label).
   - Which rows each rule set (KSCI-19091 sections 6.3 and 6.4): each of the three adds only the non-transiting label,
     so in its region it set the non-transiting rows and none of the others. Counted on the raw values among the
     14,348 TCEs shipped until today:

     | Rule | What it reads | Non-transiting rows it set or may have set | Other rows in its region (kept) |
     |---|---|---|---|
     | MES ratios | `tce_robstat` and `tce_model_snr` over `tce_max_mult_ev`, both under 0.5 | 64 | 70 false positives |
     | RR Lyrae match | period and epoch matched to RR Lyr (0.5668 days); the shipped window 0.5660-0.5676 days | 266 (the source names 210; the window's other 56 cannot be told apart) | 15 false positives |
     | bootstrap | the 9.3 pipeline's bootstrap false-alarm rate over 1e-11; known through the DR25 table's TCE of the same star, period (0.1%) and epoch (6 hours), and the shipped 9.2 `boot_fap` | 1,028 over 1e-11 on either; 541 without a DR25 match, which cannot be told apart | 625 false positives and 5 candidates over 1e-11 on the shipped `boot_fap` |

   - Together 1,860 of the 2,179 non-transiting TCEs go (1,319 in a rule's region, 541 that cannot be told apart);
     the 319 that stay have both bootstraps under 1e-11 and lie outside the MES and RR Lyrae regions: TCERT's "not
     KOIs" of Q1-Q12 and its not-transit-like KOIs. Where both bootstraps are known for a non-transiting TCE, they
     disagree on 101 of 616 (37 pass on the shipped one and fail on DR25, 64 the reverse), so the shipped `boot_fap`
     alone would not find the rule's labels.
   - No class is removed, but the non-transiting class shrinks to 2.6% of the rows; whether to keep it is issue 7.
     The eclipsing-binary contaminator match (1,437 false positives in the source) is a deterministic rule too, but
     not one of the three; its rows are measured in issue 5's answer.
   - `dataset.py`: `_clean` drops, after the rule-made rows of issue 1, the non-transiting TCEs in the MES region, the
     RR Lyrae window, or with either bootstrap over 1e-11 or no DR25 match; the DR25 table's ephemeris and bootstrap
     columns are a third source file, used only for this mask. The label-rule bullet, `task_summary` (predicted,
     changes, fit) and every count were rewritten.
   - Check: 0 errors; 12,488 rows (planet candidate 3,600, false positive 8,569, non-transiting 319) on 7,712 stars
     (1,350 lose all their labelled TCEs), 82 features, 9 grouped splits, smallest class per test fold 85. Untuned
     LightGBM, 3 star-grouped folds x 3 seeds, on the 91 columns shipped until today: 0.2507 log loss on these rows.

7. **Keep the non-transiting class with the 319 labels no rule set?**

   * **Problem:**
     - Issue 6's drop leaves 319 of 2,179 non-transiting TCEs (3.2% of the 10,097 rows since issue 5's drop; at least
       98 per test fold; 2.6% of 12,488 and 85 before it).
     - Most events the use case classifies are non-transiting (the Autovetter calls 78% of the 4,630 unlabelled ones
       so), so the class the deployed model meets most is now the rarest in the data.
     - 541 of the dropped ones were dropped only because their 9.3 bootstrap is unknown (no DR25 match).
   * **Effect on the task:** untuned LightGBM (3 star-grouped folds x 3 seeds) on the 10,097 rows tells the class
     from the rest at ROC AUC 0.993 (seed 0); log loss 0.1778 for three classes; planet candidate against false
     positive alone 0.1224 (ROC AUC 0.996). Before issue 5's drop: 0.991 (0.932 without the sibling summaries),
     0.1699, and 0.1085.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Three classes, 319 non-transiting (implemented) | 10,097 rows | only labels no rule set; the use case's main class stays | a small class; its examples are TCERT's "not KOIs" and not-transit-like KOIs only |
     | B | Restore the 541 that cannot be told apart | 10,638 rows, 860 non-transiting | a larger class | about one in ten of them may be bootstrap-made (the two bootstraps disagree on 101 of 616); departs from the instruction |
     | C | Two classes: planet candidate against false positive | 9,778 rows; 0.1224 | no doubt left about the non-transiting labels | the task the use case needs most (rejecting noise) goes |
     | D | Retire | out of the benchmark | | the human-labelled task remains (A or C) |

   * **Recommendation:** A: it holds the instruction and keeps the class a vetter needs, with enough rows per test
     fold for log loss; C if you prefer no small class. **Decision:** A, B, C or D?

   **Notes for the AI:** on B, keep the non-transiting TCEs whose only reason to go is a missing DR25 match. On C,
   drop the non-transiting class, set the problem type to binary and decide the metric (log loss or ROC AUC, as
   Shallue and Vanderburg score this framing), re-run `dataset check` and the probes.

   **Andrej (2026-12-12, ok):** As implemented (A).

   **Resolved (2026-12-12, Andrej):** A, three classes with the 319 non-transiting labels no rule set; `dataset.py`
   unchanged by this issue. On the 10,097 rows shipped since issue 5's drop the class is 3.2% of the rows, at least
   98 per test fold of the 9 shipped splits, and untuned LightGBM tells it from the rest at ROC AUC 0.993.

8. **Keep the sibling summaries, now that a shallow tree comes close to the methods?**

   * **Problem:**
     - With the four sibling summaries (issue 2, c) a depth-3 tree reaches macro ROC AUC 0.975 on the 10,097 rows
       since issue 5's drop (0.970 to 0.972, log loss 0.193, on the 12,488 before) against 0.995 for LightGBM;
       without them 0.892 (before the drop).
     - `siblings_within_1pct_period` of 1 or more holds 5,457 TCEs, 5,450 of them false positives and 7 planet
       candidates (6,953 and 6,946 before issue 5's drop; two TCEs at one period are an eclipsing binary's primary
       and secondary or its residuals).
     - The task probe's linear model scores 0.130 log loss against 0.116 for the random forest (dummy 0.777; before
       issue 5's drop 0.132, 0.118 and 0.708).
   * **Background:** no label rule reads the summaries: they are computed over all TCEs of the run, labelled or
     not, and the Autovetter's most important attribute is the same comparison of a TCE's period with the star's
     other TCEs; the vetters see the star's other TCEs.
   * **Effect on the task:** untuned LightGBM, 3 star-grouped folds x 3 seeds: 0.2922 log loss without the summaries,
     0.1778 with them on the 10,097 rows (0.2552 and 0.1699 on the 12,488 before issue 5's drop); the summaries with
     the count alone 0.3661 (before the drop). The table is from before the drop.

     | Model (leak and task probes; 12,488 rows) | macro ROC AUC | log loss |
     |---|---|---|
     | LightGBM, all 82 columns | 0.993 | 0.170 (3x3 folds), 0.140 (task probe) |
     | random forest (task probe) | 0.992 | 0.118 |
     | linear (task probe) | 0.989 | 0.132 |
     | depth-3 tree, all columns | 0.970 to 0.972 | 0.193 |
     | depth-3 tree, without the summaries | 0.892 | 0.323 |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the summaries (implemented) | 82 columns, row context | what a vetter sees; the honest sibling read of issue 2 | an easy multi-TCE part: the false positives on multi-TCE stars are nearly free |
     | B | Drop the summaries, keep the row context | 78 columns (issue 2, b); 0.2922 (0.2552 before issue 5's drop) | the shallow tree falls to 0.892; the light-curve statistics carry the task | the strong models lose the sibling read a vetter has |
     | C | Retire (`Trivial`) | out of the benchmark | | the methods still beat a depth-3 tree: 0.116 (random forest) and 0.120 (logistic regression) against 0.158 since issue 5's drop |

   * **Recommendation:** A: the summaries are physics a vetter reads and no rule set a label from them; the
     log-loss gap to a depth-3 tree stays clear. B if you want the multi-TCE part to be hard. **Decision:** A, B or C?

   **Notes for the AI:** on B, remove `_sibling_summaries` from `_clean` and its bullet, keep `context="none"`,
   re-run `dataset check` and the probes.

   **Andrej (2026-12-12, discuss):** (no note; asked before: "Isn't issue 8 a leak that is still there?")

   **Answer (AI, 2026-12-12):** most likely yes, for about half of the rows. No document names a rule that labelled
   a TCE false positive for a sibling at the same period, but 5,109 of the 6,178 shipped false positives match no
   KOI, so the documented label source (TCERT's KOI dispositions) did not label them, and 4,987 of those have a
   sibling within 1% in period. Their label most likely came from the same-period relation itself, which the sibling
   summaries encode; under the issue-6 instruction those rows go.
   - **Asked:** whether a same-period sibling TCE on the star was a label rule that set "false positive", so that the
     sibling summaries read a rule's input; how many rows such a rule decides; whether a rule classifier on the
     published thresholds comes close to the methods.
   - **What the sources say** (read in full; page numbers as printed):
     - KSCI-19091 (the DR24 Autovetter document), section 6.1, p. 14: planet candidates and false positives come
       from "the cumulative KOI (Kepler Object of Interest) activity table, downloaded on 13 Feb 2015 ... after the
       Q1-Q12 and Q1-Q16 tables were closed", matched on "transit epoch, period, and duration". Sections 6.3 to 6.5
       (pp. 15-17) list the other label sources: the eclipsing-binary contaminator match (1,437 false positives),
       the 459-day and RR Lyrae matches, the bootstrap and MES-ratio tests and the not-transit-like KOIs
       (non-transiting), and 74 excluded "bad TCEs". None is a same-star, same-period rule.
     - The same document, section 6.2, p. 15, turns the relation into an attribute, not a stated label:
       `minLongerShorterPeriodSignficance` "tests whether the TCE's period is close to that of another TCE on the
       same target star", ranked first; and "By including in the training set a sufficient number of examples of
       TCEs with periods close to those of other TCEs on the same target (these are common among the TCERT false
       positives), we trained the autovetter to classify similar TCEs as AFPs." It does not say how those examples
       got their label.
     - TCERT, the documented label source, decided secondaries by hand: Rowe et al. 2015 (Q1-Q12), section 3.1, p. 4:
       "TCEs that were found to correspond to the secondary eclipse of a system ... were not assigned KOI numbers";
       section 3.2.2, pp. 5-6: the vetters mark "Secondary Eclipse" when convinced, the model-shift statistic is shown
       to them, not applied as a cut. Mullally et al. 2015 (Q1-Q16), section 5.1, p. 5: "manual inspection is
       required for this step". McCauliff et al. 2015, section 4.2, p. 5: in the Q1-Q12 training set, the several
       TCEs of one eclipsing binary "are considered unlabeled and not used".
     - The deterministic rule exists in the DR24 Robovetter (Coughlin et al. 2016): periods match when sigma_P > 3.25
       (the period ratio within 0.115% of a whole number; section 3.1, p. 5); a later TCE at least 2.5 transit
       durations apart in phase is the earlier one's secondary (false positive, section 3.3.1, p. 8), a closer one a
       residual (not transit-like, section 3.2.2, p. 7); planet-occultation and equal-depth exceptions keep a
       candidate (section 3.3.2, p. 9). Its DR24 KOI dispositions are dated 2015-09, after the label download, so it
       is not the label source.
     - Not verified from the text: no source says how a TCE with no KOI became a false positive.
   - **Where the shipped labels come from** (the archive's Q1-Q12, Q1-Q16, DR24 and cumulative KOI tables; a TCE
     matches a KOI of its star with the period within 0.1% and the epoch within 6 hours):

     | Shipped class | Rows | Match a KOI | Match none | Of those, a sibling within 1% |
     |---|---|---|---|---|
     | planet candidate | 3,600 | 3,591 | 9 | 0 |
     | false positive | 6,178 | 1,069 | 5,109 | 4,987 |
     | non-transiting | 319 | 21 | 298 | 0 |

     - The 4,987 sit on 2,828 stars, 4,290 of them on 2,282 stars with no KOI in the Q1-Q12 or Q1-Q16 table at all;
       572 on a star of the Kepler eclipsing-binary catalogue (Kirk et al. 2016). They are short (median period 1.6
       days), shallow (58 ppm) and weak (MES 10.8; planet candidates 11.5 days, 404 ppm, 22.1): low-amplitude
       periodic variability that leaves several TCEs at one period. In the whole source, 2,783 of the 9,596
       false-positive labels match a KOI; the documented non-KOI route (the contaminator match) accounts for at most
       1,437 more.
     - What the summaries flag on the 10,097 rows: `siblings_within_1pct_period` of 1 or more on 5,457 TCEs (5,450
       false positives, 7 planet candidates); the Robovetter's period test (sigma_P > 3.25, on the nearest-period
       sibling) on 5,419 (5,337 false positives, 54 non-transiting, 28 planet candidates). Among the TCEs with a
       sibling within 1%, 4,987 false positives match no KOI (the rows a same-period rule would have decided) and 463
       match a KOI (TCERT's own dispositions).
   - **Trivial-task test** (TP-4): the published Robovetter thresholds that map to shipped columns, untrained: the
     period test above (stand-in: the nearest-period sibling, without the phase condition) and the centroid-offset
     test, "3 sigma significant offset larger than 2 arcsec, or a 4 sigma offset larger than 1 arcsec" (section 3.4,
     p. 10) on `tce_dikco_msky` or `tce_dicco_msky` over their errors. Each rule leaf's outputs are the class
     frequencies of the training folds (add-one smoothed). The Robovetter's other cuts (LPP, Marshall, model-shift,
     its odd-even statistic) read statistics we do not ship. 3 star-grouped folds x 3 seeds; log loss, lower is
     better.

     | Model | 3 classes: log loss | macro ROC AUC | PC vs FP: log loss | ROC AUC |
     |---|---|---|---|---|
     | rule: period test | 0.362 | 0.836 | 0.238 | 0.926 |
     | rule: period test + centroid offset | 0.306 | 0.861 | 0.181 | 0.962 |
     | rule: sibling within 1% + centroid offset | 0.250 | 0.903 | 0.139 | 0.975 |
     | depth-3 tree, all columns | 0.158 | 0.974 | 0.109 | 0.982 |
     | logistic regression, all columns | 0.120 | 0.991 | 0.087 | 0.992 |
     | LightGBM, untuned, all columns | 0.178 | 0.995 | 0.122 | 0.996 |
     | after C (4,988 rows): best rule | 0.463 | 0.740 | 0.246 | 0.892 |
     | after C: depth-3 tree | 0.317 | 0.910 | 0.200 | 0.927 |
     | after C: logistic regression | 0.214 | 0.970 | 0.172 | 0.961 |
     | after C: LightGBM, untuned | 0.313 | 0.985 | 0.256 | 0.979 |

     The rules reach twice the methods' log loss, so the task as a whole is not the rule; but the rows with a
     same-period sibling are nearly one class (5,450 of 5,457), which is what makes half the task easy. The untuned
     LightGBM is overconfident in log loss; the task probe's random forest reaches 0.116.
   - **Reading:** the summaries are computed over all TCEs of the run, labelled or not, and a vetter has them, so they
     are not a leak by timing. The leak is in the labels: if the 4,987 false positives were labelled for having a
     same-period sibling, the summaries read that rule's input, which is the issue-6 case. The text does not confirm
     the rule; the data leave no documented route for these labels. Dropping the summaries (B) keeps those rows and
     their labels.
   - **Options:**

     | | Option | What it does | Pro | Con | Measured (untuned LightGBM, 3x3 folds) |
     |---|---|---|---|---|---|
     | A | Keep the summaries (implemented until 2026-12-12) | 10,097 rows, 82 columns | no documented label rule reads the relation; what a vetter sees | keeps 5,109 false positives no KOI backs, 4,987 of them likely labelled by the same-period relation | 0.1778 (logistic regression 0.120) |
     | B | Drop the summaries only | 10,097 rows, 78 columns | no column of ours encodes the relation | the rows and their labels stay; the honest sibling read goes for the rest | 0.2922 |
     | C | Drop the false positives that no KOI backs (implemented) | 4,988 rows on 4,040 stars (planet candidate 3,600, false positive 1,069, non-transiting 319; 5,109 dropped); summaries kept | no label left whose source is undocumented; the 463 KOI-backed false positives with a sibling keep the honest read | the rule is inferred from the data, not stated; 83% of the false positives go; the class mix turns to 72% candidates; smallest class per test fold 96 | 0.3133 (without summaries 0.3731; logistic regression 0.214) |
     | C2 | Drop the rows the Robovetter's period test decides | 4,678 rows (3,572, 841, 265) | the literal rule | the rule is not the label source; drops 28 candidates and 54 non-transiting labels the vetters set | 0.3644 |
     | D | Retire | out of the benchmark | | after C a real task remains (rules 0.463 against 0.214) |  |

   - **Recommendation:** C: it applies your issue-6 instruction ("We don't want any samples that are set by
     deterministic rules") to the labels a rule set or may have set, as issue 6 did for the non-transiting labels
     that could not be told apart, and leaves a task the published rules do not solve. A only if you accept the
     section 6.2 sentence as the vetters' own judgment. Not B (it keeps the rows) and not D. **Decision:** A, B, C,
     C2 or D?

   **Notes for the AI:** on C, join the four KOI tables of the archive (Q1-Q12, Q1-Q16, DR24, cumulative: kepid,
   period, epoch) as a fourth source, used only for the mask; in `_clean` drop the labelled false positives with no
   KOI of their star within 0.1% in period and 6 hours in epoch; rewrite the label bullets, `task_summary`, every
   count and the accepted warnings; re-run `dataset check` and the task, leak and group probes. On C2, drop the rows
   whose nearest-period sibling ratio lies within 0.00115 of a whole number. On B, as above.

   **Andrej (2026-12-12, discuss):** Reply (C): Drop the false positives that no KOI backs

   **Resolved (2026-12-12, Andrej):** C, the labelled false positives that match no KOI are dropped; the sibling
   summaries stay.
   - `dataset.py`: the archive's four KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative; star, period and epoch)
     are a fourth source file, fetched by TAP as `download_description` says; `_load_raw` flags each TCE that matches
     a KOI of its star (period within 0.1%, epoch within 6 hours), and `_clean` drops, after issue 5's drop, the
     labelled false positives without a match: 5,109, as the answer counted. The 3,600 planet candidates and the 319
     non-transiting TCEs are untouched. A dropped bullet with the evidence above was added; `task_summary` (row,
     fit), the time basis, the grouping definition, `splits_comment`, the sibling and placeholder counts were
     rewritten; the accepted `dataset_pure_feature_value` warning no longer fires and was removed.
   - Check: 0 errors, 0 warnings (`task_group_labels_mismatch` accepted as before: 29 of 648 multi-TCE stars carry
     two classes); 4,988 rows (planet candidate 3,600, false positive 1,069, non-transiting 319) on 4,040 stars
     (2,512 lose all their labelled TCEs), 82 features, 9 grouped splits; every test fold holds at least 90 of each
     class (false positive 333 to 380, non-transiting 90 to 117).
   - The sibling summaries, re-checked: `siblings_within_1pct_period` flags 470 TCEs (463 false positives, all
     KOI-backed, and 7 planet candidates), 9.4% of the rows; the Robovetter's period test 581 (499, 54 non-transiting,
     28 candidates). They still add (3 star-grouped folds x 3 seeds, log loss with / without them): untuned LightGBM
     0.3133 / 0.3731, logistic regression 0.214 / 0.256, depth-3 tree 0.317 / 0.352. The depth-3 tree matches the
     untuned LightGBM in log loss only because that model is overconfident; it stays well behind the methods
     (logistic regression 0.214, the task probe's random forest 0.197; macro ROC AUC 0.916 against 0.985). No rule
     region is left for them to read: the best published-threshold rule scores 0.463.
   - Probes: task probe (9 of 9 splits) random forest 0.197, linear 0.225, LightGBM 0.285, best single feature
     0.585, dummy 0.742, no flags; leak probe depth-2/3 tree 0.800/0.916 against 0.985, no exact copies; group probe
     IID-grouped gap 0.000.
   - What changes with it: the false positives left are KOIs only, and the class mix moves to 72% candidates, 21%
     false positives and 6% non-transiting; issue 9.

9. **Keep three classes now that every false positive is a KOI?**

   * **Problem:**
     - After issue 8's drop, 4,660 of the 4,669 planet candidates and false positives match a KOI (3,591 and 1,069),
       while 298 of the 319 non-transiting TCEs match none (TCERT's "not KOIs" of the Q1-Q12 triage): the two large
       classes are the KOI vetting decision, the third a different population.
     - The class mix is 72% candidates, 21% false positives, 6% non-transiting; the events the use case classifies
       are mostly noise (the Autovetter calls 78% of the 4,630 unlabelled ones non-transiting).
     - `kepler_koi_disposition` (screened `Yes`, not added) is the KOI table's own vetting task on the same objects;
       its DR25 dispositions come from the fully automated Robovetter (Thompson et al. 2018).
   * **Measured** (3 star-grouped folds x 3 seeds; log loss, lower is better):

     | Framing | Rows | logistic regression | untuned LightGBM | best published-threshold rule | depth-3 tree |
     |---|---|---|---|---|---|
     | three classes (A) | 4,988 | 0.214 (0.970) | 0.313 (0.985) | 0.463 (0.740) | 0.317 (0.910) |
     | planet candidate against false positive (B) | 4,669 | 0.172 (ROC AUC 0.961) | 0.256 (0.979) | 0.246 (0.892) | 0.200 (0.927) |

     Macro ROC AUC in brackets for three classes. In the two-class framing the rule edges the untuned LightGBM in
     log loss (0.246 against 0.256, an overconfident model); logistic regression stays ahead (0.172).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Three classes (implemented) | 4,988 rows | keeps the noise-rejection part of the use case, with human labels; the only Kepler task with it | the third class is a separate population of 319 rows; 72% candidates |
     | B | Two classes: planet candidate against false positive | 4,669 rows; binary, log loss or ROC AUC (Shallue and Vanderburg's framing) | one population, the KOI vetting decision | drops the use case's main deployed class; close to `kepler_koi_disposition`; the rule edges the untuned model in log loss |
     | C | Retire in favour of `kepler_koi_disposition` | out of the benchmark | one Kepler task | that table's labels are the Robovetter's rules, which the issue-6 instruction excludes; loses the non-transiting class |

   * **Recommendation:** A: the non-transiting labels are the vetters' own and are what separates this task from the
     KOI table's; B makes it the KOI task with weaker headroom over a rule. When `kepler_koi_disposition` comes up,
     its overlap with this record should be decided there. **Decision:** A, B or C?

   **Notes for the AI:** on B, drop the non-transiting class, set the problem type to binary, decide the metric with
   the curator, rewrite the counts, re-run `dataset check` and the probes. On C, retire the record with the reason and
   remove the folder.

   **Andrej (2026-12-12, ok):** As implemented (A).

   **Resolved (2026-12-12, Andrej):** A, three classes (planet candidate 3,600, false positive 1,069, non-transiting
   319 on 4,988 rows); `dataset.py` unchanged by this issue. The non-transiting labels are the vetters' own and keep
   the noise-rejection part of the use case; the overlap with `kepler_koi_disposition` is decided when that record
   comes up.

**Review panel:** ship after changes (mediator). Tier full: seven evidence agents, the advocate and the critic with one
rebuttal each, the mediator. Claim audit: 35 claims, 27 hold, 3 refuted (the MES-rule count, "rule regions are harder",
the solar defaults; all fixed), 2 qualified, 3 untested; none touches the target, the split or the metric. Blind review:
include with changes; its main concern, twins of one contaminating signal on several stars across the split, is kept
as natural (they occur at the deployed rate) and noted. Task gamer: one moderate exploit, the unlabelled siblings
(0.022 log loss untuned, 0 under a strong honest model; issue 2); features over a star's other periods, which the task
allows, halve the log loss (0.228 to 0.100). Agreed: the star split, the metric, the drops, the cleaning and note
changes (made). Disputed: whether the label-rule inputs are kept by a reading of the rule or an amendment (issue 1);
the agreed recount of `tce_count_on_star`, withdrawn after the mediator's run (issue 2).

<details><summary>Mediator</summary>

**Mediator: kepler_dr24_tce_vetting (2026-11-27)**

Tier `full`: 7 evidence agents, advocate and critic with one rebuttal each, mediator. One decisive experiment run by
the mediator (below).

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL-1, SEL-2 hold (SEL-12 departure from htru2/magic measured: tabular PC-vs-rest ROC AUC 0.996 grouped,
  light-curve CNN 0.988 on another split, context only); USE-1/USE-8 hold (fit approximate, wording corrected);
  SEL-5/LEAK-4 triggered: inputs kept, grounding is the curator's (issue 1); LEAK-10 triggered twice: the provenance
  codes dropped (fix now), the absent-sibling signal cannot be removed by the definition (issue 2); LEAK-42 verdict 1,
  natural (note now); USE-10/SPLIT-32 hold (grouped by star, L-FILL.unit).
Value: TP-2, TP-4 hold (log loss 0.243 vs dummy 0.934; depth-3 tree 0.875 vs 0.976 macro AUC); MET-8 fallback log_loss
  holds, computes on all 9 folds (smallest class 806 per test fold).
Quality: CLEAN-10 placeholders left in three blocks: fix now.
Weighed: source + (the source's own RF task), selection - (issue 3), size +.
For the curator: issue 1 (SEL-5 grounding: reading or amendment), issue 2 (absent-sibling signal: keep with note),
  issue 3 (Selection Bias marker).
```

**Decisive experiment: the agreed fix for `tce_count_on_star` does not work**

Both briefs agreed to recount `tce_count_on_star` over the labelled rows. It does not remove the exploit: with
`context="all_rows"` a participant counts a star's labelled rows anyway, and `tce_plnt_num` above that count shows the
star's unlabelled siblings (594 of the 1,320 unlabelled siblings sit in planet-number gaps on 541 stars; PC rate 2.5%
on those 1,007 rows, 24% elsewhere). Untuned LightGBM (default, random_state 0), the 9 shipped splits, log loss:

| Features | mean log loss | per-split range |
|---|---|---|
| shipped (count over all 20,367 TCEs) | 0.2281 | 0.213-0.248 |
| shipped + absent siblings (gamer exploit 1) | 0.2060 | 0.188-0.228 |
| count recounted over labelled rows (the agreed fix) | **0.2060** | 0.187-0.229 |
| recount + planet-number gap | 0.2054 | 0.187-0.228 |
| recount, `tce_plnt_num` dropped | 0.2112 | 0.192-0.236 |
| `tce_count_on_star` dropped | 0.2465 | 0.224-0.268 |
| count and `tce_plnt_num` dropped | 0.2681 | 0.250-0.287 |

The recount hands the untuned model the exploit's full gain. The signal comes from dropping the 4,630 `UNK` rows while
the group stays visible; no column choice removes it (a participant rebuilds the labelled count from `kepid`). The
gamer measured it at 0.000 over a strong honest model (0.1000 to 0.1001). So the recount is withdrawn from the
no-decision list; issue 2.

**Changes to make now (no decision needed)**

All in the definition (`dataset.py`); regenerate the README, rerun `dataset check`
and the task/leak probes, and replace the old numbers in the record's issues.

1. **Label-rule note rewritten (SEL-5, LEAK-4; claims refuted, EV-1).** Replace the bullet "Note: three of the label
   rules…" with: four rules read shipped columns, counted on the raw values among the 15,737 labelled TCEs:
   `tce_prad` > 25 (1,193: 1,027 AFP, 166 NTP, 0 PC; 135 candidates relabelled), `boot_fap` > 1e-11 (1,807; the rule
   used the 9.3 bootstrap, not this column; 247 UNK above it), both MES ratios < 0.5 (171: 91 NTP, 80 AFP, rule fired on
   failed fits too, 0 UNK), period 455-465 d (215, all NTP); union 3,133 (19.9%: 1,722 AFP, 1,406 NTP, 5 PC). Labels the
   rules demonstrably set: about 570 (135 + 171 + 265). The ephemeris-match rule (1,437 AFP, 210 NTP) matched external
   contaminator lists; its footprint is the cross-star twins (change 5). Difficulty by region (grouped OOF LightGBM):
   radius region log loss 0.085 (easiest), any-rule region 0.321, outside 0.249. Delete "The rules decide no class
   alone … scores those TCEs worse than the rest" (refuted for the radius and 459-day regions).
2. **`fit_reason` (USE-8).** Name the four rules (add the 459-day period) and replace "two of the Autovetter's strongest
   statistics" by "most of the Autovetter's eclipsing-binary and contamination statistics (its ranks 1, 2, 6-10 and
   14)".
3. **Drop the provenance codes (LEAK-10; agreed by both sides, column auditor A).** Add `*PROVENANCE_CODES` to the
   `drop_columns` list; `_feature_types` categorical becomes `["tce_quarters"]`; replace the provenance bullet with
   `Potential leak, kept on purpose:` the stellar values and errors still show follow-up of KOI hosts (SPE 82% PC vs
   23% base; the errors recover SPE at ROC AUC 0.999); dropping the codes costs 0.002 log loss; the values are
   Autovetter inputs (#41, #54). Add the drop to `task_summary.changes`.
4. **Placeholders to missing (CLEAN-10, Should; cheap and safe).** Fix the citation "Proxy missing values (CLEAN-7)" to
   CLEAN-10. In `_clean`: (a) where `tce_mesmad == -1` or `tce_minmes == 0` (95 TCEs, weak-secondary test not
   computed), set `tce_minmes`, `tce_maxmes`, `tce_rminmes`, `tce_rmesmad`, `tce_mesmad` to NaN (`tce_rmesmad` is
   negative on 88 rows and nowhere else); (b) on `failed_fit` also set `tce_bin_oedp_stat` to NaN, and
   `tce_num_transits` where it is 0 (300 rows, 0 nowhere else); the 805 zeros of `tce_bin_oedp_stat` on successful fits
   stay; (c) where all four stellar `_err` columns are 0 (176 TCEs, 162 `Solar` defaults 5780 K / 4.44 / 0.0 /
   1.0 R_sun), set the four errors to NaN and say so in the note. In the note, `tce_rsnrmes` is "negative", not "-1".
5. **Cross-star ephemeris twins (LEAK-42 verdict 1 natural, LEAK-43).** Add to `splits_comment`, and as a
   `Potential leak, kept on purpose:` bullet: 3,063 labelled TCEs have a labelled twin on another star (period within
   0.01%, epoch within 2 h), pair label agreement 99.1% vs 55.7% expected; 16.2% of test TCEs have a twin in training,
   14.3% of the UNK TCEs the use case classifies have a labelled twin; holding out whole ephemeris families gives
   0.340 vs 0.260 (linked TCEs 0.616 vs 0.219); part of these labels are the contaminator rule.
6. **Absent-sibling note (LEAK-10, the measured kept leak of issue 2, under option A).** `Potential leak, kept on
   purpose:` the labelled rows of a star, against `tce_count_on_star` or `tce_plnt_num`, show how many of its TCEs went
   unlabelled (PC 25% without, 7% with one); 0.022 log loss over an untuned model (0.228 to 0.206), 0.000 once
   sibling-period features are used; it cannot be removed while the star is visible.
7. **`task_summary.known` (participant level).** Add: "and the star's other events of the run (`all_rows`): features over
   a star's events are allowed". In the notes: an untuned model scores 0.23, a model with sibling-period features 0.10.
8. **`time_basis` (FILL.later answered).** Add: the labels come from two vetting campaigns (Q1-Q12, Q1-Q16) that the
   table cannot key, so no temporal order exists (at most one window under the temporal-split rules); DR25 re-processes
   the same quarters.
9. **Licence (PROV-10, EV-4).** `license="No licence stated; the NASA Exoplanet Archive asks for its acknowledgement
   and a citation of Christiansen et al. 2025"`.
10. **Smallest class per test fold 806, not 819** (builder report and the review).

**Issues for the curator (ranked)**

**1. Label-rule inputs kept: as a reading of SEL-5 or by an amendment (P2/P4; SEL-5 Must, LEAK-4 Must)**

* **Problem:** about 570 labels were set by rules on shipped columns (radius, MES ratios, 459-day period), inside
  regions of 3,133 rows; the radius and period regions are rule-set in full (0 PC over 25 R_E; 215 of 215 NTP at
  455-465 d). SEL-5's literal first step drops the inputs, which here include `tce_period`.
* **Effect:** part of the score re-derives the rules, but small: explicit rule flags gain 0.004 (untuned) and 0.0002
  (strong model); depth-3 tree 0.875 vs 0.976.
* **Agreed by both sides:** keep the inputs; "exception to SEL-5" is withdrawn (a Must takes none); not exclusion.
* **Advocate:** option a, decide as thyroid_discordant under LEAK-4 (no shallow rule carries the target); every SEL-5
  case set a whole label.
* **Critic:** option c, amend SEL-5: two rules set their whole region, so "a reading" is ours, and the next vetting
  catalogue needs a written rule.
* **Options:** a reading (LEAK-4, thyroid_discordant); b drop `tce_prad`, `tce_prad_err`, 4 bootstrap, `tce_rsnrmes`
  (0.260 to 0.285; period and MES inputs stay, so it does not complete SEL-5 either); c amend SEL-5: a rule setting
  part of the labels is tested by LEAK-4 on the whole task, inputs stay when no shallow rule carries it, the notes name
  each region and its score.
* **Mediator:** keep the inputs (b fixes nothing it claims to). Between a and c the rules are silent; I lean c, as
  the radius and period regions do meet SEL-5's text within the region. Only the curator amends a rule.

**2. Absent-sibling signal from dropping the unlabelled rows (P4; LEAK-10 Must, weak)**

* **Problem:** the decisive experiment above: which of a star's TCEs carry a label leaks through the group, whatever
  the count column; the agreed recount carries the full 0.022.
* **Options:** A keep the full-run count with the note (change 6; mildest, the Autovetter's attribute 3 as
  documented); B recount over labelled rows (same leak, documented meaning lost); C drop `tce_count_on_star` and
  `tce_plnt_num` (0.268, and the labelled count is still rebuildable: 0.211).
* **Mediator:** A, a weak transductive signal kept with a measured note (LEAK-30 tension row): 0.000 over a strong
  honest model.

**3. `Selection Bias` marker (P3, Weigh)**

* Labelled vs UNK ROC AUC 0.898 grouped; median MES 12.7 vs 9.6; 78% of UNK called NTP. Builder, advocate, critic,
  domain practitioner and precedent checker all recommend it, as on sdss_17; decide alerce_ztf_light_curve_classes
  alike. Marker only on the curator's word.

**Settled disputes, not issues**

* **Blind reviewer's family grouping:** settled by measurement: twins occur at the deployed rate (16.2% test vs 14.3%
  UNK) and vetters match ephemerides across the run, so LEAK-42 verdict natural; the split stays (note, change 5).
* **One Kepler task or two (PROV-7):** deferred to when `kepler_koi_disposition` is added (sdss_17 issue 8); no
  decision now.

**Task gamer's exploits mapped**

| Exploit | Rule | Known? | Measured | Outcome |
|---|---|---|---|---|
| 1 absent siblings | LEAK-10 (training-set construction) | new (no note) | 0.022 untuned / 0.000 strong; recount does not remove it | issue 2, change 6 |
| 2 cross-star ephemeris match | LEAK-42/43 natural; contaminator rule | new to the notes | 0.006 | change 5 |
| 3 label-rule flags | SEL-5, LEAK-4 | known but note incomplete (459-day missing, "harder" refuted) | 0.004 / 0.0002 | change 1, issue 1 |
| 4 sky neighbours | LEAK-42 (spatial) | new | at noise (0.0025 / 0.0007) | none |
| provenance codes ("found nothing", minor) | LEAK-10 | new | 0.002 | change 3 |
| flaw A sibling-period context | not a leak; USE-3 (known at delivery) | new | 0.228 to 0.100 | change 7 |
| `av_training_set` lookup in the public table | public-label lookup | universal | full | none |

**Agreed facts**

15,737 labelled TCEs on 9,865 stars (PC 3,600, AFP 9,596, NTP 2,541); 4,630 UNK dropped; 0 stars shared across the 9
splits; 72% of UNK on stars without a labelled TCE; `av_*`, `tce_nkoi`, `tce_ioflag` correctly dropped; no copies; no
class-dependent recording (0.9729 vs 0.9726); log loss 0.243 vs dummy 0.934, RF 0.294, linear 0.436; IID vs grouped
gap 0.002 AUC; `log_loss` fallback (no source cost or threshold, MET-6); claim audit 35 claims: 27 hold, 3 refuted
(MES count, "harder", solar defaults), 2 qualified, 3 untested; nothing refuted touches target, split or metric.

**Consistency with precedent**

Followed: sdss_17 and alerce_ztf (Selection Bias, fallback metric, L-FILL.unit), kickstarter/ecoli_proteins (drops),
pricing_game `client_n_vehicles` (group count), sdss_17 issue 8 (sibling deferred). Departures: SEL-12 from htru2 and
magic, with the measured fact (keep "competitive", not "better"); SEL-5, first partial-rule case, no exception
allowed, so issue 1 is a reading or an amendment, not a departure.

</details>

<details><summary>Claim audit</summary>

**Claim audit: kepler_dr24_tce_vetting (2026-11-27)**

**Verdict:** 35 claims checked. 27 hold, 3 refuted, 2 hold with a qualification, 3 untested. Nothing refuted touches the target, the split or the metric. Two refutations change issue 1's numbers and its "Effect" line. One finding is new: 176 rows carry solar default stellar parameters with zero errors. All tests ran on the shipped frame and the shipped 3 x 3 grouped splits, or on the raw TAP table (SHA-256 `7303abe76f10e9cb`, 22,537,047 bytes, matches the README).

**Refuted and qualified, ranked**

1. **The MES-ratio rule region is 171 labelled TCEs, not 104, and the union is 3,013, not 2,970** (claim 22; the issue 1 table; curation note "Note: three of the label rules"; SEL-5, LEAK-4).
   * The builder computed the ratios on the cleaned frame. There `tce_model_snr` is NaN where the transit fit failed, so those 67 rows dropped out.
   * On the raw values (-1 for a failed fit), both ratios < 0.5 holds for exactly 171 labelled TCEs (91 NTP, 80 AFP, 0 PC). That is the KSCI-19091 s.6.4 count, and 0 of the 4,630 UNK TCEs meet it. So the rule was applied to every TCE of the run, on these exact columns, placeholder included.
   * A model still sees the rule through the robstat ratio plus the missing fit SNR.
   * Remedy: correct the counts in the note and in issue 1 (MES 171: 91 NTP, 80 AFP; union 3,013: 1,722 AFP, 1,286 NTP, 5 PC). Say that the rule fired on failed fits too.
2. **"The rules decide no class alone; the TCEs in rule regions are harder, not easier" holds only on average** (claim 22, issue 1 "Effect on the task").
   * `tce_prad` > 25 removes the planet-candidate class outright. The largest PC radius is 24.96, and none of the 450 UNK TCEs over 25 was predicted PC by the Autovetter. Together with the MES rule, PC is ruled out by a shipped-column rule on 1,328 rows (8.4%).
   * Grouped OOF LightGBM (shipped repeat 0) scores these regions very differently:

     | Region | n | log loss | accuracy | mean P(PC) |
     |---|---|---|---|---|
     | all | 15,737 | 0.263 | 0.918 | 0.233 |
     | `tce_prad` > 25 | 1,193 | **0.085** | **0.978** | 0.0006 |
     | MES rule (raw) | 171 | 0.967 | 0.754 | 0.0045 |
     | any rule (raw) | 3,013 | 0.321 | 0.862 | 0.0018 |
     | outside | 12,724 | 0.249 | 0.932 | 0.287 |

   * The radius region is the easiest part of the data. The difficulty sits in the bootstrap and MES regions (AFP vs NTP).
   * Remedy: rewrite the "Effect" line and the note. Say that the radius rule makes PC impossible above 25 R_E and makes those rows easy (log loss 0.085), and that the other rules leave AFP vs NTP hard. Option A may still be the right call: the cut is physical, and 1,027 of the 1,193 rows are AFP. But the curator should decide on the true picture.
3. **Solar-default stellar parameters are not turned into missing values** (implied claim "pipeline placeholders to missing", claim 7; checklist P7 "Dtypes and cleaning: pass"; CLEAN-7).
   * 176 labelled TCEs have all four stellar errors at exactly 0. Of those, 162 have provenance `Solar`, with `tce_steff` 5780, `tce_slogg` 4.44, `tce_smet` 0 and `tce_sradius` 1.0 at the quartiles. These are the pipeline's default for a star with no catalogue parameters.
   * Their class mix is 143 AFP, 25 NTP, 8 PC (81% AFP against 61% overall).
   * The provenance category already marks them, so a model is not misled. But the zero errors are placeholders of the kind the definition turns into NaN for the fit uncertainties, and claim 21 lists the provenance codes without `Solar`.
   * Mildest remedy: a note naming the solar default (176 rows, errors 0). Optionally turn the four `_err` columns into NaN where all are 0, which matches the fit-uncertainty treatment.
4. **"`tce_rsnrmes` -1" for failed fits is wrong** (claim 19, curation note "Proxy missing values").
   * In the 783 labelled failed-fit rows, `tce_rsnrmes` ranges from -0.139 to -5.7e-10 (the -1 SNR divided by the MES). It is never -1.
   * The code sets it to NaN on `tce_model_snr == -1` anyway, so the data is right and only the note is wrong. Remedy: "negative" instead of "-1".
5. **Smallest class per test fold is 806, not 819** (checklist P6 "Worth benchmarking"). The builder's task probe ran 5 of 9 splits; over all 9 the smallest NTP count is 806. Cosmetic.

**Untested**

* **Claim 28 / P2: Shallue and Vanderburg 2018 used these DR24 Autovetter labels with TCEs split at random, AUC 0.988.** The abstract confirms the 98.8% ranking figure. The PDF text could not be read here (no PDF extractor in the environment), so the split and the label source are not confirmed from the text. It matters only as context (EV-4).
* **Claim 30, licence "Public domain".** The archive's acknowledgement page states no licence. It asks for the standard acknowledgement ("This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology…") and a citation of Christiansen et al. (2025). Remedy: write the licence as "no licence stated; acknowledgement and archive citation requested" rather than "Public domain". The DOI 10.26133/NEA23 resolves to KSCI-19091 (Autovetter catalogue document), so the bibtex holds.
* **Claim 24, number format.** I did not re-run it. The builder's number-format check supports it: four significant digits for every class, and values + significant digits score 0.9729 against 0.9726 for the values alone.

**Claim table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1-2, 5 | question, use case, known at delivery | task_summary | KSCI-19091 s.2-6; column list | holds | all kept columns are DV outputs; `av_*`, `tce_nkoi`, `tce_ioflag` dropped | USE-1, LEAK-10 |
| 3, 9, 11 | 20,367 TCEs / 12,669 stars / 158 cols; 15,737 labelled on 9,865 stars; PC 3,600, AFP 9,596, NTP 2,541, UNK 4,630 | summary, notes | raw counts | holds | exact | — |
| 4 | label mostly human, partly rules | summary | KSCI s.6 | holds | see 22 | SEL-5 |
| 6, 26 | grouped by star; 72% of UNK on unlabelled stars | split, time basis | star overlap train/test; UNK share | holds | 0 shared stars in all 9 splits; 71.5% | USE-10 |
| 7, 19 | placeholders to missing | changes, notes | sentinel scan of the shipped frame | qualified | fit, centroid, bootstrap, mesmad sentinels gone; 176 solar-default rows with errors 0 remain (finding 3); `tce_rsnrmes` not -1 (finding 4) | CLEAN-7 |
| 8 | fit approximate | summary | — | holds | judgement backed by 22, 23 | USE-8 |
| 10 | prediction point = run delivered | notes | — | holds | no post-vetting column left (`tce_nkoi`, `tce_ioflag`, `av_*` out) | LEAK-10 |
| 12 | label-construction counts (135, 1,437, 265, 210, 1,790, 171, 74; KOI table 2015-02-13) | notes | KSCI text | holds | every number in s.6.1-6.5 | PROV-1 |
| 13 | `av_pred_class` agrees 97.3% | notes | compare | holds | 0.9734 | LEAK-10 |
| 14 | `tce_nkoi`: 29%, 10,686 zeros none PC, AUC 0.885 | notes | recompute | holds | 0.2901; 10,686 (7,376 labelled, 0 PC); 0.8846 | LEAK-10 |
| 15 | count on star = max planet number | notes | recompute | holds | equal on 100% of rows | LEAK-27 |
| 16 | `tce_ioflag` 1,378 set, none PC | notes | recompute | holds | 1,378; labelled 526 AFP, 87 NTP | LEAK-10 |
| 17 | constants and empty DR25 columns | notes | explore output | holds | 1 unique value each; 38 empty | CLEAN |
| 18 | `tce_time0` = bk + 2,454,833, 50 values; err a copy | notes | recompute | holds | 50 unique; max abs diff 5 d (rounding); err equal on 100% | CLEAN |
| 20 | `tce_quarters` 229 / 201 patterns, 71% all 17 | notes | recompute | holds | 229 / 201; 71.2% of the run (70.4% of labelled) | CLEAN |
| 21 | provenance codes categorical | notes | values | qualified | also holds a `Solar` default code (finding 3) | CLEAN |
| 22 | rule regions 1,193 / 1,807 / 104, union 2,970; harder | notes, issue 1 | raw rules on labelled and UNK; OOF by region | **refuted (MES count, union; "harder")** | 171 (UNK 0); union 3,013; prad region log loss 0.085 | SEL-5, LEAK-4 |
| 22b | bootstrap rule used the 9.3 bootstrap, not `boot_fap` | notes | UNK over 1e-11 | holds | 247 UNK over 1e-11 (rule not applied on this column); 5 PC over it | SEL-5 |
| 22c | MES rule reads exactly `tce_robstat`/MES and `tce_model_snr`/MES | issue 1 | count on raw | holds | 171 = KSCI's 171; `tce_rsnrmes` = SNR/MES to 0.002 | — |
| 23 | selection: MES 12.7 vs 9.6; AUC 0.898; 78% UNK NTP | notes | medians; builder's AUC | holds | 12.69 / 9.62; 3,611 of 4,630 | SEL |
| 24 | no class-dependent recording | notes | builder's format check | untested (not re-run) | see above | LEAK-13 |
| 25 | no exact copies; no repeated planet number | notes | duplicate scan | holds | 0 duplicated feature rows; 0 repeated (kepid, plnt_num) | LEAK-16 |
| 27 | 5,505 one-TCE stars, 4,360 with 2-8 | grouping | recompute | holds | exact, max 8 | — |
| 28 | source scores OOB on random TCEs; S&V random | splits_comment | KSCI s.8.1; S&V | holds / untested | KSCI s.8.1 OOB confirmed; S&V not read | SPLIT |
| 29 | fallback `log_loss`; no cost or threshold in the sources | Metric | KSCI s.8 tables 2-4; McCauliff abstract and s.5; MET-5/6 | holds | confusion matrix and overall/per-class/PC false-alarm error rates side by side; no cost or fixed threshold; McCauliff's 5.85% is a headline error rate (MET-5: not a deliberate choice) | MET-5, MET-6, MET-8 |
| 29b | metric computable on every fold | — | prior-probability dummy, declared scorer, 9 splits | holds | log loss 0.920-0.948; every class in every fold (min 806) | MET-2 |
| 30 | licence public domain; DOI | Source | archive acknowledgement page; doi.org | untested (licence) / holds (DOI) | no licence stated; DOI → KSCI-19091 | PROV-10 |
| 31 | TAP download reproduces the table | download | hash and shape | holds | 20,367 x 158; SHA matches the README | PROV-8 |
| 32 | collection tags | record | facts behind them | holds | one run, labels from later campaigns, stars recur | SPLIT-32 |
| 33 | screening facts | record | counts; McCauliff text; KSCI table 4 | holds, one stale | counts exact; 5.85% and 2.7% found; "117 database columns" is the doc page's count, while TAP returns 158 (38 empty) | — |
| 34-35 | rule labels confirmed; tabular competitive | record | 22; task probes | holds | LightGBM PC-vs-rest ROC AUC 0.996 grouped | SEL-12/13 |

**Verifier pass on the builder's checklist (items marked pass without enough evidence)**

* **P7 Dtypes and cleaning, "pass".** Not fully. The solar-default stellar parameters were missed (finding 3), and the note on `tce_rsnrmes` is wrong (finding 4).
* **proc "Notes match the code", "pass".** Not fully. The MES count (finding 1) and the `tce_rsnrmes` wording (finding 4) do not match the data.
* **P4 "Circular features: concern".** Correctly flagged, but the evidence under it understates the MES rule and misreads the radius region (findings 1 and 2).
* **P6 Metric, "computes on every fold".** No evidence was given; I verified it (table row 29b).
* **P6 "smallest class 819".** 806 over all 9 splits.
* **P4 "Spans set by the outcome: pass".** No test was given. On inspection, the only durations are transit durations and ingress (physical fit outputs), so the pass stands.
* **proc "Licence: cannot verify".** Now partly checked: no licence is stated, and acknowledgement plus the Christiansen et al. 2025 citation are requested.
* All other checklist passes have evidence I could trace to a probe file or that I reproduced.

</details>

<details><summary>Column audit</summary>

**Column audit: kepler_dr24_tce_vetting**

**Verdict:** ship after small changes. Every kept column is a pipeline output of the DR24 run. The Autovetter outputs, `tce_nkoi` and `tce_ioflag` were dropped correctly. One family of columns carries a vetting outcome: the stellar-parameter provenance (spectroscopy was done on stars that earlier vetting had promoted). It is small in score and the values themselves still carry it. Separately, a fourth label rule reads a column we ship (`tce_period`, the 459-day systematic), and the README does not mention it. Three placeholder blocks were left as values.

Sources checked: the archive's column definitions (API_tce_columns) and KSCI-19091 sections 2, 5 and 6. Experiments: LightGBM untuned, StratifiedGroupKFold by star, 3 folds x 3 seeds (the builder's setup).

**Files**

The release is the one TCE table, and it is read whole. The DV PDFs, the light curves and the KOI tables were left out, each with a reason. Nothing is missing.

**Problems, ranked**

**1. Stellar-parameter provenance marks stars that vetting had already promoted (P4, LEAK-10, Weigh; small)**

* **Evidence:**
  * Stars with spectroscopic Teff (`tce_steff_prov` = SPE*: SPE57-61, Buchhave/Everett-type follow-up of KOI hosts) are 82% planet candidates among the labelled TCEs (1,303 of 1,585). The base rate is 23%.
  * Across the whole run, 87% of SPE TCEs sit on a star that holds a KOI (1,489 of 1,702), against 48% of all TCEs.
  * Among the unlabelled (UNK) TCEs the use case classifies, 2.5% are SPE (117 of 4,630), against 10.8% of the labelled ones.
  * AST (asteroseismology) and TRA (parameters from the transit or eclipse itself) are the same kind of follow-up. TRA is 28 of 40 PC.
* **Mechanism:** the label is the earlier TCERT disposition of the same signal (KSCI s.6.1). The follow-up spectroscopy was ordered because of that disposition. This is the same reasoning that dropped `tce_nkoi`.
* **Size:**

  | Setting | log loss | PC ROC AUC |
  |---|---|---|
  | shipped | 0.2596 | 0.9958 |
  | without the 4 provenance codes | 0.2618 | 0.9956 |
  | without the codes and the 4 stellar errors | 0.2613 | 0.9953 |
  | provenance codes alone | 0.789 | 0.767 |
  | stellar values + errors alone | 0.776 | 0.878 |

  The stellar errors alone recover SPE provenance at ROC AUC 0.999, and the values with errors and limb-darkening coefficients at 0.9998. Dropping the codes therefore does not remove the marker. Removing it would mean dropping the stellar parameters, which the Autovetter used (effectiveTemp #41, radius #54).
* **Options:**
  * A (mildest): drop the 4 provenance codes, which are not Autovetter attributes. Also add a `Potential leak, kept on purpose:` note that the stellar values and errors of followed-up stars still show the follow-up, measured at about 0.002 log loss.
  * B: keep everything and add only the note.
* **Recommendation:** A.

**2. A fourth label rule reads a shipped column: the 459-day period (P3/P4, SEL-5, LEAK-4; note only)**

* **Evidence:** KSCI s.6.3 labels 265 TCEs with "a spurious 459-day period" as NTP. Among the labelled TCEs:
  * `tce_period` between 455 and 465 days: 215 TCEs, all NTP.
  * between 440 and 480 days: 241 NTP, 5 PC, 2 AFP.
* **The gap:** the curation note says "three of the label rules read columns we ship" (radius, bootstrap, MES ratios). This is a fourth, and it is not in the builder's rule-region experiment.
* **Size:** it covers 1.4% of rows and is a known instrumental systematic that a vetter applies too, so it does not change the decision on issue 1 of the builder's draft.
* **Remedy:** add it to that bullet and to the rule-region counts.

**3. Placeholders left as values (P7, CLEAN-7, Should)**

All three are pipeline failures, not class-dependent recording. They are still placeholders, not measurements.

* **Weak-secondary test not computed (95 TCEs, all AFP, periods 0.5 to 5 days):**
  * `tce_minmes` = 0, `tce_maxmes` = 0 (88 of the 95) and `tce_rminmes` = 0.
  * `tce_mesmad` = -1 was set to missing, but its ratio `tce_rmesmad` = MES / -1 stayed: negative for 88 TCEs (-30.9 to -8.1), and no other row is negative.
  * Remedy: where `tce_mesmad` == -1 or `tce_minmes` == 0, set `tce_minmes`, `tce_maxmes`, `tce_rminmes`, `tce_rmesmad` and `tce_mesmad` to missing.
* **Failed transit fit (`tce_model_snr` = -1; 783 labelled TCEs, 651 AFP, 128 NTP, 4 PC):**
  * `tce_bin_oedp_stat` is 0 for all 783. Another 805 TCEs whose fit succeeded also have 0 (543 AFP, 255 NTP, 7 PC); the codebook does not say what 0 means there.
  * `tce_num_transits` is 0 for 300 of the 783, and 0 nowhere else.
  * Remedy: add `tce_bin_oedp_stat` and the zero `tce_num_transits` to the failed-fit block. The 805 other zeros are a question (keep them as reported).
* **Stellar errors of 0 (176 TCEs; 162 are `Solar` provenance, the solar defaults 5780 K / 4.44 / 0.0 / 1.0 R_sun):**
  * `tce_steff_err`, `tce_slogg_err`, `tce_smet_err` and `tce_sradius_err` = 0 means "not measured".
  * Remedy: set these errors to missing. If the provenance codes go (issue 1), keep the solar default values as reported; the missing error marks them.

**4. Questions, no change proposed**

* **`tce_quarters` (category, 201 levels):** right as a category, since it is a 17-bit mask. 17 binary quarter flags would generalise to unseen patterns, but that is feature engineering, so leave it.
* **Centroid statistics missing by class (PC 0.2%, AFP 8.7%, NTP 15%):** the pipeline left them uncomputed before any vetting. This is legitimate signal, not recording by the outcome (LEAK-13 does not apply).

**Column table (95 features)**

All columns are known at the prediction point: the DV report of the run is delivered before the vetting.

| Column(s) | Meaning (archive) | Known at prediction? | dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| `tce_period`, `_err` | orbital period | yes | float; err NaN on failed fit | fine; 459-day rule region (issue 2) | SEL-5 |
| `tce_time0bk`, `_err` | epoch of first transit, BKJD | yes | float | fine | |
| `tce_ror`, `tce_dor`, `tce_incl`, `tce_impact`, `tce_duration`, `tce_ingress`, `tce_depth` and their `_err` | Mandel-Agol fit parameters | yes | float; errors NaN on failed fit (5.0%) | fine | CLEAN-7 |
| `tce_ldm_coeff1-4` | limb-darkening coefficients from stellar parameters | yes | float | fine; carry stellar provenance (issue 1) | LEAK-10 |
| `tce_num_transits` | expected transits in the data | yes | int; 0 = failed-fit placeholder for 300 | cleaning (issue 3) | CLEAN-7 |
| `tce_full_conv` | fit converged | yes | 0/1 | fine | |
| `tce_model_snr`, `tce_model_chisq`, `tce_model_dof` | fit SNR, chi-square, dof | yes | -1 to NaN (done) | fine | CLEAN-7 |
| `tce_robstat` | robust statistic | yes | float | fine; MES-ratio rule input | SEL-5 |
| `tce_dof1`, `tce_dof2`, `tce_chisq1`, `tce_chisq2` | TPS chi-square discriminators | yes | float/int | fine | |
| `tce_prad`, `_err` | planet radius | yes | float | fine; 25 R_earth rule input (builder issue 1) | SEL-5 |
| `tce_sma`, `_err`, `tce_eqt`, `_err` | semi-major axis, equilibrium temperature | yes | float | fine | |
| `tce_steff`, `tce_slogg`, `tce_smet`, `tce_sradius` | stellar parameters | yes (stellar table of the run) | float | keep; values refined by follow-up (issue 1) | LEAK-10 |
| `tce_steff_err`, `tce_slogg_err`, `tce_smet_err`, `tce_sradius_err` | their errors | yes | 0 = not measured for 176 | cleaning (issue 3); provenance marker (issue 1) | CLEAN-7, LEAK-10 |
| `tce_steff_prov`, `tce_slogg_prov`, `tce_smet_prov`, `tce_sradius_prov` | source of the stellar parameters (KIC, PHO, SPE, AST, TRA, Solar, DSEP, MULT) | in the table, but SPE/AST/TRA follow from earlier vetting | category | leak, drop (issue 1, option A) | LEAK-10 |
| `tce_quarters` | quarters passed to TPS | yes | category, leading zeros restored | fine | |
| `tce_max_sngle_ev`, `tce_max_mult_ev` | SES, MES | yes | float | fine | |
| `tce_maxmes`, `tce_minmes`, `tce_maxmesd`, `tce_minmesd`, `tce_mesmad` | weak-secondary test | yes | 0 placeholders for 95; `tce_mesmad` -1 to NaN (done) | cleaning (issue 3) | CLEAN-7 |
| `tce_rmesmad`, `tce_rminmes` | ratios MES/MAD, minMES/MES | yes | MES/-1 negative for 88; 0 for 95 | cleaning (issue 3) | CLEAN-7 |
| `tce_rsnrmes` | ratio SNR/MES | yes | NaN on failed fit (done) | fine; MES-ratio rule input | SEL-5 |
| `tce_bin_oedp_stat` | odd-even depth statistic | yes | 0 for all failed fits | cleaning (issue 3) | CLEAN-7 |
| `boot_fap`, `boot_mesthresh`, `boot_mesmean`, `boot_messtd` | bootstrap false-alarm statistics | yes | -1 to NaN (done) | fine; related to the bootstrap rule (9.3 bootstrap, not this column) | SEL-5 |
| `tce_fwm_stat`, `tce_fwm_sra`, `tce_fwm_sdec`, `tce_fwm_srao`, `tce_fwm_sdeco`, `tce_fwm_prao`, `tce_fwm_pdeco` and their `_err` (except `tce_fwm_stat`) | flux-weighted centroid source position, shifts, offsets | yes | 0/-1 placeholders to NaN (done) | fine; `sra`/`sdec` are within 0.35 deg of the star's position | |
| `tce_dicco_mra`, `_mdec`, `_msky`, `tce_dikco_mra`, `_mdec`, `_msky` and their `_err` | PRF difference-image offsets (to the OOT centroid, to the KIC position) | yes | placeholders to NaN (done) | fine | |
| `ra`, `dec` | star position | yes | float | fine; no gain (0.2593 without) | |
| `tce_plnt_num` | detection order on the star | yes | int | fine | |
| `tce_count_on_star` (added) | TCEs of the run on the star, labelled or not | yes | int, from all 20,367 rows, no label used | fine | LEAK-27 |

Dropped and correctly so: `av_*` (Autovetter outputs), `tce_nkoi` (KOI count), `tce_ioflag`, the DV links, 8 constants, 38 empty DR25 columns, and `tce_time0`/`_err` (a copy of `time0bk`). `kepid` is the group only.

</details>

<details><summary>Split audit</summary>

**Split audit: kepler_dr24_tce_vetting (2026-11-27)**

**Verdict: right with notes.** Grouped by star (`kepid`), `L-FILL.unit`, `RetrospectiveFillIn` is the split the use
case asks for. TCEs of one star belong together. Ephemeris-matched TCEs on other stars (contamination) do cross the
split, but at the rate the deployed vetting meets them. The splits comment should say so (the fix is a note).

**The tree, walked from the record**

Collection type `Survey` (one Kepler field, one pipeline run). The path:

* [SUR.meets] The use case is to classify the 4,630 `UNK` TCEs of the same run. They are signals inside what the
  survey covered, so the walk goes to the Fill-in step.
* [FILL.later] No. The run dates no TCE. All 20,367 TCEs come from one delivery (table of 2015-01-15). The labels are
  older vetting (Q1-Q12, Q1-Q16 KOIs), but nothing in the table orders the signals. Raw order is `kepid` order: the time
  probe's drift (z 32) follows KIC declination strips, not time.
* [FILL.scattered] Scattered. The unlabelled TCEs sit across the whole field and on every kind of star.
* [FILL.units] Yes. 4,360 of the 9,865 labelled stars have 2 to 8 TCEs, and 72% of `UNK` TCEs sit on stars with no
  labelled TCE.

**Leaf `L-FILL.unit`.** This matches the definition's `split_leaf`, its time basis and the splits it ships. No question
was forced.

**DR25 and a temporal reading.** DR25 does not add a later moment. It re-processes the same Q1-Q17 quarters with
pipeline 9.3, so there is no new observation. Its labels (Robovetter dispositions) are another target, and none of it
is in this table. Kepler's prime mission ended with Q17. The only order inside DR24 is which vetting campaign first
labelled a TCE (Q1-Q12 or Q1-Q16), and the table cannot key it. The time basis line already says "Not tested: a later
run or another mission (DR25, K2, TESS)". That is the right place for it, and no temporal split follows.

**Is the star the right group?**

Tested with LightGBM (untuned), StratifiedGroupKFold 3 folds x 3 seeds, log loss (lower is better).

**Within a star.** A star's TCEs share its parameters, light curve and pixels. The group probe finds 90.9% of
multi-TCE stars single-label, with label variance explained by the group 0.94 against 0.62 shuffled. Grouping by star
is needed (USE-10) even though the score gap is small (ROC AUC 0.978 IID vs 0.976 grouped).

**Across stars: ephemeris-matched contamination (raised by the domain practitioner).** A TCE matches when its period
is within 0.01% and its epoch within 2 h of a TCE on another star.

* 3,063 labelled TCEs have a labelled twin on another star (34,435 pairs; families of up to 281 TCEs around one bright
  contaminator). They split 74.9% AFP, 22.5% NTP and 2.6% PC.
* The link is real, and the label travels with it (LEAK-43):
  * Pair label agreement is 99.1%, against 55.7% expected from the linked rows' class mix.
  * With a looser match (0.1% period, epoch within one duration) the run has 63,119 pairs, against about 25,100 with
    epochs shuffled.
  * This is the label rule of KSCI-19091 s.6: 1,437 TCEs matched to eclipsing-binary contaminators were set AFP, and
    210 matched to RR Lyrae were set NTP.
* Under the shipped star grouping, 16.2% of test TCEs have a twin with a label in training.
* **In deployment the twin is there too.** Of the 4,630 `UNK` TCEs the Autovetter classifies, 660 (14.3%) have a
  labelled twin on another star (majority label: AFP 541, NTP 100, PC 19). The vetters (and the label rule) match
  ephemerides across the whole run, labelled TCEs included. So the twin is information the actor holds at the
  prediction point, and the shipped split exposes it at about the deployed rate (16.2% vs 14.3%).

| Grouping | Extra features | log loss (sd) | accuracy | log loss on the 3,063 linked TCEs | test TCEs with a labelled twin in train |
|---|---|---|---|---|---|
| star (shipped) | none | 0.260 (0.002) | 0.918 | 0.219 | 16.2% |
| star (shipped) | ephemeris-match count in the run | 0.253 (0.003) | 0.922 | 0.192 | |
| star (shipped) | match count + the twins' training labels | 0.253 (0.002) | 0.924 | 0.185 | 16.2% |
| star + ephemeris family (8,001 groups) | none | 0.340 (0.004) | 0.901 | 0.616 | 0% |
| star + ephemeris family | match count + twins' labels | 0.328 (0.006) | 0.905 | 0.558 | 0% |

What the table shows:

* An explicit twin lookup gains little over the plain features under the shipped split (0.260 to 0.253). Even so, the
  plain model already reads the twins through `tce_period` and `tce_time0bk`: holding whole families out triples the
  linked TCEs' log loss (0.219 to 0.616).
* Grouping by family would test a case the use case does not have: a contaminated TCE whose contaminator has never been
  vetted. In the real run, 14% of the TCEs to classify have a vetted twin.

**Verdict (LEAK-42): natural, kept on purpose.** The cross-star link is known at the prediction point and occurs at the
deployed rate. It is not an entity leak to fix with the split.

**Neighbouring stars and CCD modules.**

* Sky cells of 0.5 deg (730 groups): log loss 0.269 against 0.260.
* Sky cells of 2 deg, about one CCD module (77 groups): 0.315 (sd 0.032).
* Dropping `ra` and `dec` changes nothing (star 0.259, 2-deg cells 0.315). The coordinates carry no learned location.
  The cell effect comes mostly from contamination families, which are local on the sky (the median separation of loose
  pairs is 1.4 deg).
* The use case does not hold out a module. The `UNK` TCEs lie across the same field and modules as the labelled ones.
  The 2-deg setting also has too few groups for stable folds.

**Not a split matter, for the record.** The spurious ~459-day period:

* 248 labelled TCEs on 247 stars have a period of 440-480 days (241 NTP). That is the label rule "265 TCEs with a
  spurious 459-day period set NTP".
* A model learns period ≈ 459 → NTP whatever the split. This belongs to the issue on rule-made labels (issue 1), not
  to the grouping.

**Problems, ranked**

1. **The splits comment does not mention cross-star ephemeris twins (P4, LEAK-42/43, Should).**
   * Evidence: 3,063 linked TCEs with 99.1% label agreement. 16.2% of test TCEs have a labelled twin in training,
     against 14.3% of `UNK` TCEs in deployment. Family holdout scores 0.340 vs 0.260 (linked TCEs 0.616 vs 0.219).
   * Remedy (mildest): add a note to `splits_comment` and a `Potential leak, kept on purpose:` line. They should say
     that cross-star twins cross the split at the deployed rate, that the vetting uses them, and that part of their
     labels are the ephemeris-match rule (KSCI-19091 s.6). Link it to issue 1 (rule-made labels): the 1,437
     EB-contaminator AFP labels are a fourth rule the notes do not list as "rules on shipped columns" (`tce_period`,
     `tce_time0bk`).
   * Curator option, not recommended: group by star + ephemeris family (8,001 groups). It tests unvetted
     contaminators, which the use case does not meet.
2. **None other.** The leaf, the group, the regime (new stars, row-level prediction, `all_rows` context) and the
   `tce_count_on_star` count over the whole run (known at delivery) all hold.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: kepler_dr24_tce_vetting**

Played as a member of the Kepler vetting team (TCERT), triaging the TCEs of a delivered pipeline run.

**Fit: approximate (agree with `fit="approximate"`).** The rows, the inputs and the three classes are the triage I do
on a delivered run, but the labels come from earlier vetting of brighter signals, some are rules on shipped columns,
and the run's strongest eclipsing-binary diagnostics are missing from the table.

**Metric: partly.** `log_loss` on the three-class posteriors is a fair choice (MET-8), and the Autovetter outputs
posteriors itself. My decision is planet candidate or not. Log loss charges confusing a false positive with a
non-transiting event as much as missing a planet, which matters less to me. I would keep `log_loss` and would not change
it to a threshold metric, since the source fixes no threshold or cost (MET-6, MET-7). If a second view were allowed, I
would read planet-candidate-vs-rest ROC AUC.

**The five questions**

1. **Inputs at the prediction point.** Every kept column is a Data Validation output of the run, so I have all of
   them when the run is delivered (USE-3, USE-6). The drops are right: the Autovetter outputs, `tce_nkoi` (the star's
   KOI count, i.e. what we had already promoted) and `tce_ioflag`. `tce_count_on_star` is a quantity I always have.
   What I would always have but the table lacks (KSCI-19091 Table 1, by Autovetter importance): #1
   `minLongerShorterPeriodSignificance`, #2 the LPP statistic, #6-#9 the longer/shorter-period comparison statistics,
   #10 `chiSquareGof` (empty in DR24), #14 the ephemeris correlation with other stars, #83 the Kepler magnitude, and
   the DV report plots I read by eye. These are mostly the EB and contamination tests, so the AFP class is harder here
   than it is for me. The weak-secondary MES (#4, #5: `tce_maxmes`, `tce_mesmad`), the bootstrap (#11) and the
   odd-even test (`tce_bin_oedp_stat`) are in the table.
2. **Target.** Close to what I act on. PC, AFP and NTP are the classes the Autovetter and TCERT use. But the label is
   a training label (USE-5): human dispositions from the Q1-Q12/Q1-Q16 KOI tables matched by ephemeris, plus rules.
   I want a probability, because the catalogue users (occurrence rates) weight candidates by reliability.
3. **Row and test data.** One row is one TCE, which is one decision. Holding out whole stars is right (USE-10): 72% of
   the unlabelled TCEs are on stars with no labelled TCE. The test folds are not what I actually face, though: the
   unlabelled events are fainter (median MES 9.6 vs 12.7; labelled-vs-unlabelled ROC AUC 0.898), and the low-MES regime
   is where vetting is hard and where Earth-analogue reliability is decided. The score is for bright signals.
4. **Would I use it?** As a triage ranking, yes. The Autovetter was used in exactly this way, beside the Robovetter
   (KSCI-19091 section 1). I would trust it more if it were scored by MES bin and I could see the low-MES score
   separately. I would distrust a model that reaches its score through the label rules (below).
5. **Metric.** See above: partly. `log_loss` is acceptable and consistent with MET-8. The source's per-class error
   rates are out-of-bag threshold numbers with no cost chosen (Table 4), so MET-6 rules them out.

**Gaps, ranked by how much they change the task**

1. **A fourth label rule on a shipped column, not in the notes.** I checked the data. All 210 labelled TCEs with
   `tce_period` in (459, 460] days are non-transiting (210/210; KSCI-19091 section 6: "265 TCEs with a spurious
   459-day period" set to NTP). None of the other three classes occurs there. The rule-region count in the notes
   (2,970 TCEs, 19%) and the builder's issue 1 cover radius, bootstrap and MES ratios only. Unlike those, this region
   is trivially easy for a model, not harder. As a vetter I apply the same rule, since it is a known artefact, so
   keeping it is defensible. But the curation comment should name it and the count should include it (SEL-5, LEAK-4).
2. **Labels from older, brighter vetting (selection).** This is the builder's issue 2. I support the `Selection Bias`
   marker. The fit stays approximate because my real setting, the faint unlabelled TCEs, does not share the selection
   (USE-8).
3. **Missing EB and contamination diagnostics (inputs, P3).** `fit_reason` says "two of the Autovetter's strongest
   statistics are not in the table". By Table 1 it is more than two: #1, #2, #6-#10 and #14 are absent. The wording
   should say "most of the Autovetter's eclipsing-binary statistics (its ranks 1, 2, 6-10, 14)".
4. **Cross-star contamination (ephemeris matches).** I counted labelled TCEs whose period (within 0.01%) and epoch
   (within 2 h) match a TCE on another star: 3,063 of them. They are 75% AFP, 23% NTP and 2.6% PC (80), against 27.8%
   PC among the rest. 1,515 of those matches lie within 2 arcmin of each other. In the source, 1,437 AFP labels come
   from exactly this matching to known EB contaminators. Ephemeris matching across the run is a standard vetting step
   and is known at delivery (`context="all_rows"`), so it is not a leak in the domain sense. But the star grouping
   puts a contaminating EB and its victims in different folds. This is a question for the split auditor and the task
   gamer, not a finding from me: does a cross-row match feature give a participant a gain the honest model lacks?
5. **One run, no later run tested.** This is already noted in `time_basis`. In practice the model is retrained per
   run (DR24 to DR25), so this matters less than gaps 1-4.

**What an expert would change**

* Name the 459-day rule in the label-rules bullet and add its 210 TCEs to the rule-region count (gap 1). Decide it
  together with the builder's issue 1. I would keep `tce_period` (option A), since the period is basic to vetting.
* Correct `fit_reason`'s "two of the Autovetter's strongest statistics" (gap 3).
* Apply the `Selection Bias` marker (builder's issue 2, option B).
* Optional, for the curator: an engineered `max ephemeris match to another star` feature would restore the
  Autovetter's #14. It is computable from the run. I do not recommend adding it under minimal preprocessing, but the
  split and task-gamer reports should say whether the raw columns let a participant do it.
* Keep the three classes and `log_loss`. I would not collapse them to PC-vs-rest: AFP vs NTP separates follow-up
  (EB catalogue) from discard.

**Sources**

* KSCI-19091-001 (Catanzarite 2015): sections 1, 5 (Table 1 importances), 6 (label rules incl. the 459-day and
  contaminator rules), 8 (Tables 2-4).
* NASA Exoplanet Archive TCE column definitions (`API_tce_columns`): `tce_maxmes`, `tce_mesmad` = weak-secondary
  statistics; `tce_ioflag`.
* McCauliff et al. 2015 (arXiv 1408.1496); the builder's report and its rule-region experiment.
* My checks on the clean-room frame (15,737 rows, pandas only): the 459-day period counts and the cross-star ephemeris
  matches above.

</details>

<details><summary>Blind review</summary>

**Blind review: kepler_dr24_tce_vetting**

Worked only from the clean room (data.parquet, task.md) and the public web (NASA Exoplanet Archive TCE column docs). No other files opened.

**Verdict**

Include with changes: a real, widely used vetting task with strong but non-trivial signal, but the `kepid` grouping lets ephemeris-matched contamination clusters (the same signal on many stars) cross train and test. Group by those clusters as well.

**What the task is**

Kepler Q1-Q17 DR24 Threshold Crossing Events (TCEs) with the Autovetter training label (`av_training_set`: PC / AFP / NTP; UNK and NULL rows dropped). The counts match the published training set: 15,737 = 3,600 PC + 9,596 AFP + 2,541 NTP (McCauliff et al. 2015, ApJ 806, 6). Use case: triage pipeline detections, meaning automatic vetting of TCEs from the DV diagnostics before human (TCERT) review or follow-up. This is a real use; Autovetter, Robovetter and the CNN work of Shallue & Vanderburg (2018) all built on this label. The features are pipeline (TPS/DV) outputs, all available when a TCE is vetted. The Autovetter's own outputs (`av_pred_class`, `av_pp_*`) are correctly absent.

**Baselines (LightGBM, 200 trees, GroupKFold(3) by kepid)**

| features | accuracy | AUC (OvR) | log loss |
|---|---|---|---|
| majority class | 0.610 | - | - |
| tce_count_on_star + tce_plnt_num | 0.633 | 0.677 | 0.851 |
| period, depth, duration, MES, n_transits | 0.790 | 0.895 | 0.505 |
| all 95 features | 0.919 | 0.977 | 0.226 |
| all + kepid | 0.918 | 0.976 | 0.226 |

So there is real signal, the task is not trivial, and it is not saturated (about 8% error). No single feature dominates. The top features by gain are tce_mesmad, tce_chisq2, boot_fap, tce_dikco_msky and tce_count_on_star.

**Concerns, ranked**

**1. Ephemeris-matched copies across stars leak through the kepid grouping (serious; fix the split)**

- I matched TCEs on *different* stars with period within 0.01% and epoch within 0.05 d. 2,584 rows (16%) have such a match: 1,913 AFP, 57 PC, the rest NTP. They form 796 clusters; the largest have 252, 196, 44, 42 and 39 rows. Pair separations have a median of 1,400" and a 90th percentile of about 6 deg. These are signals from bright eclipsing binaries leaking into neighbours (direct PRF wings, CCD crosstalk, column anomalies) and shared systematics.
- Matched pairs carry the same label 99.3% of the time (25,991 pairs).
- A model given only period, time0bk, ra and dec reaches 0.865 accuracy on matched rows under the kepid split, but 0.701 when the clusters are grouped together (unmatched rows stay at 0.67).
- With all features, accuracy on matched rows falls from 0.937 to 0.843 when clusters are grouped, and overall accuracy from 0.919 to 0.902. The benchmark therefore rewards memorising "this ephemeris was a false positive elsewhere in train". At deployment, a new run's TCEs arrive unlabelled together, so the contaminating parent's label is not known.
- Change: merge the kepid groups with the ephemeris-match clusters (connected components; this gives 8,244 groups instead of 9,865). An alternative is to drop the cluster copies other than one per cluster, but grouping keeps the rows.

**2. Label is a human/heuristic disposition, partly built from the same diagnostics (accept, document)**

- The archive says: "PC labels come entirely from TCERT dispositions"; AFP and NTP are "TCERT dispositions combined with other diagnostics" (details in KSCI-19091). PC means "planet candidate", not a confirmed planet.
- TCERT used centroid offsets, odd/even depth and secondary-eclipse tests, which correspond to the feature columns (tce_dikco_*, tce_bin_oedp_stat, etc.). So the target is "reproduce the vetting", which is exactly the use case. The record should say that the target is a vetting label, not astrophysical truth, and that it contains some label noise.
- DR24 is superseded by DR25 (with Robovetter and simulated TCE sets). DR25 has no equivalent three-class training label, so DR24 is a reasonable choice.

**3. Preparation details (minor)**

- `tce_quarters` is a 17-character 0/1 string stored as a category with 201 levels. Better: the number of quarters observed, or 17 binary flags, or both.
- The `*_prov` columns (63/63/61/10 levels) are fine as categories.
- `kepid` is in the table as an int64. Make sure it is used only as the group key, not as a feature. Here it adds nothing (0.918 vs 0.919), but it is an identifier.
- `tce_count_on_star` (number of TCEs on the star, up to 8) sometimes exceeds the number of labelled rows per star, by up to 4. So it counts all DR24 TCEs, including UNK/unlabelled ones, which matches the archive's `tce_nkoi`. That is pipeline output, so it is fine.
- Missing values: about 5-8% in the centroid / fit-error columns. These are real "not computed" cases and should stay as NaN.
- There are no duplicate feature rows. Values look plausible (some extreme tce_prad, e.g. 855 R_earth, which is typical of EB false positives).

**4. Within-star dependence (handled)**

4,360 stars have more than one TCE, and only 396 have mixed labels. The labels are strongly star-correlated, so grouping by kepid is necessary and correctly done.

**What I could not check**

- I did not read KSCI-19091 (the training-set construction) or the full McCauliff paper, so I could not confirm which KOI activity table or vintage the labels come from, or whether any NTP labels were set automatically from a single feature (e.g. a MES or chi-square cut). That would make that feature circular. Neither baseline showed a single dominant feature.
- I did not verify the parent-star identity of the large ephemeris clusters (e.g. by matching against the Kepler EB catalogue). The 252- and 196-row clusters may be systematics (NTP) rather than EB contamination.
- I could not confirm that the column set equals the archive table minus the Autovetter outputs (no download done).
- No sample weight is declared, so there was nothing to check there.

</details>

<details><summary>Task gamer</summary>

**Task gamer: kepler_dr24_tce_vetting**

**Verdict.** There is only one real exploit, and it is moderate. The set of labelled rows on each star tells you how many sibling TCEs were left unlabelled (UNK), and that gains 0.022 log loss over the untuned baseline. The gain falls to zero once a model uses the sibling-period context that a deployed model would legitimately have. The bigger finding goes the other way: the plain feature table leaves out the most predictive deployable signal, a sibling TCE at the same period on the same star. Adding it halves the log loss, from 0.228 to 0.100.

Setup: untuned LightGBM (default parameters, random_state 0), the shipped 9 grouped splits, scored with `score.py`. Log loss, lower is better.

- Noise floor on the baseline: adding a random column moves the mean from 0.2281 to between 0.2280 and 0.2292 (±0.001).
- Noise floor on the strong honest model: between 0.1000 and 0.1005 (±0.0005).

**Exploits ranked by gain**

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Absent siblings: `tce_count_on_star` minus the labelled rows of the same `kepid` in the kit | 0.2281 (baseline) / 0.1000 (strong) | 0.2060 / 0.1001 | baseline: 0.022 (0.018 to 0.028); strong: 0.000 (-0.003 to +0.003) | No. Which siblings stay unlabelled is a fact about how the training set was built. | Not needed if the task ships sibling context (see flaw A). Otherwise drop `tce_count_on_star`, or recompute it over labelled rows only. |
| 2 | Ephemeris match to TCEs on other stars (a period within 0.1% and an epoch within 0.1 d), from features only; optionally the train labels of the matched TCEs | 0.2281 | 0.2218 (0.2210 with matched labels) | 0.006 (0.002 to 0.011); +0.001 more with labels | Mostly yes. Every DR24 TCE is released together, and the original autovetter used this as attribute #14. It is partly circular, though: 1,437 AFP labels were assigned by this very rule. | Ship it as a feature, or say in the docs that it is allowed. |
| 3 | Flags for the documented label rules: `boot_fap > 1e-11` gives NTP, both MES ratios < 0.5 gives NTP, `tce_prad > 25` changes PC to AFP, period ≈ 459 d gives NTP | 0.2281 / 0.1000 | 0.2245 / 0.0998 | baseline: 0.004 (0.001 to 0.006); strong: 0.0002 (noise) | Yes. The values are features, but the label is partly defined from them. | None needed; trees find these thresholds on their own. Document it. |
| 4 | Labels of the 10 nearest training stars on the sky (RA/Dec) | 0.2281 / 0.1000 | 0.2256 / 0.0993 | baseline: 0.0025 (-0.002 to 0.007); strong: 0.0007 (-0.002 to 0.004), about the noise floor | Partly. Neighbouring contamination is real, but neighbours' labels come from vetting done at the same time. | None; the gain is at the noise floor. |

**Flaws that hurt an honest model**

| # | What is wrong | Honest choice | Baseline score | Honest-choice score | Gain (per split, range) | Fix to the task |
|---|---|---|---|---|---|---|
| A | The feature table has no context from sibling TCEs on the same star. Same-period siblings mark secondary eclipses and residuals, and the source ranks this as its #1 attribute (minLongerShorterPeriodSignificance). | Add the log-period ratio to the nearest-period sibling, its distance from an integer ratio, and that sibling's MES ratio. Compute them over all DR24 TCEs or over the kit; the results are the same. | 0.2281 | 0.1046 (all sibling features), 0.1059 (nearest-period ratio alone), 0.1000 (plus cross-star ephemeris match) | 0.123 to 0.128 (0.099 to 0.136 across splits) | Ship the sibling-period features, or state clearly in task.md that features may be computed across the TCEs of a star. It is allowed (`context: all_rows`), but nothing points a participant to it. |

**Mechanisms**

**1. Absent siblings.**
- The DR24 table has 20,367 TCEs. Of these, 4,630 are UNK (no training label) and are not in the kit.
- `tce_count_on_star` matches the full-table count exactly (agreement 1.0). So the count minus the rows present per `kepid` equals the number of the star's TCEs that got no label.
- Because grouped splits hold out whole stars, a participant can compute this for test rows too.
- Planet-candidate rate: 25% when no sibling is missing, 7% when one or more are.
- It is information about how the label set was built, not about the signal. Against the baseline it gains 0.022. It adds nothing (0.1000 to 0.1001) once the honest sibling-period features are in, because unlabelled siblings are mostly the same-period residuals those features already capture.
- Mildest fix: ship the sibling features. Or recompute `tce_count_on_star` over the rows that are kept, or drop it. Dropping it costs the baseline 0.018 (0.2281 to 0.2465), so keeping it in a corrected form is better.

**2. Cross-star ephemeris match.**
- 51% of rows have a TCE on another star in the kit with a matching period and epoch: 5,915 AFP and 538 PC.
- The source document says 1,437 AFP labels and 210 NTP labels (RR Lyrae) were assigned by exactly this kind of match. So part of the gain re-derives a labelling rule.
- The data is public at release time and the original classifier used it, so I count it as mostly signal. The gain is 0.006.

**3. Label rules on features.**
- The source document (KSCI-19091, section 6) lists the rules, and the kit data matches them:
  - `boot_fap > 1e-11`: 1,169 NTP, 633 AFP, 5 PC.
  - Both MES ratios < 0.5: 61 NTP, 43 AFP, 0 PC.
  - `tce_prad > 25`: 0 PC (135 PCs were relabelled AFP by this rule).
  - Period 444 to 473 d: 233 NTP, 2 AFP, 3 PC.
- Parts of the label are therefore a lookup on the features. GBMs already learn this, and explicit flags gain ≤0.004. This is a fact about the label definition, not a leak.

**4. Sky neighbours.** The gain is within noise once the strong honest model is used.

**A. Sibling context.**
- When another TCE on the same star has a period within 1%: 7,670 AFP, 7 PC, and the rest NTP. 3,593 of the 3,600 PCs have no such sibling.
- Every TCE on a star is reported in the same pipeline run, so this is deployable signal.
- The kit-only version (0.1054) and the full-DR24 version (0.1046) score the same, so dropping UNK rows does not distort it.
- The untuned baseline is far from what the task allows. Any score comparison should expect strong participants near 0.10, not 0.23.

**Attacks that found nothing**

- **Number formats.** Every float has 4 significant figures in every class: for example, 90% of `tce_prad`, `tce_depth`, `tce_period` and `tce_max_mult_ev` values have 4 significant digits in AFP, NTP and PC alike. Differences in decimal-place counts follow magnitude only.
- **Missing values.** NA flags plus `tce_full_conv` alone score 0.886 log loss. They are informative (failed fits and missing centroid diagnostics are almost never PC: 4 of 3,600 PCs have `tce_full_conv = 0`). But they are pipeline outputs that are known at the prediction point, so this is signal.
- **Stellar provenance codes.**
  - The `SPE*` codes (spectroscopy, 10% of rows) are 82% PC. They likely reflect follow-up spectroscopy of KOI hosts from earlier catalogues, so they echo an earlier vetting of the star.
  - The value is small: dropping all four provenance columns costs 0.002 (baseline) or 0.0016 (strong model). Reducing them to their family (KIC, PHO, SPE and so on) costs 0.002.
  - A deployed DR24 model would have had this stellar table, so I flag it as minor.
- **Row order and `kepid`.** The label rate is flat across row-position deciles. Across `kepid` deciles it varies with sky position (more NTP in the 6.7M to 7.6M band), which follows from RA/Dec and is not ordered by label.
- **Transforms over all rows.** No column is standardised or min-max scaled over the whole table. `boot_fap` lies in [0, 1] only because it is a probability.
- **Copies across the split.** Grouped by star, so the same TCE never appears on both sides. Cross-star copies (contamination) are covered by attack 2.
- **Tuned model.** A more heavily tuned LightGBM (600 trees, learning rate 0.03) scored worse, 0.2436, so the default is used as the honest baseline.
- **Looking up the source.** Matching `kepid` and `tce_plnt_num` to the public DR24 table's `av_training_set` recovers every label (agreement 1.0). Any public dataset allows this, so it is not ranked as a flaw.

**Could not check**

- The Q1–Q12 TCERT visual-inspection list behind the "TCERT-inspected → NTP" rule, and the EB and RR Lyrae contaminator lists. Without them I cannot separate rule-labelled rows from TCERT-labelled rows, or test whether training only on TCERT-labelled rows would help an honest model.
- No competition forums or "magic feature" write-ups were searched beyond the source document. The arXiv paper (1408.1496) was located but not read; the archive's KSCI-19091 document was read instead.

</details>

<details><summary>Precedent check</summary>

**Precedent check: kepler_dr24_tce_vetting (2026-11-27)**

Inputs: the decision register (6,814 decisions; no flag names this dataset or SEL-5), the Cases tables of
selection.md, splits.md and split_tree.md, sibling and peer records, the definition and the builder's draft issues.
I read every precedent cited below. No file was changed.

**Summary**

| # | Decision (builder's draft) | Verdict | Closest precedents |
|---|---|---|---|
| 1 | Keep the label-rule inputs (`tce_prad`, bootstrap, MES ratios), "recorded as an exception to SEL-5" | **not reasonable under the ranking as framed**: SEL-5 is a Must, and a Must takes no exceptions. The keep itself can stand on a reading of SEL-5 that matches thyroid_discordant. The draft also overstates how many labels the rules set. | thyroid_discordant (kept, 2026-11-12, Andrej); biomechanical_orthopaedic_prediction, audiology_diagnosis (rule inputs dropped, then retired); account_debt_south_africa (inputs dropped) |
| 2 | `Selection Bias` marker for labelled TCEs that are brighter and vetted earlier | consistent | sdss_17 (`Yes`, marker, Lennart + Andrej); screened peers fermi_4fgl_dr4_source_classes, chandra_csc_xray_source_classes, desi_dr1; batch peer alerce_ztf_light_curve_classes |
| 3 | Grouped by star, `L-FILL.unit`, not the source's random OOB split | consistent, with a stated reason (USE-10; 72% of unlabelled TCEs are on new stars). One branch of the tree is open (below). | leaf examples boreal_postfire_lichen_biomass, diamonds; batch peer alerce_ztf_light_curve_classes; sdss_17 (date taken from another file of the release) |
| 4 | Keep both Kepler tasks; decide again when `kepler_koi_disposition` is added | consistent | sdss_17 issue 8 (DR17 full set deferred to its own record, 2026-11-12); PROV-7 pairs (parkinsons / telemonitoring, amex_iid / amex_non_iid) |
| 5 | Added `tce_count_on_star` in place of the mis-documented `tce_nkoi` | consistent | pricing_game_2017_french_mtpl `client_n_vehicles` (a group count added as a feature, shipped `Yes`); minimal-preprocessing line (gallstone_disease, 2026-10-21: fix what is wrong) |
| 6 | In scope (SEL-12): fit statistics of light curves, not the light-curve modality | departs from htru2 and magic_gamma_telescope, with a stated reason (measured) | htru2 (`No`, `Wrong Domain / Source Modality`, `Time-series (Classification)`), htru2_2 (`TBD -> Yes`, Lennart: "Might be a valid task ... compare against time-series approaches"), magic_gamma_telescope (`No`, `Image`) |
| 7 | `log_loss` fallback, 3 classes | consistent | sdss_17, alerce_ztf_light_curve_classes (fallback, multiclass) |
| 8 | Drop `av_*`, `tce_nkoi`, `tce_ioflag` | consistent | LEAK-10 tension row (kickstarter `staff_pick`); LEAK-27 (ecoli_proteins `aac`); the sibling `kepler_koi_disposition` screening plans the same drops |
| - | SPLIT-37 (catalogue split keys) | does not apply | SPLIT-37 itself: "A survey's data releases are not a catalogue (sdss_17)"; the record carries `Survey`, not `Expanding Science Catalogue` |

**1. Label-rule inputs kept (SEL-5): departs as framed**

* **Precedents.** All three SEL-5 Cases concern a label that a rule sets in full: account_debt_south_africa (inputs
  dropped, task kept), central_international_medical_college_..._health_risk_prediction (NEWS2, `Trivial`), and
  audiology_diagnosis (a textbook rule assigns 194 of 195 labels, retired `Trivial`, 2026-11-10, Andrej).
  biomechanical_orthopaedic_prediction is the same: one threshold defines one class (accuracy 0.974), the column is
  dropped, and the rest is retired under USE-2. The closest case that was kept is thyroid_discordant (Resolved
  2026-11-12, Andrej, A): the label is "a reading of the five tests", shallow trees reach 0.83-0.87 against 0.975 for the
  methods, so the tests stay with `fit: approximate`. It was decided under LEAK-4, not as an exception to SEL-5.
* **The facts here.** The depth-3 tree reaches 0.875 against 0.976 for all features (macro ROC AUC). Rows in the rule
  regions are harder, not easier (accuracy 0.862 against 0.931). Without the rule inputs the log loss is 0.285, against
  0.260 with them. These facts sit next to thyroid_discordant, not next to biomechanical or audiology.
* **The departure.**
  * The draft recommends keeping the inputs "as an exception to SEL-5". principles.md, "Exceptions and amendments",
    says: "A Must has no exceptions: only a higher-ranked Must overrides it, and anything else is an amendment." No
    higher Must is named. As written, this is consistency case 1, which is not a reasonable exception.
* **A fact the draft overstates.**
  * The Problem bullet says "about a fifth of the labels were not set by the vetting team but by rules". That counts
    rows inside the rule regions, not labels the rules set.
  * KSCI-19091 s.6.1 says the radius cut changed "the labels of 135 PC (planet candidate) KOIs". The other roughly
    1,058 of the 1,193 rows over 25 Earth radii were false positives or "not KOIs" by TCERT anyway.
  * The MES rule found 171 TCEs. 104 fall in the shipped region, and only 61 of those are NTP.
  * The bootstrap rule used the 9.3 bootstrap, "not this column", so its share cannot be read from the shipped data.
  * Counted on shipped columns, the reproducible rule-set labels are at most about 200 of 15,737 (about 1.3%), plus an
    unknown bootstrap share of at most 1,169.
  * The comments bullet ("together 2,970 TCEs (19%)") counts region rows and is worded correctly. The issue text and
    `fit_reason` ("some are rules on the features themselves") should say the same.

**Consistency check (AI, 2026-11-27): Keep the label-rule columns, and on what grounds?**

* **Problem:**
  * SEL-5 (Must) says to drop a rule's inputs when the rest still makes a task. Here it does (log loss 0.285), so a
    literal reading gives option B. The draft keeps the inputs and calls this an exception, which a Must does not
    allow.
  * The closest kept case, thyroid_discordant (2026-11-12, Andrej), kept a label's reading columns because no short rule
    on them matches the methods. Here the depth-3 tree reaches 0.875 against 0.976, and the rule regions score worse
    than the rest. Every SEL-5 case that dropped or retired had a rule setting the whole label or a whole class.
  * The rules set far fewer labels than "a fifth": 135 by the radius cut, at most 61 by the MES ratios on the shipped
    rows, and an unknown bootstrap share computed on a column we do not ship.

| | Option | Pro | Con |
|---|---|---|---|
| a | Read SEL-5 as reaching only a label or class that a rule sets in full. Keep the inputs, decided as thyroid_discordant under LEAK-4 (a shallow tree well below the methods). Correct the count in the issue and `fit_reason`. | Matches the one kept precedent and every SEL-5 case. No Must is bent. | The reading is ours. Nothing in SEL-5's text says "in full" yet. |
| b | Follow SEL-5 literally: drop `tce_prad`, `tce_prad_err`, the 4 bootstrap statistics and `tce_rsnrmes` (builder option B) | Literal. Matches account_debt_south_africa. | Drops the planet radius, the core physical parameter, to remove at most 135 rule-set labels. The MES inputs stay anyway. |
| c | Amend SEL-5: a rule that sets part of the labels is handled by the LEAK-4 shallow-tree test, and its inputs stay when the rows in its region are no easier than the rest | Makes (a) explicit, and future partial-rule labels get the same answer | An amendment drawn from one dataset |

**Recommendation:** a, with the counts corrected. Choose c if you expect more labels like this one, which are partly
rule-made in pipelines (vetting catalogues, survey classifications); the batch peer alerce_ztf_light_curve_classes
is labelled by cross-match, not by rule, so it is not a second case.

[^1a]: **SEL-5** (Must): a label a rule assigns from shipped columns: drop the rule's inputs first, then test what
  remains. **LEAK-4** (Must): a shallow tree on the label's defining columns shows whether the target is a rule.
  principles.md, "Exceptions and amendments": a Must has no exceptions.

**2. `Selection Bias` marker: consistent**

* sdss_17 (`Yes`, marker; checked by Lennart and Andrej) fits the clause "objects picked for measurement when the use
  case predicts for the objects that were not picked". Here the labelled TCEs are those vetted earlier, and the use
  case classifies the 4,630 not vetted. The two groups differ: a classifier tells them apart at ROC AUC 0.898 grouped,
  and the median MES is 12.7 against 9.6.
* The "No marker when" clause, "the selection is how the label comes to exist", does not fit. The use case predicts for
  the unlabelled TCEs of the same run, and those are measurably different. The same holds for granted loans and
  angiography patients, where the use case is defined on the selected group.
* The marker does not set the fit to approximate by itself (Lennart, 2026-10-27). The fit here is already approximate
  for other reasons, so nothing conflicts.
* **Batch consistency:** fermi_4fgl_dr4 and chandra_csc were screened with the marker for the same pattern (labelled
  sources brighter than the unassociated ones the task is for). alerce_ztf_light_curve_classes, added today, names
  "`Selection Bias`, as on `sdss_17`" in its screening risks. Decide kepler and alerce alike.
* Per the house rule, the marker is added only on the curator's word, so builder option B stays the curator's choice.

**3. Split: consistent, with one open branch**

* `L-FILL.unit` matches the leaf's examples (boreal_postfire_lichen_biomass, diamonds) and alerce_ztf, today's peer in
  the same leaf.
* The source scores out-of-bag on random TCEs (KSCI-19091 s.8.1), and Shallue and Vanderburg split at random. Leaving
  the source's split is supported by a fact: 72% of the unlabelled TCEs are on stars with no labelled TCE. The gap is
  small (0.978 against 0.976). The tension row "The right split against the score" (forest_fires) says the gap size is
  not the argument.
* **Open branch:** the builder answered [FILL.later] "no (one run, no TCE dated)".
  * The record's own facts say labels arrive later: `Target: Varying Delay`, and labels from the Q1-Q12 and Q1-Q16
    TCERT campaigns, matched later by ephemeris.
  * The tree's yes-branch precedent is tunisian_fraud_detection_challenge.
  * sdss_17 (2026-11-11/12) got its time key from another file of the same release: "the date of the spectrum orders
    the split but is no model input".
  * The analogue here is the KOI delivery (`koi_delivname`) of each labelled TCE, used only to order rows, never as a
    feature. This was not measured. With two campaigns it gives at most one window, under the 11-19 temporal rules (50%
    floor, 33 scored test units). The likely result is still the grouped leaf, but with the reason written down.
  * Options: (a) keep grouped and add to `time_basis` why [FILL.later] gives no usable key (two campaigns, one window);
    (b) measure the delivery split first. Recommendation: a. This is the split auditor's call, and I raise it only so
    the branch is answered against the sdss_17 precedent.

**4. One Kepler task or two (PROV-7): consistent**

* Deferring the call until the sibling is added follows sdss_17 issue 8. There the DR17 full set has its own record "to
  be considered", and the Kaggle cut ships (2026-11-12).
* PROV-7 keeps a shared source with distinct tasks: parkinsons and telemonitoring, amex_iid and amex_non_iid. Here TCE
  triage covers 3 classes on every signal, while KOI disposition is confirmed against false positive on the objects
  already promoted. These are distinct tasks.
* No departure.

**5. `tce_count_on_star`: consistent**

* pricing_game_2017_french_mtpl ships `client_n_vehicles`, a count over the group key known at the prediction point
  (CLEAN-3, CLEAN-19; Gini 0.263 with it, 0.256 without). That record is `Yes` and checked by Andrej. Here the count is
  the column's own documented meaning, rebuilt because the archive's value is wrong (it counts KOIs), and the
  minimal-preprocessing line says to fix what is wrong.
* The count runs over all 20,367 TCEs, including the unlabelled ones. It reads no label, and the grouping declares
  `context="all_rows"`. That is not the LEAK-27 pattern.
* No departure.

**6. Scope against htru2 and magic (SEL-12, SEL-13, SEL-15): departs, with a stated reason**

* **The precedents:**
  * htru2 is `No` with `Wrong Domain / Source Modality` and `Time-series (Classification)`: candidate vetting from
    summary statistics of a signal.
  * htru2_2 is still `TBD -> Yes`, and Lennart's CC leans towards keeping it if it is compared with time-series
    approaches.
  * magic_gamma_telescope is `No` with `Image`: shower geometry from a camera.
  * None of them measured a tabular model against a signal model.
* **Here, SEL-12 ("judged per dataset") gets a measurement:**
  * The source's own tool is a random forest on these attributes.
  * LightGBM reaches PC-vs-rest ROC AUC 0.996, grouped. The light-curve CNN reaches 0.988 on a random split of the same
    labels.
  * The columns mix stellar parameters (KIC, spectroscopy, asteroseismology) with fit parameters such as period, depth
    and radius, which are SEL-15 measurements.
  * This is a reasonable departure with a fact behind it.
* **Caveat for the record:** the CNN figure is on another split and a binary framing (EV-4, context only), so the claim
  should stay worded as "competitive", not "better".
* When htru2_2 is decided, kepler is its nearest astronomy peer.

**7-8. Metric and drops: consistent**

* The `log_loss` fallback for a 3-class task with no source metric follows sdss_17 and alerce_ztf (MET-8).
* The Autovetter outputs, `tce_nkoi` and `tce_ioflag` are dropped as outcome-side columns (LEAK-10, LEAK-27). This
  follows kickstarter `staff_pick`, ecoli_proteins `aac`, and the sibling's own screening plan.

**Drift and amendment checks**

* SEL-5: no drift. All curator decisions (Lennart and Andrej, 2026-10 to 2026-11-12) dropped or retired a rule that set
  a whole label or class, and kept columns when no short rule matched (thyroid_discordant). This would be the first
  SEL-5 case with a partial rule, so no third-exception amendment is due. Option c of item 1 would be a deliberate
  amendment, not a catch-up.
* `Selection Bias`: no drift. The same astronomy pattern carries the marker on sdss_17 and every screened peer.

</details>

<details><summary>Advocate</summary>

**Advocate: kepler_dr24_tce_vetting (opening brief, 2026-11-27)**

**Position: ship, after notes and four small definition fixes.** No evidence agent found a validity failure that
cannot be fixed inside the definition. The split, the target, the metric and the leak drops all hold. What the panel
found are wrong counts in the notes, two features to correct, and placeholders left as values. Each has a mild remedy
that keeps the dataset.

**1. A real triage task with real, non-trivial signal, in scope (P2, P3, P6)**

* **Claim:** this is the source's own task: the Autovetter is a random forest on these pipeline attributes
  (KSCI-19091 s.4-5). It scores the source's own labels, so it is not a convenience label.
* **Evidence:**
  * Task probes: LightGBM log loss 0.243 against 0.934 for the dummy; random forest 0.294, linear 0.436, best single
    feature 0.705. Depth-3 tree macro ROC AUC 0.875 against 0.976 for all features, so no short rule carries the task.
  * The blind reviewer, with no notes, recognised the task and its counts and would benchmark it ("real, widely used
    vetting task with strong but non-trivial signal"; about 8% error left).
  * The domain practitioner would use the model as a triage ranking and agrees with `fit="approximate"`.
  * The task gamer's strong honest model reaches 0.100 against 0.228 for the untuned baseline, so there is wide
    headroom between methods.
* **Rules:** USE-1, USE-8 (Must; fit approximate, stated); TP-2, TP-4 (Must; not trivial). SEL-12 (Must): the
  departure from htru2 and magic rests on a measurement. The rows are fit statistics plus stellar parameters, and
  LightGBM's grouped PC-vs-rest ROC AUC (0.996) is at least as good as the light-curve CNN (0.988, other split; context
  only, EV-4). Keep the record's wording at "competitive" (precedent checker).

**2. The leaks that matter are already out; nothing a participant can exploit is large (P4, LEAK-10)**

* **Evidence:**
  * The Autovetter outputs (`av_pred_class` alone ROC AUC 0.980), `tce_nkoi` (a KOI count, ROC AUC 0.885 alone) and
    `tce_ioflag` are dropped.
  * The column auditor rates every kept column as a Data Validation output known when the run is delivered.
  * The task gamer's largest exploit gains 0.022 log loss over the baseline and 0.000 over the strong honest model. Its
    other attacks gain at most 0.006 (ephemeris match) or sit at the noise floor. No class-dependent recording: the
    number formats follow magnitude, 0.9729 against 0.9726. No copies.
* **What I concede, with the mildest fix:**
  * **`tce_count_on_star` counts the unlabelled siblings too.** In the kit, the count minus the star's labelled rows
    gives the number of unlabelled TCEs, which says how the training set was built (gamer exploit 1, 0.022). Fix:
    count over the shipped (labelled) rows. Participants can compute that count themselves under
    `context="all_rows"`, so it reveals nothing about how the training set was built. The documented meaning stays
    close, and the feature is still the Autovetter's attribute 3. The precedent (pricing_game `client_n_vehicles`)
    still applies.
  * **Stellar provenance codes (SPE, AST, TRA) echo earlier follow-up** (82% PC for SPE). The size is 0.002 log loss.
    Fix (column auditor's option A): drop the four codes. They are not Autovetter attributes. Add a
    `Potential leak, kept on purpose:` note that the stellar values and errors still show the follow-up (they recover
    SPE at ROC AUC 0.999). Dropping the stellar parameters themselves would remove inputs the Autovetter used
    (#41, #54) and that any vetter has. The LEAK-30 tension row allows a weak kept leak with a note.

**3. The star split is the one the use case asks for; the ephemeris twins are natural, not a leak (P4)**

* **Evidence (split auditor):**
  * The leaf `L-FILL.unit` follows from the tree: 72% of the unlabelled TCEs sit on stars with no labelled TCE
    (USE-10). The 9 splits share 0 stars.
  * [FILL.later] is answered: one delivery, no TCE dated. DR25 re-processes the same quarters, so it adds no later
    moment. This closes the precedent checker's open branch.
* **The blind reviewer's main concern:** it asks to merge stars into ephemeris families, which costs 0.919 to 0.902
  accuracy. That would test a case the use case does not have.
  * 14.3% of the unlabelled TCEs the Autovetter classifies have a labelled twin on another star. Under the shipped
    split, 16.2% of test TCEs do.
  * Vetters match ephemerides across the whole run (Autovetter attribute #14), so the twin is held at the prediction
    point.
  * By LEAK-42/LEAK-43 the link is real and carries the label, but it occurs at the deployed rate. The verdict is
    therefore 1, natural: the split stays, and the notes give the share.
* **Remedy:** a `splits_comment` sentence and a `Potential leak, kept on purpose:` line with the 16.2% / 14.3% shares
  and the family-holdout score (0.340 against 0.260).
* **Rules:** USE-10 (Must), SPLIT-32, LEAK-42 (Must, verdict 1), LEAK-43 (Should). The forest_fires tension row
  supports keeping the split: the split follows the application, not the gap.

**4. Keep the label-rule inputs, under LEAK-4 and the thyroid_discordant reading, not as an exception (P2/P4)**

* **What I concede:**
  * "An exception to SEL-5" is the wrong framing: a Must has no exceptions (precedent checker).
  * The counts are wrong. The MES rule covers 171 rows, not 104 (91 NTP, 80 AFP), and it also fired on failed fits. The
    union is 3,013, not 2,970.
  * A fourth rule on a shipped column is missing from the notes: the 459-day period (215 of 215 labelled TCEs at
    455-465 d are NTP).
  * The ephemeris-match EB rule (1,437 AFP) reads `tce_period` and `tce_time0bk` across stars.
  * The radius region is the easiest part of the data (log loss 0.085), not harder. All of this gets corrected in the
    note and the issue.
* **Why the inputs stay:**
  * SEL-5's text and all its Cases (account_debt, NEWS2, audiology, biomechanical) concern a label or a whole class
    that a rule sets. Here the rules edited subsets of a human (TCERT) label. The radius cut relabelled 135 of the 3,600
    candidates; most of the 1,193 rows over 25 Earth radii were false positives anyway.
  * LEAK-4's own test says no rule carries the target: depth-3 tree 0.875 against 0.976. The bootstrap and MES regions
    are harder than the rest (0.321 against 0.249).
  * This matches thyroid_discordant (kept 2026-11-12, Andrej, under LEAK-4), the closest precedent.
  * The rule inputs are the planet radius and the transit significance, the first things a vetter reads. The 25 Earth
    radius cut and the 459-day artefact are physical facts the vetter applies too. Dropping them (option B) costs 0.260
    to 0.285, loses the core physical parameter, and still leaves the MES and period inputs in.
* **Remedy:** the precedent checker's option a: keep the inputs, correct the counts, name all four rules plus the
  ephemeris rule. If the curator wants this written into SEL-5, take option c (an amendment), not an exception.

**5. `log_loss` fallback is right and verified (P6, MET-6 to MET-8)**

* **Evidence:** the sources report a confusion matrix and per-class out-of-bag error rates without a chosen threshold
  or cost. The claim auditor confirmed this (KSCI s.8 tables 2-4; McCauliff's 5.85% is a headline rate, MET-5). The
  metric computes on all 9 folds, with the smallest class 806 per test fold (the auditor's check).
* **Support:** the domain practitioner keeps `log_loss`, since catalogue users weight candidates by reliability. The
  precedents are consistent (sdss_17, alerce_ztf). MET-8 (Should) prefers probabilities. Correct "819" to "806" in the
  notes.

**6. The selection gap is a marker and a written fit, not a reason to hold the dataset (P3, USE-8)**

* **Evidence:** the labelled TCEs are brighter (median MES 12.7 against 9.6; labelled vs unlabelled ROC AUC 0.898).
  `fit="approximate"`, the time basis and the notes already say that the test folds stand for the labelled population.
* **Remedy:** builder option B, the `Selection Bias` marker. sdss_17 (`Yes` with the marker) is the precedent, and the
  same pattern applies to the batch peer alerce_ztf. The marker is a concern flag; per selection.md the verdict "is
  usually still `Yes`". It is added only on the curator's word.

**7. The remaining findings are P7 cleaning and wording, cheap and safe to fix now**

The tension "a real task against imperfect cleaning" says: fix what is cheap, note the rest. CLEAN-10 is the rule for
proxy missing values; the definition cites CLEAN-7 by mistake, so correct that citation too.

* **Solar defaults:** set the four stellar errors to missing where all are 0 (176 rows, 162 `Solar`).
* **Weak-secondary test not computed:** set `tce_minmes`, `tce_maxmes`, `tce_rminmes` and `tce_rmesmad` to missing
  where `tce_mesmad` == -1 (95 rows; `tce_rmesmad` is negative for 88 and nowhere else).
* **Failed fits:** add `tce_bin_oedp_stat` and the zero `tce_num_transits` to the failed-fit block (300 of 783 rows).
* **Wording:**
  * `tce_rsnrmes` is "negative", not "-1".
  * `fit_reason`: "most of the Autovetter's eclipsing-binary statistics (ranks 1, 2, 6-10, 14)", not "two".
  * Licence: "no licence stated; acknowledgement and archive citation requested".
* **Optional:** the gamer's sibling-period features are allowed under `context="all_rows"` and need no change to the
  task. A `task_summary.known` line saying the star's other TCEs are visible would point participants to them without
  any feature engineering on our side.

None of these touches the target, the split or the metric (claim auditor: "Nothing refuted touches the target, the
split or the metric").

</details>

<details><summary>Critic</summary>

**Critic: kepler_dr24_tce_vetting (opening brief, 2026-11-27)**

**Position: ship after changes, not as defined.** The task is real (TCE triage, the source's own random forest on
these attributes) and I do not argue for exclusion. But the definition rests its central keep decision on a reasoning
the rules forbid, lists only half of the label rules it ships, and carries two outcome-side signals (an
unvetted-sibling count and the stellar provenance codes). Points in rank order, Must before Should.

**1. The rule-made labels: kept "as an exception to SEL-5", which a Must does not allow, and the rule list is half complete (P3/P4; SEL-5 Must, LEAK-4 Must)**

* **Problem.** The builder's issue 1 keeps the rule inputs "recorded as an exception to SEL-5". principles.md,
  "Exceptions and amendments": "A Must has no exceptions: only a higher-ranked Must overrides it, and anything else is
  an amendment." No higher Must is named (precedent checker, item 1).
* **The rule list is incomplete and its counts are wrong.** The note names three rules ("three of the label rules
  read columns we ship"). The source applies at least five on shipped columns:

  | Rule (KSCI-19091 s.6) | Shipped columns | Labelled rows in region | Evidence |
  |---|---|---|---|
  | radius > 25 R_E: PC to AFP | `tce_prad` | 1,193 (0 PC) | builder |
  | bootstrap FAP > 1e-11: NTP | `boot_fap` (related column) | 1,807 | builder |
  | both MES ratios < 0.5: NTP | `tce_robstat`, `tce_model_snr`, `tce_max_mult_ev` | **171** (91 NTP, 80 AFP), not 104 | claim auditor finding 1: the builder counted after -1 became NaN |
  | spurious ~459-day period: NTP | `tce_period` | 215 in 455-465 d, **all NTP**; 210/210 in (459, 460] | column auditor 2, domain practitioner 1 |
  | ephemeris match to an EB or RR Lyrae contaminator: AFP (1,437), NTP (210) | `tce_period`, `tce_time0bk` | 3,063 labelled TCEs with a cross-star twin, pair label agreement 99.1% | split auditor; task gamer attack 2 |

* **"The rules decide no class alone; rule regions are harder" is refuted.** The radius region scores log loss 0.085
  (accuracy 0.978) against 0.263 overall; the 459-day region is pure NTP (claim auditor finding 2; domain practitioner
  1). Only the bootstrap and MES regions are harder. The note, `fit_reason` and issue 1's "Effect" line say the
  opposite.
* **Effect on the task.** Part of the score rewards re-deriving the Autovetter's labelling rules, and the curator is
  asked to decide on numbers that understate this.
* **Why option B (drop the inputs) does not fix it either.** SEL-5's first branch drops the rule's inputs. Here they
  include `tce_period` and `tce_time0bk`; nobody would ship a transit-vetting task without the period. That is the
  fact that shows SEL-5's literal text does not fit a partly rule-made label, so the honest path is an amendment, not
  an exception.
* **Remedy (mildest that works).**
  1. Rewrite the note, `fit_reason` and issue 1 with all five rules and the corrected counts (MES 171; union with the
     459-day and contaminator rules recomputed on raw values), and the true per-region difficulty (radius 0.085,
     459-day pure NTP, bootstrap/MES harder).
  2. Drop "exception to SEL-5". Put to the curator the precedent checker's option (a) (decided under LEAK-4 like
     thyroid_discordant: depth-3 tree 0.875 against 0.976) or (c) (amend SEL-5 for partial rules), with the corrected
     facts. Not exclusion.

**2. `tce_count_on_star` is counted over rows we do not ship, and with the shipped rows it rebuilds the dropped KOI count (P4; LEAK-10 Must, LEAK-29 Must)**

* **Problem.** The count runs over all 20,367 TCEs before the 4,630 UNK rows are removed (`_clean`, line 323). Since
  stars are held out whole, a participant computes count minus the star's labelled rows = the number of the star's
  TCEs that were never vetted (task gamer exploit 1, agreement 1.0).
* **Why that is outcome-side.** Which TCEs got a label is the earlier vetting's outcome: PC rate 25% when no sibling is
  missing, 7% when one is. This is the same information for which `tce_nkoi` was dropped under LEAK-10 (KOI count,
  AUC 0.885).
* **Size.** 0.022 log loss over the untuned baseline (0.2281 to 0.2060, every split 0.018-0.028; noise floor ±0.001).
  The builder's own 0.274 to 0.260 gain for the column is therefore partly this artefact. The gain vanishes only when
  the participant adds sibling-period features (0.1000 to 0.1001), which the shipped table does not give.
* **Remedy.** Count over the shipped (labelled) rows of the star, or keep the full-run count with a measured
  `Potential leak, kept on purpose:` note. Re-measure either way. Dropping is not needed.

**3. Stellar provenance codes mark stars that earlier vetting promoted (P4; LEAK-10 Must, small)**

* **Evidence (column auditor 1, task gamer).** `SPE*` provenance (follow-up spectroscopy) is 82% PC (1,303 of 1,585)
  against 23% base; 87% of SPE TCEs sit on a star with a KOI, against 48% overall; SPE is 10.8% of labelled rows but
  2.5% of the UNK rows the use case classifies. The spectroscopy was ordered because of the disposition the label is
  read from.
* **Size.** Small: dropping the four codes costs 0.002 log loss; the stellar errors still recover SPE at AUC 0.999.
* **Remedy.** Drop the four `_prov` codes (not Autovetter attributes) and add a `Potential leak, kept on purpose:` line
  for the stellar values/errors with the 0.002 measured. Same reasoning as `tce_nkoi`; consistency matters more than
  the size here.

**4. Cross-star ephemeris twins cross the split and the notes are silent (P4; LEAK-42 Must, LEAK-43 Should)**

* **Evidence.** 3,063 labelled TCEs have a labelled twin on another star; pair agreement 99.1% against 55.7% expected;
  16.2% of test TCEs have a twin in training; family holdout raises log loss 0.260 to 0.340 (linked rows 0.219 to
  0.616) (split auditor). The blind reviewer found the same independently and wanted the split changed.
* **I accept the split auditor's verdict "natural"**: 14.3% of UNK TCEs have a labelled twin in deployment, so the
  split exposes it at about the deployed rate. But LEAK-42 requires the verdict "stated in the notes with the
  evidence", and neither `splits_comment` nor the notes mention it.
* **Remedy.** A `splits_comment` sentence and a `Potential leak, kept on purpose:` line with the numbers above, linked to
  point 1 (the contaminator rule makes part of these labels).

**5. The test folds stand for bright signals, and `fit_reason` understates the missing inputs (P3; USE-8 Must, Selection Bias marker)**

* **Evidence.** Labelled vs UNK separable at ROC AUC 0.898 grouped; median MES 12.7 vs 9.6; 78% of UNK called NTP by the
  Autovetter (builder, claim auditor). The `fit_reason` says "two of the Autovetter's strongest statistics are not in
  the table"; by KSCI-19091 Table 1 the absent ones are ranks 1, 2, 6-10 and 14, most of the EB/contamination tests
  (domain practitioner gap 3).
* **Remedy.** Builder option B (the `Selection Bias` marker, as sdss_17; precedent checker item 2; the curator's word).
  Correct `fit_reason` to name the absent attributes.

**6. Placeholders left as values (P7; CLEAN-10 Should)**

* **Evidence (column auditor 3, claim auditor 3).** 95 TCEs (all AFP) with the weak-secondary test not computed:
  `tce_minmes`/`tce_maxmes`/`tce_rminmes` = 0 and `tce_rmesmad` = MES/-1, negative for 88 rows and nowhere else.
  `tce_bin_oedp_stat` = 0 for all 783 failed fits; `tce_num_transits` = 0 for 300 failed fits and nowhere else. 176
  rows with all four stellar errors exactly 0 (162 `Solar` defaults: 5780 K, 4.44, 0.0, 1.0 R_sun), 81% AFP.
* The notes claim "the pipeline's placeholders ... turned into missing values" and the checklist marks P7 pass; both
  overstate.
* **Remedy.** Extend the existing sentinel blocks: these columns to NaN where `tce_mesmad` == -1 / `tce_minmes` == 0,
  where `tce_model_snr` == -1, and the four stellar errors where all are 0. A quality fix, not a reason to exclude.

**7. Claims that do not hold (process; EV-4, writing)**

* Licence "Public domain": no licence page says so; the archive states none and asks for the acknowledgement plus the
  Christiansen et al. 2025 citation (claim auditor, claim 30). Write that instead.
* `tce_rsnrmes` is never -1 on failed fits (-0.139 to -5.7e-10); the note says -1 (claim auditor 4).
* Smallest class per test fold is 806, not 819.
* The README's baseline (0.243) reads as the task's level, but an honest participant using the declared `all_rows`
  context reaches 0.100 with sibling-period features (task gamer flaw A: 0.228 to 0.100 on every split). Say in the
  notes that features over a star's TCEs are allowed, so scores are read against the right level. (A note, not a
  feature added by us: minimal preprocessing.)
* **Remedy.** Correct each line. None changes the verdict alone.

**What I do not contest**

The grouped star split and leaf `L-FILL.unit`; the drops of `av_*`, `tce_nkoi`, `tce_ioflag`; `log_loss` as the
fallback; scope (SEL-12, measured against the CNN); keeping both Kepler tasks for now (PROV-7).

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate rebuttal: kepler_dr24_tce_vetting (2026-11-27)**

The critic and I reach the same verdict: ship after changes. We agree on the split, the metric, the scope, the drops
already made and every remedy except one. What remains in dispute is how to describe the size of the label-rule problem
(point 1), and that changes no option.

**Point 1, rule-made labels: concede the framing and the counts; dispute "five rules on shipped columns" and the effect line**

* **Conceded:**
  * Drop "exception to SEL-5". A Must has no exceptions.
  * Correct the MES count (171: 91 NTP, 80 AFP).
  * Name the 459-day rule.
  * State per region how hard each is: the radius region is easy (0.085), the 459-day region is all NTP, and the
    bootstrap and MES regions are harder.
  * Put options (a) and (c) to the curator. Not exclusion.
* **Disputed: two of the critic's five rules cannot be rebuilt from the shipped columns.**
  * The contaminator rule matched TCEs to external lists of known EB and RR Lyrae contaminators (KSCI-19091 s.6). Its
    3,063 cross-star twins come from the split auditor's own match criterion, not from the rule's. The rule's footprint
    in the data is the twin link, and the critic's point 4 already covers that, with the verdict "natural" that the
    critic accepts.
  * The bootstrap rule used the 9.3 pipeline's bootstrap, not `boot_fap`. 247 UNK TCEs lie above 1e-11 on the shipped
    column, so this column does not draw the rule's boundary.
  * The labels a shipped-column rule demonstrably set are the 135 radius relabels, at most 171 by the MES ratios and
    265 by the 459-day period: about 570 of 15,737 (3.6%). The other rule regions mainly locate rows: in the radius
    region, 1,058 of the 1,193 TCEs were false positives or not KOIs before the rule.
  * Fix: the rewritten note should give both numbers, the rows in rule regions and the labels the rules set. It should
    not say "at least five rules on shipped columns".
* **Disputed: "part of the score rewards re-deriving the rules".** It holds only in a small way:
  * Explicit rule flags gain 0.004 over the baseline and 0.0002 over the strong model, which is noise (task gamer,
    attack 3).
  * Dropping the rule columns costs 0.025 (0.260 to 0.285). That cost comes from losing the planet radius, the
    parameter a vetter reads first, not from losing a lookup.
  * LEAK-4's test still shows no rule carries the target: depth-3 tree 0.875 against 0.976.
* **Agreed:** option (a) under LEAK-4, matching thyroid_discordant, with (c) offered as an amendment.

**Point 2, `tce_count_on_star`: concede**

* The fix is the one I proposed: count over the shipped rows of the star, then measure again (LEAK-10).
* One qualification: the count of unlabelled siblings is not the dropped KOI count. The labelled rows include 1,790
  rule-made NTP "not KOIs", so the two counts differ. This does not change the fix.

**Point 3, provenance codes: concede**

Drop the four `_prov` codes. Add a `Potential leak, kept on purpose:` line for the stellar values and errors (0.002
log loss; the errors recover SPE at ROC AUC 0.999). This matches my point 2.

**Point 4, ephemeris twins: agree**

The verdict is natural (16.2% of test TCEs against 14.3% of UNK TCEs). LEAK-42 requires the evidence in the notes,
which is the remedy we both proposed.

**Point 5, selection and `fit_reason`: concede**

Add the `Selection Bias` marker on the curator's word (sdss_17). In `fit_reason`, name the absent Autovetter attributes
(ranks 1, 2, 6-10, 14) instead of "two".

**Point 6, placeholders: concede**

These are the same three sentinel extensions as my point 7: CLEAN-10, P7, cheap and safe.

**Point 7, claims: concede**

* Correct the licence, `tce_rsnrmes`, and 806.
* Agreed on the note that features over a star's TCEs are allowed (`context="all_rows"`). Put it in
  `task_summary.known` and the notes, so the 0.243 baseline is not read as the ceiling (strong honest model 0.100).
  We add no features ourselves.

**For the mediator**

* **No fact is disputed.** The only open wording is how many labels the rules set: 3,013 rows in rule regions, plus 215
  in the 459-day region, against about 570 labels the rules demonstrably set. Both numbers belong in the note.
* **The one weighing call for the curator** is SEL-5 option (a) or (c).

</details>

<details><summary>Critic rebuttal</summary>

**Critic rebuttal: kepler_dr24_tce_vetting (2026-11-27)**

The two briefs now agree on the verdict (ship after changes) and on almost every remedy. One point stays disputed:
how the rule-input keep is grounded (advocate 4).

| Advocate point | Rebuttal | Why |
|---|---|---|
| 1. Real, in-scope task with signal | **Concede** | I did not contest it. One note: the 0.243 baseline is not the task's level. The gamer's honest model reaches 0.100, which supports the advocate's own optional `known` line (point 7). |
| 2. Leaks out; `tce_count_on_star` counted over labelled rows; provenance codes dropped with a note | **Concede** | These are the remedies I asked for in my points 2 and 3. A count over the shipped rows is something a participant can rebuild, so it no longer encodes which siblings were vetted. Re-measure its gain after the change. Rule correction: provenance is a LEAK-10 kept-on-purpose note (weak, measured at 0.002), not the LEAK-30 scaling row. |
| 3. Star split; ephemeris twins natural | **Concede** | This is my point 4. LEAK-42 verdict 1 (natural), with the 16.2% / 14.3% shares and the 0.340 vs 0.260 family-holdout score in `splits_comment` and a kept-leak line. |
| 4. Keep the rule inputs under option a (LEAK-4 / thyroid_discordant reading) | **Dispute the grounding, not the keep** | See below. |
| 5. `log_loss` fallback | **Concede** | Correct 819 to 806. |
| 6. Selection Bias marker | **Concede** | This is my point 5; the marker is the curator's call. |
| 7. P7 placeholders and wording; CLEAN-10, not CLEAN-7 | **Concede** | This is my points 6 and 7. The citation fix is right: the definition's "Proxy missing values (CLEAN-7)" should read CLEAN-10. |

**Point 4: option a does not fit the facts, so the curator should take option c**

* Option a's reading is that SEL-5 reaches only "a label or class that a rule sets in full". Two of the rules here do
  exactly that, inside their region:
  * The 459-day rule sets NTP on its whole region: 215 of 215 labelled TCEs at 455-465 d (column auditor 2), and 210
    of 210 in (459, 460] (domain practitioner 1).
  * The radius rule removes the PC class outright above 25 R_E: 0 PC among 1,193 rows. That region scores log loss
    0.085 (claim auditor 2).
* So the thyroid_discordant analogy ("no short rule on them matches") holds for the dataset as a whole: the depth-3
  tree reaches 0.875 against 0.976. It does not hold region by region. Under a literal reading, SEL-5 applies to
  these regions, and its first branch (drop the inputs) would remove `tce_period` and `tce_time0bk`. No vetting task
  survives that.
* That is a rule that does not fit a recurring pattern: partly rule-made labels in survey vetting catalogues. It is
  not a keep decided by our own reading of SEL-5. principles.md, "Exceptions and amendments": a change to how a Must
  applies is an amendment.
* **What I ask:**
  * Keep the inputs, as the advocate proposes.
  * Ground the keep in an amendment, option c: a rule that sets part of the labels is tested by LEAK-4 on the whole
    task. Its inputs stay when no shallow rule carries the target. The notes name each rule region and its score.
  * Option a, decided quietly as a reading, would leave the next partly rule-made dataset without a written rule.
* **What would settle it:** the curator's choice between a and c. The facts are agreed: five rules, MES 171, union
  recomputed with the 459-day and contaminator rules, radius 0.085, bootstrap/MES regions harder.

No new points.

</details>
