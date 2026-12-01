---
unique_name: bacteremia_vienna
name: 'Bacteremia: blood-culture cohort of Vienna General Hospital'
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Target: Varying Delay'
collection_period: Jan 2006 - Jul 2010
domain: medical & healthcare
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://doi.org/10.5281/zenodo.7554815
- https://doi.org/10.1371/journal.pone.0106765
- https://hbiostat.org/data/repo/Cbacteremia.html
- https://hbiostat.org/data/repo/cbacteremia
- https://doi.org/10.3390/ijerph18084259
v2_path: datasets/_dev/tabarena-v0pt2/bacteremia_vienna/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: 14,691 patients of Vienna General Hospital (2006-2010) with age, sex and 49 routine lab values, target a positive blood culture, published to flag the patients whose blood culture can safely be omitted; open (CC BY 4.0) with a data dictionary.
- Source: Ratzinger et al. 2014, "A Risk Prediction Model for Screening Bacteremic Patients: A Cross Sectional Study", PLoS ONE 9(9):e106765 (the study; its data statement says "some access restrictions apply"); the public version is G. Heinze (Medical University of Vienna, Center for Medical Data Science), Zenodo 10.5281/zenodo.7554815, version S2, 2023-01-20, "slightly modified" from the original "to protect privacy" and cleared for public use (DC 2019-0054); Gregorich et al. 2021 (IJERPH 18:4259, doi 10.3390/ijerph18084259) used it before. As published (data dictionary and file head previewed 2026-10-31): Bacteremia_public_S2.csv, 14,691 rows x 53 columns: ID, SEX, AGE, 49 labs (blood count and differential, coagulation, electrolytes, kidney and liver values, enzymes, glucose, lipids, CRP) and the target `BloodCulture` (yes/no); the size of the paper's derivation set (8% bacteremia); many labs missing (PAMY in about half the rows); no date column.
- Use case: the paper's own: an automated decision support tool flags patients "with very low risk for bacteraemia" when a blood culture is requested, so that the physician can omit it (aim: "identify those patients for whom blood culture sampling may safely be omitted"); the labs are those at the time of the request; fit direct; regime IID across patients (one row per patient, no dates ship). The paper validated on a later period (derivation January 2006 to July 2010, validation August to December 2010, 1,294 patients, not public), so the task is temporal by its use case without a timestamp left: IID tagged forced from temporal unless the ID order turns out to be the time order (SPLIT-7, SPLIT-8, SPLIT-22).
- Siblings and duplicates: none (grep bacterem, hbiostat, 7554815); the other hbiostat-hosted records (crash2_trauma_early_death, elaia1_aki_progression, pro_act_als_progression, who_ari_young_infants, 2_month_survival_rate_prediction) are other studies. External collections: the hbiostat data repository (`Cbacteremia`); no ML benchmark found.
- Better data: from the curator's Zotero collection (items 79, 127, 136); no further search this round.
- Papers and pages: Ratzinger et al. 2014 (A2DE best, ROC-AUC 0.767 in derivation and 0.800 in validation for the 20-variable model, logistic regression close); Gregorich et al. 2021 (regression with highly correlated predictors) on the public version.
- Metric: ROC AUC: the paper compares classifiers on their ROC curves (DeLong test and paired t-tests over CV folds, Methods, "Statistical Analysis") and reports AUC as its headline; the low-risk cut-off ("set to yield 1% post-test probability", Methods, "Evaluation method") is an operating point fit per model, not a fixed threshold to score; so `roc_auc`, the same as the fallback; inputs none (MET-1, MET-5, MET-6).
- Risks for /add-dataset: the owner "slightly modified" the values for privacy: run the PROV-3 tests and keep with a note, as framingham_heart_study_fhs; the dictionary's units look swapped in places (MCV in pg, MCH in fl, GGT in G/L), and BASO against BASOR and LYM against LYMR need a check against WBC before decoding (CLEAN-12); which labs are missing follows what the clinic ordered, legitimate at the prediction point, but check that it is not class-dependent (LEAK-13); drop ID.
- Priority: gap 0 (medical, binary, IID not thin), use case +, source +, shape + (14,691 patients, 51 features), risk 0.

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the curator's Zotero collection, item 127: "Datasets"; the curator's Zotero collection, item 136: "Datasets"; the curator's Zotero collection, item 79: "Datasets".
- as published: 14,691 patients (one row each) x 53 columns: ID, the target and 51 predictors (age, sex, 49 routine lab values). Vienna General Hospital, Jan 2006-Dec 2010. CC BY 4.0 with a data dictionary; CSV 3.6 ...; target: BloodCulture: blood culture positive for bacteremia (yes/no); access: open.
- Why: A real hospital cohort with a clear diagnostic target, a published prediction use and an open licence. All inputs are known before the culture result. | Real hospital cohort with a clinical decision, a clean source (CC BY 4.0, data dictionary, cleared by the university), medium size and many lab features with ...
- Adds: Infection diagnostics from routine labs, mostly numeric with missing values; no such record exists. Caveat: the public version was 'slightly modified' for privacy (check the Anonymized marker). | A laboratory-based infection-screening task; no record covers bacteremia. Caveat: the owner slightly modified the values ...

**Assessment (AI, 2026-11-27):** collection facts set at /add-dataset from the paper and the public file: `Clinical Study` (patients with a culture request at one hospital, labelled by the culture, no date per row), `Samples: Over Time` (inclusions January 2006 to July 2010; the public file is the derivation period of Ratzinger et al. 2014), `Time: Lost` (no date column; the ID runs 1 to 62,455 with gaps and is not the paper's consecutive number, so its order is not checked as time), `Target: Varying Delay` (the culture result follows the request after hours to days).

**Assessment (AI, 2026-11-27):** corrections to two earlier lines: the public file covers January 2006 to July 2010 (the study's derivation set, 14,691 patients), not the "Jan 2006-Dec 2010" of the 2026-10-31 assessment, whose December 2010 (from the Zenodo description) includes the validation period, which is not public; `collection_period` already says so. And the ID order has since been checked against the paper's dated Table 2 (7 of 7 sizeable shifts agree along it), so "its order is not checked as time" in the collection-facts line no longer holds; whether to take it as time is issue 1 of the review, and `Time: Lost` stays until then.

**Assessment (AI, 2026-11-27):** review panel (full): ship after changes (text fixes made: 25 impossible values, the ID and lab-timing bullets, the sex-coding and privacy-noise notes, the exclusions, the time basis without the refuted "nothing dated checks the order"); disputed: SPLIT-22/SPLIT-8 (accept the ID order as time: windows, random or a person's stationary relation), USE-8/USE-5 (fit direct or approximate); for the curator: issues 1-3 (3: one question to the owner). Priority 4: gap 0, use case +, source +, shape +, risk 0 (no leak reaches a model; the open calls change the split and the fit, not whether it ships).

CC (2026-11-30, Andrej): issue 2: "Option B: approximate now." The fit is approximate: the paper does not say which culture request of a patient with several gives the laboratory values, nor whether the label is that request's culture or any culture of the stay; back to direct if the owner confirms the index request.

CC (2026-11-30, Andrej): issue 3: the question to the owner is not sent (as implemented, A); the row rule, the ID numbering and the sex coding stay noted as open.

**Assessment (AI, 2026-11-30):** `fit` set to approximate with the label gap named in `fit_reason` and the one-row-per-patient note; `dataset check` 0 errors, 0 warnings (14,691 rows, 51 features, random 3 x 3 folds). For issue 1, the stationary-relation test on the ID rank (LightGBM, 5 seeds, ROC AUC) reads flat on tenths (newest three gaps -0.001, -0.005, -0.005, floor 0.003) and not flat on fifths (newest fifth: forward 0.778 against contemporaneous 0.787, gap +0.009 ± 0.004); a model trained on the first half of the rank scores the second half as random training of the same size does (0.783 both); the label rate is flat by fifths (p 0.17). At the curator's request, issue 4 opens the question whether to take the ID order as time at all.

CC (2026-12-01, Andrej): issue 4: the ID order is taken as time (option B): "Option B: Taken as time." A judgement call checked against the paper's dated Table 2; row dates or the owner's account of the IDs would overturn it. Record tag `Time: Lost` becomes `Time: Inferred`.

CC (2026-12-01, Andrej): issue 1: the declared split (temporal on the ID's rank, 5 expanding windows on the newest half) is checked: "Option B: 5 windows on the ID rank." The ID stays out of the features; its rank is the time key, no input.

**Assessment (AI, 2026-12-01):** five windows of 1,469 rows with the 60-row gap would train the oldest on 7,286 rows (49.6%), under half, so the definition ships five windows of 1,457 rows (test ranks 7,407 to 14,691; train 50.0% to 89.7%; 107, 103, 124, 98 and 150 Yes, newest last) and the horizon block asks for the sign-off. `dataset check`: 0 errors, 2 warnings not accepted (a gap on a time column marked as dating the label; 5 windows against the 9 an IID split would get); 14,691 rows, 51 features. LightGBM, 3 seeds, ROC AUC per window 0.792, 0.787, 0.814, 0.765, 0.782 (oldest to newest; mean 0.788). Leak probe: no leak (all features 0.762, best single feature 0.682); the newest fortieth of the rank has 13.9% Yes (z +3.4), a rise, so drift rather than censoring. Time probe: the raw order carries drift (p 0.004), the ID is dropped. Later-rows probe: no unit recurs.

CC (2026-12-01, Andrej): the declared horizon (windows of 1,457 rows on the ID rank, a 60-row gap, the newest 5 windows) is checked, as implemented (A): the five windows and the gap of issue 1 B, 12 rows shorter than the 1,469 chosen so that the oldest trains on half the rows (50.0%) and not 49.6%; the label-gap warning (the rank orders the requests, the gap stands for the culture result's one to five days) and the five-of-nine warning (the curator's five windows, the paper's five-month validation) are accepted.

**Assessment (AI, 2026-12-01):** horizon A signed off: `accepted_check_warnings` gains `task_label_time_gap` and `splits_dimensions_off_protocol` with the CC date, and the splits comment says the windows are signed off. `dataset check`: 0 errors, 0 warnings (the two accepted), 14,691 rows, 51 features, 5 windows of 1,457 test rows (train 7,346 to 13,174 rows, 50.0% to 89.7%; 107, 103, 124, 98 and 150 Yes, oldest first).

CC (2026-12-01, Andrej): verdict ship; every review issue and the horizon are resolved, the definition stays as built (five windows of 1,457 patients on the ID rank, 14,691 rows, 51 features).

## Review

**Outcome:** added. The public version (Zenodo 10.5281/zenodo.7554815, version S2, CC BY 4.0, 2023) of the Vienna
General Hospital blood-culture cohort of Ratzinger et al. (2014): 14,691 adults with a culture request (January 2006 to
July 2010, the study's derivation set; the later validation patients are not public), age, sex and 49 routine
laboratory values, and whether the culture grew a bacterial pathogen (1,180 Yes, 8.0%), scored by ROC AUC, the paper's
metric. The ID is dropped, because the gaps between IDs carry the label. The panel's text fixes are made, the fit is
approximate (2026-11-30), and the ID order is taken as time with five windows of 1,457 rows on the ID's rank and a
60-row gap (2026-12-01, horizon signed off as implemented).

```text
Verdict: ship after changes (made).
Validity: SEL-1/SEL-2 hold; USE-3 holds (labs drawn with the request: inclusion rule and the Discussion's contrast
with a 72-hour lag); USE-5/USE-8: fit approximate (which request and culture make a row is unverified, issue 2, decided); LEAK-22
triggered, fixed (ID dropped, rows reordered; the ID gap adds +0.012 ROC AUC when used); LEAK-13/LEAK-39 hold
(missingness = ordering, number format = the value 0); LEAK-42 holds (no hidden repeat patients); SPLIT-22 premise
refuted and removed from the time basis, leaf a judgement call (issue 1); PROV-3 holds with a note (privacy noise
measured, the same in both classes).
Value: TP holds (on the random folds before 2026-12-01: models 0.753-0.778 against the best single feature
0.663-0.686, dummy 0.500, 393 positives per test fold; on the windows: LightGBM 0.765-0.814, 98 to 150 positives per
window); MET-5/MET-6 hold (ROC AUC, the paper's; no fixed cut-off).
Quality: text errors fixed (25 impossible values, not 27; 24 haematocrit, not 26; MCHC, not "normal haemoglobin";
runs of 2 or 3; the lab-timing sentence); sex coding contested by the paper (noted); basophil share lost its signal
(noted).
Weighed: source + (owner DOI, CC BY 4.0, paper reproduced: 0.767), gap + (lab-only bacteremia rule-out),
documentation - (privacy change and row rule undocumented).
Decided: the ID order is taken as time (issue 4, B) and the split is five windows on its rank (issue 1, B).
Decided: the horizon (block H, A): 1,457-row windows with a 60-row gap, since 1,469 rows with the gap train the
oldest window on 49.6%.
```

**Main points:** Decided: the ID order is taken as time (4) and split into five windows on its rank (1), the fit is
approximate (2), no question to the owner (3), and the horizon of five 1,457-row windows with a 60-row gap (H, A).
Nothing is open.

**Horizon:**

* **Verdict:** change to the length the curator chose only with a sign-off (medium confidence): five windows of 1,469
  rows with the 60-row gap train the oldest on 49.6%, so 1,457-row windows ship until H is signed off.
* **Length:** 1,457 patients per test window, about five and a half months at the file's 267 patients a month, close
  to the paper's five-month validation period (August to December 2010); the source names no refit cadence, so the
  step equals the window. Our estimate: the rank has no calendar, so a month is the average of 55 months.
* **Gap:** 60 rows, about one week: the culture result arrives one to five days after the request (10 to 45 rows).
  The check warns on it because the time key is marked as dating the label (`time_of="label"`), which keeps the rank
  out of the features; the rank orders the requests, the prediction point, so the gap for the label's delay holds.
* **Time frame:** the newest half of the ID rank, inside January 2006 to July 2010 (the public derivation period);
  training grows from 50.0% to 89.7%. Five windows against the nine an IID split would get[^h1]: the curator chose
  five (issue 1, B), and the paper's five-month validation is the horizon that stops more.
* **Experiments:** the options' windows (train share of the oldest and Yes per window, oldest first); LightGBM, 3
  seeds, ROC AUC on A: 0.792, 0.787, 0.814, 0.765, 0.782 (mean 0.788).

  | Windows | Oldest window trains on | Yes per test window |
  |---|---|---|
  | A: 5 x 1,457, gap 60 | 7,346 (50.0%) | 107, 103, 124, 98, 150 |
  | B: 5 x 1,469, gap 60 | 7,286 (49.6%) | 108, 106, 123, 99, 151 |
  | C: 5 x 1,469, no gap | 7,346 (50.0%) | 108, 106, 123, 99, 151 |
  | D: 3 x 2,429, gap 60 | 7,344 (50.0%) | 170, 205, 207 |
  | E: 9 x 809, gap 60 | 7,350 (50.0%) | 76, 39, 55, 66, 72, 67, 50, 71, 86 |

* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | 1,457-row windows, gap 60 (implemented) | `TemporalSplits(window=1457, unit="rows", n_windows=5, gap=60)`; accept the label-gap warning (the rank orders the request, the culture result takes up to five days) and the 5-of-9 warning (the paper's five-month validation) | 5 of 1,457 | the five windows and the gap of issue 1 B; every window trains on half or more | 12 rows shorter than the length chosen; two warnings to accept |
  | B | 1,469-row windows, gap 60 | the length and gap of issue 1 B; the oldest window under half, accepted as your exception with the CC date | 5 of 1,469 | exactly issue 1 B | the oldest window trains on 49.6%, an exception to the half-data floor[^h2] |
  | C | 1,469-row windows, no gap | `gap=0`; the label-gap warning is gone | 5 of 1,469 | the length chosen; one warning fewer | a test window's first patients train on earlier cultures whose results were still pending (10 to 45 rows) |
  | D | 3 windows of 2,429 rows, gap 60 | about nine months each | 3 of 2,429 | larger windows (170 to 207 Yes) | 3 of 9; a horizon longer than the paper's validation |
  | E | 9 windows of 809 rows, gap 60 | about three months each | 9 of 809 | reaches SPLIT-15's nine; no count warning | not the five chosen; 39 Yes in one window; a horizon shorter than the paper's |

* **Recommendation:** A: it keeps the five windows and the gap you chose and stays above half; C if you prefer the
  exact length over the gap. **Decision:** A, B, C, D or E?

**Notes for the AI:** on A, add to `accepted_check_warnings` `task_label_time_gap` (the rank orders the requests; the
gap stands for the culture result's one to five days) and `splits_dimensions_off_protocol` (5 of 9: the curator's five
windows, the paper's five-month validation as the horizon), with the CC date. On B, `WINDOW_ROWS = 1469` and accept
`splits_train_under_half` (window 4 on 49.6%) with the CC date. On C, `WINDOW_ROWS = 1469`, `GAP_ROWS = 0`, and
accept only the count warning. On D or E, set `n_windows` and `WINDOW_ROWS` to the row's numbers and rewrite the
splits comment's table. Each needs `dataset check` again and the splits comment's table and text.

[^h1]: **SPLIT-15** (Should): aim at the number of splits an IID split of the data would get; fewer when the use
  case's horizon, the gap, the training floor or the least test window stops more, named in the splits comment.
[^h2]: **SPLIT-14** (Must): at least 3 windows, each training on at least 50% of the data; a window under half is the
  curator's exception, never under 30%.

**Andrej (2026-12-01, ok):** As implemented (A).

**Resolved (2026-12-01, Andrej):** A: five test windows of 1,457 rows on the ID rank with a 60-row gap, the oldest
training on 7,346 rows (50.0%), the newest on 13,174 (89.7%). `accepted_check_warnings` gains `task_label_time_gap`
(the rank orders the requests; the gap stands for the culture result's one to five days) and
`splits_dimensions_off_protocol` (five of nine: the curator's five windows, the paper's five-month validation), both
with the CC date; the splits comment and the `WINDOW_ROWS` note say the windows are signed off. `dataset check`: 0
errors, 0 warnings (the two accepted), 14,691 rows, 51 features, 5 windows (107, 103, 124, 98 and 150 Yes, oldest
first). The record has the CC line.

**Issues for Andrej:**

1. **Accept the ID order as time and split the patients into windows on it?**

   * **Problem:**
     - The tool scores later patients, but the file has no dates, so the definition ships a random split tagged as
       forced from temporal, a tag first set on the premise that nothing dated checks whether the ID order is time.
     - The split auditor refuted that premise: every sizeable shift between the paper's two dated periods (its Table 2,
       January 2006 to July 2010 against August to December 2010) appears along the ID order in the same direction.
     - A file order checked this way is a judgement call for a person[^1]; if accepted, the random split is no longer
       forced and the tree reaches windows on the time order[^2][^3].
   * **Background:** the IDs run from 1 to 62,455 for 14,691 patients, and the data dictionary gives "1-14691"; the
     paper numbered its patients consecutively, so these IDs were assigned some other way, and the owner does not say
     how. The windows would be cut on the rank of the ID (its order), not on its gaps, and the ID would stay out of
     the features. The premise sentence is removed from the definition's time basis; the evidence is stated there
     neutrally, and the split stays random until this is decided.
   * **Effect on the task:** a random split tests other patients of the same years; windows test later patients
     after training on earlier ones, as the use case does. No option changes the score much (table below).
   * **Experiments:**
     - The order check (split auditor): missing shares and medians per ID fifth against the paper's Table 2. The 7
       tests with a shift of at least 1 point in the paper and an ID trend at p < 0.01 all agree in direction (sign
       test p about 0.008); so do the 3 medians that move. Cholinesterase's reporting pattern (last digit 0) changes
       once, after the second ID fifth. The bacteremia rate is flat along the ID (p = 0.17); there is no seasonality
       to confirm or refute the order.

       | Test | Paper: derivation → validation | ID fifths 1 → 5 | Trend p |
       |---|---|---|---|
       | sodium missing % | 8.8 → 12.4 | 6.4, 8.1, 7.7, 10.0, 11.4 | 4e-12 |
       | CK missing % | 14.2 → 11.0 | 17.0, 15.9, 13.9, 11.6, 12.4 | 2e-10 |
       | GGT missing % | 8.6 → 7.3 | 10.4, 10.0, 8.8, 6.9, 6.8 | 2e-8 |
       | bilirubin missing % | 9.9 → 8.7 | 11.5, 11.3, 10.1, 8.0, 8.2 | 3e-7 |
       | amylase missing % | 26.7 → 22.3 | 26.1, 27.6, 29.6, 26.3, 23.6 | 7e-6 |
       | phosphate missing % | 8.5 → 6.1 | 8.3, 8.3, 10.2, 8.9, 6.6 | 5e-5 |
       | ALP missing % | 9.6 → 8.2 | 11.3, 11.0, 9.6, 8.0, 7.8 | 2e-7 |
       | CRP median | 8.6 → 9.4 | 8.6, 8.2, 8.5, 8.7, 9.1 | |
       | neutrophil % median | 78.3 → 79.1 | 78.1, 78.0, 78.1, 78.5, 78.8 | |
       | phosphate median | 1.00 → 0.98 | 1.03, 1.01, 0.99, 0.97, 0.96 | |

     - Scores per split (split auditor; LightGBM, 3 seeds; ROC AUC, higher is better). The windows lie on the newest
       half of the ID rank, each trained on all rows before it:

       | Split | Test windows | Train rows (share) | Test rows each | Yes per test window | ROC AUC |
       |---|---|---|---|---|---|
       | 5 windows | 5 | 7,345 to 13,221 (50% to 90%) | 1,469 | 99 to 151 | 0.788 (0.771 to 0.809) |
       | 3 windows | 3 | 7,345 to 12,242 (50% to 83%) | 2,449 | 171 to 209 | 0.789 (0.784 to 0.796) |
       | random, 3 folds x 3 (implemented) | 9 | 9,794 (67%) | 4,897 | about 393 | 0.780 ± 0.011 |

     - The builder's forward-against-contemporaneous test along the ID gave gaps of 0.008, -0.001 and 0.006, all
       within noise.
   * **Horizon under B:** if B is chosen the dataset becomes temporal and gets its own horizon block (issue "H") to
     sign off; in short:
     - Length: 1,469 rows per test window, about 5.5 months at the file's 267 patients a month, close to the paper's
       5-month validation span (August to December 2010); the source names no refit cadence, so the step equals the
       window.
     - Gap: about 60 rows, one week; the culture result arrives 1 to 5 days after the request (10 to 45 rows), and
       the rank has no calendar resolution. Whether to use a gap is your sign-off.
     - Time frame: the newest half of the ID rank, inside January 2006 to July 2010 (the public period); training
       grows from 50% to 90% of the rows. The alternative is 3 windows of 2,449 rows (about 9 months), fewer and
       larger windows.
   * **Consistency:** wine_quality's file order was accepted on evidence inside the file only, and diabetes_130_us's
     against dated facts outside it; this check is of the second kind. gallstone_disease and hepatitis_c_prediction
     kept the forced random split because their file orders were checked against nothing dated. On a nil score gap,
     the rules' note on forest_fires says the split follows what the task does, not the size of the gap.
   * **Panel:** the critic and the split auditor argue for windows, since a positive check leaves the forced tag
     false, and the advocate now accepts them; the advocate's opening argued for random, because the check is on
     period aggregates of ordering practice, the IDs are undocumented and their gaps were shaped by the outcome, and
     the source's own dated validation showed no drop (0.80 against 0.767, p 0.15). If the order is rejected, all
     three prefer a person's stationary relation (C) over the forced tag (A).
   * **Unknown:** row dates, or the owner explaining how the IDs were assigned, would settle the order either way
     (the question in issue 3 asks).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Random, forced from temporal (implemented) | 3 x 3 random folds of 4,897 test rows; the time basis states the Table 2 check and that the order is not taken as time | no reliance on an undocumented ID; follows gallstone_disease and hepatitis_c_prediction in form | the tag says the forward step cannot be tested though the data can test it; the reason for rejecting the check must be written down |
     | B | 5 windows on the ID rank | 5 test windows of 1,469 rows (99 to 151 Yes), training on 50% to 90% before each, a gap of about 60 rows; record tag `Time: Lost` becomes `Time: Inferred`; the split comment names what would overturn it; a horizon block to sign off | tests later patients, as the use case and the paper's validation do; follows diabetes_130_us; no score cost | the order is a judgement on period aggregates; the ID is undocumented and its gaps go with the label |
     | C | Random with a person's stationary relation | 3 x 3 random folds; a time basis giving your reason that the relation holds over time | the source's dated validation showed no drop; the predictors are physiology | only a person can set it; ordering practice drifts over the years; only if B is rejected |

   * **Recommendation:** B: the check the rules ask for came out positive against a dated source, and nothing ranked
     above it argues for the forced split; if you reject the order, C over A. **Decision:** A, B or C?

   **Notes for the AI:** on B, set `split_leaf = "L-ORDER.windows"`, keep the raw ID's rank as the time key (never a
   feature), declare 5 expanding windows of 1,469 rows on the newest half with a gap of 60 rows, replace the
   `TimeBasis("ForcedIIDFromTemporal", ...)` and the decision "ID order is not used as time" with the order's
   reasoning (the Table 2 check, the cholinesterase step, what would overturn it: row dates or the owner's account of
   the IDs) in `splits_comment`; `task_summary.split` and `fit_reason` drop "a random split does not test later
   patients"; record: tag `Time: Lost` → `Time: Inferred`, `required_split` to the temporal value, a CC line; add the
   `**Horizon:**` block (issue "H") from the bullet above with the 3-window row as its alternative; re-run
   `dataset check`, the time and split probes and `tests/test_split_tree.py`. On C, `TimeBasis("AssumedStationaryRelation",
   <Andrej's reason>)` and `split_leaf = "L-FORCED.assumed-random"`. On A, add to the time basis why the check is not
   accepted, in Andrej's words. The split-tree file's example lists change only by a reviewer.

   [^1]: **SPLIT-22** (Should): the raw file order can be the time order without a timestamp; "check against
     something dated independent of the order where the data or its surroundings hold any, else against evidence only
     a time order explains, which makes the order a judgement call written into `splits_comment` with what would
     overturn it". Cases: diabetes_130_us, wine_quality.
   [^2]: **SPLIT-8** (Must): a temporal task ships in the closest regime that keeps the rows, tagged as forced from
     temporal, only "when the release cannot give the windows SPLIT-14 asks for".
   [^3]: **SPLIT-36** (Should): the split is decided by walking the decision tree from the record's collection type;
     the leaf gives the split and its tag (here `L-FORCED.random` as implemented, `L-ORDER.windows` under B,
     `L-FORCED.assumed-random` under C). **SPLIT-14** (Must): at least 3 windows, each training on at least 50% of
     the data, each test window with at least 33 scored units. **SPLIT-12** (Should): the horizon is a human
     judgment from the source. **SPLIT-32** (Should): `AssumedStationaryRelation` is set by a person with a reason
     from the domain or the use case; the AI only offers it.

   **Andrej (2026-11-30, discuss):** Do a stationary relation test

   **Answer (AI, 2026-11-30):**
   * You asked for the stationary-relation test on the ID order.
   * What was run: the rules' test[^7] with the ID's rank as the time order and the ID kept out of the features. Per
     window, a random half of the period is the test half; a forward LightGBM (regularised) trained on every row
     before the period is scored against a contemporaneous one trained on as many rows (the period's other half,
     filled up from earlier rows); 5 seeds; ROC AUC; the floor is 1% of the contemporaneous model's distance from the
     constant (0.5). No calendar sets the periods, so the rank was cut two ways: tenths (1,469 rows, the window size
     of option B) and fifths (2,938 rows). Beside it, a plain check: a model trained on the first half of the rank,
     scored on a random half of the second half, against one trained on as many random rows outside that test half.
     No foundation model was run: a not-flat reading of one model already decides a cut.
   * Found: the reading depends on the cut. On tenths it is flat; on fifths it is not flat, from the newest fifth,
     where the forward model scores 0.009 below the contemporaneous one (about 3 floors, above 2 SD). Either way the
     relation moves by at most about 0.01 ROC AUC, and the plain early-to-late check shows no loss:

     | Cut | Window | Forward | Contemporaneous | Gap ± SD | Floor | Reading |
     |---|---|---|---|---|---|---|
     | tenths | 10th (newest) | 0.794 | 0.793 | -0.001 ± 0.012 | 0.003 | flat |
     | tenths | 9th | 0.760 | 0.755 | -0.005 ± 0.010 | 0.003 | flat |
     | tenths | 8th | 0.807 | 0.802 | -0.005 ± 0.014 | 0.003 | flat |
     | tenths | pooled | | | -0.004 ± 0.007 | 0.003 | flat; verdict flat |
     | fifths | 5th (newest) | 0.778 | 0.787 | +0.009 ± 0.004 | 0.003 | not flat |
     | fifths | 4th | 0.785 | 0.790 | +0.005 ± 0.005 | 0.003 | flat |
     | fifths | 3rd | 0.779 | 0.777 | -0.002 ± 0.011 | 0.003 | flat |
     | fifths | pooled | | | +0.004 ± 0.004 | 0.003 | flat; verdict not flat (one window) |
     | halves | first half → second half | 0.783 | 0.783 (random rows) | -0.001 ± 0.009 | | |

   * The label and the features along the rank: the label rate moves between tenths (6.7% to 10.3%, chi-square p
     0.004; a factor of 1.5, below the factor 2 the test counts as a change in recording) but not between fifths (7.3%
     to 8.8%, p 0.17); the medians move little, and the strongest single predictors keep their strength:

     | Feature | Median, ID fifths 1 → 5 | Spearman with the rank (p) | Single-feature ROC AUC, fifths 1 → 5 |
     |---|---|---|---|
     | phosphate | 1.03, 1.01, 0.99, 0.97, 0.96 | -0.07 (3e-17) | |
     | neutrophil share % | 78.0, 78.0, 78.1, 78.5, 78.8 | 0.02 (0.009) | 0.692, 0.684, 0.733, 0.705, 0.667 |
     | CRP | 8.6, 8.2, 8.5, 8.7, 9.1 | 0.01 (0.09) | 0.568, 0.595, 0.631, 0.586, 0.603 |
     | age | 58, 58, 58, 59, 59 | 0.02 (0.01) | 0.585, 0.618, 0.612, 0.601, 0.631 |
     | white cells | 9.6, 9.5, 9.6, 9.6, 9.8 | 0.01 (0.19) | |

   * What it means for the options: there is no flat reading to offer for sign-off without a caveat, since one
     reasonable cut reads not flat. Under B the reading only goes into the notes, since a split with buildable windows
     is temporal however flat the relation[^8]. Under A or C the order is not taken as time, so a reading on it
     cannot count as a measurement: C stays a person's reason (`AssumedStationaryRelation`), and the newest fifth's
     gap weighs slightly against assuming the relation stable. The recommendation stays B. Whether to take the order
     as time at all is now issue 4 (your record note).

   [^7]: **SPLIT-32** (Should): the stationary-relation test reads the newest three periods: per period a forward
     model trained on the rows before it against a contemporaneous model trained on as many rows of the period itself,
     scored on the same test half over five seeds; a period is not flat when the mean gap exceeds two SD and the floor,
     and the relation is not flat when one period or the pooled gap is not flat for one model.
   [^8]: **SPLIT-32** (Should): "Where the windows can be built, the split is temporal however flat the relation, and
     the measurement goes in the notes as what the windows cost" (amended 2026-11-17, Andrej).

   **Andrej (2026-12-01, change):** Option B: 5 windows on the ID rank.

   **Resolved (2026-12-01, Andrej):** B, with issue 4 B: the split is five expanding windows on the ID's rank.
   `dataset.py`: `split_leaf = "L-ORDER.windows"`; `temporal = Temporal(on="id_rank", TemporalSplits(window=1457,
   unit="rows", n_windows=5, gap=60), time_of="label")`, the rank built in `_clean` before the ID is dropped and no
   input; the `ForcedIIDFromTemporal` time basis replaced by the order's reasoning in `splits_comment` and the
   curation notes; `task_summary.split` and `fit_reason` rewritten. The windows are 1,457 rows, not 1,469: with the
   60-row gap the oldest 1,469-row window trains on 49.6%, under half, which the horizon block (H) puts to you. Record:
   `Time: Inferred`, `required_split` Temporal, the CC line. `dataset check`: 0 errors, 2 warnings left for H (the
   gap on a time marked as dating the label; 5 of 9 windows); 14,691 rows, 51 features, test ranks 7,407 to 14,691,
   train 50.0% to 89.7%, 98 to 150 Yes per window; LightGBM ROC AUC 0.765 to 0.814 per window (mean 0.788).

2. **Keep the fit `direct`, or make it `approximate` until the owner says which request and culture make a row (depends on issue 1)?**

   * **Problem:**
     - The paper keeps one row per patient but does not say which culture request of a patient with several supplies
       the laboratory values, nor whether the label is that request's culture or any culture of the stay.
     - A label whose breadth the sources do not settle makes the fit approximate by the rule's wording[^4], and two
       earlier datasets with an undocumented label construction ship approximate.
     - The definition says `direct`.
   * **Background:** `fit` says whether the dataset is the use case's own task (`direct`) or a stand-in with a known
     gap (`approximate`); the gap is named in `fit_reason` and shown to users.
   * **Effect on the task:** if a kept row were a follow-up request (clearance cultures after a first positive), its
     labs could be drawn after a known bacteremia, which makes the task easier than in use (domain practitioner). The
     ID gaps fit the benign reading, that repeat requests around bacteremic patients were removed and the index request
     kept, but that is an inference, not a test[^6].
   * **Experiments:** the ID gap and the label (claim auditor, all 14,691 rows); the gap alone gives ROC AUC 0.618;
     the ID is dropped, so no model sees it (the +0.012 it adds as a feature is in the outcome):

     | Gap to the nearest ID | Rows | Yes share |
     |---|---|---|
     | 1 | 6,967 | 5.1% |
     | 2 | 3,180 | 8.1% |
     | 3 | 1,826 | 10.7% |
     | 4 to 5 | 1,723 | 13.0% |
     | 6 to 10 | 906 | 14.7% |
     | 11 or more | 89 | 12.4% |

   * **Consistency:** heart_failure_followup_survival and diabetes_3 ship `approximate` for an undocumented label
     construction[^5]; heart_failure_followup_survival also lacked when the measurements were taken, which this source
     settles (the inclusion rule ties the labs to the request, and the Discussion contrasts the study with a 72-hour
     lag). Of 43 v0.2 definitions with a random split forced from temporal, 34 are approximate and 9 direct (mic,
     caracas_cervical_cancer and breast_cancer_prediction among them), so the split alone does not decide the fit.
   * **Panel:** the advocate and the domain practitioner hold `direct`, since the quantity is settled and the labs
     are tied to the request; the critic and the precedent checker hold `approximate`, since which culture sets the
     label is breadth by the rule's wording and an untested reading cannot be the fact an exception needs. Under
     issue 1 A, the advocate also accepts `approximate`, since `fit_reason` states that the random split does not
     test later patients. The dispute stands only under B or C.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep `direct` (implemented) | an exception recording the inclusion rule as the fact that sets the case apart | the paper's own wording; the label's quantity is settled | the inclusion rule does not say which culture sets the label; departs from heart_failure_followup_survival and diabetes_3 |
     | B | `approximate` now | `fit_reason` names the unverified rule for which request and culture make a row; back to `direct` if the owner confirms the index request | follows the rule's wording and both precedents; reversible | one more approximate fit on what may be a clean task |
     | C | Amend the label rule | a cohort paper whose inclusion rule ties the inputs to the decision moment counts as direct | settles the class of cases once | a rule change for one case; does not answer which culture sets the label |

   * **Recommendation:** B: A needs a fact the data cannot supply, and the owner's answer (issue 3) would move the fit
     back to `direct`. **Decision:** A, B or C?

   **Notes for the AI:** on B, set `fit="approximate"` and extend `fit_reason`: "The paper keeps one row per patient
   and does not say which culture request of a patient with several gives the laboratory values, nor whether the label
   is that request's culture or any culture of the stay." On A, record the exception (the inclusion criterion quoted)
   in the record's comments and in USE-8's cases. On C, amend USE-5 in `use_case.md` with this dataset as its case.

   [^4]: **USE-8** (Must): approximate includes "a label definition the sources do not settle (no stated horizon, or
     a breadth or horizon that cannot be verified)"; "An unverified label definition is a known gap and makes the fit
     approximate (Lennart, 2026-10-21, differentiated_thyroid_cancer_recurrence)."
   [^5]: **USE-5** (Must): "A label from a named publication whose construction is undocumented (the quantity, its
     scale or the rule that sets it) and cannot be checked may ship with `fit="approximate"` and a note naming the
     gap" (Lennart, 2026-10-21, diabetes_3).
   [^6]: **EV-6** (Should): a claim is proven by a test that could have refuted it; a reading without such a test is
     circumstantial.

   **Andrej (2026-11-30, change):** Option B: approximate now.

   **Resolved (2026-11-30, Andrej):** B: the fit is `approximate`. `dataset.py`: `fit="approximate"`; `fit_reason`
   now names the gap (the paper keeps one row per patient without saying which request of a patient with several
   gives the values, nor whether the label is that request's culture or any of the stay), shortened to stay within
   the summary's length; the one-row-per-patient bullet of `curation_comments` says the fit goes back to direct if
   the owner confirms the index request and its culture. `dataset check`: 0 errors, 0 warnings; 14,691 rows, 51
   features, random 3 x 3 folds, unchanged. The record has the CC line.

3. **Send the owner one question on the row rule, the ID numbering and the sex coding?**

   * **Problem:**
     - Three facts the data cannot settle come from the owner's undocumented choices: which request and culture make
       a row (issue 2), how the IDs were assigned (issue 1), and the sex coding (the dictionary says 1 = male, the
       paper's Table 1 implies 1 = female).
     - The whole panel agrees that one question to the owner (Georg Heinze) or the first author (Franz Ratzinger) would
       settle all three.
   * **Question to the owner:** a draft: "In the public bacteremia data (Zenodo 10.5281/zenodo.7554815, S2): (1) for
     a patient with several blood culture requests, which request supplies the laboratory values, and is BloodCulture
     that request's culture or any culture of the stay? (2) How were the IDs assigned (1 to 62,455, while the
     dictionary says 1-14691), and do they follow the date of the request? (3) Is SEX 1 male, as the dictionary says,
     or female, as Table 1 of Ratzinger et al. (2014) implies?"
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Do not send (implemented) | the three points stay noted as open in the definition | no outreach | issues 1 and 2 rest on inference; the sex label stays contested |
     | B | Andrej sends it himself (the drafted text is in this issue) | one message to the owner or the first author | can settle the fit, the ID order and the sex coding at once | depends on a reply |

   * **Recommendation:** B: one message can settle three points that no test on the data can. **Decision:** A or B?

   **Notes for the AI:** the question goes out only in Andrej's name and on his word; record his answer as a CC line
   and the owner's reply as an Assessment line, then revisit issues 1 and 2 and the `sex` note.

   **Andrej (2026-11-30, ok):** As implemented (A).

   **Resolved (2026-11-30, Andrej):** A: the question is not sent. The row rule, the ID numbering and the sex coding
   stay noted as open in the definition; nothing changed in `dataset.py`. The record has the CC line.

4. **Take the ID order as time, or not?**

   * **Problem:**
     - The definition records the decision "ID order is not used as time" and the record keeps `Time: Lost`, although
       the order agrees with the paper's two dated periods[^req4].
     - Whether the order is time decides which splits are open (windows on it, or a random split) and whether a
       measurement on it, such as the stationary-relation test of issue 1, counts.
     - Issue 1 asks which split; this issue asks only whether the order is taken as time, with the case for and
       against.
   * **Background:** the IDs run from 1 to 62,455 for 14,691 patients, while the data dictionary says "1-14691" and
     the paper numbered its patients consecutively; the owner changed the public file for privacy without saying how,
     and does not say how the IDs were assigned. The question to the owner was not sent (issue 3, A). A file order is
     taken as time only on a check against something dated, and then as a judgement written down with what would
     overturn it[^9].
   * **Effect on the task:** taken as time, the order makes later patients testable, and the tree reaches windows on
     the ID rank (issue 1 B)[^10]; not taken, the split stays random, forced (issue 1 A) or with a person's reason
     (issue 1 C), and no reading on the order can count as a measurement.
   * **Experiments:** the evidence, for and against (issue 1 and its answer):

     | Evidence | Reading | Points to |
     |---|---|---|
     | The paper's dated Table 2 against the ID fifths | 7 of 7 missing-share shifts of at least 1 point agree in direction (sign test p about 0.008); 3 of 3 moving medians agree | time |
     | Cholinesterase's reporting pattern (last digit 0) | changes once, after the second ID fifth | time (a step in practice) |
     | The ID's gaps | the gap to the nearest ID carries the label (5.1% Yes at gap 1, 14.7% at 6 to 10; ROC AUC 0.62 alone) | a numbering the label shaped (one reading: dropped requests around positives) |
     | Positives at neighbouring IDs | runs of 2 or 3 positives (105 and 4 runs), not the same patients | unexplained; repeat requests around a positive fit it |
     | The data dictionary | "1-14691" against 1 to 62,455 in the file | the IDs are not documented |
     | Stationary-relation test on the rank | flat on tenths; not flat on fifths (newest fifth +0.009 ± 0.004 ROC AUC) | a small drift, if the order is time |
     | Early half → late half | 0.783 against 0.783 for random training of the same size | no loss along the order |
     | Bacteremia rate by fifth | 7.3% to 8.8%, p 0.17 | nothing to confirm or refute |

   * **Consistency:** diabetes_130_us's order was accepted against dated facts outside the file, as here; wine_quality's
     on evidence inside the file only; gallstone_disease and hepatitis_c_prediction kept a forced random split because
     their orders were checked against nothing dated.
   * **Unknown:** the owner's account of the IDs, or a date per row, would settle it either way.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Not taken as time (implemented) | the decision "ID order is not used as time" stays, with the reason in your words in the time basis; record `Time: Lost`; issue 1 chooses between A and C | no reliance on an undocumented ID whose gaps the label shaped; the source's own dated validation showed no drop (0.80 against 0.767) | the check against a dated source came out positive and is set aside; the use case's later patients stay untested though the order can test them |
     | B | Taken as time | the decision becomes "ID order taken as time", with the Table 2 check, the cholinesterase step and what would overturn it (row dates, the owner's account); record `Time: Inferred`; issue 1 then reaches windows (its B) | follows the rule for a checked order and diabetes_130_us; tests later patients, as the use case and the paper's validation do; the windows cost nothing in score | a judgement on period aggregates of ordering practice, not row dates; the gaps between IDs show the numbering is not a plain count of requests |
     | C | Taken as time for the notes only | the order's evidence and the test's reading go into the time basis and the notes as a drift measurement; the split stays random | records what the order shows without building on it | a checked order with buildable windows would still ship a random split, against the rule that makes such a split temporal; needs an exception |

   * **Recommendation:** B: the order passed a check against a dated source that could have refuted it, nothing in
     the data contradicts it, and the doubts (undocumented IDs, gaps shaped by exclusions) concern how the IDs were
     numbered, not their order; if you reject it, A, with your reason in the time basis. **Decision:** A, B or C?

   **Notes for the AI:** on B, apply together with issue 1 B's notes (the windows, the horizon block, `split_leaf`,
   the tags) and rename the decision to "ID order taken as time" with the order's reasoning; on A, add Andrej's reason
   to the time basis and the decision; on C, write the exception to the rule that makes the split temporal, with the
   fact that sets the case apart, in the record and the notes.

   [^9]: **SPLIT-22** (Should): the raw file order can be the time order without a timestamp; "check against
     something dated independent of the order where the data or its surroundings hold any, else against evidence only
     a time order explains, which makes the order a judgement call written into `splits_comment` with what would
     overturn it". Cases: diabetes_130_us, wine_quality.
   [^10]: **SPLIT-8** (Must): a temporal task ships forced from temporal only "when the release cannot give the
     windows SPLIT-14 asks for"; **SPLIT-36** (Should): the split follows the decision tree's leaf.
   [^req4]: The curator asked for this issue (Andrej, 2026-11-30): "Regarding your decisions: ID order is not used as
     time: Open an issue for that where you weigh the pros and cons of using it or not."

   **Andrej (2026-12-01, change):** Option B: Taken as time.

   **Resolved (2026-12-01, Andrej):** B: the ID order is taken as time, a judgement call. `dataset.py`: the decision
   "ID order is not used as time" is now "ID order taken as time", and the curation notes give the Table 2 check (7 of
   7 missing-share shifts and 3 of 3 medians agree, sign test p about 0.008), the cholinesterase step, the evidence
   against (undocumented IDs whose gaps go with the label) and what would overturn it (row dates, the owner's account
   of the IDs); the split follows issue 1 B. Record: `Time: Lost` to `Time: Inferred`, the CC line. Time probe: the raw
   order carries drift (p 0.004); later-rows probe: no unit recurs.

**Review panel:** ship after changes (mediator). Claim audit: 36 claims; the task's claims hold; refuted and fixed:
the impossible-value count and wording and the runs of positives; contested and noted: the sex coding; one stale date
in the 2026-10-31 assessment (corrected by a new line). Blind review: include; its main concern is the undocumented
timing of the labs. Task gamer: nothing above noise. Debate: agreed on the text fixes and that no leak reaches a model;
disputed: the split leaf (issue 1) and the fit (issue 2); agreed: ask the owner one question (issue 3).

<details><summary>Mediator</summary>

**Mediator: bacteremia_vienna (2026-11-27)**

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL-1/SEL-2 hold; USE-3 holds (labs drawn with the request: inclusion rule + the Discussion's contrast
with a 72-hour lag); USE-5/USE-8 open (fit direct vs approximate: which request and culture make a row is
unverified, issue 2); LEAK-22 triggered, fixed (ID dropped, rows reordered; the ID gap adds +0.012 when used);
LEAK-13/LEAK-39 hold (missingness = ordering, format = the value 0); LEAK-42 holds (no hidden repeat patients);
SPLIT-22 premise refuted ("nothing dated checks the order"), leaf a judgement call (issue 1); PROV-3 holds with a
note (privacy noise measured, same in both classes).
Value: TP holds (models 0.753-0.778 vs best single feature 0.663-0.686, dummy 0.500; 393 positives per test fold);
MET-5/MET-6 hold (ROC AUC, the paper's; no fixed cut-off).
Quality: text errors to fix (25 not 27 values, 24 not 26 HCT, "normal haemoglobin", runs of 2 or 3, lab-timing
sentence); sex coding contested by the paper (note); basophil share lost its signal (note).
Weighed: source + (owner DOI, CC BY 4.0, paper reproduced: 0.767), gap + (lab-only bacteremia rule-out),
documentation - (privacy change and row rule undocumented).
For the curator: issue 1, the split leaf (B windows on the ID rank / A random / C ASR); issue 2, the fit, with one
question to the owner.
```

No leak reaches a model and no one argues for exclusion. The panel's remaining dispute is two definition calls the
rules leave to a person: whether to accept the ID order as time, and whether the unverified row rule makes the fit
approximate.

**Changes to make now (no decision needed)**

All in `datasets/_dev/tabarena-v0pt2/bacteremia_vienna/dataset.py` unless noted. No code or data change; text only.

1. **Impossible-value counts** (notes match the code; PROV-13, CLEAN-11). `task_summary.changes`: "27 impossible
   values" → "25 impossible values". Curation bullet "Impossible values to missing": "haematocrit 0 to 0.2% in 26 rows
   whose haemoglobin is normal (3 Yes)" → "haematocrit 0 to 0.2% in 24 rows (3 Yes), whose haemoglobin and MCHC rule
   such a value out (MCHC normal, RBC missing in all 24)". Keep them missing (column auditor's option A, both sides
   agree). The draft CHANGELOG line ("27 impossible values") becomes 25.
2. **ID bullet** (LEAK-22). "runs of 2 to 6 positives" → "runs of 2 or 3 positives (105 and 4 runs)". Replace "ID
   itself adds nothing to LightGBM (0.781 with, 0.780 without)" with that fact plus: the nearest-ID gap as a feature
   raises LightGBM from 0.778 to 0.790, so dropping ID is necessary; the data dictionary gives ID as "1-14691" and
   62,455 exceeds the 23,765 patients screened.
3. **Lab timing** (USE-3). Prediction-point bullet: replace "The paper does not say how close in time the laboratory
   sample is to the culture" with the Discussion's contrast with a study whose lab values lagged the culture by up to
   72 hours ("in contrast to our study"); keep that the exact window is not stated.
4. **Sex coding** (CLEAN-12). In the `sex` bullet and the `SEX` docstring: the paper's Table 1 gives 58.06% female,
   and code 1 is 58.1% of rows, so the paper reads code 1 as female; the dictionary's decoding (1 = male) is kept as
   the owner's file, contested.
5. **Privacy change measured** (PROV-3). Shares bullet: the rebuilt basophil share is 0 in 83.5% of rows and lost the
   paper's signal (ROC AUC 0.606 → 0.531); the other four shares are within 0.015 of the paper. "Signs of it"
   sentence: add RBC off its HCT/MCV identity by a median 0.075 T/L, WBC off the count sum by 0.12 G/L, potassium
   jitter of about 0.01, all the same in both classes. Qualify "single-variable AUCs agree with Table 1" with "except
   the basophil share".
6. **Exclusions** (USE-5, as a note). `task_summary.row`: "contaminated and rare cultures excluded" → "patients with
   contaminated cultures, fungi, isolates without a species or rare species excluded". Add to `fit_reason` that these
   outcome-defined exclusions (about 3%) make the task slightly cleaner than deployment.
7. **Time basis premise** (SPLIT-22). Whatever issue 1 decides, drop "nothing dated checks that their order is time"
   from `time_basis` and the "ID order is not used as time" Decision text: the order was checked against the paper's
   dated Table 2 (7 of 7 sizeable missing-share shifts point the same way along the ID, sign test p ≈ 0.008; the
   cholinesterase reporting step after the second ID fifth). The final wording follows issue 1.
8. **Record** `curation/records/bacteremia_vienna.md`: the 2026-10-31 assessment's "Jan 2006-Dec 2010" is stale
   (public rows are Jan 2006-Jul 2010; `collection_period` is already right); add a correction line per the record
   conventions, with `Andrej` in `checked_by` only if the curator edits it.

Optional (domain practitioner, no rule): `use_case` "the culture may be omitted" → "the culture or its processing may
be omitted".

**Issues for the curator, ranked**

**1. Split leaf: accept the ID order as time? (P4; SPLIT-22 Should, SPLIT-8 Must, SPLIT-36)**

* **Problem.** The leaf `L-FORCED.random` rests on "nothing dated checks the order", which the split auditor refuted.
  SPLIT-22 makes an order checked this way "a judgement call written into `splits_comment`". If accepted, SPLIT-8 no
  longer forces the split and the tree reaches `L-ORDER.windows`.
* **Effect.** The use case scores later patients; a random split tests other patients of the same years. Score cost
  of either choice: none (5 windows 0.788, 3 windows 0.789, random 0.780 ± 0.011; builder's forward-against-
  contemporaneous gaps 0.008, -0.001, 0.006).
* **For windows (critic, split auditor; advocate now accepts):** a dated source outside the file agrees 7 of 7 with
  the ID trends, plus the three medians that move and the cholinesterase step. This is stronger than wine_quality's
  accepted judgement call (internal evidence only) and of the diabetes_130_us kind (dated facts outside the file).
  Windows are cut on the ID rank, not its gaps; the lag-1 label clustering touches only the 5 boundary pairs; the ID
  is no input. Five windows of the paper's 5-month validation span meet the 50% floor with 99 to 151 positives each.
  The forest_fires tension row: the split follows the task, not the gap size.
* **For random (advocate's opening):** the check is on period aggregates of ordering practice, not row dates; the ID
  is undocumented and its gaps were shaped by the outcome; the source's own dated validation showed no drop (0.80 vs
  0.767, p 0.15).
* **Options.** B: `L-ORDER.windows`, 5 windows on the ID rank, gap about 60 rows (one week of 1-5-day culture
  delay; the gap is the curator's sign-off), record tag `Time: Lost` → `Time: Inferred`, `splits_comment` naming what
  would overturn it (row dates, the owner explaining the IDs). A: random, `ForcedIIDFromTemporal`, with the Table 2
  check written as done and rejected, and why. C: random with `AssumedStationaryRelation` (human-only; the source's
  temporal validation, physiology-driven predictors), only if B is rejected.
* **Mediator's reading.** By the rules, B: the check SPLIT-22 asks for came out positive against dated evidence,
  and nothing ranked above it argues for the forced leaf. If rejected, C over A, as both sides and the split
  auditor say. **Decision:** B, A or C?

**2. Fit `direct` or `approximate` (P3; USE-8 Must, USE-5 Must)**

* **Problem.** The paper keeps one row per patient and does not say which culture request of a patient with several
  supplies the labs, nor whether the label is that request's culture or any culture of the stay. USE-8 lists "a label
  definition the sources do not settle (... a breadth ... that cannot be verified)" as approximate.
* **Effect.** If a kept row were a follow-up request (clearance cultures after a first positive), the labs could
  follow a positive culture, making the task easier than in use (domain practitioner). The ID gaps fit the benign
  reading (repeat requests around bacteremic patients removed, index request kept) but are an inference, not a check
  (EV-6).
* **For direct (advocate, domain practitioner):** the quantity is settled (a pathogen grows; contaminants excluded by
  Hall and Lyman); the labs are tied to the request by the inclusion rule and the 72-hour contrast, the fact
  heart_failure_followup_survival lacked; the open point is row selection, not label breadth.
* **For approximate (critic, precedent checker):** which culture sets the label is breadth by USE-8's wording; under
  EV-6 an untested reading cannot be the fact an exception needs; heart_failure_followup_survival and diabetes_3 ship
  approximate for undocumented label construction (USE-5 as amended, 2026-10-21).
* **The split's part.** The critic adds that `fit_reason` names the untested forward step. Precedent does not make that
  decisive alone: of 43 `ForcedIIDFromTemporal` definitions in v0.2, 34 are approximate and 9 direct (mic,
  caracas_cervical_cancer, breast_cancer_prediction among them). So the label question decides, and under option B
  the split gap goes away.
* **Options.** a: keep `direct`, recording the inclusion rule as the fact that sets it apart (an exception). b:
  `approximate` now, `fit_reason` naming the unverified row/culture rule; back to `direct` if the owner confirms the
  index request. c: amend USE-5 for cohort papers whose inclusion rule ties inputs to the decision moment.
* **Mediator's reading.** b follows the rule's wording and the two precedents; a needs a fact that the data cannot
  supply. Both sides agree the owner (G. Heinze) or the first author (F. Ratzinger) should be asked one question
  covering the row rule, the ID numbering and the sex coding. **Decision:** a, b or c; and send the question?

**Agreed facts**

* 14,691 rows, 1,180 Yes (8.0%), the paper's derivation set; md5 sums match Zenodo S2; hbiostat has identical NA counts.
* The task gamer could not beat honest LightGBM (0.766) beyond random-column noise (SD 0.0014); adversarial
  train/test AUC 0.508; 0 exact copies; nearest training row ≥ 1.46 IQR units; rows shuffled (Spearman 0.004).
* ID gaps carry the label (gap AUC 0.618; 5.1% Yes at gap 1, 14.7% at 6-10); as a feature +0.012; ID dropped.
* Missing indicators alone 0.609; no column missing for one class only; number-format signal is the eosinophil 0.
* Shares = count / sum of five counts (13,959 rows, error < 1e-13); basophil share 0 in 83.5%, AUC 0.531 vs 0.606.
* The code blanks 24 HCT values and 1 potassium (25); the text says 26 and 27.
* Sex: dictionary 1 = male; the paper's Table 1 implies 1 = female.
* Along the ID: 7 of 7 sizeable Table 2 shifts agree (sign test p ≈ 0.008); bacteremia rate flat (p 0.17); no
  hidden repeat patients (link test at chance).
* ROC AUC is the paper's metric; tail metrics are unstable (Kendall tau 0.27 with AUC; net benefit rank corr 0.00).

**Task gamer's exploits**

None above noise. The only exploitable signal (ID gaps, +0.012) is known, removed and stated in the definition
(LEAK-22); its measured gain is now in change 2. Format and missingness attacks map to LEAK-39 and LEAK-13, both known
and stated; they add nothing to the baseline (-0.0010, +0.0001).

**Consistency with precedent**

Consistent on privacy-modified data (framingham_heart_study_fhs), missing tests (heart_disease, not
hepatitis_c_prediction), number format (unlike gallstone_disease), impossible values (CLEAN-11 cases), metric
(MET-5/6) and value (unlike sepsis_survival_minimal_clinical_records, no untrained lab-only rule). Two points need the
curator: the fit (issue 2; departs from heart_failure_followup_survival and diabetes_3 unless option b), and the split
(issue 1; option B would join diabetes_130_us and wine_quality as an order accepted on a SPLIT-22 check, set apart
from gallstone_disease and hepatitis_c_prediction, whose file orders were not checked against anything dated). No
drift and no third exception of one kind.

</details>

<details><summary>Claim audit</summary>

**Claim audit: bacteremia_vienna**

**Verdict:** the claims about the task hold. The data, the paper's numbers, the metric, the missingness, the copies and the ID-gap leak all reproduce. Refuted: one count that the definition states twice. The text says 27 impossible values, 26 of them haematocrit with "normal" haemoglobin. The code sets 25 to missing: 24 haematocrit and 1 potassium. The README's own Decision table also shows 24, and the haemoglobin of those rows is low, not normal. One claim is contested by the paper: the sex coding. The data dictionary says 1 = male. The paper's Table 1 gives the share of code 1 (58%) as female. None of this changes the task.

Tests: `work/claim-auditor/audit.py` (output `audit.txt`) and `order.py` (output `order.txt`). Downloads: the Zenodo record API and the hbiostat contents page, under `work/claim-auditor/dl_*`.

**Claims**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 3, 4, 28 | 14,691 rows, 1,180 Yes (8.0%), 53 raw columns | task_summary, record | count raw file | holds | 14,691 x 53, 1,180 Yes = 8.03% | – |
| 7, 17 | "27 impossible values": haematocrit 0 to 0.2% in **26** rows "whose haemoglobin is normal" (3 Yes), plus potassium 36.62 | `changes`, curation_comments, README l.81 and l.245 | count `HCT < 1` and `POTASS > 20` in the raw file, read HGB on those rows, count NaN in the shipped frame | **refuted (count, wording)** | HCT < 1: **24** rows (14 at 0.0, 7 at 0.1, 3 at 0.2), 3 Yes. K > 20: 1 row. Total **25**. Shipped HCT NaN 66 = 42 raw + 24. HGB on those rows: 6.9 to 13.8, median 9.85, so mostly anaemic, not "normal". The README's Decision table (l.323) already says 24 | PROV-13, writing (notes match the code) |
| 17 | other extremes kept: WBC up to 604, lymphocytes up to 578, potassium 11 to 15 in 3 rows, counts of 0 | curation_comments | max, range scan | holds | WBC max 604.47, LYM max 578.1; K 11.34, 13.55, 14.6 (plus one 8.57); counts of 0 present (EOS 6,994, BASO 12,671). No other value is impossible on its face; HCT 9.7 to 14.9 (18 rows) fits their HGB (lowest HCT/HGB ratio 2.63) | CLEAN |
| 10 | the hbiostat copy is the same table | curation_comments | per-column NA counts from the hbiostat contents page vs the Zenodo file | holds (NA counts only) | 14,691 x 53 on both; all 53 per-column NA counts are identical. Values were not compared because hbiostat offers no download from that page | PROV-6 |
| 10, 27 | Zenodo, G. Heinze, version S2, 2023-01-20, CC BY 4.0, "slightly modified", DC 2019-0054 | sources, record | Zenodo API | holds | title "Bacteremia", version S2, 2023-01-20, cc-by-4.0, the only version, md5 of both files equal the definition's. The description says "between January 2006 and December 2010", but the row count is the derivation set (next row) | PROV-8, PROV-10 |
| 12 | the cohort: 15,985 of 23,765; derivation Jan 2006 to Jul 2010, 14,691, 8%; validation 1,294; exclusions; "access restrictions" | curation_comments | paper text (`src/ratzinger2014.txt`) | holds | all quoted figures and phrases are in the paper. The abstract has a typo, derivation "n = 14.699"; Results say 14,691 | PROV-3 |
| 12 | 29 patients aged 16 to 17 | curation_comments | count | holds | 24 aged 17, 5 aged 16 | PROV-3 |
| 12 | the IDs run 1 to 62,455 with gaps, while the paper numbered patients consecutively | curation_comments | ID range, paper text | holds, with more evidence | 14,691 unique IDs, 1 to 62,455. The paper: "every study participant was assigned a consecutive identification number". New: the data dictionary itself says ID "1-14691". Also 62,455 > the 23,765 patients screened, so the IDs cannot number the paper's screened patients. A request-level numbering (the builder's reading) or a fresh numbering remain possible | PROV-3 |
| 12 | medians and single-variable AUCs agree with Table 1 (neutrophil share 0.696 in both) | curation_comments | rank AUC per column, non-missing rows | holds for most; fails for basophil share | NEUR 0.696 vs 0.696, LYMR 0.674 vs 0.674, AGE 0.610 vs 0.611, CRP 0.597 vs 0.596, LYM 0.679 vs 0.683, BUN 0.627 vs 0.633. **BASOR 0.531 vs 0.606**, and its median is 0 here vs 0.2 in the paper. Basophil counts are 0 in 12,671 rows, so a share rebuilt from them loses most of the signal of the analyser's share. Table 1 covers all 15,985 patients, not the derivation set | PROV-3 |
| 13 | target = BloodCulture yes/no; contaminants excluded | curation_comments | map, paper | holds | the paper excludes contamination (Hall and Lyman criteria) | USE-5 |
| 14 | ID gap carries the label: nearest gap 1 → 5.1% Yes, 6 or more → 14% to 15%, gap AUC 0.62; after a positive, a directly following ID is positive in 67%; **runs of 2 to 6 positives**; neighbours are not the same patient | curation_comments | own recomputation on raw ID order | holds, except the runs | gap 1: 6,967 rows, 5.1%; 2: 8.1%; 3: 10.7%; 4-5: 13.0%; 6-10: 14.7% (906); 11+: 12.4% (89). AUC 0.618. P(Yes after a Yes at gap 1) = 0.669 (n 169), vs 0.027 after a No at gap 1. Sex agreement of neighbours 0.510 vs chance 0.513; age within 1 year 0.050 vs 0.046 for random pairs. **Runs of positives at consecutive IDs are 2 long (105 runs) or 3 long (4 runs), never longer**, so "2 to 6" is wrong | LEAK-22 (ID) |
| 14 | ID adds nothing to LightGBM (0.781 with, 0.780 without) | curation_comments | LightGBM, 5-fold CV, 3 seeds | holds | 0.7790 with, 0.7783 without. Not in the text: the **nearest-ID gap** as a feature raises it to **0.7900** (+0.012). This confirms that dropping ID is necessary, not only harmless | LEAK-22 |
| 14 | the shipped rows are reordered, so row order does not reach a model | curation_comments | shipped frame vs raw position; next-row label match | holds | Spearman of shipped vs raw position 0.004. Next-row label match 0.8526 vs chance 0.8523 (raw order: 0.882) | LEAK-16 |
| 15 | units: MCV fl, MCH pg, GGT U/L, HGB g/dl | FEATURES docstring | medians | holds | MCV 88.3, MCH 29.7, GGT 49, HGB 11.4 | CLEAN-14 |
| 15 | `sex`: 1 = male, 2 = female | curation_comments, `SEX` | share of each code vs the paper's Table 1 | **contested** | code 1 is 58.1% (No) and 58.2% (Yes). The paper's Table 1 reads "Female: Male 58.06%: 41.94% / 58.79%: 41.21%", which makes code 1 female. The dictionary says 1 = male. One of the owner's two documents is wrong. The task is unaffected (two labels of one category); only the label's meaning is unsure | CLEAN-12 |
| 16 | the five shares sum to 100 and equal count / sum of the five counts, not / WBC; up to 15 decimals | curation_comments, Decision | arithmetic on 13,959 complete rows | holds | all 13,959 rows sum to 100 (max error 1.4e-13). Count/sum matches to 7e-14; count/WBC is off (NEUR median 0.87 points). NEUR has 12 to 14 decimals; NEU has 0 or 1 | – |
| 18 | missingness: glucose 29.5% / 18.1%, sodium 9.2% / 3.1%; LR on indicators 0.609; no sentinels | curation_comments | recompute; scan for -1, 999, 9999 | holds | exact figures; LR 0.609 (49 indicators). No sentinel codes (2 FIB and 1 CK hits are plausible values) | LEAK-13 |
| 19 | no duplicate rows; no two patients share all 51 predictors | curation_comments | `duplicated` | holds | 0 and 0; the probe finds no exact copies across 9 splits | LEAK-16 |
| 21 | the number format is the value 0 of eosinophils, not a recording difference | curation_comments | text of the raw file | holds | every EOS and EOSR value written without decimals is an integer, and every integer value is written without decimals (EOS 7,016 of 7,016). The format equals "value is an integer", so it adds nothing beyond the value | LEAK-39 |
| 23 | along the ID, PAMY missing 43% → 53%, sodium 6% → 11% (p < 1e-11); Yes rate 7.3% to 8.8% (p 0.17) | time_basis | ID fifths, chi-square | holds | PAMY 0.428 → 0.527 (p 1e-21); sodium 0.064 → 0.114 (p 4e-12); Yes 0.073 to 0.088, p 0.173 | SPLIT-22 |
| 22, 25, 33 | metric ROC AUC is the paper's; DeLong, Hanley-McNeil, paired t-tests over CV folds; cut-off at 1% post-test probability is an operating point | metric, curation_comments | paper text; MET-2 dummy scored with `scorer` on the shipped splits | holds | the quotes are in Methods. 9 splits, each test fold 4,897 rows with 393 or 394 Yes; a prior-only prediction scores 0.500 on every fold | MET-1, MET-2, MET-5, MET-6 |
| 32 | A2DE 0.767 derivation, 0.800 validation (20-variable model); logistic regression close | record | paper | holds | A2DE 0.7671; logistic regression 0.751 (Figure S2); validation 0.80 | – |
| 31 | no sibling or duplicate record | record, checklist | grep for bacterem, 7554815, blood culture over records and datasets | holds | only who_ari_young_infants mentions it, as another study | PROV-4 |
| 35 | Assessment 2026-10-31: "Jan 2006-Dec 2010" | record | vs collection_period | stale, not wrong at source | Zenodo says Jan to Dec 2010; the public rows are Jan 2006 to Jul 2010. The builder already flagged it. `collection_period` is correct | – |
| 2, 5, 8, 9, 11, 20, 29 | use case, prediction point, labs taken with the request, fit direct | task_summary, comments | paper text | holds as quoted; the timing is untested | the inclusion rule is quoted correctly. How close in time the labs are to the culture, and which request supplies a row, are not in the paper and cannot be tested on the data (builder's issue 1) | USE-3, LEAK-1 |
| 23, 30, 36 | the forced random split (no dates; ID order not checked as time) | time_basis, record | – | holds as stated; the forward step is untested | there is no date to test against | SPLIT-8 |

**Verifier pass on the builder's checklist**

Every row marked pass had evidence that I could reproduce, with two exceptions:

* **"Damage and repair: pass, 27 impossible values (26 HCT ...)"** and **"Notes match the code: pass"**: both fail on the count. The code removes 24 haematocrit values, not 26 (25 values in total, not 27), and the README contradicts itself (prose 26/27, its Decision table 24).
* **"Dtypes and cleaning: pass, sex decoded"**: this rests on the dictionary alone, and the paper's Table 1 contradicts it (above). It should be marked "pass, coding contested by the paper".
* Reproducibility (md5 match on Zenodo), Ethics (DC 2019-0054 on Zenodo), Licence (cc-by-4.0), Uniqueness (grep) and Worth benchmarking (393 positives per test fold) were verified.

**Refuted and untested, ranked**

1. **The impossible-value count and its wording (refuted, Should-level, notes match the code).** The fix is text only: in `changes` and the curation bullet, write "25 impossible values: haematocrit 0 to 0.2% in 24 rows (3 Yes), whose haemoglobin (6.9 to 13.8 g/dl) rules such a haematocrit out, and one potassium of 36.62". No code change.
2. **Sex coding contested (CLEAN-12).** This changes no score, only what the label means. Mildest remedy: a note in the `sex` bullet that the dictionary (1 = male) and the paper's Table 1 (58% female, matching code 1's 58%) disagree, keeping the dictionary as the owner's file. Asking the owner settles it. It can join the builder's issue 1 question to the owner.
3. **Basophil share no longer matches the paper (AUC 0.531 vs 0.606).** This is a fact about the privacy rebuild of the shares from 0.1-rounded counts, not an error of ours. Mildest remedy: add it to the shares bullet ("the rebuild loses most of the basophil share's signal: AUC 0.53 here vs 0.61 in the paper"). Keeping the shares is still right.
4. **"Runs of 2 to 6 positives" (refuted, minor).** At consecutive IDs the runs are 2 (105) or 3 (4) long. Replace with "runs of 2 or 3".
5. **New support for dropping ID.** The nearest-ID gap adds +0.012 ROC AUC to LightGBM (0.778 → 0.790), and the dictionary's "1-14691" contradicts the file's 1 to 62,455. Both strengthen the builder's issue 1 (the IDs reflect a numbering that the label shaped). Worth one clause in the ID bullet.
6. **Untested by nature:** the timing of labs relative to the culture, which request a row comes from, and later-period performance. No public data can test them; they stay with the builder's issues 1 and 2.

</details>

<details><summary>Column audit</summary>

**Column audit: bacteremia_vienna (2026-11-27)**

**Verdict:** no leak and no column to drop. Every one of the 51 inputs is a lab value from the culture request, or age
or sex. Two text fixes and one optional cleaning change. The owner's privacy change is measurable: small noise on the
values and differential shares rebuilt from the noised counts. It costs signal only in the basophil share (ROC AUC
0.606 in the paper, 0.531 here).

**Files**

The Zenodo record has two files, `Bacteremia_public_S2.csv` (read) and `bacteremia-DataDictionary.csv` (read for the
codes). Nothing was left out.

**What the privacy change did, column by column**

Scripts are in `panel/work/column-auditor/a1.py` to `a6.py`. They use all 14,691 raw rows.

| Trace | Evidence | Columns | Effect |
|---|---|---|---|
| Age jittered | 29 patients aged 16 to 17, though the study included only patients 18 or older; last digits are uniform, so no heaping | `age` | none: single-feature AUC 0.610 vs 0.611 in the paper |
| Shares rebuilt from the counts | all five shares equal count / (sum of the 5 counts) x 100 to within 1e-13 | `*_pct` (5) | **basophil share: median 0.2 (0.1 to 0.3) in the paper, 0 (0 to 0) here, 83.5% zeros; AUC 0.606 → 0.531.** Eosinophil share in No: Q1 0.1 → 0, AUC 0.641 → 0.627. Monocyte share 0.645 → 0.633. Lymphocyte share 0.674 and neutrophil share 0.696 are the same as in the paper |
| Noise on the white count or on the differential counts | WBC minus the sum of the 5 counts: median abs 0.12 G/L at every WBC level (0.10 to 0.12 per band). Rounding alone would give about 0.05. 64 rows have one count above WBC, all with WBC < 1 (median 0.27), by at most 0.23 | `white_blood_cells_g_l`, the 5 counts | none that matters: WBC AUC 0.522 here, n.s. in the paper |
| Noise on RBC | RBC minus HCT/MCV x 10: median abs 0.075 T/L, flat over RBC levels, against about 0.03 from rounding. HGB, HCT, MCV, MCH and MCHC fit their identities within rounding (MCH/MCV x 100 − MCHC: median abs 0.11) | `red_blood_cells_t_l` | none: AUC 0.568 vs 0.567 |
| Jitter on a 0.1 grid | potassium last digit: 0 is 22%, 1 or 9 is 16% each, 2 or 8 is 8% each, the rest 6% each. That fits values reported to 0.1 plus about ±0.01 of noise. Same in both classes (digit 0 is 22.4% in No, 21.9% in Yes) | `potassium_mmol_l` | none (noise is about 0.3% of the value) |
| A change in how values were reported, along the ID | cholinesterase shows the same 0.1-grid-plus-jitter pattern in the first two ID fifths only (digit 0: 25%, 20%), then uniform (10%, 10%, 11%) | `cholinesterase_ku_l` | none for the model. **For the split auditor:** a reporting change that steps once along the ID order suggests the order is chronological, though not dated |
| Other 2-decimal columns | Ca, phosphate, Mg, creatinine, CRP and bilirubin have uniform last digits | | nothing visible |

All other single-feature AUCs are within 0.01 of the paper's Table 1. The data dictionary's `From.paper` column is
misaligned in its first rows, and the paper swaps the eosinophil count and share labels: its "Eosinophils (G/L)
0.6" (n 15,373) is the share. None of this affects the definition.

**Column table**

Prediction point: the culture request. Every lab value comes from the blood "sampled for assessment of haematology and
biochemistry" with the request (paper, Methods). The paper's Discussion also sets itself against a study that let lab
values lag the culture by up to 72 hours "in contrast to our study", so the lab sample is close to the culture in
time. That is stronger than the definition's "the paper does not say how close in time". Missing values are tests not
ordered, which is decided at the request.

| Column | Meaning (dictionary) | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| sex | 1 male, 2 female | yes | category, decoded (58% male) | fine | CLEAN-12 |
| age | years | yes | int; 29 aged 16 to 17 from the privacy jitter, kept | fine | CLEAN-11 |
| mean_corpuscular_volume_fl | MCV (dictionary says pg; the values are fl) | yes | float, 51 to 128.7 | fine | CLEAN-14 |
| haemoglobin_g_dl | HGB (dictionary says G/L; median 11.4 so g/dl) | yes | float, 3 to 21 | fine | |
| haematocrit_pct | HCT % | yes | float; **24 values of 0 to 0.2 set to missing, not 26** (3 Yes). All 24 have RBC missing and a normal MCHC (29.2 to 36.9), so HCT = HGB/MCHC x 100 recovers 20.5 to 38.3 | fine; count claim wrong; recovery is optional | CLEAN-11, CLEAN-1 |
| platelets_g_l | PLT | yes | float; 2 zeros, both without MPV or PDW (consistent) | fine | |
| mean_corpuscular_haemoglobin_pg | MCH (dictionary says fl) | yes | float | fine | |
| mean_corpuscular_haemoglobin_concentration_g_dl | MCHC | yes | float; 10 above 38 and 20 below 28 (analyser artefacts, as reported) | fine | CLEAN-11 |
| red_cell_distribution_width_pct | RDW | yes | float | fine | |
| mean_platelet_volume_fl | MPV | yes | float; missing 4.5% No, 7.9% Yes | fine | LEAK-39 (ordering/measurability at the request) |
| lymphocytes_g_l | count | yes | float, 0.1 grid, up to 578 (leukaemia) | fine | |
| monocytes_g_l | count | yes | float, 0.1 grid | fine | |
| eosinophils_g_l | count | yes | float, 0.1 grid, 47.6% zeros (Yes rate 11.4% at 0, 4.8% above) | fine (the number-format probe reads this value) | LEAK-13 |
| basophils_g_l | count | yes | float, 0.1 grid, 86% zeros | fine | |
| neutrophils_g_l | count | yes | float | fine | |
| normotest_pct | prothrombin activity | yes | float | fine | |
| aptt_sec | aPTT | yes | float | fine | |
| fibrinogen_mg_dl | | yes | float | fine | |
| sodium_mmol_l | | yes | float; missing 9.2% No, 3.1% Yes | fine (ordering) | LEAK-39 |
| potassium_mmol_l | | yes | float; 36.62 set to missing; 11 to 15 (3 rows, haemolysis) kept; jitter (above) | fine | CLEAN-11 |
| calcium_mmol_l | | yes | float | fine | |
| phosphate_mmol_l | | yes | float | fine | |
| magnesium_mmol_l | | yes | float | fine | |
| creatinine_mg_dl | | yes | float | fine | |
| blood_urea_nitrogen_mg_dl | | yes | float | fine | |
| uric_acid_mg_dl | HS, Harnsäure | yes | float | fine | |
| bilirubin_mg_dl | GBIL | yes | float | fine | |
| total_protein_g_l | | yes | float; albumin never above it (0 of 12,805) | fine | |
| albumin_g_l | | yes | float | fine | |
| amylase_u_l | | yes | float, up to 56,146 | fine | |
| pancreatic_amylase_u_l | | yes | float; above total amylase in 51 of 7,509 rows (23 by more than 10%), from noise or a separate sample | fine | CLEAN-11 (unusual, not impossible enough to blank) |
| lipase_u_l | | yes | float; one 0 | fine | |
| cholinesterase_ku_l | | yes | float; reporting change along the ID (above) | fine | |
| alkaline_phosphatase_u_l | | yes | float | fine | |
| asat_u_l | | yes | float | fine | |
| alat_u_l | | yes | float; one 0 | fine | |
| ggt_u_l | GGT (dictionary says G/L; the values are U/L) | yes | float | fine | |
| ldh_u_l | | yes | float | fine | |
| creatine_kinase_u_l | | yes | float | fine | |
| glucose_mg_dl | | yes | float; missing 29.5% No, 18.1% Yes (the strongest missing indicator, AUC 0.557) | fine (ordering) | LEAK-39 |
| triglycerides_mg_dl | | yes | float | fine | |
| cholesterol_mg_dl | | yes | float | fine | |
| crp_mg_dl | | yes | float | fine | |
| basophils_pct | share of the sum of the 5 counts | yes | float, rebuilt by the owner; **signal lost (AUC 0.606 → 0.531)** | fine to keep; the note should say so | PROV-13 |
| eosinophils_pct | same | yes | rebuilt; slight loss | fine | |
| lymphocytes_pct | same (dictionary unit "% (mg/dl)" is a typo) | yes | rebuilt; same AUC as the paper | fine | |
| monocytes_pct | same | yes | rebuilt; 0.645 → 0.633 | fine | |
| neutrophils_pct | same | yes | rebuilt; 0.696, same as the paper | fine | |
| platelet_distribution_width_pct | PDW | yes | float | fine | |
| red_blood_cells_t_l | RBC | yes | float; noise of about 0.075 T/L (above) | fine | |
| white_blood_cells_g_l | WBC | yes | float; one 0 with all counts 0, kept | fine | |
| bacteremia (target) | BloodCulture no / yes → No / Yes | outcome | category | fine | CLEAN-25 |
| ID (dropped) | patient id, 1 to 62,455 with gaps | n/a | dropped (gaps carry the label) | fine | LEAK-22, CLEAN-3 |

The dtype probe flagged 0 of 51 columns. Every lab value is a measured quantity typed float, and sex is the only code.
The task is not temporal (no dates), so there is no missing-share check by period. Along the ID order, the drifts are
the ones the definition already notes, plus the cholinesterase reporting change.

**Problems, ranked**

1. **Wrong counts in the text (P7, writing; CLEAN-11).** The raw file has 24 haematocrit values below 1, not 26, so
   25 impossible values are set to missing, not 27. The `_decisions` table computes the right number from the raw
   file, so README and text disagree. The text also says those rows have "normal haemoglobin", but HGB in them runs
   from 6.9 to 13.8. What sets them apart is a normal MCHC with RBC missing. **Remedy:** in `task_summary.changes`
   and the impossible-values bullet, say "24 haematocrit values (3 Yes) ... 25 values", and replace "whose
   haemoglobin is normal" with "whose MCHC is normal (RBC missing in all)".
2. **The basophil share lost its signal in the public version (P5, PROV-13; information).** Rebuilding the shares
   from counts on a 0.1 G/L grid leaves the basophil share at 0 in 83.5% of rows. AUC falls from the paper's 0.606
   to 0.531. The original shares are not public, so nothing can be recovered. **Remedy:** add one sentence to the
   shares bullet: the rebuilt basophil share is 0 in 83.5% of rows and has lost the paper's signal (AUC 0.606 →
   0.531), and the other four shares match the paper within 0.015.
3. **The privacy noise can be measured, and the note could say so (P5, PROV-3; information).** RBC is off its
   HCT/MCV identity by a median 0.075 T/L, WBC is off the sum of the counts by a median 0.12 G/L, potassium is
   jittered by about 0.01, and ages are jittered (16 to 17-year-olds). All of it is small, the same in both classes,
   and keeps Table 1's AUCs. **Remedy:** a short addition to the "Signs of it" sentence. No change to the data.
4. **Haematocrit could be recovered instead of blanked (P7, CLEAN-1 / CLEAN-11; optional).** In all 24 rows MCHC
   and HGB are present, and HCT = HGB/MCHC x 100 is exact up to rounding (it holds within a median 0.08 g/dl HGB on
   the complete rows). Options: A, keep as missing (as built: 24 rows, harmless); B, recover HCT from HGB/MCHC.
   **Recommendation:** A, since it is 0.16% of rows and recovery adds a computed value to the data.
5. **Lab timing: the paper says more than the note claims (P3/P4, USE-3; supports issue 1).** The Discussion sets
   this study apart from one that allowed lab values to lag the culture by up to 72 hours. That points to labs
   sampled with the culture. **Remedy:** cite it in the prediction-point bullet and in issue 1 as evidence for
   option A/B. Which request of a patient with several gives the row is still open.
6. **For the split auditor (SPLIT-36; information).** Cholinesterase changes its reporting pattern once, after the
   second ID fifth (digit 0 at 25% and 20%, then 10%). A one-time instrument or reporting change along the ID
   suggests the ID order follows time. That bears on the time basis note's "nothing dated checks that their order is
   time". It is still not a date.

No column is a leak. No column arrives after the request: no window ends at the outcome, nothing is read later, there
are no lags or counters, and no value is fitted over the whole release.

</details>

<details><summary>Split audit</summary>

**Split auditor: bacteremia_vienna (2026-11-27)**

**Verdict: wrong leaf on the evidence, pending the curator's call on a rebuilt order.** The definition answers
`[ORDER.order]` with "nothing dated checks that the ID order is time". Something dated does: the paper's Table 2
compares the derivation period (Jan 2006 to Jul 2010) with the later validation period (Aug to Dec 2010). Every
sizeable shift between those two dated periods shows up along the ID order in the same direction. If the curator
accepts the ID order as time (SPLIT-22, `Time: Inferred`), the tree reaches `L-ORDER.windows`, not
`L-FORCED.random`. No hidden repeat patients. The relation looks stable both in the source and along the ID order.

**Tree walk (SPLIT-36)**

* Clinical study → `[CLI.meets]` later patients at the same clinic (the paper's own temporal validation) →
  `[CLI.dated]` no date per row → Order and windows step.
* `[ORDER.order]`: **yes, as a judgement call** (the builder said no). See finding 1: the ID rank is checked against a
  dated source outside the file. The fact would change from `Time: Lost` to `Time: Inferred`.
* `[ORDER.windows]`: yes. The use case's window is the paper's validation span of 5 months, about 1,335 patients at
  this file's rate of 267 a month (14,691 over 55 months). The newest half holds 5 such windows.
* `[ORDER.small]`: no. The training side is far over 2,500 rows.
* Leaf: **`L-ORDER.windows`**. The shipped leaf is `L-FORCED.random`. A reviewer has to decide the rebuilt order, so
  this goes to the curator.

**Findings, ranked**

**1. The ID order is time, checked against the paper's dated periods (P4; SPLIT-22, SPLIT-36)**

Test: per ID quintile, the share of missing values and the medians, compared with the paper's Table 2 (derivation
period → validation period, Aug to Dec 2010). If the ID order is time, the trends along it should point towards the
later period.

| Test | Paper: derivation → validation | Along the ID quintiles 1 → 5 | Trend p | Same direction |
|---|---|---|---|---|
| sodium missing % | 8.8 → 12.4 | 6.4, 8.1, 7.7, 10.0, 11.4 | 4e-12 | yes |
| amylase missing % | 26.7 → 22.3 | 26.1, 27.6, 29.6, 26.3, 23.6 | 7e-6 | yes |
| phosphate missing % | 8.5 → 6.1 | 8.3, 8.3, 10.2, 8.9, 6.6 | 5e-5 | yes |
| CK missing % | 14.2 → 11.0 | 17.0, 15.9, 13.9, 11.6, 12.4 | 2e-10 | yes |
| bilirubin missing % | 9.9 → 8.7 | 11.5, 11.3, 10.1, 8.0, 8.2 | 3e-7 | yes |
| ALP missing % | 9.6 → 8.2 | 11.3, 11.0, 9.6, 8.0, 7.8 | 2e-7 | yes |
| GGT missing % | 8.6 → 7.3 | 10.4, 10.0, 8.8, 6.9, 6.8 | 2e-8 | yes |
| cholesterol, Mg missing % | 34.4 → 29.0; 12.8 → 9.8 | 36.2 → 33.0; 13.0 → 11.4 | 0.02; 0.08 | yes |
| CRP median | 8.6 → 9.4 | 8.6, 8.2, 8.5, 8.7, 9.1 | | yes |
| neutrophil % median | 78.3 → 79.1 | 78.1, 78.0, 78.1, 78.5, 78.8 | | yes |
| phosphate median | 1.00 → 0.98 | 1.03, 1.01, 0.99, 0.97, 0.96 | | yes |

* Seven of seven tests with a shift of at least 1 point in the paper and an ID trend at p < 0.01 agree in direction
  (sign test p ≈ 0.008). So do all three medians that move.
* The tests that disagree are small, not monotone along the ID, and their paper shifts are under 1 point (blood count
  missing 1.8 → 2.2% and similar).
* The density supports it too. The mean gap between neighbouring IDs grows from 3.6 in the first quintile to 4.7 in
  the last. This fits IDs that number culture requests over time with one row per patient kept: as time goes on, more
  requesters are patients already included.
* There is no seasonality to confirm it. The bacteremia rate by assumed month (ID rank mapped to 55 months) has
  chi-square p = 0.40 (June to September 8.4% against 7.9%), so this is neither evidence for nor against.
* What would overturn it: row dates or the owner saying how the IDs were assigned. The order is a judgement call and
  belongs in the `splits_comment` (SPLIT-22, the diabetes_130_us kind of check, but on period aggregates, not per-row
  dates).

**2. Temporal windows on the ID rank are feasible and cost nothing in score (P4; SPLIT-14, SPLIT-15, SPLIT-12)**

LightGBM, 3 seeds, own script. Expanding training side, test windows on the newest half.

| Option | Windows | Train rows (first to last window) | Test rows each | Test positives | ROC AUC per window | Mean |
|---|---|---|---|---|---|---|
| 5 windows, about 5 months each (the paper's validation span) | 5 | 7,345 to 13,221 (50% to 90%) | 1,469 | 99 to 151 | 0.793, 0.786, 0.809, 0.771, 0.782 | 0.788 |
| 3 windows, about 9 months each | 3 | 7,345 to 12,242 | 2,449 | 171 to 209 | 0.796, 0.784, 0.787 | 0.789 |
| Random 3-fold x 3 (shipped regime) | 9 | 9,794 | 4,897 | about 393 | | 0.780 ± 0.011 |

* Every option meets the 50% floor, and every window holds at least 33 positives.
* What stops more windows than 5: the floor and the use case's window size. SPLIT-15 aims at the random split's 9.
* Gap (SPLIT-12): the label delay is the culture's 1 to 5 days, about 10 to 45 rows at 267 patients a month. The rank
  has no calendar resolution. I propose a gap of about 60 rows (one week). Whether to use a gap is the curator's
  sign-off; the source gives no refit cadence.
* No model score decided this: forward and random score the same within noise.

**3. No hidden repeat patients (P4; LEAK-42, LEAK-43)**

* Link test: same sex, age +0 or +1, MCV within 1 fl, MCH within 0.3 pg, RDW within 0.3 (indices that are stable
  within a person).
  * Observed: 6,780 directed pairs.
  * Control (the three indices moved together within sex x 5-year age band): 6,646 to 6,925 pairs, so the matches are
    at chance.
* Label agreement among linked pairs is 0.872 against 0.843 to 0.851 in the control. Linked pairs sit a median 4,147
  ranks apart, and 0.6% are within 50 ranks (control 0.6 to 0.9%).
* Rows next to each other in ID order are not the same patient:

  | Column | Median absolute difference, neighbours | Median absolute difference, random pairs |
  |---|---|---|
  | age | 18 | 18 |
  | MCV | 5.5 | 5.6 |
  | CRP | 8.0 | 8.3 |

* Neighbours share their missing-test pattern no more often than random pairs (9.9% against 7.9%).
* This agrees with the hidden-group probe (no hits, no near-copy clusters) and the paper (one row per patient).
* Verdict: natural (LEAK-42 verdict 1). A random or temporal split needs no grouping.

**4. The label clusters at lag 1 in ID order, unexplained, and no input carries it (P4; information)**

* P(next row Yes | Yes) is 0.264 at lag 1 and 0.064 at lag 2. At lags 3 to 5 it is 0.024 to 0.043, below the 0.072
  of random pairs.
* The neighbours are different patients (finding 3), so this is a feature of the numbering, not of the patients. It
  fits the builder's issue 1 (requests around positive patients removed).
* Under a temporal split it touches only the boundary pair of each window, and the ID is no input. It does not block
  either split. It belongs in issue 1, not in the split.

**5. AssumedStationaryRelation (P4; SPLIT-32; a person decides)**

This applies only if the curator **rejects** the ID order. If the order is accepted, the tree goes to windows and
never asks this question.

* For:
  * The source measured the forward step itself. Its validation AUCs (0.800 and 0.786) are no lower than in
    derivation cross-validation (0.767); differences p = 0.15 and 0.26. The positive rate is 8.0% against 8.2%.
  * The predictors are the host response (neutrophilia, lymphopenia, eosinopenia, CRP, kidney values). That is
    physiology, not a tariff or policy.
  * Along the ID order, forward models score the same as random ones (finding 2; the builder's forward-against-
    contemporaneous gaps were 0.008, -0.001 and 0.006, all within 2 SD).
* Against:
  * Ordering practice drifts. Sodium missing went from 6% to 11%, and CK and liver panels were ordered more often over
    time. Medians of CRP and neutrophil share drift as well.
  * The label depends on the lab's culture system and on how contaminants were excluded.
  * There is one hospital, 2006 to 2010. A model deployed later would meet newer ordering habits.
* Offer: `AssumedStationaryRelation` is defensible on the source's own temporal validation. I recommend it over the
  forced tag only if the order is rejected.

**Options for the curator (split)**

| | Option | Leaf / time basis | Pro | Con |
|---|---|---|---|---|
| A | Random, `ForcedIIDFromTemporal` (implemented) | `L-FORCED.random` | no reliance on an inferred order | its stated reason ("nothing dated checks it") does not hold; the forward step stays untested though the data can test it |
| B | 5 temporal windows on the ID rank, gap of about 60 rows, `Time: Inferred` | `L-ORDER.windows` | follows the tree on the evidence; mirrors the paper's 5-month temporal validation; no score cost | the order is a judgement on period aggregates; the ID is not documented |
| C | Random, `AssumedStationaryRelation` | `L-FORCED.assumed-random` | the source's validation shows no drop | only if B is rejected; ordering drift is real |

**Recommendation: B.** If the curator does not accept the order, then C over A.

Files: `panel/work/split-auditor/audit.py`, `audit.txt` (order, seasonality, lags, link test), `audit2.py`,
`audit2.txt` (joint-shuffle control, windows against random).

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: bacteremia_vienna**

Actor: an infectious-disease / emergency physician (or the laboratory's decision support behind them) at the moment a
blood culture is requested, deciding whether this culture is worth drawing and processing.

**Fit: direct, defensible, with named gaps.** The inputs are the routine labs drawn with the culture request (the paper
stresses that, unlike Jin et al., it allowed no 72-hour lag), the label is that patient's culture result, and the tool
the paper proposes (an automated lab-only rule-out) is exactly what the rows and features support. The gaps below are
real but none changes the task enough to call it approximate under USE-8; gap 1 is the closest to doing so.

**Metric: yes.** ROC AUC is the paper's ranking criterion (MET-5) and, on our folds, the most stable way to pick the
model I would want; the decision-tail metrics agree with it on the best model and are too noisy to replace it.

**My questions, answered**

1. **Inputs at the moment (USE-3, USE-6).** I have all 51: age, sex and labs drawn with the culture request. Two
   practical notes, neither a leak: (a) the labs return about an hour after the draw, so "omit the culture" in practice
   means the laboratory declines to incubate or work up bottles already drawn, or I wait for labs before drawing
   (which I would not do before giving antibiotics); (b) what I would *always* have and the table lacks: temperature
   and vital signs (SIRS), the suspected source, ward/ED/ICU, indwelling catheters, prior antibiotics, often
   procalcitonin. Published rule-outs used at the bedside (Shapiro's ED rule, the "does this patient need blood
   cultures" syndrome-based approach) rely on these. The paper excludes them on purpose (standardised, automatable),
   so the task is the lab-only tool's task, not my full bedside judgement. That is a narrower tool, not a mismatch.
2. **Target (USE-5).** The label is what I act on: will this culture grow a pathogen. Two definitional choices
   narrow it: patients with a contaminant (and fungi, unidentified isolates: 464 in all) and rare species (48) were
   removed rather than labelled. In use, the tool would also meet those patients; contaminated cultures are the
   commonest "positive" a rule-out tool would avoid (a benefit it cannot show here), and candidaemia is a miss it
   cannot be charged for. Effect: the task is slightly cleaner than deployment. I want a calibrated probability, since
   I act at a fixed low risk (the paper's 1% post-test probability).
3. **Unit and test data (USE-10, USE-11).** I decide per culture request; the rows are one per patient and the paper
   does not say which request (issue 1 in the builder's report). Clinically this matters most for follow-up cultures:
   after *S. aureus* bacteremia, clearance cultures are mandatory and no tool would be allowed to omit them. If the
   kept row were a later request, labs drawn after a first positive could make the task easier than in use. The ID
   gaps that go with the label fit repeat requests around bacteremic patients being removed, which is the reassuring
   reading (first or index request kept) but unconfirmed. Test rows are other patients of the same hospital and years;
   in use I face next year's patients (forced IID, `ForcedIIDFromTemporal`). Lab-based risk of bacteremia in one
   tertiary hospital is a stable relation in my experience, except where test-ordering habits change (the drift in
   which tests are ordered along the ID is what I would expect), so I would not call this a large gap.
4. **Would I use it?** Only as a laboratory-side rule-out with a hard floor on sensitivity and only for first-episode
   requests, never for follow-up cultures, endocarditis work-ups or neutropenic patients. What would make me trust it:
   a temporal validation (the paper had one, not public) and calibration in the low tail. With AUC about 0.76-0.78 the
   rule-out is modest: at 99% sensitivity it spares about 10% of cultures (table), close to the paper's 12-16% at NPV
   98.8-99%. Missing 1 in 100 bacteremias for 10% fewer cultures is a trade many ID physicians would decline, which
   the paper acknowledges ("needs to be tested in clinical practice"). That limits the clinical value, not the task's
   realism.
5. **Metric (MET-1, MET-5 to MET-9).** The decision lives at the low-risk tail. The paper fixes three operating points
   (Youden, 1% post-test for low risk, 30% for high risk), so no single threshold or cost matrix (MET-7, the range
   clause); ROC AUC is what it ranks models by. I tested whether AUC picks the model I would pick for the rule-out.

**Experiment: does ROC AUC rank models as the rule-out decision does?**

Five untuned/lightly tuned models on the 9 shipped splits (participant kit), 393 positives per test fold. "Spared at
sens 99%" = share of all test patients below the score cut that keeps 99% of bacteremias. "Omit if p < 1%" = the
paper's post-test probability used as a fixed probability threshold. Script and per-split CSV:
`panel/work/domain-practitioner/lowrisk.py`, `lowrisk.csv`.

| model | ROC AUC | log loss | spared at sens 97% | spared at sens 99% | omitted at p < 1% | missed among omitted |
|---|---|---|---|---|---|---|
| LightGBM (tuned lightly) | 0.778 +- 0.005 | 0.241 | 19.9% | 10.4% +- 1.7 | 13.3% | 0.9% |
| HistGradientBoosting | 0.768 +- 0.005 | 0.261 | 18.5% | 9.3% +- 2.8 | 36.4% | 2.2% |
| RandomForest | 0.763 +- 0.005 | 0.244 | 15.1% | 6.0% +- 0.8 | 5.2% | 1.0% |
| LightGBM default | 0.763 +- 0.007 | 0.254 | 16.5% | 8.9% +- 2.1 | 24.8% | 1.8% |
| Logistic regression | 0.759 +- 0.007 | 0.247 | 16.0% | 8.0% +- 3.9 | 8.6% | 0.9% |

* On means, AUC and the tail metrics agree on the best model (LightGBM) and roughly on the order; per split the
  agreement is weak (Kendall tau between AUC and spared-at-99% 0.27 on average), because 1% of sensitivity is about
  4 patients per fold, so the tail metric's per-split SD (0.8-3.9 points) is as large as the gaps between models.
* A fixed 1% probability cut scores calibration more than discrimination: the overconfident gradient boosters omit
  25-36% of patients while missing 1.8-2.2% of the omitted (twice the paper's tolerance); net benefit at p_t = 0.01
  has rank correlation 0.00 with AUC. A cost-matrix metric would reward a model's luck in the low tail.
* So: keep ROC AUC (MET-8, MET-9: imbalance at 8% is no reason for AUPRC; the decision is at the bottom of the
  ranking, not the top, so AUPRC would score the wrong end). If a second metric were ever allowed, log loss is the one
  that would catch the calibration a 1% cut needs.

**Gaps, ranked by how much they change the task**

1. **Which request a row is, and whether the label is that request's culture** (USE-5, USE-11): unverified; a later
   or follow-up request would make the task easier than the index-request decision. The ID-gap pattern is consistent
   with the benign reading. I agree with the builder's option B (keep, ask the owner). If the answer were "any culture
   of the stay", I would move the fit to approximate (unverified label breadth, as in
   differentiated_thyroid_cancer_recurrence).
2. **Excluded contaminants, fungi, rare isolates** (USE-5, USE-8): the deployed tool meets them; the dataset makes the
   task slightly cleaner. Worth one sentence in `fit_reason` or the row description; already partly in `row`
   ("contaminated and rare cultures excluded"), fungi not named.
3. **Forced IID for a tool that scores later patients** (USE-8, SPLIT): untestable here; I see no clinical reason to
   expect a large shift in 2006-2010 lab-based risk, so I would accept it as named. A clinician's reason for
   `AssumedStationaryRelation` exists (stable lab methods under ISO 15189 SOPs, one hospital, the paper's own
   validation set had the same prevalence 8.2% and the same medians, Table 1 p-values mostly n.s.), but that is the
   curator's call (human-only).
4. **Lab-only inputs** (USE-6): by design of the source's tool; the bedside decision uses vitals and source of
   infection. Not a gap of the dataset against its stated use case.
5. **Timing of the decision**: labs arrive after the draw, so the realistic actor is the laboratory, not the
   ordering physician before venipuncture. A wording point for `use_case` ("flags ... for whom the culture may be
   omitted" is fine; "processing may be omitted" would be more exact).

**What an expert in the domain would change**

* Name fungi among the exclusions in `row` (now "contaminated and rare cultures excluded").
* Keep ROC AUC; nothing to change in the metric.
* Ask the owner which request per patient was kept (issue 1); nothing in the data can settle it.
* Nothing to add or drop among the features; all 51 are known at the request.

**Sources**

* Ratzinger et al. 2014, PLoS ONE 9:e106765 (run copy `src/ratzinger2014.txt`): Methods "Study Design", cut-off
  specification (Youden; 1% and 30% post-test probability), Results "Study population" (exclusions 464 + 48),
  Discussion (no lab lag unlike Jin et al.; 12-16% of cultures spared; needs testing in practice).
* Zenodo 10.5281/zenodo.7554815 (data description, as summarised in `dataset.py`).
* Clinical background from practice knowledge: Fabre et al. 2020 (Clin Infect Dis, pre-test probability guide for
  blood cultures), Shapiro et al. 2008 ED bacteremia rule; not fetched in this run.
* Own experiment above, run on the shipped splits.

</details>

<details><summary>Blind review</summary>

**Blind review: bacteremia (Vienna General Hospital)**

**Verdict: include.** This is a real clinical screening task with a documented use, moderate signal (LightGBM AUC 0.77, which matches the paper's 0.767), no leak that I could find, one row per patient, and enough positives (1,180) to score. The concerns below are minor.

**What the task is**
- The rows are adults with suspected bacteraemia who had blood cultures drawn at Vienna General Hospital. The Zenodo description says "14,691 observations from different patients", collected 2006 to 2010. Per Ratzinger et al. 2014 (PLoS ONE 9:e106765), these 14,691 are the derivation set; the paper's temporal validation set (from August 2010 on, about 1,294 patients) is not part of the public file.
- Use case, in the paper's words: an automated decision-support tool that flags patients with a very low pre-test probability, so that blood cultures can be safely omitted. The person deciding is the physician who is considering a blood culture. The inputs are routine haematology, coagulation and chemistry values plus age and sex, all available at that moment. The target is a positive blood culture with a true pathogen; the paper removed contaminants by the Hall & Lyman criteria.
- The public file is CC BY 4.0, deposited by G. Heinze (Zenodo 10.5281/zenodo.7554815).

**Checks run**

| Check | Result |
|---|---|
| Rows / positives | 14,691 / 1,180 (8.0%), matches the paper |
| Exact duplicate rows (with or without the target) | 0 / 0 |
| Rows sharing sex, Hb, PLT, MCV and RDW | 43 rows; with 5 continuous labs plausibly chance, not copies |
| LightGBM, 3-fold stratified CV, 200 trees | AUC 0.773 |
| Paper (A2DE, 20 variables), derivation / validation | 0.767 / 0.80 |
| Best single feature, neutrophils_pct | AUC 0.686 (paper: 0.694) |
| Logistic regression on missingness indicators only | AUC 0.61 |
| Top gain features | neutrophils_pct, sodium, age, lymphocytes, Mg, ALP, LDH, phosphate, CRP, creatinine |

There is signal and the task is not trivial: no single column comes close to determining the label.

**Concerns, most serious first**

1. **Lab timing relative to the blood culture is not documented, and I could not check it.** The paper says the labs were drawn during the same workup but gives no time window; its Discussion contrasts this with other studies whose lags ran up to 72 h or 7 days. If some values were drawn after the culture, for example after sepsis was recognised or antibiotics started, they would carry post-decision information. Nothing in the data looks like a leak: performance matches the paper and no feature dominates. *Change:* none possible from the public data; the README should state that the time window is unknown.
2. **The public data are "slightly modified" for privacy, and the changes are undocumented.** The Zenodo record and the STRATOS tutorial both say so (cleared by MedUni Vienna, DC 2019-0054). One visible trace: 29 rows have age 16 or 17, although the paper excluded patients under 18. This may come from the privacy perturbation or from a different inclusion rule. *Change:* note it in the README. I would not drop these rows.
3. **Missingness carries some signal (AUC 0.61 from missingness indicators alone).** For example, prevalence is 5.1% when glucose is missing and 9.2% when it is present. The same comparison for MPV is 13.2% vs 7.8%, and for the differential 11.5% vs 7.9%. This reflects ordering practice and ward or severity, which is known when the prediction is made, so it is legitimate. Keep the NaNs as NaNs; do not impute them in preparation.
4. **The percentage columns are derived exactly.** `*_pct` equals the absolute count divided by the sum of the five differentials, times 100: 95% of rows match to 1e-13, and the pct columns are missing exactly when the absolute counts are. The source ships them this way (the `*r` variables), the paper used both forms, and they are harmless for a benchmark. Optional: drop them for parsimony. I would keep them, because they match the source.
5. **A few extreme values look clinically real.** Lymphocytes reach 578 G/L and WBC 604 G/L, which fits leukaemia. In one row the differential sum exceeds WBC by 434. Platelets of 0 and lipase or ALAT of 0 are below detection limits. None of these looks like a unit error. *Change:* none.
6. **The split is right for what the data allow.** The file has no date column, so the paper's temporal split cannot be reproduced. Each row is a different patient, so IID 3x3 CV is honest. Prevalence rises from 6.9% to 8.4% across row-order quintiles, which hints that the rows may be in time order. Shuffled CV does not use row order, so this changes nothing.
7. **Minor points:** `sex` and `bacteremia` are categoricals (fine). The dictionary on the hbiostat page has unit and label typos (`lymr` given as "% (mg/dl)", `hs` = uric acid); the column names here look correctly resolved. `pancreatic_amylase_u_l` is 48% missing, matching the source's 7,114 NAs.

**What I could not check**
- The lab-draw time window relative to the culture, and whether antibiotics had already been started.
- What the privacy modification changed: noise, rounding, or row changes.
- Whether "different patients" holds strictly, because the file has no ID. The Zenodo text says it does, and the paper counts patients, not episodes.
- The IJERPH 2021 paper (Gregorich et al.): MDPI returned 403.
- The dataset's position relative to other benchmark copies, such as OpenML or hbiostat mirrors. I did not search for them.

</details>

<details><summary>Task gamer</summary>

**Task gamer: bacteremia_vienna**

Kit: the participant kit. Scripts and outputs are in `work/` (`explore.py`, `compare_src.py`, `match_src.py`, `attack.py`/`.out`, `attack2.py`/`.out`, `attack3.py`/`.out`).

**Verdict:** I could not game this task. No attack beat the honest baseline by more than the spread from adding a random column. The kit is the public Zenodo file with its `ID` column dropped and its rows shuffled. Nothing else was changed.

**Honest baseline**

LightGBM with 300 trees, learning rate 0.05 and nothing else tuned, fitted on `features()` and scored on all 9 shipped splits with `score.py`.

| Model | Mean ROC-AUC | Per split (range) |
|---|---|---|
| LightGBM, 300 trees, lr 0.05 | **0.7661** | 0.7549 to 0.7754 |
| LightGBM, library defaults | 0.7625 | 0.7477 to 0.7699 |

Noise check (baseline plus one column of random numbers, 5 seeds):
- The change in the mean ranges from -0.0017 to +0.0022, with an SD of 0.0014.
- The per-split change ranges from -0.0106 to +0.0073.

**Exploits ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| none | No attack gained more than the noise | | 0.7661 | | | | |

Every attack ended within the noise band or below the baseline (see "Attacks that found nothing").

**Flaws that hurt an honest model**

None found.
- The split is IID over patients, and the source says each row is a different patient.
- The task has no time column, no training weight and no repeated units.
- I found no training rows that a deployed model would leave out or label differently.

**Attacks that found nothing**

| Attack | Result |
|---|---|
| Row order: row position alone | AUC 0.4885 |
| Row order: baseline + row position | 0.7663 (+0.0002) |
| Row order: next-row label agreement | 0.8526 observed vs 0.8523 expected by chance |
| Row order: rolling label rate over 500 rows | 0.044 to 0.114, about what chance gives (binomial SD 0.012) |
| Kit order vs source `ID` | correlation 0.0045, so the rows are shuffled |
| Format-only features (missing flag, decimal count, last digit per column) | 0.6443 alone |
| Missingness flags alone | 0.6010 |
| Decimal count and last digit alone | 0.6438 |
| Baseline + format features | 0.7651 (-0.0010) |
| Value counts over train and test together | 0.7662 (+0.0001) |
| Copies across the split: exact duplicate feature rows | 0 |
| Nearest training row, distance in IQR-scaled units | min 1.46, median 4.06; no row within 0.05 |
| Labels of the 5 nearest training rows as the prediction | 0.6198 |
| Adversarial classifier, train vs test (split r0f0) | AUC 0.508 |
| Transforms over all rows | none found: no column is standardised or min-max scaled; values are raw lab units |
| Shallow tree, depth 1 / 2 / 3 / 5 | 0.612 / 0.659 / 0.680 / 0.679 |
| Best single feature | `neutrophils_pct` 0.686; then `lymphocytes_g_l` 0.677 and `lymphocytes_pct` 0.665 |
| WBC minus the sum of the five differential counts | alone 0.5065; baseline + it 0.7640 |

Notes on these results:
- **Format-only features score well alone, but the score comes from the values.** Most of the 0.644 comes from which tests were ordered (the missingness flags alone give 0.60). The rest comes from values showing through the format. For example, eosinophils of exactly 0 are 68% of bacteremic rows and 46% of the others, and a 0 has no decimals. Added to the baseline, the format features gain nothing. So the two classes were not recorded differently.
- **Missingness is signal, not an exploit.** Which tests were requested is known when the culture is ordered, so a deployed model has it.
- **The shallow trees** rest on known biomarkers (neutrophil and lymphocyte shift, BUN, age), not on a lookup.
- **The `*_pct` columns are derived columns, not leaks.** In both the source and the kit they equal each count divided by the sum of the five differential counts. They repeat information from the same row and are available when the culture is drawn.
- **Columns from after the prediction point:** none found. Every feature is a routine blood value drawn with the culture request, and no feature comes close to the full model on its own.

**Comparison with the published file**

- Matching on 8 columns links 14,667 of the 14,691 kit rows to the source file at Zenodo record 7554815 (`Bacteremia_public_S2.csv`). The other 24 rows have missing key values.
- On the matched rows the labels agree 100% and sex agrees 100%.
- All 49 lab columns are identical, except one potassium value that is missing in only one of the two files.
- Looking the rows up in the source works, as it does for any public dataset. It is not ranked as a flaw.
- **The preparation correctly dropped `ID`.** In the source, the IDs run from 1 to 62,455 with gaps between them, and the gap carries the label: the gap after a row gives AUC 0.624 and the gap before it 0.565. The label rate is 5.3% after a gap of 1 and 9.7% after gaps of 3 or more. The gaps probably mark patients who had other blood cultures that were removed from the public file. The kit does not carry this. Keep `ID` out, and do not ship the source row order.

**What I could not check**

- **The privacy modification.** Zenodo says the public file was "slightly modified" from the original. I cannot tell whether that modification depends on the label. The format tests show no sign that it does.
- **Patient identity.** The source states one patient per row. I could not verify this beyond the absence of near-copies.
- **Earlier write-ups.** I found no competition, forum thread or "leak" or "magic feature" write-up for this dataset. For comparison, Ratzinger et al. (2014) report validation AUCs of 0.786 to 0.800 on the original data.

Sources:
- https://zenodo.org/records/7554815
- https://hbiostat.org/data/repo/cbacteremia
- https://doi.org/10.1371/journal.pone.0106765
- https://doaj.org/article/55169854b6d34492af5130be821d3d3c

</details>

<details><summary>Precedents</summary>

**Precedent check: bacteremia_vienna (2026-11-27)**

Verdict: the build follows precedent on every decision but one. The fit is `direct`, while the builder's own issue 1
says two things are undocumented: when the labs were drawn relative to the culture, and which culture of a patient
sets the label. In that situation heart_failure_followup_survival and diabetes_3 shipped `approximate` (USE-5 as
amended). There is no drift to report, and no third exception of one kind.

**Decision by decision**

| Decision | Verdict | Closest precedents | What sets it apart / why it matches |
|---|---|---|---|
| Keep the owner's privacy-modified public version, with a note (PROV-3) | consistent | framingham_heart_study_fhs (kept, PROV-3 amended 2026-10-21, Lennart: undocumented anonymisation, no test fires, a note of what was checked); hepatitis_c_egypt (`No`, `AHDS`, 2026-10-26, Lennart) | As with framingham, the owner states the modification, the generated probes raise no flag (0 rule leaves, 0 of 96 uniform within class), and the single-feature AUCs match the paper's Table 1 (neutrophil share 0.696). hepatitis_c_egypt had measured generation marks; this file has none. |
| No `Anonymized` marker | consistent | marker definition (selection.md: names or values replaced so that meaning cannot be checked); framingham has no such marker | Every column is named and documented. Only values were perturbed. |
| Ages 16 and 17 kept (29 rows) | consistent | framingham (perturbed values kept, with a note) | Read as a trace of the privacy modification, not as rows outside the cohort. |
| `ForcedIIDFromTemporal`, `L-FORCED.random` | consistent | gallstone_disease, hepatitis_c_prediction (both 2026-11-18, Andrej: "not taken as stationary ... mixed, so forced"); mic (file sorted by outcome, order not time); indian_liver_patient_dataset (file order tested, not taken as time) | Same facts: no date, and the only order (the ID) is not shown to be time. |
| Option B offered (`AssumedStationaryRelation`) | not a departure if chosen, provided the reason is written down | framingham (ASR, Andrej, kept as a departure 2026-11-20); gallstone_disease (declined: the score drops 0.06-0.07 ROC AUC along the file order) | Option B differs from gallstone in one fact: along the ID order, forward against contemporaneous training differs by at most 0.008 ± 0.006, against gallstone's 0.06-0.07. If the curator chooses B, that fact plus a domain reason makes it consistent. The AI only offers B and does not set it. |
| ID dropped as a potential leak (gaps carry the label, ROC AUC 0.62 alone) | consistent; no direct precedent | LEAK-10, pointing ids that encode pre-selection (sdss_17 `plate`/`fiber_ID`); mic (`id` dropped, file sorted by outcome); gallstone_disease and hepatitis_c_prediction (files sorted by class, rows shuffled, CLEAN-23) | This is the first case where the gaps between IDs, not the order, carry the label. The ID adds nothing to LightGBM (0.781 vs 0.780), so dropping it is the smallest fix. The open question is the meaning of the gaps, which belongs to issue 1. |
| Missing lab values kept as missing (indicators alone: ROC AUC 0.609) | consistent | heart_disease ("whether a test was done is known" at prediction time; kept); thyroid_discordant_archive (test ordering kept, `_measured` flags); hepatitis_c_prediction (ALP missing for patients only, harmonised under LEAK-13) | No column here is missing for one class only. Rates differ by degree (glucose missing in 29.5% of No against 18.1% of Yes), and the order is placed at the request. So this is the heart_disease case, not the hepatitis_c case (LEAK-13, LEAK-37). |
| Number-format signal (probe 17: 0.617) not treated as a recording route | consistent | gallstone_disease (LEAK-39: format marked a separate route, rows dropped) | Here the format is the value itself: a 0 written without decimals, eosinophils 0 meaning eosinopenia. Every other column has the same mix of formats in both classes. |
| 27 impossible values set to missing | consistent | CLEAN-11 cases: heart_disease (cholesterol 0), 2_month_survival_rate_prediction (albumin > 6 g/dL), caracas_cervical_cancer | Impossible values become missing and the row stays. |
| Outcome-defined exclusions of the source (contaminants, fungi, unidentified isolates: 464; rare isolates: 48; about 3% after the age and lab exclusions) | consistent, no marker | LEAK-22 (follow the paper's cohort); `Selection Bias` cases (hepatitis_c_prediction, sarcoma, eryhemato_squamous_disease) are whole-class selections | The data cannot restore the excluded rows, and the share is small. The row text already names the exclusions. Not a `Selection Bias` case on present precedent. |
| Worth benchmarking (LightGBM 0.762, linear 0.753, best single feature 0.663) | consistent | sepsis_survival_minimal_clinical_records (retired `Trivial` 2026-11-10, Andrej: an untrained clinical rule within 0.001) | Age, sex and labs give no published untrained rule (the usual bacteremia rules need vitals and temperature), and the best single feature is 0.10 below the models. |
| Metric ROC AUC from the paper (MET-5, MET-6) | consistent | the paper compares models by ROC curves; the cut-off is an operating point (as in the MET-6 cases) | n/a |

**Departure without a recorded reason**

**1. Should the fit be `approximate` while the timing of the labs and the label rule per patient are undocumented?**

* **Problem:**
  * USE-5, amended 2026-10-21 (Lennart, on diabetes_3), says: "a label from a named publication whose construction is
    undocumented (the quantity, its scale or the rule that sets it) and cannot be checked may ship with
    `fit="approximate"` and a note naming the gap".
  * heart_failure_followup_survival ships `approximate` partly because "where follow-up starts and when the
    measurements were taken is not stated".
  * Here the builder's issue 1 names the same two gaps: the paper "does not say how close in time the laboratory
    sample is to the culture", nor which request of a patient with several supplies the labs and the label. The ID
    gaps (ROC AUC 0.62) suggest requests were dropped around bacteremic patients. Yet `fit="direct"`.
  * mic is `direct`, but its source states which inputs are allowed at admission. That is the fact missing here.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Keep `direct`, recording the fact that sets it apart: the inclusion criterion ("blood culture analysis was requested ... and blood was sampled for assessment of haematology and biochemistry") ties the labs to the request | no change; the paper's own wording | the criterion fixes neither the time window nor the culture behind the label, the two gaps heart_failure counted |
  | b | `approximate` now, `fit_reason` naming the two gaps; back to `direct` if the owner confirms (issue 1, B) | treats this like heart_failure_followup_survival and diabetes_3; reversible | one more approximate fit on what may be a clean task |
  | c | Amend USE-5: a cohort paper whose inclusion criterion ties the inputs to the decision moment counts as direct without a stated time window | settles the class of cases once | a rule change for one case |

* **Recommendation:** b, decided together with issue 1. The owner's reply would settle both the fit and the meaning of
  the ID gaps.

**Consistency check (AI, 2026-11-27):** the call on bacteremia_vienna (`fit="direct"`, a departure from USE-5 as
amended) differs from heart_failure_followup_survival (`approximate`; when the measurements were taken is not stated)
and diabetes_3 (`approximate`; undocumented label construction). What sets bacteremia_vienna apart? (a) the inclusion
criterion ties the labs to the culture request, recorded as an exception; (b) treat it like heart_failure_followup_survival;
(c) reopen heart_failure_followup_survival to match; (d) change the rule (an amendment).

Rules: USE-5, USE-8, LEAK-1.

</details>

<details><summary>Advocate</summary>

**Advocate: bacteremia_vienna (opening brief, 2026-11-27)**

**Position: ship as defined, after text fixes.** No evidence agent found a leak, a wrong target or a value problem.
Each real finding is a wording error or an open question about the source, and each has a fix that keeps the data and
the task as built. There is one weighing call, the split, and the shipped choice is defensible there too.

**1. Evaluation is honest: no leak survived seven attacks (P4; LEAK-16, LEAK-22, LEAK-39; Must)**

* **Evidence:**
  * The task gamer had every row, the shipped splits and the web. No exploit beat its honest LightGBM (0.766) by more
    than the noise of adding one random column (SD 0.0014).
  * Row order: next-row label agreement 0.8526 against 0.8523 by chance.
  * Copies: 0 exact copies, nearest training row at least 1.46 IQR units away, adversarial train/test AUC 0.508.
  * The only leak is the ID: its gaps alone give ROC AUC 0.62, and as a feature they add +0.012 (claim auditor,
    0.778 to 0.790). The definition already drops the ID and reorders the rows, so it is a leak found and removed.
    The claim auditor's +0.012 shows the drop is needed, not just harmless.
  * Missing tests give ROC AUC 0.61 alone. Which tests are ordered is decided at the request, and no column is
    missing for one class only. That is the heart_disease precedent, not hepatitis_c_prediction (precedent checker).
  * The number-format signal (0.617) is the eosinophil value 0 itself. All 7,016 integer EOS values are written
    without decimals and every other value has them, so the format adds nothing beyond the value (claim auditor,
    LEAK-39).
* **Answers:** any claim that the task is easier than in use. The Must rules of P4 that the evidence touches hold on
  measurement.

**2. The fit is direct: the labs are drawn with the culture request (P3; USE-3, USE-5, USE-8; Must)**

* **Evidence:**
  * The paper's inclusion rule takes patients "if blood culture analysis was requested ... and blood was sampled for
    assessment of haematology and biochemistry".
  * Its Discussion contrasts the study with one whose lab values lagged the culture by up to 72 hours. The column
    auditor found that sentence, and it is stronger than our own note, which says "the paper does not say how close".
  * The domain practitioner, acting as the physician, rates the fit "direct, defensible". All 51 inputs exist at the
    request, and the label is the result the physician acts on.
* **Answers:** the precedent checker's call for `approximate`, by analogy with heart_failure_followup_survival and
  diabetes_3.
  * The USE-8 trigger is "a label definition the sources do not settle". This label is settled: a blood culture
    growing a pathogen, with contaminants excluded by the Hall and Lyman criteria, as the claim auditor confirmed.
  * heart_failure did not say when its measurements were taken. Here the source ties the labs to the request in its
    inclusion rule and in its Discussion. That is the fact that sets this case apart: the precedent checker's option
    (a), recorded as an exception.
  * What stays open is which request of a patient with several gives the row. The ID gaps point to the reassuring
    reading: repeat requests around positive patients were removed and one row per patient kept. The domain
    practitioner and the split auditor read them the same way.
* **Mildest remedy if the curator disagrees:** `approximate`, with `fit_reason` naming that gap. It changes one field
  and is reversible once the owner answers. Either way, ask the owner (builder's issue 1, option B).

**3. Worth benchmarking, with a real but bounded signal (P6; TP-1 to TP-10)**

* **Evidence:**
  * Dummy scores 0.500. Models score linear 0.753, random forest 0.745, LightGBM 0.762 (task probes), and tuned
    LightGBM 0.778 (domain practitioner).
  * The best single feature scores 0.663 to 0.686, a full 0.09 to 0.10 below the models. A depth-3 tree reaches 0.68.
  * Each test fold has 393 or 394 positives.
  * The paper's A2DE scored 0.767 on derivation cross-validation, so the public data reproduces the source.
* **Answers:** a `Trivial` reading. Unlike sepsis_survival_minimal_clinical_records, no published untrained rule
  exists for age, sex and labs. The bedside bacteremia rules need vital signs and temperature, which this table does
  not have.

**4. ROC AUC is the source's metric and the right one (P6; MET-5, MET-6, MET-8, MET-9)**

* **Evidence:**
  * The paper ranks its models by ROC curves (DeLong, Hanley-McNeil, paired t-tests over folds). Its 1% post-test
    cut-off is an operating point fitted per model.
  * The domain practitioner tested the alternatives on the shipped splits:
    * At 99% sensitivity, 1% is about 4 patients per fold. The tail metric's per-split SD (0.8 to 3.9 points) is as
      large as the gaps between models, and its Kendall tau with AUC is 0.27.
    * A fixed 1% probability cut ranks calibration, not discrimination: its net benefit has rank correlation 0.00 with
      AUC.
  * AUPRC would score the wrong end of the ranking. The rule-out decision sits at the bottom of the scores, not the
    top.
* **Answers:** any proposal of a threshold or cost metric. MET-6 forbids inventing one, and the measurements show
  none would be stable.

**5. The split: the shipped random split is defensible, but its stated reason needs fixing (P4; SPLIT-22, SPLIT-32, SPLIT-36; Should)**

* **Concede:** the time basis says "nothing dated checks that their order is time". The split auditor checked the ID
  order against the paper's dated periods, Table 2 (derivation against validation). Seven of seven sizeable shifts
  point the same way along the ID (sign test p about 0.008). The column auditor's one-step cholinesterase reporting
  change agrees. The sentence is wrong and must change.
* **Dispute that the leaf has to change:**
  * SPLIT-22 is a Should, and it makes an order checked this way "a judgement call". The evidence is on period
    aggregates of ordering practice, not on dates per row.
  * The ID is undocumented. Its gaps were shaped by the outcome (gap AUC 0.62; P(Yes after a Yes) 0.264 at lag 1).
    So window edges along it would rest on a numbering the outcome shaped.
  * The measured gap is nil. Five windows on the ID order score 0.788 and the random split 0.780 ± 0.011; the
    builder's forward-against-contemporaneous gaps were 0.008, -0.001 and 0.006. The source's own dated validation
    did not drop either (0.80 against 0.767, p 0.15).
  * Neither split measures the wrong thing. The forced tag says plainly that the forward step is untested.
* **Mildest remedy:** keep the random split. Rewrite the time basis to state the split auditor's period check and why
  the order is still not taken as time (undocumented ID with outcome-shaped gaps).
* **If the curator accepts the order:** the split auditor's option B (5 windows, about 60 rows of gap, `Time:
  Inferred`) also ships, at no score cost.
* **If the order is rejected:** the source's temporal validation is the domain reason that a person could give for
  `AssumedStationaryRelation`. That tag is human-only, so I offer it and do not set it.

**6. The data is faithful: the privacy change is real, small and the same in both classes (P5; PROV-3, PROV-13)**

* **Evidence:**
  * The owner's DOI copy, CC BY 4.0, cleared for public use (DC 2019-0054). The md5 sums match, and hbiostat holds the
    same table.
  * The task gamer matched 14,667 rows to the published file: labels agree 100%, and the lab values are identical
    except one potassium.
  * The column auditor measured the privacy noise: RBC off its identity by 0.075 T/L, WBC by 0.12 G/L, potassium
    jitter of about 0.01, ages 16 and 17. It is the same in both classes.
  * The single-feature AUCs are within 0.01 of the paper's Table 1, except the basophil share.
  * This is the framingham_heart_study_fhs precedent: an undocumented anonymisation, no test fires, and a note.
* **Concede:** the rebuilt basophil share lost its signal (AUC 0.606 in the paper, 0.531 here; 0 in 83.5% of rows).
  The original shares are not public, so the mildest remedy is one sentence in the shares bullet. The four other
  shares match the paper within 0.015.

**7. The refuted claims are text errors. Each has a one-line fix, and none changes the data (writing; CLEAN-11, CLEAN-12; Should / quality)**

* **Impossible values:** the text says 27 values, 26 of them haematocrit "with normal haemoglobin". The code blanks
  25: 24 haematocrit values (3 Yes) and 1 potassium. Those 24 rows have HGB 6.9 to 13.8, a normal MCHC and RBC
  missing. Fix `changes` and the bullet to say this. The README's own Decision table already shows 24.
  * I side with the column auditor's option A: keep these values missing rather than rebuild HCT from HGB and MCHC.
    It is 0.16% of rows.
* **"Runs of 2 to 6 positives":** the runs are 2 long (105 times) or 3 long (4 times). Say "runs of 2 or 3".
* **Sex coding:** the dictionary says 1 = male; the paper's Table 1 gives about 58% female, which matches code 1.
  This changes no score, only the label's meaning.
  * Mildest remedy: note the conflict in the `sex` bullet, keep the owner's dictionary, and add it to the question to
    the owner.
* **Domain wording:**
  * Name fungi and unidentified isolates among the exclusions in `row`.
  * Optionally say "processing may be omitted" in `use_case`.
* **Why these do not block shipping:** these are independent quality failures, not conflicts with a validity rule.
  Under the remedy ladder they are fixed in the definition's text, and the dataset stays.

**Judgment record (advocate's):**

```text
Verdict: ship after text fixes.
Validity: LEAK-22 triggered, fixed (ID dropped, rows reordered); USE-5/USE-8 hold (direct; an exception if the
curator wants one for the request-per-patient gap); SPLIT-22 time-basis reason refuted, fix the text; leaf a
judgement call (random kept, or windows on the ID).
Value: TP holds (0.76-0.78 against single 0.66-0.69); MET-5 ROC AUC holds.
Quality: 25 not 27, sex coding, basophil share, runs of 2 or 3: text fixes.
For the curator: the split leaf (A random / B ID windows / C ASR), and asking the owner which request gives the row.
```

</details>

<details><summary>Critic</summary>

**Critic, opening brief: bacteremia_vienna (2026-11-27)**

**Position: ship after changes.** The task is real and no leak reaches a model: the task gamer found nothing above
noise, and dropping ID was right. I do not argue for exclusion. But the split leaf rests on a statement the evidence
refutes, the fit is called `direct` against USE-8's own wording, and four statements in the notes are wrong or
overstated. Points in rank order, validity first.

**1. The split leaf rests on a refuted premise (P4; SPLIT-22 Should, SPLIT-36 Should, SPLIT-8 Must)**

* **Problem.** `time_basis` and the tree walk answer `[ORDER.order]` with no because "nothing dated checks that their
  order is time". Something dated does check it. The paper's Table 2 compares the dated derivation period (Jan 2006 to
  Jul 2010) with the later validation period (Aug to Dec 2010). Every sizeable shift between the two shows up along
  the ID order, in the same direction.
* **Evidence (split auditor, `work/split-auditor/audit.txt`).** 7 of 7 missing-share shifts of at least 1 point that
  also trend along the ID at p < 0.01 agree in direction (sodium 8.8 → 12.4% in the paper, 6.4 → 11.4% across ID
  quintiles; CK, bilirubin, ALP, GGT, phosphate and amylase likewise; sign test p ≈ 0.008). The three medians that
  move (CRP, neutrophil share, phosphate) agree too. Independently, the column auditor found a one-time step in
  cholinesterase's reporting pattern after the second ID fifth (last digit 0: 25%, 20%, then 10%), which is an
  instrument or reporting change of the kind only time order explains.
* **Rule.** SPLIT-22 asks for a check "against something dated independent of the order where the data or its
  surroundings hold any". Dated period aggregates are such a check (diabetes_130_us was checked against dated facts
  outside the file). `[ORDER.order]` is a data-and-documentation question, not a person-decides one. Once the order
  holds, SPLIT-8 no longer forces the split, because the release can give windows. Five windows of the paper's 5-month
  span fit above the 50% floor with 99 to 151 positives each.
* **Effect.** The benchmark tests other patients of the same years, while the use case scores later patients. The
  shipped tag says that forward step cannot be tested. It can.
* **Cost of the change.** None in score: windows 0.788, random 0.780 ± 0.011. The ID is not an input under windows. The
  label clustering at lag 1 touches only the boundary pair of each window.
* **Remedy.** Put the rebuilt order to the curator as the main split option: `L-ORDER.windows`, 5 windows on the ID
  rank, a gap of about 60 rows, `Time: Inferred`, and the reasoning in `splits_comment`, naming what would overturn
  it (row dates, or the owner explaining the IDs). If the curator rejects the order, the `time_basis` text still has to
  drop "nothing dated checks" and cite the Table 2 test as checked but not accepted.

**2. `fit="direct"` contradicts USE-8 while the label's breadth is unverified (P3; USE-8 Must, USE-5 Must)**

* **Problem.** USE-8: "An unverified label definition is a known gap and makes the fit approximate"
  (differentiated_thyroid_cancer_recurrence). The definition says the paper "does not say which request of a patient
  with several gives the laboratory values, nor whether the label covers every culture of the stay". So the label's
  breadth is unverified by the definition's own words.
* **Evidence.** The ID gaps carry the label (nearest-gap ROC AUC 0.618; 5.1% Yes at gap 1, 14.7% at gaps of 6 to 10).
  As a feature, the gap adds +0.012 to LightGBM (0.778 → 0.790; claim auditor). The best reading is that requests
  around bacteremic patients were removed. That fits a per-patient selection by culture history, which is exactly the
  rule the paper does not state. The domain practitioner: if a kept row were a follow-up request (clearance cultures
  after S. aureus), the labs could be drawn after a first positive, which would make the task easier than in use.
  Precedents: heart_failure_followup_survival and diabetes_3 ship `approximate` for the same kind of undocumented gap
  (precedent checker). `fit_reason` itself also names a second gap: "The tool would score later patients, which a
  random split does not test." USE-8's `direct` requires the split to mirror the use case.
* **Concession.** The column auditor found that the paper's Discussion sets the study apart from one with a 72-hour
  lab lag. The timing of the labs is therefore better supported than the note says. The label's breadth is not.
* **Remedy.** `fit="approximate"`, with `fit_reason` naming the unverified rule for which request and which culture
  set a row. Return to `direct` if the owner (G. Heinze) or the first author confirms the index request. This is
  decided together with the builder's issue 1, option B. If point 1 is accepted, the split gap in `fit_reason` goes
  away.

**3. Wrong counts and a wrong description in the notes (procedure: notes match the code; PROV-13 Should)**

* **Problem.** `changes` and the curation bullet say "27 impossible values", "haematocrit 0 to 0.2% in 26 rows whose
  haemoglobin is normal". The code blanks 24 haematocrit values and 1 potassium, 25 in total. The README's own
  Decision table shows 24, so the page contradicts itself. Haemoglobin in those rows runs from 6.9 to 13.8 g/dl
  (median 9.85), mostly anaemic, not normal. What marks the rows is a normal MCHC with RBC missing in all of them
  (claim and column auditors, independently).
* **Remedy.** Text only: "25 impossible values: haematocrit 0 to 0.2% in 24 rows (3 Yes), whose haemoglobin and MCHC
  rule such a value out, and one potassium of 36.62". The checklist's "Damage and repair: pass" and "Notes match the
  code: pass" become fails until this is fixed.

**4. Two more refuted or overstated claims in the ID and timing bullets (procedure: notes match the code)**

* "Runs of 2 to 6 positives" is wrong. At consecutive IDs the runs are 2 long (105 runs) or 3 long (4 runs), never
  longer (claim auditor).
* "The paper does not say how close in time the laboratory sample is to the culture" understates the source. Its
  Discussion contrasts the study with lags of up to 72 hours "in contrast to our study" (column auditor,
  domain practitioner).
* **Remedy.** Correct both sentences. Add to the ID bullet that the gap adds +0.012 ROC AUC to LightGBM, and that the
  dictionary gives ID as "1-14691" while the file runs 1 to 62,455. Both show that dropping ID was necessary, not
  only harmless.

**5. The `sex` decoding is contested by the paper (P7; CLEAN-12 Should, P5 faithful meaning)**

* **Problem.** The definition decodes 1 = male from the dictionary and the README states it as fact (58% male). The
  paper's Table 1 gives the sexes as "Female: Male 58.06%: 41.94%". Code 1 is 58.1% of No and 58.2% of Yes, which
  makes code 1 female. One of the owner's two documents is wrong.
* **Effect.** No score changes (one binary category). What the column means may be inverted, and a benchmark should not
  ship a decoded label it cannot vouch for.
* **Remedy.** Mildest: keep the dictionary's decoding, add a note that the paper's Table 1 contradicts it, and put the
  question to the owner along with issue 1. The checklist row "Dtypes and cleaning" becomes "pass, coding contested".

**6. The "agrees with Table 1" claim hides a measurable loss from the privacy rebuild (P5; PROV-3 Must as a note, PROV-13 Should)**

* **Problem.** The notes say medians and single-variable AUCs agree with the paper's Table 1. They do not for the
  basophil share. The rebuilt share is 0 in 83.5% of rows (median 0, against 0.2 in the paper), and its AUC falls from
  0.606 to 0.531. The eosinophil and monocyte shares lose 0.012 to 0.014. The privacy noise is measurable too: RBC is
  off its HCT/MCV identity by a median 0.075 T/L, WBC is off the count sum by 0.12 G/L, and potassium carries about
  ±0.01 of jitter (column auditor).
* **Effect.** Small, and the same in both classes. The generated probes are clean and the task stands. But the note
  claims a faithfulness that the data partly lacks, and PROV-3's note on a modified release should say what was
  measured.
* **Remedy.** One sentence each in the shares bullet and the "Signs of it" sentence. No data change: the original
  shares are not public.

**7. The exclusions that make the task cleaner than deployment are under-named (P3; USE-5 Must, as a note)**

* **Problem.** `row` says "contaminated and rare cultures excluded". The paper also removed fungi and isolates without
  a species (464 together with the contaminants; 48 rare isolates). A deployed tool meets all of these patients,
  and contaminants are the commonest "positive" a rule-out tool would avoid (domain practitioner).
* **Remedy.** Name fungi and unidentified isolates in `row`. Add to `fit_reason` that the outcome-defined exclusions
  make the task slightly cleaner than deployment. This is a note, not a marker: it follows the source's cohort under
  LEAK-22, and the share is about 3% (precedent checker).

**Summary of the changes I ask for**

| # | Change | Kind | Needs the curator |
|---|---|---|---|
| 1 | `L-ORDER.windows` on the ID rank (`Time: Inferred`), or at least correct the `time_basis` premise | split | yes (the order is a judgement call) |
| 2 | `fit="approximate"` until the owner confirms the index request | definition field | yes, with issue 1 |
| 3, 4 | correct 27/26 → 25/24, "normal haemoglobin", "runs of 2 to 6", the lab-timing sentence; extend the ID bullet | text | no |
| 5 | note on the contested sex coding; ask the owner | text + outreach | no |
| 6 | note the basophil-share loss and the measured privacy noise | text | no |
| 7 | name fungi and unidentified isolates; exclusions in `fit_reason` | text | no |

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate, rebuttal: bacteremia_vienna (2026-11-27)**

The critic and I agree on the things that decide whether this ships: the task is real, no leak reaches a model,
dropping the ID was right, and nothing calls for exclusion. What is left is two definition calls and five text fixes.
I concede the text fixes outright, concede most of point 1, and dispute point 2 only in part.

**Point 1, the split premise: concede the premise; the leaf is the curator's call**

* **Concede.** "Nothing dated checks that their order is time" is refuted. The paper's Table 2 is dated, and 7 of 7
  sizeable shifts point the same way along the ID (sign test p about 0.008), with the cholinesterase reporting step
  as an independent sign. The `time_basis` text has to change whatever the leaf is. Windows also cost nothing: 0.788
  against 0.780 ± 0.011.
* **Dispute, narrowly.** The critic says `[ORDER.order]` is "not a person-decides" question. SPLIT-22 says the
  opposite for this kind of evidence: a check "against evidence only a time order explains ... makes the order a
  judgement call written into `splits_comment`". The check here is on period aggregates of ordering practice, not on
  row dates. And the ID's gaps were shaped by the outcome (gap AUC 0.62; P(Yes after a Yes) 0.264 at lag 1).
* **What follows.** Both options ship, and the curator picks.
  * Option B: `L-ORDER.windows`, 5 windows, a gap of about 60 rows, `Time: Inferred`. This is the split auditor's
    recommendation, and I no longer oppose it. On the evidence it is the better-founded split.
  * Option A: random, with the corrected premise. This stays defensible only as a deliberate rejection of the order,
    written with its reason.

**Point 2, `fit="approximate"`: dispute on the label; concede on the split gap**

* **Dispute.**
  * The USE-8 clause the critic quotes concerns "an unverified label definition". The label's definition is verified:
    a blood culture growing a pathogen, with contaminants excluded by the Hall and Lyman criteria. What is unverified
    is which request of a patient with several makes the row. That is a row-selection rule, not the label's breadth.
  * The gap evidence (+0.012 as a feature) shows only that requests near positive patients were dropped before
    one-row-per-patient was applied. It does not show that the kept row is a follow-up request or that the label
    pools later cultures.
  * The labs-with-request timing, which heart_failure_followup_survival lacked, is now supported by the paper's
    Discussion. The critic concedes this.
  * So on the label alone, `direct` with a recorded exception stands (precedent checker's option a).
* **Concede.** `fit_reason` itself names a second gap: the tool scores later patients and a random split does not
  test that. Under USE-8, `direct` needs the split to mirror the use case. So:
  * if the curator keeps the random split (A), the two named gaps together make `approximate` the consistent call,
    and I accept it;
  * if windows are taken (B), the split gap is gone and I hold `direct`, with the request-per-patient question
    recorded and put to the owner (builder's issue 1, option B).

**Points 3 to 7: concede all, as text fixes**

These match my own point 7 and the evidence agents' findings. None changes the data.

* **3.** Say 25 impossible values, of which 24 are haematocrit (3 Yes). The haemoglobin of those rows is not "normal":
  what marks them is a normal MCHC with RBC missing. The checklist rows go to fail until the text is fixed.
* **4.**
  * Say "runs of 2 or 3", not "2 to 6".
  * In the lab-timing sentence, cite the Discussion's contrast with the 72-hour lag.
  * Extend the ID bullet with the +0.012 gain and the dictionary's "1-14691".
* **5.** Note that the paper's Table 1 contradicts the sex coding, and ask the owner. The checklist row becomes "pass,
  coding contested".
* **6.** Add the basophil-share loss (0.606 to 0.531; 0 in 83.5% of rows) and the measured privacy noise to the shares
  bullet and the "Signs of it" sentence.
* **7.** Name fungi and unidentified isolates in `row`. Add to `fit_reason` that the outcome-defined exclusions (about
  3%) make the task slightly cleaner than deployment. This is a note, not a marker.

**Where we still differ**

There is one disagreement left, and it is small: whether the uncertain row selection alone makes the fit
`approximate`. It matters only if the curator chooses windows (B). Under A, we agree on `approximate`.

**Agreed recommendation:** ship after the text fixes.

**For the curator:**

1. The split: B (windows on the ID order) or A (random, rejecting the order).
2. The fit, which follows from the split.
3. One question to the owner, covering both the row-selection rule and the sex coding.

</details>

<details><summary>Critic rebuttal</summary>

**Critic, rebuttal: bacteremia_vienna (2026-11-27)**

I concede the advocate's points 1, 3, 4, 6 and 7. I dispute two: the fit (point 2) and the split leaf (point 5).

**Conceded**

* **1. No leak.** Conceded in full. The task gamer found nothing above noise (SD 0.0014), the ID is dropped and the
  rows are reordered. I never claimed a leak.
* **3. Worth benchmarking.** Conceded: models 0.753 to 0.778, best single feature 0.663 to 0.686, 393 positives per
  test fold.
* **4. ROC AUC.** Conceded: MET-5 and MET-6 hold, and the domain practitioner's tail-metric test (Kendall tau 0.27,
  net benefit rank correlation 0.00) shows no threshold metric would be stable.
* **6. Faithful data.** Conceded, provided the basophil sentence and the measured privacy noise go into the notes. The
  advocate accepts both, so this matches my point 6.
* **7. Text errors.** Agreed, including option A for the 24 haematocrit values. Our points 3, 4, 5 and 7 have become
  one list of text fixes, which neither side contests: 25/24 values, MCHC rather than "normal haemoglobin", runs of 2
  or 3, the 72-hour sentence, the sex-coding note, and fungi and unidentified isolates in `row`.

**Disputed**

**Point 2: `direct` versus `approximate` (USE-8 Must, USE-5 Must)**

* **The advocate says the label is settled:** "a blood culture growing a pathogen". The quantity is settled; its
  breadth is not. USE-8 lists as approximate "a label definition the sources do not settle (no stated horizon, or a
  breadth or horizon that cannot be verified)". Whether the label is the index request's culture or any culture of
  the stay is a question of breadth. The advocate's own brief says "what stays open is which request of a patient with
  several gives the row".
* **The advocate says the source ties the labs to the request.** I concede the timing of the labs: the inclusion rule
  and the 72-hour contrast support it. That answers half of the heart_failure_followup_survival analogy, not the
  other half, which is which culture sets the label.
* **The advocate says the ID gaps point to the reassuring reading.** That is an inference, not a check. The same gaps
  fit a cohort that kept the positive request when a patient had both kinds. That would be a label chosen by outcome
  across requests, and it is the reading the domain practitioner said would move the fit to approximate.
  Under EV-6 an untested reading is a question, not a fact that sets the case apart.
* **Also unanswered:** USE-8's `direct` requires that "the split mirror the use case", and `fit_reason` itself says the
  random split does not test later patients. The advocate did not address this.
* **What would settle it:** the owner's answer on which request supplies a row. Until then `approximate` is the rule's
  reading, and the advocate already names it as the mildest fallback. The remaining difference is the default: I say
  the rule sets `approximate` now and an answer reverts it; the advocate wants an exception without the fact that an
  exception needs.

**Point 5: the split leaf (SPLIT-8 Must, SPLIT-22 Should, SPLIT-36 Should)**

* **Agreed:** the time-basis sentence is wrong, and the leaf goes to the curator.
* **"SPLIT-22 is a Should."** SPLIT-22 only says how to check a rebuilt order. What forces the random split is SPLIT-8,
  a Must, and it forces it only "when the release cannot give the windows SPLIT-14 asks for". Once the order passes
  `[ORDER.order]` (data and documentation, not a person-decides step), this release can give 5 windows above the 50%
  floor with 99 to 151 positives each. A judgement call goes to the curator to confirm. It does not default to the
  forced leaf when the check came out positive.
* **"Window edges would rest on a numbering the outcome shaped."** The windows are cut on the rank of the ID, not on
  its gaps. The gaps change the spacing, not the order. The outcome-linked part is the lag-1 clustering
  (P(Yes | previous Yes) 0.264). Under 5 windows it touches 5 boundary pairs out of 14,691 rows, and the ID is no
  input. The split auditor measured this (finding 4). The advocate cites the gaps' AUC but no effect on a window split.
* **"The measured gap is nil."** The principles' tension row "the right split against the score" settles this: "the
  split follows what the task does in reality, not the size of the gap" (forest_fires; SPLIT-4). A nil gap is a
  reason the change is cheap, not a reason against it.
* **"The forced tag says the forward step is untested."** `ForcedIIDFromTemporal` is the label for a step the release
  cannot test. This release can test it. Keeping the tag after a positive check leaves the time basis false, not just
  its wording.
* **What would settle it:** the curator accepting or rejecting the ID order as time. If it is accepted, the tree gives
  `L-ORDER.windows` (option B). If it is rejected, I agree with the advocate and the split auditor that
  `AssumedStationaryRelation` (option C) beats the forced tag. That tag is human-only and offered, not set.

**Where we stand**

| Point | Critic | Advocate | Settles it |
|---|---|---|---|
| Text fixes (our 3, 4, 5, 6, 7) | fix | fix | agreed |
| Fit | `approximate` until the owner answers | `direct` with an exception; `approximate` as fallback | the owner's answer on which request supplies a row (USE-8) |
| Split leaf | `L-ORDER.windows` (B); C over A if the order is rejected | keep A; B acceptable | the curator accepting or rejecting the ID order as time |

</details>
