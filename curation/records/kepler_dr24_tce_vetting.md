---
unique_name: kepler_dr24_tce_vetting
name: Kepler Q1-Q17 DR24 threshold-crossing events with Autovetter training labels
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
- Selection Bias
tags:
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: GOV Website
year: '2015'
collection_period: 2009-2013
domain: physics & astronomy
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://doi.org/10.1088/0004-637X/806/1/6
- https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=q1_q17_dr24_tce
- https://exoplanetarchive.ipac.caltech.edu/docs/API_tce_columns.html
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

CC (2026-12-12, Andrej): a labelled false positive stays only if a KOI it matches is named in the Q1-Q12 or Q1-Q16 KOI table, vetted by 2014-12-18 before the labels were built (review issue 10, B: "Option B: KOI name in the Q1-Q12 or Q1-Q16 table (vetted by 2014-12-18)."); the false positives backed only by KOIs of the DR24 or DR25 vetting go.

CC (2026-12-12, Andrej): forward windows on the KOI number, binary (review issue 11, C: "Option C: Forward windows on the KOI number, binary."): planet candidate against false positive, scored by binary log loss; the non-transiting class and the rows without a KOI number dropped; three forward windows over the newest half of the KOI order, a test star's other TCEs out of training. It reopens issues 7 A and 9 A (now two classes) and the metric and split signed off earlier the same day; Andrej chose it knowing that.

**Assessment (AI, 2026-12-12):** issue 10 B, then issue 11 C applied. 10 B: 133 false positives dropped (126 on KOIs first vetted 2015-09-24, 7 on KOIs of 2018-08-16; the 12 named in an early table stay), 1,069 to 936. 11 C: the 319 non-transiting TCEs and 9 planet candidates without a KOI number dropped: 4,527 TCEs on 3,599 stars (planet candidate 3,591, false positive 936), 82 features, binary, log loss from context; `koi_number` (the lowest KOI number a TCE matches; per host star) orders the rows and is no input; 3 forward windows of 754 rows, KOI 4,022-6,250, 2,761-4,021 and 2,039-2,760, training on 83.3%, 66.7% and 50.0% (3,773, 3,019, 2,265 rows), false positives 234, 221 and 98 per window; the star filter removes no row; 2, 1 and 0 test TCEs have a cross-star twin in training; the DR25 bootstrap file is no longer read. `dataset check` 0 errors, 0 warnings (accepted: 3 windows against SPLIT-33's 9, the curator's three windows; info: `siblings_within_1pct_period` 7.1% non-zero in training, 10.9% in the newest window, the rising false-positive share). Task probe (3 of 3 windows): random forest 0.157 log loss, LightGBM 0.221, linear 0.286, best single feature 0.346 (`tce_fwm_stat`), dummy 0.572; smallest class per window 98. Leak probe: ROC AUC 0.974 with all features, depth-2/3 tree 0.918/0.918, number format 0.957, no exact copies; probe 13: the false-positive rate of the newest KOI period (5,841-6,250) 0.584, z +5.5, a rise (drift). Later-rows probe: no unit flagged; time probe: `siblings_within_1pct_period` named as a time column (an orbital period, not a time); group probe skipped (not grouped). Windows against 3 star-grouped folds x 3 seeds of the same rows: LightGBM defaults 0.169 / 0.166, untuned LightGBM 0.247 / 0.251, logistic regression 0.237 / 0.186, depth-3 tree 0.225 / 0.198 (ROC AUC 0.918), prior 0.572 / 0.510. PROV-7: `kepler_koi_disposition` scores a KOI of the cumulative table (9,564) on the KOI table's own columns against the archive's disposition, mostly the DR25 Robovetter's rule-based call or a follow-up confirmation; this task scores a TCE of the one DR24 run on its Data Validation statistics, pre-mission KIC values and sibling summaries against TCERT's human Q1-Q12 and Q1-Q16 disposition, with rule-set labels dropped; 4,512 of the 4,527 shipped TCEs match a cumulative KOI, so the objects overlap. New issue 12: counting a star's rows gains 0.0079 log loss under the windows (keyed by the KIC values; defaults 0.0110), against 0.0031 under the star split.

CC (2026-12-12, Andrej): issue 12, the star's row count is not a leak unless transductive learning is used, so it is kept (A); the note becomes a protocol line.

CC (2026-12-14, Andrej): retired with `No Good Target / Scientific Discovery` (review issue 17, B: "retire Kepler"), after asking "This is Survey data, was it ever meant to be used for a predictive task or is this scientific discovery and we just try to make it a predictive task although the data is unsuitable for it?" and whether the source task was problematic as well. The label is the vetters' decision, not an observed outcome, and most of it was made by rules; review issues 13 to 16 are moot.

**Assessment (AI, 2026-12-14):** the source task (McCauliff et al. 2015: three Autovetter classes on all 15,737 labelled TCEs) carries every problem the review found: labels two rules fixed in full (1,389), non-transiting labels three rules set and those not told apart (1,860), false positives with a cross-star twin (2,391) and false positives no KOI backs (5,109), 10,749 (68%) together, each set from inputs the task ships (radius, period, MES, the star's other TCEs); besides, the run's stellar block holds later follow-up spectroscopy (issue 4) and 198 labels (4.4%) were overturned after 2015. As the Kepler team's triage tool, reproducing the vetting was the aim; as a benchmark target, what is left after the drops is the subset our filters chose (4,527, 29%). Folder removed from the working copy, `v2_path` cleared.

## Review

**Outcome:** added. NASA's Kepler Q1-Q17 DR24 threshold-crossing events with the Autovetter's training labels (NASA
Exoplanet Archive, `q1_q17_dr24_tce`), planet candidate against false positive at the KOI stage: 4,527 events on
3,599 stars after every label a rule set or may have set was dropped (1,389 on 2026-12-01, 1,860 non-transiting on
2026-12-09; on 2026-12-12 2,391 false positives with a cross-star twin, 5,109 that no KOI backs and 133 backed only
by KOIs vetted after the labels were built) and the non-transiting class went with the split by KOI order (planet
candidate 3,591, false positive 936), 82 features with the pre-mission KIC values in place of the run's stellar
block and four sibling summaries, three forward windows on the KOI number, scored by binary log loss; marked
`Selection Bias`. Settled: 1 (D), 2 (c), 3 (B), 4 (d), 5 (C), 6 (rule-set labels dropped), 7 (C, through 11), 8
(C), 9 (B, through 11), 10 (B), 11 (C), 12 (A). Open: issues 13 to 16 (third round).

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
  follow-up of vetted stars, is replaced by the pre-mission KIC (issue 4, d); the unlabelled-sibling channel was
  closed by the row context of the star split (issue 2, c); under the windows it needs other test rows, which the protocol forbids (issue 12). LEAK-42:
  the twins across stars went with their false positives (issue 5, C); 2, 1 and 0 of the 754 test TCEs per window
  have a twin in training.
* SPLIT-22 and SPLIT-14 hold since issue 11 (C): the KOI number is a rebuilt order checked against the dated KOI
  tables (`Time: Inferred`), `L-ORDER.windows`, three forward windows training on 50.0% to 83.3%, at least 98 false
  positives per window; a test star's other TCEs leave training (USE-10).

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

**Main points:** Settled 2026-12-12: the star's row count kept as no leak, since only other test rows carry it (12, A);
the false positives backed only by KOIs vetted after the labels were built dropped (10, B); forward windows on the KOI
number, binary, scored by binary log loss (11, C), which reopened and replaced three classes (7 and 9, now two classes)
and the metric and split signed off earlier that day; the false positives with a cross-star twin dropped (5, C), the
5,109 false positives that no KOI backs dropped (8, C); 2026-12-09: row context with sibling summaries (2), the
pre-mission KIC in place of the stellar block (4), the rule-set non-transiting labels dropped (6); 2026-12-01: 1 and 3.
The verdict ship of 2026-12-12 was given on the three-class star split; the task changed after it. Third round
(2026-12-13, for Andrej): issues 13, 14, 15 and 16 (three windows or nine; whether to drop the 44 ephemeris-match false
positives, the 103 centroid-flagged false positives, the 30 false positives no early disposition backs). After the round, issue 17 (keep the dataset, or retire it because most labels are rule-made): retired
2026-12-14 (B, `No Good Target / Scientific Discovery`), 13 to 16 closed as moot.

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
     | A | Three classes, 319 non-transiting | 10,097 rows | only labels no rule set; the use case's main class stays | a small class; its examples are TCERT's "not KOIs" and not-transit-like KOIs only |
     | B | Restore the 541 that cannot be told apart | 10,638 rows, 860 non-transiting | a larger class | about one in ten of them may be bootstrap-made (the two bootstraps disagree on 101 of 616); departs from the instruction |
     | C | Two classes: planet candidate against false positive (implemented) | 9,778 rows; 0.1224 | no doubt left about the non-transiting labels | the task the use case needs most (rejecting noise) goes |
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

   **Resolved (2026-12-12, Andrej):** reopened by issue 11 C, which Andrej chose knowing it reopens this issue: the
   task is now two classes (C here), planet candidate against false positive, and the 319 non-transiting TCEs are
   dropped, since the KOI order that splits the rows keys only 21 of them; 4,527 rows.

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
     | A | Three classes | 4,988 rows | keeps the noise-rejection part of the use case, with human labels; the only Kepler task with it | the third class is a separate population of 319 rows; 72% candidates |
     | B | Two classes: planet candidate against false positive (implemented) | 4,669 rows; binary, log loss or ROC AUC (Shallue and Vanderburg's framing) | one population, the KOI vetting decision | drops the use case's main deployed class; close to `kepler_koi_disposition`; the rule edges the untuned model in log loss |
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

   **Resolved (2026-12-12, Andrej):** reopened by issue 11 C, which Andrej chose knowing it reopens this issue: two
   classes (B here), planet candidate against false positive, binary log loss, on 4,527 rows (3,591 and 936 after
   issue 10 B); the non-transiting class goes. The statement of how the task differs from `kepler_koi_disposition`
   is in the definition's notes and in `## Comments` (PROV-7).

10. **Keep a false positive only if the KOI behind it existed when the labels were set?**

   * **Problem:**
     - 133 of the 1,069 shipped false positives rest only on KOIs first vetted on 2015-09-24 (the Q1-Q17 DR24 table,
       126 rows) or 2018-08-16 (DR25, in the cumulative table only, 7 rows), after the labels were built from the
       cumulative KOI table downloaded on 2015-02-13; their label cannot have come from a KOI disposition.
     - Issue 8's mask keeps a false positive if a KOI of any of four tables matches it by ephemeris, the cumulative
       table among them, which is still updated, so a later download can change the rows.
   * **Reopens:** Issue 8, settled by Andrej on 2026-12-12 as option C.
   * **Background:**
     - KSCI-19091 section 6.1: the planet-candidate and false-positive labels come from the cumulative KOI table
       "downloaded on 13 Feb 2015 ... after the Q1-Q12 and Q1-Q16 tables were closed"; the DR24 KOIs were
       dispositioned later.
     - 145 shipped false positives match no Q1-Q12 or Q1-Q16 KOI by ephemeris (0.1% in period, 6 hours in epoch);
       the archive's vetting dates (`koi_vet_date`) split them (Experiments): the 2015-09-24 group holds 121 KOIs
       numbered above 6,251, new in DR24, and 5 new planet numbers on older hosts (K03152.01, K03230.02, K04211.02,
       K04562.02, K04598.02); the 2018-08-16 group are DR25 KOIs; the 12 of 2014-12 have a KOI name in an early
       table whose ephemeris there missed the tolerance.
     - The 145 look like the 5,109 that issue 8 dropped: more often next to another TCE of the star at the same
       period, shorter and weaker (Experiments).
     - 5 planet candidates and 10 non-transiting rows are also backed by a later table only; issue 8's mask does not
       act on those classes.
   * **Effect on the task:** 12.4% of the false-positive class carries the label route issue 8 removed, and the
     shipped rows depend on the date the cumulative table is downloaded. Under B the false-positive class is 936
     rows, about 310 per test fold.
   * **Experiments:**

     | Measure | Recorded (issues 8 and 9) | Second round | Source of the second-round number |
     |---|---|---|---|
     | False positives kept, by what backs them | 1,069; "every false positive is a KOI" of the vetting | 924 by a Q1-Q12 or Q1-Q16 ephemeris, 12 by an early KOI name, 133 by a later KOI only | mediator (the archive's KOI tables with `koi_vet_date`) |
     | False positives matched only by a DR24 or cumulative KOI | not split | 145 (128 with a KOI number above 6,251) | devil's advocate, claim auditor |
     | Earliest vetting date of the backing KOI, those 145 | not checked | 126 rows 2015-09-24, 7 rows 2018-08-16, 12 rows 2014-12 | mediator |
     | False positives with a TCE of the star within 1% in period | 463, "all backed by a KOI disposition" | about 337 backed by an early table, 126 only by a later one | claim auditor |
     | Share with such a sibling | not measured | 87% of the 145, 37% of the 924 | claim auditor |
     | Median period, the 145 against the false positives an early KOI backs | not measured | 2.47 against 4.15 days | claim auditor |
     | Median MES, the same groups | not measured | 19.8 against 29.6 | claim auditor |

   * **Consistency:** B applies issue 8's own reason (the label comes from the early KOI dispositions) and the
     curator's instruction of issue 6 against labels set by deterministic rules, as issue 8 did; the 12
     rows whose KOI existed stay under that reason[^k10-sel5].
   * **Panel:** the claim auditor and the devil's advocate found it independently; the advocate and the critic agree
     on the fact and on the order of the remedy (date the KOIs, else back the mask by the closed tables only); the
     mediator dated them on the archive.
   * **Reflection:** evidence missing: the backing was never split by table or by date. The rule was right, its
     implementation wider than its reason; issue 9's premise ("every false positive is a KOI" of the vetting)
     inherited the gap.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Any of the four KOI tables | keeps a false positive that a KOI of any of the four tables matches: 4,988 rows (false positive 1,069) | no change | 133 labels from the route issue 8 dropped; the rows follow a live table |
     | B | KOI name in the Q1-Q12 or Q1-Q16 table (vetted by 2014-12-18) (implemented) | keeps a false positive only if its KOI name is in one of the two closed tables: 4,855 rows (false positive 936) | applies issue 8's reason exactly; no dependence on the live table | 133 fewer false positives |
     | C | Ephemeris match in the two closed tables only | matches the false positives by ephemeris against the two closed tables only: 4,843 rows (false positive 924) | simplest code | also drops the 12 rows whose KOI did exist (a tolerance artefact) |

   * **Recommendation:** B: it keeps exactly the false positives a KOI of the label download backs, and the class
     stays above the floor (about 310 per test fold). **Decision:** A, B or C?

   **Notes for the AI:** on B, read `kepoi_name` with the four KOI files; in `_load_raw` keep the ephemeris match
   over all four tables but count a false positive as backed only if one of its matching KOIs has a name that is in
   the Q1-Q12 or Q1-Q16 file; `_clean` then drops 133 more false positives (4,855 rows: 3,600, 936, 319). Rewrite
   the dropped bullet (with the vetting dates above), the "463 ... all backed by a KOI disposition" sentence (about
   337), `task_summary`, the class counts and the accepted warnings; re-run `dataset check` and the task, leak and
   group probes; record the CC line. On C, match the false positives against the Q1-Q12 and Q1-Q16 files only
   (4,843 rows, false positive 924), same rewrites.

   **Andrej (2026-12-12, change):** Option B: KOI name in the Q1-Q12 or Q1-Q16 table (vetted by 2014-12-18).

   **Resolved (2026-12-12, Andrej):** B, applied before issue 11: `_load_raw` reads `kepoi_name` with the four KOI
   files and keeps the ephemeris match over all four, and a false positive stays only if one of its matching KOIs is
   named in the Q1-Q12 or Q1-Q16 file; 133 false positives go (126 resting on KOIs first vetted on 2015-09-24, 7 on
   KOIs of 2018-08-16), the 12 whose early KOI missed the ephemeris tolerance stay: 4,855 rows (planet candidate
   3,600, false positive 936, non-transiting 319) before issue 11's changes, 936 false positives after them. The
   rows no longer depend on the download date of the cumulative table. 343 of the 350 shipped TCEs with a sibling
   within 1% in period are false positives, all backed by a Q1-Q12 or Q1-Q16 KOI.

   [^k10-sel5]: **SEL-5** (Must): a label a rule assigns from columns we ship: drop the rule's inputs first and test
     what the rest predicts. **LEAK-14** (Must): a class that comes from a separate source or assay is dropped once
     the paper confirms it. As the curator applied them in issues 6 and 8; Andrej, issue 6: "We don't want any
     samples that are set by deterministic rules".

11. **Hold out by KOI order, or keep the star split with the measured shift written down?**

   * **Problem:**
     - The time basis says the labels come from two vetting campaigns "that the table cannot key, so the rows have no
       temporal order"; the KOI number keys 4,681 of the 4,988 rows, rises table by table (Q1-Q12 1-4,914; Q1-Q16
       4,920-6,251; DR24 6,312-7,551), and the unlabelled TCEs sit at its late end (median KOI 6,791) or have no KOI
       (3,753 of 4,630).
     - On planet candidates against false positives alone, where both classes carry KOI numbers, the relation along
       that order is measured not flat: the false-positive share rises from 15% to 42%, and a LightGBM trained on the
       earlier KOIs scores 0.040 log loss worse on the newest period than one trained on rows of that period (SD
       0.012, above the noise floor of 0.0065).
   * **Reopens:** The declared split (grouped by star, `L-FILL.unit`, `RetrospectiveFillIn`), signed off by Andrej on
     2026-12-12 ("checked").
   * **Background:**
     - The KOI number is issued in sequence when a TCE becomes a KOI; the dated KOI tables confirm the sequence (one
       stray, KOI 2,459, new in DR24). It keys 3,591 of the 3,600 planet candidates, all 1,069 false positives and 21
       of the 319 non-transiting rows; the other 298 non-transiting rows are TCERT's Q1-Q12 "not KOIs", which only
       their label source dates.
     - Every feature comes from the one DR24 run; the KOI number dates first detection, not when the label was set,
       so the shift is of detection era (fainter, later signals), not of the pipeline.
     - The use case's actor, the Autovetter at the DR24 delivery, holds the labels of the earlier campaigns and
       classifies the later TCEs.
   * **Effect on the task:** the star-grouped folds test the early, bright KOIs (median KOI 2,095), which score
     better than the later KOIs the actor classifies; the newest window is the hardest (Experiments).
   * **Experiments:**

     | Measure | Recorded | Second round | Source of the second-round number |
     |---|---|---|---|
     | Order of the rows | "the table cannot key" | the KOI number keys 4,681 rows (4,660 planet candidates and false positives) | split auditor, domain practitioner |
     | False-positive share along the order (sextiles, planet candidates and false positives) | not measured | 0.147, 0.191, 0.162, 0.149, 0.304, 0.423 (three classes: chi-square p = 2e-67) | mediator; split auditor |
     | Stationary-relation test, newest period, LightGBM | not run | forward 0.2259 against contemporaneous 0.1859, gap +0.0400 (SD 0.0117, floor 0.0065): not flat | mediator |
     | Same, logistic regression | not run | 0.3504 against 0.2855, gap +0.0649 (SD 0.0490): inconclusive | mediator |
     | Star split against forward windows (three classes, LightGBM 300 trees) | star split only (0.163 on the shipped 9 folds, same model) | 0.171 star folds on the keyed rows; 0.229 mean of 3 windows (0.092, 0.175, 0.421) | split auditor |
     | Non-transiting rows in the forward test windows | not applicable | 2 and 18 | split auditor |

     No foundation model was run (no GPU run); one model reading not flat is enough for the test.
   * **Consistency:** alerce_ztf_light_curve_classes, in the same leaf, had no keyed order with a measured shift.
     Keeping A departs from the temporal-split rule with no rule that permits it, so it would be your departure,
     written into the time basis[^k11-split8][^k11-split32].
   * **Panel:**
     - split auditor: the leaf is wrong; recommends forward windows on the KOI number.
     - critic: reopen; withdrew three-class windows (the third class cannot be scored), asks for C or a forced star
       split with the measured gap.
     - advocate: keep the star split and rewrite the time basis; the order exists only for TCEs that became KOIs (an
       outcome for the non-transiting class) and every feature is from the one run.
     - domain practitioner (unanchored): the shipped rows are KOI-stage vetting (94% KOIs, 72% planet candidates);
       the vetter's decision is planet candidate or not.
     - mediator: for C, the not-flat measurement on two classes whose key does not depend on the label, and the
       actor's own position; for A, the 319 non-transiting rows cannot be scored in forward windows.
   * **Reflection:** evidence missing: the question whether the unlabelled rows lie later was answered "no" on an
     untested sentence; the KOI tables that key the order entered the definition later (issue 8, 2026-12-12) and the
     time basis was not revisited.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Star split, `RetrospectiveFillIn` | keeps the star-grouped folds and all 4,988 rows; the time basis is rewritten with the KOI order, the measured gap and `Selection Bias` sized there | keeps three classes and all rows | holds a relation measured not flat out at random, with no rule that allows it; scores the early KOIs |
     | B | Whole KOI-number periods, three classes | holds out whole periods of the KOI order, each star within one period; the rows without a KOI number train only | tests a change between periods | the 298 unkeyed non-transiting rows cannot be placed in time, so that class is training-only or scored on about 21 rows[^k11-tp5] |
     | C | Forward windows on the KOI number, binary (implemented) | planet candidate against false positive, scored by binary log loss; drops the non-transiting class and the rows without a KOI number; stars whole | meets the temporal-split rule and the class floor at once; matches the shipped population (94% KOIs) and the practitioner's decision | a new target: reopens issues 7 A and 9 A and the metric; closer to `kepler_koi_disposition`, which needs a statement of how the two differ first[^k11-prov7] |

   * **Recommendation:** C: it is the only option that meets both the temporal-split rule and the class floor. If
     you keep three classes, A with the measured gap written into the time basis is the fallback. **Decision:** A, B
     or C?

   **Notes for the AI:** on A, rewrite `time_basis`: drop "that the table cannot key, so the rows have no temporal
   order"; state the KOI order and its check against the dated tables, the false-positive share by sextile, the
   newest-period gap (+0.040, not flat) and the star-against-window scores (0.171, 0.229, newest 0.421), and that the
   curator keeps the star split against the temporal-split rule (with the date); size `Selection Bias` there. On B,
   bin the keyed rows into KOI-number periods, keep each star within one period, hold out whole periods, put the
   unkeyed rows in training only; re-run the checks and the probes. On C, apply issue 10's outcome first; drop the
   non-transiting class and the rows without a KOI number (9 planet candidates); set the problem type to binary
   (definition and record) with binary log loss; split by three forward windows on the KOI number over the newest
   half (the order key in `splits_comment`, not a feature), stars whole (a test star's earlier rows leave
   training); rewrite `task_summary`, the time basis, the counts and the notes of issues 7 and 9; write the PROV-7
   statement in this record and in `kepler_koi_disposition`; re-run `dataset check` and the task, leak, group and
   time probes; record the CC line.

   **Andrej (2026-12-12, change):** Option C: Forward windows on the KOI number, binary.

   **Resolved (2026-12-12, Andrej):** C, applied after issue 10 B; Andrej chose it knowing that it reopens issues 7
   A and 9 A and the metric. The non-transiting class (319) and the 9 planet candidates without a KOI number are
   dropped: 4,527 TCEs on 3,599 stars (planet candidate 3,591, false positive 936), 82 features, problem type binary
   (definition and record), scored by binary log loss (`Metric.from_context`). `koi_number`, the lowest KOI number
   a TCE matches, orders and splits the rows and is no model input (`Temporal(..., time_of="label")`); three
   forward windows of 754 rows tile the newest half, newest first KOI 4,022-6,250, 2,761-4,021 and 2,039-2,760,
   training on 3,773, 3,019 and 2,265 rows (83.3%, 66.7%, 50.0%), with 234, 221 and 98 false positives; a test
   star's other TCEs leave training (`exclude_test_entities_on="kepid"`, which removes no row at these cuts, since
   a star's KOIs share its number). `split_leaf` `L-ORDER.windows`, the time basis dropped, the record's collection
   facts `Samples: Over Time` and `Time: Inferred`. The statement of how the task differs from
   `kepler_koi_disposition` (PROV-7) is in the definition's notes and in `## Comments`; that record is not edited
   here. Measured on the windows against 3 star-grouped folds x 3 seeds of the same rows, binary log loss: LightGBM
   defaults 0.169 against 0.166, untuned LightGBM 0.247 against 0.251, logistic regression 0.237 against 0.186, a
   depth-3 tree 0.225 against 0.198, training prior 0.572 against 0.510. SPLIT-33 would give 9 splits; the 3
   windows are accepted in the definition on this decision.

   [^k11-split8]: **SPLIT-8** (Must): a task temporal in nature or by its use case whose release cannot give the
     windows ships in the closest regime that keeps the rows, tagged as forced from temporal, with the cost measured.
   [^k11-split32]: **SPLIT-32** (Should): how the data was collected, when each sample, feature and target come into
     existence, is information for the split; a class share that moves along the order reads not flat. **SPLIT-36**
     (Should): a definition's split is decided by the split tree.
   [^k11-tp5]: **TP-5** (Must): `Too Small` means a handful of units of a class per test fold, counted in the unit
     the task is scored on; the definition holds at least 90 per class per test fold now.
   [^k11-prov7]: **PROV-7** (Must): records that share a source but give different tasks are not duplicates; the
     comments say why they are distinct.

12. **Keep the star's row count as a kept leak under the KOI-order windows?**

   * **Problem:**
     - A participant who counts a star's rows in a split (its training and test rows) against `tce_count_on_star`
       learns how many of the star's TCEs went unlabelled or were dropped, and the drops follow the label (false
       positives with a cross-star twin or without an early KOI, the whole non-transiting class).
     - Under the windows it is worth 0.0079 log loss with the star keyed by the KIC values and the count (one star
       for 99.9% of the rows), 9 of 9 runs; 0.0110 with LightGBM's defaults (6 of 9); under the star split, three
       classes, it was 0.0031 (0.0032); the note "Potential leak, kept on purpose" in the definition carried it.
     - The row context that kept it out of the task (`context="none"`) was a setting of the star grouping, which
       the temporal split replaced.
   * **Effect on the task:** a model that counts rows scores 0.208 against 0.216 (LightGBM 300 trees, 3 windows x
     3 seeds); keyed by `kepid`, which is not shipped, 0.199.
   * **Experiments:** LightGBM, 3 windows x 3 seeds, binary log loss, lower is better.

     | Variant | 300 trees, rate 0.05 | defaults |
     |---|---|---|
     | shipped features | 0.2157 | 0.1691 |
     | with the star's row count, keyed by the KIC values and the count | 0.2079 | 0.1581 |
     | with the star's row count, keyed by `kepid` | 0.1991 | 0.1560 |
     | without `tce_count_on_star` and `tce_plnt_num` | 0.2172 | 0.1676 |
     | without them, with the row count by `kepid` | 0.2033 | 0.1608 |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, no leak (implemented) | a `Not a leak` bullet: only other test rows carry the count, and the protocol allows no transductive learning | no rows or columns lost | a method that reads other test rows would gain 0.008-0.011 log loss, which the protocol forbids |
     | B | Drop `tce_count_on_star` and `tce_plnt_num` | the count against which rows are compared goes | costs nothing (within 0.0015) | does not close it: the row count alone still gains 0.008-0.012 |
     | C | One TCE per star, drawn at random | a star's other rows leave the table | closes the channel | 928 rows fewer (3,599 left); multi-planet stars lose rows at random |

   * **Recommendation:** A: the gain is about 5% of the log loss, and the fix that closes it (C) cuts a fifth of the
     rows; B is no fix. **Decision:** A, B or C?

   **Notes for the AI:** on C, keep one TCE per star (seeded draw over the 4,527), recount the windows and floors,
   re-run `dataset check` and the task and leak probes, and remove the note.

   **Andrej (2026-12-12, ok):** This is not a leak unless transductive learning is used, so we keep it.

   **Resolved (2026-12-12, Andrej):** A, kept. Not a leak: a test star's other rows leave training, so the row count
   can only be read off other test rows, and the protocol allows no transductive learning. The definition's
   `Potential leak, kept on purpose:` bullet is replaced by a `Not a leak` bullet with the numbers, and the row-context
   bullet states the protocol line; `tce_count_on_star` and `tce_plnt_num` stay.

13. **Three forward windows, or nine?**

   * **Problem:**
     - The split ships three forward windows of 754 rows, below the nine the window-count rule aims at for this size,
       and its only stated reason is the decision of issue 11, whose wording ("Option C: Forward windows on the KOI
       number, binary") names no count; the three came from the notes for the AI.
     - Nine windows of 251 rows over the same newest half meet every floor and give the same model ranking with a
       smaller standard error.
     - The newest of nine windows holds only KOIs new in the Q1-Q16 delivery, while the shipped newest window mixes
       491 rows of Q1-Q12 or older KOIs with 263 Q1-Q16 rows.
   * **Reopens:** Issue 11, settled by Andrej on 2026-12-12 as option C, only its window count.
   * **Background:**
     - The rule asks for as many forward windows as reach the count a random split of the data would get, here nine,
       and accepts fewer (never under three) only when the splits comment names what stops more windows[^k13-split15].
     - Few false positives in a window are part of the task and are no reason for fewer, wider windows[^k13-tp9].
     - The one delivery boundary in the data is Q1-Q12 to Q1-Q16: 263 shipped rows sit at a host KOI number of the
       Q1-Q16 delivery (KOI 4,920 and above), 251 of them in the newest of nine windows and 12 in the second.
     - Windows by catalogue on each event's own KOI (the split auditor's proposal) are context, not an option: the
       data hold only one delivery after Q1-Q12.
   * **Effect on the task:** the count changes no measured conclusion; with nine windows the newest window tests the
     Q1-Q16 delivery alone, and it is the hardest (LightGBM 0.312, random forest 0.209; split auditor).
   * **Experiments:** binary log loss, lower is better, mean over the windows; LightGBM with defaults and random
     forest (500 trees), 3 seeds; the standard error is over windows.

     | Measure | Recorded (issue 11) | Third round | Source |
     |---|---|---|---|
     | Nine windows of 251 rows | "would meet the training floor and the least test window" | training 50.1% to 94.5%, 27 to 107 false positives per window, the star filter removes no row | devil's advocate, claim auditor, precedent checker |
     | Random forest, 3 windows / 9 windows | 0.157 (3 windows, task probe) | 0.147 (SE 0.025) / 0.141 (SE 0.016) | devil's advocate |
     | LightGBM defaults, 3 / 9 | 0.169 (3 windows) | 0.169 (SE 0.042) / 0.160 (SE 0.025) | devil's advocate |
     | Depth-3 tree, 3 / 9 | 0.225 (3 windows) | 0.227 / 0.191 | split auditor |
     | Newest window by host KOI number, Q1-Q12 or older / new in Q1-Q16 | not counted | 3 windows: 491 / 263; 9 windows: 0 / 251 | mediator |
     | False-positive share of the newest window | 31% | 3 windows 0.310; 9 windows 0.426 | mediator |
     | Fewest false positives in a window | 98 | 27 (oldest of nine) | precedent checker |

   * **Consistency:** the 27 other accepted shortfalls of the window count in the collection each name a fact that
     stops more windows (a training floor, release years, a label gap, the order's resolution, a use-case horizon,
     contamination); the closest, bacteremia_vienna (a rank as time, the same leaf), stops at the paper's five-month
     validation period. A departs from them with no such fact; B follows them.
   * **Panel:**
     - devil's advocate, critic, precedent checker and claim auditor: nine windows (B); the critic adds that the
       delivery boundary argues for nine, since the shipped newest window straddles it.
     - advocate: three, with the Q1-Q12 to Q1-Q16 boundary written as the reason; leans to B if that boundary is not
       taken as a fact that stops more windows.
     - domain practitioner: three give steadier per-window scores; sees no use-case reason to prefer nine.
     - split auditor: catalogue windows on the event's own KOI, else nine.
     - mediator: B; the boundary favours nine.
   * **Reflection:** a weighing taken on the option's wording rather than on the count the rule sets: the decision
     chose forward windows, the notes for the AI supplied "three", and the second round had already noted that nine
     meet the floors.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Three windows of 754 rows (implemented) | KOI 4,022-6,250, 2,761-4,021 and 2,039-2,760, training on 83.3%, 66.7% and 50.0%, 98 to 234 false positives per window | larger test windows; no rebuild | no fact stops more windows (the accepted warning cites the decision only); the newest window mixes two deliveries |
     | B | Nine windows of 251 rows | the same newest half in nine windows, newest KOI 5,007-6,250, training on 50.1% to 94.5%, 27 to 107 false positives per window | meets the window-count rule with no accepted warning; the newest window is the Q1-Q16 delivery; smaller standard error | the three oldest windows hold 27 to 38 false positives; the newest trains on 94.5% |

     Effort for B: a rebuild, the probes re-run and the split text rewritten.
   * **Recommendation:** B: it meets the window-count rule and puts the one delivery boundary in the data at a window
     edge; A only if you name a fact about the data that stops more windows. **Decision:** A or B?

   **Notes for the AI:** on B, set `WINDOW_ROWS = 251` and `n_windows=9` in `temporal`, drop the
   `splits_dimensions_off_protocol` entry of `accepted_check_warnings`, rewrite `splits_comment` (the nine KOI
   ranges, training rows and shares, false positives per window, the scores against 3 star-grouped folds x 3 seeds)
   and the window counts in `task_summary`, the notes and the record's outcome; re-run `dataset check` and the task,
   leak and time probes; record the CC line. On A, the accepted warning and `splits_comment` must name the fact about
   the data the curator gives as what stops more windows, not the decision.

   [^k13-split15]: **SPLIT-15** (Must for the newest window, Should for the others): "The number of windows aims at
     the splits an IID split of the dataset would get: SPLIT-33's count for two thirds of all its scored units (60,
     30, 9 or 3) ... Fewer are accepted, never fewer than 3: `dataset check` warns
     (`splits_dimensions_off_protocol`), and the splits comment names the target, the count reached and what stops
     more windows." **SPLIT-14** (Must): the floors, training on at least 50% and at least 33 scored units per window.
   [^k13-tp9]: **TP-9** (Must): "Few positives in a window are part of the task, not a reason for `Too Small` or for
     another split."

   **Andrej (2026-12-13, change):** Option B: Nine windows of 251 rows.

   **Resolved (2026-12-14, Andrej):** moot, dataset retired (issue 17 B, Andrej, 2026-12-14); the B marked on 2026-12-13 was not applied before the retirement. The definition is removed from the working copy, so nothing is applied.

14. **Drop the 44 false positives the archive flags as ephemeris matches?**

   * **Problem:**
     - The archive's Q1-Q12 and Q1-Q16 KOI tables flag 44 shipped false positives with the ephemeris match to a
       contaminating star (`koi_fpflag_ec`), the match issue 5 dropped rows for, and no planet candidate carries it.
     - They survived issue 5 because their contaminator is not a TCE of the DR24 run, so the twin test could not see
       them.
     - 15 of the 44 carry no other flag in either table, and for those the match is the only recorded reason for the
       label.
   * **Background:**
     - Issue 5 (C, Andrej, 2026-12-12) dropped every false positive with a twin on another star, "as labels the
       eclipsing-binary contaminator match set or may have set", whatever other evidence it carried, since which
       flag decided cannot be told; its answer counted TCERT's own matches as the same rule and the twin test as a
       lower bound of the rule's rows.
     - Mullally et al. 2015 section 5.3 describe the match as a rule: "the same matching equations as C14", applied
       to "designate as false positives".
     - The Q1-Q6 and Q1-Q8 tables have no flag columns, so among the 505 false positives those activities labelled
       no match can be found: the 44 are a lower bound.
   * **Effect on the task:** for the 15, the label comes from information the table does not hold (a contaminator's
     ephemeris), and models give them a low probability of being false positives; the other 29 are false positives
     the features already identify. Dropping them makes the task easier (LightGBM 0.169 to 0.158): the drop rests on
     the rule fact, as issue 5 did, not on difficulty.
   * **Experiments:** windows recomputed after each drop; LightGBM with defaults and random forest (500 trees),
     3 seeds each; binary log loss, lower is better (mediator).

     | Rows | Count | LightGBM defaults | Random forest | ROC AUC | LightGBM by window, newest first |
     |---|---|---|---|---|---|
     | shipped | 4,527 | 0.1691 | 0.1451 | 0.974 | 0.238, 0.175, 0.094 |
     | the 44 dropped | 4,483 | 0.1575 | 0.1372 | 0.974 | 0.203, 0.180, 0.090 |
     | the 15 with no other flag dropped | 4,512 | 0.1571 | 0.1392 | 0.975 | 0.200, 0.181, 0.091 |

     | Measure | Recorded | Third round | Source |
     |---|---|---|---|
     | Shipped false positives flagged by the match in an early table | not read | 44 (33 last dispositioned in Q1-Q16, 11 in Q1-Q12); 0 of 3,591 planet candidates | mediator, devil's advocate |
     | Of them, with another flag (centroid, stellar eclipse, not transit-like) | not read | 29; only the match: 15 | mediator |
     | In the windows, newest first | not read | 18, 14, 0 | devil's advocate |
     | Mean probability of false positive in the test windows (LightGBM defaults, seed 0) | not measured | 0.338 for the 6 match-only rows, 0.906 for the 26 with another flag | mediator |

   * **Consistency:** B applies issue 5's standard to the rows its twin test could not see, as issue 10 applied
     issue 8's reason to the KOIs vetted after the labels were built[^k14-sel5].
   * **Panel:**
     - devil's advocate (found it) and critic: B; only B applies issue 5 consistently, and a second flag shows a vetter
       also saw another reason, not that the match did not set the label.
     - advocate: C as the mildest; the source backs these labels (the flag is part of TCERT's record), so the rule's
       letter does not force a drop and it is the curator's call.
     - mediator: B, with C as the defensible narrower reading; corrected the "27" to 15.
   * **Reflection:** a question nobody asked: issue 5 tested twins inside the run only, and the archive's flag columns
     were first read in this round.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the 44 (implemented) | 4,527 rows; a note names the 44 | no row lost | keeps labels the match set or may have set, against issues 5 and 6 |
     | B | Drop the 44 | 4,483 rows (false positives 892); LightGBM 0.158, random forest 0.137 | the standard of issue 5, "set or may have set"; which flag decided cannot be told | 4.7% of the false positives; a lower bound, since the Q1-Q6 and Q1-Q8 tables carry no flags |
     | C | Drop the 15 that carry only the match | 4,512 rows (false positives 921); LightGBM 0.157, random forest 0.139 | removes only rows the match alone explains; the same score change as B | keeps 29 rows issue 5 would have dropped had their contaminator been a TCE of the run |

     Effort for B and C: the flag columns of the two early KOI tables are fetched with them.
   * **Recommendation:** B: issue 5 applied to the rows its twin test could not see; C is the defensible narrower
     reading and changes the scores the same way. **Decision:** A, B or C?

   **Notes for the AI:** on B, add `koi_fpflag_ec` (on C also `koi_fpflag_ss`, `koi_fpflag_co`, `koi_fpflag_nt`) to
   the TAP queries of `q1_q12_koi` and `q1_q16_koi` in `download_description`, read them in `_load_raw`, and drop in
   `_clean` a false positive whose matched KOI carries `koi_fpflag_ec` = 1 in either early table (44; on C only those
   whose KOI carries no other flag in either table, 15); rewrite the contaminator bullet ("contaminated false
   positives whose source star was not searched stay"), the class and window counts in `task_summary`,
   `splits_comment` and the notes; re-run `dataset check` and the task, leak and time probes; record the CC line. On
   A, add to the contaminator bullet that 44 shipped false positives carry the archive's ephemeris-match flag in an
   early KOI table, 15 of them no other flag, kept by the curator's decision.

   [^k14-sel5]: **SEL-5** (Must): "Where a rule, or a label route the source names, set only part of the labels, and
     those rows can be found one by one ..., those rows go and every input stays; rows that cannot be told apart from
     them go too. A row counts as rule-made only on a fact: the documented source does not back its label, and a rule
     the source names would have set it." Andrej, issue 6: "We don't want any samples that are set by deterministic
     rules."

   **Andrej (2026-12-13, change):** Option B: Drop the 44.

   **Resolved (2026-12-14, Andrej):** moot, dataset retired (issue 17 B, Andrej, 2026-12-14); the B marked on 2026-12-13 was not applied before the retirement. The definition is removed from the working copy, so nothing is applied.

15. **Keep the 103 Q1-Q16 false positives that carry the automated centroid flag?**

   * **Problem:**
     - In the Q1-Q16 vetting the centroid call came from a rule-based system that emulates TCERT, audited by vetters
       only where it "reported a difficulty reaching a conclusion" (Mullally et al. 2015 section 5.2).
     - 103 shipped false positives carry its centroid flag (`koi_fpflag_co` in the Q1-Q16 table), 72 of them in the
       newest window, and the rows the system decided cannot be told apart from those the vetters audited.
     - The source backs every one of these labels, and no fact shows that the system changed which rows were
       labelled false positive.
   * **Background:**
     - The system read the Q1-Q16 run's centroid statistics, not the shipped DR24 ones, and the published centroid
       cut fits the Q1-Q16 labels no better than those of the human eras (Experiments).
     - The column auditor's "60% against 4%" set the Q1-Q16 flag on KOIs new in Q1-Q16 against KOIs that Q1-Q16
       never re-vetted; compared like with like, the automated era flagged a smaller share than the human centroid
       review did.
     - The leak probe's rise of the false-positive share in the newest KOI period (KOI 5,841 and above, z +5.5) is a
       batch of high-MES eclipsing-binary events found as a second TCE at the star's period, not the rule system.
   * **Effect on the task:** the 103 are 11% of the false positives and 31% of the newest window's; dropping them
     removes the main false-positive reason of one era only and makes the task easier (LightGBM 0.169 to 0.157).
   * **Experiments:**

     | Activity | Who made the centroid call | False positives | With the centroid flag | Share | Source |
     |---|---|---|---|---|---|
     | Q1-Q12 | human centroid review | 237 | 169 | 71% | mediator |
     | Q1-Q16 | rule system, audited where it could not decide | 194 | 103 | 53% | mediator |

     | Measure | Recorded | Third round | Source |
     |---|---|---|---|
     | Probability of false positive under the published centroid cut, by era | not measured | Q1-Q16 0.889, the human eras 0.833-0.879 | devil's advocate |
     | Newest probe period (114 rows): false-positive share | 0.584, "drift, not censoring" | 0.588 (67 of 114); 47 with a same-period sibling, 32 with the centroid flag, 59 with either | mediator |
     | Median MES, newest period against the three before | not measured | 38.5 against 11-19 | mediator |
     | False-positive share without the centroid-flagged and sibling false positives | not measured | 0.145 in the newest period, 0.097-0.125 in the older ones | mediator |
     | Binary log loss, the 103 dropped (LightGBM defaults / random forest, 3 seeds) | 0.169 / 0.145 shipped | 0.157 / 0.140; ROC AUC 0.974 to 0.973 | mediator |
     | Same, LightGBM defaults, 3 seeds | 0.169 shipped | 0.151; ROC AUC 0.974 to 0.975 | column auditor |

   * **Consistency:** issue 6 dropped the samples deterministic rules set ("We don't want any samples that are set by
     deterministic rules"); the label rule counts a row as rule-made only on a fact about that row[^k15-sel5]. Here
     no row-by-row fact exists, and the rule's inputs are not shipped.
   * **Panel:**
     - column auditor (found it), devil's advocate, advocate and mediator: keep (A), with a note.
     - critic: a curator item; drop only if issue 6 is read as covering rule systems inside TCERT's own vetting; the
       unchanged ROC AUC is no reason, since the declared metric is log loss and it moves.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the 103 (implemented) | 4,527 rows; a note names the 103 and the facts above | the source backs every label; no fact shows the system changed labels | keeps labels a rule system may have set |
     | B | Drop the 103 | 4,424 rows (false positives 833); LightGBM 0.157, random forest 0.140 | reads issue 6 ("no samples set by deterministic rules") as covering rule systems inside TCERT's vetting | 11% of the false positives and 31% of the newest window's; no row fact; removes the main false-positive reason of one era only |

   * **Recommendation:** A, with the note; B only if you read issue 6 as covering rule systems inside TCERT's own
     vetting. **Decision:** A or B?

   **Notes for the AI:** on A, add to the "How the labels were made" bullet that 103 shipped false positives carry
   the Q1-Q16 automated centroid flag (72 in the newest window), with the flag shares by era and the published-cut
   fit; kept (curator's decision). On B, add `koi_fpflag_co` to the TAP query of `q1_q16_koi` in
   `download_description`, read it in `_load_raw`, drop in `_clean` a false positive whose matched Q1-Q16 KOI carries
   it (103), rewrite the class and window counts and the notes; re-run `dataset check` and the task, leak and time
   probes; record the CC line.

   [^k15-sel5]: **SEL-5** (Must): "A row counts as rule-made only on a fact: the documented source does not back its
     label, and a rule the source names would have set it."

   **Resolved (2026-12-14, Andrej):** moot, dataset retired (issue 17 B, Andrej, 2026-12-14); no mark was set. The definition is removed from the working copy, so nothing is applied.

16. **Keep the 30 false positives that no early KOI disposition backs?**

   * **Problem:**
     - For 30 shipped false positives the last early KOI activity that dispositioned them called the KOI a candidate
       (Q1-Q6 5, Q1-Q8 19, Q1-Q12 2, Q1-Q16 4).
     - The cumulative table as downloaded on 2015-02-13, the labels' source, is lost, so a follow-up result recorded
       before that date may back them, and no rule the source names singles them out.
     - Today 20 of them are false positives, 8 confirmed planets and 2 candidates in the cumulative table, and 9 sit
       in test windows.
   * **Background:**
     - The label agrees with the last early disposition for 4,497 of the 4,527 rows (devil's advocate); in the DR24
       vetting the 30 are 13 false positives and 16 candidates, and none carries the ephemeris-match flag.
     - 15 of the 30 have an early-table planet radius above 25 Earth radii, which the debate read as the radius
       relabel of the label source; but 100 to 142 shipped planet candidates also carry such a radius (Experiments),
       so no early radius is the radius that rule read, and the 15 stay here.
     - The column auditor's 37 overlap the 30 on 14 rows; the other 23 are backed by a false-positive disposition
       in Q1-Q6 or Q1-Q8, tables the auditor did not read, and the auditor read today's disposition rather than each
       activity's own.
   * **Effect on the task:** 30 labels of unknown route stay, 3.2% of the false positives; dropping them makes the
     task harder (LightGBM 0.169 to 0.175).
   * **Experiments:**

     | Rows with an early-table radius above 25 Earth radii, by reading | Planet candidates | False positives whose last early disposition was candidate | Source |
     |---|---|---|---|
     | largest early radius | 142 | 15 | mediator |
     | newest early table | 124 | 12 | mediator |
     | radius of the activity that last dispositioned them | 100 | 10 | mediator |

     | Rows (windows recomputed; 3 seeds; binary log loss, lower is better) | Count | LightGBM defaults | Random forest | Source |
     |---|---|---|---|---|
     | shipped | 4,527 | 0.1691 | 0.1451 | mediator |
     | the 30 dropped | 4,497 | 0.1745 | 0.1477 | mediator |

   * **Consistency:** issues 8 C and 10 B kept a false positive only where a KOI record of the label download backs
     it; here the KOI record exists but its early disposition disagrees, and the download that would show the final
     call is lost. The label rule counts a row as rule-made only on a fact[^k16-sel5].
   * **Panel:**
     - devil's advocate (found it): drop the 30, issue 10's standard applied to the label.
     - advocate and critic: drop the 15 with an early radius above 25 now, keep the other 15 with a note; the
       mediator refuted that reading (the candidates above).
     - column auditor: drop its 37.
     - mediator: keep with a note (A).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the 30 (implemented) | 4,527 rows; a note names the 30 | a row counts as rule-made only on a fact; a follow-up result before 2015-02-13 can back them | 30 labels of unknown route |
     | B | Drop the 30 | 4,497 rows (false positives 906); LightGBM 0.175, random forest 0.148 | issues 8 C and 10 B kept a false positive only where a KOI record backs it | a class-specific drop on no fact; 3.2% of the false positives |

     Effort for B: the dispositions and vetting dates of the Q1-Q6 and Q1-Q8 KOI tables are new downloads.
   * **Recommendation:** A: no fact shows a rule set these labels, and the source that would show the final call is
     lost. **Decision:** A or B?

   **Notes for the AI:** on A, add to the "How the labels were made" bullet that 30 false positives were last called
   a candidate in an early KOI table (counts by activity, today's dispositions), kept since the 2015-02-13 download
   is lost and no rule singles them out (an early radius above 25 Earth radii also marks 100 to 142 shipped
   candidates). On B, download `kepoi_name`, `koi_pdisposition` and `koi_vet_date` of `q1_q6_koi`, `q1_q8_koi`,
   `q1_q12_koi` and `q1_q16_koi` (add them to `download_description`), and drop in `_clean` a false positive whose
   KOI's last early disposition is CANDIDATE (30); rewrite the class and window counts and the notes; re-run
   `dataset check` and the task, leak and time probes; record the CC line.

   [^k16-sel5]: **SEL-5** (Must): "A row counts as rule-made only on a fact: the documented source does not back its
     label, and a rule the source names would have set it." Issue 10 (B, Andrej, 2026-12-12): a false positive stays
     only if its KOI is named in the Q1-Q12 or Q1-Q16 table.

   **Resolved (2026-12-14, Andrej):** moot, dataset retired (issue 17 B, Andrej, 2026-12-14); no mark was set. The definition is removed from the working copy, so nothing is applied.

17. **Keep the dataset, or retire it because most of its labels are made by rules?**

   * **Problem:**
     - Of the source's 15,737 labelled TCEs, 4,527 (29%) remain; the drops for labels a rule set, that cannot be told
       apart from rule-set ones, or that no KOI backs remove 10,749 (68%) on their own (issues 1, 6, 5 and 8).
     - Each round found a further layer of rule-made labels (twins, unbacked false positives, labels the early
       tables never named), and issues 14 to 16 hold the next 177 rows.
     - The source defines a predictive task (reproduce the vetters' disposition), but its labels are largely the
       output of vetting rules on the features we ship, so what remains is the subset our filters chose.
   * **Background:**
     - Andrej asked (2026-12-13): "We spent a lot of time trying to fix the dataset but issues keep showing up. This
       is Survey data, was it ever meant to be used for a predictive task or is this scientific discovery and we just
       try to make it a predictive task although the data is unsuitable for it?"
     - The source task exists: McCauliff et al. (2015) trained a random forest (the Autovetter) on the DR24 TCE
       features to reproduce the vetting call, with a cost matrix (sec. 6.2); the same triage runs for TESS today.
     - The label is a vetting decision, not an observed outcome: "planet candidate" means no vetter or rule found a
       reason to reject the signal; the calls come from four catalogue activities (Q1-Q6 to Q1-Q16) under changing
       procedures, and 4.4% (198) were overturned after 2015.
     - Going back to the source task (three Autovetter classes, all rows) would undo issues 1, 5, 6 and 8, which
       dropped rule-made labels under the label rule[^k17-sel5].
   * **Effect on the task:** under A the benchmark keeps a binary task on 4,527 (or, after 14 B, 4,483) of 15,737
     labelled TCEs, chosen by our filters; under B there is no Kepler TCE task.
   * **Experiments:**

     | Drop | Rows | Share of the 15,737 | Source |
     |---|---|---|---|
     | labels the radius and period rules fixed (issue 1, D) | 1,389 | 8.8% | record, CC 2026-12-01 |
     | non-transiting labels the MES-ratio, bootstrap and RR Lyrae rules set, and those not told apart (issue 6) | 1,860 | 11.8% | record, CC 2026-12-09 |
     | false positives with a cross-star twin (issue 5, C) | 2,391 | 15.2% | record, CC 2026-12-12 |
     | false positives no KOI backs (issue 8, C) | 5,109 | 32.5% | record, CC 2026-12-12 |
     | together | 10,749 | 68.3% | |
     | shipped (after issues 10 B and 11 C) | 4,527 | 28.8% | definition |

   * **Consistency:** the label rule[^k17-sel5] sends a task whose labels a rule may have set in full to its
     branches, and ships the rest only when it "makes a real task with a decision"; a table without a genuine
     predictive target is out[^k17-sel3]. This record is listed under the label rule as the case where part of the
     labels was rule-made and those rows were dropped.
   * **Panel:** the third-round mediator recommended ship after changes (issues 13 to 16), no new kind of problem;
     this question was raised by Andrej after the round, not by the panel.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented) | apply 13 B and 14 B, decide 15 and 16; the binary KOI-order task ships | the use case is real and the rows found rule-made are gone | 29% of the labels survive, chosen by our filters; further layers may surface |
     | B | Retire: `No Good Target / Scientific Discovery` | record `No` with the marker and a CC line; folder removed; issues 13 to 16 closed as moot | the label is mostly a rule output, so no clean predictive target remains; ends the review rounds | loses a published ML task with a real triage use |

   * **Recommendation:** B: the rule-made share is 68% of the labels, not an edge case, and each round found more.
     **Decision:** A or B?

   **Notes for the AI:** on A, apply 13 B and 14 B as marked and wait for 15 and 16. On B, set the record to `No`
   with `No Good Target / Scientific Discovery` and a CC line with Andrej's words; release the claim; remove the
   folder from the working copy, clear `v2_path`, run `sync-notebooks --check`; close 13 to 16 with Resolved lines
   ("moot, dataset retired"); move this record in the label rule's Cases from the kept case to the retired ones (a
   Cases row of kind `retired`, no name or date in the rule text); add the CHANGELOG entry. Either way, open the
   same question as its own issue in `kepler_koi_disposition`'s review (its label is the DR25 Robovetter's call).

   [^k17-sel5]: **SEL-5** (Must): "A label a rule assigns from columns we ship ... Where a rule, or a label route the
     source names, set only part of the labels, and those rows can be found one by one ..., those rows go and every
     input stays."
   [^k17-sel3]: **SEL-3** (Must): "A table without a genuine predictive target, such as a scientific-discovery or
     survey table, is out. Marker: `No Good Target / Scientific Discovery`."

   **Andrej (2026-12-14, change):** "retire Kepler", after asking whether the source task was problematic as well.

   **Resolved (2026-12-14, Andrej):** B, retired with `No Good Target / Scientific Discovery`: the label is a vetting decision, and 68% of the source's labels (10,749 of 15,737) were set by rules on the shipped inputs, cannot be told apart from rule-set ones, or are backed by no KOI; the source task (the Autovetter's three classes on all labelled TCEs) carries them all. Record `No`, `v2_path` cleared, the folder removed from the working copy, issues 13 to 16 closed as moot; the label rule's Cases row now names the retirement. The same question is open as its own issue in `kepler_koi_disposition`'s review.

**Review panel:** ship after changes (third-round mediator, 2026-12-13). Third round: the binary KOI-order task
stands (10 B; the regime, binary target and metric of 11 C; 12 A) and is not trivial: the random forest beats the
untrained published rule in every window, of three or of nine; the window count is reopened (issue 13); three groups
of false positives go to you (issues 14 to 16); the debate's agreed drop of 15 rows with an early radius above 25
Earth radii was refuted, since 100 to 142 planet candidates carry one too; the rest are text fixes. Second round:
decisions 1 to 7 and 9 and the metric stand; issue 8 is weakened (issue 10: 133 false positives rest on KOIs created after the label download); the
split is reopened (issue 11: the KOI number orders the rows and the relation is measured not flat); dropping `ra`/`dec`
does not stop a model from counting a test star's rows in the shipped table (0.0058 log loss gained; `kepid` and the
KIC values name the star too), so it becomes a note kept on purpose; the rest are text fixes. First round: ship after changes (mediator). Tier full: seven evidence agents, the advocate and the critic with one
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

<details><summary>Second round 2026-12-12: Mediator</summary>

**Recommendation**

**Ship after changes.** Nothing makes the task invalid. One decision is weakened by a settled fact (issue 8's KOI
mask, 133 rows), and the split's stated reason is refuted (the KOI number does key the rows, and the relation is not
flat on planet candidates against false positives alone). Two issues for the curator, then text fixes.

Judgment record (principles):
* Facts: below; three disputed facts settled on the data.
* Rules: SEL-5 / LEAK-14 (Must) for the row drops; SPLIT-8 (Must), SPLIT-32, SPLIT-36 for the split; TP-5 (Must) for
  the third class; LEAK-10 for the sibling count; USE-8 for the fit text.
* Remedy: the mildest change that settles each point; the split is a weighing for the curator.

**Disputed facts, settled**

**(1) The 145 later-table-only false positives: dated after the label download? Yes for 133.**

The labels were built from the cumulative KOI table downloaded on 2015-02-13 (KSCI-19091 section 6.1). The archive's
vetting dates for the 145 shipped false positives that no Q1-Q12 or
Q1-Q16 KOI backs by ephemeris:

| Earliest vetting date of any KOI that backs the row | Rows | What the KOI is |
|---|---|---|
| 2015-09-24 (Q1-Q17 DR24 table) | 126 | 121 numbered above 6,251 (new in DR24); 5 new planet numbers on older hosts (K03152.01, K03230.02, K04211.02, K04562.02, K04598.02), in no Q1-Q6, Q1-Q8, Q1-Q12 or Q1-Q16 table |
| 2018-08-16 (cumulative only, `q1_q17_dr25_sup_koi`) | 7 | DR25 KOIs |
| 2014-12-04 / 2014-12-18 (Q1-Q12 / Q1-Q16) | 12 | the KOI name is in the early tables; its ephemeris there missed the 0.1% / 6 h match |

* So 133 of the 145 rest on a KOI that did not exist on 2015-02-13. Their label cannot have come from a KOI
  disposition; it came from the undocumented route issue 8 dropped.
* 12 are backed by an early KOI by name and stay under issue 8's own reason.
* Every cumulative-only backing is a DR25 KOI (2018): the mask's dependence on the live table goes with the 133.
* For comparison: 5 shipped planet candidates and 10 non-transiting rows are also backed by a later table only
  (classes outside issue 8's mask; not a question).

**(2) Do the KIC columns identify the star without ra/dec? Yes, and so does the group column. Dropping ra/dec does not close the exploit.**

* The kit ships `kepid` (the group column; not a feature, but in the table every participant holds).
* The four KIC values are constant within a star; their tuple names exactly one star for 4,723 of 4,988 rows (3,824
  tuples for 4,040 stars; 265 rows have no KIC values).
* The task gamer's exploit, repeated on the kit's 9 splits:

| Model | Base, all features | Exploit keyed by ra/dec | Base without ra/dec and `tce_fwm_sra/sdec` (+errors) | Exploit keyed by `kepid` | Exploit keyed by KIC tuple + count |
|---|---|---|---|---|---|
| LightGBM 300 trees, lr 0.05 (gamer's) | 0.2878 | 0.2820 (gain 0.0058, 8 of 9 splits) | 0.2875 | 0.2835 (gain 0.0040, 8 of 9) | 0.2844 (gain 0.0031, 7 of 9) |
| LightGBM default | 0.2208 | 0.2185 (gain 0.0023, 7 of 9) | 0.2203 | 0.2175 (gain 0.0028, 6 of 9) | 0.2171 (gain 0.0032, 5 of 9) |

* The critic's remedy (drop ra/dec) is refuted: the channel stays at about the same size through `kepid` or the KIC.
  The advocate's reading holds: `context="none"` is the protocol that excludes it, and the only data fixes (all
  15,737 rows, or whole-star sampling) bring back the labels issues 1, 5, 6 and 8 dropped.
* The note's sentence "cannot count" is false as a statement about the kit. It becomes a `Potential leak, kept on
  purpose:` line with the size (text fix 1).

**(3) SPLIT-32 on KOI order, planet candidates and false positives only: not flat.**

(4,660 keyed PC + AFP rows, sextiles of the KOI number, binary log
loss, test halves by whole stars, 5 seeds.)

False-positive share by sextile: 0.147, 0.191, 0.162, 0.149, 0.304, 0.423 (factor 2.9).

| Period (sextile) | Model | Forward | Contemporaneous | Gap (SD) | Floor | Reading |
|---|---|---|---|---|---|---|
| 3 | LightGBM | 0.0955 | 0.0914 | +0.0041 (0.0088) | 0.0033 | inconclusive |
| 4 | LightGBM | 0.1435 | 0.1394 | +0.0041 (0.0159) | 0.0055 | inconclusive |
| 5 | LightGBM | 0.2259 | 0.1859 | +0.0400 (0.0117) | 0.0065 | **not flat** |
| 3 | logistic | 0.1784 | 0.1796 | -0.0012 (0.0080) | 0.0025 | flat |
| 4 | logistic | 0.2099 | 0.1931 | +0.0168 (0.0111) | 0.0049 | inconclusive |
| 5 | logistic | 0.3504 | 0.2855 | +0.0649 (0.0490) | 0.0055 | inconclusive |

* By the test's reading the relation is not flat twice over: one period not flat for one model, and a class share
  moving by a factor of two or more. The critic's narrower claim holds: within PC against AFP, where both classes
  carry KOI numbers (3,591 of 3,600 and 1,069 of 1,069), the order is not outcome-derived and the shift is real.
* Limit: no foundation model (no GPU run); the not-flat verdict needs only one model, so it stands without it.

**Per decision**

| # | Decision | Ruling | One line |
|---|---|---|---|
| 1 | D: drop 1,389 rows two rules fixed in full, inputs kept | **stands** | stage rebuild reproduces 1,389; stricter than SEL-5's text, which an amendment of SEL-5 is to write down |
| 2 | c: `context="none"`, sibling summaries over all 20,367 TCEs | **stands** | summaries computed before any label filter (column auditor); the residual count channel is 0.0058 (0.0023 default model), and no fix closes it short of undoing the drops; the note's "cannot" is a text fix |
| 3 | B: `Selection Bias` | **stands** | stronger now (72/21/6 shipped against 23/61/16 labelled) |
| 4 | d: pre-mission KIC for the stellar block | **stands** | KIC missingness set before launch; repair before drop |
| 5 | C: drop 2,391 twin false positives | **stands** | rebuilt exactly; twins in test 0.27% |
| 6 | drop 1,860 rule-made NTP | **stands** | C' (whole regions) equal at no cost (0.2179 vs 0.2112); 25 shipped rows in the regions |
| 7 | A: three classes, 319 NTP | **stands**, unless issue 11 picks C | P(NTP) 0.83 on the dropped NTP; at least 90 per fold |
| 8 | C: drop false positives no KOI backs (5,109) | **weakened** (issue 10) | 133 kept false positives rest on KOIs created after the label download |
| 9 | A: three classes, not two | **stands**; its premise becomes exact after issue 10 B | |
| Metric | `log_loss` fallback | **stands** | MET-8; the practitioner's PC-vs-rest is a re-target, tied to issue 11 C |
| Split | star-grouped, `L-FILL.unit`, `RetrospectiveFillIn` | **reopen** (issue 11) | the stated reason ("the table cannot key") is refuted; relation measured not flat on PC vs AFP |

**Issues for the curator (ranked)**

**Issue 10. Keep a false positive only if the KOI behind it existed when the labels were set?**

* **Problem:** issue 8 kept a false positive if any of four KOI tables backs it. 133 of the 1,069 kept rest only on
  KOIs first vetted on 2015-09-24 (DR24) or 2018-08-16 (DR25), after the labels were built from the table of
  2015-02-13, so their label did not come from a KOI disposition.
* **Reopens:** issue 8 (C, Andrej, 2026-12-12).
* **Effect:** 12.4% of the false-positive class carries the label route issue 8 removed; 126 of the 145 have a
  same-period sibling (devil's advocate), against 37% of the early-backed ones (claim auditor). The mask
  also reads the live cumulative table.
* **Experiments:**

  | | Recorded (issue 8) | Second round |
  |---|---|---|
  | False positives kept | 1,069, "every false positive is a KOI of the vetting" | 924 backed by a Q1-Q12/Q1-Q16 ephemeris; +12 by an early KOI name; 133 by a later KOI only |
  | 463 with a sibling within 1% "all backed by a KOI disposition" | holds | about 337 by an early table (claim auditor) |
  | Dated backing (archive `koi_vet_date`) | not checked | 126 rows 2015-09-24, 7 rows 2018-08-16, 12 rows 2014-12 |

* **Panel:** claim auditor and devil's advocate found it independently; advocate and critic agree on the fact and the
  remedy order.
* **Reflection:** evidence missing. The backing was never split by table or date; the rule was right, its
  implementation wider than its reason.
* **Options:**

  | | Option | Rows | Pro | Con |
  |---|---|---|---|---|
  | A (implemented) | any of the four tables | 4,988 (AFP 1,069) | no change | 133 labels from the route issue 8 dropped; live table |
  | B | keep a false positive only if its KOI name is in the Q1-Q12 or Q1-Q16 table (vetted by 2014-12-18) | 4,855 (AFP 936) | applies issue 8's reason exactly; drops the live-table dependence | 133 fewer false positives (about 310 per test fold, above 90) |
  | C | ephemeris match in the two closed tables only | 4,843 (AFP 924) | simplest code | also drops 12 rows whose KOI did exist; tolerance artefact |

* **Recommendation:** B.
* **Rule:** SEL-5 / LEAK-14 (Must), as the curator applied them in issues 6 and 8.

**Issue 11. Hold out by KOI order, or keep the star split with the measured shift written down?**

* **Problem:** the time basis says the two vetting campaigns "the table cannot key, so the rows have no temporal
  order". The KOI number keys 4,681 of the 4,988 rows, rises table by table (Q1-Q12 1-4,914; Q1-Q16 4,920-6,251;
  DR24 6,312-7,551), and the unlabelled TCEs sit at its late end (median 6,791) or have no KOI (3,753 of 4,630). On
  PC against AFP alone the relation is not flat (fact 3).
* **Reopens:** the declared split (Andrej, CC 2026-12-12, "checked").
* **Effect:** the star-grouped folds test the early, bright KOIs: 0.171 log loss there against 0.229 over three
  forward windows, 0.421 in the newest (split auditor, three classes).
* **Experiments:**

  | | Recorded | Second round |
  |---|---|---|
  | Order | "cannot key" | KOI number keys 4,681 rows (4,660 PC+AFP) |
  | Class share along the order | not measured | AFP 15% to 42% (PC+AFP only; p = 2e-67 on three classes) |
  | Stationary test, newest period | not run | LightGBM gap +0.040 (SD 0.012, floor 0.0065), not flat; logistic inconclusive |
  | Star split vs forward windows | 0.163 (shipped) | 0.171 keyed star folds vs 0.229 windows (0.421 newest) |
  | NTP in forward test windows | n/a | 2 and 18 (TP-5 floor 90) |

* **Panel:** split auditor: wrong leaf, recommends temporal; critic: reopen, withdraws windows with three classes,
  asks C or a forced star split with the gap; advocate: keep the star split, the order is outcome-derived for NTP and
  the features are one run; domain practitioner: the shipped rows are KOI-stage vetting and he acts on PC or not.
* **Each side's best evidence:** for the split (critic, auditor) the not-flat measurement on two classes whose key is
  independent of the label, and the use case's own position (the Autovetter at DR24 delivery holds labels of the
  earlier campaigns and classifies the later TCEs). For the star split (advocate) the 319 NTP cannot be scored in
  forward windows, and every feature is from the one DR24 run.
* **Reflection:** evidence missing. FILL.later was answered "no" on an untested sentence; the KOI tables that key the
  order entered the definition later (issue 8, 12-12) and the time basis was not revisited.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | A (implemented) | star split, `RetrospectiveFillIn`; time basis rewritten with the order and the measured gap | keeps three classes and all rows | a measured not-flat relation held out at random: departs from SPLIT-8 / SPLIT-32 with no rule that allows it; scores the early KOIs |
  | B | whole KOI-number periods (stars within one period), three classes | tests a change between periods | the 298 unkeyed NTP cannot be placed by time (only through their label source), so NTP is training-only or scored on about 21 rows: fails TP-5 |
  | C | forward windows on the KOI number, PC against false positive (binary log loss); the NTP class dropped | meets SPLIT-8 and TP-5 at once; matches the shipped population (94% KOIs) and the practitioner's decision | re-targets: reopens 7 A / 9 A and the metric; moves closer to `kepler_koi_disposition` (PROV-7) |

* **Recommendation:** C, by rank: SPLIT-8 and TP-5 are both Musts and only C meets both; A needs a person's departure
  from SPLIT-8 written into the time basis. If the curator keeps three classes, A with the measured gap in the time
  basis and `Selection Bias` sized there is the fallback. Before C ships, the PROV-7 statement against
  `kepler_koi_disposition` is due.
* **Rule:** SPLIT-8 (Must), SPLIT-32, SPLIT-36 (Should), TP-5 (Must).

**Changes that need no decision**

* Drop `tce_fwm_sra`, `tce_fwm_sdec` and their errors (copies of `ra`/`dec` to 0.003 deg; column auditor; both sides
  agree). Mild cleaning; it closes nothing (fact 2). Curator may keep them; harmless either way.

**Not issues**

* Task gamer exploit 1 (kit rows per star against `tce_count_on_star`): LEAK-10, the known absent-sibling channel of
  issue 2 (0.022 then). Now 0.0058 (gamer's setting), 0.0023 with default LightGBM; dropping ra/dec leaves 0.0040
  via `kepid`. Every fix that removes it reverses a Must-based drop; the remedy is the kept-on-purpose line.
  Exploit 1b (0.023 with the summaries dropped) argues for keeping the summaries, as issue 2 c did.
* Population (domain practitioner, 0.631 against 0.115 transfer log loss; 0.572 against 0.202 on labelled KOIs; PC
  ranking ROC AUC 0.994): both sides agree on the text rewrite (practitioner's option B). It measures the shift the
  drops chose, scored against labels the curator judged rule-made. Text fix 3. If issue 11 picks C, it becomes the
  use case itself.
* PROV-7 with `kepler_koi_disposition`: no folder, nothing collides; a one-line note in the sibling record (text fix
  10). Decided when the sibling is added, or with issue 11 C.
* The "no rule-made labels" stance against thyroid_discordant: consistent once written down (the fact that sets
  kepler apart: its suspect labels are a findable subset, and the documented label source backs the rest; thyroid's
  possible rule covers every label). An amendment of SEL-5 writes it down; no decision on this dataset changes.

**Text fixes**

1. Row-context note: "cannot count" becomes "is not allowed to (`context="none"`)", plus `Potential leak, kept on
   purpose:` the kit rows per star (via `kepid`, the KIC values or ra/dec) against `tce_count_on_star` and
   `tce_plnt_num`: 0.0058 log loss (LightGBM 300 trees), 0.0023 (default), 0.0040 keyed by `kepid` without position
   columns; any fix would bring back rule-made labels.
2. `time_basis`: drop "the table cannot key, so the rows have no temporal order"; state the KOI order, its check
   against the dated tables, and the measured shift (per issue 11's outcome).
3. `use_case` / `row` / `split` / `fit_reason`: the shipped rows are KOI-stage vetting of the earlier campaigns:
   4,681 of 4,988 KOIs (93.8%), PC 72% against 23% labelled and 19% of the run; transfer 0.631 against 0.115; PC
   ranking transfers (0.994).
4. `fit_reason`: the NTP class is TCERT's Q1-Q12 non-KOI calls outside the rule regions (298 of 319 match no KOI).
5. "463 ... all backed by a KOI disposition" and issue 9's "every false positive is a KOI": restate after issue 10.
6. Number-format note: 0.929 becomes 0.963; format adds nothing over the values (0.2109 against 0.2139).
7. "Untuned LightGBM": the setting (400 trees, lr 0.05) gives 0.288, default 0.211, forest 0.197; restate the
   tree-against-model comparisons (depth-3 tree 0.317 is clearly behind).
8. Twin share: 0.1% becomes 0.27% (0.06-0.36% per fold).
9. Codebook: `tce_fwm_stat` and `tce_bin_oedp_stat` are not percentages; `tce_rminmes` is abs(minMES)/MES.
10. `kepler_koi_disposition` record: one line on the overlap (94% of this task's rows are KOIs).

**Agreed facts**

* 4,988 rows (PC 3,600, AFP 1,069, NTP 319) on 4,040 stars; stage counts 1,389 / 1,860 / 2,391 / 5,109 reproduce.
* No leak among the 82 columns; summaries and count computed over all 20,367 TCEs before any label filter.
* The star split holds stars whole; group gap 0.000; twins in test 0.27%.
* 94% of shipped rows are KOIs; all dropped rows are AFP or NTP.
* `log_loss` is the right fallback; at least 90 per class per fold under the star split.

**Consistency with precedent**

* Issue 2 c departs from the `all_rows` cases (protein_model_quality_rf_pcp, huesken_sirna_efficacy) with its reason
  stated: consistent.
* The row drops depart from SEL-5 as written (drop inputs, keep rows) and from thyroid_discordant's keep; the fact
  that sets kepler apart exists (above) but no rule holds it. Not a third exception: no `Exception to` line.
* Issue 11 A would be a departure from SPLIT-8 with no rule permitting it; alerce_ztf_light_curve_classes (same leaf)
  had no keyed order with a measured shift.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Part 1: overlooked problems (confirmed)**

**1. The KOI mask of issue 8 lets in 145 false positives that only a DR24-era KOI backs (Must: SEL-5, under the curator's issue-6 instruction)**

* **Evidence**: 145 of the 1,069 shipped false positives (13.6%) match a KOI
  only in the Q1-Q17 DR24 or the cumulative table, and no KOI in the Q1-Q12 or Q1-Q16 table. Of these 145:
  * 128 carry a KOI number above 6251, the largest number in the Q1-Q16 table. Those are KOIs created from the DR24
    run.
  * 126 have another TCE of the star within 1% in period.

  The other classes are nearly all backed by the early tables: 3,586 of the 3,600 planet candidates match a Q1-Q12 or
  Q1-Q16 KOI, and 5 match only a later one.
* **Why this matters:** KSCI-19091 section 6.1 says the labels came from the cumulative table "downloaded on 13 Feb
  2015 ... after the Q1-Q12 and Q1-Q16 tables were closed". The DR24 KOIs were dispositioned by the Robovetter, and the
  record itself dates those dispositions to 2015-09, after the download. So a DR24-era KOI is not where the label of
  these TCEs came from. Their label source is as undocumented as that of the 5,109 that issue 8 dropped. They show the
  same profile: 126 of 145 sit next to a same-period sibling, the relation issue 8 judged to have most likely set the
  label. The DR24 Robovetter's own disposition of such a KOI applies exactly that period rule (Coughlin et al. 2016,
  section 3.3.1).
* **The claims this corrects:**
  * The definition's bullet says the 463 false positives with a sibling within 1% are "all backed by a KOI
    disposition", and the record calls them TCERT's own dispositions. Only about 337 are backed by a Q1-Q12 or Q1-Q16
    KOI.
  * Issue 9 says every false positive is a KOI of the vetting.
* **A second problem with the same cause:** the mask reads the live cumulative table. A later download can change
  which false positives ship. The three other KOI tables are closed.
* **Options:**
  * A. Keep as is: 4,988 rows. No change, but the rule of issue 8 is applied only in part.
  * B. Back a false positive only by the Q1-Q12 and Q1-Q16 tables, which are closed: about 145 more false positives
    go (1,069 to about 924). This applies issue 8's own reasoning and removes the dependence on a live table. The
    false-positive class shrinks to about 19% of the rows. Each test fold keeps about 300 false positives, well above
    90.
  * C. Keep the later tables, but drop the backed rows whose only backing KOI number is above 6251: the same 128 of
    the 145. It is finer, but still reads the live table.
* **Recommendation:** B. One question for the mediator first: did the cumulative table of 2015-02-13 already hold
  dispositions for DR24-numbered KOIs? The archive's KOI activity history would answer it. If it did, A stands.
* **Reflection:** the evidence was missing. The mask was built from all four tables, and nobody split the backing by
  table or by KOI number. The rule was fine; its implementation was wider than its reason.

**2. A stale number in the definition's number-format note (quality, LEAK-13 documentation)**

* **What the note says:** "The number format alone ... ROC AUC 0.929 (leak probe 17, before the rule-made drop)".
* **What the shipped rows give:** the leak probe today gives 0.963 for the format alone. On the shipped rows I get:
  * decimals alone: macro AUC 0.959;
  * values alone: log loss 0.2109, macro AUC 0.9854;
  * values plus decimals: 0.2139 / 0.9849;
  * values plus significant digits: 0.2133 / 0.9854.
* **Verdict:** the format adds nothing beyond the values, so the note's conclusion ("No class-dependent recording")
  holds. Only the figure is stale and needs the current numbers.
* **Reflection:** the figure was dated and never refreshed after four row drops.
* **Recommendation:** restate the note with the shipped-row numbers. No change to the task.

**3. The record's "untuned LightGBM" is an overfit setting (evidence reading, TP-4)**

* **The setting:** every LightGBM figure in issues 5 to 9 (0.1778, 0.3133, the "0.313 vs depth-3 tree 0.317" in
  issues 8 and 9) comes from `common.cv`: 400 trees at learning rate 0.05.
* **What it gives on the same folds**: 400 trees at 0.05 give log loss 0.2881; LightGBM's default
  gives 0.2112. The record's own logistic regression gives 0.214, and its random forest 0.197.
* **Effect:** the depth-3 tree only looks level with a weak model. Against a well-set model it is clearly behind
  (0.317 against 0.21). This supports issue 8 and the TP-4 reading, but the record's table presents a straw model as
  "LightGBM".
* **Recommendation:** where the record and the definition compare a shallow tree or a rule with "LightGBM", restate
  them against the default setting or the task probe's random forest.
* **Reflection:** evidence misread. The answer even says the model is overconfident, but the number still went in.

**Gaps I looked at and found sound**

* **Issue 6's class-conditional drop.** By dropping only the NTP rows in the rule regions, it creates zones where NTP
  is absent by construction. Before the drop, the source had 64.5% NTP in the feature-defined regions (MES ratio,
  shipped `boot_fap` over 1e-11, RR Lyrae window). Today it is sound, because the later drops emptied those regions:
  * only 25 shipped rows sit there (20 AFP, 5 PC); the shipped model gives them P(NTP) = 0.001;
  * 255 shipped PC and AFP have no DR25 match, a condition no shipped NTP may have; this is not a feature;
  * dropping the regions for every class (C') changes nothing material: LightGBM 0.2179 against 0.2112, logistic
    regression 0.2154 against 0.2208;
  * the shipped model still gives the 1,860 dropped rule-made NTP a mean P(NTP) of 0.83, so the 319 kept NTP stand
    for the class.
* **Sky position.** `ra` and `dec` are features, and contaminators cluster on the sky. A kNN on ra/dec alone scores
  log loss 0.729 at k=100 against 0.741 for the class prior (macro AUC 0.60). Dropping ra/dec leaves LightGBM at
  0.2113. No spatial leak across the star split.
* **The dropped false positives under the shipped model.** It calls 31% of the 5,109 no-KOI false positives and 22%
  of the 2,391 twin false positives non-transiting. That shows the task's population shift, which the `Selection Bias`
  marker and the approximate fit already state. It is not a new defect.
* **Exact copies:** none (leak probe). **Group gap:** 0.000 (group probe).

**Part 2: the decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| 1 D: drop the 1,389 rows two rules fixed in full, inputs kept | Andrej 12-01 | SEL-5 says to drop the rule's inputs, not the rows | stage rebuild | 1,389 (1,193 radius + 215 period, overlap 19) / 1,389 (1,027 AFP, 362 NTP) | stands: dropping the rows is stricter than the text, and the inputs (radius, period) are core physics a vetter reads | SEL-5 |
| 2 c: `context="none"`, four sibling summaries over all 20,367 TCEs | Andrej 12-09 | the summaries could carry label information | code read: the summaries are computed before any label filter | not re-run | stands | LEAK-10, CLEAN-6 |
| 3 B: `Selection Bias` marker | Andrej 12-01 | the drops since have made it larger | class mix 72/21/6 shipped; the Autovetter calls 78% of the unlabelled TCEs NTP | n/a | stands (stronger now) | selection marker |
| 4 d: pre-mission KIC in place of the stellar block | Andrej 12-09 | the KIC values still separate follow-up stars | not re-run (first round: 0.721, within a class 0.57-0.61, as brightness alone) | n/a | stands | LEAK-10 |
| 5 C: drop the 2,391 false positives with a cross-star twin | Andrej 12-12 | group by family instead | stage rebuild | 2,391 / 2,391; 0.1% of test TCEs with a twin in training | stands | LEAK-42, SEL-5 |
| 6: drop the 1,860 rule-made NTP labels only (row D) | Andrej 12-09 (option D written by the AI) | a class-conditional drop teaches "never NTP" in the rule regions; drop the whole regions instead | C' against D; P(NTP) in the regions | 1,860 / 1,860; LightGBM 0.2112 (D) vs 0.2179 (C'); logistic regression 0.2208 vs 0.2154; 25 shipped rows in the regions | stands (by the later drops; C' is an equal alternative at no cost) | SEL-5 |
| 7 A: three classes with 319 NTP | Andrej 12-12 | a small, unrepresentative class | shipped model on the 1,860 dropped NTP: mean P(NTP) 0.83 | ≥90 per fold / reproduced | stands | TP-2, MET |
| 8 C: drop false positives no KOI backs (5,109) | Andrej 12-12 | the KOI mask is wider than its reason | backing by table and KOI number | 5,109 / 5,109; but 145 kept false positives are backed only by DR24 or cumulative KOIs (128 numbered above 6251, 126 with a same-period sibling) | **weakened** | SEL-5 (issue-6 instruction) |
| 9 A: three classes, not two | Andrej 12-12 | NTP is a different population (non-KOIs) | class-by-KOI table | 3,586/3,600 PC and 924/1,069 AFP backed by early KOIs (record: "every false positive is a KOI") | stands; the premise is off by 145 rows | MET, USE |
| Metric: fallback `log_loss` | Andrej 12-12 | ROC AUC (Shallue and Vanderburg) | none needed | n/a | stands | MET-6/7/8 |
| Split: grouped by `kepid`, 3 x 3 | Andrej 12-12 | spatial or family leakage | kNN on ra/dec; twins | 0.729 vs prior 0.741; twins 0.1% | stands | SPLIT, LEAK-42 |
| Unargued: number-format note "no class-dependent recording" | builder 11-27 | format alone 0.963 | values vs values+format | 0.2109 vs 0.2139 / 0.2133 | stands (figure stale) | LEAK-13 |
| Unargued: UNK dropped; 74 "bad TCEs" out | builder | none | n/a | n/a | stands | |
| Unargued: KOI tolerances (0.1%, 6 h) and twin tolerances (0.01%, 2 h) | builder | the tolerances are arbitrary | not re-tuned; see the table finding above | n/a | stands | |
| Unargued: `fit="approximate"` | builder | n/a | n/a | n/a | stands | USE-8 |

**Decision 8 (weakened)**

* **The decision:** drop every labelled false positive that matches no KOI in any of the four tables.
* **The evidence it rests on:**
  * the labels are TCERT's Q1-Q12 and Q1-Q16 dispositions (KSCI-19091 section 6.1);
  * 5,109 false positives match no KOI, 4,987 of them next to a same-period sibling.
* **The case against:** the mask's own reason (the label comes from TCERT's early KOI dispositions) excludes the DR24
  and cumulative-only matches too. 145 shipped false positives rest only on those tables, and 128 of them are DR24-era
  KOIs whose dispositions postdate the label download. They are the same kind of row as the 5,109 (126 of 145 with a
  same-period sibling). The mask also reads a live table.
* **Options:** A keep (as decided); B early tables only (about 924 false positives); C drop the KOIs numbered above
  6251 (128). Pro and con are in Part 1, finding 1.
* **Recommendation:** B, after the mediator confirms the cumulative table of 2015-02-13 held no dispositions for
  DR24-numbered KOIs.
* **Reflection:** the evidence was missing (the backing was never split by table). Issue 9's premise ("every false
  positive is a KOI" of the vetting) inherited the gap.

**Summary**

Nothing invalidates the task. The class-conditional NTP drop of issue 6, which could have taught the inverse of the
source's rule, is now harmless (25 rows). One decision is weakened: issue 8's KOI mask is wider than its reason, with
145 false positives backed only by DR24-era or cumulative KOIs, 126 of them next to a same-period sibling. Two text
fixes: the stale number-format figure (now 0.963, adds nothing over the values) and the overfit "untuned LightGBM"
baseline (0.288 against the default's 0.211) behind the tree comparisons.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

Position: **ship, after text fixes and one scoped row check (point 2).** The panel found no leak among the 82 columns
(column auditor) and no decision that a measurement refutes. It found one implementation gap in issue 8, and the
rest is text.

**Opening brief**

**1. The four row drops (issues 1 D, 5 C, 6, 8 C) rest on documented label provenance. Thyroid is a different case.**

* **Claim.** Each drop removes rows whose label a documented route set, or most likely set. The inputs stay. The
  shipped labels are the vetters' own dispositions.
* **Evidence.**
  * KSCI-19091 section 6.1 names the cumulative KOI table as the PC/AFP source.
  * Section 6.2 says the set took in "a sufficient number of examples of TCEs with periods close to those of other
    TCEs on the same target". That is the same-period route of the 5,109 (4,987 of them have a sibling within 1%).
  * The devil's advocate rebuilt every stage exactly (1,389 / 1,860 / 2,391 / 5,109).
  * He rates 1, 5 and 6 as standing and 8 as weakened only in scope (point 2).
* **Rule.** SEL-5 (Must). LEAK-14 (Must): a class from a separate source goes once the paper confirms it, and section
  6.2 is that confirmation for the subset.
* **Against the precedent checker's tension.** Thyroid_discordant kept all rows because its possible rule would cover
  every label and cannot be split row by row. A drop there means retirement. Kepler's suspect rows can be found one
  by one, and the documented source backs the remaining ones. The remedy ladder therefore allows fixing the
  definition here, and only exclusion there. The two decisions are consistent.
* **Concession.** The stance is now a standing rule that no file holds. I agree with the precedent checker's option a:
  write a SEL-5 branch for partial, row-identifiable rule labels, with kepler as its case. That is a rule-text change
  and leaves the decisions as they are.

**2. Issue 8's KOI mask is wider than its reason for 145 false positives. Date them; don't reopen the decision.**

* **Concession.** The finding holds:
  * 145 of the 1,069 shipped AFP are backed only by the DR24 or cumulative table;
  * 128 of them have a KOI number above 6,251;
  * 126 have a same-period sibling (devil's advocate; claim auditor, finding 1);
  * the mask also reads a live table.
* **What follows.** The decision's own reason (labels from TCERT's early KOI dispositions) applies to these rows too.
  So this is an implementation fix within 8 C, not a reversal.
* **Mildest remedy, in order.**
  1. The claim auditor's option c: read the KOI vetting or delivery date from the archive and keep a later-table KOI
     only if it existed by 2015-02-13. That settles the fact (EV-1).
  2. If no date can be found, option B: back the mask by the closed Q1-Q12 and Q1-Q16 tables only. AFP go from 1,069
     to about 924, still about 300 per test fold. This also removes the dependence on the live table.
* **Rule.** SEL-5 / LEAK-14, as in point 1. Facts first: principles, "How to decide" step 1.
* **Issue 9 A is unaffected.** After either remedy every false positive is still an early KOI. The premise "every
  false positive is a KOI" becomes exact.

**3. The task gamer's exploit is the one the definition already rules out (context `none`, star split)**

* **Evidence.** The exploit compares `tce_count_on_star` with the kit rows on each star, counted over train plus test.
  It gains 0.0058 log loss (0.2878 to 0.2820, 9 of 9 splits).
* **Why the protocol excludes it.** The split holds out whole stars, so a test star's other shipped rows are all test
  rows. Counting them means reading other test rows. The definition forbids that: `context="none"`, with the definition's
  row-context note: "a model reads one TCE at a time ... so it cannot count a test star's shipped TCEs
  against `tce_count_on_star`".
* **The measured size is smaller than in the first round.** The first panel measured 0.022. The gamer's own run
  without the sibling columns gives 0.023, which shows that the summaries of issue 2 c absorb most of it.
* **Rule.** SPLIT-23 (Must): the use case decides what one prediction is and what is known about a new group. LEAK-6
  (Must): measure first. Issue 2's decision, "fix through the split, no transduction", is applied as written.
* **The gamer's fix would break a Must.** Shipping all 15,737 rows brings back the rule-made labels that SEL-5 and
  LEAK-14 removed. Sampling whole stars would cost PCs and leaves the UNK-sibling remainder, which the gamer did not
  measure.
* **Remedy.** Restate the note with the new size (0.0058). Nothing else.

**4. The star split (`L-FILL.unit`, `RetrospectiveFillIn`) stands. The KOI-number order is not a time order of the task.**

* **Concession.** The time-basis sentence "the table cannot key" them is false. `KOI_FILES` keys 4,680 of 4,988 rows
  (split auditor). The sentence needs rewriting.
* **Why the leaf still holds.**
  * **One moment for the features.** Every feature comes from one DR24 run (Q1-Q17). The use case classifies the
    TCEs of that same run. The UNK rows' features are not later; only their vetting is. The split auditor's own limit
    says so: "the measured shift is detection era (fainter, later signals), not pipeline drift".
  * **The key exists only through the outcome.** A KOI number is issued only when a TCE is promoted to a KOI, which
    is a triage outcome. 298 of 319 NTP and 3,753 of 4,630 UNK have no number. SPLIT-32: "A time recoverable only
    through the outcome does not count". SPLIT-22 requires the order to be checked against something independent,
    and the dated KOI tables only restate the same promotion sequence.
  * **The temporal option fails the class floor.** Option A's test windows hold 2 and 18 NTP. The declared split
    needs at least 90 per class per test fold, so the third class would go unscored (TP-5, Must, in the unit the task
    is scored on).
* **Where the shift belongs.** Rising AFP share and a 0.42 newest window come from signal strength, the same
  population shift that `Selection Bias` (issue 3 B) and `fit="approximate"` already name.
* **Remedy.** Rewrite the time basis: an order by KOI number exists, it is outcome-derived and keys only promoted
  TCEs, and it shows the strength shift with the split auditor's numbers. This is a weighing call at most (Should
  against Should). Option A does not fix it.

**5. Issues 2 c and 4 d stand on fresh evidence**

* **Issue 2 c** (`context="none"` with sibling summaries over all 20,367 TCEs):
  * the column auditor confirms the summaries are computed before any row filter;
  * the blind reviewer's open question on this is thereby answered;
  * the precedent checker finds the departure from the `all_rows` precedents "with a stated reason" (SPLIT-23; LEAK-28
    does not apply, because no summary reads a label).
* **Issue 4 d** (the KIC in place of the stellar block):
  * the follow-up spectroscopy went to KOI hosts, so to the outcome (LEAK-10, Must);
  * the column auditor finds the KIC's missingness was set before launch, not by the outcome;
  * the devil's advocate rates it as standing;
  * the precedent checker calls it the repair-before-drop remedy.

**6. Three classes and `log_loss` (issues 6, 7 A, 9 A; metric) stand**

* **Issue 6.** The class-conditional NTP drop costs nothing against dropping the whole region:
  * LightGBM 0.2112 (D) against 0.2179 (C');
  * only 25 shipped rows sit in the regions;
  * 9 rows have `boot_fap` above 1e-11, none of them NTP (devil's advocate; precedent checker).
* **Issues 7 A and 9 A.**
  * The shipped model gives the 1,860 dropped NTP a mean P(NTP) of 0.83, so the 319 kept NTP stand for the vetters'
    class.
  * At least 98 NTP per test fold (TP-5).
  * The three classes are the source's own (Autovetter).
* **Metric.** `log_loss` is MET-8's proper fallback; the source reports threshold metrics only.
* **The practitioner's preference.** He would score PC against the rest (ROC AUC, as in Shallue and Vanderburg). That
  re-targets the task, which a weighing alone does not require. He calls the metric "partly" fitting, not failing.

**7. The practitioner's population finding is a fit-note correction, not a reversal**

* **Facts.** 94% of the shipped rows are KOIs and 72% are PC.
* **The transfer figure.** The 0.631 against 0.115 scores the shipped model on the 10,749 labels the curator judged
  rule-made, and the practitioner himself says it "measures distribution shift, not a claim that the drops were
  wrong". The PC ranking transfers (ROC AUC 0.994).
* **Rule.** USE-8 (Must): the fit is already `approximate` and the `Selection Bias` marker is set (issue 3 B, stronger
  now).
* **Remedy.** The mildest is the practitioner's own option B, which he recommends: restate the use case, fit reason
  and split text as KOI-stage vetting of the earlier campaigns, with the 94% / 72% figures and the transfer numbers.
* **PROV-7.** The overlap with `kepler_koi_disposition` stays deferred to the day that record is added. It has no
  folder, so nothing collides now.

**Text fixes (no decision; one list for the editor)**

* Number-format note: 0.929 becomes 0.963. Format adds nothing over the values (0.2109 against 0.2139).
* "Untuned LightGBM" figures: restate against the default setting (0.211) or the forest (0.197). This strengthens
  issue 8's TP-4 reading: the depth-3 tree at 0.317 is clearly behind.
* Twin share: 0.1% becomes 0.27%.
* The row-context note: the 0.0058 size (point 3).
* The time-basis sentence (point 4).
* The fit text (point 7).
* The codebook "percent" wording of `tce_fwm_stat` and `tce_bin_oedp_stat`.
* Quality option (P7, cheap and safe): drop `tce_fwm_sra`/`tce_fwm_sdec` and their errors. They copy `ra`/`dec` to
  SD 0.003 deg (column auditor). It is the curator's call; a keep is harmless.

**Rebuttal to the critic**

The critic argues no reversal of any decision. On rows, columns and text the two briefs largely agree. Real
disagreement remains only on the split (critic point 3) and on how to close the count channel (critic point 5).

**Points I concede**

* **Critic 1 (KOI-stage population; USE-8).** I concede the text rewrite (the domain practitioner's option B) with the
  transfer numbers. I also concede the earlier PROV-7 note: a sentence in `kepler_koi_disposition`'s record now costs
  nothing and decides nothing.
  * I dispute USE-9 as a reason to re-target. The three classes are the source's (Autovetter). A model trained on the
    shipped rows still ranks planet candidates well on the full labelled set (ROC AUC 0.994).
  * The 0.631 is scored against labels the curator judged rule-made, so it measures the population shift, which the
    `Selection Bias` marker already names. It does not show a defect.
* **Critic 2 (write the stance into SEL-5).** Same as my point 1: amend SEL-5, and the decisions stay.
* **Critic 4 (145 false positives).** Same as my point 2: date the KOIs first; else use the closed tables only
  (about 924 false positives). Issue 9's premise is fixed by that change.
* **Critic 6 (what the non-transiting class is).** I concede the `fit_reason` sentence. 7 A and 9 A stand, as the
  critic says.
* **Critic 7 (stale figures).** Conceded in full; these were already in my text-fix list.

**Critic 5 (the "cannot count" note): conceded in part, the remedy disputed**

* **Conceded.** The note says a model "cannot" count a test star's rows. That is a protocol rule, not a technical
  barrier, since the participant holds the test table. It should read "is not allowed to (`context="none"`)", and a
  `Potential leak, kept on purpose:` line should give the size, 0.0058, 9 of 9 splits.
* **Disputed: dropping `ra`/`dec` as the fix.**
  * The critic notes himself that it is untested whether the fix closes the channel.
  * The KIC values `kic_teff`, `kic_logg`, `kic_feh` and `kic_radius` are constant within a star and are four
    continuous floats, so they very likely still identify it.
  * Dropping two columns that a vetter does read would not then remove the channel (LEAK-7: the smallest fix that
    keeps valid signal).
  * The exploit uses rows outside the one-row context that SPLIT-23 (Must) fixes for one prediction, which is what
    issue 2 c decided ("no transduction").
* **What would settle it.** One test: does a star-identity key rebuilt from the KIC columns alone reproduce the gain?
  * If it does, keep the columns and write the note.
  * If it does not, dropping the four position columns costs nothing (0.2113 against 0.2112), and I would accept the
    drop.

**Critic 3 (re-split on KOI order): disputed**

I concede the false "cannot key" sentence and agree to a full SPLIT-32 run before the curator decides. I dispute that
SPLIT-8 forces a temporal split, for three reasons.

* **The key exists only for promoted TCEs.**
  * KOI numbers exist only for TCEs that became KOIs; 298 of 319 non-transiting and 3,753 of 4,630 unlabelled TCEs
    have none.
  * SPLIT-32 says "a time recoverable only through the outcome does not count", and SPLIT-22 asks for a check against
    an independent source, which the KOI tables are not.
  * Every feature comes from the one DR24 run. The use case fills in labels for that same run.
* **Option A cannot score the third class.** Its test windows hold 2 and 18 non-transiting rows, against the declared
  floor of 90 per class per fold (TP-5, Must). The critic's point 6 concedes this.
* **The gradient is a signal-strength shift.** The false-positive share rises with the KOI number because later KOIs
  are fainter. That is the population shift of critic point 1, already named by the `Selection Bias` marker and the
  approximate fit.

What follows: keep the star split and rewrite the time basis with the measured gradient. Option C (whole KOI-number
periods) is the reasonable alternative if the curator weighs the shift higher. This is a weighing call, not a fall.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

Position: **ship only after changes.** The task is real and nothing found makes it invalid. But four drops,
each reasonable on its own, have added up to a different task from the one the text describes. The split leaf was
reached by an untested answer. One decision (issue 8) is applied more widely than its own reason supports. And one
note claims that a channel is closed when it is open.

**1. The shipped rows are now KOI-stage vetting, not the run triage the use case names (USE-8 Must, USE-9 Should, USE-1 Must)**

* **Problem.** The drops of issues 1, 5, 6 and 8 took out 10,749 of the 15,737 labelled TCEs, and every one of them
  was a false positive or a non-transiting TCE. All 3,600 planet candidates stayed. In the shipped rows:
  * 4,681 of 4,988 rows (93.8%) are KOIs;
  * the class mix is 72% planet candidates, against 23% in the labelled set and 19% in the whole run (Autovetter);
  * median MES is 21.2, against 9.6 for the unlabelled TCEs;
  * median period is 8.7 d, against 1.5 d for the unlabelled TCEs.

  `log_loss` is the declared metric, so the benchmark scores a prior that no deployed vetter faces. The task gamer
  measured the same shift on its own: TCEs on multi-TCE stars are 74% AFP in the labelled set and 70% PC in the kit.
  The blind reviewer, reading only the table, flagged the row selection first ("include with changes"). The
  `Selection Bias` marker names the bias but gives no size.
* **Rules.** USE-8 (Must) requires the fit to say how closely the data mirrors the use case. `fit_reason` names the
  label sources but not that the population moved to the KOI stage. USE-9 (Should) asks whether the shipped data
  mirrors another use case better. It does: TCERT's KOI disposition, the task of the sibling
  `kepler_koi_disposition`.
* **Remedy, the mildest.** Rewrite `use_case`, `row`, `split` and `fit_reason` to name the KOI-dominated, PC-rich
  population, and state the transfer numbers next to the `Selection Bias` marker (domain practitioner's option B).
  Record the PROV-7 overlap in the sibling record now, not "on the day it is added", because the overlap is now 94%
  KOIs. This changes no rows. Restating the task as binary KOI vetting (option A) is the alternative if the curator
  prefers the fit to the source's three classes.

**2. The drops rest on a stance no rule holds, and "may have set" outruns thyroid_discordant (SEL-5 Must, LEAK-14 Must, TP-4 Must)**

* **Problem.** "No sample whose label a deterministic rule set or may have set" (CC 2026-12-09) decided four drops
  (1,389 + 1,860 + 2,391 + 5,109 rows). SEL-5 as written covers a different case: a rule that sets the label from
  shipped columns, with the remedy of dropping the rule's inputs and keeping the rows. Its Cases table has no partial
  case. Issue 8's 5,109 rows were dropped on "may have set", which is a provenance argument, not a rule test:
  * kepler: the best rule on the Robovetter thresholds scores 0.250 against 0.120 for logistic regression (0.463
    after the drop);
  * thyroid_discordant (2026-11-12, Andrej, A: kept): the shallow trees score 0.83-0.87 against 0.975 for the
    forests, and that "may have" was kept.

  Source: precedent-checker, findings 1 and 2.
* **Effect.** The sibling `kepler_koi_disposition` has Robovetter (rule-tree) false-positive labels. Without a written
  rule, it will be decided ad hoc, either way.
* **Remedy.** Amend SEL-5 with the partial branch in the same change (principles, "Keeping the rules current").
  Proposed text: labels of a findable subset that no documented source backs and that a rule likely set go, and
  every input stays. Write the distinguishing fact against thyroid into the Cases row. This is not a call to undo
  the drops; it makes them a rule.

**3. The split leaf was reached by answering FILL.later "no" without testing it (SPLIT-36 Should, SPLIT-32 Should, SPLIT-8 Must)**

* **Problem.** `time_basis` says the two vetting campaigns are ones "the table cannot key, so the rows have no
  temporal order". This is untrue as written: the definition's own `KOI_FILES` key 4,680 of the 4,988 rows by KOI
  number.
  * The KOI number rises from table to table (Q1-Q12 1-4,914; Q1-Q16 4,920-6,251; DR24 6,312-7,551), with one
    stray.
  * The unlabelled TCEs sit late in that order (median KOI 6,791) or match no KOI (3,753 of 4,630).
  * Along the order, the false-positive share rises from 15% to 41% (chi-square p = 2e-67).

  Source: split auditor.
* **Effect.** Forward windows on the KOI number score 0.229 log loss against 0.171 for star-grouped folds on the same
  keyed rows. The newest window scores 0.421. The shipped folds test the early, bright KOIs.
* **Rule.** SPLIT-32 reads a shifting class share as not flat. Under SPLIT-8 (Must), a relation measured not flat is
  held out by time, or by a forced split with its reason.
* **Remedy.** Run the full SPLIT-32 test with the foundation model (the split auditor ran LightGBM only, a partial
  reading). Then the curator chooses between:
  * A: windows on the KOI number;
  * C: whole KOI-number periods, which keeps more non-transiting rows scorable;
  * a forced star split with the measured gap written down.

  Whatever the choice, the sentence "cannot key" must go.
* **Caveat.** The KOI number dates first detection, not when the label was set. The 298 unkeyed non-transiting rows
  cannot be dated except through their label source. The test windows hold only 2 and 18 non-transiting rows, so
  this point interacts with point 6.

**4. Issue 8's KOI mask is wider than its reason: 145 false positives rest on later KOI tables only (SEL-5 Must, as the curator applied it)**

* **Problem.** The mask accepts a match in any of four KOI tables. The labels came from the cumulative table as
  downloaded on 2015-02-13 (KSCI-19091 section 6.1). 145 of the 1,069 shipped false positives match only a Q1-Q17
  DR24 or cumulative KOI:
  * 128 of them carry KOI numbers above 6,251, the largest number in the Q1-Q16 table;
  * 87% of them have a same-period sibling, against 37% of the false positives that the early tables back;
  * they are short (median period 2.47 d) and weak (median MES 19.8).

  This is the profile of the 5,109 rows that issue 8 dropped. Sources: devil's advocate; claim auditor. The mask also reads the live cumulative table, so a later download can change the rows.
* **Decision 8: weakened** (two independent reports agree). Issue 9's premise, "every false positive is a KOI of the
  vetting", inherits the gap. The definition's claim that the 463 sibling false positives are "all backed by a KOI
  disposition" holds only for about 337.
* **Remedy.** First, date the 145 KOIs with the archive's vetting date or delivery name. Keep a later-table KOI only
  if it predates 2015-02-13. If the date cannot be found, back the mask by the two closed tables only: the false
  positives go from 1,069 to about 924, still about 300 per test fold.

**5. The note says a model "cannot count a test star's shipped TCEs"; the kit allows it (LEAK-10 Must, SPLIT-23 Must)**

* **Problem.** Issue 2 c rests on `context="none"`. The note says that, as a result, a model cannot set the star's
  shipped TCEs against `tce_count_on_star`. But `ra`/`dec` identify each star exactly (4,040 pairs for 4,040 stars),
  and the participant holds the whole test table.
* **Effect.** The task gamer counted kit rows per star over train and test and compared the count with
  `tce_count_on_star` and `tce_plnt_num`. Log loss improved from 0.2878 to 0.2820, better on 9 of 9 splits (noise
  about ±0.0008). With the sibling columns dropped, the gain grows to 0.023. A deployed vetter does not have this
  information: it measures which siblings the curation dropped, and since issues 5 and 8 those drops depend on the
  label. Among multi-TCE stars, rows alone on their star in the kit are 69% AFP; rows with company are 4.9% AFP.
* **Known or new.** Issue 2 measured this channel at 0.022 on 14,348 rows, before the twin and KOI drops. The size
  has changed and the note now denies the channel, so it counts as new.
* **Remedy, the mildest.** Drop `ra`, `dec` and their near-copies `tce_fwm_sra`/`tce_fwm_sdec` with their errors.
  * The column auditor already recommends dropping the two `tce_fwm_*` columns as redundant.
  * The devil's advocate measured that dropping `ra`/`dec` costs nothing: 0.2113 against 0.2112.
  * Untested: whether the five KIC columns still identify a star once these four are gone.

  If they do, or if the curator keeps the columns, the note becomes a `Potential leak, kept on purpose:` line with
  0.0058 as the measured size.

**6. The non-transiting class now marks "not a KOI", and the temporal test barely scores it (TP-5 Must, MET-8 Should)**

* **Problem.** 298 of the 319 non-transiting rows match no KOI, while 100% of the false positives and 99.75% of the
  planet candidates do. The AFP/NTP boundary on the shipped rows is mostly KOI membership. That is the vetting's own
  outcome, and no shipped column holds it (claim auditor finding 3).
  * The 319 are what survived every rule region; none sits in the RR Lyrae window or the bootstrap tail (column
    auditor).
  * The domain practitioner acts on planet candidate or not.
  * Under a KOI-number split, the test windows would hold 2 and 18 non-transiting rows, below the TP-5 floor of 90
    per fold that the definition currently meets.
* **Decisions 7 A and 9 A stand as weighings,** but on a premise that point 4 corrects.
* **Remedy.** Add a sentence to `fit_reason`: the NTP class is TCERT's Q1-Q12 non-KOI calls outside the rule
  regions. Revisit three classes against two only if point 3 moves the split to KOI windows.

**7. Stale or misleading figures (quality, not a reason to exclude)**

* **Number-format note.** It says 0.929. The leak probe gives 0.963 today. The format adds nothing over the values
  (0.2109 against 0.2139): LEAK-13's conclusion holds, the number is stale.
* **Twin share.** "About 0.1% of the test TCEs have a twin in training" should read 0.27% (0.06-0.36% per fold).
* **"Untuned LightGBM".** The setting behind the record's tree-against-model comparisons (400 trees at learning
  rate 0.05) gives 0.288; LightGBM's default gives 0.211. The depth-3 tree (0.317) only looks close to a weak model.
  This supports issue 8, but restate the comparisons (TP-4).
* **Codebook wording.** `tce_fwm_stat` and `tce_bin_oedp_stat` are described as "percent", which the values do not
  match. `tce_rminmes` is abs(minMES)/MES.

Not argued: issues 1 D, 3 B, 4 d and 5 C, the metric, and star grouping as such. The reports found them sound, and I
have no evidence against them.

**Rebuttal to the advocate's opening brief**

**Advocate 1 (the four drops are documented provenance; thyroid is different): concede.** Both sides now ask for
the same SEL-5 branch for partial labels that can be found row by row, with kepler as its case. I do not ask for the
drops to be undone. The thyroid distinction (there, a drop would retire the whole dataset) can go into that Cases
row.

**Advocate 2 (the 145 KOIs: date them, then back the mask by the closed tables only): concede.** We agree on the
fact, the remedy and its order. Issue 9 A stands once the mask is exact.

**Advocate 3 (the protocol already excludes the kit-row exploit): dispute.**
* `context="none"` describes the intended model. It does not stop a participant. The participant holds the whole
  test table, and `ra`/`dec` name each star exactly. The note's sentence "it cannot count" is a claim about what the
  kit allows, and the task gamer refuted it: 9 of 9 splits improved.
* The size has changed. Issue 2 measured 0.022 on 14,348 rows; the kit gives 0.0058 today. Under the mediator's bar,
  a known exploit counts again when its measured size differs, so this is not settled.
* The advocate answers a remedy I did not ask for. I asked for neither all 15,737 rows nor whole-star sampling. I
  asked to drop `ra`/`dec` and their `tce_fwm_*` copies. Dropping `ra`/`dec` costs nothing (0.2113 against 0.2112,
  devil's advocate), and the advocate already agrees to drop the `tce_fwm_*` pair.
* Rule: LEAK-10 (Must) for what a deployed vetter has. LEAK-6 (Must) says measure first, and the measurement exists.
* Fallback, if the curator keeps the columns: a `Potential leak, kept on purpose:` line with 0.0058, not a sentence
  that denies the channel.

**Advocate 4 (the KOI order is outcome-derived, and option A fails TP-5): partly concede.**
* I concede that option A leaves 2 and 18 non-transiting rows in the test windows, which fails TP-5. I withdraw A.
* I dispute "outcome-derived" for the scored boundary. The key is outcome-derived only for the non-transiting class.
  Both planet candidates (99.75%) and false positives (100%) carry KOI numbers. So within PC against AFP, which holds
  most of the log loss (118 + 37 of the argmax errors), the order is independent of the label.
* Along that order the false-positive share rises from 15% to 41%. SPLIT-32 calls that not flat, and SPLIT-8 (Must)
  then asks for a time split or a forced split with its reason written down.
* What I ask is unchanged in substance: run the full SPLIT-32 test, then choose between option C (whole periods) and
  a forced star split with the measured gap (0.171 against 0.229, newest window 0.421) written into the time basis.
  This is a reopened weighing, not a text fix alone.

**Advocate 5 (issues 2 c and 4 d stand): concede.** I raised neither.

**Advocate 6 (issue 6, issues 7 A and 9 A, the metric): concede.** One sentence stays: `fit_reason` should say that
the non-transiting class is TCERT's Q1-Q12 non-KOI calls outside the rule regions.

**Advocate 7 (the population is a fit-text correction): concede the remedy** (option B, text only).
* I keep the transfer figures (0.631 against 0.115) in the text. USE-8 asks how closely the data mirrors the use
  case, and the marker alone gives no size.
* PROV-7: I concede that nothing collides now. A one-line overlap note in the sibling record (94% KOIs) is cheap and
  stops the screening's "other units" argument from going stale.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict**

The definition's claims hold almost everywhere. Every count I could recompute matches, the split holds stars out
whole, and the metric claim holds. One finding is new. The KOI mask, which keeps a false positive only where a KOI
backs it, also accepts KOIs from the two later tables (Q1-Q17 DR24 and the cumulative table, which is still updated).
145 of the 1,069 shipped false positives (13.6%) are backed only by those later tables. These 145 look like the 5,109
rows already dropped: 87% have a sibling within 1% in period, against 37% of the false positives that a Q1-Q12 or
Q1-Q16 KOI backs. So the claim that every remaining false positive is "backed by a KOI disposition" is weaker than
written for these 145. There is also one small wording error: the claim of a 0.1% twin share should read 0.3%.

**Claims table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1 | 4,988 TCEs on 4,040 stars; PC 3,600 / AFP 1,069 / NTP 319 | task_summary.row, comments | recount on the built frame | holds | 4,988 rows, 4,040 stars, same class counts | - |
| 2 | 3,392 single-TCE stars, 648 with 2 to 6; 29 multi-TCE stars carry two classes | grouping, accepted warning | recount | holds | 3,392 / 648, max 6, 29 mixed | SPLIT |
| 3 | Whole stars held out; 9 splits; at least 90 of each class per test fold | split, splits_comment | star overlap between train and test; class minimum per fold | holds | overlap 0; minimum per fold 90 to 117 | SPLIT, MET-2 |
| 4 | Metric: the source reports threshold metrics only, so the fallback is log_loss | metric reason | read KSCI-19091 section 8 | holds | Tables 2-4 give a confusion matrix, a confusion-rate matrix and error rates on out-of-bag predictions, with no chosen metric and no cost. Section 7 turns the votes into posterior class probabilities and uses them as fractional planet counts, which supports scoring probabilities | MET-6, MET-8 |
| 5 | The metric computes on every fold | MET-2 | prior and uniform predictions through `metrics.score` | holds | training-prior log loss 0.742 (the probe's dummy 0.742); uniform 1.099 | MET-2 |
| 6 | `tce_count_on_star` = the run's TCE count = the largest `tce_plnt_num`, for every star | comments | raw groupby | holds | True for all 12,669 stars and every shipped row | LEAK-10 |
| 7 | 4,630 UNK TCEs; 72% sit on stars with no labelled TCE; the Autovetter calls 78% of them NTP | time_basis, comments | raw table | holds | 71.5%, 78.0% | SEL |
| 8 | Median MES 21.2 shipped against 9.6 unlabelled | comments, selection | raw and shipped | holds | 21.19 / 9.62 | SEL |
| 9 | 825 shipped TCEs sit on a star with an unshipped TCE; 23.8% PC there against 81.8% elsewhere | comments, row context | recount | holds | 825; 23.8% / 81.8% | LEAK, context |
| 10 | 470 TCEs have a sibling within 1% in period: 463 FP, 7 PC | warning, comments | recount | holds | 470: 463 / 7 / 0 | - |
| 11 | ...and all 463 are "backed by a KOI disposition" | comments | which KOI table matches | partly holds | all 463 match some KOI, but 126 of them only in the later DR24 or cumulative table (see finding 1). The mask checks that a KOI exists, not that its disposition is false positive (the KOI files carry no disposition) | SEL-5, LEAK-10 |
| 12 | Sibling summaries missing on 2,692 TCEs of single-TCE stars | comments | count of NaN | holds | 2,692 | CLEAN-10 |
| 13 | KIC values missing for 217 stars / 265 TCEs | comments | count | holds | 265 rows, 217 stars | - |
| 14 | 109 quarter patterns among the shipped TCEs; 68% hold all 17 quarters | comments | count | holds | 109; 67.6% | - |
| 15 | 36 failed fits shipped; 39 zeros of `tce_bin_oedp_stat` on successful fits | comments | count | holds | 36; 39 | CLEAN-10 |
| 16 | No exact copies; no star repeats a planet number | comments | duplicates on the features; on (kepid, plnt_num) | holds | 0; 0 | DUP |
| 17 | 138 shipped TCEs in a cross-star family (96 PC, 42 NTP), 16 with a shipped twin | splits_comment, comments | families rebuilt with the definition's own algorithm over all 20,367 TCEs | holds | 138 (96 / 42 / 0 FP); 16 | LEAK-41 |
| 18 | "About 0.1% of the test TCEs have a twin in training" | splits_comment | share of test rows whose family has a training row, per fold | refuted (minor) | 0.06% to 0.36% per fold, mean 0.27%. Immaterial to the split | SPLIT |
| 19 | Sibling summaries help a row-only model | comments | LightGBM with and without the 4 summaries | holds | 0.288 / 0.323 log loss (without the count and planet number too: 0.333). Recorded: 0.3133 / 0.3731 untuned | - |
| 20 | Features are known at the prediction point | implied | read `_clean` | holds by construction | sibling, count and family features are computed over all run TCEs before any label filter; the KIC is pre-mission; KOI and DR25 values are only masks and are dropped | LEAK-10 |
| 21 | AFP labels are TCERT's KOI dispositions plus the contaminator match; the same-period relation is "most likely" the source of the dropped non-KOI FPs | comments | KSCI-19091 section 6 | holds as written | section 6.1: PC and AFP come from the cumulative KOI table downloaded on 13 Feb 2015, after Q1-Q12 and Q1-Q16 closed. Section 6.2: "including in the training set a sufficient number of examples of TCEs with periods close to those of other TCEs on the same target (these are common among the TCERT false positives)". No other AFP source is named | SEL-5 |

**Findings, ranked**

**1. 145 of the 1,069 shipped false positives are backed only by later KOI tables (validity, SEL-5 / LEAK-10)**

**Fact.** `_matches_koi` matches against the union of four KOI tables. The label document built the PC and AFP
labels from the cumulative table downloaded on 13 Feb 2015, "after the Q1-Q12 and Q1-Q16 tables were closed".

**What a Q1-Q12 or Q1-Q16 KOI backs.**

| Class | Any KOI table | Q1-Q12 or Q1-Q16 KOI |
|---|---|---|
| Planet candidates | 99.75% | 99.6% |
| False positives | 100% (by construction) | 924 of 1,069 (86.4%) |

**Profile of the 145 false positives backed only by the DR24 or cumulative table:**

| False positives backed by | Rows | Sibling within 1% in period | Median period | Median MES | Median depth |
|---|---|---|---|---|---|
| a DR24 or cumulative KOI only | 145 | 87% | 2.47 d | 19.8 | 285 ppm |
| a Q1-Q12 or Q1-Q16 KOI | 924 | 37% | 4.15 d | 29.6 | 459 ppm |

126 of the 463 false positives with a sibling within 1% are among the 145. These rows look like the 5,109 the
12-12 decision dropped: short, same-period, weaker.

**Why it matters.** The cumulative table is still updated. A DR24 KOI number given in the 2015-16 DR24 vetting, or a
DR25 KOI added to the cumulative table later, may have been created after the training label was set. In that case
the label came from elsewhere, most likely the same-period relation the earlier drop targets, and the KOI only
coincides with it.

**Untested.** The four KOI files hold no creation date or disposition. So I cannot tell which of the 145 KOIs existed
in the cumulative table on 13 Feb 2015.

**Mildest remedy, with options:**

| | Option | What it does | Cost or effect |
|---|---|---|---|
| a | Keep the mask, fix the claim | rewrite "all backed by a KOI disposition" to say that 145 FPs match only a DR24 or cumulative KOI, whose date relative to the label is unknown | wording only |
| b | Back the mask by the closed tables only | match FPs against the Q1-Q12 and Q1-Q16 tables only (the tables the label document names) | drops 145 rows; FP 1,069 to 924; the within-1% FPs fall from 463 to 337 |
| c | Date the KOIs | fetch `koi_vet_date` or the delivery name from the archive's DR24 and cumulative tables, and keep a later-table KOI only if it predates 2015-02-13 | settles the question; one more source query |

Recommendation: c if the archive gives the date; otherwise b, because it applies the reason of the 12-12 drop
consistently. The same check applies to the 9 PCs that match no KOI and the 6 to 7 PCs matched only by later tables.
They are tiny, and PCs were not masked.

**2. The twin share is 0.27%, not 0.1% (wording)**

`splits_comment` says about 0.1% of test TCEs have a twin in training. Measured: 0.06% to 0.36% per fold, mean 0.27%.
The figure is computed transitively through the definition's own families. The conclusion, that no family grouping
is needed, stands. Remedy: change the number.

**3. FP against NTP now follows KOI membership (note, not a leak)**

After the mask, 100% of false positives, 99.8% of planet candidates and 6.6% of non-transiting TCEs match a KOI. On
the shipped rows, the AFP/NTP boundary is largely "was promoted to KOI or not". This is the vetting's own outcome, and
it ships no column, so it is not a leak. Still, the `fit_reason` and the Selection Bias note might say that the FP
class is now selected on KOI status. No option needed beyond a sentence.

**Untested**

* Whether each matched KOI's disposition was FALSE POSITIVE. The KOI files hold only star, period and epoch, so a
  mismatch between the label and the KOI's own disposition (for example, a relabelled giant-radius PC, though those
  were dropped) cannot be seen.
* The 0.898 labelled-vs-unlabelled AUC and the 0.929 number-format AUC are dated "before the rule-made drop". I did
  not rerun them; they describe states that no longer ship.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

Verdict: **no leak among the 82 shipped columns; three cleaning or documentation points, none of them changes rows or
the split.** Read: the definition, the record's front matter and `## Comments`, the check and probe outputs, the
archive codebook (API_tce_columns) and KSCI-19091-001 sections 5-6.

**Files**

The release is one table (`q1_q17_dr24_tce`, 20,367 x 158), read whole. The three other sources (KIC values, DR25
bootstrap, four KOI tables) are read for the features or the row masks as `curation_comments` says, and the two masks
(`boot_fap_dr25`, `koi_match`) are dropped before the frame ships. The Autovetter's own attribute matrix (114 attributes,
KSCI-19091 table 1: `lppStatistic`, `minLongerShorterPeriodSignificance`, `maxEphemerisCorrelationAllStars`, the
odd/even fit ratios) is not a file of this release; the fit note already says most of these are missing. No file left
out without a reason.

**Column table**

Prediction point: the DR24 run is delivered with its DV fits and diagnostics; the vetting team classifies each TCE.
"Run" = a pipeline output of DR24, known at that point. Missing shares are among the 4,988 shipped rows (AFP / NTP / PC).

| column | meaning (codebook) | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| ra, dec | star position (deg) | yes, pre-mission | float, no missing | fine (sky region; split is by star) | - |
| tce_plnt_num | detection order of the TCE on its star | yes, run | int 1-6 | fine | - |
| tce_count_on_star | TCEs the run found on the star (all 20,367, labelled or not) | yes, run | int 1-7 | fine | LEAK-10 checked: not `tce_nkoi` |
| tce_num_transits | expected transits in the searched data | yes, run | float; 0 -> missing on 5 failed fits (0.1%) | fine | CLEAN-10 |
| tce_max_sngle_ev, tce_max_mult_ev | max SES, MES | yes, run | float | fine | - |
| tce_robstat | robust statistic | yes, run | float | fine (MES-ratio rule input; NTP of the region dropped) | - |
| tce_fwm_sra, tce_fwm_sdec (+err) | flux-weighted **absolute** RA (hours) / Dec (deg) of the transit source | yes, run | float; -1 err -> missing (1.6%) | **cleaning: near-copy of ra/dec** (finding 1) | CLEAN (redundant) |
| tce_fwm_srao, tce_fwm_sdeco (+err) | flux-weighted source offset from OOT centroid | yes, run | float; placeholders -> missing (1.2%) | fine | CLEAN-10 |
| tce_fwm_prao, tce_fwm_pdeco (+err) | flux-weighted centroid motion RA/Dec | yes, run | float; placeholders -> missing (1.4%) | fine | CLEAN-10 |
| tce_fwm_stat | flux-weighted offset significance | yes, run | float, 0.0025 to 7.4e6; -1 -> missing | fine; codebook says "percent", values are not (finding 3) | - |
| tce_dicco_* (mra, mdec, msky +err) | PRF difference-image offset from OOT centroid | yes, run | float; 0/-1 -> missing (1.7%; AFP 6.9%) | fine (pipeline did not compute; a vetter sees that too) | CLEAN-10 |
| tce_dikco_* (mra, mdec, msky +err) | PRF difference-image offset from KIC position | yes, run | as above (1.5%; AFP 6.4%) | fine | CLEAN-10 |
| tce_bin_oedp_stat | odd-even depth statistic | yes, run | float 0 to 35,350; 0 -> missing on failed fits | fine; the 39 zeros on good fits are the bottom of a continuous tail (next values 1.5e-30, 1.7e-26), deep high-MES signals, not a placeholder | - |
| tce_full_conv | transit fit converged | yes, run | int 0/1; 0 on exactly the 36 failed fits | fine (duplicates the failed-fit missing pattern, harmless) | - |
| tce_model_snr, tce_model_dof, tce_model_chisq | transit-fit SNR, dof, chi-square | yes, run | -1 -> missing on 36 failed fits | fine | CLEAN-10 |
| tce_time0bk (+err) | epoch of first transit, BKJD | yes, run | float; err 0 -> missing on failed fits | fine | - |
| tce_period (+err) | orbital period (d) | yes, run | float | fine (rule input; rule rows dropped) | - |
| tce_impact (+err) | impact parameter | yes, run | float, 0 to 1.0; 73 rows at exactly 0.1 (48 AFP), 34 at 1.0 | fine: fit boundary / stuck values are what the vetter sees | - |
| tce_duration, tce_ingress (+err) | transit and ingress duration (h) | yes, run | float; 239 rows with ingress > duration/2 (144 AFP) | fine: physically odd fits, reported as is | - |
| tce_depth (+err) | depth (ppm) | yes, run | float | fine | - |
| tce_ror (+err), tce_dor (+err), tce_incl (+err) | radius ratio, a/R*, inclination | yes, run (dimensionless, no stellar catalogue) | float; err 0 -> missing on failed fits; incl 90 on 91 rows | fine | - |
| tce_dof1, tce_dof2, tce_chisq1, tce_chisq2 | TPS chi-square discriminators and dof | yes, run | float/int, no placeholders found | fine (dof2 = transits - k, dof1 ~ 13 x dof2: redundant, harmless) | - |
| tce_mesmad, tce_minmes, tce_maxmes, tce_minmesd, tce_maxmesd | weak-secondary test | yes, run | float; not-computed rows -> missing (none shipped); one `tce_maxmes` = 0 (AFP, test otherwise computed) | fine | CLEAN-10 |
| tce_rmesmad, tce_rsnrmes, tce_rminmes | ratios MES/MAD, SNR/MES, abs(minMES)/MES | yes, run | float; negatives -> missing | fine (rsnrmes is the MES-ratio rule input) | - |
| tce_quarters | 17-bit string of quarters passed to TPS | yes, run | category, 109 levels (dtype probe: `numeric_levels`) | fine as a category; finding 2 (optional encoding) | CLEAN |
| boot_fap, boot_mesthresh, boot_mesmean, boot_messtd | bootstrap false-alarm rate and null-MES fit (8.x pipeline) | yes, run | -1 -> missing (15 rows) | fine; NTP truncated at 1e-11 by the row filter (inherent, below) | - |
| kic_teff, kic_logg, kic_feh, kic_radius | pre-mission KIC stellar values (Brown 2011) | yes, pre-mission | float; missing 5.3% (AFP 7.1, NTP 12.5, PC 4.1%): stars the KIC did not classify, set before launch, not by the outcome | fine | LEAK-10 checked |
| kic_planet_radius | tce_ror x kic_radius x 109.1 | yes | float; exact (max diff 0) | fine | - |
| sibling_nearest_period_log_ratio, sibling_nearest_period_ratio_offset, sibling_nearest_mes_ratio, siblings_within_1pct_period | the star's other TCEs of the run, over all 20,367 | yes, run (every TCE of the star is reported at delivery) | float/int; missing on single-TCE stars (54%) | fine | - |

Not shipped and checked: `kepid` is the group only; the Autovetter outputs, `tce_nkoi`, `tce_ioflag`, provenance codes,
the run's stellar block, DV links, constants, empty DR25 columns and `tce_time0`/`_err` are dropped with the reasons
`curation_comments` gives; I agree with each.

**Findings, ranked**

1. **`tce_fwm_sra` and `tce_fwm_sdec` (with their errors) are the star's sky position again** (cleaning, mild). They
   are the absolute RA (hours) and Dec of the flux-weighted transit source; `tce_fwm_sra*15 - ra` has median 0 and SD
   0.0035 deg, `tce_fwm_sdec - dec` median -0.000007, SD 0.0029 deg (4,909 rows). The diagnostic content
   is the offset, which `tce_fwm_srao`/`tce_fwm_sdeco` already carry. Not a leak (position is pre-mission). Options:
   (a) keep as published (a model sees ra/dec three ways); (b) drop the two absolute columns and their errors
   (recommended, the mildest cleaning: redundant copies of a kept feature, a vetter reads the offset).
2. **`tce_quarters` as a 109-level nominal category** (cleaning, optional). Its meaning is a set of 17 quarters; 68%
   hold all 17, the rest are sparse patterns (module-3 outage patterns such as 11111011101110111, late additions
   00011111111111111). A nominal encoding hides the count and the per-quarter structure. Options: (a) keep (recommended:
   it is the published value, `tce_num_transits` already carries the coverage); (b) add the number of quarters as a
   numeric column. The dtype probe's `numeric_levels` flag is answered: it is a bit string, not a number.
3. **Codebook wording does not fit two columns** (documentation). `tce_fwm_stat` is described as a significance "in
   percent" (100% = no offset) but ranges 0.0025 to 7.4e6 (median 10.1, AFP median 328); `tce_bin_oedp_stat` as a
   "percentage likelihood" but ranges 0 to 35,350. Both are shipped as published, which is right; the README should not
   repeat the percent reading. `tce_rminmes` is abs(minMES)/MES, not minMES/MES. No action on the data.

Inherent to the row filters (with the decision, not a new item): the NTP class is what survives the MES-ratio,
RR Lyrae and both-bootstraps filters, so no shipped NTP has `boot_fap` > 1e-11 (AFP 4, PC 5 do), lies in the MES-ratio
region (AFP 6) or the RR Lyrae window (none), and the NTP period tail stops at 147 days (PC to 551). The counts in the
holes are tiny (15 rows), so a model learns little from them, but the NTP class stands for the vetters' non-transiting
calls outside the rules' regions, not for all non-transiting TCEs. Proposed acceptance: a sentence in the fit note.

Checked and clean:
* Not-transit-like KOI route of the NTP labels (KSCI-19091 section 6.4: a KOI flagged not-transit-like without a
  secondary or centroid flag is NTP): only 21 of the 319 NTP match a KOI; 298 come from TCERT's Q1-Q12 "not KOI"
  visual calls. Among the 50 shipped NT-flagged KOIs the rule on today's flags gives NTP for 36, of which only 5 are
  NTP (31 AFP), so the archive's current flags do not reproduce the labels and the route sets at most ~21 labels. The
  centroid columns reproduce the centroid flag at AUC 0.92 (`tce_dikco_msky`) and the secondary columns the secondary
  flag at 0.86 (`tce_maxmes`), as expected of diagnostics the vetters read; no column carries the flag itself.
* Failed fits (36 rows; AFP 29) and centroid statistics not computed (AFP 5-7%) are missing by class, but the pipeline
  set them before vetting and a vetter sees the same gap: informative missingness, not outcome-caused.
* No proxy missing values left: no -1 in any numeric feature but one `tce_maxmesd` of -1.0 (a phase in days, valid),
  no zero dof, no -1 chi-square.
* No temporal order (RetrospectiveFillIn, one run), so the per-period missing check does not apply.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict: wrong (as declared). Star grouping is right; the claim that the rows have no time order is not.**

The star grouping is sound (see "What holds" below). The problem is the time basis. It says the labels "come from
two vetting campaigns ... that the table cannot key, so the rows have no temporal order". The KOI number does key
them: it is issued in sequence, it sits in files the definition already loads, and it checks against the dated KOI
tables. Ordered by KOI number, the relation is measured not flat. The unlabelled events that the use case
classifies sit at the late end of that order, beyond almost every shipped row. As a result the star-grouped test
folds stand for the early, bright KOIs and score about 25% better than a forward split.

**Tree walk (SPLIT-36)**

1. Collection type `Survey` (record tag). **[SUR.meets]**: the use case (Autovetter: classify the 4,630 unlabelled
   TCEs of the same run) falls inside what the survey covered, so it goes to the **Fill-in step**.
2. **[FILL.later]**: do the rows that lack the label lie later? **Yes**, by the KOI order:
   - Of the 4,630 `UNK` TCEs, 3,753 match no KOI and 781 match only a KOI that is new in DR24. 55 match a Q1-Q12
     KOI and 21 a Q1-Q16 KOI.
   - KOI-number quantiles of the matched `UNK` TCEs: 5%, 2,841; median, 6,791; 95%, 7,535. The shipped rows:
     5%, 239; median, 2,095; 95%, 5,943.
   - The label also arrives later: TCERT's DR24 vetting came after this table. That is the reading the
     question gives ("an audit ... that closes after the record → later").

   This leads to the **Order and windows step**.
3. **[ORDER.order]**: yes, as a rebuilt order (SPLIT-22). The KOI number (`kepoi_name`) is issued in sequence. It
   is checked against an independent dated source, the archive's closed KOI tables:

   | KOI table | KOIs new in it | Their KOI numbers (5%-95%) |
   |---|---|---|
   | Q1-Q12 | 4,852 | 1-4,914 (279-4,671) |
   | Q1-Q16 | 1,330 | 4,920-6,251 (4,986-6,184) |
   | Q1-Q17 DR24 | 1,375 | 2,459-7,620 (6,312-7,551) |
   | cumulative | 657 | 7,621-8,297 |

   The numbers rise with each table, with one stray (2,459). 4,680 of the 4,988 shipped rows carry a KOI number:
   - all 1,069 false positives (every one of them is KOI-backed since the KOI drop);
   - 3,591 of the 3,600 planet candidates;
   - 20 of the 319 non-transiting rows.

   The other 298 non-transiting rows are TCERT's Q1-Q12 "not KOIs". They can be dated only through their label's
   source, and that does not count (SPLIT-32).
4. **[ORDER.windows]**: yes. On the 4,680 keyed rows, three windows of about 780 rows cover the newest half of the
   KOI order. Each trains on 2,340, 3,120 and 3,900 earlier rows (75-83% of the rows up to its window). Each holds
   over 33 scored rows.
5. **[ORDER.small]**: no. The training side is over 2,500 units.

   The tree's leaf is **L-ORDER.windows** (temporal on the KOI number). The definition names
   **L-FILL.unit / `RetrospectiveFillIn`**. That is a different leaf, reached by answering FILL.later "no" without
   testing it. This is the finding for the curator.

**Measurements**

The class share moves along the KOI order. The keyed rows in sextiles of the KOI number:

| Sextile | KOI number | Planet candidate | False positive | Non-transiting |
|---|---|---|---|---|
| 0 | 1-667 | 665 | 115 | 0 |
| 1 | 668-1,397 | 632 | 148 | 0 |
| 2 | 1,398-2,095 | 654 | 126 | 1 |
| 3 | 2,096-2,872 | 661 | 118 | 0 |
| 4 | 2,876-4,240 | 538 | 240 | 2 |
| 5 | 4,241-8,067 | 441 | 322 | 18 |

The false-positive share rises from 15% to 41%, a factor of 2.7 (chi-square p = 2e-67). By SPLIT-32 that alone
reads **not flat**.

Stationary-relation test (SPLIT-32) on the newest three sextiles: the test half is drawn by whole stars, over 5
seeds. This is LightGBM only, with no TabPFN (no GPU run), so it is a partial reading:

| Period | Forward | Contemporaneous | Gap (SD) | Floor | Reading |
|---|---|---|---|---|---|
| 3 | 0.0888 | 0.0768 | +0.0120 (0.0042) | 0.0035 | not flat |
| 4 | 0.1740 | 0.1776 | -0.0036 (0.0207) | 0.0053 | flat |
| 5 | 0.4353 | 0.3814 | +0.0538 (0.0153) | 0.0060 | not flat |

KOI-number temporal split against the shipped split (LightGBM log loss):

| Split | Log loss |
|---|---|
| Shipped split (all 4,988 rows, 9 folds) | 0.163 (SD 0.010) |
| Star-grouped 3-fold, keyed rows only (3 seeds) | 0.171 (SD 0.016) |
| Temporal, mean of the 3 windows | 0.229 |
| Window 1 (KOI 2,095-2,872) | 0.092 |
| Window 2 (KOI 2,876-4,240) | 0.175 |
| Window 3 (KOI 4,241-8,067) | 0.421 |

The newest window, which is the closest to where the unlabelled events sit, scores 2.5 times the log loss of the
shipped folds.

**Problems, ranked**

1. **The time basis is wrong; the declared leaf is not the tree's leaf** (SPLIT-32, SPLIT-22, SPLIT-36, P4).
   - The KOI number gives a checked order, the unlabelled rows lie later in it, and the relation is measured not
     flat (class share and periods 3 and 5).
   - The shipped folds test the early, bright KOIs (median KOI 2,095), while the use case meets KOI numbers around
     6,800 and later, or no KOI at all.
   - The "Not tested: ... the drift from the bright, early-vetted labelled events to the faint unlabelled ones"
     clause names the shift but says it cannot be measured. Part of it can be measured.

   The score gap is 0.171 against 0.229 (+34%), and the newest window scores 0.42.

   Options for the curator:
   - **A. Re-split temporal on the KOI number (L-ORDER.windows)**: 3 windows over the newest half, star-disjoint
     (a test star's earlier rows leave training). The 298 unkeyed non-transiting rows (Q1-Q12 "not KOIs") stay
     training-only. They belong to the earliest campaign by the source's account, but that dating comes from
     their label source. The cost: the test windows hold only 2 and 18 non-transiting rows, so the third class is
     barely scored. The order key goes in `splits_comment` (a rebuilt order, not an input).
   - **B. Keep the star split** and rewrite the time basis as forced: "an order exists (KOI number), measured not
     flat, the forward step untested", with the numbers above. The tree does not allow this without a person's
     exception: a measured not-flat relation is held out only by whole periods (SPLIT-8).
   - **C. Hold out whole periods** (KOI-number bins or the three campaigns, stars kept within a period), a
     `ForcedGroupedFromTemporal`-like compromise. It keeps more non-transiting rows scorable but trains on later
     periods too.

   **Recommendation: A**, since the tree reaches it, the floor and window counts hold, and its newest window is
   the closest thing to the use case. If the curator wants the three classes scored evenly, C is second.
   - Before deciding, the full SPLIT-32 test with the foundation model should be run.
   - Also check whether the 126 false positives and 6 non-transiting rows that match only DR24-new KOIs were
     labelled before those KOIs existed (a question for the claim auditor; not tested here).
2. **The time basis's factual sentence is untrue as written.** "The labels come from two vetting campaigns ...
   that the table cannot key": the definition's own `KOI_FILES` key them for 4,680 of 4,988 rows. Whatever the
   split decision, this sentence needs rewording (writing; the mildest remedy).

**What holds**

- **The star group is a true id** (`kepid`, never a cluster):
  - the IID-vs-grouped gap is +0.0003 ROC AUC (group probe);
  - after the twin drop, cross-star twins in the test folds are 0.1%, per the definition;
  - the raw-order signal in the time probe (p = 8e-9) is the table sorted by `kepid` (same-star rows share a
    class), not time.
- **`context="none"`, one prediction per TCE**: consistent with the use case.
- **The same-time check**: no time unit other than the star carries labels.
- **SPLIT-33**: 3 folds x 3 repeats is right (training side > 2,500 rows).

**Limits**

- LightGBM only, untuned-regularised; no TabPFN or other foundation model (needed for a full SPLIT-32 reading).
- The KOI number dates first detection, not when the label was set. Every row's features are DR24 (Q1-Q17), so
  the measured shift is detection era (fainter, later signals), not pipeline drift. That is the shift the use
  case meets.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

**Verdict**

Fit: **approximate, and further from the declared use case than `fit_reason` says.** I am a Kepler TCERT vetter (or
the person running the Autovetter) facing a fresh pipeline run: every TCE of the run, most of them noise, variability
and eclipsing binaries. The shipped rows are no longer that population: 94% of them are KOIs (signals that already
passed TCERT's first triage), 72% are planet candidates, and the class that dominates a real run (non-transiting)
is 6%. The task the shipped data mirrors is the second vetting stage (a KOI: planet candidate or false positive?),
a real decision, but not the one `use_case` states, and the one the sibling `kepler_koi_disposition` targets.
Metric: **partly** (proper, but scores a three-way split where I act on one: planet candidate or not).

**Evidence (untuned LightGBM 300 trees, star-grouped 3-fold over all 15,737 labelled TCEs, 3 seeds averaged)**

| population | PC | AFP | NTP | PC share |
|---|---|---|---|---|
| all labelled (Autovetter training set) | 3,600 | 9,596 | 2,541 | 23% |
| shipped | 3,600 | 1,069 | 319 | 72% |
| Autovetter prediction, whole run (20,367) | 3,900 | 10,264 | 6,203 | 19% |
| Autovetter prediction, the 4,630 unlabelled | 293 | 726 | 3,611 | 6% |

* KOI match (the definition's own `_matches_koi`): shipped PC 3,591 / 3,600, AFP 1,069 / 1,069, NTP 21 / 319:
  **4,681 of 4,988 shipped rows (93.8%) are KOIs.** Of the unlabelled TCEs, 877 / 4,630 (19%) are.
* Shipped TCEs are strong and long: median MES 21.2 (dropped labelled 11.1, unlabelled 9.6); median period 8.7 days
  (dropped 1.67, unlabelled 1.52).
* Every planet candidate ships; all 10,749 dropped labelled rows are false positives or non-transiting.

Transfer test: a model trained on the shipped rows of the training stars, scored on the test stars.

| test rows | trained on | 3-class log loss | PC-vs-rest ROC AUC | PC-vs-rest log loss | mean p(PC) / PC share |
|---|---|---|---|---|---|
| shipped (4,988) | shipped | 0.250 | 0.985 | 0.208 | 0.74 / 0.72 |
| shipped (4,988) | all labelled | 0.207 | 0.984 | 0.173 | 0.72 / 0.72 |
| all labelled (15,737) | shipped | **0.631** | 0.994 | 0.260 | 0.28 / 0.23 |
| all labelled (15,737) | all labelled | 0.115 | 0.997 | 0.069 | 0.23 / 0.23 |
| labelled KOIs (6,567) | shipped | 0.572 | 0.984 | 0.418 | 0.62 / 0.55 |
| labelled KOIs (6,567) | all labelled | 0.202 | 0.990 | 0.160 | 0.55 / 0.55 |

Reading: the ranking of planet candidates survives the drops (ROC AUC 0.994), so the drops did not make the task
meaningless; but the probabilities a model learns on the shipped rows are wrong by a factor of five in log loss on
the population I face (0.631 against 0.115), and wrong even on the KOI stage (0.572 against 0.202: the dropped KOI
false positives, 1,714 of them, are not like the kept ones). Caveat: the dropped labels are the ones a rule set or
may have set; the comparison treats them as true, which is how the field treats bootstrap, MES-ratio and ephemeris
contaminator calls. It measures distribution shift, not a claim that the drops were wrong under the curator's rule.
On the shipped rows, AFP and NTP are rarely confused (25 of 4,988 rows by argmax); the error is PC against AFP
(118 PC called AFP, 37 AFP called PC).

**The five questions, as the vetter**

1. **Inputs at the prediction point.** Yes for what ships: the DV fit and diagnostics, the bootstrap, centroid and
   weak-secondary statistics, the star's other TCEs (I always compare a TCE to its siblings; the sibling summaries
   are what I read off the DV report) and pre-mission KIC values (I had Huber et al. 2014 photometric values for
   every star at DR24; the KIC is an older stand-in, acceptable, and it removes the follow-up leak). Missing that I
   always have: the light curve and the DV report plots (the CNN modality; the table is a summary, accepted), and the
   **cross-star ephemeris match** (is this period/epoch also seen on a neighbour?), which is a standard false-positive
   test (the KOI catalogues' `EC` flag). The definition uses it only to drop rows; as a feature it is absent, and
   the rows where it would matter are gone, so the test does not cover the contamination case at all.
2. **Target.** I act on planet candidate or not (follow-up, occurrence rates); AFP against NTP is a flag in the
   catalogue, not a decision. The three classes are the source's (Autovetter), fine, but the NTP class left (319, 298
   of them non-KOIs) is a residue of the class that dominates a real run, chosen for passing every rule, so it stands
   for neither the triage nor the KOI stage. A probability of PC is what I want.
3. **Row and test data.** One row = one TCE decision, held out by star: right unit and split (USE-10, cold start on
   new stars; 72% of the unlabelled TCEs are on unlabelled stars). But the test rows stand for KOIs of the earlier,
   bright vetting campaigns, not a run's TCEs: PC share 72% against 6% to 23%, MES 21 against 10.
4. **Would I use it?** As a ranker of KOIs, yes (ROC AUC 0.98-0.99). As a probability source for a run, no: trained
   on these rows it puts p(PC) 0.07 on average on the dropped labelled TCEs that are all non-planets, and its log
   loss on the real labelled population is 0.63. I would trust a model that saw the whole run's false-positive
   variety (the short-period, same-period variability TCEs, the contaminators), which this table no longer holds.
5. **Metric.** `log_loss` on three classes (MET-8 fallback) is proper and acceptable; it partly scores my decision:
   the third class carries little of it and the score depends heavily on the shipped prior. I would score
   PC-vs-not: binary log loss (MET-8), or ROC AUC as Shallue & Vanderburg 2018 did (they merged AFP and NTP into
   "not planet" on the same `av_training_set` labels and tuned on AUC, ranking TCEs for human inspection; MET-6:
   their precision/recall at 0.5 is no fixed decision). Partly.

**Gaps ranked (by how much they change the task)**

1. **The shipped rows are KOI-stage vetting, not run triage** (93.8% KOIs, 72% PC); `use_case`, `row` and `split`
   describe triage of "the threshold-crossing events of a pipeline run" and "stars whose signals were never vetted".
   `fit_reason` names the label sources but not that the population has moved to the KOI stage (USE-1, USE-8, USE-9).
2. **Probabilities do not transfer** to the population the use case names (3-class log loss 0.631 against 0.115;
   KOIs 0.572 against 0.202). Selection Bias marker is on; the magnitude is not stated anywhere.
3. **Overlap with `kepler_koi_disposition`** (record `TBD -> Yes`, KOI table, binary PC/FP vetting of KOIs): with 94%
   KOIs, this dataset is now close to the same task on an earlier KOI set (PROV-7: other release and labels, same
   decision).
4. **NTP class of 319 is a rule-filtered residue** (21 KOIs), unrepresentative of either stage.
5. Cross-star ephemeris match absent as an input although every vetter uses it (minor next to 1-3).

**Options for the curator (recommendation: B)**

* **A. Restate as KOI vetting:** keep only KOI-matched rows (4,681: PC 3,591, AFP 1,069, NTP 21), binary PC against
  false positive, `roc_auc` or binary `log_loss`; use case "TCERT decides whether a KOI is a planet candidate";
  then decide with `kepler_koi_disposition` which Kepler KOI task ships (PROV-7). Cleanest fit, but a near-duplicate
  of the sibling.
* **B. Keep the rows, correct the text (recommended):** rewrite `use_case`/`row`/`split`/`fit_reason` so the test
  stands for the KOI-dominated, PC-rich labelled set of the earlier campaigns (state 94% KOIs, PC 72% against 19% of
  the run, and the transfer numbers above); keep three classes and `log_loss` as decided; note the overlap in the
  sibling record. Smallest change, honest about the gap; the ranking task stays valid.
* **C. Keep as is:** the declared use case (run triage) is then not what the rows show; I would not sign the text.

**Sources**

* The definition (task_summary, curation_comments, metric).
* `curation/records/kepler_dr24_tce_vetting.md` (front matter, `## Comments`), `curation/records/kepler_koi_disposition.md`.
* Shallue & Vanderburg 2018, AJ 155, 94 (arXiv 1712.05044): `av_training_set` labels, UNK ignored, PC vs AFP+NTP,
  random 80/10/10 split, AUC, ranking for human vetting, "not ready to blindly classify TCEs to determine planet
  occurrence rates".
* Coughlin et al. 2016 (DR24 KOI catalogue, Robovetter flags NT/SS/CO/EC), from knowledge, not re-read.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: include with changes.** Real task, honest signal, but the table keeps a non-random, undocumented subset of
the source's labelled rows.

1. **Biased row selection.** All 3,600 PC kept; only 1,069 of 9,596 AFP (11%) and 319 of 2,541 NTP (13%). Class mix
   23/61/16 → 72/21/6. Every kept AFP has `tce_nkoi >= 1`; none of 5,199 AFP with `tce_nkoi = 0` kept. Within stars
   in the table, 656 AFP and 73 NTP dropped; kept negatives mostly `tce_plnt_num = 1`, higher MES. Rule not
   reconstructable from the table. Fix: all 15,737 labelled TCEs, or a written random sample of whole stars.
2. **Labels share information with features**: TCERT dispositions read the same DV diagnostics that are the top
   features (`tce_fwm_stat`, `tce_dikco_msky`, MES). That is vetting, not a leak; the description should say it.
3. **Engineered features**: `tce_count_on_star` equals the full DR24 count on every row (no selection leak);
   whether `sibling_*` use all TCEs on the star or only kept rows not verifiable; `kic_*` catalogue not named.
4. Preparation sensible (sentinels → NaN, `av_*` dropped); some legitimate diagnostics dropped (`wst_*`, albedo,
   ptemp statistics).
5. Split by `kepid` right; no duplicate rows.

LightGBM, kepid-grouped 3x3 CV:

| rows | accuracy | balanced accuracy | majority |
|---|---|---|---|
| prepared table | 0.959 | 0.927 | 0.722 |
| full labelled set (raw source columns) | 0.914 | 0.876 | 0.610 |
| prepared table, same raw columns | 0.943 | 0.897 | |

Not checked: the selection rule, sibling feature construction, stellar catalogue version, McCauliff 2015 full text.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict:** the task can be gamed only slightly as shipped (log loss 0.2878 to 0.2820, better on all 9 splits). The cause is the kit's label-dependent subsampling: a participant can count the kit rows on each star (via ra/dec) and compare that with the full-catalogue `tce_count_on_star`. If the full-table sibling columns are dropped as a fix, the same leak becomes about four times larger.

Honest baseline: untuned LightGBM (300 trees, lr 0.05) on `features()`, mean log loss **0.2878** (SD 0.025 over splits). Adding a random-number column gives means of 0.2871, 0.2886 and 0.2882, so the noise spread of the mean is about ±0.0008.

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Kit rows per star (from ra/dec, over train+test), `tce_count_on_star - kit rows`, and the gap between `tce_plnt_num` and the row's rank among kit rows on its star | 0.2878 | 0.2820 | 0.0058 mean (0.001 to 0.0135; positive on 9/9) | No: it measures which siblings the kit builder dropped, and the dropped ones are almost all non-PC | Ship every labelled TCE, or sample whole stars (all labelled TCEs of a star in or out) |
| 1b | Same leak with the five full-table sibling columns removed (`tce_count_on_star`, `sibling_*`) | 0.3291 | 0.3059 | 0.023 mean (0.012 to 0.036) | No | Removing those columns does not fix it. Fix the sampling. |

**Finding 1: dropped siblings give the label away**

How it happens: the kit holds all 3,600 PC TCEs of the DR24 autovetter training set (`av_training_set`), but only 1,069 of 9,596 AFP and 319 of 2,541 NTP. Which AFPs were kept depends on the star. 31% of AFPs on single-TCE stars were kept, against 2.5 to 10% on multi-TCE stars and 35% on stars that also have a PC. 19% of AFPs with `tce_plnt_num` 1 were kept, against at most 4% for higher numbers. The 4,630 UNK TCEs were all dropped.

Why it can be exploited:
- `tce_count_on_star` and the `sibling_*` columns are computed on the full 20,367-row table.
- ra/dec identify the star exactly (4,040 unique pairs, one per kepid).
- So "this star has more TCEs than kit rows" can be computed for every test row.
- Among multi-TCE stars, rows that are alone on their star in the kit are 69% AFP. Rows with company in the kit are 4.9% AFP.

The measured gain is modest because the full-table sibling columns already carry part of this. Drop them, which is the obvious fix, and the kit-row count is worth 0.023.

A deployed vetter sees every TCE the pipeline produced, not a subset thinned by vetting outcome, so this information does not exist at the prediction point.

Mildest fix: do not thin the AFP and NTP classes per TCE. Either keep all 15,737 labelled TCEs, or sample whole stars. A participant can still infer UNK siblings (labelled TCEs minus catalogue count) even with whole-star sampling; I did not measure that remainder.

**Flaw that changes the task for an honest model (not an exploit)**

The same subsampling changes the population:
- In the full labelled set, TCEs on multi-TCE stars are 74% AFP (eclipsing-binary stars that yield several TCEs).
- In the kit they are 70% PC.
- In grouped 3x3 CV on the source columns, `tce_count_on_star` lowers log loss by 0.010 to 0.015 on three random class-matched samples of the source, but by only 0.005 on the kit's rows.
- The kit is also harder: 0.322 without the count, against 0.281 to 0.304 for random samples of the same class sizes.

The benchmark therefore scores a population that no deployed vetter faces. The fix is the same as for finding 1.

**Attacks that found nothing**

- **Formats:** significant-digit distributions per column are the same across classes (for example `tce_mesmad`: 4 significant digits in 90.6% of AFP, 91.8% of NTP and 90.3% of PC). The apparent decimal-count differences are magnitude only.
- **Missing values:** NaN appears only where the source has the sentinels -1 or 0 (failed fits: 36 rows, of which 29 are AFP, from `tce_full_conv=0`). That is pipeline output a deployed model has, so it is signal. Rows with any NaN: AFP 56%, PC 58%.
- **Row order:** the label rate is flat across row deciles (PC 70 to 74%). kepid is not sorted.
- **Kit vs source values:** every value equals the source (`q1_q17_dr24_tce`) except the -1/0 sentinels mapped to NaN. The av_* columns (autovetter scores and predictions) were removed. `kic_*` differ from `tce_steff` (another stellar catalogue). `kic_planet_radius` is about `tce_prad`.
- **Ephemeris match across stars** (period ratio within 0.1% at 1, 2, 1/2, 3 or 1/3, within 1 degree): count alone gives 0.2889. Adding the training labels of the matched TCEs gives 0.2895. No gain.
- **Copies across the split:** none possible. Each star has one ra/dec, and the split holds out whole kepids.
- **Lookup in the public source:** works. ra/dec plus `tce_plnt_num` match the archive table exactly, and its `av_training_set` is the label. This is not a flaw of the task.
- **Web:** no known leak or "magic feature" threads for this table. Shallue & Vanderburg (2018) report some mislabeled PCs in `av_training_set` (EBs still labelled PC), which is label noise, not a leak.

**Not checked**

- The leak left from dropped UNK siblings under whole-star sampling.
- How `sibling_*` were computed exactly (they match the full table's TCE count; I did not recompute them).
- Train-vs-test adversarial validation, which is uninformative under a random grouped split.

Sources:
- [arXiv 1712.05044](https://arxiv.org/pdf/1712.05044)
- [Autovetter catalog KSCI-19091](https://exoplanetarchive.ipac.caltech.edu/docs/KSCI-19091-001.pdf)
- NASA Exoplanet Archive q1_q17_dr24_tce via TAP

</details>

<details><summary>Second round 2026-12-12: Precedents</summary>

**Verdict per decision**

| Decision (date, Andrej) | Verdict | Closest precedents |
|---|---|---|
| Rows whose label a rule set or may have set are dropped (12-01 issue 1 D; 12-09 issue 6; 12-12 issues 5 C and 8 C) | **departs without a written rule**: a new standing stance, so an amendment is due (finding 1) | SEL-5 (Must) and its Cases: account_debt_south_africa, central_international..._health_risk_prediction (NEWS2), audiology_diagnosis (2026-11-10, Andrej), sdss_mpajhu_bpt_class; biomechanical_orthopaedic_prediction |
| Issue 8 C: 5,109 false positives with no KOI behind them dropped as "may have set" | **departs, with a reason that exists but is not written down** (finding 2) | thyroid_discordant (2026-11-12, Andrej, A: kept as it is); LEAK-14 ("once the paper confirms it") |
| `Selection Bias` marker (12-01, issue 3 B), verdict stays Yes | consistent | lt_vehicle_loan_default_prediction (USE-8, 2026-11-05, Lennart: "we would want to use more but dont have it"); hepatitis_c_prediction, eryhemato_squamous_disease |
| Stellar block replaced by the pre-mission KIC (12-09, issue 4 d) | consistent | LEAK-10 timing fix (follow-up went to KOI hosts, so to the outcome). Remedy ladder: repair before drop (principles, "Tensions", repair against cleaning around damage). This is no LEAK-13/14/15 recording artefact, so `Class-dependent Recording` is not owed; the notes' "No class-dependent recording" covers the number format |
| `context="none"` plus four sibling summaries over all 20,367 run TCEs (12-09, issue 2 c) | departs from the `all_rows` precedents **with a stated reason** | SPLIT-23 cases protein_model_quality_rf_pcp, huesken_sirna_efficacy (2026-11-05, Lennart: "the context follows the use case, not the gain") and sat11_hand_algo_runtime. The fact that sets kepler apart is in the notes: the shipped group is a curated subset (unlabelled and dropped siblings missing). `all_rows` would let a model count the missing TCEs (825 TCEs, 23.8% against 81.8% candidates). The summaries rebuild the vetter's real context from the whole run. The unlabelled TCEs are known when the run is delivered, so they are not a timing leak |
| Twin false positives dropped (12-12, issue 5 C) | consistent with the stance of finding 1 and with LEAK-42's reporting duty | LEAK-42 verdict 1 or 2: the notes give the residue (138 TCEs in cross-star families; 0.1% of test TCEs have a twin in training) |
| Three classes kept with 319 non-transiting labels (12-12, issues 7 A and 9 A) | consistent | TP-5: at least 90 per test fold, far above parkinsons (2-3, retired) and musk (13, kept) |
| Metric `log_loss`, the fallback (12-12) | consistent | MET-6/MET-8; the source reports error rates only, like ljubljana_breast_cancer and gallstone_disease (2026-10-21, Lennart) |
| Split grouped by star, `L-FILL.unit`, 3 x 3 (12-12) | consistent | alerce_ztf_light_curve_classes, a survey of astronomical objects, the same leaf. Split tree, Survey: units the survey did not label, at the same time, go to the Fill-in step |

Checked and no finding: several of the drops take only one class out of a region (non-transiting TCEs in the
bootstrap, MES-ratio and RR Lyrae regions; only false positives in issues 5 and 8). This selects rows by their label,
which Andrej avoided in california_house_prices_2020 issue 5 (2026-11-11, B). Two facts set kepler apart. Here the
label itself is the suspect item, not a feature. And little of the effect is left in the shipped data: 9 rows have
`boot_fap` over 1e-11 (5 planet candidates, 4 false positives, 0 non-transiting) and none sits in the RR Lyrae window.
`siblings_within_1pct_period > 0` is 463 false positives and 7 candidates, but that relation is
physics (an eclipsing binary's primary and secondary), as the notes argue, not a residue of a drop.

**Finding 1: the "no rule-made labels" stance is a standing rule that no knowledge file holds**

1. **Should "no sample whose label a deterministic rule set (or may have set)" be written into SEL-5 as an amendment?**

   * **Problem:**
     - The stance decided four drops of this dataset: 1,389 rows (12-01), 1,860 (12-09), 2,391 (12-12) and 5,109
       (12-12), 10,749 of the 15,737 labelled TCEs. The CC of 2026-12-09 says: "We don't want any samples that are set
       by deterministic rules. This is a rule and you should follow it".
     - No rule in `knowledge-curation/` says this. SEL-5 (Must) covers a label that a rule assigns from shipped
       columns, and its remedy is the other way round: drop the rule's inputs, keep the rows, and test what the rest
       predicts. Its Cases table has no case where the rule labelled only part of the rows, and kepler appears in no
       knowledge file.
     - Kepler is not a breach of SEL-5: no shipped label is rule-made, and every input stays. The case does need a
       branch SEL-5 lacks. Here a documented rule set a part of the labels, and those rows can be found one by one.
       Principles, "Keeping the rules current": a curator's decision that becomes a standing rule goes into its
       topic's file in the same change.
     - Without the text, siblings will be decided ad hoc. kepler_koi_disposition (`TBD -> Yes`) takes its DR25
       dispositions from the Robovetter, a published decision tree. Under this stance most of its FALSE POSITIVE
       labels would go. litnet_2020_network_intrusion (`TBD -> 2nd Tier`) has attack labels from the authors' rules.
   * **Options:**

     | | Option | Pro | Con |
     |---|---|---|---|
     | a | Amend SEL-5 with a branch for partial rule labels: when a documented rule set only part of the labels and its rows can be found one by one, those rows go and every input stays; rows that cannot be told apart from them go too. Kepler becomes the Cases row. | matches what was done four times; siblings get the same answer | widens a Must; the phrase "may have set" needs a threshold (finding 2) |
     | b | A Cases row under SEL-5 only (a precedent, no new text) | small change | a precedent is weaker than an amendment (principles, maintenance order), and the CC itself calls it a rule |
     | c | Leave it unwritten | no change | the next curator applies SEL-5 as written (drop the inputs) and decides the sibling the other way |

   * **Recommendation:** a, with the threshold of finding 2 in the same text.

   [^1]: **SEL-5** (Must; narrows SEL-3), selection.md. Principles: "Exceptions and amendments", "Keeping the rules
     current".

**Finding 2: "may have set" (issue 8 C) against thyroid_discordant**

**Consistency check (AI, 2026-12-12):** your call on kepler issue 8 (5,109 false positives dropped because a rule
"most likely" set their label) differs from thyroid_discordant (2026-11-12, Andrej, A). There the label may be the
output of the Garvan expert system's threshold rules on the shipped tests (an unverified reading), and all rows
were kept because the shallow trees stay far below the forests (ROC AUC 0.833-0.871 against 0.975). In kepler the
rule test also falls far short: the best rule on the published Robovetter thresholds scores 0.250 log loss (0.463
after the drop) against 0.120 for logistic regression. LEAK-14 drops rows from a separate label source only "once
the paper confirms it", and here no document names the source. What sets kepler apart?

* **Problem:**
  - The drop rests on provenance, not on a rule test. The 5,109 match no KOI of the four tables. A KOI disposition is
    the documented source of the false-positive labels (KSCI-19091 section 6.1). Section 6.2 says the training set
    took in TCEs with periods close to another TCE on the same star.
  - That reason is in the notes. The CC and the CHANGELOG call it "a rule set or may have set", which is SEL-5
    wording; thyroid's "may have" under the same rule was kept.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Record the distinguishing fact (the AI's guess): kepler's suspect labels are a subset you can find row by row, with no documented label source, while the documented source (TCERT's KOI dispositions) backs the rest. Thyroid's possible rule covers every label, so a drop would retire the dataset, and its source is the published UCI release. Write it into the SEL-5 amendment of finding 1 as "labels of a part of the rows that no documented source backs, and that a rule likely set, go". | keeps both decisions; gives the threshold that "may have set" lacks | widens SEL-5 further |
  | b | Treat kepler like thyroid: the 5,109 return (0.1778 log loss on 10,097 rows) | one reading of "may have set" | brings back labels with no traced source, which the curator chose against |
  | c | Reopen thyroid_discordant to match kepler | none: its labels cannot be split, so it would mean retiring it | contradicts the measured rule test |
  | d | Cite LEAK-14 instead (a separate label source), amended to "confirmed or untraceable" | names the mechanism (provenance) | amends a second Must |

* **Recommendation:** a.

[^2]: **SEL-5** (Must), **LEAK-14** (Must, leak_checks.md), **TP-4** (Must: `Trivial` and a rule's match need proof).

**Finding 3 (forward, for the sibling): overlap with kepler_koi_disposition**

After issue 8 C, 4,660 of the 4,988 shipped TCEs are KOIs (3,591 candidates match a KOI, 1,069 false positives
all do). The sibling record (`TBD -> Yes`, priority 3, not added, no review) argues PROV-7 from "other units, another
data release and other labels". The units now overlap far more than when it was screened. When the sibling is added,
it needs a PROV-6/PROV-7 statement against this definition, and the decision of finding 1 then applies to its
Robovetter labels. Nothing to decide on this record now.

**Drift and third exceptions**

- Andrej's decisions on rule-made labels: audiology_diagnosis retired as `Trivial` (11-10); biomechanical stays
  retired (11-10); thyroid_discordant kept as it is (11-12); kepler rows dropped (12-01 to 12-12).
- This is no drift in the strict sense: the first three are whole-label cases and kepler is a partial one. The
  partial case has no rule text, though, and the 12-12 "may have set" reaches past what thyroid needed. Findings 1
  and 2 cover this.
- No third exception of one kind: kepler records no `Exception to ...` line.

</details>

<details><summary>Third round 2026-12-13: Mediator</summary>

**Recommendation: ship after changes.** The binary KOI-vetting task is real and not trivial, and it is split
forward in KOI order. Four items go to the curator: the 44 false positives flagged by the ephemeris match, the
window count, the 103 Q1-Q16 centroid-flagged false positives, and the 30 false positives that no early disposition
backs. Two facts the debate had agreed on do not hold:

* The "15 radius-rule rows" are not the radius rule's rows. 142 shipped planet candidates also carry an early-table
  radius above 25 Earth radii, so the change both sides agreed to make now does not stand.
* "27 of the 44 carry no other flag" is wrong. The count is 15, and those 15 are where all the ephemeris-match drop
  effect sits.

Two experiments of the mediator: counts and flags on the shipped frame (4,527 rows), the archive KOI tables and
the column auditor's ephemeris match; and the effect of each candidate drop on the shipped protocol, the three
windows recomputed at N/6 rows as the definition would, LightGBM with defaults and random forest (500 trees),
3 seeds each.

**Contested facts, settled**

**F1. The ephemeris-match false positives: 44, of which 15 carry no other flag (not 27)**

* **Count.** 44 shipped false positives carry `koi_fpflag_ec` in the Q1-Q12 or Q1-Q16 table. No planet candidate
  carries it. 33 were last dispositioned in Q1-Q16 and 11 in Q1-Q12.
* **Other flags.** 29 of the 44 also carry a centroid, stellar-eclipse or not-transit-like flag. **15 carry only the
  ephemeris match** in both tables (16 when only the table that carries the flag is read).
* **Where the 27 came from.** The devil's advocate's 27 is the number of rows with a FALSE POSITIVE disposition in
  both tables. It is not a count of flags. The advocate's option C was built on it.
* **The 15 are the hard rows.** In the shipped windows (LightGBM defaults, seed 0, test rows):
  * the 6 ephemeris-only rows get a mean p(false positive) of **0.338**;
  * the 26 rows with another flag get **0.906**.

  For the 15, the match is the only recorded reason, and nothing in the features shows it. The other 29 are
  false positives the features already identify.

  | Rows | Count | LightGBM defaults | RF | ROC AUC | LightGBM by window (newest first) |
  |---|---|---|---|---|---|
  | shipped | 4,527 | 0.1691 | 0.1451 | 0.974 | 0.238, 0.175, 0.094 |
  | all 44 dropped | 4,483 | 0.1575 | 0.1372 | 0.974 | 0.203, 0.180, 0.090 |
  | the 15 with no other flag dropped | 4,512 | 0.1571 | 0.1392 | 0.975 | 0.200, 0.181, 0.091 |

* **Does issue 5's standard reach all 44? Yes.**
  * Issue 5's CC drops false positives "as labels the eclipsing-binary contaminator match set or may have set".
  * Its answer counted TCERT's own matches as the same rule ("TCERT's matches are rules too") and called the twin
    test "a lower bound of the rule's rows".
  * It dropped every twin false positive whatever other evidence it carried.
  * A row whose table records that the match fired is a row the match "may have set". The 29 with other flags are
    the case issue 5 already decided: which flag decided "cannot be told".
* **Also measured.** The Q1-Q6 and Q1-Q8 tables have no flag columns. So among the 505 false positives those two
  activities labelled, matches cannot be found. The 44 are a lower bound, as the twins were.

**F2. The 30 unbacked false positives, the radius rule, and the column auditor's 37**

* **The radius rule does not single out the 15.** 15 of the devil's advocate's 30 have an early-table `koi_prad`
  above 25. But the shipped **planet candidates** with an early-table radius above 25 are:
  * 142, by the largest early radius;
  * 124, by the newest early table;
  * 100, by the radius of the activity that last dispositioned them.

  On the same three readings only 15, 12 and 10 false positives whose last early disposition was CANDIDATE have
  one. Had KSCI-19091 §6.1 relabelled on an early-table radius, those 100-142 candidates would be false positives.
  So no early radius is the rule's radius, and the second SEL-5 fact ("a rule the source names would have set it")
  fails for the 15 as for the other 15.
* **The 30 today** (cumulative table): 20 FALSE POSITIVE, 8 CONFIRMED, 2 CANDIDATE. In the DR24 vetting: 13 FALSE
  POSITIVE, 16 CANDIDATE. None carries an ephemeris-match flag.
* **Their source.** The other 15 were last dispositioned CANDIDATE in Q1-Q8 (14) and Q1-Q6 (1). Their radii are
  2.1 to 18.4.
* **The label table is lost.** The cumulative table as downloaded on 2015-02-13 is not available, so the first SEL-5
  fact ("the documented source does not back it") cannot be shown either. Follow-up results recorded in the
  cumulative table before 2015-02-13 can explain them.
* **The column auditor's 37 overlap the 30 on 14 rows only.** The other 23 are backed:
  * their last early activity dispositioned them FALSE POSITIVE (Q1-Q6: 6, Q1-Q8: 17);
  * the auditor read only the Q1-Q12 and Q1-Q16 tables;
  * the auditor read `koi_disposition`, the archive's disposition as it stands today (31 CONFIRMED now), instead of
    each activity's `koi_pdisposition`. In the Q1-Q12 and Q1-Q16 activities, 31 of the 37 are NOT DISPOSITIONED.

  The union of the 30 and the 37 is 53 rows. Only the 30 lack an early disposition behind them.
* **Effect of dropping the 30:** LightGBM 0.1691 to 0.1745, RF 0.1451 to 0.1477. 9 of the 30 sit in test windows.

**F3. Window composition against the Q1-Q12 / Q1-Q16 boundary**

| Window | KOI range | Rows | By the host's KOI number: Q1-Q12 or older / new in Q1-Q16 | By the event's own KOI | False-positive share |
|---|---|---|---|---|---|
| shipped window 1 (newest) | 4,022-6,250 | 754 | **491 / 263** | 478 / 276 | 0.310 |
| newest of nine | 5,007-6,250 | 251 | **0 / 251** | 0 / 251 | 0.426 |
| second of nine | 4,470-4,999 | 251 | 239 / 12 | 234 / 17 | 0.223 |

* **The shipped newest window straddles the boundary.** Two thirds of it are Q1-Q12 KOIs.
* **The newest of the nine windows lies inside the Q1-Q16 delivery.** The delivery holds 263 rows by host number
  (KOI 4,923 and above). 251 of them fall in that window and 12 fall in the second window.
* So the use-case boundary the domain practitioner names (Q1-Q12 to Q1-Q16) argues for nine windows, not three. The
  critic's fact holds.

**F4. The 103 Q1-Q16 centroid-flagged false positives and the drift note**

* **Count.** 103 shipped false positives carry the Q1-Q16 `koi_fpflag_co`. 72 of them are in the newest window.
* **The automated system flagged a smaller share than the human centroid review did.** Compared like with like (each
  false positive against the centroid flag of the activity that dispositioned it):

  | Activity | Who made the centroid call | False positives | With the centroid flag | Share |
  |---|---|---|---|---|
  | Q1-Q12 | human centroid review | 237 | 169 | **71%** |
  | Q1-Q16 | rule system, audited where it could not decide | 194 | 103 | **53%** |

  The column auditor's "60% against 4%" compared the Q1-Q16 flag on KOIs that Q1-Q16 never re-vetted. That premise
  falls. The devil's advocate found that the published centroid cut fits the Q1-Q16 labels no better than those of
  the human eras (P(false positive | cut) 0.889 against 0.833-0.879). Together these give no sign that the rule
  system changed which rows were labelled false positives.
* **What the drift flag is.** The newest probe period (KOI 5,841 and above) holds 114 rows: 67 false positives, 0.588.
  * 47 of the 67 false positives have a same-period sibling. No planet candidate there has one.
  * 32 of the 67 carry the centroid flag.
  * 59 of the 67 carry one or the other.
  * Median MES is 38.5 there, against 11-19 in the three periods between KOI 2,039 and 5,840 (38.3 in the oldest).
  * Without the centroid-flagged and the sibling false positives, the share is 0.145, against 0.097-0.125 in the
    older periods.
  * The rise is a batch of high-MES eclipsing-binary events (secondaries at the primary's period), a population
    change. The centroid rule system did not make it.
* **Removing centroid-flagged false positives of either era in every period** gives a false-positive share of 0.164,
  0.119, 0.190, 0.059, 0.079 and 0.427 by period. The centroid flag is the main false-positive reason in every era.
* **Effect of dropping the 103:** LightGBM 0.1691 to 0.1574, RF 0.1451 to 0.1400, ROC AUC 0.974 to 0.973.

**Decisions on trial**

| Decision | Verdict | Line |
|---|---|---|
| 10 B (a false positive stays only if its KOI is named in Q1-Q12/Q1-Q16) | **stands** | Every shipped KOI is in the Q1-Q16 table. The mask is class-symmetric: all 3,591 candidates pass it too (precedent checker). |
| 11 C, forward windows on the KOI number (regime) | **stands** | Its +0.040 gap was measured before 10 B dropped 133 newest false positives; on the shipped rows it is +0.0135 (SD 0.0096). The decision rests on SPLIT-32's class-share clause: the false-positive share runs 0.130 to 0.310 between sextiles, p 3e-9. With every flagged and unbacked false positive removed it still runs 0.119 to 0.268. Text fix. |
| 11 C, three windows (count) | **reopen** (issue 13) | A departure from SPLIT-15 with no stopping fact. The boundary fact (F3) favours nine. |
| 11 C, binary (non-transiting class dropped) | **stands** | The order places 21 of the 319; nobody contests it. |
| 11 C, binary log loss | **stands** | MET-6 to MET-8; five binary precedents. Text fix: McCauliff §6.2 and its unit-cost matrix. |
| 11 C, not Trivial (TP-4) | **stands** | RF 0.145-0.147 against the untrained published rule (0.212) and depth-3 trees (0.209-0.242). RF wins 3 of 3 and 9 of 9 windows. The 0.247 LightGBM ranks as well as the others (ROC AUC 0.975) and loses only on calibration. |
| PROV-7 statement | **stands, text fix** | Same objects (4,512 of 4,527), labels agree on 95.6-95.7%. The labels differ in source (humans here, the DR25 Robovetter there), and that is SEL-5's ground. Add the overlap and the agreement. The duplicate question belongs to `kepler_koi_disposition`'s own review (precedent: tanzania_rural_water_points_2015). |
| 12 A (row count is no leak) | **stands** | LEAK-9 as amended. The task gamer measures 0.008, against 0.0079 recorded, and the channel is transductive. |
| 5 C (twin false positives dropped) | **stands, incomplete** | F1: 44 more rows on the same match (issue 14). |
| 1 D (radius and 459-day rows dropped) | **stands** | The proposed extension to 15 rows by early radius falls (F2). |
| 2 c, 3 B, 4 d, 6, 8 C | **stand** | Nothing in the binary task's evidence bears on them. 3 B: 877 unlabelled KOIs still lie past the newest shipped one. |
| 7 A, 9 A | void | Reopened by 11 C, which Andrej chose knowing it would. |

**Overlooked problems and new findings**

| Finding | Ruling |
|---|---|
| 44 false positives flagged by the ephemeris match (devil's advocate) | needs the curator: issue 14 |
| Three windows with no stopping fact (precedent checker, critic) | needs the curator: issue 13 |
| 103 Q1-Q16 centroid-flagged false positives (column auditor) | needs the curator: issue 15 (recommend keep) |
| 30 false positives no early disposition backs (devil's advocate) | needs the curator: issue 16 (recommend keep with a note) |
| "Drop the 15 radius-rule rows now" (advocate and critic, agreed) | **not an issue**: refuted (F2). They are part of issue 16's 30. |
| Column auditor's 37 | not an issue: 23 are backed by Q1-Q6/Q1-Q8 dispositions and 14 are in the 30 (F2) |
| 198 labels overturned since 2015 (domain practitioner) | not an issue. Keep the 2015 call, which is the actor's information. Text in `fit_reason`. |
| Order key dates the host, not the event: 7% of rows by the event's catalogue, 1.3% by Q1-Q16 name (split auditor) | not an issue. No channel shown, and the purge is confounded by training size. Text: "forward in KOI creation order; training sides also hold later re-dispositions of older KOIs". Catalogue windows on the event key are named under issue 13 as context, not as an option: the data hold one post-Q1-Q12 delivery. |
| Label provenance wording ("every label ... set by the Q1-Q12 and Q1-Q16 vetting") | text fix: the labels come from Q1-Q6 1,135, Q1-Q8 1,444, Q1-Q12 817 and Q1-Q16 1,131 rows; all before 2015-02-13, so no gap |
| Drift note (probe 13) | text fix (F4): a high-MES batch of same-period eclipsing-binary false positives, not the centroid rule system and not censoring |
| Blind reviewer: sibling features "encode a labelling rule" | not an issue. Issue 8 found no document naming a same-period label rule. The summaries are computed over all 20,367 run TCEs (task gamer) and are the vetter's own check (domain practitioner). |
| `kepmag` absent (domain practitioner) | not an issue: optional, and the class means differ by 0.06 mag |

**Task gamer's exploits**

| Exploit | Gain | Rule | Definition's notes | Ruling |
|---|---|---|---|---|
| `koi_number` as a feature | +0.002 (bagged model), within the noise-column spread | the order key is split metadata, no input (LEAK-33's reasoning, which is written for group ids) | the notes say `koi_number` orders the rows and is no input | none |
| Kit rows per star against `tce_count_on_star` | +0.008 (transductive) | LEAK-9 as amended | the "Not a leak" bullet of issue 12 (0.0079) | known, same size; no issue |
| Same-period sibling features | legitimate signal (0.144 to 0.164 without them) | none | the sibling bullet | none |
| Lookup by RA/Dec in the archive (`av_training_set`) | not measured | applies to any public dataset | none | none |
| Ephemeris matching to training rows on nearby stars | 0.1688 to 0.1684 | LEAK-42 | the twin bullet (2, 1 and 0 twins in training) | none |

**Issues proposed**

**13. Three windows, or the nine SPLIT-33 gives?**

* **Reopens:** 11 C (Andrej, 2026-12-12), only the window count. The mark names no count ("Option C: Forward windows
  on the KOI number, binary"); the 3 came from the notes for the AI.
* **Facts:**
  * Nine windows of 251 rows meet SPLIT-14's floors: training 50.1-94.5%, 27-107 false positives per window, and the
    star filter removes nothing.
  * The model ranking is the same as with three, with a smaller SE: RF 0.141 (SE 0.016) against 0.147 (0.025);
    LightGBM 0.160 (0.025) against 0.169 (0.042) (devil's advocate, split auditor and claim auditor agree).
  * The shipped newest window holds 491 Q1-Q12 and 263 Q1-Q16 rows by host number. The newest of nine is 251 Q1-Q16
    rows (F3).
  * The other 27 accepted `splits_dimensions_off_protocol` warnings each name a stopping fact. This one does not.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | A | Three windows of 754 (implemented) | larger test windows | no stopping fact (TP-9 rules out the per-window false-positive count); the newest window mixes two deliveries |
  | B | Nine windows of 251 | meets SPLIT-15 and SPLIT-33; the newest window is the Q1-Q16 delivery; no accepted warning | rebuild, rerun the probes, rewrite the text; the oldest windows hold 27-38 false positives |

* **Recommendation: B.** A only if the curator names a fact about the data.
* **Numbers:** recorded "3 reached (nine would meet the floors)"; this round, nine give LightGBM 0.160 and RF 0.141.
* **Reflection:** a weighing taken on the option's wording, not on the count the rule sets. The second round's prep
  had already noted the nine.

**14. Drop the 44 false positives the archive flags as ephemeris matches?**

* **Problem:**
  * The Q1-Q12 and Q1-Q16 KOI tables flag 44 shipped false positives `koi_fpflag_ec`. No candidate carries it.
  * This is the contaminator match issue 5 dropped rows for. They survived because their contaminator is not a TCE
    of the DR24 run.
  * 15 carry no other flag. Those 15 are hard for models (mean p(false positive) 0.34, against 0.91 for the 29 with
    another flag).
* **Reopens:** none. This extends 5 C (Andrej, 2026-12-12).
* **Options:**

  | | Option | Rows | LightGBM / RF | Pro | Con |
  |---|---|---|---|---|---|
  | A | Keep, with a note naming the 44 (implemented) | 4,527 | 0.169 / 0.145 | no row lost | keeps labels the match set or may have set, against issues 5 and 6 |
  | B | Drop the 44 (fetch the flag column of the two early tables) | 4,483 | 0.158 / 0.137 | issue 5's standard: "set or may have set"; which flag decided cannot be told | 4.7% of the false positives; a lower bound (Q1-Q6/Q1-Q8 carry no flags) |
  | C | Drop the 15 that carry only the ephemeris flag | 4,512 | 0.157 / 0.139 | removes only rows the match alone explains; the same effect as B | keeps 29 rows issue 5 would have dropped had their contaminator been a run TCE |

* **Recommendation: B**, issue 5 applied to the rows the twin test could not see. C is the defensible narrower
  reading and changes the scores the same way.
* **Note for the weighing:** the drop makes the task easier (LightGBM -0.011). It rests on the rule fact, as issue 5
  did, not on difficulty.
* **Reflection:** a question nobody asked. Issue 5 tested twins inside the run, and the archive's flag columns were
  first read in this round.

**15. Keep the 103 Q1-Q16 false positives that carry the automated centroid flag?**

* **Problem:**
  * In Q1-Q16 the centroid call came from a rule-based system that emulates TCERT, audited by vetters only where it
    "reported a difficulty reaching a conclusion" (Mullally et al. 2015 §5.2).
  * 103 shipped false positives carry its flag, 72 of them in the newest window.
  * The rows the system decided cannot be told apart from the ones vetters audited.
* **Facts:**
  * The source backs every label.
  * The flag share is no higher than under the human Q1-Q12 review (53% against 71%; F4).
  * The published cut fits Q1-Q16 no better (0.889 against 0.833-0.879).
  * The rule read Q1-Q16 centroid statistics, not the shipped DR24 ones.
* **Options:**

  | | Option | Rows | LightGBM / RF | Pro | Con |
  |---|---|---|---|---|---|
  | A | Keep, with a note (implemented) | 4,527 | 0.169 / 0.145 | the source backs every label, and SEL-5 counts a row rule-made only on a fact; no sign the system changed labels | keeps labels a rule system may have set |
  | B | Drop the 103 | 4,424 | 0.157 / 0.140 | the issue-6 reading "no samples set or maybe set by deterministic rules", applied inside TCERT | 11% of the false positives, 31% of the newest window's; no row fact; it removes the main false-positive reason of one era only |

* **Recommendation: A**, with the note. B only if the curator reads issue 6 as covering rule systems inside TCERT's
  own vetting.
* **Reflection:** not a decision that fell. The record's notes already named the system (issue 1's assessment), and
  no issue asked about it.

**16. Keep the 30 false positives no early KOI disposition backs?**

* **Problem:**
  * For 30 false positives, the last early activity (Q1-Q6 5, Q1-Q8 19, Q1-Q12 2, Q1-Q16 4) called the KOI CANDIDATE.
  * The 2015-02-13 label table is lost, and no named rule singles them out. The radius reading fails (F2).
  * Today 20 are FALSE POSITIVE, 8 CONFIRMED, 2 CANDIDATE. 9 sit in test windows.
* **Options:**

  | | Option | Rows | LightGBM / RF | Pro | Con |
  |---|---|---|---|---|---|
  | A | Keep, with a note naming the 30 (implemented) | 4,527 | 0.169 / 0.145 | SEL-5 counts a row rule-made only on a fact; a follow-up result before 2015-02-13 can back them | 30 labels of unknown route |
  | B | Drop the 30 | 4,497 | 0.175 / 0.148 | issue 8 C and 10 B kept a false positive only where a KOI record backs it | a class-specific drop on no fact; 3.2% of the false positives |

* **Recommendation: A.**
* **Reflection:** the panel's "radius rule" reading took a large early radius as the rule's mark without checking the
  candidates: 142 of them carry one too.

**Text fixes (no decision)**

* `splits_comment` and the "Split by KOI order" bullet:
  * The not-flat reason should cite the class-share clause on the shipped rows: sextiles 0.150, 0.180, 0.177, 0.130,
    0.293, 0.310. Replace the stale +0.040 with +0.0135 (SD 0.0096).
  * Replace "every label ... set by the Q1-Q12 and Q1-Q16 vetting" with the four activities and their counts.
  * Add "forward in KOI creation order (the host's KOI number); training sides also hold later re-dispositions".
  * Name the forest (0.145-0.147) and the published rule (0.212) beside the depth-3 tree.
* Drift note (probe 13), per F4: the newest batch (KOI 5,841 and above) is 47 of 67 false positives with a
  same-period sibling, median MES 38.5. The centroid-flag share is no higher in Q1-Q16. Not censoring.
* `task_summary.predicted`, the "How the labels were made" bullet and the PROV-7 bullet: the same provenance
  correction. PROV-7 also gets the overlap (47% of the cumulative KOIs) and the 95.6-95.7% agreement. The difference
  is the label source (human calls here, the DR25 Robovetter there) and the feature release.
* `fit_reason`: the label snapshot. 198 labels (4.4%) have been overturned since 2015: 112 of 3,591 candidates and 86
  of 936 false positives.
* Metric reason: McCauliff et al. §6.2 and §7.2-7.3 (Tables 1-4) instead of §5. The paper's unit-cost matrix is the
  equal-cost habit MET-6 sets aside.
* Stale counts:
  * KIC values missing for 169 stars and 216 TCEs, not 217 and 265.
  * `tce_quarters` has 106 patterns and 67% hold all 17 quarters, not 109 and 68%.
  * The sibling bullet's "on the shipped rows ... 0.288 / 0.211 / 0.197 ... depth-3 tree 0.317" are three-class
    numbers on 4,988 rows; date them or replace them with the binary ones.
* Accepted warning for the three windows: whatever issue 13 decides, its reason must be a fact, or the warning goes.

</details>

<details><summary>Third round 2026-12-13: Devil's advocate</summary>

Definition as shipped at efa5391b: binary (planet candidate 3,591, false positive 936), 4,527 TCEs on 3,599 stars, 82
features, three forward windows of 754 rows on `koi_number`, binary log loss. All numbers below are on these rows and,
for models, on the declared windows (reproduced exactly: train 3,773 / 3,019 / 2,265, KOI 4,022-6,250 / 2,761-4,021 /
2,039-2,760; LightGBM defaults 0.2384 / 0.1748 / 0.0941 as recorded).

Archive KOI tables (Q1-Q6, Q1-Q8, Q1-Q12, Q1-Q16, DR24, cumulative) downloaded by TAP on 2026-12-13 with
`koi_pdisposition`, `koi_vet_date`, `koi_fpflag_*` and `koi_prad`; Mullally et al. 2015 read on ar5iv.

**Part 1: overlooked problems (confirmed)**

**1. 44 false positives carry the ephemeris-match label that issue 5 dropped (validity; SEL-5 as the curator applies it)**

* **Evidence.** The archive's own Q1-Q12 and Q1-Q16 KOI tables flag 44 shipped false positives `koi_fpflag_ec`
  ("ephemeris match indicates contamination"): 11 in Q1-Q12, 33 in Q1-Q16; 27 carry no other flag in that table. No
  planet candidate carries it. Mullally et al. 2015 §5.3: "a final list of 960 TCEs with reliable enough matches to
  designate as false positives", using "the same matching equations as C14", a rule. Issue 5 dropped the false
  positives with a twin on another star of the run; these 44 survived because their contaminator is not a TCE of the
  DR24 run (the definition says so: "contaminated false positives whose source star was not searched stay"). The flag
  now finds them one by one.
* **Effect.** 18 sit in the newest window and 14 in the middle one (0 in the oldest). In the newest window LightGBM
  (defaults) gives them a mean p(FP) of 0.70 against 0.89 for the other false positives, log loss 1.49 against 0.55
  per row: they are 2.4% of the window's rows and about 15% of its log loss. Dropping the 44 (windows recomputed):
  LightGBM 0.169 to 0.158, random forest 0.147 to 0.135, newest window LightGBM 0.238 to 0.203.
* **Options.** A: keep, with a note naming the 44 (no row lost; keeps labels the rule set, against issues 5 and 6's
  instruction). B: drop the 44 false positives flagged `ec` in the Q1-Q12 or Q1-Q16 table (same reason as issue 5;
  -4.7% of the class, the newest window keeps 216 false positives). C: drop only the 27 with no other flag (keeps the
  ones a vetter had another reason for; but which flag decided cannot be told, as issue 5 found for the twins).
* **Recommendation: B**, the issue 5 reason ("if there is a label rule, why would we predict?") applied to the rows
  the twin test could not see. The two early KOI tables become the mask's source (they are already source files).
* **Reflection:** a question nobody asked. Issue 5 tested twins inside the run only; the archive's flag columns were
  read for the first time in this round. Rule: none misled.

**2. 30 false-positive labels that no early KOI disposition backs; half look like the radius rule (validity; SEL-5)**

* **Evidence.** The label agrees with the last disposition of the KOI's early activity tables (Q1-Q6, Q1-Q8, Q1-Q12,
  Q1-Q16) for 4,497 of 4,527 rows (99.3%). The 30 others are all false positives whose last early disposition is
  CANDIDATE (19 Q1-Q8, 5 Q1-Q6, 4 Q1-Q16, 2 Q1-Q12); 15 of them have a `koi_prad` above 25 Earth radii in an early
  table, while the shipped `tce_prad` of all 30 is under 25 (issue 1's drop read `tce_prad`). KSCI-19091 §6.1:
  "135 candidates with radius over 25 Earth radii relabelled false positive", on a radius the document does not name.
  9 of the 30 sit in a test window.
* **Limit.** The cumulative table as downloaded on 2015-02-13 is not available; an update between the closed tables and
  that date (a follow-up result) could explain some of them. So the radius rule is likely for 15, the source unknown
  for 15.
* **Options.** A: keep, note the 30 (no loss; labels of unknown or rule origin stay). B: drop the 30 (the issue 10
  standard: a false positive stays only if a KOI disposition of the label download backs it; -3.2% of the class).
  C: drop the 15 with an early radius over 25 (the rule's rows only).
* **Recommendation: B**, issue 10's reason applied to the label rather than the KOI's existence.
* **Reflection:** evidence missing. Issue 1 implemented the radius rule on the shipped radius; nobody checked the
  dispositions of the early tables against the labels.

**3. The definition misstates where the labels come from and when (quality; the split's "no gap" reasoning)**

* `task_summary.predicted` and the curation notes say the labels were "set by the human vetting team on the KOIs of
  the Q1-Q12 and Q1-Q16 catalogues". By the last early activity that dispositioned each row: Q1-Q6 (Batalha 2013,
  vetted 2013-02) 1,135, Q1-Q8 (Burke 2014, 2014-01) 1,444, Q1-Q12 817, Q1-Q16 1,131. 57% come from the two earlier
  catalogues.
* In Q1-Q16 the centroid decision was made by a "rule-based system that seeks to emulate the behavior of TCERT",
  audited only where it "reported a difficulty reaching a conclusion" (Mullally et al. 2015 §5.2; no thresholds
  published). 103 of the 194 false positives labelled in Q1-Q16 carry its centroid flag. I tested whether the shipped
  centroid columns reproduce that rule more closely than the human eras: the published Robovetter centroid cut gives
  P(FP | cut) 0.889 in Q1-Q16 against 0.833-0.879 in Q1-Q6, Q1-Q8 and Q1-Q12, and catches 62% of Q1-Q16 false positives
  against 57-72% elsewhere. Nothing marks the Q1-Q16 labels as more rule-made on what we ship, so this is a text point,
  not a row drop (but see the question at the end).
* `splits_comment`: "No gap: every label of the training side was set by the Q1-Q12 and Q1-Q16 vetting before the
  labels were built, and the order dates the KOI, not the label". The first half is false as above. The KOI order
  does track the labelling era (all of KOI 2,760 and above was dispositioned in Q1-Q12 or later), but the training
  sides hold re-dispositions made after the test window's labels: window 3 (KOI 2,039-2,760) tests 453 Q1-Q6 labels
  while its training holds 478 labels set in Q1-Q16 (Dec 2014). It is no leak (a later verdict on an older KOI says
  nothing about a newer one), but the windows are forward in detection order, not in label time; the sentence and
  `time_of="label"` ("the time column dates the label") contradict each other.
* **Fix (text, no decision needed beyond wording):** rewrite `predicted`, the "How the labels were made" bullet and the
  splits comment with the four activities and their counts, the Q1-Q16 centroid rule system, and "forward in the order
  the KOIs were made; training sides also hold later re-dispositions of older KOIs".
* **Reflection:** evidence missing; the label source was taken from KSCI-19091's wording ("the Q1-Q12 and Q1-Q16 KOI
  tables") without reading which activity had dispositioned each KOI.

**Gaps looked at and found sound**

* The 60 rows whose own KOI first appears in Q1-Q16 but whose host's KOI number places them earlier (55 planet
  candidates): small, stated in the definition ("it belongs to the host star"); the order is approximate there.
* Every shipped row's KOI is named in the Q1-Q16 table (vetted 2014-12-18), so issue 10's mask leaves no late KOI.
* The drift flag (probe 13, newest period z +5.5): a batch, not a recording change. KOI 5,841-6,250 (114 rows) has
  median MES 38.5 against 11-12 on either side, 41% of its rows have a same-period sibling against 1-10% elsewhere, and
  all 47 such rows are false positives (as 343 of 350 overall). The relation (sibling means false positive) is the
  training one; the class share moved. The windows test exactly this, so it stays an info.
* Twin asymmetry: 96 planet candidates in cross-star families stay while false positives with twins went; a model sees
  a twin only through other rows (2, 1, 0 test twins in training). No channel from the training rows.
* Number format (ROC AUC 0.957 alone): already shown to add nothing over the values.

**Part 2: the decisions on trial**

| # | Decision (who, when) | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| 11 C | Forward KOI-order windows, binary, log loss (Andrej, 12-12) | the not-flat evidence was measured on 4,660 rows that held the 133 DR24-KOI false positives issue 10 then dropped, all in the newest sextile | stationary test re-run on the 4,527 shipped rows, mediator's protocol, 10 seeds | LightGBM newest-period gap +0.040 (SD 0.012) vs **+0.0135 (SD 0.0096)**: under 2 SD, no longer not flat by the model test; logistic +0.065 (SD 0.036), inconclusive. Class share by sextile 0.150, 0.180, 0.177, **0.130, 0.293, 0.310** (factor 2.4, chi-square p 3e-9 sextile 3 vs 5) | **stands** (on the class-share clause), its model evidence weakened | SPLIT-32 |
| 11 (count) | 3 windows, accepted against SPLIT-33's 9 (Andrej, 12-12) | nine windows meet every floor and cost nothing | 9 windows of 251 rows over the same newest half | 3 windows: RF 0.147 (SE 0.025), LightGBM 0.169 (0.042); **9 windows: RF 0.141 (0.016), LightGBM 0.160 (0.025)**; same ranking; train 50.1-94.5%, smallest test 251 rows / 27 false positives | **weakened** | SPLIT-33, SPLIT-14 |
| 11 (TP-4) | Not trivial (depth-3 tree 0.225 vs untuned LightGBM 0.247 left standing) | a shallow tree beats the reference model | untrained published rule (centroid cut + same-period sibling, leaf rates from training), tuned tree, RF, on 3 and 9 windows | rule 0.212, depth-3 tree 0.209, tuned tree 0.214, logistic 0.221 vs **RF 0.147, LightGBM defaults 0.169**; RF beats the rule in 3 of 3 and 9 of 9 windows, by 0.067 (3 windows) and 0.077 (9) | **stands**; the 0.247 reference is the weak one | TP-4 step 1, then step 2 |
| 11 (PROV-7) | Not a duplicate of `kepler_koi_disposition` (stated 12-12) | same objects, same question | label against today's cumulative `koi_pdisposition` | 4,512 of 4,527 objects shared; **labels agree on 4,330 (95.6%)**; the cumulative disposition of all 4,527 is DR25 (`q1_q17_dr25_sup_koi`) | **weakened** (the "different label" half) | PROV-6, PROV-7 |
| 10 B | False positive only if a Q1-Q12/Q1-Q16 KOI name backs it (Andrej, 12-12) | narrower or wider mask | names of all shipped KOIs in the early tables; label vs early dispositions | every shipped KOI is in the Q1-Q16 table; 30 false positives disagree with their early disposition (finding 2) | **stands**; its reason extends to finding 2 | SEL-5 |
| 12 A | Row count kept, not a leak (Andrej, 12-12) | standing rule (LEAK-9 amended) | none (rule) | 0.0079 recorded | **stands** | LEAK-9 |
| metric | binary log loss, fallback | ROC AUC (Shallue and Vanderburg) | none needed: the use case acts on a probability | - | **stands** | MET-6 to MET-8 |
| 7 A, 9 A | three classes | - | - | replaced by 11 C | **void** | - |
| 5 C | false positives with a cross-star twin dropped | the rule's other rows stay | archive `ec` flag | 44 more rows the same rule labelled (finding 1) | **stands**, incomplete | SEL-5 |
| 1 D | rows two rules fixed in full dropped on `tce_prad` / period | the radius rule read another radius | early-table `koi_prad` | 15 false positives over 25 R_E in an early table, under 25 in `tce_prad` (finding 2) | **stands**, incomplete | SEL-5 |
| 2 c, 3 B, 4 d, 6, 8 C | earlier rounds | - | not re-run; nothing in the binary task's evidence bears on them (3 B: 877 unlabelled KOIs still sit past the newest shipped one) | as recorded | **stand** (second round's tests) | - |

**Decision 11 C (stands, evidence weakened)**

* **Case.** The decisive number, LightGBM +0.040 log loss forward against contemporaneous in the newest sextile, came
  from the mediator's run on the 4,660 keyed planet candidates and false positives before issue 10, whose newest sextile
  held the 133 false positives on DR24 and DR25 KOIs (KOI above 6,251) that issue 10 then removed as rule-like. On the
  shipped rows the gap is +0.0135 (SD 0.0096, 10 seeds), under two SD: by the model test the newest period is no
  longer not flat (the averaged gap over periods 3-5 is about +0.005 for LightGBM). Without the high-MES batch (KOI
  5,841 and above) +0.015 (SD 0.012).
* **Why it stands.** SPLIT-32's other clause reads not flat on the shipped rows: the false-positive share moves from
  0.130 to 0.310 between sextiles 4 and 6 (factor 2.4, p 3e-9), with the KOI number not derived from the label. The
  actor's position (trained on the KOIs made so far, classifying the next ones) is unchanged.
* **Options.** A (implemented): keep the windows, update the record's evidence to the shipped-row numbers and cite the
  class-share clause as the reason. B: return to the star split; not supported, as the relation still reads not
  flat. **Recommendation: A**, numbers updated.
* **Reflection:** evidence measured before a later decision changed the rows (issue 10 applied after the test it
  relied on was run). A decision taken the same day as the row change it depends on should re-run its test on the
  final rows.

**Decision on three windows (weakened)**

* **Case.** SPLIT-33 (Should) gives nine splits at this size; the accepted warning's reason is the decision itself ("the
  decided option names three windows"), not a property of the data. Nine windows of 251 rows tile the same newest
  half, every one trains on at least 50.1% and tests at least 251 rows (27 to 107 false positives). They give the
  same mean and ranking (RF 0.141 against 0.147; LightGBM 0.160 against 0.169) with a third smaller standard error.
* **Options.** A (implemented): 3 windows of 754 (larger test windows, the decision as taken; wider spread, an
  accepted warning without a data reason). B: 9 windows of 251 (meets SPLIT-33, no accepted warning, tighter score;
  the oldest windows hold only 27-38 false positives each and the newest window trains on 94.5%).
* **Recommendation: B**, unless the curator wants the larger test windows; either way the reason in the accepted
  warning should be a fact about the data.
* **Reflection:** a weighing call taken with the option's wording ("three windows") rather than on the count the rule
  sets; the second round's prep already noted the nine.

**PROV-7 statement (weakened)**

* **Case.** The statement rests on two differences: the unit and features (one DR24 run's Data Validation statistics,
  KIC values, sibling summaries, against the KOI table's own columns) and the label ("TCERT's human disposition"
  against "mostly the DR25 Robovetter's"). The second barely holds: on the 4,512 shared objects the two labels agree
  for 95.6%. The first holds.
* **Options.** A (implemented): keep the statement. B: keep it, add the 95.6% agreement, and say that a build of
  `kepler_koi_disposition` is a PROV-6 question (same objects, nearly the same label) to settle there, not here.
* **Recommendation: B** (text only; `kepler_koi_disposition` is a screened record, not built).
* **Reflection:** evidence missing; the label difference was argued from the sources, not counted.

**Questions for the mediator (untested or not decidable on the data)**

* The Q1-Q16 centroid decisions came from a rule-based system (Mullally et al. 2015 §5.2), audited only where it could
  not decide. Its inputs were the Q1-Q16 run's centroid statistics, not the shipped DR24 ones, and the shipped columns
  do not reproduce it better than they reproduce the human eras (finding 3). By the curator's "set or may have set by
  a deterministic rule" standard, the 103 Q1-Q16 false positives with its flag are candidates; I recommend keeping
  them with a note (no rule on shipped columns shown), but it is the curator's standard to apply.

**Summary**

Verdict: ship after changes. Ranked: (1) 44 false positives carry the ephemeris-match label issue 5 dropped (drop,
B); (2) 30 false-positive labels no early disposition backs, 15 likely the radius rule (drop, B); (3) issue 11's
not-flat gap was measured before issue 10 changed the rows: +0.040 becomes +0.0135 (under 2 SD), the decision stands on
the class-share clause, numbers to update; (4) three windows against nine: nine give the same ranking with a tighter
score (weakened); (5) the label provenance text and the "no gap" sentence are wrong (57% of labels from Q1-Q6/Q1-Q8);
(6) PROV-7: labels agree with the cumulative table on 95.6%. Trivial-rule check stands (RF beats the published rule in
9 of 9 windows by 0.077).

</details>

<details><summary>Third round 2026-12-13: Advocate</summary>

Position: ship the binary KOI-order task as defined (decisions 10 B, 11 C, 12 A and the earlier ones that survive).
Text has to change in several places. Three row questions go to the curator, and I name the mildest remedy for each.
The evidence comes from the panel's reports. I ran no new experiment.

**1. The temporal split (11 C) stands on the class-share clause; only its quoted model gap is stale (SPLIT-32 Should, SPLIT-16 Must)**

* **Claim.** Forward windows on the KOI number are the right regime. No report argues for going back to the star split.
* **Evidence.**
  * The false-positive share on the shipped rows moves 0.150, 0.180, 0.177, 0.130, 0.293, 0.310 by sextile (devil's
    advocate: p 3e-9; precedent checker, window 3 against window 1: factor 2.39, p 5e-17). SPLIT-32 reads that
    alone as not flat.
  * The rise is in the source, not made by our drops. Before the class-specific drops it is steeper: 0.22 to 0.67
    (claim auditor).
  * The KOI number is not derived from the label. The actor trains on the KOIs made so far and classifies the next
    ones (the use case).
  * Split auditor, domain practitioner, precedent checker (bacteremia_vienna, same leaf) and devil's advocate all
    read the leaf `L-ORDER.windows` as right.
* **Concede.** The LightGBM gap of +0.040 was measured before issue 10 removed 133 newest-sextile false positives. On
  the shipped rows it is +0.0135 (SD 0.0096). The record should cite the class-share clause and the new numbers
  (text). Under SPLIT-32, the class-share reading is enough without the gap.
* **Against the split auditor's catalogue windows and purge.**
  * The host-number key is documented and was the curator's explicit choice.
  * Most of the out-of-order rows are later planets on old hosts: 1.3% (60 rows) by the precedent checker's count,
    7% by the split auditor's wider dating.
  * Devil's advocate: "a later verdict on an older KOI says nothing about a newer one". No channel was shown.
  * The purge result is confounded by training size, as the split auditor says himself. The catalogue windows train
    91% on one window and test an older Q1-Q8 slice. The precedent checker notes that the data hold only one
    post-Q1-Q12 delivery (263 rows).
  * This is a refinement, not a fact that refutes 11 C.

**2. Not trivial: the depth-3 tree only beats a badly calibrated booster (TP-4 Must, step 1)**

* **Evidence.**
  * The untrained published rule (centroid cut plus same-period sibling) scores 0.212. The depth-3 tree scores
    0.209 to 0.242, the tuned tree 0.214.
  * The fitted models are well ahead:

    | Model | Log loss | Source |
    |---|---|---|
    | random forest | 0.147 | devil's advocate (0.144 split auditor) |
    | LightGBM defaults | 0.169 | devil's advocate |
    | lightly regularised LightGBM | 0.123 | claim auditor |

  * The forest beats the rule in 3 of 3 and 9 of 9 windows, by 0.067 and 0.077.
  * The 400-tree LightGBM (0.247) has ROC AUC 0.975 against the forest's 0.978. It loses on calibration under the
    shift, not on ranking (split auditor, claim auditor).
  * Domain practitioner: the field's own vetters were decision trees on these metrics, so a competitive shallow tree
    is expected.
* **Remedy.** Text only: put the forest's 0.147 beside the tree in the splits comment.

**3. Three windows against nine: no result changes; the missing reason is text or a curator call (SPLIT-15 Should for the non-newest windows)**

* **Concede.**
  * SPLIT-15 asks the splits comment to name what stops more windows. The comment gives only the decision
    (precedent checker: the only one of 28 accepted warnings without a fact).
  * The claim auditor notes that the CC quote names no count.
* **Defend.** The count changes nothing measured:

  | Model | 9 windows | 3 windows |
  |---|---|---|
  | random forest | 0.139 to 0.141 | 0.144 to 0.147 |
  | LightGBM defaults | 0.160 | 0.169 |

  * The ranking is the same (devil's advocate, split auditor, claim auditor).
  * SPLIT-15's Must covers only the newest window. The newest window is tested either way.
* **A use-case fact for three.** The domain practitioner sees one real boundary the actor lived through, Q1-Q12 to
  Q1-Q16 at about KOI 4,915. He sees "no reason to prefer nine". Three windows of 754 rows (98 to 234 false
  positives) give steadier per-window scores than 251-row windows with 27 to 38 false positives in the oldest three.
* **Mildest remedy.** Option A: keep three and write that fact as the reason. Option B (nine) is the alternative if
  the curator does not accept it. Either way the scientific result is the same. TP-9 rules out few false positives
  as a reason on its own, so the use-case boundary must carry option A.

**4. PROV-7: the statement holds for this record; the duplicate question belongs to `kepler_koi_disposition` (PROV-7 Must, PROV-6 Must)**

* **Evidence.**
  * 4,512 of 4,527 objects are shared. The labels agree on 95.6% to 95.7% (devil's advocate, claim auditor,
    domain practitioner).
  * The other record's label is the DR25 Robovetter's call. `koi_disp_prov` = `q1_q17_dr25_sup_koi` on all 9,564
    rows. That is a rule on metrics, the kind of label SEL-5 and this record's issue 6 exclude.
  * The feature releases differ: DR24 Data Validation statistics and the pre-mission KIC here, DR25 KOI-table fits
    there. The precedent checker reads the PROV-7 note as a stated reason that holds.
* **Why it holds.** If either record is the redundant one, it is the one with rule-made labels, and that record is a
  screened candidate, not built. The domain practitioner's own options (a) and (b) are decisions on that record.
  The tanzania_rural_water_points precedent goes with it.
* **Concede (text).** Add the overlap and the 95.6% agreement to the PROV-7 bullet. The "different label" half then
  rests on provenance (rule against human call), not on disagreement.

**5. Issues 10 B, 5 C and 1 D stand; the 44 `ec`-flagged false positives fall under the curator's own issue-5 standard, not under SEL-5 as written (SEL-5 Must)**

* **10 B.**
  * Every shipped KOI is named in the Q1-Q16 table.
  * The mask is class-symmetric. All 3,591 planet candidates also pass it, so it is no class-dependent drop
    (precedent checker).
* **5 C and 1 D.** Nobody contests them.
* **The 44 false positives flagged `koi_fpflag_ec` in an early table** (devil's advocate finding 1):
  * SEL-5's partial-rule clause counts a row as rule-made only on two facts: the documented source does not back
    its label, and a named rule would have set it. Here the source does back the label. The ephemeris-match flag is
    TCERT's own recorded disposition. So the rule does not force a drop.
  * The curator's issue 5 and issue 6 standard is wider ("set or may have set", "no samples set by deterministic
    rules"), and these rows meet it. I concede this is the curator's call.
  * The mildest remedy is C: drop the 27 that carry no other flag. The other 17 have an independent vetter reason.
  * Note for the weighing: the drop makes the task easier. LightGBM goes from 0.169 to 0.158 because these are the
    hard false positives (mean p(FP) 0.70). It is a class-specific removal of hard rows, so it must rest on the rule
    fact, not on cleanliness.

**6. The 30 and 37 "unbacked" false positives and the 198 later-overturned labels: keep, except the 15 a named rule reaches (SEL-5 Must, "only on a fact")**

* **Concede.** The 15 false positives with an early-table `koi_prad` above 25 Earth radii and a last early
  disposition of CANDIDATE meet both facts of SEL-5's clause. The named rule is KSCI-19091 §6.1, "135 candidates
  with radius over 25 Earth radii relabelled". Issue 1 D's reason extends to them. This is the devil's advocate's
  option C, the mildest remedy.
* **Dispute the rest.**
  * The other 15 of the devil's advocate's 30 and the column auditor's 37 (CONFIRMED or CANDIDATE in a closed table)
    lack the second fact. No named rule is shown. The column auditor writes "I have not shown it". The 2015-02-13
    cumulative table, the real label source, is unavailable, and a follow-up result between the closed tables and
    the download can explain a change.
  * The domain practitioner's 198 overturned labels (4.4%) are the 2015 call the actor trains on. His option B
    "tunes the test labels with hindsight the actor lacks" and is class-specific: 9.2% of false positives against
    3.1% of candidates. It would make the task easier for a non-target reason.
* **Remedy.** Keep them, with a note in `fit_reason` and the curation notes naming the counts.

**7. 12 A, the metric and the earlier decisions stand; the panel found no leak and no exploit (LEAK-9 as amended, MET-6 to MET-8, LEAK-24)**

* **12 A.**
  * Standing rule: only a method reading other test rows can use the row count.
  * The task gamer confirms this. The row count gains 0.008 and is transductive. The only non-transductive gain,
    `koi_number` as a feature, is +0.002, within the noise-column spread.
  * No exploit beats the honest model above noise.
* **The sibling summaries are legitimate.**
  * They are filled for stars with one kit row, so they come from all 20,367 run TCEs (task gamer). That answers
    the blind reviewer's open question.
  * They encode the same-period check a vetter makes on every multi-TCE star (domain practitioner).
* **Metric.**
  * Binary log loss scores the probability the vetting acts on (Autovetter posteriors, catalogue reliability).
  * Domain practitioner, devil's advocate and precedent checker agree. Five binary precedents ship log loss from
    context.
  * Concede a text fix: McCauliff §6.2 does state a unit-cost matrix, which is the equal-cost habit MET-6 sets
    aside. The metric is unchanged.
* **The drift flag (probe 13).** It is a rise, not the censoring fall LEAK-24 probes for. It is already in the source
  and is the shift the windows are meant to test (split auditor, precedent checker).
  * On the column auditor's centroid account, option A: dropping the 103 centroid-flagged false positives leaves the
    ROC AUC at 0.974 to 0.975. The source backs every one of these labels.
* **2 c, 3 B, 4 d, 6, 8 C.** Untouched by the binary change (devil's advocate).

**Text fixes I accept (no decision)**

* Label provenance in `predicted`, the "How the labels were made" bullet and the splits comment. The labels come
  from four activities: Q1-Q6 1,135, Q1-Q8 1,444, Q1-Q12 817, Q1-Q16 1,131 (43% from Q1-Q12/Q1-Q16). "No gap"
  holds; `time_of` wording: forward in KOI creation order.
* Model-gap numbers of 11 C (+0.0135). Cite the class-share clause.
* Forest beside the tree in the splits comment.
* PROV-7: add the 95.6% agreement.
* McCauliff section (6.2, Tables 1-4) and its unit-cost matrix.
* Stale counts: KIC missing on 169 stars and 216 TCEs; `tce_quarters` 106 patterns, 67%.
* "Host's" KOI number in the split bullet.
* Label-snapshot sentence in `fit_reason`.

**Rebuttal (to the critic)**

The critic and I agree on the frame: ship after changes, a real task, not trivial, a temporal split. We also agree
that 12 A, binary log loss and the sibling features stand. Here is where we differ, point by point.

**1. The 44 `ec`-flagged false positives: partly disputed**

* **Dispute.** The critic says both facts of the SEL-5 partial-rule clause hold. They do not, as the clause is
  written. Its first fact is "the documented source does not back its label". Here the source does back the
  label: the Q1-Q12 and Q1-Q16 tables record these KOIs as false positives, and the `ec` flag is part of that
  record. The clause therefore does not require a drop.
* **What holds.** The curator's wider standard from issues 5 and 6 ("set or may have set"; "no samples set by
  deterministic rules") does reach these rows, and the curator applied it to the twin false positives. So it is a
  curator item, not a change to make now.
* **The options for the curator:**
  * C, the 27 that carry no other flag: the mildest choice. For these rows the ephemeris-match rule is the only
    reason on record.
  * B, all 44: consistent with 5 C.
  * Either way, the drop takes out hard false positives (LightGBM 0.169 to 0.158). That is the price of the
    standard, not a gain in quality.

**2. The 30 and 37 unbacked false positives: concede the 15, dispute the rest**

* **Concede.** The 15 with an early-table radius over 25 Earth radii meet both SEL-5 facts: the source does not
  back the label, and KSCI-19091 §6.1 names the rule. They go.
* **Dispute.** The other 15, and the column auditor's 37, lack the second fact. No named rule is shown for them.
  * The critic concedes that a follow-up result before 2015-02-13 can explain them.
  * Issue 10 B checked that the KOI existed by the label date, a fact about the mask. It did not apply a
    disposition standard, so it cannot be stretched to these rows.
  * Dropping them is class-specific. It removes only false positives the label source may well back.
* **Remedy.** Keep them, with the counts in the notes.

**3. The 103 centroid-flagged false positives: agree they are a curator item; my recommendation is to keep them (A)**

* **Agreed by both sides.** The critic's own case against his point holds:
  * the source backs every label;
  * the rule system's inputs were not the shipped DR24 columns;
  * the published cut fits the Q1-Q16 era no better than the human eras (0.889 against 0.833-0.879);
  * the rows decided by the system cannot be told from those the vetters audited;
  * the ranking does not move (ROC AUC 0.974 to 0.975).
* **Why keep.** SEL-5 counts a row as rule-made "only on a fact", and no row-by-row fact exists here.
* **Concede (text).** The drift note should name the Q1-Q16 flag share.

**4. Three windows against nine: partly conceded**

* **Concede.**
  * No stopping fact is written. That is a SPLIT-15 gap, and it must be filled or the count changed.
  * The critic is right that Andrej's mark names no count.
  * The critic adds a fact for nine: the newest 251-row window nearly matches the Q1-Q16 delivery.
* **Dispute "Must".** Only the newest window is a Must under SPLIT-15, and both options test it. The count is a
  Should, and nothing measured changes with it: same ranking, means within 0.01.
* **Remedy.** Put it to the curator as two options:
  * A: keep three, with the use-case boundary (Q1-Q12 to Q1-Q16, domain practitioner) written as the reason.
  * B: nine windows.
* **Lean.** I now lean to B if the curator does not take that boundary as a stopping fact, since TP-9 removes the
  only other argument for three.

**5. Split evidence and text: concede the text, dispute the new key**

* **Concede.** These go in as text fixes:
  * the +0.0135 gap;
  * the class-share clause as the reason;
  * the four labelling activities;
  * "forward in KOI creation order".
* **For 11 C.** The critic's own check strengthens it: the false-positive share still rises
  from 0.119 to 0.268 with the rows of his points 1-3 removed.
* **Dispute the event-level key as a reopening option.**
  * No channel from the out-of-order rows has been shown. The devil's advocate and the critic both say "no leak".
  * The split auditor's purge is confounded by training size (his own words).
  * His catalogue windows train 91% on one window, and the data hold only one post-Q1-Q12 delivery (263 rows,
    precedent checker).
  * SPLIT-22 is met on 93% to 98.7% of the rows, so the key change is a refinement. It can be mentioned in the
    notes; it is no basis for an option the curator must weigh.

**6. PROV-7: agree**

* Same remedy as mine: reword with the 47% overlap and the 95.6% agreement, and name the label-source difference
  (humans here, a rule there). The duplicate question belongs to `kepler_koi_disposition`'s review. No issue on this
  record.

**7. Label snapshot, metric citation, stale counts, trivial-rule text: agree, all text fixes**

* Add the published rule's 0.212 beside the random forest's 0.147.

**Net position**

* **Text fixes now (accepted):** points 5, 6 and 7, and the drift-note wording of point 3.
* **Change now:** drop the 15 radius-rule false positives (point 2).
* **For the curator:**
  * the 44 `ec`-flagged false positives (C or B);
  * three windows with a stated fact, or nine;
  * the 103 centroid-flagged false positives (recommend keep).
* **Keep with a note:** the other 15 unbacked false positives and the column auditor's 37.

</details>

<details><summary>Third round 2026-12-13: Critic</summary>

**Position: ship after changes.** The binary KOI-vetting task is real and not trivial, and the temporal split is the
right regime. But the false-positive class still holds rows whose labels a named rule set (the same reason issues 1, 5
and 6 dropped rows for). The window count departs from SPLIT-15 with no stated fact. The record's split evidence and
label-provenance text no longer describe the shipped rows.

Sources: the devil's advocate, column auditor, split auditor, claim auditor, domain practitioner and precedent
checker; one check of my own on the devil's advocate's frame (4,527 rows): the overlap of the suspect rows.

**Opening brief**

**1. 44 false positives carry the ephemeris-match flag, the rule issue 5 dropped rows for (validity; SEL-5, Must)**

* **Problem.** The archive's Q1-Q12 and Q1-Q16 KOI tables flag 44 shipped false positives `koi_fpflag_ec`. No planet
  candidate carries the flag (0 of 3,591). For 27 of them it is the only flag. Mullally et al. 2015
  §5.3 describe the match as a rule: "the same matching equations as C14", applied to "designate as false positives".
  Issue 5 dropped only the false positives whose contaminator is another TCE of the run. These 44 survived because
  their contaminator was not searched in DR24.
* **Effect.** 18 are in the newest window and 14 in the middle one. In the newest window they carry about 15% of the
  log loss: mean p(FP) 0.70, per-row log loss 1.49 against 0.55 for the other false positives. Dropping them moves
  LightGBM from 0.169 to 0.158 and RF from 0.147 to 0.135.
* **Rule.** SEL-5, partial-rule clause. Both of its facts hold row by row: the source names the rule, and the
  table's flag shows that it fired.
* **Remedy.** Drop the 44 (DA option B). The two early KOI tables are already source files, so only the flag column
  needs fetching. Fallback: drop only the 27 with no other flag.

**2. 30 false-positive labels no early disposition backs; 15 of them fit the radius rule issue 1 applied to the wrong radius (validity; SEL-5, Must)**

* **Problem.** The label matches the last early-table disposition for 4,497 of 4,527 rows. All
  30 others are false positives whose last early disposition is CANDIDATE. 15 of the 30 have an early-table
  `koi_prad` above 25 Earth radii, which is KSCI-19091 §6.1's "radius over 25 Earth radii relabelled false
  positive". Their shipped `tce_prad` is under 25, and issue 1 D dropped on `tce_prad`.
* **Independent count.** The column auditor matched by ephemeris and found 37 false positives on KOIs that are
  CONFIRMED (31), CANDIDATE (4) or NOT DISPOSITIONED (2) in the closed tables, with no FP disposition in either. The
  set does not overlap point 1 (0 rows in common).
* **Limit.** The cumulative table as downloaded on 2015-02-13 is lost. A follow-up result between the closed tables
  and that date could explain the 15 without a large early radius.
* **Rule.** SEL-5 partial-rule clause: "a row the documented label source does not back as it stood when the labels
  were set". For the 15 the named rule is also there. This is issue 10 B's standard applied to the disposition
  rather than to the KOI's name.
* **Remedy.** Drop the 15 radius-rule rows (both SEL-5 facts hold). For the other 15, the curator chooses between a
  drop under issue 10's standard and a note. Nine of the 30 sit in test windows.

**3. 103 Q1-Q16 false positives come from an automated centroid rule system (validity question; SEL-5 and the curator's "no samples set by deterministic rules", issue 6)**

* **Problem.** Mullally et al. 2015 §5.2: in Q1-Q16 the centroid decision came from a "rule-based system that seeks
  to emulate the behavior of TCERT". Vetters audited it only where it "reported a difficulty reaching a conclusion".
  103 shipped false positives carry its `koi_fpflag_co`, 72 of them in the newest window. Among the false positives
  of KOIs first named in Q1-Q16, 60% carry it, against 4% for older KOIs (column auditor).
* **Effect.** In the newest leak-probe period (KOI 5,841 and above), the FP share drops from 0.588 to 0.427 without
  them, so they make much of the drift flag (z +5.5). Dropping them moves LightGBM from 0.169 to 0.151; ROC AUC stays
  at 0.975 (column auditor).
* **Against my own point.** The source backs every one of these labels. The rule's inputs were Q1-Q16 statistics,
  not the shipped DR24 ones, and the published centroid cut does not fit them better than it fits the human eras
  (P(FP | cut) 0.889 against 0.833-0.879). The system's rows cannot be told from the audited ones.
* **Remedy.** A curator item, not a change now. At minimum, replace the drift note with this fact: from KOI 4,920 the
  false positives carry Q1-Q16 flags, 60% of them the automated centroid flag. Drop the 103 only if the curator reads
  issue 6 as covering rule systems inside TCERT's own vetting.

**4. Three windows where nine meet every floor, with the decision itself as the only reason (split; SPLIT-15, Must for the newest window, Should for the count; SPLIT-33)**

* **Problem.** SPLIT-15 says the count "aims at" SPLIT-33's target, here nine. Fewer windows are accepted only when
  the splits comment names "what stops more windows". The accepted warning names only the decision. Andrej's mark on
  issue 11 ("Option C: Forward windows on the KOI number, binary") names no count. The 3 came from the AI notes.
* **Evidence.** Nine windows of 251 rows train on 50.1% to 94.5% and hold 27 to 107 false positives each; the star
  filter removes no row. They give the same ranking with a third smaller SE: RF 0.141 (SE 0.016) against 0.147
  (0.025), LightGBM 0.160 (0.025) against 0.169 (0.042) (DA; split and claim auditors agree). All
  27 other accepted `splits_dimensions_off_protocol` warnings in the collection name a stopping fact (precedent
  checker). Kepler is the only one without.
* **Remedy.** Nine windows of 251 rows. The newest of them (KOI 5,007-6,250) almost coincides with the Q1-Q16
  delivery. The alternative is three windows with a fact about the data written as the reason. TP-9 rules out the
  per-window false-positive count as that fact.

**5. The split's evidence and text describe rows and labels that are not shipped (split; SPLIT-32 as amended, SPLIT-22, SPLIT-10 wording)**

* **Stale not-flat number.** The record's +0.040 (SD 0.012) was measured on 4,660 rows. Those included the 133 newest
  false positives that issue 10 removed afterwards. On the shipped rows the gap is +0.0135 (SD 0.0096): under 2 SD,
  so by the model test the newest period is no longer not flat (DA, 10 seeds).
* **The decision still stands on the class-share clause.** The FP share by sextile runs 0.130 to 0.310. My check:
  the rise survives with points 1-3's rows all removed, 0.119 to 0.268, so it is not made by
  the rule rows. The record should cite this clause and the shipped-row numbers, not the +0.040.
* **Wrong labelling-campaign statement.** The splits comment says "every label of the training side was set by the
  Q1-Q12 and Q1-Q16 vetting". By the activity that last dispositioned each row, the labels come from Q1-Q6 (1,135),
  Q1-Q8 (1,444), Q1-Q12 (817) and Q1-Q16 (1,131). So 57% come from the two earlier catalogues (DA; the claim auditor
  agrees). `task_summary.predicted` and the PROV-7 bullet repeat the same statement.
* **The order key dates the host.** It is the host star's KOI number, not the event's. 317 rows (7%) became KOIs in
  a later catalogue than their host number places them. Window 2's training side holds 516 such events, and window
  3 trains on 478 Q1-Q16 labels while testing 453 Q1-Q6 ones (split auditor; DA). This is no leak. It does
  contradict `time_of="label"` ("the time column dates the label").
* **Remedy.** Rewrite `predicted`, the label-source bullet and the splits comment with the four activities and their
  counts, and with "forward in the order KOIs were made; training sides also hold later re-dispositions of older
  KOIs". Restate the not-flat reason on the shipped rows. Also offer the split auditor's event-level key (first
  catalogue of the event's own KOI) as an option. It gives catalogue windows that need no exception (LightGBM 0.286,
  RF 0.202).

**6. The PROV-7 statement rests on a label difference the data does not show (provenance; PROV-6, PROV-7, Must)**

* **Evidence.** 4,512 of 4,527 rows match a cumulative KOI, which is 47% of that table. The shipped label agrees
  with its `koi_pdisposition` on 95.6-95.7% of them (DA, claim auditor, domain practitioner, measured separately).
  The domain practitioner sees one decision at one moment on the same objects. The remaining differences are of
  release: DR24 DV statistics against DR25 columns, and the 2015 TCERT call against the 2018 Robovetter call.
* **Remedy.** Here, reword the bullet: same decision, 47% overlap, 95.6% agreement, distinct in feature release and
  label vintage, with the label made by humans here and by a rule there. The duplicate question (PROV-6;
  tanzania_rural_water_points_2015 is the precedent) goes to `kepler_koi_disposition`'s own review. This record has
  no issue on it.

**7. Label snapshot, metric citation and stale counts (quality; USE-8, MET-6, text)**

* **Labels overturned since.** 198 labels (4.4%) have been overturned since 2015: 112 of the 3,591 planet candidates
  (3.1%) and 86 of the 936 false positives (9.2%), 40 of them now confirmed planets (domain practitioner). The share
  is uneven by class, and `fit_reason` does not mention it. Remedy: one line in `fit_reason` and the notes. Keep the
  labels as of 2015 (the practitioner's A).
* **Metric reason.** It cites McCauliff et al. §5 and says no cost is fixed. The confusion matrices are in §6.2 and
  §7.2-7.3, and §6.2 fixes a unit cost matrix (claim auditor). The conclusion survives under MET-6; fix the text.
* **Stale counts.** KIC values are missing for 169 stars / 216 TCEs, not 217 / 265. `tce_quarters` has 106 levels,
  not 109.
* **Trivial-rule comparison.** The splits comment sets the depth-3 tree (0.225) only beside the miscalibrated
  400-tree LightGBM (0.247). Name RF 0.147 and the published rule 0.212 too.

**Not pressed**

* **TP-4 (not Trivial) stands.** RF beats the untrained published rule (centroid cut plus same-period sibling) in 3
  of 3 and 9 of 9 windows, by 0.067 and 0.077.
* **The drift flag is not censoring.** The rise is in the source before any of our drops (0.22 to 0.67 by sextile).
* **12 A stands** under LEAK-9 as amended.
* **Binary log loss stands.**
* **The sibling features are not a leak.** They are the vetter's own same-period check, computed over all run TCEs.
* **The task gamer found nothing above noise.**

**Rebuttal (to the advocate's opening brief)**

**Conceded.**

* Advocate 1 (11 C stands on the class-share clause): conceded. My point 5 asks for text, not a split change.
  * My own check supports him: with every suspect row removed, the FP share still rises from 0.119 to 0.268.
  * The event-level catalogue key stays an option for the curator, not a demand. Only one post-Q1-Q12 delivery
    exists, which is a fair limit on it.
* Advocate 2 (not Trivial): conceded. I did not press it.
* Advocate 4 (PROV-7): conceded. We ask for the same remedy: reword the bullet here, and put the duplicate question
  on `kepler_koi_disposition`.
* Advocate 6 (the 15 radius-rule rows go): agreed.
  * The other 15 of the 30 and the 37: no named rule is shown, so SEL-5's second fact is missing. I accept a note
    for them, not a drop.
  * The 198 overturned labels: keep, with the `fit_reason` line (my point 7 said the same).
* Advocate 7 (12 A, metric, sibling summaries, earlier decisions): conceded.

**Disputed.**

* **Advocate 5: the 44 `ec`-flagged false positives, B against his C.**
  * I accept his reading of the letter. The flag is in TCERT's own record, so SEL-5's "source does not back it" fact
    is not met, and the drop rests on the curator's issue-5 standard.
  * That standard is decided practice, not a fresh weighing. Issue 5's CC drops false positives "as labels the
    eclipsing-binary contaminator match set or may have set".
  * Issue 5 dropped every twin whatever other flags it carried, because which flag decided "cannot be told".
  * The 17 with other flags are the same case. A second flag shows a vetter also saw another reason, not that the
    rule did not set the label.
  * C would keep 17 rows that issue 5 would have dropped had their contaminator been a TCE of the run. Only B applies
    issue 5 consistently.
  * On "the drop makes the task easier": issue 5 removed rule rows on the rule fact, not on difficulty. The same
    holds here.
* **Advocate 3: three windows.**
  * His use-case fact is the Q1-Q12 to Q1-Q16 boundary at about KOI 4,915. It does not argue for 754-row windows.
    Shipped window 1 straddles that boundary (478 Q1-Q12 rows and 276 Q1-Q16 rows). The newest of the nine
    251-row windows (KOI 5,007-6,250) nearly matches the Q1-Q16 delivery. So the boundary argues for nine, or for
    catalogue windows, not for three.
  * "Steadier per-window scores" from more false positives per window is the few-positives reason that TP-9 and
    SPLIT-16 exclude. He concedes this himself.
  * "No result changes" is no reason under SPLIT-15. The rule asks for the fact that stops more windows, and none is
    named. The nine also give a smaller SE.
  * My ask stays B, nine windows. A stays open only if the curator names a data fact that the boundary does not
    contradict.
* **Advocate 7, the centroid flag and the drift note.**
  * I agree the 103 stay unless the curator reads issue 6 more widely; that was my point 3 already.
  * Two disputes:
    * ROC AUC unchanged at 0.975 is not a reason, because the declared metric is log loss and it moves from 0.169
      to 0.151 (column auditor).
    * His text-fix list leaves out the drift note. The current note calls the newest period's rise population
      drift. Most of it, 0.588 to 0.427, is the Q1-Q16 automated centroid flag. That fact must replace the note
      whatever the curator decides on the rows.

**Net.**

* Agreed changes: drop the 15 radius-rule rows; the text fixes; the PROV-7 rewording; the snapshot note.
* Still contested, for the mediator:
  * the 44 against 27 `ec` rows (issue-5 consistency);
  * nine windows against three (SPLIT-15's missing stopping fact);
  * the drift-note rewrite.

</details>

<details><summary>Third round 2026-12-13: Claim audit</summary>

Read: the definition, the record's front matter and `## Comments`, the panel's claims, check, probes and context. Not
read: the decisions, the debated points, the record's `## Review`.

KOI tables with `koi_disposition`, `koi_pdisposition` and `koi_vet_date` (Q1-Q12, Q1-Q16, DR24, cumulative)
from the archive's TAP service, 2026-12-13; models on the 3 shipped windows and on 9 x 251 and 6 x 377 windows
built with the definition's own `Temporal`.

Models: LightGBM defaults, LightGBM 400 trees / rate 0.05 (the record's "untuned"), a lightly regularised LightGBM
(300 trees, rate 0.03, 15 leaves, min 40 per leaf, row and column subsampling 0.8/0.7; not tuned on these data), random
forest (500 trees, min leaf 2), depth-2 and depth-3 trees, logistic regression (median impute, scaled, no
`tce_quarters`); GBMs and forest 3 seeds. Binary log loss, lower is better.

**Claim table**

| # | Claim (where) | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 1 | 4,527 rows on 3,599 stars, 3,591 PC / 936 FP, 82 features (task_summary.row, bullet "Target") | rebuild | holds | | - |
| 2 | 79% PC shipped vs 23% of all labelled (fit_reason) | count | holds (79.3%) | | USE-8 |
| 3 | Windows of 754 rows: KOI 4,022-6,250 / 2,761-4,021 / 2,039-2,760; train 3,773 / 3,019 / 2,265 (83.3/66.7/50.0%); FP 234 / 221 / 98 (splits_comment) | rebuild splits | holds exactly | | SPLIT-14 |
| 4 | "a star's TCEs share [the KOI number] nearly always, and the filter removes no row" (splits_comment) | stars with >1 `koi_number`; train rows removed | holds, stronger: 0 stars with two numbers, 0 rows removed, 0 test stars in training (also at 9 and 6 windows) | | USE-10 |
| 5 | The KOI number "orders the KOIs by first detection" (bullet "Split by KOI order") | first table (Q1-Q12 vs Q1-Q16) of each row's matched KOI against its number | holds for 98.7%: 58 rows (3 FP) are KOIs new in Q1-Q16 on a host numbered in Q1-Q12, so the order dates them by the host's first KOI. 45 of them sit in the newest window's training side, 29 and 18 in the others' | | SPLIT-22 |
| 6 | "No gap: every label of the training side was set by the Q1-Q12 and Q1-Q16 vetting" (splits_comment); "label ... set by the human vetting team on the KOIs of the Q1-Q12 and Q1-Q16 catalogues" (task_summary.predicted; PROV-7 bullet) | our label against each table's own `koi_pdisposition` | conclusion (no gap) holds, wording refuted: only 1,939 of 4,527 rows (43%) have a disposition made in the Q1-Q12 or Q1-Q16 activity (agreement 99.7%, 6 rows FP where the early table says candidate). 2,588 rows (2,077 PC, 511 FP) are `NOT DISPOSITIONED` in both activity tables: the label came through the cumulative table from earlier activities or a confirmation. All are still before the 2015-02-13 build, so no gap is needed | | SPLIT-10, USE-8 |
| 7 | Leak probe 13: newest KOI period (5,841-6,250) FP share 0.584, z +5.5, "drift, not censoring" (bullet "Split by KOI order") | FP share by sextiles and 40 bins, shipped vs before the twin / no-KOI / early-KOI drops | holds. Shipped sextiles 0.15, 0.18, 0.18, 0.13, 0.29, 0.31; newest 40th 0.584 (all 113 rows are Q1-Q16 KOIs). Before our drops (5,638 PC/FP rows with a KOI number, rule-made rows out) the rise is already there and steeper: 0.22, 0.29, 0.21, 0.29, 0.50, 0.67. So it is in the source, not made by our class-specific drops; our drops flatten it | | SPLIT-32 |
| 8 | Three windows "fixed" by the curator's decision; "nine windows of about 250 rows would meet the training floor and the least test window" (splits_comment, accepted_check_warnings) | build 9 x 251 and 6 x 377 with the definition's Temporal | the feasibility part holds: 9 windows train on 50.1% to 94.5%, test 251 rows, 27 to 107 FP each, star filter removes 0. The "fixed by the decision" part is untested from the record: the CC line quotes option C as "Forward windows on the KOI number, binary", which names no count; the 3 is the implementation's | | SPLIT-15 (aim at SPLIT-33's 9 and name what stops more), SPLIT-14 |
| 9 | Untuned LightGBM 0.247 on the windows (0.359, 0.251, 0.130); defaults 0.169; depth-3 tree 0.225; prior 0.572 (splits_comment) | rerun | holds within implementation noise: 0.252 (0.366, 0.254, 0.137); 0.169 (0.238, 0.175, 0.094); tree 0.242 (0.314, 0.285, 0.128); prior 0.572 | | - |
| 10 | Implied: the depth-3 tree beating untuned LightGBM is no sign of a trivial task | compare the tree with fitted models | holds. The tree is 0.242 (ROC AUC 0.910); random forest 0.147 (0.978); lightly regularised LightGBM 0.123 (0.977). The 400-tree GBM ranks as well as the others (AUC 0.975) and loses only on calibration (overconfident). On 9 windows: tree 0.221, forest 0.139, regularised GBM 0.121 | | TP-4 |
| 11 | Not the task of `kepler_koi_disposition` (PROV-7 bullet) | archive `koi_disp_prov`; our labels against the cumulative disposition | facts hold, conclusion weakened. Every one of the 9,564 cumulative KOIs has `koi_disp_prov` = `q1_q17_dr25_sup_koi` (the DR25 call, as claimed). But our 4,512 matched rows are 47% of that table's KOIs, and our label agrees with its `koi_pdisposition` on 95.7% of them (79 our FP / their candidate, 113 our PC / their FP). Same decision (candidate or false positive), same objects; they differ in feature release (DR24 DV vs DR25 KOI columns), label vintage (2015 TCERT vs 2018 Robovetter) and our label-rule drops | | PROV-7, PROV-4 |
| 12 | Metric reason: "McCauliff et al. 2015 (section 5) ... report a confusion matrix and error rates ... without one chosen or a cost of each confusion" (metric) | read the paper  | refuted in two details. Section 5 is "Attributes"; the confusion matrices are section 6.2 (Table 1) and 7.2-7.3 (Tables 2-4). Section 6.2 does fix a cost matrix: "zeros along its diagonal and ones elsewhere. This corresponds to minimizing the total number of misclassifications", with training-frequency priors, reweighted in 7.3. KSCI-19091 section 8, tables 2-4: holds. Shallue and Vanderburg AUC: holds. The conclusion still holds under MET-6: a unit-cost matrix is the equal-cost habit MET-6 names | paper text | MET-6, MET-7 |
| 13 | Binary log loss from context (metric) | MET-8 fallback for binary; per-window prior | holds as the curator's choice (CC of issue 11 names binary log loss); MET-8's default for binary would be ROC AUC. Note: the windows' FP share runs 13% to 31% (prior log loss 0.39 to 0.66), so log loss also scores how a model handles the shifted base rate. That is what a probability metric is meant to score here, not a defect | | MET-8 |
| 14 | 350 shipped TCEs with a sibling within 1%, 343 FP, 37% of the 936 (bullet "Row context") | count | holds (350, 343, 36.6%) | | - |
| 15 | KIC values missing for "the 217 shipped stars ..., 265 shipped TCEs" (bullet "run's stellar block") | count `kic_teff` missing | stale: 169 stars, 216 TCEs on the 4,527 (the old figures date from before the KOI-order drop, not dated in the bullet) | | - |
| 16 | `tce_quarters`: "109 among the shipped TCEs; 68% hold all 17" | count | stale: 106 patterns, 67.2% (matches the dtypes probe's 106) | | - |
| 17 | 877 of the 4,630 unlabelled TCEs are KOIs, median KOI 6,791, past the newest shipped (6,250) (bullet "Selection") | count | holds | | SEL-* |
| 18 | 2, 1 and 0 test TCEs per window have a cross-star twin in training | not rerun | untested by me; the second round computed it on the same definition | - | LEAK-42 |
| 19 | Number format AUC 0.957; no exact copies (bullets) | from the leak probe | holds (probe output) | leak probe | LEAK-* |

**Refuted, weakened and untested, ranked**

1. **The PROV-7 bullet (claim 11): weakened.** The facts are right, but "not the task of" does not follow. Both records
   are now the same vetting decision (candidate or false positive) on overlapping KOIs: our rows cover 47% of the
   cumulative table's KOIs, with 95.7% label agreement. What differs is the data release of the features, the label
   vintage and our drops. `kepler_koi_disposition` is not built (AI-filled `TBD -> Yes`), so this blocks nothing
   here. Mildest remedy: reword the bullet to "the same decision on the KOIs of a later release (47% overlap, labels
   agree on 95.7%)". Then put a decision item on `kepler_koi_disposition`, not on this record: build it as the DR25
   variant, or keep one Kepler vetting task. Options and recommendation are for the mediator.
2. **Who set the label (claim 6): wording refuted, conclusion holds.** 57% of the rows (2,077 PC, 511 FP) were not
   dispositioned in the Q1-Q12 or Q1-Q16 activity. Their label is the cumulative table's earlier disposition or a
   confirmation. "Every label of the training side was set by the Q1-Q12 and Q1-Q16 vetting" and
   `task_summary.predicted` say more than the tables show. Mildest remedy, text only: "the KOI dispositions of the
   cumulative table as of 2015-02-13: the Q1-Q12 and Q1-Q16 vetting for 43% of the rows, earlier activities or
   confirmations for the rest; all set before the labels were built". The no-gap conclusion stands.
3. **Metric reason (claim 12): two factual errors.** The section is wrong (5 should be 6.2 and 7.2-7.3), and the paper
   does fix a cost (unit costs, minimum error rate). Remedy, text only: cite 6.2 and Tables 1-4, and say the paper's
   unit-cost matrix and error rate are the equal-cost habit MET-6 sets aside. The declared metric does not change.
4. **Three windows "fixed by the decision" (claim 8): untested from the record.** The quoted mark names no count.
   SPLIT-15 asks for SPLIT-33's 9 where floors allow, and here they do. Measured: 9 x 251 (mean LightGBM defaults
   0.160, forest 0.139, regularised GBM 0.121, tree 0.221, untuned GBM 0.241, prior 0.569) gives the same model
   ranking as 3 x 754 (0.169, 0.147, 0.123, 0.242, 0.252, 0.572). The smallest FP count in a 251-row window is 27.
   So nine windows are feasible and change no conclusion. The count is the curator's call: confirm 3 with him, or move
   to 9. If 3 stays, the accepted warning should cite his CC line for the count, not the option.
5. **Stale counts (claims 15, 16):** KIC missing 169 stars / 216 TCEs (not 217 / 265); `tce_quarters` 106 patterns,
   67% (not 109, 68%). Text only.
6. **Minor (claim 5):** 58 rows (1.3%, 3 FP) are later KOIs on older hosts, ordered by the host's first KOI. "Orders
   the KOIs by first detection" is true of hosts. No action needed beyond the word "host's" if the text is touched.

**Answers to the main session's questions**

* **3 vs 9 windows:** 9 x 251 meets the floors (train 50.1% to 94.5%, 27 to 107 FP per window, filter removes nothing)
  and gives the same ranking and nearly the same means (table in item 4). Nothing in the data stops nine. The count
  is a curator choice that the record attributes to a mark that does not state it.
* **Drift flag (z +5.5):** real and from the source. The FP share rises along the KOI order before any of our
  class-specific drops (0.22 to 0.67 by sextile). After them it is 0.15 to 0.31. The newest 40th (0.584) is all
  Q1-Q16 KOIs. Not censoring, and not made by the curation.
* **Depth-3 tree 0.225 vs untuned LightGBM 0.247:** not a trivial-rule sign. The untuned 400-tree GBM is
  overconfident: its AUC 0.975 matches the forest's 0.978. A forest (0.147) and a lightly regularised GBM (0.123)
  halve the tree's 0.242 (AUC 0.910). The tree reads the flux-weighted centroid statistic, the same-period sibling
  count and the centroid offset, the vetters' own centroid and secondary tests, and leaves a third of the loss to the
  methods.
* **Duplicate of `kepler_koi_disposition`:** the same decision on overlapping objects (47% of its KOIs, 95.7% label
  agreement), different releases. Settle it on that record (item 1).

No new leak, copy or label rule found. Rows, split and features stand as built. Every finding is a text fix or a
curator confirmation.

</details>

<details><summary>Third round 2026-12-13: Column audit</summary>

Definition at head efa5391b, 4,527 rows x 82
features, binary (planet candidate 3,591 / false positive 936), 3 forward windows on `koi_number` (not an input).
I read the definition, the README, the record's front matter and `## Comments`, the panel's check, context and
probes. I did not read the `## Review` section, the decisions, the debated points or any earlier round's
evidence. (I opened the first round's copy of the KSCI-19091 text once by mistake with a grep for "radius". It showed
only the attribute list, and I used none of it.)

The KOI tables with dispositions, false-positive flags and radii were pulled from the archive's TAP service on
2026-12-13.

**Files of the release**

The release is one table (`q1_q17_dr24_tce`, 158 columns), and the definition reads all of it. It also reads the
KIC values of the run's stars and the archive's four KOI tables, which it uses only for masks and ordering. The DR25
bootstrap file still sits in the warehouse but is no longer read, and the curation notes say why (the
non-transiting class is gone). No file is left out without a reason. The KOI tables are fetched with only four
columns (`kepid, kepoi_name, koi_period, koi_time0bk`). The same tables also hold `koi_disposition`,
`koi_pdisposition`, `koi_vet_date` and the four `koi_fpflag_*`. Those columns are what findings 1 and 2 rest on,
and the definition never reads them.

**Column table**

The prediction point (first bullet of `curation_comments`) is the delivery of the DR24 run. All features are
outputs of that run, pre-mission KIC values, or values computed from them. "Known" below means known at that point.
AUC is the single-feature ROC AUC for false positive against planet candidate on non-missing rows.

| column(s) | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| `ra`, `dec` | target position (deg) | yes, pre-mission | float, no missing | fine (AUC 0.63 / 0.57, galactic latitude ~ blend rate) | - |
| `tce_fwm_sra`, `tce_fwm_sdec` (+`_err`) | flux-weighted centroid position (RA in hours) | yes | float; near-copies of ra/dec (Spearman 1.000, `ra - 15*sra` up to 0.12 deg), not exact; centroid placeholder 0/-1 → missing | fine (CLEAN-5 covers exact copies only) | CLEAN-5 |
| `tce_fwm_srao`, `_sdeco`, `_prao`, `_pdeco` (+`_err`) | flux-weighted centroid offsets in and out of transit, and their significances | yes | float; placeholders → missing (0.7-1.0%) | fine | CLEAN-10 |
| `tce_fwm_stat` | flux-weighted centroid motion statistic | yes | float; -1 → missing; not a percentage (noted) | fine; best single feature (AUC 0.88), a vetting diagnostic | - |
| `tce_dicco_*`, `tce_dikco_*` (mra, mdec, msky, +`_err`) | difference-image centroid offsets from the out-of-transit centroid and from the KIC position | yes (DR24 values) | float; 0 with error -1 → missing (1.3-1.5%) | fine as features. Their earlier-run counterparts drove the Q1-Q16 automated centroid flag: see finding 2 | SEL-5 (question) |
| `tce_plnt_num` | order in which the pipeline found the TCE on the star | yes | int 1-6 | fine (FP share 24% for 1, 11% for 2-3, under 2% after) | - |
| `tce_count_on_star` | TCEs the run found on the star, over all 20,367 | yes | int; computed per star, no labels | fine (row count via other test rows: LEAK-9, standing rule) | LEAK-9 |
| `tce_num_transits`, `tce_dof1`, `tce_dof2` | transits observed and the dof of the two chi-square tests | yes | float/int; 0 → missing on failed fits (5); `dof1`/`dof2` near-copies of `num_transits` (Spearman 0.999), not exact | fine | CLEAN-5 |
| `tce_max_sngle_ev`, `tce_max_mult_ev` | single and multiple event statistics (MES) | yes | float | fine | - |
| `tce_robstat`, `tce_chisq1`, `tce_chisq2` | robust statistic and chi-square vetoes of the search | yes | float | fine | - |
| `tce_model_snr`, `_dof`, `_chisq`, `tce_rsnrmes`, `tce_full_conv` | transit-fit SNR, goodness, SNR/MES, converged flag | yes | float/int; -1 → missing on failed fits (0.4%); `rsnrmes` checked = SNR/MES (max rel. diff 0.001); `full_conv` is a 0/1 flag kept numeric | `full_conv` could be categorical by CLEAN-14 (yes/no flag), but tree models treat it the same; fine | CLEAN-14 (cosmetic) |
| `tce_time0bk` (+`_err`) | transit epoch (BKJD) | yes | float | fine (AUC 0.66: first-transit time, i.e. short periods) | - |
| `tce_period`, `_duration`, `_ingress`, `_depth`, `_impact`, `_ror`, `_dor`, `_incl` (+`_err`) | transit-fit parameters | yes | float; errors 0 → missing on failed fits | fine | CLEAN-10 |
| `tce_bin_oedp_stat` | odd/even depth statistic | yes | float; 0 on failed fits → missing; 26 zeros on good fits kept | fine | CLEAN-10 |
| `tce_mesmad`, `tce_minmes`, `tce_maxmes`, `tce_minmesd`, `tce_maxmesd`, `tce_rmesmad`, `tce_rminmes` | weak-secondary test | yes | float; placeholders → missing (none shipped); `rminmes` = abs(minMES)/MES and `rmesmad` = MES/MAD checked (max rel. diff 0.0006 / 0.001); one `tce_maxmes` = 0 (an FP), plausible | fine | - |
| `tce_quarters` | 17-character bit string, Q1..Q17 with data in the search | yes | category, 106 levels (dtype probe); leading zeroes restored. Per-quarter coverage: PC and FP shares agree within 0.06 for every quarter, and Q17 coverage is 0.946 / 0.950. So there is no sign that FP hosts were dropped from late target lists | fine. A bit string read as a category is a fair encoding; its count or the 17 bits would be the "meaning" form, but CLEAN-2 leaves encoding to the pipeline | CLEAN-14 (answer to the dtype flag) |
| `boot_fap`, `boot_mesthresh`, `boot_mesmean`, `boot_messtd` | DR24 bootstrap false-alarm statistics | yes | float; -1 → missing (0.3%) | fine (the 9.3-bootstrap rule labelled only NTP, which is gone) | - |
| `kic_teff`, `kic_logg`, `kic_feh`, `kic_radius` | pre-mission KIC values | yes (2011) | float; missing on 216 rows / 169 stars (4.8%), FP share 31% there vs 20% (stars the KIC did not classify; the missingness is pre-mission, not caused by the outcome) | fine. The curation note's "217 shipped stars, 265 shipped TCEs" is stale (it counts the 4,988 rows) | text fix |
| `kic_planet_radius` | `tce_ror` x KIC radius x 109.1 | yes | float, computed per row | fine | - |
| `sibling_nearest_period_log_ratio`, `_ratio_offset`, `_mes_ratio`, `siblings_within_1pct_period` | the star's other run TCEs, labelled or not | yes (all the run's TCEs) | float/int; missing (0 for the count) on single-TCE stars | fine. `_ratio_offset` AUC 0.956 on rows with a sibling, and `siblings_within_1pct_period` > 0 for 343 FP / 7 PC. The missing share climbs from 0.34 to 0.77 along the KOI order (sextiles). That is population, not recording: the values come from one run for every row, and later KOIs sit more on single-TCE stars. The check's info (7.1% vs 10.9% non-zero) is the same population effect | fine | - |
| `koi_number` (not a feature) | lowest KOI number matched | dated by the vetting | int, orders the rows only | fine as order key | - |
| `kepid` (not shipped) | star | - | split filter only | fine | - |

None of the 82 columns is post-outcome on its own and none needs a dtype change. The two findings below are about
labels that the definition's own KOI source shows are not what the vetting recorded, or were set by an automated
test on these columns' earlier versions.

**Problems, ranked**

**1. 37 shipped false positives sit on KOIs the closed tables list as CONFIRMED or CANDIDATE (label not backed by the source)**

* Fact: I matched each shipped TCE to the Q1-Q12 and Q1-Q16 KOI tables with the
  definition's own tolerances (same star, period within 0.1%, epoch within 6 h). 37 of the 936 shipped false
  positives match a KOI whose disposition in those closed tables (vetted by 2014-12-18) is CONFIRMED (31), CANDIDATE
  (4) or NOT DISPOSITIONED (2), and neither table gives that KOI a FALSE POSITIVE disposition. 41 of the 936 match a
  KOI that is CONFIRMED in today's cumulative table (36 of them a Kepler-data CANDIDATE there). 29 of those 41 got
  the Autovetter's own `PC` vote. They are small planets (median `tce_prad` 1.95) and none is over 25 Earth radii,
  so the radius relabel did not make them. For contrast, 2,652 shipped planet candidates match CONFIRMED KOIs, so
  the label build maps CONFIRMED to planet candidate.
* Where: 25 only ever train, and 12 are in test windows (w3 2, w2 5, w1 5).
* Why it matters: under the SEL-5 partial-rule clause, "a row the documented label source does not back as it stood
  when the labels were set" goes. The definition's KOI mask checks only that a KOI is named, not what disposition it
  carries. The second condition of the clause, a named rule that would have set the label, is plausible (the
  contaminator ephemeris match adds false positives, and the twin test only finds contaminators that are run TCEs)
  but I have not shown it.
* Options: A drop the 37 false positives whose early-table KOI is CONFIRMED or CANDIDATE with no FP disposition
  (the same grounds as the earlier "KOI not vetted by then" drop). B keep them with a note on the count.
  Recommendation: A. It is a mask on the KOI tables the definition already reads, with two more columns fetched.
  It costs 4% of the false positives.

**2. The newest KOIs' false positives come partly from Q1-Q16's automated centroid test, and that is most of the drift flag**

* Fact:
  * 263 shipped rows are KOIs first named in Q1-Q16 (KOI ≥ 4,920), all in the newest window. Their FP share is 42%,
    against 19% for earlier KOIs.
  * Of their false positives, 95% carry a Q1-Q16 FP flag and 60% the centroid-offset flag (`koi_fpflag_co`). Among
    the false positives of earlier KOIs the figures are 10% and 4%.
  * 103 shipped false positives carry the centroid flag, 72 of them in the newest window.
  * The record itself says the Q1-Q16 centroid tests "were run by an automatic rule system and audited by vetters
    where it could not decide". A depth-2 tree on four shipped DR24 centroid columns recovers 81% of the
    centroid-flagged false positives (85% among the Q1-Q16 KOIs) and catches 6 of 3,591 planet candidates.
  * In the newest leak-probe period (KOI ≥ 5,841, 114 rows) the FP share is 0.588, and 0.427 without the
    centroid-flagged ones.
* What it does to the task (windows as shipped, LightGBM defaults x 3 seeds):

  | rows | log loss (w1, w2, w3) | mean | ROC AUC | prior |
  |---|---|---|---|---|
  | shipped | 0.238, 0.175, 0.094 | 0.169 | 0.974 | 0.572 |
  | centroid-flagged FPs dropped (103) | 0.193, 0.173, 0.088 | 0.151 | 0.975 | 0.528 |
  | shipped, 12 DR24 centroid columns dropped | 0.260, 0.261, 0.103 | 0.208 | 0.956 | 0.572 |

  The ranking does not change when these rows go (AUC 0.974 to 0.975), so models do not simply replay the rule. The
  centroid columns are worth 0.039 log loss: they are the vetters' main diagnostics and should stay.
* Why it matters: leak probe 13's z +5.5 "drift" in the newest KOI period comes largely from a change in how labels
  were made at KOI 4,920 (Q1-Q16 FP flags with an automated centroid test). It is not a shift in the sky. This is a
  label-process change inside the history, my role's point 4.
* Options: A keep, and replace the drift note with this fact (from KOI 4,920 the false positives carry Q1-Q16 flags,
  60% of them the automated centroid-offset flag, and that is most of the newest period's FP rise). B drop the 103
  centroid-flagged false positives under the curator's "no labels a deterministic rule set" (they cannot be split
  into the ones the system decided and the ones vetters audited). Recommendation: A. The source backs every one of
  these labels, the shipped columns are a later run's version of the rule inputs, and dropping the rows leaves the
  difficulty unchanged. B is the consistent choice only if the curator reads the 2026-12-09 rule as covering rules
  inside TCERT's own vetting.

**3. Stale counts in the curation notes (text only)**

* "missing for the 217 shipped stars the KIC gives no parameters, 265 shipped TCEs": now 169 stars and 216 TCEs.
* `tce_quarters` "109 among the shipped TCEs": now 106 levels.

**Checked and found fine (no finding)**

* No exact copies among features. The near-copies (`ra`/`tce_fwm_sra`, `dec`/`tce_fwm_sdec`,
  `tce_num_transits`/`tce_dof1`/`tce_dof2`, the FWM error pairs) are distinct measurements.
* The derived ratios (`tce_rminmes`, `tce_rmesmad`, `tce_rsnrmes`) match their documented formulas.
* No missing-pattern step within the history. The missing shares by KOI sextile are flat (at most 0.04) for every
  column except the sibling block, which is population, as explained in the table.
* `tce_quarters` shows no target-list selection by class.
* No feature reads labels, KOI status, the provenance codes or the run's stellar block. `tce_nkoi`, `tce_ioflag`,
  `av_*`, the provenance codes and the stellar block are all dropped, as they should be.

</details>

<details><summary>Third round 2026-12-13: Split audit</summary>

**Verdict: right with notes.** A temporal split on the order in which events became KOIs fits the use case, and the
windows meet every floor. Two things need the curator. First, the order key is the host star's KOI number, not the
event's own: 7% of the rows sit earlier in the order than when they became KOIs, and most of them land in training for
windows 2 and 3. Second, nothing in the use case argues for three windows of 754 rows. Nine windows also meet the
floors, and catalogue windows (one per KOI delivery) are the length the use case gives.

Run on the participant kit (4,527 rows), the raw TCE table, the definition's four KOI tables, and three more
archive KOI tables downloaded 2026-12-13 by
TAP (`q1_q6_koi`, `q1_q8_koi`, `q1_q17_dr25_koi`; copies in this folder). The definition's `koi_number` is
reproduced on all 4,527 rows. Models: LightGBM with defaults and with 400 trees / learning rate 0.05 (3 seeds each),
random forest with 500 trees (3 seeds), logistic regression, a depth-3 tree, and the training prior. Metric: binary
log loss.

**Ranked findings**

1. **The order key dates the host star, not the event (rebuilt-order check, SPLIT-22; ORDER.order).**
   `koi_number` is the lowest KOI number a TCE matches, and that number belongs to the host star. A planet added
   later to an old host therefore takes the host's old number. To test the order, each event was dated against an
   independent source: the first archive catalogue its own KOI name appears in (Q1-Q6, Q1-Q8, Q1-Q12, Q1-Q16).
   * The KOI-number ranges of the catalogues overlap. Names new in Q1-Q16 run from KOI 99 to 6,251, names new in
     Q1-Q12 from 142 to 4,914.
   * Spearman correlation with the event's first catalogue is 0.78; with the host's first catalogue it is 0.84.
   * 317 shipped rows (7.0%; 300 planet candidates, 17 false positives) became KOIs in a later catalogue than their
     host number places them.
   * Rows in a window's training side that became KOIs later than the window's earliest test rows: window 1, 47;
     window 2, 516 (31 later than the test median); window 3, 302.
   * Window 3 tests KOIs 2,039-2,760. 540 of its 754 rows are Q1-Q6 KOIs, the same catalogue as most of its training
     rows, so it is not a later campaign. Training also holds 302 events vetted in Q1-Q8 or later.
   * Removing those rows puts windows 2 and 3 at 55.3% and 43.4% training. LightGBM (defaults) goes
     0.169 → 0.196, logistic regression 0.239 → 0.289, random forest 0.144 → 0.149. Fewer training rows confound
     these changes, so this is not a measured leak size.
   * The star filter removes no row (0 training rows share a test star), as the splits comment says.
   * Mildest remedy: order by the event's own first catalogue, with the KOI number inside it. The dated tables are
     the check the record already names. Under that key, catalogue windows exist (finding 2).

2. **The window length and count are not argued from the use case (SPLIT-12, SPLIT-15).** The use case's actor is a
   vetting team that refits at each KOI delivery, so the natural window is one catalogue. The shipped 754-row
   windows exist only to tile the newest half. Window 1 mixes the Q1-Q12 tail (478 rows) with Q1-Q16 (276), and
   window 3 sits inside Q1-Q6. The options, measured on the same rows:

   | Option | Windows (test rows, false positives, training share) | LGBM defaults | RF | depth-3 tree | LGBM 400/0.05 | logistic reg. | prior |
   |---|---|---|---|---|---|---|---|
   | Shipped: 3 × 754 rows on the host KOI number | 754/234/83.3%, 754/221/66.7%, 754/98/50.0% | 0.169 | 0.144 | 0.227 | 0.247 | 0.239 | 0.572 |
   | 9 × 251 rows, same key, newest half | train 94.5% … 50.1%; false positives per window 107, 56, 71, 107, 52, 61, 38, 34, 27 | 0.160 | 0.139 | 0.191 | 0.236 | 0.221 | 0.569 |
   | Catalogue windows on the event's first catalogue | Q1-Q16 new 323/116/91.3%, Q1-Q12 new 1,029/278/67.4%, Q1-Q8 new 670/193/51.6% | 0.286 | 0.202 | 0.240 | 0.391 | 0.357 | 0.666 |
   | Shipped minus events vetted after the test window starts | 82.3%, 55.3%, 43.4% | 0.196 | 0.149 | 0.215 | 0.271 | 0.289 | 0.579 |

   * **Nine windows** meet every floor: training ≥ 50.1%, 251 scored units, at least 27 false positives per window.
     They reach SPLIT-15's target of 9 (two thirds of 4,527 is ≥ 2,500 units, so 3 × 3). The model ranking matches
     the shipped split. The newest 251 rows (KOI 5,007-6,250, all Q1-Q16) are the hardest window: LightGBM 0.312,
     random forest 0.209. The only stated reason for three windows is the curator's decision (issue 11 C), which the
     definition records.
   * **Catalogue windows** need no exception and keep every row in its own delivery. They are about twice as hard:
     the new deliveries are where the false-positive share moved.
   * **Model ranking** (log loss) is random forest first and the prior last in every option. LightGBM defaults and
     the depth-3 tree swap places under catalogue windows.
   * Recommendation for the curator: catalogue windows if the event-level key is accepted (finding 1). Otherwise
     nine windows of about 251 rows on the current key, or keep three with the reason stated as the curator's
     choice.

3. **The drift flag is a change in which events became KOIs, the regime the split should test, not censoring.**
   * False-positive share by KOI-number decile: 0.17, 0.12, 0.19, 0.21, 0.16, 0.12, 0.19, 0.22, 0.37, 0.33.
   * By the event's first catalogue: Q1-Q6 13.9% (2,505 rows), Q1-Q8 28.8% (670), Q1-Q12 27.0% (1,029), Q1-Q16 35.9%
     (323).
   * Leak probe 13 shows two batches, not one end effect: KOI 3,732-3,952 at 0.531 (z +4.8) and 5,841-6,250 at 0.584
     (z +5.5). The newest periods also hold rows, so this is not a cut.
   * Reading: a change in which events were admitted as KOIs, a population shift a deployed model meets. It argues
     for the temporal split and against folding back to star-grouped folds.
   * Consequence for scoring: per-window difficulty differs a lot (prior log loss 0.664, 0.661, 0.392). The mean is
     carried by windows 1 and 2.
   * Open question, not tested: what made the 5,841-6,250 batch 58% false positives (a supplementary pass in the
     Q1-Q16 catalogue?). One sentence in the notes if the source says.

4. **Floors (SPLIT-14).** All met; no exception needed as shipped.
   * Training shares: 83.3%, 66.7% and 50.0% (2,265 / 4,527 = 50.03%, right at the floor).
   * Each window holds 754 scored units; the smallest class per window is 98 false positives.
   * Purging later-vetted events (finding 1) would put window 3 at 43.4%. That needs a curator exception, or
     catalogue or nine windows instead.

5. **Trivial-rule check: not Trivial.**
   * Reproduced: depth-3 tree 0.227 against LightGBM (400 trees, learning rate 0.05) 0.247 on the shipped windows.
   * That LightGBM configuration is miscalibrated under the shift; its ROC AUC is 0.976. LightGBM with defaults
     scores 0.169 and random forest 0.144. The tree's ROC AUC is 0.918 against 0.978.
   * Under catalogue windows the tree (0.240) beats both LightGBMs, but random forest stays well ahead (0.202).
   * The gap is a calibration effect of boosting on shifted test windows, not a sign that a shallow rule solves the
     task.

6. **Label timing and training history (notes, untested).**
   * Every label comes from the 2015-02-13 KOI table. Training labels of old KOIs may include revisions made after
     the test KOIs existed. The downloaded tables carry no dispositions, so this was not measured.
   * Every row's features are the DR24 run's (Q1-Q17 data). The windows therefore test later-detected KOIs on today's
     statistics: a selection shift, not the history a team refitting at each campaign held. This is consistent with
     the stated actor (the team at the DR24 delivery) and worth one line in the time notes.
   * No gap is needed: the order dates the KOI, and every label is fixed before any test.

7. **Tree walk (SPLIT-36).**
   * From the record's type `Survey`: [SUR.meets]. KOIs arrive in catalogue rounds, so the surveyed population at a
     later round, then the order step on the round key. [ORDER.order]: yes, rebuilt from an id issued in sequence,
     but the independent check (finding 1) puts 7% of rows out of order. [ORDER.windows]: yes. [ORDER.small]: no (the
     table is above the 2,500-unit tier). → **L-ORDER.windows**, the leaf the definition names.
   * The tree's time key for rounds is the round itself (the catalogue), not the host's number.
   * The KOI table also reads as an Expanding science catalogue: [CAT.next-items] yes, [CAT.entry-date] yes, rebuilt
     from the dated tables, [CAT.arrival] yes (the false-positive share moves with entry), [CAT.windows] yes,
     [CAT.small] no. → **L-CAT.entry-date**, where an item keys on its own first date. That is the same remedy as
     finding 1.
   * Either way the split is temporal. The collection type (Survey or catalogue) is for the curator.

**Not my question but seen**

PROV-7: 4,512 of 4,527 rows match a cumulative KOI, so the objects overlap `kepler_koi_disposition`. Units, columns
and labels differ, as the record says. Not tested further.

</details>

<details><summary>Third round 2026-12-13: Domain practitioner</summary>

Role: a member of a Kepler-style vetting team (TCERT, or the people who built the Autovetter and the Robovetter). The
pipeline has delivered a run, a signal has been made a KOI, and I decide whether it is a planet candidate that goes on
to follow-up and the catalogue, or an astrophysical false positive.

Read: the definition (task_summary, curation_comments, metric, split), the generated README, the record's front
matter and `## Comments` (not `## Review`), the panel's check and context, the probe summaries, the use-case and
metric rules, PROV-4 to PROV-7, and the record `kepler_koi_disposition`. I did not read the decisions or the debated
points.

The shipped rows were rebuilt with the definition's own `_load_raw` and `_clean`, matched to their KOI names with
the definition's tolerances and joined to the archive's live KOI dispositions (NASA Exoplanet Archive TAP:
`cumulative`, `q1_q16_koi`, `q1_q12_koi`, 2026-12-13).

**Verdict**

**Fit: approximate.** This is the real KOI dispositioning decision, made on the pipeline's statistics as the Autovetter
made it. The gaps:

* The labels are a 2015 snapshot of human dispositions. About 4% of them have been overturned since (measured below).
* The false-positive class keeps only the residue left after the rule-made labels were dropped, so the test rows are
  not the KOI mix a vetter faces.
* Neither the light curve nor the DV report plots are in the table.

I agree with `fit="approximate"` and its stated reason. The label-snapshot point is missing from that reason.

**The metric scores the decision: yes.** I would keep binary log loss.

**Duplicate of `kepler_koi_disposition`: as a vetting task, yes in substance.** Both tasks are the same actor, moment,
decision and objects, and differ only in release. See section 6.

**1. Inputs at the moment of the decision**

* **What I have:** every shipped feature. They are the DV statistics I read when I disposition a KOI: the transit fit,
  odd/even depth, weak secondary (`tce_maxmes`, `tce_minmes`), centroid offsets (`tce_fwm_*`, `tce_dicco_*`,
  `tce_dikco_*`), the ghost diagnostic, the bootstrap, and the star's other TCEs. The sibling summaries encode what I
  check on every multi-TCE star: is there a second TCE at the same period (primary and secondary of an eclipsing
  binary), or at a period ratio near a whole number? Replacing the run's stellar block with the pre-mission KIC was
  correct. That block took spectroscopic and asteroseismic values that existed only because the star had already been
  followed up.
* **What I always have but the table lacks:**
  1. The phase-folded light curve and the DV one-page report. TCERT vetted from the plots, so this gap matters most.
     It is SEL-12 territory, accepted because the field's own tool on this table (the Autovetter) was tabular.
  2. The ephemeris match against other stars and the Kepler eclipsing-binary catalogue. It flagged many of our false
     positives. The rows it labelled were dropped (the twin drop), but no feature carries a "matches a known EB
     ephemeris" flag. A vetter has that flag at the decision; it is legitimate and documented (Coughlin et al. 2014).
     This is a gap in the inputs, not a leak.
  3. The Kepler magnitude (KIC `kepmag`, pre-mission). It is not shipped. It barely separates the classes here
     (cumulative `koi_kepmag` means 14.34 for false positives, 14.40 for candidates), so this
     is a small omission and adding it is optional.
* **What I would not have:** nothing shipped. `koi_number` (when the KOI was issued) is correctly an ordering key, not
  an input. One small time inversion: the features come from the Q1-Q17 run (2015), while the test KOIs were
  dispositioned in 2013-2014 on Q1-Q12 or Q1-Q16 data. At the DR24 delivery I would hold DR24 features for every TCE
  and the earlier labels, which is the setup here, so this is consistent with the Autovetter's real use.

**2. The target**

The target is TCERT's planet-candidate or false-positive call as the Autovetter's training set holds it. That is the
call I make, so it is a direct target at the right resolution. What I act on is a probability: the Autovetter output
posteriors, and DR25 later published a disposition score and reliability.

**Measured: how stable the 2015 call is.** I joined the 4,527 rows to the archive's live cumulative table (4,510 rows
match a KOI; 17 rows' KOIs are not in it):

| shipped label | now CONFIRMED | now CANDIDATE | now FALSE POSITIVE | not in table |
|---|---|---|---|---|
| planet candidate (3,591) | 2,652 | 822 | **112 (3.1%)** | 5 |
| false positive (936) | **40** | **46** (86 = 9.2%) | 838 | 12 |

* The shipped label and today's `koi_pdisposition` agree on 4,317 of 4,510 rows (95.7%).
* The labelled false positives on now-planet KOIs are not marginal signals. They include deep, high-MES events on
  KOIs that are now confirmed (for example a 3.04-day event at MES 706, a 3.12-day event at MES 1,149, a 1.71-day
  event at MES 1,783). Only 20 of the 86 have a TCE of the same star within 1% in period.
* By KOI number, old KOIs carry the most: 51 of the 379 false positives below KOI 2,039 (13%), against 15 of 232 in
  KOI 4,022-6,250.
* No per-row label source exists, so I cannot say which of the 86 TCERT called false positive and later rescued, and
  which a contaminator or EB-catalogue match set. The second kind would be a rule-made label of the sort the record
  drops elsewhere.

Options, one decision item:

* (A) Keep. The target is the vetting call as of the 2015 label download, which is what the use case imitates. Name
  the 198 later-overturned labels (4.4%) in `curation_comments` and `fit_reason`.
* (B) Drop the 198 rows where the 2015 call and today's archive disposition disagree, as contested labels.
* (C) Relabel to today's disposition. Rejected: for 4,510 of 4,510 matched rows the current provenance is
  `q1_q17_dr25_sup_koi`, the fully automated DR25 Robovetter's rule-based call, which is the kind of label this record
  removes.

Recommendation: **A**. A vetter's model is trained on the dispositions available at the time. B tunes the test labels
with hindsight the actor lacks, and it is class-specific (9.2% of false positives against 3.1% of candidates), so it
would make the task easier for a non-target reason.

**3. Rows and test data against my decisions**

* **Unit:** one row is close to one KOI decision. Of the 4,527 rows, 4,489 distinct KOIs match: 56 rows share 18
  KOIs, mostly false positives (28 rows labelled false positive on KOIs that are false positive). One KOI decided
  through several TCEs counts several times. This is small, but worth a line in the notes.
* **Windows:** the windows stand in for "the next KOIs". The KOI number does track vintage. KOI numbers 4,915-6,250
  are all Q1-Q16 KOIs, and everything below 4,915 is 97% Q1-Q12. The newest
  window (KOI 4,022-6,250) mixes 477 Q1-Q12 and 272 Q1-Q16 KOIs.
* **The true next batch is absent:** the DR24-new KOIs (6,312+, 877 of them among the unlabelled TCEs) carry no label.
  This is part of the approximate fit.
* **Order inversion:** the KOI number belongs to the host star, so planets found later on old hosts sit early in the
  order. Window 1 trains on 45 Q1-Q16 and 12 later KOIs below KOI 4,022 while testing 477 Q1-Q12 KOIs, about 1.5% of
  its training rows. It is minor and a consequence of the documented "lowest KOI number" key.
* **Three windows against nine:** the real history has one boundary a vetter lived through, Q1-Q12 to Q1-Q16, at KOI
  about 4,915. Three windows of 754 rows give more stable scores than nine windows of about 250 rows with 30-80 false
  positives each. From the use case, I see no reason to prefer nine.
* **The drift flag:** the false-positive share rises along the KOI order to 0.584 in the newest period, z +5.5. This
  is the known domain trend: later KOIs are fainter, shallower and longer-period signals, and the Q1-Q16 vetting
  promoted more marginal events. A vetter faces exactly that, so it is drift to test, not an artefact.
* **Class mix:** the shipped false-positive share is 21% (window test shares 0.31, 0.29, 0.13). The archive's KOI mix
  is about 50% false positives (4,839 of 9,564), because the easy false positives (contaminator twins, same-period
  secondaries) were removed as rule-made. The test therefore holds the harder KOI-level cases. This is already in
  `fit_reason`.

**4. Would I use the model?**

Yes, the way the Autovetter was used: as a calibrated prior that ranks KOIs and lets humans spend their time on the
ambiguous middle, never as the sole disposition.

* **What would make me trust it:**
  * Every input is a DV statistic I can read and check.
  * No follow-up-derived stellar values.
  * Scoring on later KOIs.
* **What would make me distrust it:**
  * It never saw ephemeris-match or EB-catalogue information, or the light curve.
  * About 4% of its training labels have since been overturned.
  * Its false positives are a filtered subset.

**The depth-3 tree question:** a shallow tree at 0.225 log loss against untuned LightGBM at 0.247 does not make the
task trivial. The vetting practice itself was a decision tree on these metrics (the DR24 and DR25 Robovetter), so a
competitive shallow tree is what the domain predicts. The fitted models are clearly ahead: random forest 0.157,
LightGBM with defaults 0.169 (the record's numbers). The untuned LightGBM at 0.247 is a weak reference, not the
ceiling.

**5. Metric**

Binary `log_loss` scores what I act on, a probability per KOI that a catalogue reliability, a follow-up ranking or any
threshold can be read from (MET-8). It also penalises a wrong base rate, which matters for later KOIs whose
false-positive share has drifted up, and a vetter does want calibration at the deployment base rate.

* No source fixes a threshold or cost (MET-6, MET-7). McCauliff et al. and KSCI-19091 report confusion matrices at
  the maximum-posterior class.
* ROC AUC, the ranking Shallue and Vanderburg report, is a fine secondary number. As the declared metric it would
  ignore calibration, which the catalogue needs.
* MET-9 does not call for AUPRC.

Verdict: yes, keep `log_loss`.

**6. Is this a different task from `kepler_koi_disposition`?**

As a practitioner I see **one decision**, KOI to planet candidate or false positive, at **one moment** (after the KOI
is issued), on **the same objects**:

* 4,510 of the 4,527 rows map to a cumulative KOI (4,489 distinct KOIs, 47% of the table's 9,564).
* The shipped label agrees with the cumulative `koi_pdisposition` on 95.7% of them.

The differences are of release: DR24 DV statistics against DR25 KOI-table columns, and TCERT's 2014 human call
against the DR25 Robovetter call or later confirmation. Under PROV-6, versions of one dataset without a distinct task
are duplicates. PROV-7 protects shared-source records only when the tasks differ.

* If `kepler_koi_disposition` is built on `koi_pdisposition` (candidate against false positive), it is the same task
  and a duplicate of this one. It is also the weaker version: its label is the automated DR25 Robovetter's (Thompson
  et al. 2018), a rule on metrics, which SEL-5 and the curator's no-rule-labels decision here exclude. Its KOI-table
  `koi_fpflag_*` and `koi_score` would have to go as well.
* If it is built on `koi_disposition` CONFIRMED against FALSE POSITIVE, it predicts the follow-up outcome (is it a
  real planet), a different target. That distinct task carries its own heavy selection: confirmation went to bright
  stars and multi-planet systems.

Options for that record (its own decision item, not this dataset's):

* (a) Mark it `Duplicate` of `kepler_dr24_tce_vetting` for the vetting framing.
* (b) Keep it only as the confirmation task, with the PROV-7 reason written in both records' comments.

I would take (a) unless someone wants the confirmation task. For this record, the existing PROV-7 bullet calls the two
not the same task. As written it argues on unit, columns and label source, which are version differences, not a
distinct decision. It should say that the decision is the same, and that the other record is either a duplicate or
the confirmation task.

**Gaps ranked by how much they change the task**

1. Neither the light curve nor the DV plots are in the table (SEL-12; accepted, the field's tabular tool existed).
2. The labels are a 2015 snapshot: 112 of 3,591 candidates (3.1%) and 86 of 936 false positives (9.2%; 40 of them
   now confirmed planets) have since been overturned. Options A/B/C in section 2; A recommended, with a note.
3. The false-positive class is the residue after the rule-made drops: no ephemeris-match or same-period-secondary
   false positives, so the test rows are harder than a vetter's KOI stream and the input that would catch those is
   absent. Already in `fit_reason`.
4. The real next batch (the DR24-new KOIs) is unlabelled; the windows use later-numbered older KOIs.
5. Minor: several TCEs per KOI (56 rows on 18 KOIs); host-star KOI numbering places about 1.5% of window-1 training
   rows out of vintage order; `kepmag` absent.

**What an expert would change**

* Name the label-snapshot issue (gap 2) in `fit_reason` and the notes.
* Reword the PROV-7 bullet to say the decision is the same as `kepler_koi_disposition`'s, and settle that record as a
  duplicate or as the confirmation task.
* Optionally add KIC `kepmag`.

Nothing here argues against shipping.

**Sources**

* `dataset.py` and its README; the record's `## Comments`.
* NASA Exoplanet Archive TAP (`cumulative`, `q1_q16_koi`, `q1_q12_koi`; downloaded 2026-12-13); API_tce_columns.html.
* McCauliff et al. 2015 (ApJ 806, 6) and Catanzarite 2015 (KSCI-19091), as cited in the definition.
* Rowe et al. 2015, Mullally et al. 2015 (TCERT Q1-Q12 and Q1-Q16), Coughlin et al. 2016 (DR24 Robovetter), Thompson
  et al. 2018 (DR25), Shallue and Vanderburg 2018 (AJ 155, 94): from knowledge, with a web search confirming the
  framing. That Shallue and Vanderburg mapped PC against AFP+NTP is from memory and unverified.
  * https://exoplanetarchive.ipac.caltech.edu/docs/API_tce_columns.html
  * https://storage.googleapis.com/gweb-research2023-media/pubtools/4323.pdf
  * https://ar5iv.arxiv.org/html/1904.02726

Rules cited: USE-1, USE-3, USE-5, USE-6, USE-8; MET-1, MET-6 to MET-9; PROV-4, PROV-6, PROV-7; SEL-5, SEL-12.

</details>

<details><summary>Third round 2026-12-13: Blind review</summary>

**Verdict: include with changes.** This is a real vetting task (the DR24 autovetter, McCauliff et al. 2015) using real pipeline diagnostics. It has strong signal (AUC ~0.97) but is not trivial. One built feature hands over a deterministic label rule for about a third of the false positives.

**What the task is**
For a Kepler TCE that has already become a KOI, decide whether it is a planet candidate (PC, 3,591 rows) or an astrophysical false positive (AFP, 936 rows, 20.7%). Vetting teams (TCERT, the autovetter and the robovetter) make exactly this call when they decide which signals to follow up. There are 84 columns, all from the DR24 TCE table plus the KIC star properties and a few features built from the other TCEs on the same star.

**Findings, most serious first**
1. **The sibling features encode a labelling rule.** Of the 344 rows where `siblings_within_1pct_period` is 1 or more, 337 are AFP, and only 7 PCs have such a sibling. These are eclipsing-binary secondary eclipses found as a second TCE at the same period. When `sibling_nearest_period_ratio_offset` is at most 0.001, 383 rows are AFP and 25 are PC. On its own this column reaches AUC 0.956 on the rows where it is present. A vetter does have the other TCEs on the star, so this is not a leak. But it makes about a third of the AFPs trivial. Removing all sibling and count columns changes the temporal AUC by only -0.011, -0.012 and +0.004 across the three windows. Change: keep the features but document them. Also confirm the siblings were computed over all DR24 TCEs on the star, not only the PC/AFP KOI rows kept here; if not, the feature depends on how the rows were selected. I could not check this.
2. **Label source and selection are not documented.** The task description does not say where `disposition` comes from. The archive's `av_training_set` column ("PC, AFP, or NTP") is the obvious source. Keeping only KOIs and dropping the NTP class leaves 936 AFPs. From memory, the paper's training set has about 9.6k AFPs, so most AFPs would be gone; I did not verify that number. The KOI-only scope is sensible but should be stated, together with how `koi_number` was joined, since the TCE table has no KOI column.
3. **The "temporal" split is only an ordering by KOI vintage.** Every feature comes from the single Q1-Q17 DR24 run, whatever the row's `koi_number`. The test windows therefore differ in KOI age and false-positive rate (17%, 30% and 31% in the three test windows, against 15% in the earliest KOI numbers), not in calendar time. That is a fair shift to test, but it should not be described as forecasting. Rows from one star share an integer `koi_number`, so stars stay inside one window (1 star per ra/dec pair, 0 duplicate rows).
4. **Redundant columns.** `tce_fwm_sra`/`tce_fwm_sdec` repeat `ra`/`dec` (RA in hours). `kic_planet_radius` is derived from other columns. `tce_quarters` is a category with 106 levels and would be better as a count of observed quarters or as bit columns. These are minor.
5. **Missing values are plausible.** 216 rows lack KIC parameters and 20 to 69 lack DV or centroid values, which matches failed fits in the pipeline.

**Baseline (LightGBM)**
| split | train | test | AFP rate in test | AUC all features | AUC without sibling features |
|---|---|---|---|---|---|
| window 1 | 2490 | 679 | 0.172 | 0.968 | 0.957 |
| window 2 | 3169 | 679 | 0.302 | 0.979 | 0.967 |
| window 3 | 3848 | 679 | 0.309 | 0.968 | 0.972 |

With star-grouped 5-fold CV the AUC is 0.97 to 0.985. The most important features are `tce_fwm_stat` (centroid motion), `tce_dikco_msky` and the sibling features, which matches how vetting is known to work. I found no column that is unknown at vetting time: no `av_*` or KOI-disposition columns are present.

**Not checked**
How the KOI join and the sibling features were built, the exact provenance of the label, and the paper's class counts (the PDF was not read).

</details>

<details><summary>Third round 2026-12-13: Task gamer</summary>

Verdict: not gameable in any measurable way. No exploit beats the honest model by more than the noise-column spread;
the one sizable signal left over (kit rows per star) needs other test rows and is transductive.

Honest models (log loss, splits r0f0 / r1f0 / r2f0, lower is better):
- untuned LightGBM: 0.2417 / 0.1764 / 0.0884, mean 0.1688. A random noise column moves it to 0.1643 to 0.1683.
- 5-seed bagged LightGBM (subsample and colsample 0.8): 0.1981 / 0.1531 / 0.0815, mean 0.1442. A noise column moves
  it to 0.1452 to 0.1458 (+0.001 to +0.0016).

**Exploits ranked by gain**

| # | Exploit | | Honest score | Exploited score | Gain (per split) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | `koi_number` (the time column) as a feature | | 0.1442 | 0.1425 | +0.002 / -0.000 / +0.003 | Yes, partly: the KOI number exists before the disposition | none needed; the gain is at noise level |
| - | (side note, transductive) kit rows on the same star, and `tce_count_on_star` minus those rows | | 0.1442 | 0.1378 | +0.008 / +0.008 / +0.003 | No: it counts other test rows | not an exploit under the protocol |

Under the protocol no exploit has a gain above noise.

**Notes on the findings**

- **koi_number.** The false-positive rate rises with the KOI number (16% for KOIs up to 500, 55% for 3500-4000,
  66% above 6000), so the time column carries some prior. As a feature it gains 0.0017 (bagged model) or 0.005 (untuned
  model). Both are within the noise-column spread.
- **Siblings in the kit (transductive).** All TCEs of a star share one `koi_number`, so a star never spans train and
  test (0 crossings in every split). Inside a test window, a star with fewer kit rows than `tce_count_on_star` has a
  67% false-positive rate, against 14% for the others. The likely reason is that its other TCEs were dropped as
  non-transiting phenomena, or were never labelled. Counting those rows means reading other test rows.
- **Sibling features are legitimate.** The sibling features (`siblings_within_1pct_period` and the others) are filled
  for every star with more than one TCE, even when the kit holds only one row for that star. So they come from all
  DR24 TCEs, which is pipeline output available at the prediction point. They matter: without them the bagged score
  worsens from 0.1442 to 0.1640. `siblings_within_1pct_period` > 0 marks a false positive 343 times out of 350
  (secondary eclipse, or a period alias on the same star). That is signal, not an exploit.

**Flaws that hurt an honest model**

The false-positive share rises from 16-18% in training to 31% in the test windows of r0f0 and r1f0. I tried three
honest corrections:

| Honest choice | Untuned baseline | With the choice |
|---|---|---|
| Shift the prior to the false-positive rate of the last 500 training rows | 0.1688 | 0.1660 (within noise) |
| Recency weighting | 0.1688 | 0.1767 (worse) |
| Train on the last 1500 rows only | 0.1688 | 0.1919 (worse) |

None helps beyond noise, so there is no actionable flaw. The drift is real, but a deployed model would face it too.

**Attacks that found nothing**

| Attack | Result |
|---|---|
| Format-only features (decimal counts, missingness) | 0.1751 alone, against 0.1688 for the untuned baseline. They predict well only because significant figures track magnitude, e.g. `tce_chisq1` and `tce_fwm_stat`. Added to the baseline: 0.1667, within noise. |
| Missing values | Rows with missing centroid or fit columns are 70-93% false positives. These are pipeline failures known at the prediction point, so this is signal. |
| Copies across the split | None by star. |
| Ephemeris and period match to training rows on nearby stars (within 0.5 deg), with the matched row's label | 0.1684, against 0.1688 |
| Same match against all rows, features only | 0.1678, against 0.1688 |
| Transforms over all rows | None seen (`tce_quarters` is a 17-character bitstring). |
| Weight | The task has none. |
| Row order | It is `koi_number`, already covered under exploit 1. |
| Publication lookup | Looking the rows up by RA/Dec in the DR24 TCE table on the Exoplanet Archive (field `av_training_set`) would work for any public dataset. Not ranked. |
| Web | No leak threads found. Known label noise: some Autovetter PC labels were later eclipsing binaries ([Shallue & Vanderburg 2018](https://arxiv.org/pdf/1712.05044)). [ExoMiner](https://arxiv.org/pdf/2111.10009) warns against TCE-level splits; this task already splits by star. |

**Could not check**

- Whether a training row's disposition was revised after a test-window KOI was created. The kit holds no disposition
  dates.

</details>

<details><summary>Third round 2026-12-13: Precedents</summary>

Read the record's front matter and `## Comments` (not `## Review`), the definition, the panel's check, probes and
context, and the decision register (flags touching this record: PROV-7, SEL-5, SPLIT-32, SPLIT-8, mechanism
`transductive`); a class-symmetry check on the shipped rows and the four KOI tables.

**Verdict per decision**

| Decision | Verdict | Closest precedents |
|---|---|---|
| 10 B: a FP stays only if its KOI is named in the Q1-Q12 / Q1-Q16 table | consistent | issue 8 C of this record (2026-12-12, drop FPs no KOI backs); SEL-5 as amended 2026-12-12 (f88344e4, names this record) |
| 11 C (a): forward windows on the KOI number, `time_of="label"`, leaf L-ORDER.windows | consistent | bacteremia_vienna (ID rank, same leaf, `time_of="label"`, 2026-12-01 Andrej); SPLIT-22 order checked against the dated tables |
| 11 C (a'): "not flat" reading behind the temporal split | reason needs rewording, choice stands | SPLIT-32 amended 2026-12-12 (halves by the hidden group: london_passenger_mode_choice, crash2_trauma_early_death); class-share clause (cardiotocography, lung_cancer_epithelial_genexp) |
| 11 C (b): 3 windows against SPLIT-33's 9 | **departs without a stated fact** | 27 other accepted `splits_dimensions_off_protocol` warnings, each naming what stops more windows; closest bacteremia_vienna |
| 11 C (c): binary, non-transiting class dropped (reverses 9 A of the same day) | consistent, with a stated fact | LEAK-14 (a class from a separate source); fact: the order places only 21 of 319 NTP rows |
| 11 C (d): binary `log_loss` from context (MET-8 fallback is `roc_auc`) | departs with a stated reason; consistent | heart_disease, gusto_i_mi_mortality, nhamcs_ed_death_after_triage, danish_ed_triage_30day_mortality, swan_sf_solar_flare (binary log loss from context) |
| 12 A: the star's row count is no leak | consistent | LEAK-9 amended 2026-12-12; alerce_ztf_light_curve_classes issue 6 B (2026-12-12, context="none", protocol line) |

**Details**

**10 B: consistent**
* Same reasoning as 8 C (a FP label without a KOI behind it at label time likely came from a relation, not TCERT's
  disposition), applied to the KOI's vetting date; SEL-5 as amended lists this record's drops as its cases.
* Class symmetry checked, since the filter is written for FPs only (the hsls09 worry about class-specific drops):
  all 3,591 shipped planet candidates also match a KOI named in Q1-Q12 or Q1-Q16 (crosstab
  `early_named`: 936 FP / 3,591 PC all True). The filter would remove no PC if applied to both classes: no
  class-dependent row drop.
* Register flag SEL-5 opposite outcomes (regensburg, obesity, polish excluded; hepatitis_c, thyroid_discordant kept):
  those are retire-or-keep calls on whole datasets; here rows are dropped and the task kept, as SEL-5's amended
  text asks. No like pair decided the other way.

**11 C (a, a'): temporal by KOI order: consistent; one reason to reword**
* Same leaf and shape as bacteremia_vienna (a rank as time, `time_of="label"`, row windows over the newest half).
* The not-flat reading quoted in the notes is the model gap (0.040, SD 0.012) with halves not drawn by star. SPLIT-32
  was amended the same day (f88344e4): where rows of a period share a group the split keeps whole (here `kepid`, the
  split's `exclude_test_entities_on`), the halves are drawn by it too. That test is now off-rule. It does not change
  the choice: the same rule's class-share clause gives "not flat" on its own. The FP share is 13.0% in window 3
  (98/754) against 31.0% in window 1 (234/754), a factor of 2.39 at chi-square p = 5e-17 (17% on the train-only
  part). A changed choice would need an issue. Here the choice stands, so the stated reason only needs rewording:
  cite the class-share clause, or rerun the model gap with halves by `kepid` (principles, "After an amendment").
* The register's SPLIT-32 and SPLIT-8 flags pair issue 11 with other datasets on footnote IDs only. I found no like
  case decided the other way.

**11 C (b): three windows: departs without a stated fact (reflection prompt below)**
* SPLIT-15: "within them, as many windows as reach the target. Fewer are accepted, never fewer than 3 ... the splits
  comment names the target, the count reached and what stops more windows." The comment and the accepted warning
  give the decision itself as the reason. They also say nine windows of about 250 rows would meet the floors.
* All 27 other accepted `splits_dimensions_off_protocol` warnings in the collection name a fact that stops more
  windows. Each is one of: the 50% or 30% floor, release years, a label gap, the order's resolution
  (labour_inspection_compliance), a use-case horizon (bacteremia_vienna: "the paper's five-month validation period is
  the horizon that stops more"), or contamination (numerai_v5_2_1m). Kepler is the only one without such a fact.
* Nine windows of 251 rows over the newest half (sorted by `koi_number`, script above): the training share runs
  from 94.5% down to 50.1%, with 107, 56, 71, 107, 52, 61, 38, 34 and 27 FPs per window, newest first. That meets
  SPLIT-14 (at least 33 test rows, training on 50% or more), and TP-9 counts few positives as part of the task, not as
  a reason to merge windows. The newest 251-row window (KOI 5,007-6,250) nearly coincides with the Q1-Q16 delivery
  (263 shipped rows new in Q1-Q16, KOI 4,920-6,251).
* No use-case window length is stated. A KOI delivery would be the natural one, but the data hold only one
  post-Q1-Q12 delivery (263 rows), so a delivery-sized horizon gives one window, not three.

**11 C (c, d): consistent**
* The NTP drop reverses 9 A of the same day. That is not drift without a reason: the stated fact is that the KOI
  order keys 21 of 319 NTP rows, and the other 298 are TCERT "not KOIs" from another label source.
* Binary log loss: MET-8's binary fallback is `roc_auc`. The reason given (the vetting acts on the probability; the
  Autovetter posteriors; per-candidate reliability) is the kind five other binary definitions shipped with.

**12 A: consistent**
* LEAK-9 as amended 2026-12-12 is exactly this case, handled the same way as alerce_ztf issue 6 B. The register pairs
  it with coad_colon_adenocarcinoma (retired 2026-10-16, Lennart), which is not a like case. Coad's z-scoring over all
  patients sits in every test row's own features, which LEAK-9 still counts as a leak. Kepler's row count is readable
  only from other test rows.

**Questions the main session asked**
* **Drift flag (probe 13, z +5.5):** probe 13 acts on a fall at the end (labels censored at the release end; LEAK-24,
  leak_checks "Probe 13"). A rise in the FP share is not that mechanism. The notes read it as drift, which matches
  how tunisian_fraud_detection_challenge read its flag (checked against the mechanism, then explained). It is also
  the class-share fact the split rests on (above). No issue.
* **Trivial (depth-3 tree 0.225 against untuned LightGBM 0.247):** TP-4's step 1 compares the best raw feature, or
  a rule not fitted on the data, with the best methods. The depth-3 tree is a fitted model, and the 400-tree untuned
  LightGBM is a weak reference (the notes say so). Task probe, 3 windows: random forest 0.157, LightGBM defaults
  0.169, best single feature 0.346 (`tce_fwm_stat`), dummy 0.572. The best model's skill is 0.957, 0.949 and 0.956
  per window. The methods beat the feature on every window, so this is TP-4 step 1, "the methods beat it": not
  Trivial. This matches the three-class round (tree 0.317 against random forest 0.197) and the thyroid_discordant
  shallow-tree ship. Optional text fix: the splits comment sets the tree only beside the weak LightGBM. Adding the
  random forest's 0.157 would stop the comparison reading as close.
* **Duplicate of kepler_koi_disposition (PROV-7):** that record is a `TBD -> Yes` candidate, not added. The
  closest precedent is tanzania_rural_water_points_2015, `Duplicate` of pump_it_up_tanzania_water_points (2026-11-30,
  Andrej, PROV-6: "the same water-point register, label and actor"); see also polish/american bankruptcy (2026-11-26).
  After 11 C this task is the KOI vetting decision on objects 99.7% shared with the KOI table (4,512 of 4,527), which
  is closer to that precedent than the three-class version was. The fact that sets it apart is written down. The
  label source differs: TCERT's human Q1-Q12/Q1-Q16 dispositions here, against mostly the DR25 Robovetter's
  rule-made call or a follow-up confirmation there. Rule-made labels are what this record's issue 6 ("no samples set
  by deterministic rules") drops. The feature releases also differ (DR24 DV statistics and pre-mission KIC, against
  the KOI table's DR25 fits). So the PROV-7 note is a stated reason and holds for this record. The open choice
  belongs to kepler_koi_disposition's own review when it is added. The scoping rule keeps it out of this record's
  issues. The Tanzania precedent and this label-source fact should go with it.

**Observation for the split auditor (not a precedent finding)**
* 60 shipped TCEs (55 PC, 5 FP) became KOIs only after Q1-Q12, but sit at their host star's older KOI number
  (20 of them on the train-only side, 11 in window 3, 16 in window 2). That is 1.3% of the rows ordered earlier
  than they became KOIs.

**Reflection prompt (draft issue, next free number after 12)**

**13. What stops more than three KOI-order windows?**

**Consistency check (AI, 2026-12-13):** your call of three windows (11 C) ships below SPLIT-15's target of nine with
the decision itself as the reason, while every other accepted shortfall names a fact that stops more windows
(bacteremia_vienna, the closest: a rank as time, the paper's horizon stops more).

**Problem:**
* Nine windows of 251 rows over the newest half meet SPLIT-14's floors. They train on 94.5% down to 50.1% and test
  27 to 107 FPs each. TP-9 makes few positives per window part of the task, not a reason for wider windows.
* The newest 251-row window (KOI 5,007-6,250) nearly matches the Q1-Q16 delivery (263 rows, KOI 4,920-6,251).
* No use-case window length is given: 754 rows is the newest half divided by three.

| Option | Pro | Con |
|---|---|---|
| a. Keep three; record the fact that stops more (AI's best guess: none found. A per-window FP count would not count under TP-9) | no rebuild | needs a fact that is not yet named; otherwise an exception without its fact |
| b. Nine windows of 251 rows (train 50.1% to 94.5%) | meets SPLIT-15 like the 27 precedents; the newest window is about the Q1-Q16 delivery | rebuild, rerun probes and the splits text; windows of 27 to 38 FPs score noisier |
| c. Amend SPLIT-15 so that a curator may fix a count below the target without a stopping fact | settles it for later cases | a rule change for one case; loosens a rule 27 cases kept |

**Recommendation:** b, unless the curator names the fact for a.

[^1]: SPLIT-15 (count aims at SPLIT-33's target; name what stops more), SPLIT-33, SPLIT-14, TP-9.

**Rewording item (no issue)**
* The not-flat reason should cite the class-share clause (factor 2.39, p = 5e-17), or rerun the gap with halves by
  `kepid`, under SPLIT-32 as amended 2026-12-12. The choice does not change.

</details>
