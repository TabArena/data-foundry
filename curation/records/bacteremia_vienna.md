---
unique_name: bacteremia_vienna
name: 'Bacteremia: blood-culture cohort of Vienna General Hospital'
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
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

**Assessment (AI, 2026-12-12):** second review round corrections to earlier lines: the newest fortieth of the ID order has 13.9% Yes at z +4.1 (not +3.4); it is an unexplained shift at the end of the order that the features do not carry, not a drift, and it changes the newest window's ROC AUC by 0.006; the rate is steady by fifths (p 0.17) but moves by tenths (p 0.004). The lab values settle the sex coding as the dictionary gives it (code 1 = male), so it is no longer an open owner question.

CC (2026-12-12, Andrej): the declared metric (`roc_auc`, the paper's ROC-AUC) is checked.

CC (2026-12-12, Andrej): the declared split (temporal on the ID's rank, five expanding windows of 1,457 patients over the newest half with a 60-row gap, each trained on every earlier patient, 50.0% to 89.7% of the rows) is checked.

CC (2026-12-12, Andrej): verdict ship; every review issue and the horizon are resolved, the definition stays as built (bacteremia No / Yes from the blood culture scored by ROC AUC, 14,691 patients, 51 features, five windows on the ID rank).

**Assessment (AI, 2026-12-12):** metric, split and verdict signed off; nothing open. `fit_reason` shortened to 69 words for the summary-length check (same content). `dataset check`: 0 errors, 0 warnings (`task_label_time_gap` and `splits_dimensions_off_protocol` accepted as before), 14,691 rows, 51 features, 5 windows of 1,457 test rows; no probe re-run (no row or feature changed).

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
Second round (2026-12-12): no issue reopened, text fixes only; the declared metric (ROC AUC) and split (five
windows of 1,457 patients on the ID rank, gap 60) are signed off; verdict ship. Nothing is open.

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

**Review panel:** ship after text fixes (second-round mediator, 2026-12-12). Second round: no issue reopened;
issues 1, 2, 3, 4 and H stand (on the shipped windows, training on all earlier rows scores ROC AUC 0.788 and random
training of the same size 0.787; a gap of 60 or 0 rows changes a window by at most 0.004); the labs settle the sex
coding as the dictionary has it (code 1 male); the newest 367 rows (a fortieth of the ID rank) have 13.9% Yes (z
+4.1), an unexplained shift that the features do not carry, not drift; no exploit beats the noise floor; the rest are
text fixes. First round: ship after changes (mediator). Claim audit: 36 claims; the task's claims hold; refuted and
fixed:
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

<details><summary>Second round 2026-12-12: Mediator</summary>

**Mediator: bacteremia_vienna (second round, 2026-12-12)**

**Recommendation: ship after text fixes. Zero issues for the curator.**

**Facts first: "prevalence flat over deciles" against "overdispersed fortieths"**

There is no conflict of data, only of reading.

| Cut | Rates | Test | Source |
|---|---|---|---|
| Fifths | 7.3% to 8.8% | chi2 p 0.17 | record 11-30, claim auditor (holds) |
| Tenths (1,469 rows) | 6.7% to 10.3% | chi2 p 0.004 | record 11-30 (review, issue 1 evidence) |
| Task gamer's deciles | 6.7% to 10.3% | none; read as "flat" | task gamer |
| Fortieths (367 rows) | newest 13.9% (z +4.1), 40th no. 7 13.1% | chi2 81.8 on 39 df, p 0.0001 | split auditor, DA |

* The task gamer's decile range is the record's tenths range to the decimal; the same numbers test non-uniform
  (p 0.004). "Flat" was an eyeball reading with no test. The binomial SD of a tenth at 8% is 0.71 points, so 10.3% is
  +3.2 SD.
* The finer the cut, the stronger the excess: fifths average it away, tenths show it, fortieths locate it. The newest
  tenth (10.3%) is the newest window (150 Yes of 1,457) and owes most of its excess to its last fortieth.
* Lag-1 adjacency of positives (P(both Yes)/p^2 3.29 at lag 1, below 1 at lags 2-3) inflates block variance by only
  about a quarter; the 50-row block shuffle that keeps it still gives P(max fortieth) 0.003 (DA). So the
  overdispersion is real at the scale of weeks, not an artefact of neighbour runs.
* Consequence for the gamer's conclusion "nothing in the data shows id_rank is chronological": a flat (or non-flat)
  label rate tests neither way; the order's evidence is in the features (Table 2 7/7, cholinesterase and lipase
  one-place steps, missing-pattern decay with lag, blind reviewer early-vs-late AUC 0.72 from assay columns). The
  gamer's practical point holds: forward equals random on every shipped window (+0.0015 mean, split auditor).

**Rulings on the past decisions**

| Decision | Ruling | One line |
|---|---|---|
| #1 B: five windows on the ID rank | **stands** | Tried: forward vs random training of the same size on the shipped windows (0.788 vs 0.787), random 5-fold 0.788, tree walk lands on `L-ORDER.windows`; every agent including the DA says stands. |
| #4 B: ID order taken as time | **stands** | Tried: rank as ward/batch blocks (no neighbour feature similarity, DA), new one-place steps (cholinesterase decimals at rank ~5,150, lipase at ~5,900-6,600), blind early-vs-late 0.72; the end jump does not argue against it (below). |
| #2 B: fit approximate | **stands** | Tried: the paper's Methods (silent on the index request), DA's runs of consecutive IDs ending in positives; the round-1 dissenter (domain practitioner) now agrees. `fit_reason` lacks the time axis: text fix. |
| #3 A: owner question not sent | **stands** | Tried: what each answer could move. See below; not an issue under the bar. |
| H A: 5 x 1,457, gap 60, newest half | **stands** | Tried: gap 60 vs 0 on every window (within 0.004, mean 0.788 vs 0.787); floor exactly 50.0%; five contiguous windows are the only choice; ed_uti's no-gap differs on delay (1-5 days vs 24-48 h). |
| Choices no issue argued (all rows kept incl. minors and the newest 367; ID dropped, rank no input; 51 features; ROC AUC; impossible-value thresholds; missing kept) | **stand** | Column auditor, task gamer, domain practitioner (paper's 1% cut-off reproduced: 10.6-18.3% flagged, 0-3 missed per window; threshold metric decided by 2-3 positives, MET-10). |

**Issue 3 (owner question): not an issue**

* The earlier curator weighed exactly this (A against the recommendation B, 2026-11-30) on three facts: row rule, ID
  assignment, sex coding. Since then the case for sending got weaker, not stronger: the sex coding is settled by the
  data (code 1 has the male values on creatinine, uric acid, haemoglobin, CK, GGT; three agents independently), and
  the fresh panel shows the ID-assignment answer cannot move a score (forward = random, +0.0015).
* The only new fact, the end jump, moves the newest window's ROC AUC by 0.006 (0.784 vs 0.778) and no decision field
  (both sides keep the rows, no re-split). A reply on the row rule could move `fit` back to `direct`, but that was
  already on the table when A was chosen.
* So the reopen rests on the same decision-bearing facts with a smaller question set: a decision that stands, not a
  weighing the evidence now tips. The advocate calls A "not wrong"; the critic's own remedy ships meanwhile either way.
  Raising it again would be a repeated flag without new decision-bearing evidence.
* What does change is text: the definition and the record list the sex coding as open. Drop it there (text fix 1).
  If Andrej ever sends the message, the draft in issue 3 should drop question (3) and add the end jump; that is a note
  for the draft, not a decision.

**Where the end jump goes (SPLIT-22)**

* SPLIT-22 is a **Should**. Its statement requirement is "a judgement call written into `splits_comment` with what
  would overturn it"; the definition has both. It does not demand an "against it" list; the definition volunteers one.
* The end jump is not evidence against the order being time. A six-week block of raised label rate that the features
  (expected 26.7 Yes, observed 51) and the ID gaps (gap-adjusted log-odds +0.62) do not carry is what a real period
  event or a selection at the derivation cut would give; a numbering unrelated to time would scatter it. The same
  excursion occurs mid-order (fortieth 7, 13.1%), so it is not specific to the end. The next dated period's 8.2%
  says it did not persist, not that the order is wrong.
* Ruling: the jump goes into the time-order bullet as an **open fact about the source** (cause unknown; the owner's
  account could explain it), not into "Against it". What is wrong and must change is the user-facing claim that "the
  bacteremia rate does not" drift (text fix 3). Text fix, not an issue.

**Overlooked problems and new findings**

| Finding | Source | Call |
|---|---|---|
| Newest fortieth 13.9% read as "drift" (record 12-01); z +4.1 not +3.4 | DA 1, split auditor 1, claim auditor 2 | change now without a decision (text fixes 3, 4, 6) |
| Drop the newest 367 rows (DA option B) | DA | not an issue: no mechanism shown, ROC AUC 0.784 vs 0.778, both sides keep them (minimal preprocessing) |
| Sex coding 1 = male confirmed | claim, column, precedent | change now (text fix 1) |
| `fit_reason` omits the inferred time axis | precedent checker C | change now (text fix 2) |
| Gap 60 vs ed_uti no gap | precedent checker A | not an issue: delay differs, measured null; write it down (text fix 7) |
| Rank keeps lag-1 label adjacency (0.264 vs 0.064) | DA 2 | change now, optional note (text fix 9); rank is no input |
| Rebuilt shares distorted at low counts (473 rows; 46 lymphocyte shares of 100) | column auditor 2 | change now, optional note (text fix 9); data as published |
| Lipase step at rank ~5,900-6,600 | column auditor 3 | change now, one clause (text fix 4) |
| Potassium 11.3-14.6 kept (3 rows) | column auditor 4 | not an issue (CLEAN-11 either way, no score effect) |
| Rare-species exclusion, Selection Bias marker | precedent checker D, domain practitioner 5 | not an issue (label-quality exclusion, ed_uti precedent, fit already approximate) |
| Windows "cost at most about 0.01" measured on tenths/fifths, not shipped windows | DA, split auditor | change now (text fix 8): shipped windows +0.0015 |

**Task gamer's exploits**

| Probe | Mean gain | Rule | Definition note | New / known |
|---|---|---|---|---|
| `id_rank` as a feature | +0.002 (null, floor ~0.004) | SPLIT time key as input; LEAK (ID gaps) | "Potential leak, removed: we drop ID"; rank is `time_of="label"`, no input | known; the removed ID-gap leak (0.778 to 0.790) is not reachable through the rank |
| 5-NN training labels (repeat patients) | -0.001 | LEAK-42 | one row per patient, leak probe 0.0 copies | known, null |
| Missing indicators + count | 0.000 | legitimate (order set) | missing kept as missing | legitimate, null |
| Reported minus recomputed leukocyte shares | +0.001 | CLEAN-1 | shares rebuilt by the owner, kept | legitimate, null |

No exploit beats the noise floor; no new `Potential leak, kept on purpose:` note and no accepted warning changes size.

**Issues for the writer**

None. (Issue 3 considered above and ruled not an issue; if the curator raises it himself, the options are A not sent
(implemented) and B send two short questions plus the end jump, ship meanwhile; recommendation A, since no answer moves
a score.)

**Text fixes**

1. `SEX` docstring and the sex curation bullet: the labs confirm the dictionary (code 1: creatinine 1.08 vs 0.88
   mg/dl, uric acid 5.4 vs 4.5); the paper's "58.06% female" is the mislabelled side; drop "Contested". Remove sex
   from the open owner facts in the definition and close the record's open sex item.
2. `fit_reason`: add that the windows follow the ID order, taken as the order of requests, not dated.
3. Decision "ID order taken as time": replace "while the bacteremia rate does not" with the rate steady by fifths
   (p 0.17) but moving by tenths (6.7% to 10.3%, p 0.004).
4. Time-order bullet: cholinesterase "last digit 0" becomes "fewer decimals after the second fifth (mean 1.72, 1.78,
   then 1.89)"; add the lipase step (median 26-28 to 19-22 U/L at rank ~5,900-6,600) and missing-pattern decay with
   lag; add, as an open fact about the source, the overdispersed label rate (fortieths chi2 81.8 on 39 df) and the
   newest fortieth (51/367, 13.9%, z +4.1, not carried by the features or the ID gaps, not a file-end cut, not
   continued by the validation period's 8.2%; cause unknown).
5. Same bullet: fifths p 0.17 stays, tenths p 0.004 added (part of 3/4).
6. Record: a new Assessment line correcting 12-01's "a rise, so drift rather than censoring" (an unexplained prior
   shift) and z +3.4 to +4.1; leave the old line as history.
7. `splits_comment`: gap 60 measured (forward with and without within 0.004 per window, mean 0.788 vs 0.787) and why
   it differs from ed_uti (culture final in 1-5 days vs 24-48 h; a rank without calendar); one sentence on the newest
   window's 150 Yes (10.3%), mostly from its last fortieth.
8. Stationary-relation bullet: add the shipped-window measurement (forward 0.788 vs random training of the same size
   0.787, +0.0015), replacing "cost at most about 0.01 ... not on the shipped windows".
9. Optional: "a rank keeps the order and loses the gaps" adds "and keeps neighbours; neighbouring positives cluster
   (P(Yes | previous Yes) 0.264 vs 0.064); the rank is no input"; shares bullet adds the low-count distortion
   (473 rows with counts summing under 2 G/L, 46 lymphocyte shares of exactly 100).

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Devil's advocate: bacteremia_vienna (second round, 2026-12-12)**

Data: the raw `Bacteremia_public_S2.csv` (md5 as in the definition), sorted by ID, with the definition's two impossible-value fixes. LightGBM: 300 trees, lr 0.03, 15 leaves, 3 seeds.

**Verdict:** the dataset ships. No decision falls. One overlooked problem confirmed: the record reads the newest
fortieth's high Yes rate as drift, and that reading does not hold. It changes no score much, so the fix is a
corrected note, not a change to the task. Issue 3 (the owner question not sent) is weakened by it.

**Part 1: overlooked problems**

**1. The newest fortieth of the ID rank: a jump in the Yes rate that the features do not explain (not drift)**

* **What the record says** (Assessment 2026-12-01): "the newest fortieth of the rank has 13.9% Yes (z +3.4), a
  rise, so drift rather than censoring". The leak probe's reading gives the rule: "a rise, or a shift the history
  also shows, is drift".
* **Tests (ID order and windows):**

| Test | Result |
|---|---|
| Yes rate, ranks 14,325-14,691 (367 rows) vs the other 39 fortieths | 13.9% vs 4.4% to 13.1% (mean 8.0%) |
| Chance of any fortieth this high, label shuffle / 50-row block shuffle | p 0.002 / 0.003 |
| Explained by the ID gaps (gap goes with the label)? | No: higher inside every gap stratum (gap 1: 8.6% vs 5.0%; gap 2: 19.1% vs 7.9%; gap 3: 19.6% vs 10.5%; gap 4+: 17.6% vs 13.4%) |
| Explained by the features? LightGBM trained on ranks 1-13,174 | observed 51 Yes, expected 26.7 (Poisson p < 1e-4); mean prediction 0.073 there and 0.074 in the rest of the window |
| Do the extra positives look different? | Yes rows of the newest fortieth vs other Yes rows: adversarial AUC 0.597; all rows of the newest fortieth vs ranks 1-12,867: 0.607 (shuffled 0.532) |
| Does the paper's later period continue it? | No: validation set (Aug-Dec 2010) 8.2% Yes (paper, Results) |
| Seasonal? (rank mapped to a uniform calendar, Jan 2006-Jul 2010) | no month effect (chi2 p 0.40); assumed Jun-Jul 2006-2009: 9.2%, 6.5%, 8.1%, 7.5%; 2010: 11.6% |
| Within the fortieth | the last 50 rows 6.0%; the excess sits in ranks about 14,325-14,640 |

* **Reading:** a prior jump at the very end of the order, about twice the base rate, that the features, the gaps and
  the season do not explain and that the dated period right after does not continue. "Drift" (a change in the
  patients the tool will meet) does not fit; an artefact of how the derivation set was cut at 1 August 2010 (which
  row of a patient with several requests is kept, how a stay crossing the cut is assigned) or of how the end of the
  ID numbering was made fits, but cannot be tested without the owner. It is not right-censoring (that lowers a rate).
* **Effect on the task:** small for the declared metric. The newest window (ranks 13,235-14,691, 10.3% Yes) scores
  0.784 with the fortieth and 0.778 without; ranking inside the fortieth is normal (AUC 0.802). The newest window's
  prevalence and any calibration or threshold read on it carry the jump (the record states the window's 150 Yes
  without this context).
* **Options:**
  * A. Keep the rows, correct the record's reading (not drift: an unexplained label-rate jump at the end of the order,
    not continued by the paper's validation period, 8.2%) and add it to the open owner facts. Pro: no rows lost, the
    score barely moves; con: the newest window carries a prior shift of unknown cause.
  * B. Drop the newest 367 rows (or end the windows before rank 14,325). Pro: removes a selection effect if it is
    one; con: the mechanism is unproven, costs 367 rows and the newest data, changes a signed-off horizon.
  * C. Keep and send the owner question (issue 3) with this fact added.
* **Recommendation:** A, and C if the curator is willing to write once to the owner.
* **Reflection:** evidence misread through a rule that misled. The probe's reading treats any rise as drift; the
  record took it over without testing it against the features or the next dated period. The reading should say: "a
  rise the features do not explain and the next period does not continue is a selection question for the source,
  not drift; test it with a model trained on the earlier rows (observed against expected positives)".

**2. The rank still carries the label at lag 1 (minor, tested; no leak in the shipped task)**

* The definition says "a rank keeps the order and loses the gaps". The gaps go, but the adjacency stays: along the
  rank, P(Yes | previous Yes) 0.264 against 0.064 (phi 0.20 at lag 1, slightly negative at lags 2-5, about 0 from
  lag 20). Rank neighbours share nothing else (missing-pattern Hamming 0.148 lag 1 vs 0.151 random; Spearman of
  age, CRP, WBC, neutrophil share, creatinine at lag 1 all <= 0.05; same sex 0.507 vs 0.518): not ward or batch
  blocks, so no hidden group. Positives also sit at the end of runs of consecutive IDs (run of 3: 1.8%, 3.3%, 5.8%
  by position), which fits IDs numbering requests or culture sets before exclusions.
* Shipped effect: `id_rank` is `time_of="label"`, out of the features; the 60-row gap covers lag 1, so no training
  label sits next to a test row. A participant who read `id_rank` at test time and smoothed predictions with the rank
  neighbours gains +0.000 to +0.007 per window, with the weight tuned on the test labels (an upper bound).
* Recommendation: no change to the task; a half-sentence in the notes ("the rank keeps which rows are neighbours,
  and neighbouring positives cluster; it is no model input"). Reflection: a question nobody asked of the shipped
  time key; the first round measured the adjacency on the ID only.

**Looked at, sound**

* ID order as blocks of wards rather than time: no feature similarity between rank neighbours (above), so no.
* Missingness drift along the rank: smooth (missing share 0.117 -> 0.082 over the fortieths), consistent with the
  Table 2 check.
* Shipped windows reproduce: 0.784, 0.769, 0.818, 0.795, 0.792 newest to oldest (mean 0.792) against the recorded
  0.782, 0.765, 0.814, 0.787, 0.792 (mean 0.788, read newest-first from the record's oldest-first list); other
  hyperparameters, same picture.
* Sex coding: a label of a binary column; no model is affected; the conflict is documented.

**Part 2: decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| #1 / #4 ID order taken as time, five windows on the rank | Andrej, 12-01 | the numbering is label-dependent (gaps, runs, the end jump), so "time" is unproven; force random or the stationary relation (C) | end-of-order check against the paper's next period; neighbour similarity; windows rerun | Table 2 7/7 kept; end jump 13.9% vs validation 8.2% (new); windows mean 0.788 vs 0.792 | **stands** (with finding 1 as a caveat: the order's last stretch is not like the dated period after it, but the period aggregates still agree and windows cost about 0.01 against random) | SPLIT-22, SPLIT-8 |
| #2 fit approximate | Andrej, 11-30 | direct: the inputs are the request's tests | positives at the end of consecutive-ID runs and after gaps fit "IDs number requests before the one-row rule": which request makes the row is indeed unknown | gap table reproduced (gap 1 5.1%, 2+ higher) | **stands** | USE-8 |
| #3 owner question not sent | Andrej, 12-01 | the open facts (row rule, ID assignment, sex coding) settle fit, split and a column; now a fourth (the end jump) | finding 1 | 3 facts -> 4 | **weakened**: one message would settle the split's basis and the newest window's prior; the curator could reasonably send it | evidence (ask the source) |
| H horizon: 5 x 1,457, gap 60 | Andrej, 12-01 | 3 windows or no gap | lag-1 label adjacency fully covered by a 60-row gap; windows rerun | 0.788 vs 0.792 | **stands** | SPLIT-10, the 50% floor |
| ID dropped, rank no input | builder/panel, 11-27 | rank as a feature | rank carries lag-1 label only through neighbours, which a row-wise model cannot use | n/a | **stands** (note text, finding 2) | LEAK rules |
| All 14,691 rows kept | builder | drop the newest 367 (finding 1) | newest window AUC 0.784 vs 0.778 without | n/a | **stands**, option B above is open | |
| roc_auc, no threshold metric | builder | threshold metric (1% post-test probability) | not rerun | n/a | **stands** (the paper's operating point is fit per model) | MET-5, MET-6 |
| 25 impossible values to missing; other extremes kept | builder | | not rerun | n/a | **stands** (nothing tried beyond reading) | CLEAN rules |
| Accepted warnings (label-time gap; five of nine windows) | Andrej, 12-01 | | follow from the chosen split | n/a | **stands** | |

**Issue 3 (weakened): the owner question**

* Case: four facts only the owner holds now bear on the task: which request makes the row (fit), how IDs were
  assigned (the split's time basis), the sex coding, and why the last ~1.4 months of the order have twice the Yes
  rate while the next dated period has 8.2%.
* Options: A (as decided) not sent: no cost, the notes carry the caveats. B send one short message with the four
  facts: a reply could turn the fit back to direct and confirm or overturn the split. Con: the owner may not answer.
* Recommendation: B, low cost; ship meanwhile as is.
* Reflection: a weighing call that the new evidence (finding 1) tips a little further.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Advocate: bacteremia_vienna (second round, 2026-12-12)**

Side: the earlier curator's decisions (issues 1 B, 2 B, 3 A, 4 B, horizon A) and the builder's choices. Sources: the
fresh panel's reports and the definition. No new computation: every number below comes from a panel
report.

**Position: ship as built. Every decision stands. Two text corrections (points 6 and 7), one of them a concession.**

**1. The ID order as time (issues 4 B and 1 B) now has more support than when it was decided (SPLIT-22, Should)**

* SPLIT-22 asks for a check "against something dated independent of the order ... else against evidence only a time
  order explains", written as a judgement call with what would overturn it. The definition has both: the paper's dated
  Table 2 (7 of 7 missing-share shifts agree, sign test p about 0.008; 3 of 3 medians) and a one-place reporting step
  (cholinesterase), plus "Row dates, or the owner's account ... would overturn it".
* The fresh panel, without reading the past decisions, found two more one-place steps a time order gives and a
  numbering unrelated to time does not: cholinesterase decimals step at rank about 5,150 (split auditor; claim auditor
  1.72, 1.78, 1.89, 1.89, 1.88 by fifth), lipase median 26-28 to 19-22 U/L at rank about 5,900-6,600 (column auditor,
  finding 3). The blind reviewer, who had none of our notes, tells early from late rank at AUC 0.72 "mostly from
  calcium, aPTT, lipase, pancreatic amylase and MCV (assay drift)". Missing-pattern agreement falls slowly with lag
  (0.171 at lag 20-2,000, 0.166 at 7,000, 0.163 random; split auditor).
* The task gamer's "nothing in the data shows id_rank is chronological" rests on a flat prevalence and flat neighbour
  similarity; neither is a test of time order (bacteremia's rate need not drift), and the blind reviewer's 0.72 answers
  it. The devil's advocate tested the alternative (rank as ward or batch blocks): no feature similarity between rank
  neighbours, so no.
* Verdicts: devil's advocate "stands", split auditor "right with notes", precedent checker "consistent" (stronger
  anchor than wine_quality, weaker than diabetes_130_us and ed_uti; all three accepted).

**2. The windows cost nothing measurable, so the split is honest even if the order were not time (SPLIT-8, SPLIT-36)**

* Forward against random training of the same size on the five shipped windows: 0.788 vs 0.787 (split auditor, mean
  +0.0015), 0.788 vs 0.788 (claim auditor); random 5-fold 0.788. The first half scores the second half as random
  training does (0.783 both).
* The tree walk lands on `L-ORDER.windows`, the leaf the definition names (split auditor, SPLIT-36); no departure.
* So the remaining doubt about the time basis changes a label (`Time: Inferred`) and a split count (5 vs 9), not a
  score. Forcing random (`L-FORCED.random`) would trade a documented, checked order for nothing the models can see;
  the remedy ladder does not reach that step.
* TP-11: the windows give 0.765-0.814 (mean 0.788) against the paper's 0.767 (derivation CV) and 0.800 (later
  validation): in line.

**3. The horizon and the 60-row gap (H, A) stand; the gap's effect is now measured (SPLIT-10, SPLIT-12, SPLIT-14, SPLIT-15)**

* 5 x 1,457 rows is about 5.5 months at 267 patients a month, the paper's own 5-month validation period (SPLIT-12,
  the source's test window); the oldest window trains on 50.0% (SPLIT-14 floor). With the floor at exactly half, five
  contiguous windows are the only choice (split auditor). Five against nine is the accepted, CC-signed warning;
  SPLIT-15 never shortens a source-given window to reach the count.
* The precedent checker's item A (ed_uti_urine_culture_prediction ships no gap on a measurement; ours "was not
  measured") is answered by the fresh panel: forward with and without the gap is within 0.004 on every window (0.788
  vs 0.787 mean; split auditor), and the gap covers the only short-range label structure, lag-1 adjacency (devil's
  advocate, finding 2). SPLIT-10 lets the measurement decide; it shows neither choice is a shortcut, and the gap
  follows the documented 1-5 day culture delay, longer than ed_uti's 24-48 h. The pending SPLIT-10 Must (a draft rule change)
  ("gap = the target's delay") points the same way.
* Mildest remedy (precedent checker option a): add the measured 0-vs-60 effect to `splits_comment`, as ed_uti's
  carries its own. No rebuild.

**4. Fit `approximate` (issue 2 B) stands (USE-8, USE-5)**

* Which request of a patient gives the row, and whether the label is that request's culture or the stay's, is
  unknown (claim auditor: not in the paper's Methods). USE-8 calls an unverified label definition an approximate gap.
* The devil's advocate's new evidence supports it: positives sit at the end of runs of consecutive IDs (run of 3:
  1.8%, 3.3%, 5.8% by position), which fits IDs numbering requests before the one-row-per-patient rule. The domain
  practitioner, who argued for direct in round one, now agrees with approximate. Precedents diabetes_3,
  differentiated_thyroid_cancer_recurrence.
* Text fix (precedent checker item C): `fit_reason` should also name the inferred time axis, as every other
  `L-ORDER` definition does; it strengthens the decision, does not reopen it.

**5. Owner question not sent (issue 3 A): the case for it shrank by one fact; no decision waits on a reply**

* Of the three owner facts, the sex coding is settled by the data: code 1 has the male values on every sex-dependent
  analyte (creatinine 1.08 vs 0.88 mg/dl, uric acid 5.4 vs 4.5, CK 96 vs 63, haemoglobin 12.8 vs 11.7 at ages 18-50;
  claim, column and precedent auditors independently). The decoding as built is right (CLEAN-12); "Contested" becomes
  a finding.
* The remaining two (row rule, ID assignment) are already priced in: the fit is approximate, the order is a
  judgement call with what would overturn it, and point 2 shows the split's score does not depend on it.
* Concession in part: the devil's advocate's end-of-order jump (point 6) adds a fourth fact only the owner can explain,
  and a message is cheap. Sending it is a reasonable second-curator choice; but no decision of this definition would
  change on any likely answer before shipping, so "not sent" is not wrong and the dataset ships meanwhile either way.

**6. The newest fortieth: concede the "drift" reading, keep the rows (minimal preprocessing; CLEAN-1 "kept with a note")**

* Conceded: the record's Assessment (2026-12-01) reads the newest fortieth's 13.9% Yes as "a rise, so drift". The
  devil's advocate and split auditor show the features do not carry it (a forward model expects 26.7 positives,
  observes 51; mean prediction 7.3-7.5% there as elsewhere), the ID gaps do not explain it (log-odds +0.62 after
  adjusting), and the paper's next dated period has 8.2%. It is an unexplained prior shift, not drift. The z is 4.1,
  not 3.4 (claim auditor).
* Keep the rows (devil's advocate option A, split auditor's mildest remedy): the newest window scores 0.784 with the
  fortieth and 0.778 without; ranking inside it is normal (AUC 0.802-0.808); the series is overdispersed throughout
  (chi2 81.8 on 39 df; fortieth 7 has 13.1%), so this is one extreme of a noisy series, with no mechanism shown.
  Dropping 367 newest rows on an unproven cause would cost deployment-period data and reopen a signed horizon.
* Fix: correct the Assessment's reading and add one sentence to `splits_comment` on why the newest window has 150 Yes
  (10.3%).

**7. Metric, columns and leaks stand (MET-5, MET-6, MET-10, LEAK rules, CLEAN-11)**

* The domain practitioner rebuilt the paper's decision on the shipped windows: at a 1% post-test cut-off LightGBM
  flags 10.6-18.3% (mean 12.8%) with 0-3 missed positives per window, against the paper's "12-16%". A threshold
  metric is decided by 2-3 positives per window and would mostly measure noise (MET-10); the paper compares models by
  ROC AUC (MET-5) and fits its cut-off per model (MET-6). ROC AUC stays.
* No leak: column auditor (51 inputs, all labs of the request draw, age and sex; `id_rank` not a feature), task gamer
  "not gameable" (`id_rank` as a feature +0.002, 5-NN labels -0.001, both under its noise floor of ~0.004 mean).
* Column auditor's notes are text: the rebuilt shares are distorted at low counts (473 rows; data as published, same
  arithmetic in both classes); potassium 11.3-14.6 in 3 rows is defensible as kept or as missing (CLEAN-11), no score
  effect. The rare-species exclusion needs no `Selection Bias` marker on the ed_uti precedent (culture selection is
  how the label exists); the fit is already approximate for it.

**Text fixes I accept (no decision)**

`SEX` docstring and curation bullet (data confirm 1 = male); `fit_reason` names the inferred time axis; Assessment's
"drift" and z +3.4; cholinesterase "last digit 0" becomes "fewer decimals after the second fifth"; optional clauses:
the lipase step beside the cholinesterase step, low-count share distortion, measured gap effect, the newest window's
rate, rank-neighbour positives cluster (rank is no input).

**Rebuttal to the critic's opening brief**

The critic and I agree on every decision except one weighing: #1, #2, #4 and H stand. What is left is issue 3 and how
much weight the end jump carries.

* **Point 1 (newest fortieth): conceded, with two corrections.** The definition's Decision text "the bacteremia rate
  does not [drift]" and the time-order bullet that cites only fifths (p 0.17) both need correcting. They should add
  tenths (p 0.004) and the fortieth, as the critic says. I dispute two parts of the framing:
  (a) SPLIT-22 is a Should, not "a Must for the statement".
  (b) The jump is weak evidence "against a clean order-to-calendar mapping". The series is overdispersed along the
  whole rank (chi2 81.8 on 39 df), and fortieth 7, in the middle of the order, has 13.1% (split auditor). So an
  unexplained label excursion is not specific to the end of the order, and it does not argue against reading the rank
  as time. It belongs in the notes as an open fact about the source (a possible selection at the derivation cut), not
  as an argument against the order. The remedy is the same for both of us: correct the text, keep the rows, no
  re-split.
* **Point 2 (issue 3): narrow disagreement; I accept B as a reasonable choice, not a correction.** We agree the sex
  fact is gone and the end jump joins the list. I dispute that a reply would "move a decision field" on any likely
  answer:
  * The ID assignment cannot change the score: forward equals random on every window, +0.0015 mean.
  * A row-rule answer that turns `fit` back to `direct` is unlikely, since the paper counts patients and says nothing
    of the index request.
  * The end jump changes the newest window's ROC AUC by 0.006.
  So "not sent" (A) is not wrong. B costs one e-mail and ships as is meanwhile, so I would not oppose B. This is the
  curator's weighing, with A kept as the implemented row.
* **Point 3 (sex coding): conceded.** It is a text fix (CLEAN-12), and it closes the record's open sex item.
* **Point 4 (`fit_reason`): conceded.** It is a text fix and supports #2.
* **Point 5 (gap): agreed.** Keep the gap and write down the measured effect and why it differs from ed_uti. As both
  of us say, this is not an issue.
* **Point 6 (notes): conceded.** These are all text fixes: rank-neighbour adjacency (lag 1, no model input),
  low-count share distortion, cholinesterase decimals, the lipase step, z +4.1.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Critic: bacteremia_vienna (second round, 2026-12-12)**

**Position: ship after changes.** No Must is broken and no leak reaches a model, so I do not argue against shipping.
The changes are one corrected reading (point 1), one reopened weighing (point 2) and text fixes the panel found
(points 3-6). Decisions: #1 stands, #4 stands, #2 stands, H stands, #3 weakened.

**1. The newest fortieth's label jump is recorded as "drift"; it is not, and the definition says the rate does not move**

* **Problem.** The record (Assessment 12-01) reads the newest fortieth's 13.9% Yes as "a rise, so drift rather than
  censoring". The definition's Decision "ID order taken as time" says "the missing share of some tests drifts while
  the bacteremia rate does not", and the time-order bullet cites only fifths (p 0.17), leaving out tenths (p 0.004,
  recorded 11-30).
* **Evidence.**

| Test | Result | Report |
|---|---|---|
| Newest fortieth (ranks 14,325-14,691) | 51/367 Yes, 13.9%; binomial z +4.1 (record: +3.4) | DA, split, claim |
| P(max of 40 fortieths this high), label / 50-row block shuffle | 0.0025 / 0.003 | split, DA |
| Whole series over fortieths | overdispersed: chi2 81.8 on 39 df, p 0.0001 | split |
| Explained by the ID gaps? | no: higher in every gap stratum; gap-adjusted log-odds +0.62, p 0.0001 | DA, split |
| Explained by the features? (forward LightGBM) | expected 26.7 Yes, observed 51 (p < 1e-4); mean prediction 7.3-7.5% there and elsewhere | DA, split |
| Continued by the next dated period? | no: the paper's validation (Aug-Dec 2010) 8.2% | DA |
| File-end cut? | no: the last 50 rows 6.0%; the excess sits about 6 weeks before the end | DA, split |
| Effect on the newest window | 10.3% Yes (others 6.7-8.5%); ROC AUC 0.784 with, 0.778 without the fortieth | DA, split |

* **Effect.** ROC AUC is barely touched, but the newest window carries a prior shift of unknown cause, and the text
  shown to users states the opposite of the data ("the rate does not drift"). A prior jump the features do not carry
  and the next dated period does not continue is evidence against a clean order-to-calendar mapping at the end of the
  order (or a selection at the derivation cut), and belongs with the "against it" list SPLIT-22 asks for.
* **Rule.** SPLIT-22 (an inferred order states the evidence for and against; Must for the statement); the leak
  probe's "a rise is drift" reading, which misled (a reflection, not a rule change).
* **Remedy (mildest).** Correct the record's Assessment reading and the Decision text; one sentence in
  `splits_comment` (the newest window's 150 Yes come largely from its last fortieth, a label shift the features and
  gaps do not carry, not continued by the 8.2% validation period); add tenths p 0.004 and the fortieth to the
  time-order bullet's "against it". No re-split: dropping 367 rows (DA option B) would cut the newest data for an
  unproven mechanism and changes no score.

**2. Issue 3 (owner question not sent) is weakened: the facts it would settle changed**

* **Problem.** "Not sent" was decided on three owner facts: row rule, ID assignment, sex coding. The sex coding is now
  settled by the data (point 3), but a new fact joins: why the last ~6 weeks of the order carry twice the Yes rate
  that the next dated period does not show (point 1).
* **What a reply would change.** The row rule decides `fit` (`approximate` back to `direct`, per the definition's own
  note); the ID assignment decides the split's time basis (`Time: Inferred`, the leaf L-ORDER.windows vs a forced
  random split); the end jump decides whether the newest 367 rows are a selection artefact. Three answers, each moving
  a decision field, for one message.
* **Rule.** Evidence before judgement (principles: ask the source when it holds the fact); SPLIT-22 ("the owner's
  account of the IDs would overturn it", the definition's own words).
* **Options.** A (implemented) not sent, caveats in the notes. B send one short message (row rule, ID assignment, end
  jump); ship as is meanwhile. **Recommendation B.** Reflection: a weighing the new evidence tips; the cost is one
  e-mail and the owner may not answer.

**3. The sex coding is no longer "contested" (text fix; it also shrinks issue 3)**

* Three agents independently: code 1 has the male values on every sex-dependent lab (creatinine 1.08 vs 0.88 mg/dl,
  uric acid 5.4 vs 4.5, haemoglobin 12.8 vs 11.7 g/dl at ages 18-50, CK 96 vs 63, GGT 57 vs 40). The dictionary
  (1 = male) is right; the paper's Table 1 "58.06% female" is the mislabelled side.
* Rule CLEAN-12 (right labels). Remedy: rewrite the `SEX` docstring and the sex bullet ("the labs confirm the
  dictionary"), drop "Contested", and close the record's open sex-coding item. No score effect (sex alone 0.501).

**4. `fit_reason` omits the inferred time axis (text fix)**

* USE-8 lists a reconstructed time axis as an approximate gap. Every other L-ORDER definition on a rebuilt order names
  it in `fit_reason` (ed_uti_urine_culture_prediction, california, fremtpl2, seismic_bumps,
  labour_inspection_compliance; even the direct wine_quality, diabetes_130_us). Here `fit_reason` names only the label
  gap (precedent checker, item C). Remedy: add "the windows follow the ID order, taken as the order of requests, not
  dated". Supports decision #2; nothing to reopen.

**5. The 60-row gap was never measured; now it is, and it should be written down (H stands)**

* The gap is the only reason the curator's 1,469-row windows shrank to 1,457 (record H, option C). Its sibling
  ed_uti_urine_culture_prediction (culture label, same curator, 11-30) ships without a gap on a measurement (-0.0003).
* Now measured on the shipped windows (split auditor): forward with gap 60 vs no gap 0.783/0.780, 0.765/0.767,
  0.812/0.814, 0.793/0.791, 0.789/0.785; mean 0.788 vs 0.787. The gap also covers the rank's lag-1 label adjacency
  (DA finding 2).
* Rule SPLIT-10 (Should today; a draft rule change makes "gap = target delay" a Must, which favours this gap and not ed_uti's).
  Remedy: keep the gap; add the measured effect and the reason it differs from ed_uti (up to 5 days vs 48 h, a rank
  without calendar) to `splits_comment`. Not an issue.

**6. Notes the record misses or gets slightly wrong (text fixes)**

* The rank keeps the label adjacency the ID had: P(Yes | previous Yes) 0.264 vs 0.064, phi 0.20 at lag 1; rank
  neighbours share no features (not ward blocks). "A rank keeps the order and loses the gaps" should add "and keeps
  which rows are neighbours; neighbouring positives cluster; it is no model input" (DA finding 2; LEAK rules).
* Rebuilt differential shares are distorted at low counts: 473 rows with counts summing under 2 G/L (11.4% Yes),
  46 lymphocyte shares of exactly 100 (column auditor finding 2). One sentence in the shares bullet (CLEAN-1, data as
  published).
* Cholinesterase: the CSV drops trailing zeros, so no value "ends in 0"; what steps is the mean number of decimals
  (1.72, 1.78, then 1.89) (claim auditor). Lipase steps down once at rank about 5,900-6,600 (column auditor): further
  one-place evidence for the time order, worth one clause.
* The newest-fortieth z: +4.1, not +3.4 (claim auditor).

**Looked at and conceded**

* **#1 / #4 ID order as time, five windows (stand).** The new evidence strengthens the reading: one-place steps
  (cholinesterase decimals, lipase level), slow decay of missing-pattern agreement with lag (0.191 at lag 1, 0.171 at
  20-2,000, 0.163 random), early-vs-late adversarial AUC 0.72 from assay columns (blind reviewer). The task gamer's
  "nothing shows id_rank is chronological" rests on flat prevalence and flat similarity, which a time order does not
  need. Forward equals random on every window (+0.0015 mean), so the choice moves the label and the split count (5 vs
  9), not the score; the 5-of-9 warning is accepted with its reason (the paper's five-month validation). Point 1 goes
  into the "against it" list, not against the decision.
* **#2 approximate (stands)**, with point 4 added.
* **ROC AUC (stands).** Domain practitioner: the paper's 1% post-test cut-off reproduced on the shipped windows
  (10.6-18.3% flagged, 0-3 missed per window, paper 12-16%); a threshold metric is decided by 2-3 positives (MET-10).
* **Rare-species exclusion / Selection Bias marker:** not measurable from the release; contaminants and unspeciated
  isolates are label-quality exclusions; the fit is already approximate. No ask.
* **Potassium 11.3-14.6 kept (3 rows):** CLEAN-11 either way, no score effect. No ask.
* **Task gamer:** no exploit beats the noise floor (id_rank as feature +0.002, 5-NN labels -0.001). Nothing to add.

**Rebuttal (to the advocate's opening brief)**

The two briefs agree on every decision except one weighing (issue 3) and on the scope of one text fix (point 6).

| Advocate point | Reply |
|---|---|
| 1. ID order as time stands (SPLIT-22) | **Concede.** Same evidence as my "conceded" list (cholinesterase and lipase one-place steps, missing-pattern decay, blind reviewer 0.72). |
| 2. Windows cost nothing; honest even if the order is not time | **Concede.** Forward vs random +0.0015 mean; the doubt moves `Time: Inferred` and 5 vs 9, not a score. |
| 3. Horizon and 60-row gap stand; write the measured effect | **Concede.** That is my point 5's remedy, word for word (precedent checker option a). |
| 4. Fit approximate stands; `fit_reason` names the time axis | **Concede.** Matches my point 4. |
| 5. Owner question: "no decision of this definition would change on any likely answer before shipping" | **Dispute, narrowly.** Both of us ship meanwhile, so the question is whether to send, not whether to ship. A reply changes decision fields after shipping: the definition itself says the fit "goes back to direct if the owner confirms the index request and its culture", and SPLIT-22's "the owner's account of the IDs would overturn it" names the split's basis. The end jump is now a third open fact, and with the sex coding gone the message is three short questions. "Already priced in" means the caveats are written down, not that the facts are settled. The advocate concedes that sending is a reasonable second-curator choice. So this is a reopen with A (not sent) as the implemented option and B (send, ship meanwhile) as my recommendation. Rule: evidence first (ask the source that holds the fact); SPLIT-22. |
| 6. Concede "drift", keep the rows | **Agree on both** (I never asked for the rows to go). **Add to the fix:** the advocate corrects only the record's Assessment and `splits_comment`. The definition's Decision "ID order taken as time" also says "the bacteremia rate does not [drift]", and the time-order bullet cites fifths (p 0.17) but not tenths (p 0.004) or the overdispersed fortieths (chi2 81.8 on 39 df). These are user-facing and contradict the data. The new facts belong in SPLIT-22's "against it" list: an end-of-order prior shift that the next dated period (8.2%) does not continue. This stays a text fix, not a decision. |
| 7. Metric, columns, leaks stand | **Concede.** Includes the shares note, potassium kept, and no Selection Bias marker. |

Net: ship after the text fixes both sides accept. One curator item: issue 3, send the owner question (B, recommended) or
not (A, implemented).

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Claim audit: bacteremia_vienna (second round, fresh panel)**

Verdict: **ship as built.** Every claim I could test holds, numbers included. One claim marked "contested" can be settled from the data: the sex coding. Three small text inaccuracies. Nothing refuted bears on validity.

Evidence: the built container, and the raw file for the sex check. Paper and Zenodo text came from a web fetch of the PLoS ONE article page (Tables 1 and 2 are images and did not come through) and of Zenodo record 7554815. The Table 1 values come from the data dictionary's `From.paper` column.

**Findings, ranked**

1. **The sex coding (claims 17 and 49, "contested") can be settled from the data: code 1 is male, as the owner's dictionary says.** In the raw file, by SEX code (1 / 2), the medians of the labs that differ by sex all fall the male way for code 1: creatinine 1.08 / 0.88 mg/dl, uric acid 5.4 / 4.5, haemoglobin 11.7 / 11.2, haematocrit 34.9 / 33.7, RBC 4.0 / 3.9. The decoding as built is therefore right. The "paper reads code 1 as female" note rests on the 58.06% of Table 1, which looks like a label slip in the paper or in our reading of it. The Table 1 cell is an image and I could not read it; the dictionary's copy of that row says only "Female: Male". Mildest remedy: rewrite the `SEX` docstring and the curation bullet from "contested" to "the paper's 58.06% female matches code 1's share, but the labs that differ by sex (creatinine, uric acid, haemoglobin) show code 1 is male; the dictionary holds". The record's open "sex coding" item can close on this evidence.
2. **Claim 43: z +3.4 for the newest fortieth.** I get 13.9% Yes (holds) but z = +4.11 with the binomial SE of a 1/40 slice. The other test was not stated. It is a stronger rise, so the conclusion stands. Remedy: none needed; drop the z or state how it was computed.
3. **Claim 14: "cholinesterase last-digit-0 pattern".** The CSV drops trailing zeros, so no CHE value ends in 0. What changes is the mean number of decimals by ID fifth (1.72, 1.78, 1.89, 1.89, 1.88): one step after the second fifth. The substance holds, the wording does not quite. Remedy: say "trailing zero dropped (fewer decimals) less often after the second fifth".
4. **The paper's own numbers are inconsistent where we quote them:**
   * Validation size: the Abstract gives 1,286 (and derivation "14.699"); the Results give 1,294 at 8.2%. We use the Results' figures, which is correct.
   * Neutrophil share AUC: 0.694 in the text, 0.696 in Table 1 per the dictionary column. Claim 11's "0.696 in the paper" is the Table 1 value.
   * No change needed beyond perhaps citing "Results" for 1,294.

**Claim table**

| # | Claim (short) | Test | Result | Evidence |
|---|---|---|---|---|
| 3,4,11 | 14,691 rows, 1,180 Yes (8.0%) | raw count | holds | 14,691 / 1,180 / 0.0803 |
| 11 | 15,985 of 23,765; derivation Jan 2006-Jul 2010; validation Aug-Dec 2010 1,294 | paper text | holds (Abstract says 1,286, Results 1,294) | web fetch |
| 11 | 29 aged 16-17; IDs 1-62,455 with gaps | raw | holds | 29 rows, ages 16/17; ID max 62,455, unique, sorted |
| 11 | RBC off identity by median 0.075; WBC off sum of counts by median 0.12 | raw | holds | 0.0745; 0.12 |
| 11,18 | Neutrophil share AUC 0.696; basophil share 0.531 vs 0.606; others within 0.015 | single AUC (non-missing rows) | holds | NEUR 0.696, BASOR 0.531, EOSR 0.627 (paper 0.626), LYMR 0.674 (0.674), MONOR 0.633 (0.645), all within 0.012 |
| 17 | Code 1 = 58.1% of rows | raw | holds | 0.581 |
| 17 | Paper contests 1 = male | labs that differ by sex | **refuted as a live conflict** (finding 1) | raw labs by sex code |
| 18,30 | Shares sum to 100 on complete rows, = count / sum of counts | raw | holds | 13,959 / 13,959; max error 7e-14 |
| 18 | BASOR = 0 in 83.5% of rows | raw | holds | 83.5% of all rows (87.9% of the non-missing ones) |
| 19,33 | 24 HCT 0-0.2% (3 Yes, RBC missing in all, MCHC normal), one K 36.62; K 11-15 in 3 rows; WBC to 604, LYM to 578 | raw, built | holds; none left in the built container | next HCT 9.7 (a clean break); K 11-20: 3 rows; 604.47 / 578.1 |
| 20,32 | Missing-indicator LR AUC 0.609; glucose missing 29.5/18.1%, sodium 9.2/3.1% | 5-fold LR | holds | 0.609; 0.295/0.181; 0.092/0.031 |
| 21 | No duplicate rows or predictor duplicates | raw | holds | 0 / 0 |
| 13 | Gap 1 -> 5.1% Yes, 6+ -> 14-15%; gap AUC 0.62; 67% next positive after a positive at gap 1; runs 105 x2 and 4 x3; neighbours not the same patients | raw | holds | 0.051; (5,10] 0.147, >10 0.124; 0.618; 0.669 (n 169); {2: 105, 3: 4}; same sex 0.510 vs 0.513 at random, age within 1 year 0.050 vs 0.046 |
| 13 | Gap feature lifts LightGBM 0.778 -> 0.790 | 5-fold x 3 | holds | 0.779 -> 0.791 (± 0.005) |
| 14,31,52 | Yes rate by fifths 7.3-8.8% (p 0.17), by tenths p 0.004; sodium missing 6.4 -> 11.4%, CK 17.0 -> 12.4%; CRP / neutrophil share / phosphate medians move | raw | holds | p 0.173 / 0.0037; same values; PHOS 1.03 -> 0.96, NEUR 78.0 -> 78.8, CRP 8.6 -> 9.1 |
| 14 | Paper Table 2 sodium 8.8 -> 12.4, CK 14.2 -> 11.0 | paper | **untested** (Table 2 is an image; the text gives only CK about 14%) | web fetch |
| 14 | CHE pattern changes once after the second fifth | decimals by fifth | holds in substance, wording off (finding 3) | |
| 43 | Newest fortieth 13.9% Yes, z +3.4 | raw | 13.9% holds; z is +4.1 (finding 2) | |
| 25,44 | Window table (test ranks, train 13,174 ... 7,346, 89.7 ... 50.0%, Yes 150/98/124/103/107), gap 60 | built container splits | holds exactly | built container splits |
| 15 | `id_rank` is not a model input; ID dropped | `feature_cols` | holds | 51 features, no `id_rank`, no `ID` |
| 43 | LightGBM 3 seeds per window 0.792, 0.787, 0.814, 0.765, 0.782 | refit on shipped splits | holds exactly | §H |
| 16 | Windows cost at most about 0.01 AUC vs random training | same-size random-train control per window | holds on average (forward mean 0.788 vs random 0.788). One window differs by -0.018 (ranks 8,864-10,320), within the noise of 103 positives | §I |
| 16,51 | First half scores the second half like random training of the same size (0.783 both) | forward vs random mix | holds | 0.802 vs 0.797 on a random half of the second half |
| 23 | Format alone AUC 0.617 from eosinophils; a 0 without decimals is the value | raw text | holds | EOS: 6,994 of 7,016 integer-written values are 0; EOS == 0 AUC 0.612; probe `format_alone` 0.638 this round, same columns |
| 26 | 267 patients/month; 1,457 rows about 5.5 months | arithmetic | holds | 14,691 / 55 months = 267.1 |
| 27,28 | 60 rows about one week | arithmetic | holds as an estimate | 8.9/day, so 6.7 days |
| 24,34 | ROC AUC is the paper's; DeLong / Hanley-McNeil / paired t; cut-off at 1% post-test probability | paper Statistical Analysis | holds (quoted verbatim) | web fetch |
| 24 | Dummy AUC 0.5 on every window; at least 98 positives per fold (MET-2) | scorer | holds | |
| 37 | A2DE 0.767 / 0.800; LR close | paper | holds (LR 0.751 on derivation, Fig. S2) | |
| 10,47 | Inclusion "requested ... blood sampled for haematology and biochemistry"; the 72 h lag is a contrast to another study; no window stated | paper | holds | |
| 22,8 | Paper does not say which request supplies the labs | paper | holds (not found in Methods) | |
| 35,9 | Data statement "some access restrictions apply"; Zenodo S2 CC BY 4.0, "slightly modified", DC 2019-0054 | web | holds; Zenodo says Jan 2006-Dec 2010 for its 14,691 rows, which the 11-27 correction explains | |
| 11 | Paper numbered patients consecutively | paper | **untested** (not in the fetched text) | |
| 47 | TP: models 0.753-0.778 vs best single 0.663-0.686 | task probe this round | holds | linear 0.768, LightGBM 0.765, single 0.663, dummy 0.500 |

**Implicit claims**

* Features known at the prediction point: the labs are drawn with the request (paper's inclusion criteria), and missingness is the order set. No later-row or ID channel reaches the model: ID dropped, rank not an input. Holds.
* No row is a copy across the split: no duplicate predictor vectors, and ID neighbours are not the same patients. Holds.
* The target is the real-world target: culture growth, contaminants excluded. The fit is correctly marked approximate.
* The split is the one the use case needs: holds given the ID-order judgement. The order is consistent with the dated drift shown above, but nothing settles it: the Table 2 values are unverified here.

No repository file was edited.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Column audit: bacteremia_vienna (second round, fresh panel)**

Probes: dtypes 0 of 51 flagged; leak: no flag, best linear skill +0.537 on the task probe. Runs on the full public file (14,691 rows) and on the cleaned frame.

**Verdict: fine to ship as built.** No column is a leak; the cleaning is at the expert state except two small notes.
One finding resolves an open question of the record (sex coding) in favour of what is implemented.

**Files**

Zenodo record 7554815 (version S2, the only version) holds two files: `Bacteremia_public_S2.csv` (3,561,029 bytes) and
`bacteremia-DataDictionary.csv` (6,370 bytes). `_load_raw` reads the first; the dictionary is read for codes only, as
the curation notes say. Nothing left out.

**Findings, ranked**

1. **Sex coding: the lab values settle the "contested" decoding for the dictionary (1 = male).** Code 1 has the
   male-typical values on every sex-dependent analyte: haemoglobin 12.8 against 11.7 g/dl at ages 18-50 (11.7 against
   11.2 overall), creatinine 1.08 against 0.88 mg/dl, uric acid 5.4 against 4.5 mg/dl, CK 96 against 63 U/L, GGT 57
   against 40 U/L, haematocrit 34.9 against 33.7%. So the paper's Table 1 "58.06% female" is the
   mislabelled side, not the dictionary. The definition's `SEX` docstring and curation bullet call it "Contested" and
   the record keeps it as an open owner question. No score effect (sex alone ROC AUC 0.501; code 1 is 58.1% in both
   classes). Mildest remedy: a sentence in the sex bullet (the lab values confirm the dictionary), and drop "Contested";
   a text change only, for the curator's decision.
2. **Rebuilt differential shares are distorted where the counts are small (as published).** The owner rebuilt the five
   `*_pct` columns from counts rounded to 0.1 G/L. Where the five counts sum to under 2 G/L (473 rows, 11.4% Yes; under
   1 G/L: 261 rows, 12.3% Yes) a share can be off by several points (rounding error up to 10 points at the 99th
   percentile of rows); 46 rows have a lymphocyte share of 100, 20 a neutrophil share of 100 and 3 a monocyte share of
   100 (e.g. counts 0.0/0.0/0.3/0.0/0.0 against WBC 0.48), artefacts of the rounding, not a differential an analyser
   reports. The 4 rows whose counts sum to 0 have all shares missing (correct). The curation notes already say the shares
   are rebuilt and the basophil share lost its signal, but not this distortion at low counts. The rows are real
   leukopenic patients and over-represented among Yes, so masking them would change the task; remedy: keep, add one
   sentence to the shares bullet (CLEAN-1 "kept with a note", data as published). No leak: the distortion is the same
   arithmetic in both classes.
3. **Lipase steps down once along the ID rank, before the test windows (information).** Lipase median 26-28 U/L in the
   first eight twentieths of the rank, 19-22 U/L from the ninth on (25th percentile 17-19 to 10-12; the step falls at
   rank about 5,900-6,600), the pattern of an assay or calibration change; pancreatic amylase and CK move less. The step
   lies before the oldest test window (rank 7,407), so every test window is on the new level and every training side
   mixes both. Lipase is weak (single ROC AUC 0.527; 0.473 and 0.471 in the two halves of the rank, so its relation to
   the label does not change). It also supports the ID order as time (a one-time step, like the cholinesterase digit
   pattern the notes cite). Remedy: none needed; optionally one clause beside the cholinesterase step in the time-order
   bullet.
4. **Three potassium values of 11.3 to 14.6 mmol/L (question, minor).** Kept as "haemolysed samples". Values over about
   10 mmol/L are not compatible with a living patient; they are sample artefacts (pseudohyperkalaemia). Keeping them is
   defensible (a deployed tool reads what the laboratory reported), and setting them to missing (CLEAN-11) is equally
   defensible; 3 rows, no effect on any score. Options: A keep as built (rec.), B to missing with the 36.62 value. Not
   worth an issue unless the curator wants CLEAN-11 read strictly.

Checked and found fine (no finding):

* **No column is a leak.** All 51 inputs are laboratory values of the sample drawn with the culture request, age and
  sex; none is post-outcome. The time key `id_rank` is no feature (verified on the cleaned frame: 51 feature columns,
  `id_rank` not among them, `time_of="label"`); `ID` and `BloodCulture` are dropped.
* **Missingness by class** (glucose missing 29.5% No / 18.1% Yes, sodium 9.2% / 3.1%, LDH, CK, PDW, MPV 3-5 points
  more missing in Yes): test ordering at the request, and for MPV/PDW the analyser not computing platelet indices at low
  platelet counts; both are the patient's state at the prediction point. No class-dependent recording found (number
  formats: no column's share of integer-valued entries moves by more than 0.1 across rank tenths).
* **Missing share along time:** no column stops or starts being recorded; the largest train/test shift in any shipped
  window is 7.5 points (pancreatic amylase); sodium missing rises 6.4% to 11.8% by tenths, LDH missing falls 15.9% to
  9.4%, gradual. Nothing near the 95%/50% pattern.
* **Impossible values:** the 24 haematocrit values 0-0.2% have RBC missing in all 24 and HGB/MCHC implying 20-38%:
  correctly set to missing. Haematocrit 9.7-14.9% in 18 rows agrees with HGB/MCHC within 0.4 points: real severe
  anaemia, correctly kept. Zero values (WBC 1 row with all counts 0; platelets 2 rows; lipase, ALAT, CRP 1 each) are
  few and possible or below detection; keep.
* **Units:** MCV in fl (median 88.3), MCH in pg (29.7), GGT in U/L (49), haemoglobin in g/dl (11.4): the definition's
  renaming is right. The eosinophil count (median 0.1 G/L) and share (0.68%) are the right way round; the paper's
  Table 1 (as quoted in the dictionary's `From.paper` column) has the eosinophil G/L and % rows swapped, not the data.
* **Ages 16-17** (29 rows, 3.4% Yes): the privacy modification; kept, noted in the definition.
* **Dtypes:** sex categorical (female/male), age int64, 49 float64; the dtype probe flags none. No ordinal scales, no
  codes typed numeric, no proxy missing values.
* **Shares are exact functions of the counts** (max deviation 7e-14 from 100 x count / sum of counts): redundant but
  not a copy (CLEAN-5 does not apply); keeping them is the paper's practice.

**Column table**

| column (cleaned name) | meaning (dictionary) | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| sex | patient sex, 1 = male, 2 = female | yes | category; decoding confirmed by labs (finding 1) | fine; text note | CLEAN-12 |
| age | years | yes | int; 29 aged 16-17 (privacy noise) | fine | - |
| mean_corpuscular_volume_fl | MCV (dictionary unit pg, values fl) | yes, same draw | float, renamed to fl | fine | CLEAN-1 |
| haemoglobin_g_dl | HGB (dictionary G/L, values g/dl) | yes | float | fine | - |
| haematocrit_pct | HCT | yes | 24 values < 1% to missing (verified) | fine | CLEAN-11 |
| platelets_g_l | PLT | yes | float; 2 zeros kept | fine | - |
| mean_corpuscular_haemoglobin_pg | MCH (dictionary fl, values pg) | yes | float | fine | - |
| mean_corpuscular_haemoglobin_concentration_g_dl | MCHC | yes | float | fine | - |
| red_cell_distribution_width_pct | RDW | yes | float | fine | - |
| mean_platelet_volume_fl | MPV | yes | missing more in Yes (low platelets) | fine | LEAK-13 checked |
| lymphocytes_g_l, monocytes_g_l, eosinophils_g_l, basophils_g_l, neutrophils_g_l | differential counts, 0.1 G/L | yes | float; up to 578 G/L (leukaemia) kept | fine | - |
| basophils_pct, eosinophils_pct, lymphocytes_pct, monocytes_pct, neutrophils_pct | shares rebuilt by the owner from the counts | yes | float; distorted at low counts (finding 2) | fine; text note | CLEAN-1 |
| white_blood_cells_g_l | WBC | yes | float; one 0 | fine | - |
| red_blood_cells_t_l | RBC | yes | float, privacy noise | fine | - |
| platelet_distribution_width_pct | PDW | yes | missing more in Yes (low platelets) | fine | - |
| normotest_pct | Normotest (thromboplastin time) | yes | float | fine | - |
| aptt_sec | aPTT | yes | float | fine | - |
| fibrinogen_mg_dl | fibrinogen | yes | float | fine | - |
| sodium_mmol_l | sodium | yes | missing 9.2% No / 3.1% Yes (ordering) | fine | LEAK-13 checked |
| potassium_mmol_l | potassium | yes | 36.62 to missing; 11.3-14.6 kept (finding 4) | fine / question | CLEAN-11 |
| calcium_mmol_l, phosphate_mmol_l, magnesium_mmol_l | electrolytes | yes | float | fine | - |
| creatinine_mg_dl, blood_urea_nitrogen_mg_dl, uric_acid_mg_dl | kidney values (HS = Harnsaeure) | yes | float | fine | - |
| bilirubin_mg_dl, total_protein_g_l, albumin_g_l | liver / protein | yes | float | fine | - |
| amylase_u_l, pancreatic_amylase_u_l | amylase, pancreatic amylase | yes | float; PAMY 48% missing | fine | - |
| lipase_u_l | lipase | yes | float; level step before test windows (finding 3) | fine; information | - |
| cholinesterase_ku_l | CHE | yes | float; reporting-digit step (noted) | fine | - |
| alkaline_phosphatase_u_l, asat_u_l, alat_u_l, ggt_u_l, ldh_u_l, creatine_kinase_u_l | enzymes (GGT dictionary G/L, values U/L) | yes | float | fine | - |
| glucose_mg_dl | glucose | yes | missing 29.5% No / 18.1% Yes (ordering) | fine | LEAK-13 checked |
| triglycerides_mg_dl, cholesterol_mg_dl | lipids | yes | float, ~34% missing | fine | - |
| crp_mg_dl | C-reactive protein | yes | float | fine | - |
| id_rank (time key) | rank of the undocumented ID | not an input | int, `time_of="label"` | fine | SPLIT-22 |
| ID (dropped) | identifier whose gaps carry the label | - | dropped | fine | CLEAN-3, LEAK |
| bacteremia (target) | BloodCulture no / yes | outcome | No / Yes | fine | CLEAN-25 |

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Split auditor: bacteremia_vienna (second round, fresh panel)**

Runs on the raw file sorted by ID; models LightGBM, 3 seeds (case mix vs label shift, shipped windows forward vs random of the same size, no gap).

**Verdict: right with notes**

The shipped split (temporal, 5 expanding windows of 1,457 rows on `id_rank`, 60-row gap, leaf `L-ORDER.windows`) is
what the tree gives, and on this data it scores the same as random training (forward minus random of the same size:
+0.0015 ROC AUC averaged over the five windows). The ID order carries time at the scale of months on evidence I
reproduced independently of the Table 2 check; at the scale of a few rows it carries something else (label runs). The
newest-40th rise is a label-rate shift no feature and no ID gap explains; it does not bend ROC AUC and needs a note,
not a re-split.

**Tree walk (SPLIT-36)**

Collection facts: `Clinical Study`, `Samples: Over Time`, `Time: Inferred`, `Target: Varying Delay`. Use case: a
tool at the culture request for later patients (the paper validated on a later period) -> order and windows step.

* `[ORDER.order]`: no date; an order rebuilt from the ID (SPLIT-22), checked against something dated independent of it
  (the paper's Table 2 period aggregates) plus evidence only a time order explains (a one-place reporting step, below)
  -> yes, a judgement call, `Time: Inferred`.
* `[ORDER.windows]`: windows of the use case's size (the paper's 5-month validation ~ 1,457 rows at 267 a month): 5 fit
  in the newest half -> yes.
* `[ORDER.small]`: 5 windows, 14,691 rows -> no.
* Leaf **L-ORDER.windows**, the one the definition names (`split_leaf`) and ships. No mismatch.

**1. Does the ID order carry time? Yes at months, not at rows**

| Test | Result | Reads as |
|---|---|---|
| ID against rank | linear, R2 0.9975, 4.28 IDs per row; mean gap to the previous ID 2.8-4.5 in the first 27 40ths, 4.3-5.8 after | a dense numbering of something larger than the cohort; density shifts once |
| Cholinesterase reporting (share of values ending in 0 / integer; mean decimals) per 20th | 2.1-3.8% and 1.69-1.80 in 20ths 1-7, 0.5-1.5% and 1.87-1.91 from the 8th (rank ~5,150) on | one step at one place: what a reporting or instrument change on a date gives; a numbering unrelated to time would not put it at one place |
| Missing-pattern agreement (Jaccard) of rows k apart | lag 20-2,000: 0.171; lag 7,000: 0.166; random pairs: 0.163 (lag 1: 0.191) | slow drift in ordering habits along the rank, as time gives |
| Label pairs by lag, P(both Yes)/p^2 | lag 1: 3.29; lag 2: 0.79; lag 3: 0.30; lag 10: 1.48; lag 50: 0.88 | a local, non-temporal structure of the numbering tied to the label (the ID gap leak the definition removes); age does not follow it (mean |diff| 20.5 at lag 1, 20.7 random) |
| Pseudo-calendar (rank or ID mapped linearly onto Jan 2006-Jul 2010), Jun-Sep vs rest | 8.4% vs 7.9%, p 0.32; no year-on-year summer pattern | no seasonal check possible; neither for nor against |

Together with the definition's Table 2 check (7 of 7 dated shifts agree in direction; not re-run here) the order is
credible as time at the scale of months, which is the scale the split uses (windows of ~5.5 months, a 1-week gap). The
local structure (positives in adjacent IDs) stays inside a window or is cut by the 60-row gap at a window's start; the
rank is no input. What would overturn it is what the splits comment already names (row dates, the owner's account).

Does the split use the time it has? Shipped windows (LightGBM, 3 seeds, ROC AUC):

| Test window (rank) | Train | Yes | Forward, gap 60 | Forward, no gap | Random training, same size, all other rows |
|---|---|---|---|---|---|
| 13,235-14,691 | 13,174 | 150 | 0.783 | 0.780 | 0.782 |
| 11,778-13,234 | 11,717 | 98 | 0.765 | 0.767 | 0.771 |
| 10,321-11,777 | 10,260 | 124 | 0.812 | 0.814 | 0.805 |
| 8,864-10,320 | 8,803 | 103 | 0.793 | 0.791 | 0.792 |
| 7,407-8,863 | 7,346 | 107 | 0.789 | 0.785 | 0.785 |
| mean | | | 0.788 | 0.787 | 0.787 |

Random 5-fold on all rows: 0.788. The step forward costs nothing measurable, the gap changes nothing. So the choice
between these windows and a forced random split does not move the score; it moves the label (`Time: Inferred`) and the
split count (5 vs 9). If the order were not time, the windows would still be an honest (if mislabelled) split.

**2. The newest-40th rise (prep point; leak probe z +3.4)**

| | Value |
|---|---|
| Newest 40th (ranks 14,325-14,691) | 51/367 Yes, 13.9% (file 8.0%); binomial z 4.1 |
| Under random order (2,000 permutations) | P(this 40th >= observed) < 0.0005; P(max of 40 >= observed) 0.0025 |
| But the series is overdispersed everywhere | chi2 over 40ths 81.8 on 39 df (p 0.0001; permutation p < 0.0005); 40th 7 (ranks 2,205-2,571) has 13.1% |
| Adjusted for the nearest-ID gap (the known label link) | log-odds +0.62, p 0.0001: not the gaps (the last 40th's gaps are ordinary, mean 4.8) |
| Case mix | out-of-fold mean prediction 7.3% in the last 40th vs 7.5% elsewhere; a forward model (train to rank 14,264) predicts 7.5% there, observes 13.9%, ranks it at ROC AUC 0.808 |
| At the file's very end | newest 50 rows 6.0%, newest 100 14.0%, newest 200 13.0%: not an edge cut |
| Rows per period | not checkable (no dates; equal-count periods) |

Reading: a rise of the label rate the features do not carry (a prior shift), over about six weeks before the file's
end, not at its last rows. It is not the right-censoring signature (a fall), and a pending-culture cut would span days
(~60 rows), not 300; the derivation end (July 2010) was not the extract's end (validation ran to December), so an
extraction cut is unlikely. Seasonality does not explain it (above). Cause unknown; it is one of the extremes of a
series that is overdispersed throughout. Effect: ROC AUC ignores prevalence and the newest window scores as random
training does (0.783 vs 0.782); but it lifts the newest window to 10.3% Yes against 6.7-8.5% in the other four, and
the splits comment's table shows the 150 without saying why.

Mildest remedy: a sentence in the `splits_comment` (or the curation notes' time-order bullet): the newest window's
rate comes from its last fortieth (13.9%), a shift of the label the features do not carry (mean prediction 7.5%), not
the ID gaps and not a cut at the file's end. No re-split: dropping the 40th would remove deployment-period rows for an
unexplained but genuine-looking shift, and no score depends on it.

**3. Other checks (no finding)**

* Floor (SPLIT-14): train 50.0% (7,346) to 89.7%; no window under half. Test windows 98-150 Yes, far over 33 units.
* Count (SPLIT-15): IID target 9 (two thirds of 14,691 rows), reached 5; stops more: the 5-month horizon (the paper's
  validation period, a source-given test window under SPLIT-12) and the 50% floor (5 x 1,457 = the newest half
  exactly). The warning is accepted with a CC line. Options SPLIT-15 names for reaching the target, for the curator to
  weigh only if the horizon is reopened: 9 windows of ~809 rows (~3 months, ~65 Yes each) if the horizon is taken as
  a refit cadence the source does not state; or overlapping windows. Since forward equals random on every window, the
  gain would be variance only. Not a finding; the curator signed the horizon.
* Newest window chosen (SPLIT-15 Must): yes. The five walk back contiguously over the whole newest half; with the floor
  at exactly half there is no other choice of five windows of this length.
* Gap (SPLIT-10): 60 rows ~ one week at 267 a month for a culture final in 1-5 days; source-based, and measured as
  harmless (forward with and without gap within 0.004 on every window). `time_of="label"` keeps the rank out of the
  features; the accepted `task_label_time_gap` warning is coherent with that.
* Time column = prediction moment (USE-3): the rank stands for the request, the prediction point; unverifiable which
  request of a patient with several (the fit is already approximate for that).
* Inputs issued ahead of the time column: none (labs at the request).
* Recurring entities: one row per patient, no person key; no exact copies across windows (leak probe 0.0).
* Training rows whose label is unknown at the prediction point: covered by the gap.

**Findings, ranked**

1. (Note) The newest window's higher positive rate (10.3%; its last 40th 13.9%) is a label shift not carried by the
   features or the ID gaps, not a file-end cut; harmless to ROC AUC. Remedy: one sentence in the splits comment.
2. (Note) The ID order is credible as time at months (a single cholinesterase reporting step at rank ~5,150, slow
   drift in missing patterns, the Table 2 check) but carries a local label structure at a few rows (adjacent positives
   3.3x, lag 3 0.3x). The split's window and gap scale makes the local structure harmless; `Time: Inferred` and the
   splits comment's "what would overturn it" stand. Could add the reporting-step location as further evidence.
3. (Info) Forward equals random training on every shipped window (mean +0.0015), so the temporal reading changes no
   score; it fixes the label and costs 4 splits against the IID count of 9.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

**Domain practitioner: bacteremia_vienna (second round, fresh panel)**

Role: the infectious-disease physician or clinical microbiologist who would run a lab-IT rule-out flag on blood culture requests at Vienna General Hospital.

**Verdict**

Fit: **approximate**, and I agree with that label. The inputs are the routine labs drawn with the culture request and the label is the culture's result. That is the paper's own automated lab-only tool (USE-1, USE-3). Two gaps keep it from direct: the label definition is unverified (which request of a patient gives the row, and whether the label covers the stay; USE-5, USE-8), and the cohort excludes results the tool would meet. **Ship as built.**

Metric: **partly** scores my decision. I would still keep `roc_auc` (reasons under 5).

**Findings, ranked by how much they change the task**

1. **The shipped task reproduces the paper's clinical result (new evidence).** I fit the paper's cut-off rule on the training side's 5-fold out-of-fold predictions: flag a patient as low risk while the cumulative bacteremia rate among the flagged stays at or below 1%. I then applied that cut-off to each shipped test window. LightGBM flags 10.6% to 18.3% of patients (mean 12.8%), with 0 to 3 missed positives per window and a low-risk bacteremia rate of 0 to 1.2%. The paper says its tool would "safely reduce 12-16% of blood culture sampling" (validation: 16% flagged with 2 false negatives, 12% with 3). On the decision I act on, the task as shipped behaves like the published one.

2. **The decision-level score is too coarse to rank models; ROC AUC is the workable choice.** Per window, the number of missed positives is 0 to 3 out of 98 to 150 positives. The flagged share swings for the same model class: regularised logistic regression on all features flags 11.1%, 10.8%, 10.0%, 6.8% and then 0.07% (1 patient) in the newest window. Specificity at 98% sensitivity is decided by 2 or 3 positives. The model that is best on the decision (most flagged at ≤1%) matches the best by ROC AUC in 2 of 5 windows, and the disagreement is driven by how well the cut-off transfers, not by ranking quality. Under MET-10 (resolution on our folds), a threshold or top-tail metric would mostly measure noise. The paper chose its models by ROC AUC (DeLong and Hanley-McNeil tests; MET-5), and its 1% post-test cut-off is an operating point refit per model, not a fixed threshold (MET-6, MET-7 do not apply). ROC AUC ranks the whole range while I act only in the low-score tail, which is why the answer is "partly" (MET-1). There is no better metric at this size. A secondary `log_loss` would reward the calibration that a probability cut-off needs, but I do not propose it as a change.

| model (mean of 5 windows) | ROC AUC | flagged share at ≤1% | missed positives per window | spec. at 98% sens. | Brier |
|---|---|---|---|---|---|
| LightGBM | 0.787 | 12.8% | 1.4 | 0.212 | 0.0650 |
| logistic regression, all features + missing indicators | 0.778 | 7.7% | 0.6 | 0.178 | 0.0659 |
| logistic regression, 8 markers | 0.732 | 0.6% | 0.2 | 0.110 | 0.0692 |

3. **Inputs: what I would have and what is missing (USE-3, USE-6).** At the request I have every shipped lab, and the missing pattern of the order set is part of my request, so keeping it as missing values is right. I would always also have temperature and vital signs, prior antibiotics, a suspected source, central lines, immunosuppression, and in many hospitals procalcitonin. None of these ship. The paper left them out on purpose ("more standardised" lab-only inputs for an automated tool). The task therefore matches the stated tool, not the bedside decision, and the use case says so. This is not a gap against the stated use case, but a clinician would not trust the flag without the clinical picture.

4. **Timing of the action (USE-3).** Blood cultures and routine labs are usually drawn at the same venipuncture, and the labs result about an hour later. A lab-only flag therefore can rarely stop the sampling, which is the paper's wording. It can stop or deprioritise the processing (incubation, work-up). The task_summary's "the culture or its processing may be omitted" covers this. No change needed.

5. **Exclusions by culture result (USE-5, USE-8).** 512 of about 16,500 eligible patients (3.1%) were dropped for contamination, fungi, missing species identification or rare isolates. The deployed tool meets all of them. Clinically, a contaminant counts as a negative for my rule-out, so excluding it shifts the base rate a little. Fungaemia is a true positive the tool would miss, and the data cannot show how often. This is small and already named in `fit_reason`.

6. **One row per patient against one decision per request (USE-11).** I decide per request, and follow-up cultures after a positive one (for example the S. aureus clearance cultures) are a different decision that a rule-out tool should not touch. A first-request row per patient would therefore be the right unit. The ID-gap pattern (fewer kept IDs right after positives) fits dropped repeat requests around bacteremic patients. That is clinically plausible and mildly supports reading the IDs as requests in time order. Which request was kept stays unverifiable, which is the existing reason for the approximate fit.

7. **Test data is what I would face.** The test windows are later patients of the same hospital with an expanding history. That matches a tool deployed after derivation, as in the paper's later-period validation. No objection.

8. **Sex coding cannot be settled clinically, and it does not matter for the task.** The label rate is 8.01% for code "female" and 8.05% for "male". The usual male excess in bacteremia does not show here, so no clinical prior decides which code is which. With no signal in the column, the contested decoding affects only how the column is read, not any model.

**What an expert would change**

Nothing in the definition. Options for the record, not demands: name the missing clinical inputs (vitals, prior antibiotics, procalcitonin) in `known` or the curation notes as a stated scope of the lab-only tool. This is optional, since the use case already says "routine blood tests".

**Sources**

Ratzinger F. et al. 2014, PLoS ONE 9(9):e106765 (inclusion, Figure 1 exclusions, cut-off "set to yield 1% post-test probability", validation low-risk 16%/12% with 2/3 false negatives, "safely reduce 12-16%", ROC AUC with DeLong and Hanley-McNeil). Zenodo 10.5281/zenodo.7554815 (as cited in dataset.py). Rules: use_case.md USE-1, USE-3, USE-5, USE-6, USE-8, USE-11; metrics.md MET-1, MET-5, MET-6, MET-7, MET-10.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Blind review: bacteremia (Vienna General Hospital, Ratzinger et al. 2014)**

Verdict: include, with documentation fixes. The task is real and the label is sound. The data match the public Zenodo/hbiostat release. No leak found. Difficulty is moderate (AUC about 0.78).

Results (HGB = gradient boosting, LR = logistic on log1p labs; single = one-feature AUC):

| split | HGB AUC | LR AUC | HGB AP | neutrophil % | CRP |
|---|---|---|---|---|---|
| temporal, 5 windows x 1,469 (expanding; first one trains on 50%) | 0.783 | 0.789 | 0.280 | 0.691 | 0.613 |
| random 5-fold | 0.775 | 0.775 | 0.265 | 0.686 | 0.596 |
| paper, derivation CV (A2DE) | 0.767 | | | 0.694 | |

- Per window: HGB 0.765-0.811, about 100-150 positives per window. Prevalence 8.0%.
- Telling early from late id_rank: AUC 0.72, mostly from calcium, aPTT, lipase, pancreatic amylase and MCV (assay drift).

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Task gamer: bacteremia_vienna**

**Verdict: not gameable.** No exploit beat the noise floor on any split; no leak in row order, ids, duplicates, repeat patients, recording artefacts or missingness.

**Setup:** 14,691 rows, 8.0% positive; 5 temporal windows of 1,457 test rows, ~60-row gap; the kit's scorer.

**Baseline:** default LightGBM mean AUC 0.769 (0.750–0.786); regularised (400 trees, lr 0.02, 15 leaves, min_child 50, subsampling, L2 5) mean **0.788** (0.786, 0.766, 0.813, 0.793, 0.783) = reference.

**Noise floor:** seeds −0.007..+0.009 per split (−0.003..+0.002 mean); random column −0.005..+0.010 per split (+0.002..+0.004 mean). Gains < ~0.01 per split / 0.004 mean are noise.

| Probe | r0 | r1 | r2 | r3 | r4 | mean | Kind |
|---|---|---|---|---|---|---|---|
| `id_rank` as feature | +.001 | −.005 | −.002 | +.004 | +.010 | +.002 | would-be exploit; null |
| Missing indicators + count | −.004 | +.006 | −.002 | −.004 | +.004 | .000 | legitimate; null |
| Reported % minus recomputed % (5 leukocytes) + sum | −.002 | +.002 | −.001 | −.001 | +.004 | +.001 | legitimate; null |
| 5-NN training labels (repeat patients) | −.004 | −.009 | +.004 | .000 | +.005 | −.001 | would-be exploit; null |
| Nearest training neighbour's label alone | −.30 | −.31 | −.33 | −.34 | −.30 | −.31 | no signal |
| LR, 9 lab features (log) | −.07 | −.04 | −.12 | −.07 | −.07 | −.07 | weaker legitimate |

**Other checks:** id_rank = row position; prevalence flat across deciles (6.7–10.3%); adjacent rows match sex+age in 2.7% (chance). No duplicate feature rows; closest 1% NN pairs ~3,900 rows apart, none positive–positive. Decimal precision: no class difference. Glucose present 9.2% vs 8.0% (adds nothing). Leukocyte % residuals from source, no signal.

**Owner changes:** none for leaks. Seed spread ±0.01 per window (~115 positives): compare methods on the 5-window mean. Nothing in the data shows id_rank is chronological (prevalence and similarity flat) → the temporal split may behave like random; say so if the ID is not a time order.

</details>

<details><summary>Second round 2026-12-12: Precedents</summary>

**Precedent check: bacteremia_vienna (second round, fresh panel)**

Decision register: 7,314 decisions, 108 flags, **no flag names bacteremia_vienna** (17 entries for it: 4 issues, 6 CC lines, 7 assessments).

**Verdict**

The decisions follow their precedents. No decision departs from a rule without a stated reason, and none breaks a
Must. Three things are worth the curator's attention, most important first:

1. **The gap (60 rows) and its sibling ed_uti_urine_culture_prediction (no gap).** The same curator decided these two
   culture-result labels differently on 2026-11-30/12-01. Both choices are defensible under SPLIT-10 (a Should), but
   only ed_uti's rests on a measurement. Item A below.
2. **The sex coding can be settled from the data.** The dictionary is right: code 1 = male. The "contested" note can
   become a finding. Item B below.
3. **`fit_reason` leaves out the inferred time axis.** Every other `Time: Inferred` definition under L-ORDER names it.
   This is a text fix. Item C below.

A smaller open question (no recommendation to change): whether excluding positives with rare species is a selection
that calls for the `Selection Bias` marker. Item D.

**Per decision**

| Decision (date, who) | Rule(s) | Closest precedents | Reading |
|---|---|---|---|
| ID dropped; its gaps carry the label (builder, 11-27) | LEAK-22 | the many row-id drops; california (the index rebuilt when it follows another key) | consistent |
| ID order taken as time, a judgement call (12-01, Andrej, issue 4 B) | SPLIT-22, ORDER.order | diabetes_130_us (encounter number checked against dated outside facts), ed_uti_urine_culture_prediction (visit order rebuilt, ICD-10 switch at the same relative place in both blocks, "agrees ... without proving it", accepted 11-30), wine_quality (judgement call, nothing dated) | consistent. The check uses the paper's dated Table 2, period aggregates (7 of 7 shifts in the same direction, sign test p about 0.008). That is weaker than diabetes_130_us's anchors and ed_uti's ICD switch, and stronger than wine_quality's. The definition calls it a judgement call and says what would overturn it, as SPLIT-22 requires. `Time: Inferred` as ORDER.order requires. |
| Five windows of 1,457 on the newest half (12-01, Andrej, issue 1 B, horizon A) | SPLIT-12, SPLIT-14, SPLIT-15 | ed_uti (9 windows of 5-7 weeks, refit cadence assumed); diabetes_130_us, california (9) | departs from the IID count (9) with a stated reason. The window equals the paper's 5-month validation period (SPLIT-12 names "the competition's own test window"), and SPLIT-15 never shortens the window to reach the count. With a 50% floor, 5 is the most that fit. Shrinking from 1,469 to 1,457 keeps 50.0% (SPLIT-14). The windows tile the whole newest half, so SPLIT-15's preference for spread-out windows has no other option. The warning is accepted with a CC line. |
| Gap 60 rows (~1 week) for the culture result (12-01, Andrej) | SPLIT-10 (Should) | ed_uti: no gap (delay about 130 visits, under 5% of a window; a 200-visit gap measured -0.0003 ROC AUC; pending cultures accepted, dropping the last 150 rows -0.0004) | **pair decided differently; reason partly stated**. See item A. |
| Rank as time key, `time_of="label"` | SPLIT-22, definitions | wine_quality, seismic_bumps, labour_inspection_compliance, fremtpl2, california, ed_uti (all `time_of="label"` on a rebuilt order) | consistent |
| Fit approximate (11-30, Andrej, issue 2 B) | USE-5, USE-8 | diabetes_3, differentiated_thyroid_cancer_recurrence (label definition unverified → approximate) | consistent. However, `fit_reason` names only the label gap, not the reconstructed time axis. See item C. |
| Owner question not sent (11-30, Andrej, issue 3 A) | — | same pattern in the CHANGELOG (college starters, l.294) | consistent. Its sex-coding part is now answered by the data (item B). |
| Sex decoded per dictionary (1 = male) despite the paper's Table 1 | CLEAN-12 | credit_g ("we want the right labels in all cases", Lennart 2026-10-31) | consistent in outcome. The data confirms the dictionary (item B). |
| Missing labs kept as missing (ordering known at the request) | LEAK-13 | LEAK-13 is about class-specific recording conventions. Ordering is a clinical act at the prediction point, not a convention. | consistent |
| Privacy-perturbed values kept with a note | PROV-3 | framingham_heart_study_fhs | consistent |
| 25 impossible values to missing; other extremes kept | CLEAN (impossible values) | usual practice | consistent |
| Shares kept as the owner rebuilt them | CLEAN, minimal preprocessing | — | consistent. The basophil share's lost signal is noted. |
| Metric ROC AUC from the source | MET-5, MET-6, MET-8 | danish_ed_triage_30day_mortality (log loss from context: triage acts on absolute risk bands, 11-30 Andrej); heart_disease, gusto_i_mi_mortality (log loss where the source scores calibration) | consistent, with a reason that sets it apart. The paper compares models by AUC deliberately (DeLong, paired t-tests) and fits its 1% post-test cut-off per model on the derivation folds. A ranking therefore serves the decision, and no calibration criterion is in the source. |
| No `Selection Bias` marker for the cultured cohort | selection.md "No marker when" | ed_uti (Lennart 12-01: the culture selection is how the label exists → no marker) | consistent for the cohort itself. The rare-species exclusion is a separate question (item D). |
| Verdict ship (12-01, Andrej) | — | ed_uti ship (12-01) | consistent |

Rules changed since the decisions: 78f67f23 (`label_known_by="train_end"`) applies to snapshot gaps,
not to a label delay, so it does not apply here. 1a3823cb (SPLIT-28) concerns regression with unseen groups, so it
does not apply either. TP-11: the paper reports 0.767 (derivation CV) and 0.800 (validation); the windows give
0.765-0.814 (mean 0.788), in line.

**A. One delay, two gaps (bacteremia_vienna and ed_uti_urine_culture_prediction)**

Should the 60-row gap stay, given that its closest sibling, a culture result decided by the same curator a day
earlier, ships without a gap on a measurement?

**Problem:**
- Both labels are a culture result that returns after the prediction point: bacteremia in 1-5 days, ed_uti in 24-48
  h. Both splits use windows on a rebuilt order counted in rows.
- ed_uti (splits_comment): "No gap: ... about 130 visits, under 5% of a window, and the outcome horizon is fixed
  (SPLIT-10); a 200-visit gap ... changes the ROC AUC by -0.0003". bacteremia: a gap of 60 rows (4.1% of a 1,457-row
  window). The definition estimates the delay at 10 to 45 rows, so 60 sits above the range it gives itself. The effect
  of the gap was not measured.
- SPLIT-10 (Should): "the measurements decide, also where the source or the context documents late labels". "No gap
  is needed where ... a fixed outcome horizon ... removes the selection by the outcome". A culture is read to a fixed
  incubation end, so it has a fixed horizon like ed_uti's.
- The gap has a cost. It is the reason the windows shrank from the chosen 1,469 rows (tenths of the rank) to 1,457.
- Context, not on main: a draft rule change amends SPLIT-10 to a Must ("train as deployed: gap = the target's delay"). If
  that lands, bacteremia's gap fits the rule and ed_uti's does not.

| Option | Pro | Con |
|---|---|---|
| a. Keep the 60-row gap; write the fact that sets it apart (a longer delay: up to 5 days against 48 h, and a rank with no calendar, so the gap is padded) and the measured effect of 0 vs 60 rows | follows the documented delay; matches the pending SPLIT-10 amendment; no rebuild | the pair stays split on a Should |
| b. Drop the gap as ed_uti did, if a measurement shows no shortcut (as ed_uti's -0.0003); windows back to 1,469 | like cases decided alike under today's SPLIT-10; the curator's first choice of tenths | rebuild; reversed if the draft Must lands |
| c. Leave both as they are and decide the pair together when the draft SPLIT-10 lands | one decision for both | the inconsistency ships in the meantime |

Recommendation: (a). It is the cheapest, it agrees with the direction SPLIT-10 is moving, and the longer delay is a
real difference. The note should carry the measured effect, as ed_uti's does.
Rules: SPLIT-10, SPLIT-12, SPLIT-14.

**B. The sex coding is settled by the data**

Raw file, medians by code:

| Lab | code 1 | code 2 |
|---|---|---|
| creatinine mg/dl | 1.08 | 0.88 |
| uric acid mg/dl | 5.4 | 4.5 |
| haemoglobin g/dl | 11.7 | 11.2 |
| haematocrit % | 34.9 | 33.7 |
| creatine kinase U/L | 96 | 63 |
| GGT U/L | 57 | 40 |

Every sex-dimorphic marker is higher in code 1. Code 1 is therefore male, as the owner's dictionary says. The paper's
Table 1 (58.06% female, the share of code 1) would then label the sexes the other way round. The decoding stands.
Under CLEAN-12 and the credit_g precedent ("the right labels in all cases"), the note "Contested ... we keep the owner's
dictionary" can say that the labs confirm the dictionary. The owner question then has only the row rule and the ID
numbering left.

**C. `fit_reason` omits the inferred time axis**

USE-8 lists "a reconstructed time axis" as an approximate gap. Every other L-ORDER definition on a rebuilt order names
it in `fit_reason`: ed_uti ("The visit order is rebuilt, not dated"), california, fremtpl2, seismic_bumps,
labour_inspection_compliance, and even the direct ones (wine_quality: "the time order is inferred from the file, not
dated"; diabetes_130_us). bacteremia's `fit_reason` names only the label gap. The notes and `split` carry the inference,
so this is a text fix: add "the windows follow the ID order, taken as the order of requests, not dated". There is no
decision to reopen.

**D. Rare-species exclusion (question, no departure shown)**

The paper excluded contaminated cultures, fungi, isolates without a species and species under 0.15% frequency, about 3%
of patients by their culture result (`fit_reason`). Dropping contaminants and unspeciated isolates resembles
sdss_dr17_star_galaxy_quasar (USE-5: the source drops labels it marks unreliable; kept). Dropping true positives with a
rare pathogen resembles "only typical or confirmed cases" (sarcoma, `Selection Bias`). The fit is already approximate,
so only the marker is at stake. The release does not show how many of the 3% are rare-species positives, so it cannot
be measured. I recommend no change unless the curator reads the rare-species part as a typical-cases selection, in
which case the marker is added with the fit unchanged. Rules: selection.md (Selection bias), USE-5, USE-8.

**Not found**

No drift within the curator's own decisions (the register shows no flag). No third exception of a kind that would
call for an amendment. No departure from a Must.

</details>
