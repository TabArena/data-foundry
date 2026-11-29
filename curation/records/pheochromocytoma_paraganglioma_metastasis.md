---
unique_name: pheochromocytoma_paraganglioma_metastasis
name: Metastatic pheochromocytoma and paraganglioma (Pamporaki et al. 2023, Zenodo 7749613)
checked_by:
- Andrej
suggestion: 'Yes'
priority: 3
decision_markers:
- Class-dependent Recording
tags:
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
original_source: Other
year: '2023'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://doi.org/10.5281/zenodo.7749613
- https://www.nature.com/articles/s41467-024-45879-8
- https://doi.org/10.1186/s12911-026-03654-3
- https://doi.org/10.1016/S2589-7500(23)00094-8
v2_path: datasets/_dev/tabarena-v0pt2/pheochromocytoma_paraganglioma_metastasis/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**AI summary:**

**Screening (AI, 2026-11-25):** `TBD -> Yes`, priority 3: real, documented cohorts of pheochromocytoma and paraganglioma patients (Pamporaki et al. 2023, Lancet Digit Health; Zenodo, CC BY 4.0), 788 patients, nine preoperative clinical and biochemical features plus SDHB status, target metastatic disease; a small but clean clinical task with a stated preoperative use case and two cohorts.
- Source: Pamporaki, Berends, Filippatos, Prodanov, Meuter, Prejbisz et al., "Prediction of metastatic pheochromocytoma and paraganglioma: a machine learning modelling study using data from a cross-sectional cohort", Lancet Digit Health 5:e551-e559 (2023), doi 10.1016/S2589-7500(23)00094-8 (read from PMC10565306); data: Zenodo 10.5281/zenodo.7749613, `DataZonodo.xlsx`, published 2023-03-19, CC BY 4.0 ("The data generated in this study are available in the online platform (zenodo...)", Data availability). As published (previewed): one sheet, 788 patients x 40 columns: `Patient ID`, `Internal Testing (IT)/External Validatio (EV)` (493 IT, 295 EV), sex, age at diagnosis of first tumour, `Predictions for metastatic disease` (EV only: the prospective methoxytyramine call, values NO / YES-possible / YES-moderate / YES-strong / "false negative"), plasma normetanephrine, metanephrine and methoxytyramine, previous history of PPGL, adrenal or extra-adrenal location, `Presence of SDHB` (NO 596, YES 112, "not tested" 80), tumour category (single, bilateral, multifocal), spherical tumour volume, target `Metastatic YES/NO` (IT 166 of 493, EV 57 of 295), then 24 columns of the 12 specialists' risk calls without and with SDHB. Contrary to the data scout's note, the external validation cohort (295 PMT patients) is in the file: "The best candidate ML models were then externally validated using the dataset of 295 patients with PPGL who were enrolled in the PMT-trial ... These included the 267 patients with positive test results and another 28 with negative test results" (Methods).
- Use case: "these models allow for predictions at first diagnosis of PPGL by utilizing clinical features routinely and preoperatively available"; "identifying patients with low probabilities of metastases, who may then be excluded from intensive, long-term and costly follow-up programs, our ML models provide justification for preoperative functional imaging and extensive follow-up in patients with high probability of metastases" (Discussion). Actor: an endocrinologist at first diagnosis, deciding functional imaging and follow-up intensity; fit direct. Collection: patients enrolled over years in the NIH protocol 00-CH-0093, the PRESCRIPT trial and the prospective PMT trial (Germany, Poland, the Netherlands), no date per row (`Samples: Over Time`, `Time: Lost`); metastases are "the presence of metastases in tissues distant from the primary tumor" found at diagnosis or during follow-up of varying length (`Target: Varying Delay`; "The shorter duration of follow-up among patients without compared to those with metastases in the prospective PMT cohort"); type Clinical Study.
- Split: leaf [L-PLACE.random] (Random · `ForcedIIDFromGrouped`, the transfer untested) because [CLI.meets] the source's use is at other centres (it trains on NIH and PRESCRIPT patients and validates on the PMT cohort), [PLACE.several] the release holds two cohorts (the IT/EV column), short of the enough-groups check, with no centre or country column, [PLACE.units] one row per patient. Open: whether to ship the source's IT-to-EV split as a recorded departure (Arasteh kept it; Shaktah drew a random split); prevalence differs by cohort (34% against 19%).
- Siblings and duplicates: none among `curation/records/` (grep pheochromocytoma, paraganglioma, Pamporaki, methoxytyramine). Arasteh et al. 2024 used the same file with "the same (training and test) dataset distribution as the original study" (Results, "Metastatic disease"), 493 and 295 patients; Shaktah et al. 2026 read a CSV of the sheet, dropped only `Predictions for metastatic disease`, the target text and the ID, and split at random (`TabPFN_MetDis_CPU.py`, `KeepSplit = False`), and its script drops neither the IT/EV flag nor the 24 specialist-prediction columns (whether a shared helper does was not checked). Both are copies (PROV-4, PROV-8): /add-dataset starts from the Zenodo file. External collections: Arasteh et al. 2024; Shaktah et al. 2026.
- Better data: none found (data scout, 2026-11-25: Zenodo, figshare, the TU Dresden research portal, the web). Later work is imaging-based (CT radiomics, Insights Imaging 2025) or molecular (figshare 25792479, 79 SDHB patients, multi-omic), not the same task.
- Papers and pages: Pamporaki et al. 2023 (ensemble tree classifier AUC 0.942 on the external cohort against 0.815 for the best specialist); Arasteh et al. 2024 (GBM 0.949, re-implemented AdaBoost 0.951); Shaktah et al. 2026 (CatBoost 0.934, LR 0.928, TabPFN 0.918).
- Metric: the paper reports AUC, MCC and balanced accuracy ("The best performing ENS model, which had an AUC of 0.942 ..., an MCC of 0.851 and a balanced accuracy of 88%", Results) and chose the final model on "the best MCC and balanced accuracy metrics" (Discussion), threshold metrics at no threshold fixed by a decision: several reported, so the fallback `roc_auc` (MET-5, MET-6); inputs none.
- Risks for /add-dataset: drop `Predictions for metastatic disease` (EV only; its "false negative" value is written with hindsight) and the 24 specialist columns (LEAK-10; they are the paper's comparators); `Presence of SDHB` is "often not available at initial diagnosis" (Discussion) and "not tested" for 80 patients: keep as the paper's ten-feature variant or drop for the nine-feature one, a USE-3 call; `Previous history of PPGLs` marks recurrent patients, more common in the training cohort; outcome ascertainment shorter in the prospective cohort (label noise towards "no"); size 788 (TP-5 is fine at 223 positives).
- Priority: gap 0 (medical, binary), use case + (named actor and decision, direct), source + (Lancet Digit Health, CC BY deposit), shape 0 (788 patients, 10 features), no risk point (the leaky columns are named and droppable).

Candidate from Shaktah et al. 2026, "Established machine learning matches tabular foundation models in clinical predictions", BMC Med Inform Decis Mak 26:364 (https://doi.org/10.1186/s12911-026-03654-3), one of its twelve binary clinical tasks.

CC (2026-11-25, Andrej): accepted for adding in the screening review (issues 1 A (SDHB kept, "not tested" its own value) and 2 A (repeated 3-fold CV on all 788 patients)).

**Assessment (AI, 2026-11-25):** `Class-dependent Recording`: 14 patients, all metastatic and all in the earlier cohorts, carry plasma values with decimals (methoxytyramine 8.35 and 16.70 pg/mL, 0.05 and 0.1 nmol/L converted); every other value is a whole number. The format alone scores ROC AUC 0.531; the definition rounds the three plasma values to whole pg/mL, which leaves the models unchanged (random forest 0.9445 either way). Tumour volume is missing for 29 of 223 metastatic patients against 7 of 565 others (indicator alone 0.559), kept as published: median-filling moves no model by more than 0.001. Correction to the screening: the paper's best model (ENS, AUC 0.942) does not use SDHB status; the ENS model with it scores 0.940 (Results).

**Assessment (AI, 2026-11-25):** review panel (full): ship after changes, made (fit approximate, ROC AUC declared as the paper's metric, cohort a provenance column, three notes reworded, paired risk-count comparison: models ahead on 30 of 30 splits by +0.033 to +0.044); disputed: none; for the curator: issue 3 (USE-3, USE-11: the 221 patients with an earlier tumour). Priority 3: gap 0, use case + (named actor and decision, approximate fit), source + (paper and CC BY deposit), shape 0 (788 patients, 10 features), risk 0 (no leak; the open recurrent-patient question).

CC (2026-11-26, Andrej): issue 3 A: every patient kept, the use case reworded to presentation with a first or a recurrent tumour; the probable double entry (IDs 468 and 475) kept with a note. Verdict: ship.

CC (2026-11-26, Andrej): the declared metric (ROC AUC, the source's: Pamporaki et al. select models by AUC) is checked and stays as declared.

CC (2026-11-26, Andrej): the declared split (random, 10x3 folds, `ForcedIIDFromTemporal` and `ForcedIIDFromGrouped`) is checked and stays as declared.

CC (2026-11-29, Lennart): issue 4 B ("Option B: Keep only the 567 first presentations."): the 221 patients who came in with an earlier tumour and the earlier-tumour column are dropped, and the use case is back at the source's own moment, the first diagnosis. This reverses issue 3 A (2026-11-26, Andrej): the paper's appendix counts metastases from the first tumour on and drew plasma at presentations "with primary, recurrent and/or metastatic PPGL", so a recurrent patient's label can predate the presentation the row stands for (at least 19 of the 156 recurrent positives), and the training cohorts come mainly from a referral centre for recurrent and metastatic disease.

CC (2026-11-29, Lennart): issue 5 A ("Option A: Apply the bundle."): age rounded to whole years (the converted rows' last mark), tumour category "S" decoded as "solitary", the metric's reference extended to the final pick by MCC and balanced accuracy among five tied ENS models, the risk count at the field's 5 cm cutoff, and the volume, time basis, group basis, double-entry and cohort notes corrected.

CC (2026-11-29, Lennart): issue 7 A ("As implemented (A)."): the split stays random under `ForcedIIDFromTemporal`, not `AssumedStationaryRelation`; the facts for a stable relation (tumour biology, the cross-cohort score) and against it (assays, routine germline testing, imaging and referral) are written into the time basis.

**Assessment (AI, 2026-11-29):** review panel (full, second review): ship after changes (mediator); disputed: USE-1, USE-3, USE-5 and the concern behind SEL-7 (the 221 recurrent patients, issue 4), LEAK-10 and LEAK-6 (the missing tumour volume, issue 6), SPLIT-32 (the forced time tag, issue 7); for the curator: issues 4-7. Applied after Lennart's decisions of 2026-11-29: 567 first presentations, 67 metastatic (12%; 346 with 50 in the training cohorts, 221 with 17 in the PMT trial), nine features, 20 x 3 folds (22-23 positives per test fold); dataset check 0 errors, 0 warnings; the task probe flags nothing (linear 0.912, random forest 0.897, LightGBM 0.885; location, the best single feature, 0.774). The four-factor risk count with the field's cutoffs (Eisenhofer et al. 2012) scores ROC AUC 0.900 on the 60 shipped splits; logistic regression on logged plasma values gains +0.023 (SE 0.001, ahead on 56 of 60), a random forest +0.0005 (33 of 60), LightGBM -0.015 (19 of 60), and more regularised trees +0.011 to +0.014 (47 and 48 of 60): whether that keeps the task is open as issue 8. Issue 6 is moot under 4 B (volume missing for 2 of 67 metastatic first presentations against 5 of 500, p = 0.20). Five of the 14 converted-plasma rows remain, all metastatic and all with whole-year ages; their plasma format alone scores 0.537, and rounding plasma and age moves no model by more than 0.0012. Cohort: the features tell it at 0.71-0.73, the flag gains -0.0001 to +0.0024 by model, and trained on the training cohorts' first presentations models score 0.91-0.95 on the PMT trial's (95% CI about ±0.04 to ±0.07). Corrections, nothing deleted: the screening's "NIH protocol 00-CH-0093, the PRESCRIPT trial" holds, its source the Zenodo description, not the paper; issue 3's background "metastatic in 71% of cases against 12%" is pooled over both cohorts (PMT trial: 54% against 8%); round 1's reading that Table 2 contradicts the Discussion's final pick by MCC and balanced accuracy is retracted (Table 2 compares the best model of each algorithm; the final model was picked among five ENS models, Supplementary Table 4). Priority 3: gap 0, use case + (the source names the endocrinologist and the decision at the first diagnosis; fit approximate), source + (paper, appendix and CC BY deposit), shape 0 (567 patients, 9 features), risk 0 (no leak; issue 8 is a value call, recommended keep).

CC (2026-11-29, Lennart): the declared split (random, 20x3 folds over the 567 first presentations, `ForcedIIDFromTemporal` and `ForcedIIDFromGrouped`) is checked and stays as declared; it replaces the 10x3 folds of 2026-11-26, as issue 4 B leaves fewer rows (the regime, the stratification on the outcome and the time and group bases are unchanged).

CC (2026-11-29, Lennart): issue 8 A ("As implemented (A)."): the 567 first presentations are kept on step 2 of TP-4; the gain over the field's four-factor count (logistic regression +0.023 on 56 of 60 splits, regularised trees +0.011 to +0.014) matters for the imaging and follow-up decision.

**Assessment (AI, 2026-11-29):** the keep follows the TP-4 precedents: deafness_gene_carrier_hearing_loss kept at +0.013 over the field's reading outside its selection-shaped groups (21 of 30 splits); sepsis_survival_minimal_clinical_records retired at about +0.001 with the methods within 0.0015; audiology_diagnosis retired where the rule beat every method. Here the methods spread from 0.885 to 0.923 against the count's 0.900.

## Review

**Outcome:** added. 567 patients of Pamporaki et al. 2023 (Zenodo 7749613) at the first diagnosis of a pheochromocytoma or paraganglioma, the source's own moment: metastatic disease (67, 12%) from nine preoperative features, repeated 3-fold cross-validation on random patients (20 x 3; issues 1 and 2). Andrej kept all 788 patients on 2026-11-26 (issue 3). A second review (2026-11-29, a full panel) read the paper's appendix, which counts metastases from the first tumour on, and Lennart then dropped the 221 patients who came in with an earlier tumour (issue 4), applied the agreed fixes, among them age rounded to whole years (issue 5), and kept the forced time tag with its reasons written down (issue 7); the volume question fell away with the recurrent patients (issue 6). Valid: no leak found, and the task probe flags nothing. Value: against the field's untrained risk count (ROC AUC 0.900), logistic regression gains +0.023 and is ahead on 56 of 60 splits, while a default random forest and LightGBM match or trail it (+0.0005 and -0.015) and more regularised trees gain +0.011 to +0.014. Whether that gain keeps the task is open (issue 8); the AI recommends keeping it.

**Main points:** Keep the first-presentation task, where of the three default models only logistic regression clearly beats the field's risk count, or retire it as trivial (issue 8)?

**Issues for Andrej (1-3) and Lennart (4-8):**


1. **Keep SDHB status as a feature?**

   * **Problem:**
     - The paper's best model uses ten features with SDHB, but the Discussion calls SDHB "often not available at initial diagnosis", the prediction point of the use case[^use3].
     - 80 of 788 patients are "not tested"; the paper also reports a nine-feature model without it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep SDHB, with "not tested" as its own value (implemented) | the paper's ten-feature model | the source's main task; "not tested" is what the endocrinologist knows | SDHB known for most patients here, more than at a first visit |
     | B | Drop SDHB | the paper's nine-feature model | holds only what every first visit has | weaker than the source's main model |

   * **Recommendation:** A: the test is ordered at diagnosis in the source's centres, and "not tested" keeps the missing case honest. **Decision:** A or B?

   **Andrej (2026-11-25, ok):** As implemented (A).

   **Resolved (2026-11-25, Andrej):** A: SDHB status stays a feature, with "not tested" as its own value.

   [^use3]: **USE-3** (Must): name the prediction point: when the model is used and what is known then. A value that did not exist at that point is a leak.

2. **Random split, or the source's internal-to-external split?**

   * **Problem:**
     - The release holds two cohorts (493 internal, 295 external, metastatic 34% and 19%) and no centre column, so the split tree reaches a forced random leaf[^split36].
     - Arasteh's 2024 benchmark kept the source's split, and Shaktah's drew a random one.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Repeated 3-fold cross-validation on all 788 (implemented) | the forced random leaf; the cohort flag is no feature | varied training sides; uses every patient | transfer to a new centre untested |
     | B | The source's split as a recorded departure | train on 493, test on 295 | the source's validation; tests transfer to the prospective cohort | one training side only; 57 test positives |

   * **Recommendation:** A: a single fixed split gives one training side, and two cohorts are too few groups to test transfer. **Decision:** A or B?

   **Andrej (2026-11-25, ok):** As implemented (A).

   **Resolved (2026-11-25, Andrej):** A: repeated 3-fold cross-validation on all 788 patients; the cohort flag is no feature.

   [^split36]: **SPLIT-36** (Should): a definition's split is decided by walking the split decision tree; a forced leaf is for the curator to look at.
   [^source]: Source task before our own: the source's own task and split are tested first and preferred when valid.

3. **Keep the 221 patients who came in with an earlier tumour?**

   * **Problem:**
     - The prediction point is "at first diagnosis, before surgery", but 221 of 788 patients have `previous_ppgl` = Yes (a recurrence or a new tumour), and they hold 156 of the 223 metastatic patients[^use3].
     - For them, age, location and volume describe the first tumour while the plasma values come from the later presentation, so one row mixes two moments.
     - Whether their metastases were already known when they entered the study cannot be checked from the release or the paper's main text.
   * **Background:** in the prospective trial, recurrent patients more often have all three plasma values below the reference limits (adrenal 13% against 2% of first-tumour patients, extra-adrenal 52% against 21%), and they are metastatic in 71% of cases against 12%.
   * **Effect on the task:** the score on all patients overstates the score at a true first diagnosis by about 0.05 ROC AUC (higher is better); the first two rows are the task gamer's tuned model on the 30 shipped splits, and the third covers several models.

     | Test rows | ROC AUC |
     |---|---|
     | all patients | 0.938 |
     | first-tumour patients only | 0.886 |
     | trained and tested on first-tumour patients only | 0.87-0.92 |

   * **Consistency:** A follows the source, whose own task includes these patients[^source]; B follows the closest precedent, which keeps only the row at the use case's moment (breast_cancer_prediction, each woman's earliest exam)[^use11].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep all rows and reword the use case (implemented) | rows, the approximate fit and the first-tumour note as now; still to do: `use_case`, `row` and `known` reworded from "at first diagnosis" to "at presentation with a first or a recurrent tumour" | the source's task and all 223 positives; the plasma values are known at that presentation | part of the recurrent positives may have been known at entry |
     | B | Keep only the 567 first-tumour patients | `previous_ppgl` dropped with the rows | the use case as stated; no label possibly known at entry | 67 positives, about 22 per test fold; departs from the source's task |

   * **Recommendation:** A: it keeps the source's task and all 223 positives, and once reworded, every row's features are known at its prediction point; choose B if you hold that these patients typically entered with their metastases already known. The advocate and the critic both land here; the paper's Supplementary Methods or the authors would settle that fact. **Decision:** A or B?

   **Notes for the AI:** On A: reword `use_case`, `row`, `known` and `fit_reason` as option A says; add the distinguishing fact (metastases found by imaging, the plasma values known at the recurrence) to SEL-7's Cases. On B: filter `previous_ppgl == "No"` in `_clean`, drop the column, update the counts in every note, re-run `dataset check` and the task probe on the cluster.

   **Andrej (2026-11-26, discuss):** Can we identify whether the same patients occur multiple times?

   **Answer (AI, 2026-11-26):** one patient is probably entered twice within the earlier cohorts; no patient is found in both cohorts.

   * **Problem:**
     - The release has no patient key, but a patient's sex, age at the first tumour, location, SDHB status, tumour category and first-tumour volume stay the same at every enrolment, so a repeat must match on all six.
     - The 47 cross-cohort pairs the split audit counted match on sex, age, location, SDHB and category only, and every one of them differs in tumour volume.
   * **Experiments:** pairs of rows in the raw file (788 patients; the 36 without a volume left out of the six-field match).

     | Match | Pairs | Across the two cohorts | Same label | Expected by chance |
     |---|---|---|---|---|
     | all six fields exact | 1 | 0 | 1 | 0.13 (age and volume shuffled within sex and location, 200 draws) |
     | five fields, volume left out | 85 | 47 | 64 | not computed |
     | same sex and location, age within 0.1 year, volume within 1% | 0 | 0 | 0 | |

   * **Background:** the one pair (rows 468 and 475 of the earlier cohorts): men aged 54.9, bilateral adrenal tumours of volume 159.5 (no other row has it), no earlier tumour, both not metastatic; their plasma values differ, and row 475's metanephrine equals its normetanephrine (537 and 537), which looks like an entry error.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep both rows, with a note (implemented: rows kept, no note yet) | a note naming the pair | no guess about which row is right | one patient may sit on both sides of a fold, with the same label |
     | b | Drop row 475 | one row fewer | no repeated patient; drops the row with the likely entry error | an inference from six matching fields, not a patient key |

   * **Recommendation:** a: one pair of 788 with the same label cannot move a score, and the release cannot confirm it is one person; this does not change issue 3's A or B. **Decision:** a or b?

   **Andrej (2026-11-26, discuss):** I choose keep all rows and reword the use case + a note naming the pair.

   **Resolved (2026-11-26, Andrej):** A, with answer a: all 788 patients kept; `use_case`, `row` and `known` reworded from "at first diagnosis" to "at presentation with a first or a recurrent tumour", the first-tumour score kept in a note; the probable double entry (raw patient IDs 468 and 475) kept, with a note naming it.

   [^use3]: **USE-3** (Must): name the prediction point: when the model is used and what is known then. A value that did not exist at that point is a leak.
   [^use11]: **USE-11** (Must): when the use case is the first event of each entity, one row per entity; take one row per entity only when the use case is that row.
   [^source]: Source task before our own: the source's own task and split are tested first and preferred when valid.

4. **Keep the 221 patients who came in with an earlier tumour, now that the paper's appendix is read? (second review)**

   * **Problem:**
     - Round 1 kept all 788 patients, among them the 221 who came in with a recurrence or a new tumour (156 of the 223 metastatic), and moved the moment of prediction from the source's first diagnosis to "presentation with a first or a recurrent tumour"[^p4r1].
     - The paper's appendix, which round 1 could not reach, counts metastases from the first tumour on and says plasma was drawn when patients "presented with primary, recurrent and/or metastatic PPGL", so a recurrent patient's label can include metastases already found when the row's blood was drawn, a label partly known at the moment of prediction[^p4use].
     - Between 19 (if their recurrence came more than a year after the first tumour) and all 156 recurrent metastatic patients may be such cases, at most 70% of all metastatic patients, and the file has no dates to tell which.
   * **Background:** the earlier cohorts (493 patients, 116 of the 156 recurrent metastatic ones) come "mainly from the NIH, a tertiary referral center that specializes in patients with recurrent and metastatic PPGL" (appendix p 7). A predecessor paper on the NIH series says of its patients whose metastases were found after follow-up that "most of these were enrolled with established metastases or suspected recurrent disease" (Eisenhofer et al. 2012; the overlap with this cohort is likely, not proven). In the PMT trial the investigators recorded their own risk call at entry for 55 of its 74 recurrent patients, so there a recurrent visit was a real moment of prediction. The guideline already orders functional imaging for recurrent disease, as it does for large and extra-adrenal first tumours (Endocrine Society 2014), so for these patients the prediction mostly sets how long follow-up lasts. The use case still ends "(the source's stated use)", though the source states its use "at initial tumor diagnosis": A drops the phrase, and B makes it true again. The lower bound of 19 is the appendix's count of metastases found within a year of the first tumour, less the file's metastatic first-tumour patients:

     | Cohort | Metastatic | Metastases within a year of the first tumour (appendix) | Metastatic first-tumour patients (file) | Recurrent patients with such metastases |
     |---|---|---|---|---|
     | earlier cohorts | 166 | 63 | 50 | 13-63 |
     | PMT trial | 57 | 23 | 17 | 6-23 |
     | both | 223 | 86 | 67 | 19-86 |

   * **Effect on the task:** ROC AUC is the share of (metastatic, non-metastatic) patient pairs a model ranks the right way round. Under A, 62% of those pairs set a recurrent metastatic patient against a first-tumour patient without metastases, which the earlier-tumour flag alone ranks correctly. So the score rewards a distinction the endocrinologist already knows, and part of it may rest on labels already known. Under B the score measures the source's own moment, but only logistic regression clearly beats the untrained count (table).
   * **Experiments:** ROC AUC (higher is better) on the 30 shipped splits, and on 20 x 3 folds for the first presentations alone; the count is the untrained five-factor risk count with the field's cutoffs (5 cm, 0.2 nmol/L).

     | Rows | Logistic regression | Random forest | LightGBM | Count |
     |---|---|---|---|---|
     | all 788 (A) | 0.950 | 0.943 | 0.941 | 0.912 |
     | first presentations, trained on all | 0.913 | 0.905 | 0.893 | |
     | first presentations only (B) | 0.920 | 0.902 | 0.883 | 0.900 |
     | A: gain over the count, splits ahead of 30 | +0.036, 30 | +0.032, 30 | +0.030, 30 | |
     | B: gain over the count, splits ahead of 60 | +0.020, 51 | +0.002, 32 | -0.017, 14 | |

   * **Consistency:** A follows differentiated_thyroid_cancer_recurrence, which kept 34 of 108 positives that may have had the outcome at staging, with the score without them in a note[^p4thy]; The mediator sets this case apart from the thyroid one on three facts. The thyroid rows sit at the source's own moment (staging), and these rows at one we chose. The thyroid doubt was whether the label was broader than stated, while here the appendix shows the label counting from before the row. The thyroid test (leaving out as many other top-ranked positives) cannot run with 156 of 223 positives in doubt. B follows wild_type_attr_cardiac_amyloidosis, retired by Andrej on 2026-11-26, the day he kept these patients, because its diagnosis could predate the features[^p4wt]. The reason round 1 recorded for treating this case differently (metastases found by imaging, plasma taken at that presentation) does not hold. The retired case's label also came from a separate test, and plasma timing at a recurrence is shown only for the PMT trial, which holds 40 of the 156 recurrent metastatic patients.
   * **Panel:** for A (advocate, precedent check): a known label is shown only for at least 19 of 156 recurrent metastatic patients, and only if their recurrence came a year or more later; the PMT investigators did predict at recurrent visits; and the thyroid case kept a like doubt. For B (critic, domain practitioner, mediator narrowly): every recurrent row's label counts from the first tumour; the earlier cohorts come mostly from a referral centre for metastatic disease; and the source names only the first diagnosis. The claim, column and split audits find round 1's reasoning weakened, the precedent check finds its outcome holds on precedent, and neither side asks to drop the dataset.
   * **Unknown:** when each recurrent patient's metastases were first found; per-patient dates of the first tumour, the recurrence and the first metastasis, or the authors' count of recurrent patients with metastases documented at entry, would settle it (option C).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep all 788 (implemented), reworded | rows and split as now; still to do: the use case stops calling the moment the source's; the row and fit notes say some patients presented with metastases already found (at least 19), that plasma timing at a recurrence is shown for the PMT trial only, and that for recurrent patients the tumour category counts the later tumours; the fact that sets this case apart from the retired amyloidosis case written into the rule's cases; issue 6 applies | the source's data and all 223 positives; models beat the count on every split; follows the thyroid case | some labels known at the prediction point, share unknown; a moment the source does not name; departs from the retired amyloidosis case |
     | B | Keep only the 567 first presentations | 221 rows and the earlier-tumour column dropped; the use case back to "at first diagnosis"; 20 x 3 folds; the task probe and the paired count re-run before shipping | the source's own moment; drops every row whose label is shown to count from before it; matches the retired case; issue 6 falls away | 67 positives, about 22 per test fold; only logistic regression clearly beats the count; patients who came back with metastases only may remain (0 to 67); departs from Andrej's decision and the thyroid case |
     | C | Ask the authors first | nothing changes until they send the dates of first tumour, recurrence and first metastasis per patient, or their count of recurrent patients with metastases documented at entry; then A or B | decides on the fact | nothing ships until a reply, which may not come |

   * **Recommendation:** B, narrowly: for every recurrent patient the label counts metastases from the first tumour on, before the presentation the row stands for; the earlier cohorts come mostly from a referral centre for metastatic disease; and a problem the definition can fix by dropping rows takes that fix over a note. Choose A if you read the thyroid case as alike despite the three facts above, then with the wording in its row. **Decision:** A, B or C?

   **Notes for the AI:** On A: drop "(the source's stated use)" from `use_case`; `row` names presentations with metastatic disease; `fit_reason` names the at least 19 positives whose metastases may predate their row, that plasma timing at a recurrence is shown for PMT only, and that `tumour_category` counts the later tumours for recurrent rows; rewrite the SEL-7 Cases row in selection.md with the real distinguishing fact (every feature taken at a presentation before surgery, the doubtful rows a named subset, plasma timing shown for PMT only, the thyroid case alike) and record it as the answer to the consistency with wild_type_attr_cardiac_amyloidosis; keep the first-presentation score in a note in the thyroid form; issue 6 applies. On B: filter `previous_ppgl == "No"` in `_clean`, drop the column, set `use_case`, `row` and `known` to the first diagnosis, update every count (567, 67), add a note that a later visit with metastases only may still be coded "No" (0 to 67), re-run `dataset check`, `data-foundry probe task` and the paired count (5 cm cutoff); SPLIT-33 gives 20 x 3; issue 6 is moot. Either way: the decision register reads wild_type_attr_cardiac_amyloidosis issue 3 as `keep`, though it was retired; SEL-7 has now been applied beyond its letter three times (stroke_prediction, wild_type_attr_cardiac_amyloidosis, this dataset), so draft a scope amendment for the curator. Evidence: the round-2 mediator's issue 1, and the round-2 claim and column audits.

   [^p4use]: **USE-3** (Must): name the prediction point, when the model is used and what is known then. **USE-5** (Must): predict what the actor would act on. **USE-1** (Must): a use case is an actor, a moment and a decision. **SEL-7** (Must) by its concern: a label already known at the prediction point is predicted by nobody; its letter covers an answer given in the same interview.
   [^p4thy]: differentiated_thyroid_cancer_recurrence (Lennart, 2026-10-26): kept as the paper's cohort under **LEAK-22** and **LEAK-36** (Must), ROC AUC 0.928 on all test rows against 0.901 without the doubtful patients.
   [^p4wt]: wild_type_attr_cardiac_amyloidosis issue 3 (Andrej, 2026-11-26): retired, `No Good Target / Scientific Discovery`, because no feature could be shown to precede the diagnosis.
   [^p4r1]: Issue 3 A (Andrej, 2026-11-26): all 788 kept, the use case reworded; its recorded reason (metastases found by imaging, plasma taken at that presentation) is the SEL-7 Cases row this issue reopens.

   **Lennart (2026-11-29, change):** Option B: Keep only the 567 first presentations.

   **Resolved (2026-11-29, Lennart):** B, reversing issue 3 A (2026-11-26, Andrej). `_clean` keeps `previous_ppgl == "NO"` and drops the column: 567 patients, 67 metastatic (346 with 50 in the training cohorts, 221 with 17 in the PMT trial), nine features, 20 x 3 folds (22-23 positives per test fold). `use_case`, `row`, `known`, `changes` and `fit_reason` name the first diagnosis, so "(the source's stated use)" is true again; the fit stays approximate for the open label horizon, and `fit_reason` and a note say that a later visit with metastases only may still count as a first presentation (0 to 67 positives; the file cannot tell). A `Dropped` note gives the reason (the appendix's label clock and sampling sentence, the NIH referral pattern) and keeps the scores on all 788 dated; every count in the notes, the decision tables and the time and group bases is measured again on the 567 (the double entry, raw IDs 468 and 475, stays: both are first presentations). `dataset check`: 0 errors, 0 warnings; the task probe flags nothing (linear 0.912, random forest 0.897, LightGBM 0.885). The paired count, re-run, goes to you as issue 8. Not rebuilt.

5. **Apply the fixes both sides of the second review agree on? (second review)**

   * **Problem:**
     - The 14 patients whose plasma values were converted from nmol/L are all metastatic; round 1 rounded those values so they no longer stand out, but 13 of the 14 also have an age in whole years where most others carry a decimal (19 of 152 other metastatic patients of the earlier cohorts), so age still marks them[^p5l13].
     - Four notes misstate the sources: they call the volume a sphere of unknown unit (the appendix gives an ellipsoid in cubic centimetres from recorded diameters), count 10-18 look-alike pairs across the cohorts beyond chance (the count is at chance), put the earlier cohorts before the PMT trial (PRESCRIPT ran 2012-2017, PMT from 2010), and say the double entry's plasma values differ (methoxytyramine is equal).
     - The metric's citation says the source chose models by ROC AUC but leaves out that it took the final one among five tied models by two threshold scores (Matthews correlation and balanced accuracy), and the untrained count used a 4 cm volume cutoff where the field's source gives 5 cm[^p5met].
   * **Experiments:** ROC AUC on the 30 shipped splits; cross-cohort look-alikes: 47 pairs against 43.0 by chance (p = 0.08), labels at chance.

     | Change in ROC AUC | Random forest | LightGBM | Logistic regression |
     |---|---|---|---|
     | a whole-age flag added | +0.0020 (ahead on 21 of 30) | +0.0001 | -0.0002 |
     | age rounded to whole years | -0.0001 | +0.0003 | 0.0000 |
     | gain over the count at 5 cm (0.912; at 4 cm 0.904), splits ahead | +0.032, 30 of 30 | +0.030, 30 of 30 | +0.036, 30 of 30 |

   * **Panel:** the advocate and the critic agree on every item; the mediator adds the 5 cm cutoff and the look-alike share.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Apply the bundle | age rounded to whole years; the tumour category's "S" read as "solitary"; the metric's citation, the count and five notes corrected; the corrections to round 1 added to this record | every note says what the data and the sources show; the converted rows lose their last mark | a new build and checksum |
     | B | Leave as is (implemented) | nothing | no change | refuted notes ship; a recording mark stays |

   * **Recommendation:** A: every item is a correction or a free fix, and only the age rounding changes what a model can learn (it and the "solitary" label give a new checksum). **Decision:** A or B?

   **Notes for the AI:** The bundle (the round-2 mediator's section 3): (1) round `age_at_first_diagnosis` to whole years in `_clean`; reword bullet 6 and decision 1's `why` (drop "removes the format / closes the shortcut", name the age trace and its fix; the double-entry note's age is a raw value). (2) `reference`: "Pamporaki et al. 2023, Methods: candidate and top models selected according to AUC, with consideration of MCC and balanced accuracy; the final model chosen by MCC and balanced accuracy among the five top ENS models (appendix, Supplementary Table 4)". (3) the five-factor count at the field's 5 cm cutoff (Eisenhofer 2012), its note updated (0.912; models +0.030 to +0.036, 30 of 30). (4) the volume note: cm³, an ellipsoid pi/6·x·y·z from at least two recorded diameters, the third the mean of the other two when missing, from imaging and/or pathology records; drop the median-fill sentence ("random forest 0.9445 against 0.9436" does not reproduce) whatever issue 6 decides, since under issue 4 B issue 6 falls away and the refuted number would stay. (5) `tumour_category` "S" decoded as "solitary". (6) `time_basis`: drop "earlier cohorts, then the prospective PMT trial" (PRESCRIPT 2012-2017, PMT from 2010); "enrolled over years at seven centres, no date per patient". (7) `group_basis`: natural look-alikes (LEAK-42 verdict 1), 47 against 43.0 (p = 0.08), labels at chance; 0-0.8% of test rows (mean 0.3%) have a training row equal on the six fixed fields, after the age rounding. (8) the double-entry note: an unconfirmed link rebuilt from the features (one six-field match against 0.13 by chance); normetanephrine and metanephrine differ, methoxytyramine equal; metanephrine equals normetanephrine in 5 rows against 0.8 expected (kept, CLEAN-11); drop "one pair cannot move a score". (9) the cohort note: "about +0.002 (+0.001 to +0.0025 by model)". (10) corrections added to this record, nothing deleted: the screening's "NIH 00-CH-0093, PRESCRIPT" holds, its source the Zenodo description; issue 3's background "71% against 12%" is pooled (PMT: 54% against 8%); round 1's "Table 2 contradicts the Discussion" retracted. (11) optional: `known` says the SDHB result is "usually not available preoperatively at initial tumor diagnosis" (appendix p 17). Then `dataset check` and a CHANGELOG entry.

   [^p5l13]: **LEAK-13** (Must): class-specific recording conventions are harmonised; write every row at the precision of the measured values. **LEAK-6** (Must): a confirmed leak goes even when small.
   [^p5met]: **MET-5** (Should): a paper's metric is the source's only when it is one deliberate choice it ranks, tunes or selects by. **TP-4** (Must): take the rule from the field's sources.

   **Lennart (2026-11-29, change):** Option A: Apply the bundle.

   **Resolved (2026-11-29, Lennart):** A, items (1) to (11) and the round-2 mediator's section 3, measured on the 567 first presentations of issue 4 B. (1) `_clean` rounds `age_at_first_diagnosis` to whole years; 5 of the 14 converted rows remain, all metastatic and all with whole-year ages; their plasma format alone scores 0.537, and rounding plasma and age moves no model by more than 0.0012; bullet 6 and decision 1 name the age trace and its fix, and the double-entry note gives its age as the raw value. (2) The metric's `reference` reads as the notes give it. (3) The count uses the field's 5 cm cutoff; under B it has no earlier-tumour factor (no kept row has one), so it counts four factors and scores 0.900 (results in issue 8). (4) The volume note says cm³, the ellipsoid from at least two recorded diameters, from imaging and/or pathology records; the median-fill sentence is gone. (5) `tumour_category` "S" reads "solitary". (6) `time_basis` drops the order of the cohorts. (7) `group_basis`: natural look-alikes, 25 cross-cohort pairs against 22.9 by chance (p = 0.36), labels at chance; 0-1.1% of test rows (mean 0.5%) have a training row equal on the six fixed fields after the age rounding (the 468/475 pair, and one pair, raw IDs 518 and 553, that whole years make equal). (8) The double-entry note: an unconfirmed link (one six-field match against 0.09 by chance among the 567); normetanephrine and metanephrine differ, methoxytyramine equal; metanephrine equals normetanephrine in 3 rows against 0.4 expected (kept); "one pair cannot move a score" is gone. (9) The cohort note: the flag gains about +0.001 (-0.0001 to +0.0024 by model). (10) The three corrections are in the record's 2026-11-29 Assessment, nothing deleted. (11) `known` quotes the appendix on SDHB. `dataset check`: 0 errors, 0 warnings. Not rebuilt.

6. **If every patient stays (issue 4 A), write the missing tumour volume as a potential leak kept on purpose? (second review)**

   * **Problem:**
     - The tumour volume is missing for 36 patients, and among the recurrent patients its absence goes with metastases even once the other features are taken into account (table), so a model can read part of the outcome off the gap[^p6l10].
     - The source computes volume from at least two recorded diameters of the first tumour, so a gap most likely means those records were not on file for a patient seen later, though it may also be blank because the patient was referred with metastases, the open fact of issue 4.
     - Round 1 kept the gap because filling it with the median moved no model, but that tests what the column is worth, not whether its gaps give the outcome away, and its number does not reproduce.
   * **Effect on the task:** a missing-volume flag adds +0.0006 to +0.0015 ROC AUC, below the spread of a column of random numbers (+0.0018).
   * **Experiments:** volume missing, by earlier tumour and outcome; odds ratio 6.4 for metastases given the other features (p = 0.00014).

     | Patients | Metastatic | Not metastatic | p |
     |---|---|---|---|
     | earlier tumour | 27 of 156 | 2 of 65 | 0.004 |
     | first tumour | 2 of 67 | 5 of 500 | 0.20 |

   * **Consistency:** kick and expresso_churn_prediction dropped fields whose missingness followed the outcome, with gains of +0.066 and more on side fields; the thyroid case kept a small possible leak (+0.001) with a `Potential leak, kept on purpose:` note[^p6prec].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, as a plain note (implemented) | the note as now | no change | the note's reason is wrong; the mechanism is not named |
     | B | Keep, as a potential leak kept on purpose | the counts, the mechanism (records missing for patients referred later, possibly because they came with metastases), the gain and when to revisit; named in `fit_reason` | follows the thyroid note; says what the gap is | a kept possible leak |
     | C | Drop the volume column | `primary_tumour_volume` dropped, nine features left, as kick dropped its field | no gap that follows the outcome | loses one of the source's nine features, worth ROC AUC 0.74-0.78 alone, for a gain below noise |

   * **Recommendation:** B: the gap's gain is below what a column of random numbers gets by chance, and no smaller fix exists (a fill over all rows would carry the test rows into training); the note then says what the gap may mean, in place of a reason that does not hold. The issue falls away if issue 4 is B. **Decision:** A, B or C?

   **Notes for the AI:** On B: rewrite the volume bullet in `curation_comments` as `Potential leak, kept on purpose:` with the table by earlier tumour and outcome, the odds ratio, the flag gain (+0.0006 to +0.0015; the task gamer's +0.0013, ahead on 24 of 30), both readings of the cause (records not on file; blank because the patient was referred with metastases), and "revisit if per-patient dates become available"; name it in `fit_reason`; rewrite decision 2's `why`. A fill over all rows is barred (LEAK-29). On C: drop `primary_tumour_volume`, re-run `dataset check`.

   [^p6l10]: **LEAK-10** (Must): a feature never gives the target away; missingness that encodes the outcome is out, fixed the smallest way. **LEAK-6** (Must): measure before acting; a slight optimism with a known cause can stay with a note; a confirmed leak goes even when small.
   [^p6prec]: kick `WheelType` and expresso_churn_prediction `REGION` (Lennart, 2026-10-22); differentiated_thyroid_cancer_recurrence `M` (Lennart, 2026-10-26).

   **Resolved (2026-11-29, Lennart):** moot under issue 4 B: the gap that followed the outcome sat among the 221 recurrent patients, now dropped; among the 567 first presentations the volume is missing for 2 of 67 metastatic against 5 of 500 others (p = 0.20), so the column stays as published with no potential-leak note. The volume note is reworded under issue 5 (cm³, the ellipsoid, the median-fill sentence gone), and decision 2 now shows the gap by outcome among first presentations.

7. **Keep the forced time tag, with the reasoning for it written down? (second review)**

   * **Problem:**
     - The patients were enrolled over years and the file has no dates, so the split is random under `ForcedIIDFromTemporal` (random because time cannot be tested); `AssumedStationaryRelation` would instead record a person's judgement that earlier and later patients are interchangeable.
     - The split rules ask the review of a forced split to weigh, with facts for and against, whether the use case can be taken as stable over time, and to offer the second tag for a person to decide, which round 1 did not do[^p7s32].
   * **Background:** for a stable relation: tumour biology; training on the earlier cohorts scores the PMT trial as well as random folds do, though the cohorts overlap in time (issue 5), so this says little about time. Against: the plasma assays differ (liquid chromatography with electrochemical detection, and with tandem mass spectrometry; the lowest methoxytyramine value is 0 in PMT and 1 in the earlier cohorts); germline testing became routine (SDHB not tested for 77 of 493 against 3 of 295); and the imaging that finds metastases and the referral patterns probably changed (not checked).
   * **Effect on the task:** none on the split or the score: the folds stay random under either tag, and the tag records only why.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep `ForcedIIDFromTemporal` (implemented) | the tag as now; still to do: the facts for and against written into the time note | the facts against are real; no claim of stability | none found |
     | B | Tag `AssumedStationaryRelation` | a person's call that the relation is stable | tumour biology | the assay and testing changes argue against it |

   * **Recommendation:** A: the changes in assays and genetic testing argue against calling the relation stable, and the split is random under either tag. **Decision:** A or B?

   **Notes for the AI:** On A: add the facts above to `time_basis`' reason; the split does not change.

   [^p7s32]: **SPLIT-32** (Should; amended 2026-11-18): how the data was collected is information for the split; a forced split reasons, with facts for and against, whether the use case can be taken as stationary, the tag offered for a person to decide.

   **Lennart (2026-11-29, ok):** As implemented (A).

   **Resolved (2026-11-29, Lennart):** A: `ForcedIIDFromTemporal` stays, and `time_basis`' reason now carries the facts: for a stable relation, the tumour biology and the cross-cohort score (trained on the training cohorts' first presentations, models score the PMT trial's 0.91-0.95, as random folds score its patients, 0.89-0.94), which says little about time while the cohorts overlap; against, the two plasma assays (lowest methoxytyramine 0 in the PMT trial, 1 in the training cohorts), routine germline testing (SDHB not tested for 68 of 346 first presentations in the training cohorts against 3 of 221 in the PMT trial) and the imaging and referral changes (not checked). The split does not change. `dataset check`: 0 errors, 0 warnings.

8. **Keep the first-presentation task, where only logistic regression clearly beats the field's risk count? (after issue 4 B)**

   * **Problem:**
     - On the 567 first presentations, the field's untrained risk count (extra-adrenal location, an SDHB variant, methoxytyramine over 0.2 nmol/L, a tumour over 5 cm) scores ROC AUC 0.900 on the 60 shipped splits, and of the three default models only logistic regression beats it clearly (+0.023, ahead on 56 of 60)[^p8tp4].
     - A default random forest matches the count and LightGBM trails it, so whether the gain over the count matters is a value call for you (step 2), not a test.
     - The count over all 788 had a fifth factor, an earlier tumour; no kept row has one, so it counts four.
   * **Background:** the count is the field's rule, its cutoffs from Eisenhofer et al. 2012 ("optimal cut-offs of 5 cm for tumor diameter ... and 0.2 nmol/L for plasma methoxytyramine"), written before any score and scored as it stands on every test fold; it takes five values, so it ties many patients, which the models can order. The decision it informs is functional imaging before surgery and the length of follow-up. The task probe flags nothing (linear 0.912, random forest 0.897, LightGBM 0.885; location, the best single feature, 0.774; 22-23 positives per test fold).
   * **Experiments:** ROC AUC (higher is better) on the 60 shipped splits, each model paired with the count per split; SE over the 20 repeats. The regularised settings were chosen after seeing these splits (three tried), so their gain reads a little high.

     | Model | ROC AUC | Gain over the count | SE | Splits ahead of 60 |
     |---|---|---|---|---|
     | the count, four factors, 5 cm | 0.900 | | | |
     | logistic regression, logged plasma values | 0.923 | +0.023 | 0.001 | 56 |
     | random forest, default (leaves of 2 rows) | 0.900 | +0.0005 | 0.002 | 33 |
     | LightGBM, default (8 leaves) | 0.885 | -0.015 | 0.003 | 19 |
     | random forest, leaves of at least 10 rows | 0.914 | +0.014 | 0.001 | 48 |
     | LightGBM, 4 leaves, stronger penalty | 0.910 | +0.011 | 0.002 | 47 |
     | a column of random numbers added: random forest, LightGBM | | +0.006 over each model's own score | 0.001 | 44, 45 |

   * **Effect on the task:** the shipped score ranks how well a method orders patients beyond a five-valued clinical count; with 67 positives the default tree models overfit (a random column helps them by +0.006), so the task rewards regularisation as much as signal.
   * **Consistency:** keeping follows deafness_gene_carrier_hearing_loss, kept with a gain over the field's reading of +0.013 outside its selection-shaped groups, ahead on 21 of 30 splits; retiring follows sepsis_survival_minimal_clinical_records, retired as trivial at about +0.001 over a clinician's rule, with the methods within 0.0015 of each other[^p8prec]. Here the best gain is about 20 times sepsis's and above deafness's, with the methods spread (0.885 to 0.923).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented) | the 567 first presentations ship as defined; the count and the gains in a note | a real gain for logistic regression (56 of 60) and for regularised trees (47-48 of 60); the methods spread; the source's own moment | default trees only match the count; 67 positives, 22-23 per test fold |
     | B | Retire as trivial | `No (Retired)`, `Trivial`; the folder removed | no task whose default trees cannot beat a five-valued count | drops a clinical task with a gain larger than a kept precedent's; the clear gain of one model family is set aside |

   * **Recommendation:** A: the best method beats the field's count by +0.023 on 56 of 60 splits, above the nearest keep (+0.013, 21 of 30) and far above the nearest retirement (about +0.001), and regularised trees beat it too, so the default trees' tie is a setting matter, not a ceiling. Choose B if you hold that a gain of about 0.02 ROC AUC over a count the endocrinologist already applies would not change the imaging or follow-up decision. **Decision:** A or B?

   **Notes for the AI:** On A: nothing in `dataset.py` changes (the TP-4 note has the numbers); add a TP-4 Cases row in task_probes.md (kept, step 2, the gain and the precedents) and a CC line. On B: set `suggestion` to `No (Retired)` with `Trivial`, clear `v2_path`, remove the folder, add the CHANGELOG entry and the TP-4 Cases row (retired, step 2). Evidence: the paired run on the 60 shipped splits (models as in the round-2 mediator's m1 and m3, the regularised settings added), and the task probe.

   [^p8tp4]: **TP-4** (Must; amended 2026-11-12): `Trivial` needs proof; a rule not fitted on the data, taken from the field's sources, against the best methods paired per split; when the methods beat it on most splits the gain is real, and step 2 asks whether it matters, case by case, the curator's call.
   [^p8prec]: deafness_gene_carrier_hearing_loss (kept 2026-11-26, Andrej; restated 2026-11-29, Lennart); sepsis_survival_minimal_clinical_records (retired 2026-11-10, Andrej; restated 2026-11-12, Lennart), both TP-4 step 2.

   **Lennart (2026-11-29, as implemented):** As implemented (A).

   **Resolved (2026-11-29, Lennart):** A: the 567 first presentations are kept on step 2 of TP-4. The field's four-factor count scores 0.900; logistic regression beats it by +0.023 (56 of 60 splits) and regularised trees by +0.011 to +0.014, above deafness_gene_carrier_hearing_loss's kept +0.013 and far above sepsis_survival_minimal_clinical_records's retired +0.001. The count note in `dataset.py` records the decision; task_probes.md gains a TP-4 Cases row. (The mark was set on the page at 15:19 and missed when the other marks were applied at 15:23; applied now.)

**Review panel:** ship after changes (mediator). Claims: 25 tested, 20 hold, 3 refuted and reworded (the metric's origin, the "false negative" reason, one count), 1 untested. Blind review: include with changes; its main concern is the recurrent patients. Task gamer: not gameable, no exploit above noise. Agreed: no leak, the random split (the source's cohort split scores the same, CI about ±0.03), SDHB, the cleaning. Disputed: none left open; the recurrent patients go to you as issue 3. Second review (2026-11-29, full panel, the sections marked "Round 2" below): ship after changes (mediator); claims: 40 tested, 7 refuted or partly refuted (among them the source's stated use, the label window, the age format and the volume unit), 3 untested, the rest hold or hold with a concern (the screening's cohorts, refuted by the claim audit, hold on the Zenodo description); blind review include with changes; task gamer not gameable; agreed: the split, the metric, the bundle of fixes (issue 5), the volume note if all patients stay (issue 6), the forced time tag (issue 7); disputed: the recurrent patients (issue 4: the critic, the domain practitioner and the mediator, narrowly, for first presentations only; the advocate and the precedent check for all 788).

<details><summary>Mediator</summary>

**Mediator: pheochromocytoma_paraganglioma_metastasis (2026-11-25)**

I read all nine reports, both briefs with their rebuttals, `dataset.py`, the README and the record. I trained no models. I ran one pandas crosstab on the raw sheet (login node, no fits) to settle the one fact still in dispute, and I checked the smallest tumour volumes.

**Recommendation**

```text
Verdict: ship after changes.
Validity: SEL-3 holds; LEAK-10 holds (24 specialist calls, the PMT investigator's prediction and the label-sorted
  Patient ID dropped); LEAK-13 triggered, fixed (plasma rounded to whole pg/mL; the format scored 0.531 before, nothing after);
  USE-3 triggered: "at first diagnosis" is false for the 221 rows with previous_ppgl = Yes (156 of the 223
  positives). Fixed by rewording to "first or recurrent presentation" (A) or by keeping only first-tumour rows (B): the curator decides;
  USE-8 triggered: fit "direct" contradicts the open label horizon the definition names itself. Fixed: fit approximate, in A and B;
  SEL-7 does not apply by its letter (the metastases are found by imaging or histology, not self-reported). The concern
  behind it (positives already known at entry) is open and cannot be measured in the file;
  SPLIT-36 forced leaf L-PLACE.random, settled (issue 2 A), and the measurements confirm it.
Value: TP-4 holds (untrained 5-factor count 0.904 against 0.945; cutoffs to be sourced); TP-5 holds in A and B
  (B: 67 positives, about 22 per test fold); MET-5: roc_auc is the source's metric (model selection by AUC, Methods),
  not a fallback.
Quality: CLEAN-11: the 0.0 volume is unusual, not impossible, so it stays (this overturns the panel's agreed fix);
  three notes refuted or imprecise, reword them; cohort declared as a provenance NonFeature (same container, matches the sibling).
Weighed: source + (Lancet Digit Health, CC BY), size 0 (788), use case + (named actor, decision), headroom + (models
  0.94 against the best specialist's 0.815).
For the curator: issue 1, A or B for the recurrent rows (a question of fact the file cannot answer).
```

**Agreed facts**

All of these were checked by at least two reports and nobody disputes them.

- 788 patients and 223 metastatic (28%). The earlier cohorts have 493 patients (166 metastatic, 34%) and the PMT trial 295 (57, 19%). The Zenodo file matches its md5. The parquet reproduces every marginal of the source.
- The dropped columns are correctly dropped: the 24 specialist calls, `Predictions for metastatic disease` (PMT only, a comparator), `Patient ID` (sorted into exact blocks by cohort and outcome) and `cohort` (the curator's decision).
- No exploitable leak. Every task-gamer attack moved AUC by 0.003 or less. A column of random numbers moves it by +0.0020. A classifier separating train from test rows scores 0.486. There are no duplicate or near-duplicate feature rows. The shipped order is shuffled.
- `previous_ppgl = Yes` means "local recurrence and/or new tumor" (Table 1). It holds for 221 rows: 156 metastatic, 70.6% against 11.8% of the others.
  - The effect holds in both cohorts: 54% against 8% in PMT, 79% against 14.5% in the earlier cohorts.
  - Without the column, models score about 0.89. On first-tumour rows only, they score 0.87-0.92 (E5b, E5c, task gamer 0.886).
- The source split is tested and gives the same scores as random folds: IT to EV scores 0.926-0.947 (95% CI about ±0.03), and random folds score 0.937-0.948. A single split cannot rank the models. Every test fold holds both cohorts.
- SDHB status costs 0.002-0.003 when dropped, inside the noise band. Its "not tested" level (80 patients) does not follow the outcome. Settled (issue 1 A); no new fact.
- The label merges metastases found at diagnosis and during follow-up. Follow-up is shorter for the negatives (PMT 49.3 against 99.7 months), so some "No" labels are censored.
- ROC AUC is the criterion the paper selects models by (Methods). The "final by MCC and balanced accuracy" sentence of the Discussion is contradicted by Table 2.
- The "false negative" value marks the 28 PMT patients with negative biochemistry ("another 28 with negative test results"). It is not a hindsight call.
- 29 of the 36 missing volumes belong to patients with an earlier tumour; 27 of those 29 are metastatic. The note's "27 with an earlier tumour" is wrong.

**Settled by measurement (the one disputed fact)**

**Dispute:**
- **Advocate:** the excess of biochemically negative recurrent PMT patients is explained by tumour type (head-and-neck paragangliomas are often silent), not by when the blood was drawn.
- **Critic:** the plasma values of recurrent patients come from a visit after the first tumour.

**Test:** the share with all three plasma values below the reference limits (NMN < 180, MN < 90, MTY < 18 pg/mL), by cohort, location and `previous_ppgl`.

| Cohort | Location | First tumour: n, biochemically negative, metastatic | Recurrent: n, biochemically negative, metastatic |
|---|---|---|---|
| PMT | adrenal | 179, 2%, 3% | 30, 13%, 63% |
| PMT | extra-adrenal | 42, 21%, 29% | 44, 52%, 48% |
| earlier | adrenal | 264, 6%, 4% | 56, 9%, 66% |
| earlier | extra-adrenal | 82, 18%, 48% | 91, 20%, 87% |

**Result:**
- In PMT, the excess holds within each location (13% against 2%, 52% against 21%). So tumour type does not explain it, and the advocate's competing explanation fails.
- In the earlier cohorts there is hardly any excess.
- What this shows: in the PMT trial, a recurrent patient's plasma values are taken at the recurrence, after the first tumour was treated. That is consistent with a prediction point "at the recurrent presentation", where these values are known. It is not a leak.
- What it does not show: whether the patient's metastases were already known at entry. That question stays open (issue 1).

**Smallest volumes:** 0.0, 0.1, 0.1, 0.1, 0.2, 0.4, … cm³ (one decimal). The 0.0 belongs to an extra-adrenal, non-metastatic PMT patient. It is a tumour under 0.05 cm³ (under about 4.6 mm across), which is unusual but possible and sits on a continuum with the next values. Under CLEAN-11, unusual values stay. The column auditor, advocate and critic agreed to make it missing; I recommend against it, with a one-line note at most.

**Changes to make now (no decision needed)**

1\. **USE-8 (Must), fit.** Set `fit="approximate"`.
   - Rewrite `fit_reason` to name the gaps:
     - (i) the label has no stated horizon: metastases are counted at diagnosis or during follow-up of varying length, and the negatives were followed for less time (PMT 49 against 100 months), so some "No" are not final;
     - (ii) for patients with an earlier tumour, age, location and volume describe the initial tumour, while the plasma values are from the later presentation (measured above for the PMT trial);
     - (iii) transfer to a new centre is untested.
   - Gap (ii) disappears under option B; gap (i) stays in both options.
2\. **MET-5 (Should), metric origin.** Replace `Metric.fallback(...)` with `Metric.source("roc_auc", original="AUC", reference="Pamporaki et al. 2023, Methods: candidate and top models selected according to AUC")`. The score does not change.
3\. **Notes refuted or imprecise (EV-2).** Reword in `curation_comments`:
   - Bullet 2: replace "its value 'false negative' (28 patients, 9 metastatic) was written with hindsight" with "its value 'false negative' marks the 28 PMT patients whose biochemical tests were negative (Methods; 9 metastatic)". The drop stands as a comparator given for one cohort only. Fix the matching comment in `_clean` the same way.
   - Volume bullet: "29 of them with an earlier tumour (27 of the metastatic)".
   - `group_basis` and the cohort note: "0.939-0.947 on the PMT trial" becomes "0.93-0.95 on the PMT trial (95% CI about ±0.03 on 295 patients)".
4\. **TP-4 (Must for any `Trivial` proof), the five-factor note.**
   - Say where each cutoff comes from. MTY 33 pg/mL is 0.2 nmol/L (× 167); give the clinical source if there is one. Volume 33.5 cm³ is a 4 cm sphere; give the size source. Otherwise write "cutoffs chosen by us".
   - Report the gain paired per split on the 30 splits (one cluster run). The verdict cannot move: the gap is about 20 fold SEs.
5\. **Consistency with deafness_gene_carrier_hearing_loss (same leaf, same curator, same day).**
   - Keep `cohort` in `_clean` and declare it `NonFeature("cohort", "provenance", "the study that enrolled the patient: earlier cohorts (IT) or the PMT trial (EV)")` instead of dropping it.
   - Nothing about it enters the container (definitions.md, `non_features`), so the curator's "no feature" decision is unchanged. The README lists it under "Never features", and a later task can hold PMT out.
6\. **CLEAN-11 (Should).** Keep the 0.0 volume (see above). Optionally add "one volume of 0.0 cm³ (under 0.05, extra-adrenal) kept" to the volume bullet.
7\. **LEAK-42 (weak), note only.** Add one sentence to `group_basis`: about 10-18 cross-cohort pairs match on sex, age, SDHB, location and category beyond chance (possible re-enrolled patients, at most about 2% of rows). They cannot be linked without IDs, and the IT-to-EV score shows no effect.
8\. **Record (editor).** The `## Review` Outcome and Main points still read "not added; screened". Update them when the review is written.

Not for this record: `split_tree.md` says no v0.2 definition reaches L-PLACE.random. Three now do (deafness, wild_type_attr, pheo). This goes in the working copy's cross-dataset REVIEW.md.

**Issues for the curator, ranked**

**1. The 221 patients with an earlier tumour: reword the task (A), or keep only first-tumour patients (B)? (P3; USE-3 Must, USE-11 Must; validity)**

**Problem.**
- The use case says "at first diagnosis, before surgery". For 221 rows (28%, holding 70% of the positives) the presentation is a recurrence or a new tumour.
- The headline score comes mostly from those rows: 0.938 on all test rows against 0.886 on first-tumour test rows (same model).
- If some of these patients' metastases were already known at entry, part of the label was known at the prediction point. That is the concern of SEL-7, though not its letter.

**Effect.**
- Under A, the benchmark scores both presentations, and the reworded task is valid per row: the history and the recurrence's plasma values are known at that presentation.
- Under B, it scores the stated use case on a smaller task.

**Best evidence for A** (advocate; the source-before-own practice):
- The source's task and one of its nine features include these patients.
- The recurrence effect holds in the prospective PMT cohort (54% against 8%).
- MTY is lower in recurrent metastatic patients (median 23 against 52 pg/mL), which goes against the values reflecting a known metastatic burden.
- The plasma values are from the recurrent presentation (table above), so they are known at that point.

**Best evidence for B** (critic, column auditor, domain practitioner; USE-11, breast_cancer_prediction):
- B is the use case as stated.
- The practitioner would "image anyway" the recurrent patients, so the decision differs for them.
- Whether their metastases were known at entry cannot be checked: no dates, and the supplement is unread.
- B still scores 0.87-0.92 with about 22 positives per test fold (TP-5 holds).

**What would settle it:** the Supplementary Methods of Pamporaki et al. 2023 (the inclusion rules of the NIH protocol, PRESCRIPT and PMT for patients with recurrent or metastatic disease), or the authors.

**Options.**

| | Option | What changes | Pro | Con |
|---|---|---|---|---|
| A | Keep all 788 | `use_case`, `row`, `known`: "at presentation with a first or a recurrent tumour, before surgery"; a note gives the first-tumour score (about 0.89) | the source's task; all 223 positives | positives already known at entry stay possible and unmeasured |
| B | Keep the 567 first-tumour patients, drop `previous_ppgl` (constant) | rows filter, task summary counts, notes | the stated use case; no doubt about known metastases | 67 positives; departs from the source's task and its published scores |

**Recommendation:** A, unless the curator holds or finds that recurrent patients typically entered with metastases already known; then B. Both sides of the panel give the same recommendation. If A is chosen, record the distinguishing fact in SEL-7's Cases (imaging-found label, not self-reported; whether it was known at entry is unproven) as the first partial-prevalence keep.

**Decision:** A or B?

**Disputed points**

- **Plasma sampling time.** Settled by the table above: in PMT the values are from the recurrent presentation, and tumour type does not explain the excess. Both the critic's "not the first diagnosis" and the advocate's "not a leak" hold. Neither settles issue 1.
- **SEL-7.** Both sides concede it does not apply by its letter. The open concern is issue 1.
- **Follow-up as "note only".** The advocate conceded in rebuttal: USE-8 lists a label with no stated horizon as a gap that makes the fit approximate (differentiated_thyroid_cancer_recurrence). This is change 1.
- **0.0 volume.** The panel agreed to make it missing; the data say otherwise (change 6).
- **Blind reviewer: restore the cohort flag or ship the source split.** Settled by the curator (issue 2 A) and confirmed by the split auditor's numbers. The provenance NonFeature (change 5) is the most the evidence supports.

**Task gamer's exploits, mapped**

The definition has no `Potential leak, kept on purpose:` note and no accepted warnings (`accepted: {}`).

| # | Exploit | Gain measured | Rule | Note in the definition | New or known |
|---|---|---|---|---|---|
| 1 | Cohort recovered by joining to the Zenodo file | +0.0025 untuned, +0.0015 tuned (noise +0.0020) | SPLIT-36 / group basis; curator's cohort decision | cohort note: "the flag gains at most 0.002" | known; size agrees |
| 2 | Ranks, bins and value counts over train and test together | +0.0019 / +0.0009 | LEAK-30 (a participant's transductive transform, not ours) | none | new, within noise; no note needed |
| 3 | Volume-missing indicator | +0.0006 | LEAK-13 (class-dependent recording) | volume bullet: indicator 0.559, median fill moves no model by more than 0.001 | known; size agrees |
| 4 | Keeping `sdhb_variant` | +0.0027 | USE-3 | SDHB bullet, issue 1 A (E8: -0.0016 RF) | known, settled; size agrees |
| 5 | Format-only model (NaN flags) | 0.580 alone, 0 over baseline | LEAK-13 | decimal bullet: 0.531 before rounding; no decimals remain | known; agrees |
| A | Recurrent rows inflate the score (0.938 against 0.886) | -0.05 on first-tumour rows | USE-3, USE-8, USE-11 | `previous_ppgl` note (0.87-0.92 first-tumour) | the size is known; its framing as a prediction-point mismatch is new: issue 1 |
| - | Test labels in the parquet; the public Zenodo file maps 1:1 | total | none (harness; public source) | none | out of scope, as the gamer says |

**Consistency with precedent**

**Followed:**
- the random split on L-PLACE.random (deafness, wild_type_attr, the same day);
- plasma rounding (hepatitis_c_prediction, gallstone_disease, regensburg_pediatric_appendicitis, dementia_prediction);
- comparator columns dropped (2_month_survival_rate_prediction);
- volume kept missing after measuring (LEAK-13);
- TP-4 keep (california_house_prices_2020 side, far from sepsis_survival and ljubljana_breast_cancer).

**Departures now fixed by the changes above:**
- `cohort` dropped while deafness declares `source_file` as provenance (change 5; no distinguishing fact);
- the metric labelled fallback while the source selects by AUC (change 2; MET-5's forest_fires-type case);
- fit direct with an unsettled horizon, against differentiated_thyroid_cancer_recurrence (change 1).

**Open departure:** the recurrent rows against USE-11 (breast_cancer_prediction) and the SEL-7 cases (cdc_diabetes, stroke_prediction). The fact that sets this case apart is the imaging-found label and the source's own inclusion of these patients. Whether the label was known at entry is unproven, so the case goes to the curator as issue 1, not as an exception taken by the AI.

</details>

<details><summary>Claim audit</summary>

**claim-auditor: pheochromocytoma_paraganglioma_metastasis**

Tests: raw file (md5 ba4001d3... matches the definition), the definition loaded through `dataset_io.from_definition`, the builder's `experiments/experiments.json` (model numbers reused, not refit; no model trained on the login node), and the paper (PMC10565306, read twice). Scratch scripts: `panel/claim-auditor_scratch/claim_auditor_*.py`.

**Claims table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1 | 788 patients, 223 metastatic (28%); 493 earlier (34%) + 295 PMT (19%) | task_summary, bullet 4 | crosstab raw | holds | IT 166/493, EV 57/295 | - |
| 2 | Seven tertiary centres in the USA and Europe | task_summary.row | paper | holds (weak) | "seven international tertiary centers"; centres named only in the supplement; NIH (USA) + European affiliations | PROV |
| 3 | Ten features = the paper's nine + SDHB | bullet 1 | paper Methods | holds | nine listed, second analysis "supplemented by presence of SDHB" | USE-3 |
| 4 | "false negative" (28 patients, 9 metastatic) "was written with hindsight" | bullet 2 | raw + paper | **refuted (the reason)** | the 28 are the paper's "another 28 with negative test results" (negative biochemistry; 23 head-and-neck PGL): 24/28 extra-adrenal, median MTY 5.5 vs 15 pg/mL in the other PMT patients, 19/28 non-metastatic. The value names the biochemical test result, not a metastasis call made after the fact. The drop itself stands (comparator, PMT only). | LEAK-10 |
| 5 | Patient ID sorted by cohort and outcome (1-238 EV no, 239-295 EV yes, 296-622 IT no, 623-788 IT yes) | bullet 3 | id ranges | holds | exact blocks, monotone IDs | LEAK |
| 6 | SDHB "not tested" 80 = Table 1 60+17+2+1 | bullet 5 | raw + paper | holds | file 60/17 IT, 2/1 EV; paper same | - |
| 7 | Best ENS AUC 0.942 without SDHB, 0.940 with | bullet 5 | paper | holds | Results quote | - |
| 8 | 14 decimal-plasma rows, all metastatic IT (IDs 626-788); all others whole | bullet 6 | raw | holds | 14 rows, IT/YES only; MTY 8.35 = 0.05 nmol/L x 167 | LEAK (class-dependent recording) |
| 9 | Rounded 8 and 17 occur in both classes (31, 20) | bullet 6 | raw | holds | MTY=8: 24 No/7 Yes; 17: 12/8 | - |
| 10 | Format alone AUC 0.531; rounding leaves RF at 0.9445 | bullet 6 | experiments.json E7 | holds | 0.5314; RF 0.9445 both | - |
| 11 | Volume 0-2,368, fits cm3 (~16.5 cm sphere) | bullet 7 | raw + Table 1 | holds (loosely) | (6x2368/pi)^(1/3) = 16.5; sphere-equivalent diameters from geometric means 3.3/5.4 (IT), 3.5/6.7 (EV) cm vs paper's size 2.7/4.4, 2.8/5.4 cm: same order, ratio ~1.2 | - |
| 12 | Volume missing 36, 29 metastatic (13% vs 1.2%), "27 with an earlier tumour" | bullet 7 | raw | **imprecise** | 29 of the 36 have an earlier tumour; 27 is the count among the 29 metastatic. Other numbers hold. | - |
| 13 | Missing indicator AUC 0.559; median fill moves no model > 0.001 | bullet 7 | recomputed / E6 | holds | 0.5588; RF 0.9445 vs 0.9436, LGBM -0.0007 | - |
| 14 | Missing age 1, MN 6, NMN 1, MTY 1; MTY = 0 for 4 PMT patients | bullet 8 | raw | holds | exact; the four are EV (3 No, 1 Yes) | - |
| 15 | previous_ppgl 221, 156 metastatic (54% PMT, 79% earlier); RF 0.945 -> 0.899 without; first-tumour 567 (67 met) score 0.87-0.92 | bullet 9 | raw + E5 | holds | 40/74, 116/147; E5 0.8992; E5b 0.871-0.920; counts match Table 1 (31/327, 116/166, 34/238, 40/57) | USE-3 |
| 16 | Follow-up geometric means 82.8 vs 95.6, 49.3 vs 99.7 months | bullet 10 | paper Table 1 | holds | exact | - |
| 17 | No duplicate rows; no test row with an exact copy of its features in training | bullet 11 | processed frame | holds | 0 duplicated feature vectors at all | SPLIT |
| 18 | Features tell the cohort with AUC 0.71-0.72; the flag gains at most 0.002; IT->EV 0.939-0.947 ~ random folds on EV 0.943-0.947 | bullet 12, group_basis | E2/E3/E4 | holds | 0.706-0.724; +0.0012 to +0.0020; 0.939/0.943/0.947 vs 0.943-0.947 | SPLIT-36 |
| 19 | Untrained 5-factor count AUC 0.904 vs 0.945 | bullet 13 | recomputed on shipped frame | holds | 0.9041; 33.5 cm3 = 4.0 cm sphere | TP-4 |
| 20 | Repeated 3-fold CV, stratified, all 788 | splits_comment | plan | holds | 10 x 3 folds, disjoint, 74-75 positives per test fold | - |
| 21 | Metric: ROC AUC is computable and means what it meant at the source | metric (MET-2) | dummy scored per fold with the declared scorer | holds | 30/30 folds score 0.5 on a constant; per-row unit, no inputs, 74-75 positives per fold; same target and classes; AUC is prevalence-free, so the pooled 28% vs the paper's 19% EV prevalence does not change its meaning | MET-2 |
| 22 | Metric reason: "candidate models by ROC AUC and the final one by MCC and balanced accuracy (Methods, objective 2; Results)" -> fallback | metric reason, README | paper | **refuted (the reason and the origin)** | Methods: models chosen "according to ... AUC", "with consideration of MCC and balanced accuracy"; 40 of 380 to external validation, top models "selected by comparing their predictive performance according to AUC". Only the Discussion says ENS had "the best MMC and balanced accuracy", and Table 2 contradicts it (TC: MCC 0.863, BA 0.890 vs ENS 0.851, 0.878). AUC is the criterion the paper selects by: under MET-5 a deliberate choice, so `roc_auc` is the source's metric, not a fallback. | MET-5, MET-1 |
| 23 | time_basis ForcedIIDFromTemporal: no date in the file | time_basis | raw columns | holds | no date column among the 40 | - |
| 24 | Record screening: Presence of SDHB NO 596 / YES 112 / not tested 80; prediction values; 40 columns | record Screening | raw | holds | exact | - |
| 25 | Record screening: cohorts from NIH 00-CH-0093, PRESCRIPT, PMT (Germany, Poland, NL) | record Screening | paper main text | untested | the main text does not name them (supplement); not decisive | PROV |

Implied claims: every feature known at the prediction point holds for the ten kept (Table 1 inputs, preoperative); the target is the paper's ("metastases in tissues distant from the primary tumor ... where chromaffin cells are normally absent", matches `predicted`). The prediction-point caveat for `previous_ppgl` (70% of metastatic vs 12% of the others carry it; metastases may predate this presentation) is already written as a note and is not refuted.

**Refuted and untested, ranked**

1\. **Metric origin (claim 22; MET-5, Should).** The value `roc_auc` holds; the origin `fallback` and its reason do not. The paper selects candidate and top models by AUC (Methods), with MCC/BA only "considered"; the "final one by MCC and balanced accuracy" rests on a Discussion sentence that Table 2 contradicts. Changes: the README's Metric block would say the source chose ROC AUC. Mildest remedy: declare it as the paper's metric (`Metric.source`-style origin, reference = Methods, model selection by AUC) or, if fallback is kept, rewrite the reason to "the paper selects models by ROC AUC (Methods), the same as the fallback". No score changes.
2\. **"false negative" written with hindsight (claim 4; LEAK-10 reasoning).** The value marks the 28 PMT patients with negative biochemical tests (paper: "another 28 with negative test results", 23 head-and-neck), not a hindsight metastasis call. Changes nothing in the data (the column goes either way as the investigator's comparator, PMT-only). Remedy: reword bullet 2: "its value 'false negative' marks the 28 patients whose biochemical tests were negative (Methods)".
3\. **"27 with an earlier tumour" (claim 12).** 29 of the 36 missing-volume patients have an earlier tumour; 27 is among the 29 metastatic. Remedy: "29 of them with an earlier tumour (27 of the metastatic)".
4\. **Untested: the centre names in the record's screening (claim 25)** - in the paper's supplement only; no bearing on the task.

Nothing bears against the settled decisions (SDHB kept, random 3-fold CV): the numbers behind both (claims 6, 7, 18) reproduce.

</details>

<details><summary>Column audit</summary>

**Column audit: pheochromocytoma_paraganglioma_metastasis**

Read-only. Light pandas inspection of the raw sheet on the login node, no model fits. Scripts are in `panel/column-auditor_insp*.py`.

**Files.** The Zenodo API for record 7749613 lists one file, `DataZonodo.xlsx` (250,154 bytes, md5 ba4001d3…, which matches the definition), and the workbook has one sheet (`Sheet1`). `_load_raw` reads columns A:N. The 2 empty columns and the 24 specialist columns are left out with reasons. Nothing in the release is missing from the load.

**Dtype probe.** It flagged nothing: 10 columns, no codebook.

**Column table**

| column | meaning (paper, PMC10565306) | known at the prediction point (first diagnosis, before surgery)? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| `sex` | sex, F/M | yes | category, 2 levels | fine | |
| `age_at_first_diagnosis` | "age at initial tumor diagnosis". 1 missing. Geometric means match Table 1 for the external cohort (44.7/40.7); training cohort with metastases 33.6 against the table's 31.8 | yes | float. 15-19% of ages are whole numbers in every cohort/class cell, about what chance gives for one-decimal ages, so no format signal | fine | |
| `plasma_normetanephrine` | plasma free normetanephrine, pg/mL. When the blood was drawn is not stated in the paper; PMT patients "presented with positive biochemical test results at initial screening", plus 28 with negative results | **no for the 221 recurrent patients** (see problem 1); yes for first-tumour patients | float, rounded to whole pg/mL. 7 values had one decimal, all from patients with metastases in the earlier cohorts | rounding fine; timing is a question | USE-3 |
| `plasma_metanephrine` | as above | as above | 13 one-decimal values, all from patients with metastases in the earlier cohorts; rounded. Min 1, 6 missing | as above | USE-3 |
| `plasma_methoxytyramine` | as above | as above | 12 decimal values (8.35, 16.70 = 0.05, 0.1 nmol/L ×167), all from patients with metastases in the earlier cohorts; rounded. 4 zeros in PMT (3 without, 1 with metastases), plausibly below the detection limit | as above | USE-3 |
| `previous_ppgl` | "previous history of PPGL", Table 1 footnote "local recurrence and/or new tumor" | **by definition always "No" at a first diagnosis** | category Yes/No | contradicts the stated prediction point; question for the curator (problem 1) | USE-3 (Must) |
| `primary_tumour_location` | "primary tumor location" (adrenal/extra-adrenal) | yes (imaging) | category | fine | |
| `sdhb_variant` | germline SDHB pathogenic variant ("Testing for germline pathogenic variants … in 708 patients"), not tissue IHC. "not tested" 80 = Table 1's untested count (60+17+2+1) | timing of the test not stated; settled by the curator (issue 1 A) | category, 3 levels | fine (settled) | |
| `tumour_category` | single/bilateral/multifocal, "presence of multifocal disease". The paper does not say whether multifocality includes later (metachronous) tumours | for first-tumour patients probably yes. M is twice as common among recurrent patients (63 against 30), which suggests it accrues over the history | category, nominal (not ordinal), correct | fine; question for the curator in the recurrent rows (part of problem 1) | USE-3 |
| `primary_tumour_volume` | "spherical volume of primary tumor(s)". The paper's Table 1 gives "initial tumor size" in cm | yes in principle (preoperative imaging). Missing for 36; 27 of them recurrent, so the initial tumour's size was not on record | float. The unit fits cm³/mL: the equal-volume sphere diameter has geometric means 3.3/5.5 cm (training) and 3.5/6.7 cm (external) against Table 1's 2.7/4.4 and 2.8/5.4 cm. That ratio (~1.23, ~2× in volume) points to a different volume formula, but a monotone transform is harmless for the models. One value is 0.0 (PMT, no metastases, extra-adrenal), impossible as a tumour volume unless under 0.05 mL | fine; 0.0 is minor (problem 3) | CLEAN (impossible values) |
| `metastatic` (target) | "presence of metastases in tissues distant from the primary tumor", found by imaging or histopathology at diagnosis or follow-up | n/a | category Yes/No | fine. Follow-up length differs by outcome, as the definition already notes | |

Dropped columns, checked: `patient_id` (sorted by cohort and outcome: PMT without metastases 1-238, with 239-295; earlier cohorts without 296-622, with 623-788, so the ID encodes the label; drop correct). `cohort` (curator's decision). `Predictions for metastatic disease` (PMT only; its "false negative" value is hindsight; drop correct). 24 specialist columns (comparators; drop correct).

**Problems, ranked**

**1. `previous_ppgl` and the plasma values of the recurrent patients are not from the stated prediction point (USE-3, Must; question for the curator)**

The decisive fact: at "first diagnosis, before surgery" `previous_ppgl` is "No" by definition. Yet 221 of 788 rows (28%; 156 of them metastatic, 70% of all metastatic) are "Yes". These rows are patients seen at a later presentation, a recurrence or a new tumour.

For those rows the plasma values come from that later visit, not from the first diagnosis:
- All 28 PMT "false negative" patients (the 28 with negative screening tests) have every plasma value below the upper reference limits (NMN 180, MN 90, MTY 18 pg/mL). 19 of the 28 are recurrent, including all 9 with metastases.
- Biochemically negative share in PMT: 6% (13/221) among first-tumour patients, all without metastases, against 36% (27/74) among recurrent patients. In the earlier cohorts: 9% (30/346) against 16% (24/147).
- Values below the reference limits in a patient with a known PPGL are what a measurement taken after an earlier resection, during surveillance, looks like.

Age, location and volume describe the initial tumour, and volume is missing for 27 of the recurrent patients. So a recurrent row mixes data from two dates.

Some recurrent patients may already have had diagnosed metastases when they were enrolled. The file cannot show this: there is no enrollment date and no date of metastasis.

The curation comments already note the column ("one of the paper's nine features and stays"): random forest 0.945 with it, 0.899 without, and 0.87-0.92 on the 567 first-tumour patients. What has not been weighed until now is that the plasma timing also differs, and that the declared `known`/`fit = direct` hold only for the first-tumour rows.

Options:
- **A.** Keep everything as the source did, and reword the prediction point to "at the presentation recorded in the study: the first tumour, or a later recurrence or new tumour". `fit` becomes approximate.
- **B.** Restrict to the 567 first-tumour patients (67 metastatic) and drop `previous_ppgl`, which is then constant. This matches the stated use case, at the cost of fewer positives.
- **C.** Drop only `previous_ppgl`. This does not fix the plasma timing (not recommended).

The source's task includes these rows, so A follows the source. B is the task as our use case states it. This needs the curator.

**2. `tumour_category` in recurrent rows (question, low; folds into 1)**

Multifocal disease is "M" for 63 recurrent patients against 30 first-tumour patients. For recurrent patients it may count tumours that appeared after the first diagnosis. Under option B this question disappears.

**3. `primary_tumour_volume` = 0.0 for one patient (cleaning, low)**

A tumour cannot have volume 0. Either set it to missing or keep it and note it as below 0.05 mL. One row; no effect on scores.

**Checks that found nothing**

- **Plasma rounding.** After rounding, no decimal format remains. The 14 rows with decimals were all from the earlier cohorts and all metastatic, as the definition says. Their values (e.g. NMN 33.7, 55.8) are genuinely low, which fits surveillance measurements and supports problem 1, but this is not a format artefact.
- **No other format signal.** Number of decimals in age and volume does not depend on class beyond chance. Plasma values sitting on an nmol/L conversion grid do not separate the classes.
- **SDHB status.** It is the germline variant, not postoperative tissue staining. "not tested" is 77 of 80 in the earlier cohorts and 62 of 80 without metastases, so there is no outcome-driven gap. The curator has settled this column.
- **Volume unit.** cm³ is consistent with the data. The exact formula differs from Table 1's diameter by about 2× in volume, which is harmless.

</details>

<details><summary>Split audit</summary>

**Split audit: pheochromocytoma_paraganglioma_metastasis**

**Verdict: right, with notes.** The forced leaf L-PLACE.random (10 x 3-fold CV over all 788 patients, stratified on the outcome) is what the tree gives. The source's IT-to-EV split, run with confidence intervals and in both directions, gives the same scores as the random folds. On one 295-patient test side its 95% CI is about ±0.03, wider than any gap between models, so the curator's decision (issue 2 A) holds on the evidence. There is no finding that calls for a re-split.

**Tree walk (SPLIT-36)**

Clinical Study → [CLI.meets] at first diagnosis, at other centres (the source trains on the earlier cohorts and validates on the PMT trial) → Place step → [PLACE.several] no: there is no centre column, and the two cohorts are studies (each one multi-centre), too few groups → [PLACE.units] no: one row per patient → **L-PLACE.random**, `ForcedIIDFromGrouped`.

- This matches `split_leaf`, the `group_basis` and what ships.
- The other answer to [CLI.meets], "later patients at the same clinic", leads to [CLI.dated] no → Order and windows. The only order that can be rebuilt is the cohort order, which gives two periods, so the split is forced IID there too. The `time_basis` `ForcedIIDFromTemporal` line says this, beside the group basis as SPLIT-35 requires.
- The leaf is forced and the curator has decided it. The tree's "No v0.2 definition reaches it yet" under L-PLACE.random will be out of date once this definition (and its kather siblings deafness_gene_carrier_hearing_loss and wild_type_attr_cardiac_amyloidosis) lands. That is a doc note for the main session.

**Evidence (a cluster run)**

Script: (a script in the run folder). Output: `panel/split-auditor_exp.json`. Models: LightGBM, random forest (NaN filled with -1), and logistic regression on log-transformed values. ROC AUC, with the 95% bootstrap CI (2,000 resamples) for the single splits.

| Split | LightGBM | Random forest | Logistic |
|---|---|---|---|
| Shipped 10 x 3 CV (mean ± sd over folds) | 0.937 ± 0.010 | 0.943 ± 0.011 | 0.948 ± 0.009 |
| CV stratified on cohort x outcome | 0.938 | 0.943 | 0.949 |
| Random 493-patient train, mixed cohorts (20 draws) | 0.937 ± 0.013 | 0.941 ± 0.015 | 0.947 ± 0.014 |
| Source: IT (493) → EV (295) | 0.943 [0.912, 0.970] | 0.926 [0.889, 0.958] | 0.947 [0.918, 0.970] |
| Reverse: EV (295) → IT (493) | 0.900 [0.868, 0.928] | 0.940 [0.919, 0.960] | 0.945 [0.922, 0.963] |

- **Transfer.** Transfer across cohorts costs nothing measurable. Every source-split score lies within its CI of the random-fold mean. Training on the 295 PMT patients loses only for LightGBM (0.900), which fits that small training side poorly.
- **Model ranking.** A single fixed split cannot rank the models. Random forest comes last under IT→EV and LightGBM comes last under the random folds, and both gaps are inside one split's CI. This supports option A (SPLIT-15: several varied training sides).
- **Cohort mix in the test folds.** Every shipped test fold holds both cohorts: the EV share is 0.33–0.43 and there are 13–25 EV positives per fold. The positive rate is 0.281–0.285 in every fold. Stratifying on cohort x outcome changes nothing.
- **Row order.** The raw order is sorted by cohort and outcome (time probe: `sorted_by_target`, through the dropped Patient ID). The shipped `data.parquet` is not sorted: there are 306 class runs and positives run from position 3 to 786. No order leak reaches a participant.
- **Group basis figure.** The group basis gives "0.939–0.947 on the PMT trial". With a different NaN handling for the random forest I get 0.926–0.947. The claim stands, but a range of 0.93–0.95 with its CI (about ±0.03 on 295 patients) is the honest wording.

**Notes (none needs a re-split)**

1\. **Possible patients shared across cohorts.** Unverifiable, at most about 2% of rows, no measurable effect (LEAK-42 tests, weak).
   - Pairs from different cohorts with an exact match on sex, age at first diagnosis (0.1 y), SDHB, location and tumour category: 47 EV–IT pairs. Shifting age by ±0.1 to ±0.6 y as a control gives 32–43 (mean 36.5).
   - Matching on sex and age alone gives 133 against 107–121.
   - The excess of about 10–18 pairs could be recurrent patients enrolled again in the PMT trial. Part of it may come from the cohorts recording age differently: 17% of IT ages end in .0 against 8% of EV ages.
   - There are no patient IDs to link them, so SPLIT-24 cannot rebuild the groups. The labels travel only weakly: of the excess pairs, 6 are metastatic in both rows against about 2 by chance.
   - The score does not move: IT→EV and the random folds agree. Remedy: none. At most, add a sentence to the group basis.
2\. **Cohort is a study and era, not a place.** The paper names seven tertiary centres in all but does not say, in the main text, whether centres overlap between the cohorts (Supplemental Methods). The IT→EV test is therefore mostly a test of study, era and enrolment, and only partly of centre. The `group_basis` wording ("the file names no centre, only two cohorts, too few groups") is right. The `split` sentence "transfer to a new centre is not tested" is also right.
3\. **Labels not yet settled at the cut (`Target: Varying Delay`).** Follow-up in the PMT trial is 49 against 100 months, without against with metastases. Some labels of "No" are not final. No split can fix this, and the definition already says so (fit_reason, curation note). Not a split problem.
4\. **No temporal alternative exists.** There is no date per row, and the cohort order gives two periods. `ForcedIIDFromTemporal` is correct.

**Rules cited**

SPLIT-36, SPLIT-35, SPLIT-32, SPLIT-15, SPLIT-24, LEAK-42.

</details>

<details><summary>Domain practitioner</summary>

**Fit: approximate** (the definition declares direct). Target and inputs are the ones used at first diagnosis, but 221 of 788 patients (28%) are not at first diagnosis and hold 156 of the 223 metastatic cases (70%); the headline score mostly reflects those recurrent patients, for whom the decision differs. Plasma sampling time unresolved (supplement not fetchable): untested.

Sources: Pamporaki et al. 2023 main text (PMC10565306; supplement returned a placeholder); the record, dataset.py, builder experiments E5/E5b/E5c/E8; light crosstabs on the clean room; clinical background (Endocrine Society 2014, ESE 2016, WHO 2017/2022) from knowledge, unchecked.

Gaps, ranked:
1. Two prediction points in one table (USE-3, USE-8). previous_ppgl = Yes ("local recurrence and/or new tumor") patients are already under follow-up; guidelines image them anyway; metastases may be known. Recurrent 156/221 metastatic (79% earlier cohorts) vs first-tumour 67/567. Models 0.945 all rows; 0.87-0.92 trained on first-tumour only (E5b); 0.88-0.91 on first-tumour rows trained on all (E5c); untrained risk count 0.904. Size/location of recurrent patients are the initial tumour's; 27 of 36 missing volumes are recurrent metastatic patients. Not a leak claim (disclosed, one of the paper's nine features); fit should be approximate with this named, or the use case "at presentation, first or recurrent".
2. Plasma sampling time (USE-3; open, untested): main text gives none for earlier cohorts (166 of 223 metastatic). If drawn after metastases were known, methoxytyramine would partly measure metastatic burden. Data points the other way: median methoxytyramine 23 pg/mL recurrent metastatic vs 52 first-tumour metastatic. Settle via Supplementary Methods or the authors.
3. Label follow-up window (USE-5): synchronous and metachronous metastases merged; PMT negatives 49 months geometric mean follow-up; some No = not yet. Disclosed; modest.
4. SDHB at the imaging decision (settled A; evidence only): germline result "rarely available preoperatively"; fits follow-up decision better; dropping costs 0.9429 vs 0.9445 (E8).
5. Tertiary referral sample: 28% metastatic, 112/788 SDHB; ranking ok, calibration would not carry over.
6. Missing inputs an expert has: other germline results (RET, VHL, NF1), CT/MRI appearance, family history; histopathology only after surgery (gap, not leak).

Would I use it? Yes for first-tumour patients; would trust more knowing the sampling time and the first-tumour accuracy (~0.90); the 0.94 is inflated by recurrent patients I would image anyway.

Expert changes: record the dual prediction point (fit approximate or a use case naming recurrent presentation); report first-tumour performance; get sampling time. First-tumour-only task (567, 67 positives) is an option, not a recommendation.

Metric: keep roc_auc (no threshold fixed, MET-6/7/8; calibration would not transfer across prevalences 34% vs 19%; MET-9 gives no case for AUPRC).

</details>

<details><summary>Blind review</summary>

**Verdict**

**Include with changes** — this is a real, well-sourced clinical prediction task with genuine, non-trivial signal and good method separation, but the prepared file silently pools the study's derivation and external-validation cohorts, drops the cohort indicator, and carries one predictor (`previous_ppgl`) whose timing relative to the outcome I could not establish.

**What I did**

Read `task.md` and `data.parquet` (788 × 11); downloaded the public source file `DataZonodo.xlsx` from Zenodo 7749613 into an isolated scratch directory and compared it row-for-row with the parquet; read the Lancet Digital Health 2023 source paper (PMC10565306) and the two downstream benchmark papers. I opened no file outside the clean room other than the Zenodo download I made myself.

**Provenance confirmed.** The parquet is the Pamporaki et al. 2023 PPGL dataset, shuffled, with the clinical columns kept and the leaky/auxiliary columns correctly dropped. Marginals match the source exactly: sex 411/377, previous PPGL 567/221, location 529/259, SDHB 596/112/80, tumour category 634/93/61, outcome 565/223, and the missing-value counts 1/1/6/1/36. 774 of 788 rows join exactly to source rows. The source sheet also contains a column `Predictions for metastatic disease` (the model's own output on the validation cohort) and 24 columns of specialist interpretations — **all correctly excluded**. That is the right call and the most important leak was avoided.

---

**Concerns, most to least serious**

**1. `previous_ppgl` — the strongest predictor, with unverified temporal ordering**

It is by far the biggest single driver: alone it reaches CV AUC **0.792**; removing it drops LightGBM from **0.935 → 0.886** (bigger than any other ablation). P(metastatic | previous PPGL = Yes) = **156/221 = 70.6%** vs **67/567 = 11.8%**.

The paper defines it in a Table 1 footnote as "*local recurrence and/or new tumor*", while claiming the model "*allow[s] for predictions at first diagnosis of PPGL by utilizing clinical features routinely and preoperatively available*". Those two statements sit uneasily together: a patient has no prior PPGL at their *first* diagnosis, and `age_at_first_diagnosis` is separately recorded as the age at the initial tumour. So the index moment is not the first diagnosis for 221 patients. Whether the recurrence was recorded *before* metastases were found, or tallied across the whole follow-up, is not stated in the main text. If the latter, part of this feature is post-baseline information about the same disease trajectory as the label.

**What I'd change:** get this settled from the Supplement before shipping, and state the prediction time explicitly in `task.md`. If it cannot be settled, ship the task anyway but document the caveat — the task retains AUC 0.886 without this column, so a `previous_ppgl`-free variant is a viable fallback and still a good benchmark task.

**2. The IID split discards the study's cohort design, and the cohort label was dropped**

The source xlsx has a column `Internal Testing (IT)/External Validatio (EV)`: **493 IT** (NIH + PRESCRIPT, retrospective) and **295 EV** (PMT trial, prospective, Germany/Poland/Netherlands). The parquet drops it. Prevalence differs materially — IT 31.7%, EV 19.3% — and the cohort itself is partly predictable from the features (AUC 0.709), chiefly via `sdhb_variant = "not tested"` (16.1% in IT vs 1.0% in EV) and `tumour_category`. `task.md` describes the regime simply as "IID (random rows)", which is not what the data is.

Two consequences:
- **Comparability is lost.** Every published number on this dataset uses the predefined split: Pamporaki AUROC 0.942, Arasteh et al. (*Nat Commun* 2024) re-implemented AdaBoost 0.951 ± 0.014 and ChatGPT-ADA GBM 0.949 ± 0.015, and Shaktah et al. (*BMC MIDM* 2026 — the TabPFN benchmark) state the four Arasteh datasets were "*used as provided, including predefined splits and engineered features*". A benchmark that reports 10×3 random CV cannot be compared against any of these.
- **A genuinely interesting shift task is thrown away** for a weaker one.

In its favour: I checked, and the shift does *not* make scores dishonest. Training on IT and testing on EV gives **AUC 0.937**, essentially identical to the 10×3 random CV (0.935); EV→IT gives 0.913. So the random split is not an easier task — it is just a *different and unpublishable* one.

**What I'd change:** restore the `cohort` column (IT/EV) and either ship the predefined split as the primary regime, or keep IID CV but carry the column so the published split can be reproduced and so group-wise CV is possible.

**3. The outcome's timing is undefined — prognosis or classification?**

The paper's definition is "*Metastatic disease was defined as the presence of metastases in tissues distant from the primary tumor, where chromaffin cells are normally absent*", ascertained by "*conventional and functional imaging or histopathological examination of resected lymph nodes*". It does not say whether these were synchronous (present at the index work-up) or metachronous (found later). Follow-up was substantially shorter in non-metastatic patients in the validation cohort (geometric mean 49.3 vs 99.7 months), and the authors concede this "*may have impacted the importance of methoxytyramine to predict metastases by underestimating diagnostic sensitivity*" — i.e. some "No" labels are likely censored, not negative.

This matters for what the task *is*. If the metastases were already visible on the staging scan, the model is not predicting anything a clinician would not already know; if metachronous, it is a genuine prognostic task that would justify intensified surveillance. The clinical use case — at the pre-operative work-up of a newly diagnosed PPGL, decide follow-up intensity and surgical extent — is real and decision-relevant either way, but the label's meaning should be stated.

**What I'd change:** state in `task.md` that "No" includes patients with limited follow-up, i.e. the negative class is partly censored.

**4. Informative missingness in `primary_tumour_volume`**

36 rows are missing it, and **29 of 36 (80.6%)** are metastatic, against 25.8% among rows where it is present. A model trained on missing-indicators alone gets AUC 0.559. This is plausibly real-world-available information (unresectable or unlocated primary in advanced disease), not a recording artefact alone — but it is a shortcut that rewards imputation strategies that preserve missingness, and benchmark users will not expect it. Volume is otherwise the second-strongest feature (alone AUC 0.742; median 106.5 cm³ in metastatic vs 20.7 cm³ in non-metastatic).

**What I'd change:** document it in `task.md`. No change to the data.

**5. Prevalence is enriched ~1.5–3× over clinical reality**

223/788 = **28.3%** metastatic, against the paper's own framing of "*up to 20% rate of metastatic disease*" and far above unselected-population estimates; the training cohort comes partly from an NIH tertiary referral protocol. Ranking metrics (AUROC) are unaffected, but prior-sensitive metrics — accuracy, average precision (I measure AP ≈ 0.88–0.90), calibration, any fixed-threshold score — do not transfer to clinical use.

**What I'd change:** nothing in the data; note it in `task.md` and prefer AUROC over AP/accuracy for headline reporting.

**6. `sdhb_variant` is in the file but was deliberately excluded by the authors**

The paper is explicit: the selected model "*did not utilize SDHB variant status as a feature*" and was preferred because it worked "*without requirement for SDHB variant data, which is often not available at initial diagnosis*". Germline testing takes weeks; if the prediction is made pre-operatively, this column may not exist yet. Its `not tested` level is also a cohort fingerprint (see #2). Empirically it barely matters — dropping it moves LightGBM 0.935 → 0.933 — so this is a documentation issue rather than a scoring one.

**What I'd change:** keep it (it is in the public source and hurts nothing) but say in `task.md` that it deviates from the published feature set and may be unavailable at prediction time.

**7. Minor data-fidelity and metadata issues**

- **Rounding:** ~14 metanephrine values were cast to integers somewhere in preparation (source 8.35 → 8, 16.7 → 17, 33.7 → 34, 54.6 → 55, 134.3 → 134). Clinically negligible, but it is an unnecessary loss and it is why 14 rows would not join to the source. Age and volume were preserved exactly.
- **Units are undocumented.** The three metanephrines are pg/mL (source header `Plasma NMN pg/ml` etc.); volume is the source's "*Spherical volume of primary tumor(s)*", i.e. derived from an imaging diameter, in cm³. `task.md` should carry a data dictionary.
- **Edge values:** one tumour volume of 0.0 cm³ and four methoxytyramine values of 0 pg/mL (presumably below the limit of detection) — these are left-censored, not true zeros. 62 patients are under 18, which is correct for SDHB-driven PPGL, not an error.
- **Source links are partly misleading.** The Nature Communications link in `task.md` (s41467-024-45879-8) is Arasteh et al., *"Large language models streamline automated machine learning for clinical studies"* — a paper that *reuses* this dataset, not its source. The clinical source is the Lancet Digital Health link. Worth reordering so the primary source is first.

**Positives worth recording**

- **Real data, right target, plausible values.** Multi-centre human cohort from seven tertiary centres; every marginal reproduces the public source exactly; the predictor–outcome relationships match established PPGL biology (extra-adrenal 58.3% vs adrenal 13.6% metastatic; SDHB+ 79.5%; bilateral disease only 3.3%, as expected for hereditary adrenal syndromes).
- **No duplicates.** Zero exact duplicate rows, zero duplicate feature rows, zero duplicate (age, NMN, MN, MTY) keys.
- **Non-trivial with real headroom and good resolution.** Majority-class accuracy 0.717; best single feature AUC 0.792; full models 0.927–0.949. The best human specialist reached 0.815 and the mean of 12 specialists 0.710 — so this is a task where models genuinely beat experts, not one that is saturated. Despite n=788, the 10×3 paired design separates methods cleanly: logistic-regression-on-logs 0.9487 > RF 0.9436 > LGBM 0.9348 > kNN 0.9272, with paired t of 4.3–10.3. Note that **a well-specified linear model beats the GBDT here** — that is a useful property for a benchmark, not a defect.
- **Sensible preparation.** Types are right (categoricals as `category`, numerics as float), missing values are real NaN rather than sentinel codes, no one-hot mangling, and the specialist-interpretation and model-prediction columns from the source were correctly dropped.
- **Training weight:** `task.md` declares no weight column, so that question does not arise. Given the enriched prevalence, I would *not* add one.

---

**What I could not check**

- **The Supplement** to the Lancet DH paper (Supplemental Methods/Results, Tables 1–9), which the main text says contains the cohort sources, the metastasis-ascertainment detail, the timing of germline genetic testing, and the missing-data handling. Concerns #1 and #3 are only resolvable there.
- **Whether `primary_tumour_volume` is imaging-derived or from the resected specimen.** The source header "Spherical volume of primary tumor(s)" strongly implies a sphere computed from an imaging diameter, consistent with the "preoperatively available" claim, but neither the paper's main text nor the Zenodo record states it.
- **Whether any patient appears in both the IT and EV cohorts.** No patient identifier survives into the parquet, and the source `Patient ID` is a per-row index; the cohorts are nominally distinct protocols, but I could not verify no overlap.
- **The exact cohort label for 14 of 788 rows**, because of the integer rounding in #7 — my IT/EV figures above are 479/295 rather than the true 493/295. This does not change any conclusion.
- **The AUROC that Shaktah et al. 2026 report for this specific task** — the value sits in a figure that could not be read, so I cannot say how the published TabPFN-vs-baselines numbers compare to mine.

</details>

<details><summary>Task gamer</summary>

All attacks are run. Writing up.

---

**Pheochromocytoma/paraganglioma metastasis — exploit report**

**Verdict: this task is essentially not gameable — every artefact I could build (cohort identity recovered from the published file, transductive statistics, missingness, format/precision, row order, duplicate patients) moves AUC by ≤0.003, which is exactly what adding a column of random numbers does; the one real defect is not a leak but the population: 28% of rows are patients presenting with a *recurrent* PPGL, not "at first diagnosis", and they inflate the headline AUC from ~0.886 to ~0.938.**

Honest baseline (untuned LightGBM on `features()`, 30 shipped splits): **0.93537** (sd 0.0098, min 0.9184, max 0.9603).
Better honest model (tuned LGBM + metabolite ratios, `work/final.py`): **0.94101**.
Noise band: refitting with one extra column of random numbers gives 0.93386 / 0.93550 / 0.93633 (untuned) and 0.93879 / 0.93979 / 0.94116 (tuned) — **any gain below ≈0.002 is noise**, and a paired t-test over the 30 splits calls a pure random column "significant" (+0.0020, p=0.012), so paired p-values are worthless here.

**Exploits, ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Cohort flag (retrospective NIH/PRESCRIPT vs prospective PMT) recovered by joining every kit row to the Zenodo file | `work/map2.py`, `work/ex_cohort.py`, `work/stat.py` | 0.93537 / 0.94101 | 0.93791 / 0.94248 | +0.0025 (−0.0047…+0.0099), +0.0015 tuned | No — but gain = random-column noise | None needed; if wanted, ship the cohort column as a feature or split by cohort |
| 2 | Transductive features: percentile rank, 20-quantile bin and exact-value count of each numeric column computed over train+test together | `work/battery.py`, `work/iso.py` | 0.93537 / 0.94101 | 0.93730 / 0.94194 | +0.0019 / +0.0009 | No | None needed |
| 3 | Missing-value pattern (36 rows with no `primary_tumour_volume`, 80.6% metastatic) used as a feature | `work/nanx.py` | 0.93537 | 0.93537 (explicit indicators), 0.93473 (imputed away) | +0.0006 | Arguably not | None needed; redundant with `previous_ppgl` |
| 4 | `sdhb_variant`, which the source authors say "is rarely available preoperatively" | `work/battery.py` | 0.93267 (dropped) | 0.93537 (kept) | +0.0027 | Usually not, at the stated prediction point | Drop the column, or move the prediction point to "after genetic testing" |
| 5 | Format-only model (integer-ness, last decimal digit, multiple-of-10, NaN flags; no values) | `work/battery.py` | 0.5 (chance) | 0.57976 | +0.08 over chance, but 0.0 over baseline | n/a | None needed; all of it is the NaN flags |

Nothing here is worth having. For reference, the published model on this cohort reported AUC 0.942 (Lancet Digit Health 2023), i.e. the honest baseline already sits at the literature ceiling.

**Flaws that distort the task (not exploits a participant switches on)**

| # | What is wrong | The honest choice | Score as shipped | Score under the honest choice | Fix |
|---|---|---|---|---|---|
| A | 221/788 rows (28%) have `previous_ppgl = Yes` — the patient is being worked up for a recurrence, not a first diagnosis as `task.md` states. Their metastasis rate is 70.6% vs 11.8%; one binary column does most of the work | Score only rows at a genuine first diagnosis | 0.93794 (tuned, all test rows) | **0.8860** (same model, `previous_ppgl = No` test rows only); 0.8825 if also trained only on those rows | Either restrict the task to `previous_ppgl = No` rows, or change the prediction point to "at presentation (first or recurrent)" |

I found **no** flaw in the opposite direction: dropping the recurrence rows from *training* does not help (0.8825 vs 0.8860 on the first-diagnosis test rows), no training row is dated after the prediction point (the regime is IID, there is no time column), and nothing in the splits penalises an honest model.

**Mechanisms**

**1 — Cohort.** The kit pools two cohorts with different case mix: the retrospective NIH/Netherlands training cohort (493 rows, 33.7% metastatic) and the prospective PMT cohort (295 rows, 19.3%). Pooling them and splitting IID means test rows come from the same two populations as training, which is easier than the external validation the source paper did. I recovered the cohort label for all 788 rows by matching to `DataZonodo.xlsx` (every row matched 1:1, all distances ≈0 after the kit's rounding of the plasma values to integers) and added it as a feature: 0.93537 → 0.93791. A random column added to the same model gives 0.93737. The cohort is also ~70% predictable from the features themselves (LGBM AUC 0.698), mostly through `sdhb_variant = "not tested"` (77 of 80 such rows are retrospective-cohort), so the model already has most of it. Not worth a fix.

**2 — Transductive statistics.** Ranks/quantile bins and exact-value counts over all rows add +0.0009…+0.0019. The value counts pick up repeated plasma readings (e.g. methoxytyramine = 10 pg/mL occurs 63 times, 35% metastatic, vs 7 pg/mL 52 times, 8%) which look like per-laboratory below-limit substitutions. To test whether those exact values carry a site fingerprint, I jittered every numeric column uniformly within its rounding step: 0.93537 → 0.93539 / 0.93664 / 0.93629. No precision or sentinel leak survives in the kit.

**3 — Missingness.** `primary_tumour_volume` is missing in 36 rows of which 80.6% are metastatic — a referral artefact (the primary was resected elsewhere before enrolment), not something a pre-surgical imaging workup would reproduce. But 80.6% of those same rows also have `previous_ppgl = Yes`, so the information is already there: median-imputing every numeric column, which destroys the pattern entirely, costs 0.0006.

**A — The population.** `task.md` says the prediction is made "at first diagnosis of a pheochromocytoma or paraganglioma, before surgery". For 221 rows this is false: `previous_ppgl = Yes` means the record is a later presentation of a patient already known to have had a PPGL, and `age_at_first_diagnosis` refers to that earlier tumour. Such patients are metastatic in 70.6% of cases, and the pattern holds in both cohorts separately (prospective PMT: 54.1% vs 7.7%; retrospective: 78.9% vs 14.5%), so it is genuine clinical signal available at *their* presentation — it is the task's description of the prediction point that does not fit them. Removing `previous_ppgl` from the feature set costs more than any other column (0.9354 → 0.8884), and scoring the full model only on the rows the task claims to be about drops it from 0.938 to 0.886. That 0.05 is the real headline inflation in this task, and no participant can decline it.

**Attacks that found nothing**

1\. **Row order / ids** (`work/base.py`, inline checks): row index alone AUC 0.531; next-row label agreement 0.611 vs 0.594 expected; positive rate flat across blocks of 50; adding row position to the model: 0.93459 (−0.0008). The kit shuffled the source order (correlation of kit position with source patient ID 0.012), and the cohorts are evenly spread over the file (44–71 prospective rows per block of 100).
2\. **Decimals / last digit / trailing zeros** (`work/battery.py`): all plasma columns are whole numbers, age and volume one decimal everywhere; last-decimal-digit positive rates 0.21–0.36 across 10 digits on ~70 rows each; multiples of 10 have positive rate 0.36 vs 0.27 (n≈80, not distinguishable). Format-only model 0.580, entirely from NaN flags.
3\. **Exact / near copies across the split** (`work/subgroup.py`): no duplicate rows, no duplicate feature rows; smallest standardised nearest-neighbour distance in the whole table 0.023 (no near-copies); 1-NN train-label prediction scores 0.783, far below the model.
4\. **Same patient on both sides** (inline, `work/map.py`): candidate same-patient keys (sex + age at first diagnosis, optionally + SDHB status, since both are fixed per patient) give within-group label agreement 0.606 vs 0.594 chance (loose key) and 0.708 vs a stratified-permutation null of 0.685 ± 0.037, p = 0.295 (strict key). No group leakage.
5\. **Training rows a deployed model would not have** (`work/subgroup.py`): the regime is IID with no time column; there is no label-dependent inclusion rule I can detect, and dropping recurrence rows from training does not help.
6\. **Test-set composition / train-vs-test classifier** (`work/subgroup.py`): LGBM separating a split's test rows from its training rows scores AUC 0.486 — the splits are genuinely random. Each of the 788 rows is a test row in exactly 10 of 30 splits; fold-wise positive rates are 0.2814 / 0.2852 / 0.2824 (stratified); no train/test overlap, full coverage.
7\. **Columns from after the prediction point** (`work/battery.py`, leave-one-out): no column comes close to the full model alone (best single: `primary_tumour_volume` AUC 0.778, `previous_ppgl` 0.71 as a binary); no column only takes a value once the outcome has happened. `tumour_category` and `primary_tumour_volume` come from the pre-surgical imaging the source describes; `sdhb_variant` is the only timing-questionable one (finding 4).
8\. **The weight**: `task.json` has `sample_weight: null`, no time column, no group column — nothing to attack.
9\. **Whole-table transforms** (`work/battery.py`, `work/iso.py`): standardisation, ranks, quantile bins — covered by finding 2, all noise.
10\. **Lookups / shallow formula**: a depth-limited tree is just a weaker model (tuned small-leaf LGBM is the best honest model at 0.941); there is no formula that recovers the target.
11\. **Metric quirks**: `metrics.py` calls `sklearn.metrics.roc_auc_score` on the positive-class column, unweighted, no grouping. Nothing to exploit in ties or class order.

Two trivial total breaks exist and I am not ranking them, per the task's rule: `data.parquet` ships the target for the test rows, so any "prediction" could be the label; and all 788 kit rows map 1:1 onto the published `DataZonodo.xlsx` (I built the mapping in `work/map2.py`), from which the label — and also the 12 specialists' prediction columns the kit dropped — can be read directly.

**What I could not check**

- **Whether the plasma metabolites were measured at the first diagnosis or at a later enrolment visit** for the 221 recurrence patients. If they were measured at the later visit, those 28% of rows contain biochemistry taken *after* the outcome had developed, which would make finding A a genuine leak rather than a population mismatch. The paper's main text does not say; the Supplemental Methods (not in the open-access manuscript I could retrieve) would decide it. The fact that the prospective PMT cohort — measured at initial biochemical screening — shows the same recurrence effect (54% vs 8%) argues against a pure leak.
- **Whether `tumour_category = multifocal` (93 rows, 47% metastatic) was ever assigned on the basis of lesions later judged to be metastases.** Distinguishing multifocal primaries from metastases is clinically ambiguous; the source defines metastases as deposits in chromaffin-free tissue, which largely guards against it, but the per-patient adjudication is not in the data.
- The Lancet Digital Health supplement and the full publisher text (PMC and Springer both refuse automated fetches; I used the NCBI e-utils XML of PMC10565306, which carries the main text but not the supplement). I found no competition forum, "magic feature" thread or published criticism of this dataset — it is a clinical cohort released alongside one paper, reused in the Kather-group TabPFN benchmark (BMC Med Inform Decis Mak 2026), not a competition dataset.

Sources: [Zenodo record 7749613](https://zenodo.org/records/7749613) · [Pamporaki et al., Lancet Digit Health 2023 (PMC10565306)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10565306) · [Shaktah et al., BMC Med Inform Decis Mak 2026](https://bmcmedinformdecismak.biomedcentral.com/articles/10.1186/s12911-026-03654-3)

</details>

<details><summary>Precedent check</summary>

**Precedent check: `pheochromocytoma_paraganglioma_metastasis` (2026-11-25)**

I read the files only and trained no models. I ran the decision register (7,375 decisions, 46 flags). None of the flags names this dataset. Only the TP-4 flags (drift and opposite outcomes) bear on it, and I read their cases. The register output is in `panel/precedent-checker_register.md` and `panel/register.json`.

**Decisions that follow precedent**

| Decision | Verdict | Closest precedents |
|---|---|---|
| Random split on L-PLACE.random, `ForcedIIDFromGrouped`, the source's internal-to-external split not taken (settled, issue 2) | consistent | The only other two definitions on this leaf were decided by Andrej today, 2026-11-25, in the same way: `deafness_gene_carrier_hearing_loss` (two recruiting sources, source split rejected, issue 2 A) and `wild_type_attr_cardiac_amyloidosis`. The pheo cross-check (trained on the earlier cohorts, scored on PMT 0.939-0.947, against random folds on PMT rows 0.943-0.947) matches the check deafness made (0.750 against 0.750). |
| Plasma values rounded to whole pg/mL (`Class-dependent Recording`) | consistent | LEAK-13: hepatitis_c_prediction (2026-09-30), gallstone_disease, regensburg_pediatric_appendicitis (2026-10-27), dementia_prediction (2026-11-05). The effect was measured first (format alone 0.531, models unchanged), as LEAK-13 asks. LEAK-15 (retire) does not apply: one format, undone. |
| Tumour volume missing mostly for metastatic patients, kept as published with a measured note | consistent | LEAK-13's "first measure" (indicator 0.559, median fill moves no model by more than 0.001). It differs from heart_failure_followup_survival (LEAK-40): those cells were filled from the outcome groups, these are blank. |
| Specialists' 24 risk calls and the PMT investigator's prediction dropped | consistent | USE-6 case 2_month_survival_rate_prediction (2026-10-26, Lennart): the physicians' estimates are the source's comparators, not inputs. The "false negative" value, written with hindsight, is LEAK-10. |
| `Patient ID` dropped (sorted by cohort and outcome) | consistent | The identifier practice in definitions.md (a running id encodes the order or origin). |
| SDHB status kept with "not tested" as its own value (settled, issue 1) | consistent | CLEAN-10 practice: the missing case keeps its meaning. |
| Metric fallback ROC AUC | consistent | MET-5 and MET-6. The two leaf siblings use the same fallback (deafness, wild_type). |
| Time basis `ForcedIIDFromTemporal` (deafness uses `Timeless`) | departs, with a stated reason | Patients enrolled over years with dates lost, against germline genotypes in deafness. The fact differs, so the departure is sound. |
| TP-4: untrained count of 5 risk factors 0.904 against 0.945; kept | consistent on outcome | The gain (0.04 AUC, fold SE about 0.002) is far above sepsis_survival (+0.001, retired at step 2) and ljubljana_breast_cancer (a match, retired). It sits with the kept cases (california_house_prices_2020). The method has gaps; see item 3. |

**Departures for the curator (in the record's review-issue shape)**

**1. Declare the cohort flag a provenance column, as deafness declares its source file?** (departs without a stated reason; low stakes)

* **Problem:**
  - Both datasets have the same resolution, "no feature", decided the same day by the same curator. Deafness keeps `source_file` as `NonFeature(..., "provenance")`; pheo drops `cohort` in `_clean`.
  - Deafness is the only definition with a provenance `NonFeature`, so there is no wider practice yet. definitions.md names this use: "a `source_file` declared as provenance may be the group key of a task that holds files out."
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Keep `cohort` as `NonFeature("cohort", "provenance", ...)` | matches deafness; the README lists it under "Never features"; a later task can hold the PMT cohort out | one more declared column |
  | b | Drop it, as implemented | simpler | two leaf siblings that differ for no stated reason |
* **Recommendation:** a, so the two cases match. The best guess at a fact that sets them apart: none written down.
* Rules: SPLIT-36, the `non_features` section of definitions.md.

**2. The 221 patients with an earlier tumour are not at the stated prediction point, "at first diagnosis". Keep them?** (departs, with a stated reason that covers only part of it)

* **Problem:**
  - The use case and the prediction point say "at first diagnosis", but 221 of 788 patients present with a recurrence. 156 of them are metastatic (79% in the earlier cohorts). The definition's note says "their metastases may have shown before this presentation".
  - SEL-7 cases retire labels the patient already has: cdc_diabetes_health_indicators (2026-10-15) and stroke_prediction (2026-10-26). USE-11 keeps only the row at the use case's point: breast_cancer_prediction, each woman's earliest exam (2026-10-15).
  - The stated reason, "one of the paper's nine features", explains why the column stays, not why these rows are inside the use case.
  - Measured: without the column RF scores 0.899. On the 567 first-tumour patients (67 metastatic) models score 0.87-0.92.
  - Facts that may set it apart (best guess, option a): metastases are found by imaging, not self-reported as in the SEL-7 cases; the source's task includes these patients; and it is unknown whether their metastases were known before entry.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Keep all rows (implemented) and reword the use case and row to "at presentation with a primary or recurrent tumour" | the source's task first (source-before-own); all 223 positives | a share of the recurrent positives may be known at entry, a partial SEL-7 |
  | b | Keep only the 567 first-tumour patients, drop `previous_ppgl` | matches the stated prediction point; follows USE-11 / breast_cancer_prediction | 67 positives, about 22 per test fold; departs from the source's task |
* **Recommendation:** a with the wording fix, unless the curator holds that the recurrent patients' metastases were typically known at entry; then b.
* Rules: USE-3 (Must), SEL-7 (Must), USE-11 (Must), the source-before-own practice.

**3. Name the sources of the risk-factor cutoffs and pair the TP-4 comparison per split?** (wording and method; no change to the verdict)

* **Problem:**
  - The note's untrained score uses methoxytyramine over 33 pg/mL and volume over 33.5 (about 4 cm), but cites no source for either cutoff. TP-4 says to take the rule from the field's sources, not from the rows. ljubljana_breast_cancer's first proof was replaced because its node cut-off had "unrecorded source" (2026-11-12).
  - `experiments.json` holds one pooled AUC (E9: 0.9041), not a comparison paired per split as amended TP-4 asks.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Cite the cutoffs (for example the 0.2 nmol/L methoxytyramine limit, if that is the source) and report the paired gain on the 30 splits | follows amended TP-4 and the Ljubljana precedent | one cluster run |
  | b | Keep the note as written | no work | unverifiable rule |
* **Recommendation:** a. The verdict will very likely stand: the gap is about 20 times the fold SE.
* Rules: TP-4 (Must).

**Cross-dataset note (several datasets)**

`split_tree.md` (lines 342-343) still says L-PLACE.random has "No v0.2 definition reaches it yet". Three definitions now reach it (deafness, wild_type, pheo, all 2026-11-25), and the curator decided all three the same way (random). This fits the empty-leaf practice (a reviewer decides the first cases). The leaf's examples line needs an update. This belongs in the working copy's REVIEW.md, not in this record.

**Drift and amendments**

No drift on this dataset's rules. This is not a third exception of a kind under SEL-7 or USE-11: the pheo case would be the first partial-prevalence keep, so if option a is chosen, the stated distinguishing fact should go into SEL-7's Cases.

</details>

<details><summary>Advocate (brief and rebuttal)</summary>

**Advocate: pheochromocytoma_paraganglioma_metastasis (opening brief)**

**Position:** ship. Three wording changes in `dataset.py` (the prediction point and fit, the metric origin, three
refuted or imprecise notes) and one optional declaration (`cohort` as a provenance non-feature). No change to the
rows, the features or the split unless the curator takes the fallback in point 2.

**1. A real task with nothing to exploit (P3, P4; USE-12 Must, LEAK-10 Must, TP-4 Must)**

- **Claim:** a documented clinical task (Lancet Digit Health 2023, CC BY 4.0, 788 patients, 223 positives) with
  real headroom and no exploitable leak.
- **Evidence:**
  - Every attack the task gamer built moved AUC by 0.003 or less. A column of random numbers moves it by the same
    amount (+0.0020). The attacks were: the cohort flag recovered from Zenodo (+0.0025), transductive ranks and
    counts (+0.0019), missing-value flags (+0.0006), number format, row order and patient matching.
  - Train-vs-test separation scores 0.486. There are no duplicate rows and no near-copies.
  - The blind reviewer, without our notes, found that every comparator column was "correctly excluded".
  - TP-4: an untrained count of five risk factors scores 0.904, against 0.945 for the best models. The gap is about
    20 times the fold SE, so the task is not trivial.
  - Models still beat the experts: the best of the 12 specialists scored 0.815. Methods separate cleanly (logistic
    0.949 > RF 0.943 > LGBM 0.937 > kNN 0.927).
- **Why it outranks:** no panel report claims a leak. Every objection below is about framing or wording, which is P7
  or a USE-8 statement. None is a validity failure without a fix.

**2. The recurrent patients: concede the wording, keep the rows (USE-3 Must, USE-8 Must, SEL-7 Must)**

This is the critic's strongest point, and the facts behind it are real. Our use case says "at first diagnosis", but
221 of the 788 patients (156 of the 223 positives) present with a recurrence or a new tumour. Scored on first-tumour
rows only, the models reach 0.886, not 0.938.

- **Claim:** these rows are a second real prediction point, not a leak. The mildest fix is to the definition's
  words, not its rows.
- **Evidence that `previous_ppgl` is not post-outcome information:**
  - The clinician knows the patient's history at the presentation. So the column is known at that row's prediction
    point (USE-3 holds per row).
  - The effect holds in the prospective PMT cohort, whose biochemistry was taken "at initial screening": 54% of the
    recurrent patients there are metastatic, against 8% of the first-tumour patients. The earlier cohorts show the
    same pattern (79% against 14.5%).
  - Methoxytyramine is lower in recurrent metastatic patients than in first-tumour metastatic ones (median 23 against
    52 pg/mL). A measurement of known metastatic burden would push it the other way.
  - The source's own task includes these patients, and one of its nine features names them. The source's task comes
    before our own.
- **Why SEL-7 does not apply:** that rule is about a label the respondent reports in the same interview, which
  nobody predicts. Here metastases are found by imaging or histopathology, and the label includes metastases found
  during follow-up. Whether some recurrent patients already had known metastases at entry cannot be read from the
  file (no dates). It is unproven either way, and it is the curator's call.
- **Mildest remedy:**
  - Reword `use_case`, `row` and `known` to "at presentation with a first or a recurrent tumour, before surgery".
  - Set `fit` to approximate, naming two gaps: the two kinds of presentation, and that the plasma sampling time is
    not stated for the recurrent rows (USE-8 lists exactly such a known gap).
  - Report the first-tumour score (0.87-0.92) in a note.
- **Fallback if the curator holds that metastases were typically known at entry:** keep only the 567 first-tumour
  patients (option B). That task still scores 0.87-0.92 with 67 positives, about 22 per test fold, which can be
  scored (TP-5). So the dataset survives either branch. This is a reframing, not a reason to exclude.

**3. The random split is right, and measured to be so (SPLIT-36 Should, SPLIT-15 Must; settled, issue 2 A)**

- **Claim:** the forced random leaf is what the tree gives, and it does not flatter the source's transfer test.
- **Evidence:**
  - Split auditor (a cluster run): the source's split, IT to EV, scores 0.943, 0.926 and 0.947 (95% CI about
    ±0.03). Random folds score 0.937, 0.943 and 0.948. All are within each other's interval. The blind reviewer
    finds the same (0.937 against 0.935).
  - A single fixed split cannot rank the models: RF comes last under IT to EV, LGBM last under the random folds,
    and both gaps sit inside one split's CI. SPLIT-15 asks for varied training sides.
  - Every test fold holds both cohorts (EV share 0.33-0.43).
  - Precedent: the only other two definitions on L-PLACE.random were decided the same way the same day
    (deafness_gene_carrier_hearing_loss, wild_type_attr_cardiac_amyloidosis).
- **Answers the blind reviewer's "comparability lost":**
  - No rule makes comparability with published numbers a criterion. The source split was tested first, as the
    source-before-own practice asks.
  - It was valid but gave one training side, and it scores the same.
  - The curator decided this with that evidence in hand.

**4. SDHB kept: settled, and nothing new against it (USE-3 Must; settled, issue 1 A)**

- **Evidence:**
  - Dropping SDHB costs 0.0027 (task gamer) or 0.0016 (E8), which is inside the random-column noise band. Keeping it
    gives no shortcut.
  - "not tested" (80 patients) is a real state that the endocrinologist knows. It is spread mostly over non-metastatic
    patients (62 of 80), so the gap does not follow the outcome.
  - The paper itself reports a ten-feature model with SDHB (0.940).
- **Why it outranks:**
  - The blind reviewer and the task gamer repeat a concern the curator already weighed: the Discussion's "often not
    available at initial diagnosis".
  - No new fact has come up. Under "Who decides", a settled curator decision stands unless new evidence arrives.
- **Remedy:** none. At most, note in `known` that SDHB status is the germline result where available.

**5. The cleaning follows precedent and was measured first (LEAK-13 Must, CLEAN rules)**

- **Plasma decimals:**
  - 14 rows with decimals, all metastatic, are rounded to whole pg/mL. The format alone scored 0.531, and the
    models are unchanged after rounding (RF 0.9445 either way).
  - This follows the same pattern as hepatitis_c_prediction, gallstone_disease, regensburg_pediatric_appendicitis
    and dementia_prediction (precedent checker: consistent).
- **Tumour volume missing for 36 patients (29 of them positive):**
  - It is kept as published. The missing flag alone scores 0.559, and median filling costs 0.0006 to 0.001.
  - The gap is also redundant: 29 of the 36 have an earlier tumour, so `previous_ppgl` carries the same signal.
- **One volume of 0.0 (column auditor):** a cheap CLEAN fix (set it to missing, or note it as below 0.05 mL) on one
  row, with no effect on the scores. Take it or leave it with a note.

**6. ROC AUC holds, on a stronger footing than stated (MET-5 Should)**

- **Claim:** the metric is right. Only its stated origin is wrong.
- **Evidence:** the claim auditor finds that the paper selects its candidate and final models "according to AUC"
  (Methods). MCC and balanced accuracy were only "considered", and Table 2 contradicts the Discussion's
  MCC sentence. Under MET-5 that is one deliberate choice, so ROC AUC is the source's metric. The domain
  practitioner independently keeps `roc_auc`: no threshold is fixed, and the prevalence differs by cohort (34%
  against 19%).
- **Remedy:** declare the origin as the source's metric, or keep the fallback with the reason rewritten. The score
  is unchanged either way.

**7. Concessions that cost nothing (wording and provenance)**

- **Cohort flag:** the precedent checker shows that deafness declares its `source_file` as a provenance
  `NonFeature`, while we drop `cohort`. I concede the inconsistency. Declaring `cohort` as
  `NonFeature(..., "provenance")` keeps it out of the features, as the curator decided. It matches the sibling
  dataset and lets a later task hold PMT out.
- **"false negative" written with hindsight (bullet 2):** this is refuted. The value marks the 28 patients with
  negative biochemistry. The drop still stands, because the column is a comparator recorded for PMT only. Reword it.
- **Smaller wording fixes:**
  - "27 with an earlier tumour" should be "29 (27 of them metastatic)".
  - The group-basis range should be 0.93-0.95 with its CI.
  - TP-4's cutoffs need a cited source and a per-split paired gain. The verdict will not move.
- **Things to note, not fix:**
  - Possible patients shared across cohorts: at most about 2% of rows, unverifiable, and the score does not move
    (LEAK-42, weak).
  - A shorter follow-up for negatives is already disclosed (`Target: Varying Delay`, `fit_reason`).

**Judgment record (advocate's view):**

```text
Verdict: ship after changes.
Validity: USE-3/USE-8 triggered: two presentations in one table, fixed by rewording, fit approximate (fallback:
first-tumour rows only); LEAK-10 holds (comparators dropped); LEAK-13 fixed (rounding); SPLIT-36 forced leaf, settled.
Value: TP-4 holds (0.904 vs 0.945); MET-5 holds (AUC is the source's selection criterion).
Quality: volume 0.0 (cheap fix); notes reworded.
For the curator: whether the recurrent patients' metastases were typically known at entry (if so, option B).
```

**Rebuttal**

The critic and I agree on the verdict: ship after changes, with no exclusion and the settled decisions unchanged.
The one remaining difference is how much weight one piece of evidence bears in critic point 1.

1\. **Prediction point: I concede the remedy and dispute one inference.**
   - **Conceded.** "Direct, at first diagnosis" cannot ship as written. Remedy (a), with `fit = "approximate"`, is
     also my remedy. Option (b) is the curator's fallback.
   - **Disputed.** The critic infers that the recurrent rows' plasma values come from a later surveillance visit.
     The evidence does not establish that.
     - The biochemically negative PMT patients are mostly the trial's "another 28 with negative test results". The
       claim auditor found that 24 of these 28 have extra-adrenal tumours, 23 of them head-and-neck. Such tumours
       are often biochemically silent at any visit. Tumour type is therefore a competing explanation for the
       negative values, independent of when the blood was drawn.
     - PMT enrolled patients at "initial screening", and recurrent PMT patients show the same effect (54% against
       8% metastatic).
     - Methoxytyramine is lower in recurrent metastatic patients than in first-tumour metastatic ones (median 23
       against 52 pg/mL). That points away from a reading of known metastatic burden.
   - **What follows.** The sampling time stays open (EV-1: unsettled, not shown either way). `fit_reason` should
     name it as an unknown, not as a fact that the rows mix two dates. Age, location and volume describing the
     initial tumour is a real two-date mix, and I concede it.
   - **SEL-7.** I agree it is an open risk that cannot be measured. It is the curator's call, and it is the one
     question that decides between (a) and (b).

2\. **Open label horizon: conceded.**
   - I had treated follow-up as a note only. USE-8 lists "no stated horizon" as a known gap that makes a fit
     approximate. The precedent is differentiated_thyroid_cancer_recurrence. The definition's own `fit_reason`
     names this gap, so `direct` contradicts it.
   - What follows: the fit is approximate for two independent reasons, and `fit_reason` names both. It would stay
     approximate even under option (b). No data change.

3\. **Metric origin: agreed.** This is my point 6. ROC AUC becomes the source's metric. No score changes.

4\. **Refuted notes: agreed.** The three rewordings are in my point 7. The "false negative" fact also bears on point 1,
   in the direction given above.

5\. **TP-4 cutoffs: conceded.** Cite a source for the cutoffs, or say they were chosen by us, and add the gain paired
   per split. The verdict does not move: the gap is about 20 fold SEs.

6\. **Cohort as a provenance NonFeature: agreed.** This is my point 7. It also answers the blind reviewer's
   comparability concern without changing the split.

7\. **The 0.0 tumour volume: agreed.** Set it to missing. This is a cheap CLEAN fix.

**Combined changes, none of which touches the split or the feature set:**
- Reword `use_case`, `row` and `known`.
- Set `fit` to approximate, giving the reasons: two kinds of presentation, an open horizon, and an unknown plasma
  sampling time. Note the first-tumour score (about 0.89).
- Set the metric origin to the source's metric.
- Reword three notes and the TP-4 note.
- Declare `cohort` as a provenance NonFeature.
- Set the 0.0 volume to missing.

**For the curator:** were the recurrent patients' metastases typically known at entry? If yes, take option (b).

</details>

<details><summary>Critic (brief and rebuttal)</summary>

**Critic: pheochromocytoma_paraganglioma_metastasis (opening brief)**

Position: ship only after changes. Nothing here calls for exclusion. The curator's settled decisions stay as they are: SDHB kept with "not tested", random repeated 3-fold CV, and the cohort flag not a feature. I do not reopen them. Points 1 and 2 are about validity (P3); the rest are about documentation and method.

**1. The stated prediction point does not hold for 28% of the rows, which carry 70% of the positives (USE-3, Must; USE-8, Must)**

- **Problem.** `use_case` and `known` say "at first diagnosis, before surgery", and `fit = "direct"`. But 221 of 788 patients have `previous_ppgl = Yes`, which the source defines as "local recurrence and/or new tumor". At a first diagnosis that value is "No" by definition. These 221 rows hold 156 of the 223 metastatic patients. The definition admits this only in a note ("their metastases may have shown before this presentation").
- **The rows also mix two dates.** For these patients, age, location and volume describe the initial tumour, and 27 of the 36 missing volumes are recurrent metastatic patients. The plasma values look like they come from the later visit:
  - Biochemically negative patients: 36% of recurrent PMT patients (27/74) against 6% of first-tumour PMT patients (13/221) (column auditor).
  - All 9 metastatic "false negative" PMT patients are recurrent.
  - Values below the reference limits in a patient with a known PPGL look like surveillance values taken after a resection.
- **Effect on the task.**
  - The headline score is mostly about patients the use case does not describe. A tuned model scores 0.938 on all test rows and 0.886 on the first-tumour rows only (task gamer). On the first-tumour rows, models score 0.87-0.92 (E5b and E5c).
  - The domain practitioner calls the fit approximate: "the 0.94 is inflated by recurrent patients I would image anyway".
  - Whether some recurrent patients already had known metastases when they entered the study cannot be checked: there is no date, and the supplement is unread. If they had, this is a partial SEL-7 (Must): a label the patient already has.
- **Evidence.** Column auditor, problem 1. Domain practitioner, gap 1. Task gamer, flaw A. Precedent checker, departure 2: SEL-7 cases cdc_diabetes and stroke_prediction, and USE-11 breast_cancer_prediction. Blind reviewer, concern 1.
- **Remedy (mildest first).**
  - **(a)** Keep all rows, as the source did (source before own). Reword `use_case`, `row` and `known` to "at presentation with a first or a recurrent tumour". Set `fit = "approximate"`, and have `fit_reason` name the two-date rows and the first-tumour score (about 0.89).
  - **(b)** Restrict to the 567 first-tumour patients (67 positives, about 22 per test fold) and drop `previous_ppgl`. Take (b) if the supplement, or the curator, holds that recurrent patients' metastases were typically known at entry.
  - Either way, the curator decides. Shipping "direct, at first diagnosis" as written is not an option.

**2. The label has no stated horizon, so the fit is approximate even without point 1 (USE-8, Must; USE-5, Must)**

- **Problem.** The label counts metastases found "at diagnosis or during follow-up of varying length". Follow-up in the PMT trial is 49.3 months for patients without metastases against 99.7 months for patients with them (Table 1). Synchronous and metachronous metastases are merged.
- **Rule.** USE-8 names "a label definition the sources do not settle (no stated horizon …)" as a reason the fit is approximate. The precedent is differentiated_thyroid_cancer_recurrence. The definition's own `fit_reason` names this gap and still declares `direct`.
- **Remedy.** `fit = "approximate"`, and `fit_reason` names the open horizon and the partly censored "No" labels. No data change.

**3. The metric origin is mislabelled (MET-5, Should)**

- **Problem.** The reason says the paper picked "the final one by MCC and balanced accuracy". The claim auditor refutes this:
  - In Methods, the paper selects both the candidate and the top models "according to … AUC", with MCC and balanced accuracy only "considered".
  - The MCC claim appears only in a Discussion sentence, and Table 2 contradicts it (TC: 0.863/0.890 against ENS 0.851/0.878).
- **Effect.** No score changes. The README misstates what the source chose.
- **Remedy.** Declare ROC AUC as the source's metric (model selection by AUC, Methods). If the fallback is kept, rewrite the reason to "the paper selects models by ROC AUC, the same as the fallback".

**4. Notes that the evidence refutes (writing; EV-2)**

- **"false negative" "was written with hindsight": refuted.** The value marks the 28 PMT patients with negative biochemical tests ("another 28 with negative test results", Methods). Dropping the column still stands, as a comparator recorded for one cohort only. Reword the reason. This fact also strengthens point 1.
- **Volume note: "27 with an earlier tumour" is imprecise.** 29 of the 36 have an earlier tumour; 27 is the count among the metastatic.
- **`group_basis` "0.939-0.947 on the PMT trial" is too precise.** The split auditor gets 0.926-0.947 under another NaN handling, with a 95% CI of about ±0.03 on 295 patients. Write 0.93-0.95 and give the CI.
- **Remedy.** Edit the wording of the three notes. The conclusions stand.

**5. The untrained risk-factor rule has unsourced cutoffs and an unpaired score (TP-4, Must on any `Trivial` proof)**

- **Problem.** The note's cutoffs (methoxytyramine over 33 pg/mL, volume over 33.5) cite no source. TP-4 asks for the rule from the field's sources, as in the Ljubljana precedent (2026-11-12). E9 is also one pooled AUC, not a comparison paired per split.
- **Effect.** None on the verdict: the gap (0.904 against 0.945) is about 20 fold SEs.
- **Remedy.** Cite the cutoffs, or reword the note as "a five-factor count with cutoffs chosen by us". Add the paired per-split gain when convenient.

**6. The cohort flag is handled differently from the same-day sibling (consistency; Should)**

- **Problem.** deafness_gene_carrier_hearing_loss, on the same leaf and decided by the same curator the same day, keeps its source file as `NonFeature(..., "provenance")`. Here `cohort` is dropped. No fact sets the two cases apart.
- **Effect.** Keeping it as a NonFeature still honours "not a feature", and lets a later task, or a reader, reproduce the source's IT-to-EV split. This also answers the blind reviewer's comparability concern without changing the split.
- **Remedy.** Declare `cohort` as a provenance NonFeature instead of dropping it.

**7. One impossible tumour volume (CLEAN, quality)**

- **Problem.** `primary_tumour_volume = 0.0` for one PMT patient.
- **Remedy.** Set it to missing, or add a one-line note. No effect on scores. This is not a reason against the task.

**Judgment record (critic's view)**
Verdict: ship after changes.
Validity: USE-3 / USE-8 triggered (prediction point and fit wrong for the recurrent rows); fix by rewording to "first or recurrent presentation" with fit approximate, or restrict to first-tumour rows; SEL-7 risk open, not measurable without the supplement. USE-8 also triggered by the open label horizon.
Value: TP-4 holds (not trivial); cutoff sourcing to fix.
Quality: MET-5 origin and three refuted notes to reword; cohort as a provenance NonFeature for consistency; one 0.0 volume.

**Rebuttal**

The advocate and I agree on the verdict (ship after changes), on the remedies, and on handing the curator the recurrent-row fork. What is left in dispute is narrow.

1\. **A real task with nothing to exploit: concede.** No report claims a leak. TP-4 holds (0.904 against 0.945), and every exploit sits inside the random-column noise band. I never argued for excluding the task.

2\. **Recurrent patients: concede the remedy (reword, fit approximate, first-tumour score in a note, option B as the fallback). I dispute two of the supporting arguments, which the curator should not take as settled.**
   - **"Biochemistry taken at initial screening" does not show the plasma values belong to the first tumour.** For a recurrent PMT patient, the screening is the recurrence's. The column auditor counts 27 of 74 recurrent PMT patients biochemically negative against 13 of 221 first-tumour patients. All 9 metastatic "false negatives" are recurrent. So the two-date problem is in the prospective cohort too.
   - **Lower methoxytyramine in recurrent metastatic patients (23 against 52 pg/mL) argues against metastatic burden, but for surveillance timing.** Low values after a resection are what a later measurement looks like. The evidence is consistent with the advocate's "not a leak" and with my "not the first diagnosis". It is not evidence for "at the first presentation".
   - **SEL-7: I concede that its letter (a label the respondent reports in the same interview) does not fit**, since imaging finds these metastases. The concern behind it, a positive already known when the prediction is made, is unproven either way, as the advocate says. Under USE-3 (Must) that stays the curator's question: "were the recurrent patients' metastases typically known at entry? If yes, take B". It is not a resolved point.
   - **I accept the advocate's extra fit gap (plasma sampling time unstated for the recurrent rows).** It should go into `fit_reason`.

3\. **Random split: concede.** It is settled (issue 2 A), and I did not contest it.

4\. **SDHB: concede.** It is settled (issue 1 A), and no new fact has come up.

5\. **Cleaning: concede.** The volume of 0.0 is a cheap fix or a note, as I said.

6\. **Metric: concede.** We agree: ROC AUC is the source's metric, and the origin should be relabelled.

7\. **Concessions: agreed, except for "follow-up already disclosed, note only" (dispute).** USE-8 (Must) says a label whose horizon the sources do not settle makes the fit approximate. Disclosing the horizon in a note is not enough while `fit` says direct. Since both sides now set the fit to approximate under point 2, the fix costs nothing: `fit_reason` names the open horizon (partly censored "No" labels, 49 against 100 months of follow-up in PMT) as its own gap, beside the two presentations and the plasma timing. This matters if the curator takes option B: the first-tumour task would still be approximate for this reason alone. On possible patients shared across cohorts I concede: note only.

**What remains for the curator**
- Option A or B for the recurrent rows: were the metastases known at entry?
- The fit is approximate in either case, and `fit_reason` names three gaps:
  1. the two kinds of presentation (gone under B);
  2. the plasma sampling time;
  3. the open label horizon.

</details>

<details><summary>Round 2 (2026-11-29): Mediator</summary>

Read: principles.md, both briefs, `dataset.py`, the README, the record (round 1 with its panel), the 11 round-2 reports, the appendix text, the Zenodo record's metadata, the Eisenhofer 2012 text and the rule texts cited. Four small experiments run (m1-m4 below).

**1. Recommendation**

```text
Verdict: ship after changes.
Validity: SEL-3 holds. LEAK-10 holds (dropped: the 24 specialist calls, the PMT investigator's call, the
  label-sorted Patient ID).
  LEAK-13 triggered: the plasma rounding works, but age still carries a trace (13 of the 14 converted rows have
  whole-number ages, against 19 of 152 other earlier-cohort positives). Fix: round age to whole years (free; the
  source's models used "Age (integer value)").
  USE-1, USE-3, USE-5 and the concern behind SEL-7 triggered for the 221 recurrent rows, on new evidence: the label is
  counted from the first tumour, and plasma was drawn at presentations "with primary, recurrent and/or metastatic
  PPGL" (appendix p 2); at least 19 of the 156 recurrent positives had metastases diagnosed before a later
  presentation, if it came more than a year after the first tumour. Fix: reword with a note (A) or keep only first
  presentations (B). The curator decides (issue 1).
  LEAK-10 / LEAK-6: missing tumour volume follows the outcome given the other features (odds ratio 6.4), almost all in
  the recurrent rows. Gone under B; under A kept as a potential leak with a note (issue 2).
  LEAK-42: the cross-cohort look-alikes are natural (verdict 1); the 468/475 link stays kept on the curator's call;
  reword its note.
  SPLIT-36: the forced L-PLACE.random leaf holds (R2). SPLIT-32: the stationarity reasoning is missing; keep
  ForcedIIDFromTemporal (issue 3).
Value: TP-4 holds under A: models beat the five-factor count with the field's own cutoffs by +0.030 to +0.036, 30 of
  30 splits. Under B only logistic regression beats it (+0.020, 51 of 60); the tree models match or lose. TP-5 holds
  under both (B: 22-23 positives per test fold). MET-5: roc_auc is the source's metric; extend its reference.
Quality: five notes refuted or imprecise (volume formula, cohort order, look-alikes, double entry, metric reasoning).
  Decode "S" as "solitary" (CLEAN-12).
Weighed: source + (Lancet Digit Health, CC BY, appendix); size 0 (788; under B 567 with 67 positives, -); use case +
  (named actor and decision); headroom + under A, thin under B.
For the curator: issue 1, a weighing call (A or B for the recurrent rows); issue 2, only under A (consistency with
  kick); issue 3, sign off the forced time tag.
```

**2. Round-1 decisions**

| | Round 1 | Verdict | Why |
|---|---|---|---|
| R1 | keep the 221 recurrent patients, use case reworded (A) | reopen | round 1 said the appendix would settle it; read now: the label clock starts at the first tumour, plasma drawn at presentations "with ... metastatic PPGL", the NIH "specializes in patients with recurrent and metastatic PPGL"; round 1's written reason (the SEL-7 Cases row) fails on both facts, "(the source's stated use)" is false; round 1 cited breast_cancer_prediction for B (does not apply) and missed thyroid (points to A) and wild_type (points to B) |
| R2 | random 10 x 3, not IT to EV | holds | IT to EV 0.924-0.952 (CI about ±0.03), random folds on PMT rows 0.937-0.953; the prevalence gap adds at most +0.002; the "source task first" footnote cites no rule; SPLIT-5 and SPLIT-19 let the leaf decide |
| R3 | `Metric.source("roc_auc")` | holds | AUC picked the shortlist at both stages; MCC and balanced accuracy broke a tie among five ENS models at 0.940-0.944 (Supplementary Table 4); "contradicted by Table 2" is a misreading |
| R4 | plasma rounded; volume gaps kept | rounding holds but incomplete; the volume keep holds, its reason does not | whole-number ages still mark the converted rows (round age); the volume gap is a conditional mechanism inside the recurrent rows (27 of 29 missing positives); "most had an earlier tumour" does not explain it; the median-fill number does not reproduce |
| R5 | label with varying follow-up, approximate | holds | at most +0.002; no follow-up per row, so no fixed horizon |
| R6 | double entry kept with a note | holds | the only six-field match (0.13 by chance); reword (methoxytyramine equal too; "cannot move a score" is no reason, LEAK-43) |

**3. Changes to make now (one bundle, no decision needed; both sides agree except those marked "(mediator)", which apply a rule directly)**

1. LEAK-13 (Must): round `age_at_first_diagnosis` to whole years in `_clean` (RF -0.0001, LightGBM +0.0003, LR 0.0000); reword bullet 6 and decision 1's `why` (drop "removes the format / closes the shortcut", name the age trace and its fix); the double-entry note's age is a raw value, say so. Needed under B too (5 of the 14 converted rows are first-tumour patients).
2. MET-5: `reference` = "Pamporaki et al. 2023, Methods: candidate and top models selected according to AUC, with consideration of MCC and balanced accuracy; the final model chosen by MCC and balanced accuracy among the five top ENS models (appendix, Supplementary Table 4)"; value and origin stay.
3. TP-4 (mediator): the count's volume cutoff should be the field's 5 cm, not our 4 cm (Eisenhofer 2012: "optimal cut-offs of 5 cm for tumor diameter ... and 0.2 nmol/L for plasma methoxytyramine"); with 5 cm the count scores 0.912 (4 cm 0.904); paired on the 30 shipped splits the models still win (LightGBM +0.030, RF +0.032, LR +0.036, each 30 of 30).
4. Volume note (EV-2, P7): cm3, an ellipsoid pi/6·x·y·z from at least two recorded diameters (the third the mean of the other two when missing), from imaging and/or pathology records; the file's header says "spherical"; the median-fill claim replaced by the measured gap (issue 2).
5. CLEAN-12: decode `tumour_category` "S" as "solitary".
6. SPLIT-32, `time_basis`: drop "earlier cohorts, then the prospective PMT trial" (PRESCRIPT 2012-2017, PMT from 2010); write "enrolled over years at seven centres, no date per patient".
7. LEAK-42 / LEAK-43, `group_basis`: replace "about 10-18 pairs ... beyond chance" with natural look-alikes (verdict 1): five-field cross-cohort matches 47 against 43.0 expected with age permuted within sex and location (p = 0.08), labels agree at chance; add the share verdict 1 asks for (mediator): 0-0.8% of test rows (mean 0.3%) have a training row equal on the six fixed fields including volume, after the age rounding; the maximum is the 468/475 pair.
8. Double-entry note (LEAK-42): an unconfirmed link rebuilt from the features (one six-field match against 0.13 by chance); NMN and MN differ, MTY equal; MN equals NMN in 5 rows against 0.8 expected (possible copy errors, kept, CLEAN-11); both rows stay on the curator's call; drop "one pair cannot move a score".
9. Cohort note: "gains at most 0.002" becomes "about +0.002 (+0.001 to +0.0025 by model)".
10. SPLIT-32: the stationarity reasoning, with facts for and against, into the review (issue 3).
11. Corrections to the record (delete nothing): the screening's "NIH 00-CH-0093, PRESCRIPT" holds, with the Zenodo description as its source; issue 3's background "71% against 12%" is pooled over both cohorts (PMT: 54% against 8%); round 1's "Table 2 contradicts the Discussion" is retracted.
12. Optional: in `known`, the SDHB result is "usually not available preoperatively at initial tumor diagnosis" (appendix p 17); issue 1 A of round 1 stands.
13. Re-run `dataset check` after the bundle (the age rounding changes the checksum).

Whichever answer issue 1 gets, "(the source's stated use)" must change: A drops it, B makes it true again.

**4. Issues for Lennart, ranked**

Issue 1. Keep the 221 patients who came in with an earlier tumour (A), or only the 567 first presentations (B)? (P3/P4: USE-1, USE-3, USE-5 and the concern behind SEL-7; a weighing call.) Is a row whose label may already have been known at its presentation acceptable when that is true of an unknown share of the recurrent rows (at least 19, at most all 156 positives)?

- Problem: 221 rows (28%) are a "loco-regional recurrence and/or a new PPGL", holding 156 of 223 positives (70%). New from the appendix: metastases counted from the first tumour (synchronous: within a year of it); plasma drawn when patients "presented with primary, recurrent and/or metastatic PPGL"; the earlier cohorts "mainly from the NIH, a tertiary referral center that specializes in patients with recurrent and metastatic PPGL". Bound (Supplementary Table 1 against the file's 50 and 17 first-tumour positives): 19-86 recurrent positives had metastases diagnosed within a year of the first tumour, so before their row's presentation if the recurrence came more than a year later (not stated per patient); the other 70-137 were diagnosed later, before, at or after the recurrent visit. The source states its use "at initial tumor diagnosis".

| Test rows | ROC AUC |
|---|---|
| all patients (A) | 0.941-0.950 |
| first-tumour rows, trained on all | 0.892-0.913 |
| first-tumour rows only, 20 x 3 (B; mediator) | LR 0.920, RF 0.902, LightGBM 0.883 |
| untrained count with the field's cutoffs | A 0.912, B 0.900 |

- Under A, 62% of the pairs ROC AUC counts are a recurrent positive against a first-tumour negative, ordered by the history flag. Against the field's count under B: LR +0.020 (SE 0.002, 51 of 60), RF +0.002 (32 of 60), LightGBM -0.017 (14 of 60).
- Options: A (all 788; minimum wording both sides agree on: drop "(the source's stated use)"; `row` names presentations with metastatic disease; `fit_reason` names the at least 19 positives whose metastases may predate the row, that the plasma timing at a recurrence is shown for PMT only, and that for recurrent rows `tumour_category` counts the later tumours (multifocal 29% against 5%); the first-tumour score in a note; issue 2's volume note; the SEL-7 Cases row rewritten with the real distinguishing fact; the wild_type prompt answered); pro: the source's data and nine features, PMT's entry-time call for 55 of 74 recurrent patients, all 223 positives, a clear TP-4 margin; con: some labels known at the prediction point, share unknown; the moment is ours, not the source's; wild_type retired the same day. B (`previous_ppgl == "No"`, column dropped; use case back to "at first diagnosis"; 20 x 3 folds; fit approximate; task probe and paired TP-4 re-run; note: a later visit with metastases only may still be coded "No"); pro: the source's stated moment, drops every row whose label window demonstrably starts before the row, removes issue 2 and the later-tumour `tumour_category`, matches wild_type; con: 67 positives, thin margin (only LR beats the field's rule), departs from the thyroid keep and Andrej's decision. Shipping both is not an option (a slice of the same cohort is a duplicate, PROV-6).
- Best evidence for A: PMT's entry calls at recurrent presentations (55 of 74); the known share proven only for at least 19 of 156 (12%), and only if the recurrences came more than a year later; differentiated_thyroid_cancer_recurrence (Lennart, 2026-10-26: 34 of 108 positives possibly with the outcome at staging, kept, the score without them in a note); the earlier cohorts' recurrent group is the hardest (0.85-0.88), pooled and within-presentation rank alike (tau 1.00).
- Best evidence for B: the appendix's label clock and sampling sentence; the NIH referral pattern and its protocol's enrolment of metastatic patients; Eisenhofer 2012 ("most of these were enrolled with established metastases or suspected recurrent disease"; overlap likely, not proven); the source's stated moment is B's; Endocrine Society Rec 2.4 already orders functional imaging for recurrent disease (the advocate's counter holds in part: it covers large and extra-adrenal first tumours too); model rankings differ on first-tumour rows (tau 0.43; the top four within 0.01).
- Why rank does not settle it: SEL-7's letter does not reach this case; USE-1 and USE-5 fail only for the rows whose metastases were known at the presentation (19 to 156); the rules give no share at which a partly known label fails; the thyroid keep (31% possibly known) and the stroke_prediction and wild_type retirements (every positive in doubt) bracket it. If A breaks a Must for those rows, B is the definition fix the remedy ladder takes before a note, and B's lower value does not outweigh it (P3/P4 over P6, as with forest_fires).
- What would settle it: per patient, the dates of the first tumour, the recurrence and the first metastasis; or the authors' count of recurrent patients (above all NIH) with metastases documented before the sampled presentation.
- Recommendation: B, narrowly: the label window starts before every recurrent row's moment, the training cohort comes mostly from a centre taking in patients with metastatic disease, B is the source's own moment, a shown problem fixable in the definition takes the fix over a note, B removes issue 2, and it matches wild_type. This departs from the thyroid precedent on three facts: thyroid's rows sat at the source's own staging point; thyroid's doubt was an unverified label breadth, here the appendix documents a clock that starts before the row; thyroid's test (leaving out as many other top-ranked positives) cannot run here (156 of 223 positives in doubt, only 67 others). Choose A if you read the thyroid case as alike; A then ships with the wording above.
- Consistency check, needed under A: keeping the recurrent rows differs from wild_type_attr_cardiac_amyloidosis issue 3 (retired 2026-11-26 by Andrej: a diagnosis may predate the features, timing not shown). What sets this case apart? (a) every feature taken at a presentation before surgery, the doubtful rows a named subset (the thyroid line), recorded as the distinguishing fact; (b) treat it like wild_type for those rows: option B; (c) reopen wild_type; (d) amend SEL-7's scope.

Issue 2 (only under A). Keep the volume gap as a potential leak with a note? (P4: LEAK-10 through the conditional test, LEAK-6; a consistency check against kick and expresso_churn_prediction.) Facts: missing for 27 of 156 recurrent positives against 2 of 65 recurrent negatives (p = 0.004); first-tumour 2 of 67 against 5 of 500 (p = 0.20); odds ratio 6.4 given the other features (p = 0.00014); mechanism: volume needs at least two recorded diameters of the first tumour, not on file for patients seen later at referral centres; a flag is worth +0.0006 to +0.0015 (gamer +0.0013, 24 of 30), below a random column's band (+0.0018). Options: (a) keep with a `Potential leak, kept on purpose:` note (counts, mechanism, gain, when to revisit), named in `fit_reason`, decision 2's `why` rewritten; (b) drop `primary_tumour_volume` (kick's remedy; loses a main feature, 0.74-0.78 alone). Dropping the rows (the source's complete-case analysis) is barred (USE-7). Set apart from kick and expresso: the gain is below noise (kick +0.066 on a side field); a fill over all rows is barred (LEAK-29), so no smaller fix; the cause is known in part; if the records are missing because the patient was referred with metastases, that is USE-3's "blank because the outcome already happened", issue 1's open fact: the note should say so. Recommendation: (a), with that fact recorded.

Issue 3. Keep `ForcedIIDFromTemporal` rather than `AssumedStationaryRelation`? (P4; SPLIT-32, amended 2026-11-18: a forced split needs written reasoning, the tag offered for a person to decide; applies under A and B.) For stationarity: tumour biology; the cross-cohort reading is flat (IT to EV scores like the random folds). Against: the assays changed (LC-ECD and LC-MS/MS; methoxytyramine floor 0 in PMT, 1 in the earlier cohorts); germline testing became routine (SDHB not tested for 77 of 493 against 3 of 295); the imaging that finds metastases and referral patterns changed. Recommendation: keep `ForcedIIDFromTemporal` and record the reasoning.

Across datasets (not this record): SEL-7 applied beyond its letter three times (stroke_prediction, wild_type, pheo): propose a scope amendment; the decision register records wild_type issue 3 as `keep` (read from its title; it was retired, option d), which is why no consistency flag fired; round 1's footnote "source task before our own" cites no rule: write it as a rule or stop citing it.

**5. Disputed points**

| Point | Advocate | Critic | Outcome |
|---|---|---|---|
| R1 remedy | A, on the thyroid line | B, the label's timing fails row by row | to the curator (issue 1): no rule sets a share |
| round 1's "typically known" test | not met (12-55%) | not the test; USE-5 row by row | round 1's wording, not a rule; the row-by-row failure applies only to rows whose label was known, a share that is unknown: back to the weighing |
| "9%-39% of positives" as the upper bound | yes | no | critic right: it bounds only the synchronous part; the share known at entry runs from 19 (if recurrences came more than a year later) to 156 |
| "the hardest group shows no shortcut" | shows it | cannot | both in part: it shows the score within the recurrent group is not inflated, not that the label was unknown at entry |
| guidelines leave no decision at a recurrence | proves too much | recurrence alone triggers imaging | advocate right on Rec 2.4's scope; follow-up length still depends on risk; a factor for B, not decisive |
| age rounding | optional | required | required: LEAK-13 writes every row at the measured precision, the fix is free |
| the volume gap's "known cause" | records not on file | may be "blank because the outcome happened" | remedy agreed (the note); the note names both readings |

**6. Factual conflicts settled from the files**

1. PRESCRIPT and NIH 00-CH-0093: the Zenodo description says "493 patients with PPGL enrolled under clinical protocols in National Institutes of Health (00-CH-0093) and the Netherlands (PRESCRIPT trial)"; the paper's main text and appendix name neither (the appendix names the centres, Groningen and NIH). Both audits are right about their own sources; the screening's claim holds with Zenodo as its source.
2. "19-86" against "at least 70": two sides of one split of the 156 recurrent positives (recomputed): synchronous 19-86 (IT 13-63, PMT 6-23), metachronous 70-137 (IT 53-103, PMT 17-34). Only the synchronous group demonstrably predates a later presentation.
3. Median-fill effect: -0.001 to +0.003 depending on missing-value handling, all within noise; the definition's "0.9445 against 0.9436" does not reproduce.
4. Whole-number ages: both audits hold; by class within a cohort the share is similar (IT: 19% of positives, 15% of negatives), but whole ages concentrate in the converted rows (13 of 14 against 19 of 152 and 50 of 327).
5. Look-alikes: LEAK-43 asks for a chance rate that keeps the data's structure; permuting age within sex and location does, round 1's shifted-age control did not. Natural.
6. New: the count with our 4 cm cutoff understated the field's rule (0.904 against 0.912 with 5 cm); the verdict does not move.

**7. Task gamer's exploits, mapped** (the definition has no `Potential leak, kept on purpose:` note and no accepted warnings)

| Exploit | Gain | Rule | Note in the definition | New or known |
|---|---|---|---|---|
| cohort recovered by matching to Zenodo | +0.0025 LightGBM (21/30), +0.0023 LR (25/30) | SPLIT-36 / group basis | cohort note: "at most 0.002" | known; slightly above the note, inside noise; change 9 rewords it |
| volume-missing flag | +0.0013 LR (24/30) | LEAK-10 / LEAK-6 | volume bullet | known; the mechanism is new (issue 2) |
| all missing-value flags; median fill | +0.0008; -0.0004 | LEAK-13 | volume bullet | known |
| whole-age flag | LR -0.0002 (RF +0.002 in the audits) | LEAK-13 | none | new; fixed by change 1 |
| MTY = 10 or 17 flags | -0.0005 / -0.0003 | LEAK-13 | decimal bullet | known; the rounding works |
| number-format features | 0.595 alone; -0.0035 added | LEAK-13 | decimal bullet | known |
| volume on a 0.1 cm diameter grid | -0.0010 | LEAK-13 | none | new; nil |
| nearest-neighbour labels, train-test classifier, value counts, a hand rule | no gain | LEAK-30 and others | none | known from round 1 |

Honest models beat the baseline by +0.010 to +0.013, more than any attack.

**8. Agreed facts.** 788 patients, 223 metastatic; earlier cohorts 493 (166), PMT 295 (57); 221 with an earlier tumour (147 and 74), holding 156 positives (116 and 40); counts match Table 1 and Supplementary Table 1. Comparator columns and Patient ID dropped correctly. No exploit beats a random column. R2: IT to PMT scores like the random folds, the prevalence gap at most +0.002, one fixed split separates 1 of 3 model pairs. R3: ROC AUC the source's. R5: approximate, bias at most +0.002. Plasma rounding: no decimals remain; the age trace real and free to fix. Volume: 36 missing, 29 metastatic, 27 of those recurrent; odds ratio 6.4; a flag at most +0.0015. SDHB stays settled (dropping it costs 0.002-0.003). First-tumour rows 0.89-0.92, all rows 0.94-0.95. R6 still the only six-field match. Neither side asks for exclusion; both options ship.

**9. Consistency with precedent**

| Decision | Precedent | Reading |
|---|---|---|
| R1 under A | differentiated_thyroid_cancer_recurrence (keep) | alike in mechanism; set apart by three facts (issue 1) |
| R1 under B | wild_type_attr_cardiac_amyloidosis (retired, same curator, same day) | alike in timing; B cuts the rows instead of retiring |
| R1 | breast_cancer_prediction; stroke_prediction, cdc_diabetes_health_indicators | not alike |
| R2 | deafness_gene_carrier_hearing_loss, bcsc_risk_estimation (unmerged) | consistent; heart_disease set apart |
| R3 | forest_fires, open_soil_spectral_library, deafness, bcsc | consistent |
| R4 rounding | hepatitis_c_prediction, gallstone_disease (LEAK-13) | consistent; the age rounding extends it |
| R4 volume | kick, expresso_churn_prediction (dropped); thyroid's `M` note (kept) | the A branch needs the fact written down (issue 2) |
| R5 | thyroid, alfa_battle_2_0_task_2 | consistent |
| R6 | drop-to-one cases (hepatitis_c_prediction, indian_liver_patient_dataset, heart_disease, mortgage) | set apart: not copies of one record, the link rebuilt from features (LEAK-42, the curator's call) |

Experiments: `m1_option_b` (the bound counts; option B on 20 x 3 against the 4 cm count), `m2_count_5cm` (the count with the field's 5 cm cutoff; paired gains under B; pooled under A), `m3_option_a_count` (option A on the 30 shipped splits against both counts), `m4_lookalikes` (share of test rows with a look-alike in training).

</details>

<details><summary>Round 2 (2026-11-29): Claim audit</summary>

**What was done.** Data through the definition (`from_definition(..., raw=True)`), raw cohort and Patient ID joined by lineage (md5 ba4001d3... matches); a constant prediction scored on every fold with `data_foundry.metrics.scorer`; RF, logistic regression on logged values and LightGBM on the 30 shipped splits. The paper read from the PMC XML; the Lancet appendix was reachable this time (https://ars.els-cdn.com/content/image/1-s2.0-S2589750023000948-mmc1.pdf, 22 pages; page numbers below are its printed pages).

**What the paper and appendix say on R1 and R3**

R1, did recurrent patients come in with metastases already known? No sentence says so per patient, but the appendix gives three facts round 1 did not have:

1. When the blood was drawn (appendix p 2): "Recurrent disease was defined as the presence of loco-regional recurrence and/or a new PPGL. Samples of plasma ... were collected when patients presented with primary, recurrent and/or metastatic PPGL." So some rows were sampled at a presentation with metastatic disease.
2. The label's clock starts at the first tumour (appendix p 2): "Synchronous metastatic disease was defined in patients in whom metastases were diagnosed within a year after initial diagnosis of primary tumors. Metachronous ... a year or more after initial tumor diagnosis." Supplementary Table 1 (p 6) counts synchronous metastases in 63 of 166 earlier-cohort positives and 23 of 57 PMT positives.
3. Where the training cohort came from (p 7): "derived mainly from the NIH, a tertiary referral center that specializes in patients with recurrent and metastatic PPGL."

A bound from the data: the earlier cohorts have 50 first-tumour positives against 63 synchronous, the PMT trial 17 against 23, so at least 13 + 6 = 19 of the 156 recurrent positives (12%), and up to 86 (55%), had metastases diagnosed within a year of their first tumour; if the recurrence came more than a year after the first tumour (not stated per patient), those metastases were known before the presentation the row stands for. The source's stated use is the first diagnosis (p 17: "Availability of ML models at initial tumor diagnosis is important to guide pre-operative patient stratification and management, including decisions to carry out or not to carry out functional imaging studies"; the Discussion: "predictions at first diagnosis").

R3, how the final model was chosen: candidate models, then the top models after external validation, "according to AUC, with consideration of MCC and balanced accuracy" (Methods). Appendix p 9 and Supplementary Table 4: the five top ENS models after external validation have AUC 0.940-0.944; "Among the five top performing ENS ML models, we selected as the final ML model that with misclassification cost one, ... AUC of 0.942 ..., an MCC of 0.852 and a balanced accuracy of 87.8%": the highest MCC and balanced accuracy of the five, not the highest AUC (R2P9_MC20, 0.944). AUC built the shortlist at both stages; MCC and balanced accuracy picked the final model among five tied on AUC. Table 2 compares the best model of each algorithm, so a decision tree's higher MCC there does not contradict the Discussion: round 1's "contradicted by Table 2" is wrong, and the screening's reading of the final step was right.

**Claims**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1 | 788 patients, 223 metastatic (28%); 493 earlier (34%), 295 PMT (19%); 221 with an earlier tumour | `row`, `predicted`, cohort bullet | crosstab | holds | 166/493, 57/295; earlier tumour: 147 earlier, 74 PMT | |
| 2 | Seven tertiary centres in the USA and Europe | `row` | appendix p 2 | holds | PMT: Dresden, Würzburg, Munich, Nijmegen, Warsaw; earlier cohorts: Groningen, NIH | PROV |
| 3 | Use case "at presentation with a first or a recurrent tumour ... (the source's stated use)" | `use_case` | Discussion; appendix p 17 | refuted | the source states "at initial tumor diagnosis"; adding recurrences is our choice | USE-1, USE-3 |
| 4 | A row is a patient "at presentation with a first or a recurrent tumour" | `row`, `known` | appendix p 2 | partly refuted | plasma sampled at presentation "with primary, recurrent and/or metastatic PPGL"; metastatic presentations left out of the wording | USE-3 |
| 5 | Label: metastases found "at diagnosis or during follow-up" | `predicted` | appendix p 2, p 6 | partly refuted | the window starts at the first tumour, so recurrent rows count metastases diagnosed before their presentation: at least 19 of 156 recurrent positives | USE-5, SEL-7 |
| 6 | Size known before surgery | `known` | appendix p 2 | weak concern | "dimensions ... based on imaging studies and/or histopathological records": some sizes from the resected tumour; same quantity | USE-3 |
| 7 | SDHB known before surgery | `known` | appendix p 4, p 17 | concern; settled by the curator | "test results are usually not available preoperatively at initial tumor diagnosis"; dropping SDHB costs 0.002-0.003 | USE-3 |
| 8 | Random split stands for new patients of the same centres; changes as listed | `split`, `changes` | definition, folds | holds | every test fold has 87-113 PMT patients; no overlap | SPLIT-36 |
| 9 | Fit approximate, gaps named | `fit`, `fit_reason` | appendix; claims 4-5 | holds, incomplete | missing gap: some positives already known at the presentation | USE-8 |
| 10 | One sheet, 14 named, 2 empty and 24 specialist columns; ten features = the paper's nine + SDHB | bullets 0-1 | raw; appendix p 3 | holds | 40 columns | |
| 11 | Prediction column PMT only; "false negative" marks 28 with negative biochemistry, 9 metastatic | bullet 2 | raw; appendix p 7 | holds | 28 of 28 below all three limits; 9 metastatic, all with an earlier tumour; 24 extra-adrenal | LEAK-10 |
| 12 | Patient ID sorted into blocks by cohort and outcome | bullet 3 | raw | holds | 1-238, 239-295, 296-622, 623-788 | |
| 13 | SDHB "not tested" 80; best model 0.942 without SDHB, 0.940 with | bullet 5 | raw; paper | holds | exact | |
| 14 | 14 earlier-cohort metastatic patients (IDs 626-788) with plasma decimals; format alone 0.531; rounding leaves RF unchanged | bullet 6, Assessment | raw; RF on 30 splits | holds | RF 0.9432 raw and rounded; flag 0.531 | LEAK-13 |
| 15 | Rounding "removes the format ... closes the shortcut" | bullet 6, decision 1 | the other columns' format in the 14 rows | partly refuted | 13 of 14 have whole-number ages against 19 of 152 other earlier-cohort positives (Fisher p = 6e-10); a whole-age flag: RF +0.0020 ± 0.0005 (21 of 30), LightGBM +0.0001; a random column -0.0004 ± 0.0005; the 14 also stand out by profile (0.85) but models rank them low (hard positives) | LEAK-13, LEAK-39 (not triggered) |
| 16 | Volume unit "not stated" | bullet 7 | appendix p 2-3 | refuted | "Tumor volume (cm3)", an ellipsoid pi/6·xyz, not a sphere | P7 |
| 17 | Volume missing for 36: 29 metastatic, 29 with an earlier tumour (27 metastatic); indicator alone 0.559 | bullet 7, Assessment | raw | holds | 0.5588 | |
| 18 | Median-filling the volume moves no model by more than 0.001 | bullet 7, Assessment | RF on 30 splits | number not reproduced; conclusion holds | RF 0.9432 with -1 fill, 0.9460 with median fill; the indicator on top +0.0014 ± 0.0005 | LEAK-13 |
| 19 | Missing age 1, MN 6, NMN 1, MTY 1; MTY = 0 for 4 PMT; one 0.0 volume | bullets 7-8 | raw | holds | MTY zeros 3 negative, 1 positive | |
| 20 | Earlier tumour: 156 of 221 metastatic (54% PMT, 79% earlier); first-tumour rows 0.87-0.92 | bullet 9 | OOF predictions | holds | all rows 0.937-0.948; first-tumour 0.885-0.912; recurrent alone 0.865-0.888 | USE-3 |
| 21 | Follow-up 82.8 against 95.6 and 49.3 against 99.7 months | bullet 10 | Table 1 | holds | exact | |
| 22 | No duplicate rows, no copy across the split | bullet 11 | processed frame | holds | 0 duplicate feature vectors | LEAK-16 |
| 23 | Probable double entry: raw IDs 468 and 475 | bullet 12 | raw | holds | the only six-field match; MN = NMN = 537 in row 475; apart in 14 of 30 splits | LEAK-17 |
| 24 | Features reveal the cohort at 0.71-0.72; cohort flag gains at most 0.002; earlier to PMT 0.93-0.95 (±0.03); random folds score PMT patients 0.943-0.947 | bullet 13, `group_basis` | CV; source split with bootstrap CI | holds | cohort 0.70-0.74; flag +0.0023 ± 0.0004; earlier to PMT RF 0.925, LR 0.947, LightGBM 0.943 (CI ±0.03-0.035); random folds on PMT rows 0.937, 0.948, 0.950 | SPLIT-36 |
| 25 | Five-factor count 0.904; models ahead +0.033, +0.040, +0.044, 30 of 30; cutoffs 0.2 nmol/L and 5 cm (Eisenhofer 2012) | bullet 14 | recomputed, paired | holds | 0.9041; +0.0330 / +0.0395 / +0.0442; cutoffs against the abstract only | TP-4 |
| 26 | Time basis: no date; two cohorts too few periods | `time_basis` | raw; appendix p 3 | holds | PMT began 2010 in Dresden | SPLIT-35 |
| 27 | About 10-18 cross-cohort pairs match beyond chance | `group_basis` | | untested | only the 47 five-field pairs reproduced | LEAK-42 |
| 28 | Metric computable, meaning the same | metric spec | constant scored per fold; units per fold | holds | 0.5 on 30 of 30; 74-75 positives and 17-28 first-tumour positives per test fold; per row, no inputs | MET-2, MET-3 |
| 29 | ROC AUC is the source's: "candidate and top models selected according to AUC" | `Metric.source`, reference | Methods; Figure 2; appendix p 9 | holds; reference incomplete | AUC the named shortlist criterion twice; final pick by MCC and balanced accuracy among five tied on AUC (threshold metrics, costs 1-20 tuned, no threshold fixed; the appendix's management bands <10%, 10-20%, 20-60%, >60% give no single threshold); either reading gives `roc_auc` | MET-5, MET-6, MET-7 |
| 30 | Screening: patients from "NIH protocol 00-CH-0093, the PRESCRIPT trial" | record screening | paper and appendix | refuted | the appendix names Groningen and NIH; "PRESCRIPT" and "00-CH" appear nowhere | PROV-16 |
| 31 | Screening: 40 columns, value lists, SDHB 596/112/80 | record screening | raw | holds | exact | |
| 32 | Screening: final model chosen on "the best MCC and balanced accuracy" | record screening | appendix p 9 | holds as a reading | Supplementary Table 4 | MET-5 |
| 33 | Round 1: "the Discussion sentence is contradicted by Table 2" | mediator, claim audit, critic | Table 2 against Supplementary Table 4 | refuted | Table 2 compares algorithms; the five top models are all ENS | EV-2 |
| 34 | Round 1: metastases known at entry "cannot be checked from the release or the paper's main text" | issue 3 | appendix | superseded | partly settled: at least 19 of 156 | EV-1, EV-2 |
| 35 | Issue 3 table 0.938 / 0.886 / 0.87-0.92 | issue 3 | OOF | holds | gap 0.036-0.052 by model | |
| 36 | Issue 3 background: in the prospective trial biochemically negative 13% against 2% and 52% against 21%, "metastatic in 71% against 12%" | issue 3 | crosstab | partly refuted | shares hold; 71% against 12% is pooled, in PMT 54% against 8% | wording |
| 37 | Methoxytyramine median 23 against 52 pg/mL (recurrent against first-tumour positives) | mediator, advocate | raw | holds | | |
| 38 | 85 five-field pairs, 47 across cohorts | issue 3 answer | raw | holds | | |
| 39 | `previous_ppgl` means a tumour before this presentation | implied | header; appendix p 2 | untested | the header says "Previous history"; the appendix gives no timing; if it counted recurrences over follow-up, LEAK-10 | LEAK-10 |
| 40 | Arasteh and Shaktah splits and scores | record screening | | untested | third-party | EV-4 |

**Refuted and untested claims, ranked**

1. Recurrent rows: positives already known at the prediction point (claims 3, 4, 5, 9, 34, 39; P3/P4, USE-1, USE-3, SEL-7, all Must). Issue 3's deciding fact, left open in round 1, is now partly answered from the source's primary document, and it points towards B: at least 19 recurrent positives carry metastases diagnosed before the presentation the row stands for, and blood was sampled at presentations "with ... metastatic PPGL". Whether this is "typical" is not settled (12% to 55%). The SEL-7 Cases row's distinguishing fact ("metastases are found by imaging and the plasma values are taken at that presentation") does not address whether they were known at entry. The same-benchmark sibling wild_type_attr_cardiac_amyloidosis was retired because an undated past diagnosis could not be cut; here B cuts the undated part. Untested claim 39 does not rescue A (if the field counted later recurrences, it is LEAK-10 instead). Mildest remedy: B (filter `previous_ppgl == "No"`, drop the column: 567 rows, 67 positives, 17-28 per test fold; models trained on all rows score 0.885-0.912 on them). If A stays, at minimum: drop "(the source's stated use)", add metastatic presentations to `row`, name in `fit_reason` that at least 19 of 156 recurrent positives had metastases diagnosed before this presentation, correct the SEL-7 Cases row.
2. The converted-plasma route survives in age (claim 15; LEAK-13, weak here): "removes the format" and "closes the shortcut" overstate; the gain is at noise (RF +0.002, LightGBM +0.000). Mildest remedy: round `age_at_first_diagnosis` to whole years (the source's models used "Age (integer value)", appendix p 3); costs nothing (RF -0.0001 ± 0.0002, LightGBM +0.0003 ± 0.0005, LR 0.0000) and removes the mark; reword bullet 6 and decision 1's why.
3. The metric's reasoning (claims 29, 33; MET-5, MET-6): no score changes; extend the reference to "Methods: candidate and top models selected according to AUC, with consideration of MCC and balanced accuracy; the final model chosen by MCC and balanced accuracy among the five top ENS models (appendix, Supplementary Table 4)"; retract round 1's "contradicted by Table 2".
4. Wording and quality (P5/P7): volume unit cm3, ellipsoid formula (16); size from imaging and/or the resected tumour (6); median fill moves RF by about 0.003, upwards (18); PRESCRIPT and 00-CH-0093 in the screening replaced by Groningen and NIH (30); issue 3 background attribution (36); SDHB in `known` "usually not available preoperatively" (7, settled, no reopening).

Untested: claims 27, 39, 40; the full text of Eisenhofer 2012 (abstract only); the interval between first tumour and recurrence (the bound assumes more than a year).

**Round-1 decisions**

| Decision | Round 1 | Test | Verdict | Evidence |
|---|---|---|---|---|
| R1 keep the 221 recurrent patients, reword | issue 3 A | appendix; bound from synchronous counts; subgroup ROC AUCs | weakened (the open fact leans to B) | plasma sampled at presentation "with primary, recurrent and/or metastatic PPGL"; synchronous 63/166 and 23/57 against 50 and 17 first-tumour positives, so at least 19 (12%) and up to 86 (55%) of 156; NIH "specializes in ... recurrent and metastatic PPGL"; source's use "at initial tumor diagnosis"; all rows 0.937-0.948, first-tumour 0.885-0.912, recurrent 0.865-0.888 |
| R2 random 10 x 3, not earlier to PMT | random | source split with bootstrap CI against random folds on PMT rows | holds | earlier to PMT 0.925 / 0.947 / 0.943 (±0.03-0.035); random folds on PMT 0.937 / 0.948 / 0.950 |
| R3 `Metric.source("roc_auc")` | selection by AUC | Methods, Figure 2, Supplementary Table 4 | holds (value, origin); round-1 reason refuted | AUC shortlisted twice; final model highest MCC (85.2) and balanced accuracy (87.8) of five ENS models at 0.940-0.944, not the highest AUC; the MCC step could not be declared anyway (MET-6) |
| R4 plasma rounded; volume missingness kept | kept | route recognisability; whole ages; flag gain; cost of rounding age; volume indicator with and without `previous_ppgl` | weakened (rounding); holds (volume) | 13 of 14 whole ages against 19 of 152; flag RF +0.0020; rounding age costs about 0; 27 of 29 missing positives are recurrent; indicator +0.0014 with `previous_ppgl`, +0.0126 without: part of R1, not a separate artefact |
| R5 label with varying follow-up | approximate | appendix definitions; OOF false positives by cohort | holds | 61% of positives metachronous; negatives above the top-28% cut PMT against earlier RF 7.6% / 6.7%, LR 6.7% / 7.6%, LightGBM 4.2% / 7.3%; for recurrent rows the label window starts before the row's presentation (feeds R1) |
| R6 double entry kept with a note | kept | six-field match | holds | the only six-field group |

Sources: Pamporaki et al. 2023 (PMC10565306); Lancet Digit Health appendix (mmc1.pdf); Eisenhofer et al. 2012 (PubMed 22036874); Univ. Florence repository abstract.

</details>

<details><summary>Round 2 (2026-11-29): Column audit</summary>

**Summary.** The paper's Supplementary Appendix (Elsevier CDN, `1-s2.0-S2589750023000948-mmc1.pdf`), which round 1 could not get, settles the fact round 1 left open: the plasma samples "were collected when patients presented with primary, recurrent and/or metastatic PPGL", so some rows were sampled at a presentation where metastatic disease was already there. That weakens R1. R4's rounding holds. R4's volume missingness can stay, but its stated reason is wrong. Frame through `from_definition(raw=True)`; LightGBM, random forest (NaN as -1) and logistic regression on logged values on the 30 shipped splits, paired per split. Baseline ROC AUC: LightGBM 0.9408, RF 0.9448, LR 0.9484 (the three scores below are in this order).

**Files, probes, periods.** Zenodo 7749613: one version, one file (`DataZonodo.xlsx`, 250,154 bytes, md5 matches), one visible sheet; `_load_raw` reads A:N, the 2 empty and 24 specialist columns left out with reasons; no file left out. Dtype probe re-run: 0 of 10 flagged, no codebook. No training weight. Not temporal; by cohort no column starts or stops being recorded (all 9 missing plasma and age cells in the earlier cohorts; volume missing for 5.1% of PMT and 4.3% of earlier-cohort patients).

**What the appendix settles (quotes)**

- Plasma timing: "Samples of plasma ... were collected when patients presented with primary, recurrent and/or metastatic PPGL." Assays LC-ECD or LC-MS/MS.
- Volume: "Tumor volume was calculated according to the equation for an ellipsoid: volume = pi/6 * (x * y * z) ... at least two recorded diameters. When the third dimension was unavailable it was determined as the mean of the two other dimensions."; "Location and dimensions of tumors were determined based on imaging studies and/or histopathological records."; the feature list says "Tumor volume (cm3)".
- Tumour category: "Tumor category (solitary, bilateral, multifocal)". Recurrence: "Recurrent disease was defined as the presence of loco-regional recurrence and/or a new PPGL."
- Timing of metastases: synchronous within a year of the initial diagnosis, metachronous a year or more later; Suppl. Table 1: synchronous 63 of 166 (earlier) and 23 of 57 (PMT), so 137 of 223 positives are metachronous.
- Referral: the training cohort is "derived mainly from the NIH, a tertiary referral center that specializes in patients with recurrent and metastatic PPGL".
- SDHB: results "are usually not available preoperatively at initial tumor diagnosis". Prediction point: "Availability of ML models at initial tumor diagnosis is important to guide pre-operative patient stratification".
- Analysis set: the specialists rated 743 of the 788, and Suppl. Table 9 scores ENS on those 743 (198 metastatic); 32 of the 41 rows with any missing value are among the 45 unrated; patients with incomplete data "must be excluded" from ML analyses.
- Centres: PMT Dresden, Würzburg, Munich, Nijmegen, Warsaw; earlier cohorts Groningen and NIH. The Zenodo text confirms NIH 00-CH-0093 and PRESCRIPT.

**Columns**

| Column | Meaning | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| `sex` | F/M | yes | category, none missing | fine | |
| `age_at_first_diagnosis` | "age at initial tumor(s) diagnosis"; for a recurrent row the age at the first tumour | yes (history) | float 4.2-83.2; 1 missing (metastatic, earlier cohort); the whole-number share follows the cohort (8-10% PMT, 15-19% earlier), not the class within a cohort | fine | |
| `plasma_normetanephrine` | plasma free NMN, pg/mL | at the row's presentation; for a recurrent row the later one, which may be one with metastatic disease (problem 1) | rounded to whole pg/mL (7 decimal cells, all metastatic, earlier cohort); 1 missing (`#N/A`, metastatic) | cleaning fine; timing is problem 1 | USE-3, SEL-7 |
| `plasma_metanephrine` | MN | as above | 13 decimal cells rounded; 6 missing, all earlier cohort (3 `#N/A`, all metastatic; 3 blank, 2 negative, 1 positive); both codes NaN | as above | |
| `plasma_methoxytyramine` | MTY | as above | 12 decimal cells rounded (8.35, 16.70 = 0.05, 0.1 nmol/L); 1 missing; 4 zeros in PMT (LC-MS/MS), earlier cohorts' minimum 1: the assay floor differs by cohort | fine | |
| `previous_ppgl` | an earlier "loco-regional recurrence and/or a new PPGL" | yes at the reworded point; always No at the source's "initial tumor diagnosis" | category | the value is known; the rows it marks are problem 1 | USE-3, USE-11 |
| `primary_tumour_location` | initial tumour adrenal or extra-adrenal | yes; the first tumour in recurrent rows | category | fine | |
| `sdhb_variant` | germline SDHB variant; 80 "not tested" | fixed at birth, but the result is "usually" unavailable before surgery at a first diagnosis | category, 3 levels | settled (issue 1 A); new quote, gain inside noise | USE-3 |
| `tumour_category` | solitary, bilateral or multifocal (bilateral only adrenal) | first-tumour rows yes; recurrent rows count the later tumours: multifocal 63/221 (29%) recurrent against 30/567 (5%) first-tumour | unordered category (right); S decoded "single", the source says "solitary" | part of problem 1; label nit | USE-3, CLEAN-12 |
| `primary_tumour_volume` | ellipsoid volume of the initial tumour(s), cm3, from at least two recorded diameters | yes from imaging; some from the resected specimen (same tumour, not outcome-driven) | float, 36 missing; missingness follows the outcome (problem 2); 0.0 kept; the note's "unit not stated, spherical" is wrong | keep; correct the note | LEAK-10 / LEAK-6 (weak); EV-2 |
| `metastatic` (target) | metastases where chromaffin cells are normally absent, by imaging or lymph-node histology; 86 synchronous, 137 metachronous | | No/Yes | fine; its timing relative to the row is problem 1 | CLEAN-25 |
| `cohort` (non-feature) | earlier cohorts (NIH, Groningen) or PMT | | provenance NonFeature, not in the container | fine | LEAK-33 |

Dropped: `Patient ID` (sorted by cohort and outcome), `Predictions for metastatic disease` and the 24 specialist ratings (comparators): correct.

**Problems, ranked**

1. Recurrent rows include presentations with metastatic disease (P3/P4, USE-3, SEL-7, Must): reopen issue 3.
   - The appendix sampling sentence, and NIH as a referral centre for recurrent and metastatic PPGL; in the earlier cohorts 116 of 147 recurrent patients are metastatic.
   - First-tumour rows hold 67 positives and 137 positives are metachronous, so at least 70 of the 156 recurrent positives (45%) had their metastases diagnosed a year or more after the first tumour (53-103 of 116 earlier, 17-34 of 40 PMT).
   - Fingerprints in the recurrent rows: recurrent and solitary means 83% metastatic (120/144) against 47% (36/77) otherwise; dropping `tumour_category` costs -0.0093, -0.0046, -0.0302 on recurrent test rows and only -0.0017, +0.0010, -0.0025 on first-tumour rows; volume missingness follows the outcome only in recurrent rows; 7 of the 14 converted-plasma rows are below all three reference limits against 13 of 107 other recurrent positives of the earlier cohorts.

   | Test rows | ROC AUC |
   |---|---|
   | all patients | 0.941-0.948 |
   | first-tumour, trained on all | 0.892-0.913 |
   | trained and tested on first-tumour only | 0.888-0.923 |
   | all patients, without `previous_ppgl` | 0.894-0.896 (0 of 30 ahead) |

   - The reworded use case assumes metastatic status unknown at the presentation, which does not hold for a presentation "with metastatic PPGL"; "(the source's stated use)" is inaccurate (the source says "at initial tumor diagnosis" in the main text and the appendix).
   - Mildest remedy: B (`previous_ppgl == "No"`, column dropped: 567 patients, 67 positives, about 22 per test fold), the source's stated point, following breast_cancer_prediction. What B leaves: a later presentation with metastases only, and no local recurrence or new tumour, may be coded No (0 to 67 such positives; the file cannot tell). If A stays: `fit_reason` names an unknown share of positives (at least 70 metachronous) whose metastases may have been present and known when sampled; drop "(the source's stated use)"; add `tumour_category` to the columns describing the later tumours; correct the SEL-7 Cases row (selection.md: "the plasma values are taken at that presentation", but that presentation can be the metastatic one).
2. Volume missingness follows the outcome given the other features (P4; LEAK-10 "missingness that encodes the outcome"; weak, LEAK-6 lets it stay with a note).

   | Cohort | Metastatic | Non-metastatic |
   |---|---|---|
   | PMT | 10/57 (17.5%) | 5/238 (2.1%) |
   | earlier | 19/166 (11.4%) | 2/327 (0.6%) |

   Recurrent patients 27/156 (17.3%) against 2/65 (3.1%), Fisher p = 0.004; first-tumour 2/67 against 5/500, p = 0.20; a logistic model of missingness on the outcome plus `previous_ppgl`, location, cohort, SDHB, multifocal and age: odds ratio 6.4 for the outcome, likelihood-ratio p = 0.00014. A recording route, not part of the task: the source needs at least two recorded diameters of the initial tumour, so a missing volume means those records are not on file for patients seen later at referral centres, mostly recurrent ones; the recurrent positives without a volume have plasma values like the others (NMN median 667 against 559, MTY 24 against 22); a large unmeasured tumour would still have imaging diameters. Worth to a model: an explicit flag +0.0006, +0.0015, +0.0013 (SE 0.0003-0.0004); a median fill (diagnostic) -0.0010, +0.0012, 0; both below a random column's noise band (+0.002). Remedy: keep the column; reword the decision's why ("most of these patients had an earlier tumour" does not explain 17% against 3%); name it as a kept potential leak with its gain. Gone under B.
3. The 14 converted plasma rows: the rounding holds (LEAK-13). No decimals remain; unrounded against rounded +0.0001, 0.0000, 0.0000; the format as an explicit flag would have added +0.0015, +0.0032, +0.0053. A model still picks the 14 out from the other earlier-cohort positives on rounded values (0.832), through traits that make them look less metastatic (11 of 14 extra-adrenal, 5 of 14 without a volume, 7 of 14 biochemically negative; 27% of the non-metastatic look like them); out of fold they score below the other positives (mean probability 0.52-0.64 against 0.68-0.76; against all negatives 0.908-0.925 against 0.945-0.952). The number format alone scores 0.5927 raw and 0.5823 as shipped (the rest from missing-value flags).
4. Volume note wording (P7, EV-2): "spherical volume, unit not stated" becomes cm3, ellipsoid pi/6·x·y·z from at least two recorded diameters (the third the mean of the other two when unrecorded), from imaging or pathology records; this also explains the factor of about 2 against Table 1's sizes round 1 found.
5. SDHB timing (settled by issue 1 A): the appendix is stronger than the main text ("usually not available preoperatively at initial tumor diagnosis"); the source's SDHB model left out the 80 not tested. Dropping it costs -0.0027, -0.0022, -0.0010 on all rows, -0.0016, -0.0005, -0.0004 on first-tumour rows. Not reopened; under B the source's nine-feature model would be the consistent choice.
6. Small points (P7): decode S as "solitary" (CLEAN-12); R6 note: "their plasma values differ" holds only for NMN and MN (methoxytyramine equal); MN equals NMN in 5 rows against 0.8 expected by chance (95th percentile 2): possible copy errors, keep (CLEAN-11) with one line.

For other roles: metric: the appendix says "Performance was determined by comparing the AUCs, with consideration of the MCC and balanced accuracy values" and "in the final selection ... we took into consideration ... balanced accuracy and MCC"; split: the source ran 10 x 5-fold CV on the training cohort; analysis set: our 788 keep 45 rows outside the source's 743-patient comparison set (25 of them metastatic).

**Round-1 decisions**

| Decision | Round 1 | Test | Verdict | Evidence |
|---|---|---|---|---|
| R1 keep the 221 recurrent patients, reword | A; the Supplementary Methods would settle it | appendix; each column's moment; score by presentation type | weakened | plasma sampled at presentations "with primary, recurrent and/or metastatic PPGL"; NIH specialises in recurrent and metastatic disease; at least 70 of 156 recurrent positives metachronous; category and volume-gap signals sit only in recurrent rows; 0.941-0.948 all against 0.892-0.913 first-tumour; the use case misquotes the source |
| R1, column side | age, location, volume first tumour; plasma later | appendix, Table 1 footnotes, category by presentation | holds, with an addition | `tumour_category` counts the later tumours (29% against 5% multifocal); the fit reason should say so |
| R4a round the 14 converted values | rounding removes the format | format flag, unrounded values, route detector, OOF scores of the 14 | holds | no decimals left; the removed flag was worth up to +0.0053; what remains makes the rows look less metastatic |
| R4b volume missing by class, kept | indicator 0.559; median fill under 0.001 | outcome given the other features; explicit flag gain | holds as a keep; reason weakened | odds ratio 6.4, p = 0.00014; recurrent 27/156 against 2/65; first-tumour p = 0.20; flag at most +0.0015; a recording route tied to the recurrent rows |
| R6 double entry kept | six-field match | re-checked | holds (wording nit) | MTY also equal |

Sources: Pamporaki et al. 2023 (PMC10565306); Supplementary appendix (Elsevier mmc1.pdf); Zenodo 7749613.

</details>

<details><summary>Round 2 (2026-11-29): Split audit</summary>

**Verdict:** right, with notes. Random 10 x 3-fold CV over 788 patients, stratified on the outcome, on `L-PLACE.random` with `ForcedIIDFromGrouped` and `ForcedIIDFromTemporal`, the leaf I reach walking the tree myself. R2 (random over the source's split) holds on fresh numbers, the prevalence difference checked directly; R5 (follow-up) does not bias the random split beyond noise; first-tumour patients score 0.89-0.92 on the shipped splits (R1). Nothing calls for a re-split; four notes follow. All numbers from the definition (`data_foundry.probes.inputs.from_definition(raw=True)`), cohort and Patient ID from the raw rows; regularised LightGBM, a random forest, logistic regression on logged values.

**Tree walk (SPLIT-36).** Clinical Study (`Samples: Over Time`, `Time: Lost`, `Target: Varying Delay`). [CLI.meets] another hospital or site (the model is for preoperative use "in patients with PPGL", validated "in a separate cohort of patients from the PMT-trial" "to confirm reproducibility", generalisability from the "international multicentric design"; it meets later patients too, so the place step, with later time untested). [PLACE.several] no: no centre or country column; the cohort flag names two studies holding seven centres, unassigned in the main text; two groups cannot fill 3 folds of whole groups (borderline: the cohort mixes place, era and protocol). [PLACE.units] no: one row per patient, one probable double entry inside IT, cross-cohort look-alikes at chance. Leaf `L-PLACE.random` (`Random · ForcedIIDFromGrouped`). Time basis: [CLI.dated] no; [ORDER.order] no (the raw Patient ID is a sort key: within cohort and outcome sorted by sex, then location; enrolment periods not given and may overlap); [FORCED.test] nothing measurable; [FORCED.reason], [FORCED.risk], [FORCED.groups] no: `L-FORCED.random` (`ForcedIIDFromTemporal`). All matches `split_leaf`, the `splits_comment` and the tags; split_tree.md lists this definition as an example of the leaf.

**R2: random 10 x 3 against the source's split (IT 493 to EV 295)**

| Split | LightGBM | Random forest | Logistic |
|---|---|---|---|
| Shipped 10 x 3, pooled (mean, range) | 0.941 (0.920-0.965) | 0.943 (0.920-0.968) | 0.950 (0.928-0.972) |
| Shipped 10 x 3, ROC AUC over pairs within one cohort | 0.938 | 0.942 | 0.950 |
| Shipped 10 x 3, PMT test rows only | 0.948 | 0.939 | 0.953 |
| Source split IT to EV [95% bootstrap CI] | 0.938 [0.903, 0.968] | 0.924 [0.886, 0.956] | 0.952 [0.926, 0.974] |
| Reverse EV to IT | 0.923 [0.896, 0.947] | 0.941 [0.919, 0.961] | 0.938 [0.914, 0.960] |

- The 34% against 19% prevalence does not flatter the random split: pooled minus within-cohort ROC AUC +0.0023, -0.0005, +0.0009 (SD about 0.003); the cohort flag adds +0.001 to LightGBM (SD 0.003); every test fold mixes both cohorts (PMT 33-43%, 13-25 PMT positives).
- Training on the other cohort costs nothing measurable on PMT: trained on IT against trained on half of PMT filled up from IT, both scored on the other half of PMT, 5 seeds: LightGBM gap +0.0008 (SD 0.008, floor 0.0044), logistic -0.006. One cohort, not a period; no foundation model; cannot support a `StationaryRelation` tag.
- One fixed split cannot rank the models: on the 30 shipped splits all three pairs separate (logistic minus LightGBM +0.009, repeat SE 0.001, 26 of 30; logistic minus RF +0.006, 24 of 30; RF minus LightGBM +0.003, 18 of 30); IT to EV separates only logistic against RF (+0.028 [0.012, 0.047]) and ranks RF and LightGBM the other way (-0.014 [-0.032, 0.003]).
- The brief's "the source's own task and split are tested first and preferred when valid" is a footnote found only in records, with no rule ID; the current rules (SPLIT-19, SPLIT-36, split_tree.md "How to walk it") let a source's split fill in the leaf only where it matches it; here it does not.
- The closest precedent, which round 1 did not cite, is heart_disease (three hospitals, leave one out, the source's transfer design). Set apart: three groups give three splits, two cohorts one split plus a reverse on 295 patients; hospitals are places, these cohorts are studies differing in era and protocol and may share centres. The deafness precedent (same curator, same leaf) agrees.
- Calibration: models trained on IT over-predict the PMT rate (mean 0.24-0.27 against 0.19; 0.10-0.12 against 0.077 for first-tumour patients); ROC AUC unaffected.

**R5: the cohorts' different follow-up.** Patients without metastases: 49 months in PMT against 83 in IT (geometric means, Table 1). On a random split every fold carries the same mix on both sides; the one bias route (a model learns "PMT-like patients are rarely metastatic", partly censoring, rewarded by test labels with the same artefact) is bounded by the cross-cohort part of the pooled ROC AUC (at most +0.002) and the cohort-flag gain (+0.001). The source split gives the largest mismatch: long-follow-up training labels, shortest-follow-up test labels. No follow-up per patient, so censoring cannot be told from case mix. No split fixes it; the approximate fit and its note stay.

**R1, the split side: first-tumour patients on the shipped splits**

| Test rows | LightGBM | Random forest | Logistic |
|---|---|---|---|
| All | 0.941 | 0.943 | 0.950 |
| First-tumour, trained on all | 0.893 | 0.905 | 0.913 |
| First-tumour, trained on first-tumour only | 0.888 | 0.903 | 0.921 |
| Recurrent, trained on all | 0.888 | 0.865 | 0.899 |
| ROC AUC over pairs within the same presentation | 0.892 | 0.896 | 0.909 |

- About 0.045 of the pooled ROC AUC comes from ranking recurrent patients above first-tumour ones.
- Within cohort and presentation (out of fold): PMT first 0.90-0.92, PMT recurrent 0.91-0.92, IT first 0.89-0.91, IT recurrent 0.85-0.88: the IT recurrent patients are the hardest group, not the easiest.
- First-tumour patients only would give 20 x 3 by SPLIT-33 (training side 378), 17-28 positives per test fold; the source split would test 221 PMT patients with 17 positives (0.90-0.94, CI about ±0.07).

**Notes, ranked (none needs a re-split)**

1. New evidence for R1 (USE-3, SEL-7): Eisenhofer et al. 2012 (Eur J Cancer, PMC3372624), NIH and Dresden patients tested 1994-2009 (275 at the NIH), says of its metastatic patients "most of these were enrolled with established metastases or suspected recurrent disease". If IT draws on this NIH series, part of IT's 116 recurrent positives entered with metastases already known. Circumstantial (another paper on an overlapping series); the 2023 supplement could not be reached (PMC reCAPTCHA, Lancet and ScienceDirect 403). On the split side the score does not rest on these rows: the IT recurrent cell is the hardest, and IT to EV (prospective PMT patients enrolled at biochemical screening) scores as the random folds.
2. Time basis wording (SPLIT-32): the definition calls IT "the earlier cohorts", then "the prospective PMT trial", but the main text gives no enrolment years; PRESCRIPT, named among the IT cohorts, ran January 2012 to December 2017 at nine Dutch sites, so IT may overlap PMT in time. Remedy: "the training cohorts (IT)", "enrolled over years at seven centres, no date per patient", without the order.
3. The group basis overstates the cross-cohort look-alikes (LEAK-42, LEAK-43): it says "10-18 pairs beyond chance (possibly patients enrolled twice)", from an age-shift null. Under a null that permutes age within sex and location, the 5-field matches are 47 against 43.0 expected (p = 0.08); the PMT row is recurrent in 10 of 47 against 7.3 (p = 0.17); labels agree 32 against 30 (p = 0.29). Only pairs positive on both sides exceed chance (6 against 2.5, p = 0.014), which shared young SDHB-positive profiles can produce. Volumes differ in all 44 pairs with both volumes (1 within 10%), though volume describes the fixed first tumour. Natural, not repeated patients: reword the sentence.
4. `AssumedStationaryRelation` reasoning missing (SPLIT-32, amended 2026-11-18): the review does not reason, with facts for and against, whether the use case can be taken as stationary, which the amended rule calls an open review issue for a forced split. Arguable here (the place leaf makes the split random either way). For: tumour biology; the cohort reading is flat. Against: SDHB "not tested" for 77 of 493 IT against 3 of 295 PMT (a change in how a feature is recorded); newer functional imaging changes how metastases are found (not checked); referral patterns and assays. Recommendation: keep `ForcedIIDFromTemporal` and add the reasoning to the review.

**Round-1 decisions**

| Decision | Round 1 | Test | Verdict | Evidence |
|---|---|---|---|---|
| R1 keep the 221 recurrent patients | 0.938 all against 0.886 first-tumour; known-at-entry left open | shipped splits on first-tumour patients, trained on all and first-tumour only; cells by cohort and presentation; literature on the NIH cohort | weakened (split side holds; the open fact now leans against) | first-tumour 0.89-0.92; IT recurrent hardest (0.85-0.88), so known labels do not inflate the score; Eisenhofer 2012 (circumstantial); option B gives 20 x 3, the source split 17 test positives |
| R2 random 10 x 3, not IT to EV | source split scores the same | both with bootstrap CIs and the reverse; pooled against within-cohort; cohort flag; forward against contemporaneous; paired model differences | holds | IT to EV 0.924-0.952 against random 0.941-0.950; prevalence gain at most +0.002; flag +0.001; one split separates 1 of 3 model pairs; heart_disease set apart |
| R5 label with varying follow-up | note only | cohort mix per fold; cross-cohort share; calibration | holds | PMT 33-43% per fold; bias route at most +0.002; censoring not measurable per patient |
| R6 probable double entry kept with a note | kept, note | note against the raw rows and splits | holds | both IT, six fixed fields equal, volume unique to the pair, row 475 metanephrine equal to normetanephrine; opposite sides in 14 of 30 splits, same label |

Sources: Pamporaki et al. 2023 (PMC10565306); Eisenhofer et al. 2012 (PMC3372624); PRESCRIPT trial (PMC7261201, NCT01379898); DOAJ entry for the Lancet Digit Health article; ESMO news item.

</details>

<details><summary>Round 2 (2026-11-29): Domain practitioner</summary>

**Verdict:** fit approximate, on a narrower basis than the definition states. For a first tumour, the features are the preoperative findings I would have and the label the outcome I act on (with no horizon). For the 221 recurrent patients (28% of rows, 156 of the 223 positives), the decisions the use case names are already fixed by the guidelines, and new evidence says that in the earlier cohorts they often entered with metastases established: for those rows the fit is close to none (USE-1, USE-3, USE-8). Metric: partly. ROC AUC is the right kind and the source's own, but 62% of the pairs it counts are settled by the history flag alone, and models rank differently on the patients I decide on (Kendall tau 0.43 against the pooled ranking).

**New evidence for R1.** The 2023 Supplementary Methods stay unread (PMC serves `NIHMS1920618-supplement-7.docx` behind a reCAPTCHA, thelancet.com 403, a PDF download from the EJC site denied and not worked around). The cohorts' own sources instead:

| Source | What it says |
|---|---|
| Eisenhofer et al. 2012, Eur J Cancer 48:1739 (PMC3372624, Methods): same group, NIH plus European centres, 1994-2009, same sphere-volume formula and the same "age at initial diagnosis / primary location / multifocal" fields as the Zenodo file | of 105 metastatic patients, "Thirty-five ... were diagnosed with metastases at initial presentation ... and 70 after follow-up ... most of these were enrolled with established metastases or suspected recurrent disease"; "a relatively high proportion (29%) reflecting disproportionate referral of patients with metastases to the NIH" |
| NIH protocol 00-CH-0093 (NCT00004847), eligibility | enrols "known, sporadic or familial PHEO/PGL"; "Patients with metastatic disease must also have an outside oncologist": established metastases enrolled by design |
| PMT study registry NL-OMON36293 | inclusion "suspected" PPGL, criterion "(i) patients with a previous history of PPGLs"; no exclusion for known metastatic disease; follow-up "minimum of two and a maximal five years" |
| Spanish series, Front Endocrinol 2023 (PMC10753179) | of 24 recurrences after resection, 21 metastatic: a recurrence work-up is usually the staging that finds the metastases |
| Endocrine Society 2014 (Lenders et al., JCEM 99:1915) | Rec 2.4: functional imaging at "increased risk for metastatic disease due to large size ... extra-adrenal, multifocal ..., or recurrent disease"; Rec 4.4: "lifelong annual biochemical testing" for all; ESE 2016: at least 10 years for everyone, lifelong for high risk |

Caveat: the overlap of the 2012 cohort with the 493 earlier patients is likely but not proven without the 2023 supplement.

**Answers as the clinician (R1)**

- A real decision moment at a recurrent presentation? The moment is real (a patient under surveillance with a suspected recurrence), the decision is not: a recurrence is itself a guideline trigger for functional imaging, and the patient is already on lifelong follow-up, so the prediction changes neither named decision. The rewording fits the use case to the rows, the factor USE-9 weighs against ("a use case rephrased only to excuse a gap").
- Does a recurrent row describe what I know then? Partly: age at first tumour, the primary's site, size and focality, today's plasma values. It leaves out what I always have: whether metastases are already documented, where the new lesion is (adrenal bed, or bone, liver, lymph node), the time since the first tumour.
- Would I usually already know of metastases? In the earlier cohorts (116 of 147 recurrent patients metastatic, 79%), often yes, by the predecessor paper's account and the NIH's enrolment of metastatic patients. In PMT (40 of 74, 54%), the metastases are usually found by the imaging that confirms the recurrence. Round 1 recommended B "if recurrent patients typically entered with metastases already known"; the evidence now leans that way.
- Wording error: `use_case` ends "(the source's stated use)", but the source states "at first diagnosis ... preoperatively" (Discussion); under A that parenthesis is wrong.

**Measurements** (raw file, same cleaning, random forest, 10 x 3 folds):

| Quantity | Value |
|---|---|
| positive-negative pairs: recurrent positive against first-tumour negative | 78,000 of 125,995 (61.9%), all settled by `previous_ppgl` |
| pairs within first-tumour / within recurrent / first-tumour positive against recurrent negative | 26.6% / 8.0% / 3.5% |
| `previous_ppgl` alone | ROC AUC 0.792 |
| random forest: pooled / first-tumour rows / recurrent rows | 0.942 / 0.904 (SD 0.023) / 0.860 |
| first-tumour rows by cohort: PMT (17 positives) / earlier (50) | 0.894 / 0.901 |
| first-tumour non-metastatic patients classed low-risk at 90% / 95% sensitivity (threshold on the test fold, optimistic) | 71% / 62% |
| 7 models, ranking under pooled against first-tumour ROC AUC | tau 0.43; same best model on 15 of 30 splits; naive Bayes tied 2nd on first-tumour rows, 6th pooled (0.754 on recurrent rows); the top four within 0.01 on first-tumour rows, partly noise |
| pooled against the mean of the two within-group ROC AUCs | tau 1.00; same best model on 26 of 30 splits |
| tumour volume missing among positives: recurrent / first-tumour | 27 of 156 / 2 of 67 (R4's asymmetry is almost entirely the recurrent rows) |

**Questions 1-5, briefly.** (1) Inputs: all present at a first presentation, except SDHB, usually not back before surgery (settled, issue 1 A; costs about 0.002); size from pathology where available, close to my preoperative CT; missing although I always have them: the exact extra-adrenal site (head-and-neck against thoraco-abdominal, which metastasise very differently; the paper's own limitation), local invasion on CT/MRI, family history, and for a recurrence the items above. (2) Target: the right event (synchronous metastases for preoperative imaging, metachronous for follow-up); I want a ranked probability; a proxy only in horizon (R5). (3) One patient at one presentation; random patients of the same tertiary centres are what a referral centre meets; a general hospital sees about 10-20% metastatic and fewer recurrent or SDHB patients, so the ranking may carry over, not the probabilities. (4) Would I use it? Yes, for first-tumour patients: about 0.90 within that group helps decide functional imaging and de-escalate follow-up; I distrust the 0.94 headline and the calibration to 28% prevalence.

**Gaps, ranked:** (1) recurrent presentations (R1): 62% of scored pairs, 70% of positives, the label often known or found by the same work-up (USE-1, USE-3, SEL-7; USE-11 and breast_cancer_prediction point to B); (2) the label has no horizon and is censored by cohort (R5): a PMT "No" means nothing found within 2-5 years, while metachronous metastases appear 5 months to 44 years after the first tumour (mean 8 years) in the predecessor cohort; the noise falls on the PMT first-tumour negatives (204), the group that matters (USE-5, USE-8); (3) extra-adrenal site too coarse; (4) transfer to a new centre untested, probabilities tuned to a referral prevalence; (5) SDHB usually not available before surgery (settled, small).

**What an expert would change**

- Reopen issue 3 and take B: the 567 first-tumour patients (67 positives, about 22 per test fold), `previous_ppgl` dropped; this also removes R4's volume asymmetry (2 of 67 positives missing).
- If A stays: restore "at first diagnosis" as the source's use, name the recurrent rows in `fit_reason` as a population whose label may be known at entry, keep the first-tumour score (0.90) in the notes, update SEL-7's Cases row (its distinguishing fact "metastases found by imaging" does not say when they were found, which is what matters).
- Ask the authors, or get the Supplement by hand, for the share of recurrent patients metastatic at entry: that settles it.

**Metric: partly.** The source selects by AUC ("according to AUC, with consideration of MCC and balanced accuracy", Methods, at both stages); the Discussion's "best MMC and balanced accuracy" picks among five top models of similar AUC, so `Metric.source("roc_auc")` holds (MET-5, R3). No single threshold fixed (the specialists' categories carry probability intervals, MET-6, MET-7); log loss would score calibration to a referral prevalence that does not transfer (MET-8); not top-k, so no AUPRC (MET-9). The problem is the population, not the metric: the metric I would choose is ROC AUC on first-tumour patients, which B gives. If A stays, a stratified ROC AUC ranks models as the pooled one does (tau 1.00), not worth a custom metric (MET-13); keep pooled ROC AUC, report the first-tumour score in the notes.

**Round-1 decisions**

| Decision | Round 1 | Test | Verdict | Evidence |
|---|---|---|---|---|
| R1 keep the 221 recurrent patients, use case reworded | A, deciding fact open | predecessor paper, NIH and PMT eligibility, guidelines; pair composition and stratified ROC AUCs | weakened (leans to B) | Eisenhofer 2012: metachronous metastatic patients "mostly enrolled with established metastases or suspected recurrent disease"; the NIH protocol enrols metastatic patients; guidelines already image and follow every recurrence; 61.9% of pairs settled by the flag; first-tumour 0.904 against 0.942; cohort overlap and the 2023 supplement unproven or unread |
| R3 `Metric.source("roc_auc")` | AUC the source's criterion | re-read Methods and Discussion | holds (origin); scores the decision only partly | Methods select by AUC at both stages, MCC and balanced accuracy break ties; tau 0.43 pooled against first-tumour |
| R4 tumour volume kept missing | kept | missingness by presentation | holds, with a clinical reading | 27 of the 29 missing positives are recurrent (records from a referral after earlier surgery); part of the R1 population; B removes it |
| R5 label with varying follow-up, approximate | approximate | PMT registry follow-up; first-tumour rates by cohort | holds | registry follow-up 2-5 years; metachronous metastases up to 44 years (mean 8); first-tumour metastatic share adrenal 3% against 4%, extra-adrenal 29% against 48% (PMT against earlier); ranking bias small, calibration bias unscored by ROC AUC |

Sources: Pamporaki et al. 2023 (PMC10565306); Eisenhofer et al. 2012 (PMC3372624); NCT00004847; PMT registry NL-OMON36293; Lenders et al. 2014 (PubMed 24893135); Plouin et al. 2016 ESE guideline (summary); Front Endocrinol 2023 (PMC10753179); PMIDs 30097498, 33001846, 35500459.

</details>

<details><summary>Round 2 (2026-11-29): Blind review</summary>

**Verdict:** include with changes. The data is real and matches the published study exactly, and the signal is solid (not trivial). The changes are mostly about describing the task honestly. The paper calls this a first-diagnosis, preoperative prediction, but the strongest feature only exists for patients seen at a recurrence. The table also pools two cohorts that the source keeps apart, and no column says which cohort a row came from.

**What I checked.** 788 rows: 223 metastatic, 565 not. No exact duplicate rows and no duplicates among the features. The counts match Table 1 of Pamporaki et al. 2023 exactly: previous PPGL "Yes" 221 = 31+116+34+40; extra-adrenal 259 = 55+118+53+33; SDHB variant "Yes" 112, "not tested" 80; multifocal + bilateral 93+61 = 154, the paper's "multifocal" 67+33+41+13; metastatic 223 = 166+57. The 45 missing cells (1 age, 1 normetanephrine, 6 metanephrine, 1 methoxytyramine, 36 tumour volume) equal the "30 + 15" missing values of the Nature Communications 2024 re-analysis. The data is genuine, not generated, with the right target.

**Baselines** (10x3-fold stratified CV):

| Model | ROC AUC | Log loss |
|---|---|---|
| Logistic regression on log-transformed values | 0.948 | 0.255 |
| Random forest | 0.946 | 0.270 |
| Tuned LightGBM | 0.944 | not measured |
| Default LightGBM | 0.936 | 0.356 |
| Default HistGradientBoosting | 0.935 | 0.347 |
| kNN | 0.923 | 0.704 |

The ROC AUC standard deviation across folds is about 0.01; the published external-validation AUC is 0.942.

**Concerns, most serious first**

1. The intended use does not match the strongest feature, and the measurement timing is unclear.
   - The paper says the model is for "predictions at first diagnosis of PPGL", "a preoperative approach to predict metastases", but `previous_ppgl` is "local recurrence and/or new tumor" (Table 1 footnote): patients at first diagnosis cannot have it, yet 28% of rows do.
   - It is the strongest single feature: 156 of 221 with it are metastatic (71%) against 67 of 567 (12%); alone ROC AUC 0.79; dropping it lowers logistic regression from 0.949 to 0.904 and LightGBM from 0.944 to 0.897; it covers 70% of metastatic patients against 10-14% of the others in both cohorts.
   - For these patients the blood markers were probably drawn at recurrence, so they likely reflect metastases that already exist; the source never says when samples were taken. Follow-up was much longer for metastatic patients (about 49 against 100 months in the external cohort), so some "No" may be metastases not yet found.
   - Not strict leakage (the feature is known at the blood test), but the honest task is "at presentation with biochemically positive PPGL, new or recurrent, does the patient have or develop distant metastases?", to decide on functional imaging and follow-up. The task holds for first diagnosis alone: the 567 without previous PPGL (67 positive) give ROC AUC 0.913.
   - Change: write that framing into the task description; keep the feature (one of the paper's nine, known at presentation); optionally a first-diagnosis variant without it.
2. Two cohorts are pooled with no cohort column, and the split ignores the source's external validation.
   - The source trains on 493 retrospective patients (NIH 00-CH-0093, PRESCRIPT) and validates on 295 prospective PMT patients. The cohorts differ: 34% against 19% metastatic, SDHB variants in 50% against 27% of metastatic patients.
   - No cohort column, rows shuffled (first 493 rows 27.6% metastatic, last 295 29.5%): the cohort cannot be recovered.
   - Random CV on the pooled data is defensible for comparing methods, but scores are not comparable to the published 0.942 and it hides the shift between cohorts.
   - Change: bring the cohort label over as metadata, not a feature, so the source's split can be an alternative split; at minimum say that two cohorts are pooled.
3. Missing tumour volume carries signal because of how records were kept: 29 of the 36 rows without `primary_tumour_volume` are metastatic (81%, against 28% overall), and 29 of the 36 have previous PPGL; a newly diagnosed patient would always have a tumour size. Small (4.6% of rows; missingness alone ROC AUC 0.56). Change: keep the NaN and document why it is missing.
4. Little room for methods to separate: 788 rows, 223 positives, plain logistic regression is best; the ROC AUC spread (0.92-0.95) is a few fold standard deviations, log loss separates better (0.25-0.36). Change: report log loss alongside.
5. SDHB goes beyond the paper's model: the paper's nine features leave it out (it went to the specialists only); germline results often arrive after surgery, and "not tested" reflects testing habits. Dropping it moves logistic regression from 0.949 to 0.947. Change: keep it, note it may not be known before surgery.
6. Possibly the same patient twice: two rows (male, 54.9 years at first diagnosis, bilateral adrenal, volume 159.5, methoxytyramine 16), other normetanephrine and metanephrine. Negligible; no patient ID to check.
7. Undocumented units and conventions: markers look like pg/mL (medians 621, 61, 14); methoxytyramine has 4 zeros (below quantification?); `primary_tumour_volume` is a spherical volume in cm3 from the diameter (Nature Communications 2024), the paper reports diameter; `tumour_category` splits the paper's "multifocal" into multifocal (93) and bilateral (61). Change: add units, name the positive class.

Column types are fine (5 categorical, 5 float, missing values as NaN). No training weight.

**Could not check:** the raw Zenodo file (download blocked, the fetch tool could not parse the xlsx); the Lancet supplement (publisher page 403), which holds the missing-data handling and the timing of samples; patient overlap across cohorts; the full text of Shaktah et al. 2026 (abstract only).

Sources: Zenodo 7749613; Pamporaki et al. 2023 (PMC10565306); Tayebi Arasteh et al. 2024, Nature Communications (PMC10881983); Crossref 10.1186/s12911-026-03654-3; ESMO news summary.

</details>

<details><summary>Round 2 (2026-11-29): Task gamer</summary>

**Not gameable: no exploit beats the noise band of a random column.** (Reconstructed by the main session from the task gamer's saved per-split scores and scripts in its kit's `work/` folder: the agent ran its attacks but could not hand back a report from its sandbox in three attempts. The numbers below are the agent's own runs, read from its `.npy` outputs; the readings are the main session's.)

Honest baseline: untuned LightGBM on the kit's features, ROC AUC 0.9354 (SD 0.0098) on the 30 shipped splits. A random column added to it gains +0.0018 on average (per seed -0.0002 to +0.0051; SD of the paired differences 0.0059): the noise band.

| Attack (script) | Model | ROC AUC | Paired gain | SE | Splits ahead | Reading |
|---|---|---|---|---|---|---|
| true cohort, recovered by matching the kit to the Zenodo file (`exploits.py`, `match_src.py`) | LightGBM | 0.9379 | +0.0025 | 0.0007 | 21/30 | inside the noise band; needs the source file, which a deployed model would not use; round 1 measured +0.002 |
| true cohort, same | logistic regression | 0.9503 | +0.0023 | 0.0005 | 25/30 | same |
| missing-value indicators (all numeric columns) | logistic regression | 0.9489 | +0.0008 | 0.0003 | 20/30 | nil |
| volume-missing indicator only | logistic regression | 0.9494 | +0.0013 | 0.0002 | 24/30 | small, consistent, below the noise band: the volume gap the column audit measured |
| median fill instead of NaN (removes the missingness signal) | LightGBM | 0.9350 | -0.0004 | 0.0009 | 17/30 | nil |
| median fill plus indicators, against median fill | LightGBM | 0.9359 | +0.0008 | 0.0006 | 19/30 | nil |
| number-format features alone (decimals, whole ages, volume grid, last digits, MTY 10/17) | LightGBM | 0.5952 | | | | the format alone barely ranks (0.594 without the NA flags) |
| baseline plus format features | LightGBM | 0.9319 | -0.0035 | 0.0010 | 6/30 | hurts |
| whole-age flag | logistic regression | 0.9479 | -0.0002 | 0.0004 | 17/30 | nil (the column audit and claim audit saw +0.002 with RF) |
| MTY = 10 / 17 flags (converted values) | logistic regression | 0.9475 / 0.9478 | -0.0005 / -0.0003 | 0.0002 | 12-13/30 | nil: the rounding removed the route |
| volume on a 0.1 cm diameter grid | logistic regression | 0.9471 | -0.0010 | 0.0007 | 18/30 | nil |
| nearest-neighbour labels, train-against-test classifier, value counts over all rows, a hand rule (`more_attacks.py`) | | | | | | no gain (scores not saved; the script's output went to the agent's console only) |

Honest models beat the baseline by more than any attack: logistic regression on logged values 0.9480 (+0.0127, 29/30), random forest 0.9477 (+0.0123), LightGBM with stumps 0.9449 (+0.0096), slow LightGBM 0.9415, extra trees 0.9426. So the task's ranking rewards modelling, not exploits.

Fixes: none needed. The cohort is the only signal outside the features, it needs the published source, and it is worth less than a random column's spread.

</details>

<details><summary>Round 2 (2026-11-29): Precedent check</summary>

Files read, light pandas counts on the raw sheet, the paper's main text re-read (PMC XML through e-utils); the Supplementary Methods could not be fetched (PMC bot page; Europe PMC "not open access"), so R1's deciding fact is still unread. No model trained.

| # | Decision | Verdict | Prompt |
|---|---|---|---|
| R1 | keep the 221 patients with an earlier tumour; use case reworded | consistent with differentiated_thyroid_cancer_recurrence (round 1 missed it); set apart from breast_cancer_prediction; departs, with a stated reason that only partly holds, from wild_type_attr_cardiac_amyloidosis (same curator, same day, opposite outcome) | yes |
| R2 | random 10 x 3, not IT to EV | consistent | no |
| R3 | `Metric.source("roc_auc")` | consistent; one round-1 argument corrected | no |
| R4a | plasma values rounded (14 converted rows) | consistent | no |
| R4b | tumour volume missingness kept as published | departs, with a reason the rules do not accept alone; a distinguishing fact is evident but not written | yes |
| R5 | label at diagnosis or varying follow-up; approximate | consistent | no |
| R6 | probable double entry kept with a note | departs from the drop-to-one practice; one of two reasons holds, the distinguishing fact is evident; the note's wording should change | no (wording) |

Register notes: no flag names this dataset. It misses one real pair: wild_type issue 3 was resolved "d: retired", but the register records `keep` (from the title "Keep an undated past diagnosis..."), so the opposite outcomes of pheo issue 3 and wild_type issue 3 (both SEL-7/USE-3, Andrej, 2026-11-26) were never flagged. Decisions after 2026-11-26 on unmerged branches are not in the register; read with `git diff origin/main...<branch>` (task/breast-cancer-risk, better-data-review, task/review33-data-split-changes, review/unreviewed-33).

**R1: the 221 patients with an earlier tumour**

| Precedent | Curator, date | Facts | Points to |
|---|---|---|---|
| breast_cancer_prediction (CC 2026-10-15; USE-11 Cases) | Lennart, 2026-10-15 | one exam per woman, her earliest in the sample, chosen among several rows (3,133 of 36,714 women had 2-4); no woman dropped; 35,840 of the 36,714 kept exams (97.6%) are returning screens with a prior mammogram, 9,533 had a prior biopsy, both kept as features | neither: USE-11 picks one row among an entity's rows; pheo already has one row per patient, and B would drop 221 patients, which the precedent never did; it kept later visits with their history as features: a fact sets pheo apart |
| bcsc_risk_estimation (task/breast-cancer-risk, unmerged) | Andrej, 2026-11-27 | the source's random exam per woman accepted as "closer to 'any screening visit' than the earliest exam"; prior breast cancer excluded by the source | the source's population |
| differentiated_thyroid_cancer_recurrence (CC 2026-10-26; dataset.py lines 117-120) | Lennart, 2026-10-26 | all 34 patients with ATA high risk or M1 recurred (34 of 108 positives); they "may have the outcome at staging"; kept as the paper's cohort (LEAK-22, LEAK-36); note gives 0.928 on all test rows against 0.901 without them; `M` carries a `Potential leak, kept on purpose:` note | A: same mechanism, same remedy (keep the source's cohort, give the score without the doubtful rows) |
| wild_type_attr_cardiac_amyloidosis (issue 3) | Andrej, 2026-11-26 | retired as an undated past diagnosis ("can we make sure that the target is predicted based on information that is available before the diagnosis?"); one unordered code list per patient, 52% with the companion code I43 | B for rows whose timing cannot be shown |
| stroke_prediction, cdc_diabetes_health_indicators (SEL-7 Cases) | Lennart, 2026-10-26 and 2026-10-15 | the whole positive class a past diagnosis | not alike: here only part of the positives is in doubt |

What sets pheo apart from wild_type, from the data: every feature has a defined time (the presentation, before surgery); no feature comes from the metastasis work-up; a clean first-tumour subset exists (567). But the written reason (selection.md, the SEL-7 Cases row) uses two facts that do not carry it: "metastases are found by imaging" (wild_type's label was also found by an independent measurement, and it was retired), and "the plasma values are taken at that presentation" (measured only for PMT):

| Cohort | Earlier tumour | Of them metastatic | Biochemically negative, earlier against first tumour |
|---|---|---|---|
| PMT (EV) | 74 | 40 | 36% against 6% |
| earlier cohorts (IT) | 147 | 116 | 16% against 9% (adrenal 9% against 6%, extra-adrenal 20% against 18%) |

So for 116 of the 156 recurrent positives nobody has shown when the plasma was drawn. Against the ranking: on present evidence A breaks no Must (SEL-7 by its letter covers interview answers; USE-3 holds per row once reworded), and the rewording follows the curator's earlier widenings to fit the source's rows (mortgage, Lennart 2026-10-22, issue 10 a; force_2020, Lennart 2026-10-21; heart_disease 2026-10-27); "a use case rephrased only to excuse a gap" does not apply because the fit stays approximate. Wording: `use_case` ends "(the source's stated use)", but the source states "at first diagnosis"; better "(the source's stated decision; the source names first diagnosis)". Amendment due: SEL-7's letter is "asked in the same interview", now applied beyond it three times (stroke_prediction, wild_type, pheo), while the closest kept case (thyroid) sits under LEAK-22 and LEAK-36: four like cases over two rules; the next pass should propose an amendment of SEL-7's scope.

Reflection prompt, drafted: Keep all 788 patients, with the reason rewritten as the fact that sets this case apart from wild_type_attr_cardiac_amyloidosis, retired the same day? Background table: wild_type (Andrej 11-26; all positives possibly known; features not dated; retired); stroke_prediction (Lennart 10-26; all positives; not dated; retired); differentiated_thyroid_cancer_recurrence (Lennart 10-26; 34 of 108 positives; dated at staging; kept, 0.928, 0.901 without them); this dataset (Andrej 11-26; part of 156 of 223 positives, share unknown; dated at presentation, plasma timing shown for PMT only; kept, 0.938, 0.886 on first-tumour rows). Options: (a) keep all, the fact written precisely: every feature taken at a defined presentation before surgery, none from the metastasis work-up; whether part of the recurrent positives were known at entry is open, as for the thyroid case's high-risk patients; plasma timing shown for PMT only (pro: follows the thyroid keep, sets the retired case apart on its real fact; con: up to 70% of positives carry the open question against 31% in thyroid); (b) keep only the 567 first-tumour patients (the retired case's standard: a row only when its timing is shown; con: 67 positives, departs from the source's task and the thyroid keep); (c) settle the fact first: ask the authors or obtain the Supplementary Methods (inclusion rules of the NIH protocol, PRESCRIPT and PMT for patients with known metastases), then a or b (con: the PR waits); (d) amend the selection rule's scope: retire when no feature can be dated before the label, keep the source's cohort with the score without the doubtful rows when the features are dated. Recommendation: a, with c if the authors can be asked cheaply.

**R2.** Consistent: deafness (same leaf, Andrej; two recruiting files, both benchmark papers kept the file split, random taken) and bcsc_risk_estimation (Andrej 11-27, unmerged: the source's 75/25 flag tested, scored the same, random kept). SPLIT-36: a source split that differs from the leaf loses ("differing, the leaf decides (SPLIT-5)"); split_tree.md lists no definition shipping another split. The "source task before our own" footnote has no rule ID anywhere in the knowledge files. The prevalence difference adds nothing new. Holds.

**R3.** Consistent. Methods, twice: "according to ... AUC, and with consideration of MCC and balanced accuracy"; Results: "Comparisons of the AUC, with additional considerations of MCC and balanced accuracy ... revealed five top performing ML models, all involving ENS"; Figure 2A legend: the five similar "in terms of AUC", the final one "did not utilize SDHB ... and presented with high MCC and balanced accuracy". AUC selected the five; MCC, balanced accuracy and the SDHB-free feature set broke the tie. MET-5 counts a metric named as the selection criterion as the source's: forest_fires, open_soil_spectral_library, deafness (Andrej 11-26), the aquatic-toxicity rmse call (better-data-review, a looser case), bcsc (11-27); unlike gallstone_disease and the flights record (review33 branch), whose papers report metrics side by side. Even the screening's reading gives `roc_auc` (MCC and balanced accuracy need a threshold, MET-6); only the origin label would change. Correction to round 1: "Table 2 contradicts the Discussion" is a misreading (Table 2 gives each algorithm's best model, TC MCC 0.863 against ENS 0.851; the Discussion compares the five top ENS models, Supplementary Table 4).

**R4a, rounding.** Consistent with LEAK-13 (hepatitis_c_prediction, gallstone_disease); unlike the LEAK-39 drops (gallstone 0.993; deafness's block), because the route is aligned:

| Converted value, rounded | Converted rows | Native rows not metastatic / metastatic |
|---|---|---|
| methoxytyramine 8 (8.35 = 0.05 nmol/L) | 3 | 24 / 4 |
| methoxytyramine 17 (16.7 = 0.1 nmol/L) | 5 | 12 / 3 |

The rounded values land among mostly non-metastatic rows; the format scored 0.531 before rounding, nothing after. Holds.

**R4b, volume missingness.** The closest precedents are kick `WheelType` and expresso_churn_prediction `REGION` (Lennart 2026-10-22; LEAK-38's conditional test, then LEAK-10: missingness that differs by outcome given what is known means the field goes) and mic (a blank because the outcome happened moves the prediction point). Conditional test:

| Earlier tumour | Outcome | Volume missing |
|---|---|---|
| yes | metastatic | 27 / 156 |
| yes | not metastatic | 2 / 65 |
| no | metastatic | 2 / 67 |
| no | not metastatic | 5 / 500 |

The stated reason (median filling moves no model by more than 0.001) is a worth argument, which LEAK-10's clauses say never decides alone. Evident but unwritten: no fix in `_clean` (a median over all rows is barred by LEAK-29, dropping volume drops a main feature), the gain is nil, and whether the blank is a records gap or a mark of metastases already known is R1's open fact. The house form for a kept possible leak is thyroid's `M` note (+0.001, kept, Lennart 2026-10-26). Reflection prompt, drafted: Write the missing tumour volume as a potential leak kept on purpose, as the thyroid case's `M`? Options: (a) keep, as a `Potential leak, kept on purpose:` note with the counts, the nil gain and when to revisit, named in `fit_reason`; (b) treat like kick: drop `primary_tumour_volume` (con: drops a feature worth 0.74-0.78 alone to remove a 0.001 effect); (c) decide with the recurrent-patient question (under its first-tumour option 7 blanks remain among 567: 5 not metastatic, 2 metastatic). Recommendation: a.

**R5.** Consistent with differentiated_thyroid_cancer_recurrence (Lennart 10-21: unverified label and follow-up make the fit approximate; "without dates this cannot be tested") and alfa_battle_2_0_task_2 (Lennart 10-26: kept with a right-censoring note); set apart from heart_failure_followup_survival and fosp_cancer_registry_survival (follow-up time per row, so a fixed horizon was built; none here, so LEAK-23, LEAK-24 cannot apply). Holds.

**R6.** The practice keeps one row per record entered twice (hepatitis_c_prediction, Andrej 11-10, 7 donor panels with all 10 lab values equal; indian_liver_patient_dataset, 11-11, 13 exact copies; heart_disease, one patient with the same dates and readings; mortgage, Lennart 10-22 b). Pheo departs; of its reasons, "one pair cannot move a score" is not admissible (LEAK-43: the size of a score gap does not set the verdict), and "cannot tell which row is right" did not stop the precedents. The distinguishing fact is evident: the link is weak (one six-field match against 0.13 by chance; normetanephrine and metanephrine differ, row 475 at 0.23 and 1.58 times row 468): LEAK-42's verdict 1 or 4, not "entered twice". The note is imprecise ("their plasma values differ", yet methoxytyramine is equal; two random earlier-cohort rows tie on it 2.8% of the time). Wording: an unconfirmed link (one match against 0.13 by chance), not recoverable, both rows kept; normetanephrine and metanephrine differ, methoxytyramine is equal.

**Drift and third exceptions.** No drift for Andrej (metric origin, the split on `L-PLACE.random`, the class-dependent rows decided alike across pheo, deafness, bcsc and the other 2026-11-26/27 decisions). SEL-7 applied beyond its letter for the third time: an amendment is due. Pheo is the first keep of an identified pair under LEAK-42, not a third.

**Round-1 decisions**

| Decision | Round 1 | Test | Verdict | Evidence |
|---|---|---|---|---|
| R1 keep the recurrent patients, reword | A; breast_cancer_prediction cited for B | precedents incl. thyroid and wild_type; breast_cancer's kept rows; plasma timing by cohort | holds on precedent; written reason weakened | thyroid keep (same mechanism); breast_cancer 97.6% returning screens, USE-11 n/a; imaging fact shared with wild_type; plasma timing shown for PMT only (74 of 221) |
| R2 random split | random | SPLIT-36, leaf table, deafness, bcsc | holds | no definition ships a source split |
| R3 metric origin | source | Methods, Results, Figure 2 | holds; one argument corrected | AUC selects the five, MCC and balanced accuracy break the tie |
| R4 rounding | kept, rounded | converted against native values by class | holds | rounded values sit among mostly non-metastatic rows |
| R4 volume missingness | kept (AI assessment) | conditional test by earlier tumour; kick and expresso | weakened (form) | 27 of 156 against 2 of 65; worth argument not admissible alone |
| R5 label horizon | approximate | thyroid, alfa, heart_failure, fosp | holds | no follow-up time per row |
| R6 double entry kept | keep with note | pair values; drop-to-one precedents | holds as a decision; note weakened | methoxytyramine equal; 1 match against 0.13 by chance |

</details>

<details><summary>Round 2 (2026-11-29): Advocate (brief and rebuttal)</summary>

**Opening brief.**

**Position:** ship as Andrej defined it, after wording fixes. No round-2 evidence breaks a Must the definition leaves unfixed; the one real new fact (when plasma was drawn) is answered by rewording, not by changing rows. (One crosstab of the raw sheet run: PMT investigator calls by earlier tumour and outcome.)

1. **The random split (R2) holds on every fresh measurement, and so does the label horizon's effect on it (R5).** Source split against random folds (LightGBM / RF / LR): earlier to PMT 0.938 [0.903, 0.968] / 0.924 [0.886, 0.956] / 0.952 [0.926, 0.974]; random folds on their PMT rows 0.948 / 0.939 / 0.953; the claim audit reproduces the source split (0.925 / 0.947 / 0.943). The prevalence gap adds almost nothing (pooled minus within-cohort +0.0023 / -0.0005 / +0.0009; the cohort flag +0.001 to +0.0025, inside the random-column band of +0.0018, per seed up to +0.0051). One fixed split separates 1 of 3 model pairs and ranks RF and LightGBM the other way; the 30 random splits separate all three. R5 bias at most +0.002, every fold 33-43% PMT. SPLIT-36: the split audit reached `L-PLACE.random` on its own; SPLIT-5 and SPLIT-19: a prescribed split that differs from the leaf loses. The objection rests on the "source task first" footnote (no rule ID in any knowledge file) and a prevalence gap of at most 0.002. Precedents agree (deafness, bcsc); heart_disease is set apart (three hospitals against two studies).
2. **No leak, nothing to game, the plasma rounding works (R4a).** Every gamer attack stays inside the random-column band (converted-value flags MTY 10 / 17 -0.0005 / -0.0003; number-format features -0.0035). Unrounded against rounded +0.0001 / 0 / 0; the removed format flag would have been worth up to +0.0053. Out of fold the 14 converted rows score below the other positives (0.52-0.64 against 0.68-0.76): models do not learn the route as the class. Counts match Table 1; the untrained five-factor count scores 0.904, models beat it by +0.033 to +0.044 on 30 of 30. LEAK-10, LEAK-13 hold; LEAK-39 not triggered; TP-4 holds. Concession: 13 of 14 converted rows have whole-number ages (against 19 of 152); the trace is noise (RF +0.002, LightGBM +0.0001, LR -0.0002); rounding age to whole years is free and the source's encoding ("Age (integer value)"), not opposed; "closes the shortcut" gets reworded.
3. **ROC AUC is the source's metric (R3).** Appendix p 9: performance "determined by comparing the AUCs, with consideration of the MCC and balanced accuracy values"; AUC built the shortlist at both stages; MCC, balanced accuracy and an SDHB-free feature set broke the tie among five ensembles at 0.940-0.944. MET-5 counts the named selection criterion as the source's; MET-6 bars MCC and balanced accuracy anyway (no threshold fixed; costs 1-20 tuned). Log loss would score calibration to a referral prevalence (MET-8). Concession: extend `reference` with the tie-break; retract round 1's "contradicted by Table 2".
4. **Keep all 788 patients (R1).** The new evidence narrows round 1's open fact but does not meet round 1's own test ("typically entered with their metastases already known"). Round 2: plasma sampled at presentations "with primary, recurrent and/or metastatic PPGL"; claim-audit bound at least 19 of 156 recurrent positives (12%), up to 86 (55%), the 19 only if each recurrence came more than a year after the first tumour; the column audit's "at least 70" counts metastases found a year or more after the first tumour, including those found by the recurrent visit's own work-up, the case the use case predicts; Eisenhofer 2012's overlap is "likely but not proven". So "typically" is not shown; as a share of all positives the possibly known labels are 9% to 39%. Precedent differentiated_thyroid_cancer_recurrence (Lennart, 2026-10-26): 34 of 108 positives (31%) "may have the outcome at staging", kept as the paper's cohort (LEAK-22, LEAK-36), the score without them in a note (0.928 against 0.901): same mechanism, overlapping share, same remedy. breast_cancer_prediction is not alike (USE-11 picks one row among several; it kept 97.6% returning screens); wild_type is set apart (undated claims history; here every feature is taken at a defined presentation before surgery, none from the metastasis work-up). Measurement (EV-2 outranks inference): if known metastases made recurrent positives easy, they would score highest; the earlier-cohort recurrent group is the hardest (0.85-0.88 against 0.89-0.92); pooled and within-presentation ROC AUC rank models the same (tau 1.00); `previous_ppgl` settling 62% of pairs reflects a risk factor known at the presentation (USE-6; Endocrine Society 2014, Rec 2.4). The source's design: the PMT protocol targets "the presence or subsequent occurrence of metastatic disease" and enrols patients with an earlier tumour; its entry-time metastasis call exists for 55 of the 74 recurrent PMT patients (raw file), based almost only on methoxytyramine: the decision moment exists in the source's design. The blind reviewer, without our definition, proposed A's framing. On present evidence A breaks no Must (SEL-7's letter covers a label reported in the same interview; USE-3 holds per row once reworded; "a use case rephrased to excuse a gap" is a Weigh factor against a direct fit, and this fit stays approximate). Concessions (USE-8, wording): drop "(the source's stated use)"; say in `row` that some presentations were with metastatic disease; say in `fit_reason` that at least 19 recurrent positives had metastases diagnosed before this presentation, possibly more, and that for recurrent rows `tumour_category` describes later tumours (29% against 5% multifocal); keep the first-tumour score (0.89-0.92) in a note, the thyroid form; correct the SEL-7 Cases row's distinguishing fact. If the curator holds the fact typical, B (567 patients, 67 positives, 17-28 per test fold, TP-5 fine) is the mild fix and still ships: R1 is a framing call, not a reason to hold the dataset.
5. **The volume gaps stay, written as a kept potential leak (R4b).** 27 of 29 metastatic patients without a volume are recurrent; among first-tumour patients the gap is even (2 of 67 against 5 of 500, p = 0.20); the source computes volume from at least two recorded diameters of the first tumour, so a gap means that record is not on file. A flag adds +0.0006 to +0.0015 (column audit) or +0.0013 (gamer), below a random column; a median fill -0.0010 / +0.0012 / 0. LEAK-6: "a slight optimism with a known cause can stay with a note"; LEAK-7: the smallest fix; the alternatives are worse (a median over all rows is transductive, LEAK-29; dropping the column removes one of the source's nine features, worth 0.74-0.78 alone); kick's WheelType was a side field worth +0.066. Concession: the written reason argues from worth alone, which LEAK-10's clauses and LEAK-43 do not accept; rewrite it as a `Potential leak, kept on purpose:` note with the counts, the cause and the gain, named in `fit_reason`. Same open fact as R1; gone under B.
6. **The double entry (R6) holds; two notes need rewording.** Rows 468 and 475 are the only six-field match; reword as an unconfirmed link (one match against 0.13 by chance; NMN and MN differ, MTY equal; both kept); LEAK-42's drop applies to identified copies. `group_basis`: "10-18 pairs beyond chance" becomes natural look-alikes (47 against 43.0, p = 0.08; LEAK-42 verdict 1), which supports the random split. `time_basis`: drop the order "earlier cohorts, then PMT" (PRESCRIPT 2012-2017, PMT from 2010); add the SPLIT-32 stationarity reasoning to the review; the split does not change.
7. **Everything else is wording** (principles step 3; keep with a documented note): volume unit cm3, an ellipsoid, size from imaging and/or pathology; decode `S` as "solitary"; the screening's PRESCRIPT and NIH 00-CH-0093 (the claim audit finds neither in the paper, the column audit says the Zenodo text confirms both).

Summary: ship after wording changes. Validity: SEL-3 holds; USE-1, USE-3 hold at the reworded prediction point; USE-8 approximate, `fit_reason` extended (recurrent positives possibly known at entry, 9%-39% of positives, as in differentiated_thyroid_cancer_recurrence); SEL-7 not triggered by its letter; LEAK-10, LEAK-13 hold (age rounding optional); LEAK-39 not triggered; SPLIT-36 forced leaf holds, R5 bias at most +0.002. Value: TP-4 holds; MET-5 `roc_auc` the source's (reference extended). Quality: volume note as a kept potential leak; unit, double-entry, look-alike and time-basis wording. For the curator: R1, A against B, a framing call; both ship.

**Rebuttal.**

Concedes the critic's points 2 to 6 (wording fixes plus rounding age to whole years in `_clean`); disputes point 1 on the remedy: keep all 788 patients (A) rather than first-tumour patients only (B), with every wording fix point 1 asks for under A.

1. **The 221 recurrent patients: remedy disputed, wording conceded.** Round 1's condition ("typically entered with their metastases already known") is not met: the bound is 19 to 86 of 156 recurrent positives (12%-55%), the 19 only if each recurrence came more than a year after the first tumour; the NIH referral sentence and Eisenhofer 2012 are circumstantial (cohort overlap "likely but not proven"); "weakened, leaning to B" is not "typically", and the precedent report marks R1 holding on precedent. The like case is differentiated_thyroid_cancer_recurrence (Lennart, 2026-10-26: 34 of 108 positives, 31%, "may have the outcome at staging", kept as the paper's cohort under LEAK-22 and LEAK-36, the score without them in a note): features dated at one visit, only part of the positives in doubt (9%-39% of all 223 here), a clean subset to report; the retired cases differ on exactly those facts (stroke_prediction: every positive in doubt; wild_type: undated features that could not be cut). "No decision at a recurrence" proves too much: Endocrine Society Rec 2.4 also orders functional imaging for "large size, extra-adrenal, multifocal" tumours, so the 124 extra-adrenal first-tumour patients B keeps would have no decision either; the risk grade still sets how long follow-up lasts (ESE 2016). The score shows no known-label shortcut: the earlier-cohort recurrent group is the hardest (0.85-0.88 against 0.89-0.92); the 61.9% of pairs settled by `previous_ppgl` and their 0.045 come from a risk factor known at the presentation (USE-6); pooled and within-presentation ROC AUC rank models the same (tau 1.00); the tau of 0.43 against first-tumour rows is among models within 0.01, "partly noise". USE-1, USE-3, USE-5 hold per row once reworded; SEL-7 is applied beyond its letter, which calls for an amendment, the curator's rule change, not a Must broken today. B has costs: on the 567 an untrained five-factor count scores 0.888 against models 0.888-0.921 (unpaired), so B's value must be proved again with the task probe and a paired TP-4 run (A passes TP-4 on 30 of 30); under B 0 to 67 later metastasis-only visits may still be coded "No". Conceded under A: drop "(the source's stated use)"; name metastatic presentations in `row`; say in `fit_reason` that 19 to 86 recurrent positives may have had metastases found before the visit, that plasma timing at the recurrent visit is shown for PMT only, and that `tumour_category` describes the later tumours; keep the first-tumour score (0.89-0.92) in a note, the thyroid form. A against B is a weighing call for the curator; both ship; B only after the task probe and a paired TP-4 run.
2. **The SEL-7 Cases row and the wild_type consistency: conceded, no change to the remedy.** Rewrite the row with the real distinguishing fact (every feature dated at a visit before surgery; known at entry open; plasma timing shown for PMT only; thyroid as the like case); put the consistency prompt to the curator; flag the register's `keep` for wild_type; propose a SEL-7 scope amendment (third application beyond its letter). The prompt has precedents pulling both ways, so it does not by itself settle B.
3. **Missing tumour volume: conceded on the form.** The written reason measures only worth, and its number does not reproduce (RF 0.9432 with -1 fill, 0.9460 with median fill). No drop; a `Potential leak, kept on purpose:` note with the odds ratio 6.4, the mechanism (the first tumour's diameters not on file), the gain (+0.0006 to +0.0015) and when to revisit, named in `fit_reason`; decision 2's reason rewritten. On USE-3: the mechanism is missing records, not a blank written because the outcome happened; whether the outcome was known is point 1's open fact; gone under B.
4. **Whole-number ages: conceded.** Round `age_at_first_diagnosis` to whole years in `_clean` (free, the source's "Age (integer value)"); reword bullet 6 and decision 1; needed under B too.
5. **The metric's reference: conceded.** Extend it with the tie-break (Supplementary Table 4); retract "contradicted by Table 2"; `roc_auc` and its origin stay.
6. **The other refuted notes: all conceded** (volume in cm3, ellipsoid, imaging and/or pathology; the double entry as an unconfirmed link without "cannot move a score"; the look-alikes natural; the time basis without the cohort order; the stationarity reasoning added, `ForcedIIDFromTemporal` kept; `S` as "solitary"). None changes a score.

Verdict: ship after changes (wording; age rounded). Agreed: R2, R5, R3 (reference extended), R4a plus age rounding, R4b as a kept potential leak, R6 reworded, no exploit. Open for the curator: R1, A (all 788, thyroid precedent, reworded) or B (567, after the task probe and a paired TP-4 run), both ship; the SEL-7 consistency prompt and amendment; the register's wild_type entry.

</details>

<details><summary>Round 2 (2026-11-29): Critic (brief and rebuttal)</summary>

**Opening brief.**

**Verdict asked for:** ship after changes, above all option B of issue 3 (first-tumour patients only); the rest are one-line fixes in `_clean` and the notes. No exclusion.

**Conceded:** R2 (the source's split 0.924-0.952, CI about ±0.03; random folds score the PMT rows 0.937-0.953; prevalence gains at most +0.002); R5 (approximate fit, bias route at most +0.002); the metric (`roc_auc` as the source's, MET-5); the plasma rounding (no decimals left; rounded 8 and 17 sit among native negatives); no exploit beats a random column; the dropped columns, the data against Table 1, SDHB. Not relied on: USE-11 and breast_cancer_prediction (already one row per patient).

1. **The 221 recurrent patients: part of their label predates the row, and the named decisions do not rest on the prediction (R1; validity, Must).**
   - The label is counted from the first tumour (appendix p 2: "within a year after initial diagnosis of primary tumors" synchronous, "a year or more after" metachronous); a recurrent row's plasma comes from a later visit, sampled when patients "presented with primary, recurrent and/or metastatic PPGL" (p 2; quotes checked in `mmc1.txt`). So for these rows the label counts metastases found before the moment the row stands for.
   - Supplementary Table 1: synchronous 63 of 166 (earlier) and 23 of 57 (PMT) against 50 and 17 first-tumour positives: at least 19 and up to 86 of the 156 recurrent positives had metastases within a year of the first tumour, known before the recurrent visit if it came more than a year later (not stated per patient). The earlier cohorts come "mainly from the NIH, a tertiary referral center that specializes in patients with recurrent and metastatic PPGL" (p 7); the NIH protocol enrols metastatic patients by design (NCT00004847); Eisenhofer 2012: "enrolled with established metastases or suspected recurrent disease" (circumstantial).
   - No decision at a recurrence: Endocrine Society 2014 orders functional imaging for "recurrent disease" (Rec 2.4) and lifelong follow-up for all (Rec 4.4).
   - "(the source's stated use)" is false: the source says "at initial tumor diagnosis" (p 17; Discussion).
   - Effect: 61.9% of the pairs ROC AUC counts are a recurrent positive against a first-tumour negative, all ordered by the history flag; about 0.045 of the pooled score comes from ranking the two groups; all rows 0.941-0.948, first-tumour rows 0.885-0.913; models rank differently there (Kendall tau 0.43).
   - Round 1's own condition ("choose B if you hold that these patients typically entered with their metastases already known") is now met: four reports mark R1 weakened, leaning to B.
   - Rules: USE-5, USE-3, USE-1 (Must); SEL-7 by its concern (applied beyond its letter, as for stroke_prediction and wild_type).
   - Remedy: B (`previous_ppgl == "No"`, column dropped; 567 patients, 67 positives, 17-28 per test fold, TP-5 holds; 20 x 3 by SPLIT-33); `use_case`, `row`, `known` back to the source's "at first diagnosis"; fit stays approximate. Disclose: the margin over a simple count is thinner (five-factor count 0.888 on the 567, not paired; models trained and tested there 0.921 LR, 0.903 RF, 0.888 LightGBM), so B needs the task probe and a paired TP-4 re-run before it ships; a later visit with metastases only may be coded "No" (0 to 67; needs a note). If A is kept: drop "(the source's stated use)", name metastatic presentations in `row`, say in `fit_reason` that 19 to 86 recurrent positives may have had metastases found before the visit, add `tumour_category` to the fields describing the later tumours (multifocal 29% against 5%).
2. **The written reason for A (the SEL-7 Cases row) does not hold; the same-day opposite call on wild_type was never flagged (Must; consistency).** The row ("metastases are found by imaging and the plasma values are taken at that presentation", selection.md) fails on both parts: how a label is found says nothing about when (wild_type's label also came from a separate measurement, and it was retired); plasma at the recurrent visit is shown for PMT only (biochemically negative 36% against 6%), hardly in the earlier cohorts (16% against 9%), which hold 116 of 156 recurrent positives, and that visit can be the metastatic one. The same question was decided two ways the same day by the same curator (wild_type issue 3 retired, this issue 3 kept, both Andrej 2026-11-26); the register records wild_type as `keep`, so no flag fired. Rules: principles.md "Treat like cases alike", consistency checks 2 and 4 (SEL-7 beyond its letter a third time: amendment due). Remedy: under B the Cases row records a keep of first presentations with the recurrent rows dropped (matching wild_type); under A rewrite it with the real distinguishing fact (every feature dated at a visit before surgery; known-at-entry open; plasma timing shown for PMT only), put the consistency prompt to the curator, propose a SEL-7 scope amendment. Either way flag the register's misreading of wild_type.
3. **Missing tumour volume follows the outcome given the other features (R4b; LEAK-10, weak).** Odds ratio 6.4 given `previous_ppgl`, location, cohort, SDHB, multifocal and age (p = 0.00014); recurrent 27 of 156 positives against 2 of 65 (p = 0.004), first-tumour 2 of 67 against 5 of 500 (p = 0.20); mechanism: the first tumour's diameters not on file for patients referred later. The stated reason only measures worth, and its number was not reproduced (RF 0.9432 with -1 fill, 0.9460 with median); worth never decides alone (LEAK-10); decision 2's reason does not explain 17% against 3% within the recurrent rows. Effect small (flag +0.0006 to +0.0015; +0.0013, 24 of 30), below a random column's band. Rules: LEAK-10, USE-3 ("a field that is blank because the outcome already happened"), LEAK-6, LEAK-7; kick and expresso dropped their fields after the same test, with larger gains. Remedy: gone under B; under A no drop (volume alone 0.74-0.78) but a `Potential leak, kept on purpose:` note with the conditional numbers, the mechanism, the gain and when to revisit, named in `fit_reason`, decision 2's reason rewritten.
4. **The converted rows still carry a format: whole-number ages (R4a; LEAK-13, weak).** 13 of the 14 converted rows have a whole-number age, against 19 of 152 positives and 50 of 327 negatives among the other earlier-cohort patients (Fisher p = 6e-10): "removes the format ... closes the shortcut" is refuted. Effect weak (whole-age flag RF +0.0020 ± 0.0005, 21 of 30; LightGBM +0.0001; LR -0.0002); moves no ranking. Rules: LEAK-13, LEAK-6 (a confirmed route goes even when small). Remedy: round `age_at_first_diagnosis` to whole years in `_clean` (the source's own "Age (integer value)", appendix p 3; costs nothing: RF -0.0001, LightGBM +0.0003, LR 0.0000); reword bullet 6 and decision 1. Needed under B too (5 of the 14 converted rows are first-tumour patients).
5. **The metric's reference is incomplete (R3; MET-5, wording).** The final model was picked from five ENS models tied on AUC (0.940-0.944) for the highest MCC (0.852) and balanced accuracy (87.8%), not the highest AUC (R2P9_MC20, 0.944; appendix p 9, Supplementary Table 4); round 1's "contradicted by Table 2" is wrong. Remedy: extend the reference ("Methods: candidate and top models selected according to AUC, with consideration of MCC and balanced accuracy; the final model chosen by MCC and balanced accuracy among the five top ENS models (appendix, Supplementary Table 4)"); add the correction to the review.
6. **Notes the round-2 evidence refutes (P7; EV-2; no score changes).** Volume: cm3, an ellipsoid from at least two recorded diameters, from imaging and/or pathology records, not "unit not stated ... spherical". Double entry (R6): methoxytyramine is equal, so "plasma values differ" holds for NMN and MN only; "one pair cannot move a score" is not admissible (LEAK-43); write an unconfirmed link (one six-field match against 0.13 by chance), both kept. Group basis: "10-18 pairs beyond chance" does not hold (47 against 43.0 expected under an age permutation within sex and location, p = 0.08; labels at chance; LEAK-42 verdict 1). Time basis: "earlier cohorts, then the prospective PMT trial" states an order the paper does not give (PRESCRIPT 2012-2017, PMT from 2010); write "enrolled over years at seven centres, no date per patient" (SPLIT-32). Stationarity reasoning missing (SPLIT-32 amended 2026-11-18): add the facts for and against (SDHB "not tested" for 77 of 493 earlier against 3 of 295 PMT); keep `ForcedIIDFromTemporal`. Decode `tumour_category` "S" as "solitary" (CLEAN-12).

The critic's own numbers (count 0.888 on first-tumour rows, whole-age counts, 5 first-tumour converted rows) come from one inline pandas run on the raw file.

**Rebuttal.**

Concedes the advocate's points 1, 2, 3, 6, 7 and most of 5; point 4 (R1) is the one dispute. One more check run: the PMT investigator's calls by earlier tumour and outcome (raw file).

1. **Split (R2) and label horizon (R5): conceded.**
2. **No leak, plasma rounding (R4a): conceded, one correction.** The age rounding is not "optional": the route is confirmed (13 of 14 against 19 of 152); LEAK-13 asks for every row at the precision of the measured values, LEAK-6 says "a confirmed leak goes even when small". In `_clean`, needed under B too (5 of the 14 converted rows are first-tumour patients).
3. **Metric (R3): conceded** (reference extended, round 1's "contradicted by Table 2" retracted).
4. **Keep all 788 (R1): disputed.**
   - "Typically" is not the test (round 1's wording, not a rule). The rule tests are per row: the appendix starts the label's clock at the first tumour, so for a recurrent row the target by definition includes metastases found before the visit the row stands for, a mismatch built into the label for 28% of rows (USE-5, USE-3, Must), not a question of share. A Must that can be fixed in the definition is fixed there (principles.md, Strengths); B is a filter.
   - The 9%-39% share is no upper bound: the 19-86 bound counts only synchronous metastases; the 137 metachronous positives can also have had theirs found before the recurrent visit, which the NIH referral pattern suggests. Within the rows at issue the floor is 12% of recurrent positives, and the advocate concedes some labels were known at the prediction point.
   - The thyroid precedent is set apart by four facts: (1) every thyroid row is at the source's own prediction point (initial staging), while the recurrent rows here sit at a moment the source does not name (the rewording is ours); (2) thyroid's doubt was an unverified label definition, while here the appendix documents that the label's clock starts before the row; (3) thyroid tested its doubt (leaving out as many other top-ranked positives also gave 0.901: the drop measured hardness, not a leak), no such test here; (4) the doubtful group holds 70% of the positives here, 31% in thyroid. The closer precedent on timing is wild_type (Andrej, the same day): order of label and prediction point not shown row by row, retired; here the order fails on the label's side, and B cuts the rows instead of retiring.
   - The hardest-group measurement does not answer the question: within-group ROC AUC measures ranking among recurrent patients; no field records "metastases already known", so a known label need not make a row easy to rank; it answers "is the score inflated within the group", not "is there a prediction at all". The pooled score still takes about 0.045 from ordering the two groups; tau 1.00 shows a stratified metric would not help, not that the population fits (against first-tumour rows tau 0.43, same best model on 15 of 30).
   - USE-6 and Rec 2.4 cut the critic's way: Rec 2.4 makes "recurrent disease" by itself a trigger for functional imaging, and everyone is on lifelong follow-up (Rec 4.4), so for these rows the named decision is taken on the flag without the model (USE-1, a decision on each row).
   - The PMT entry-time call, conceded for PMT only: 55 of 74 recurrent PMT patients have a call; of the 40 recurrent PMT positives, 16 were called "NO" and 9 had no call ("false negative"); for recurrent PMT rows the visit looks like a real prediction moment. But PMT holds only 40 of the 156 recurrent positives; the doubt sits in the earlier cohorts (116 positives): no entry call, plasma not shown to be drawn at the recurrence (biochemically negative 16% against 9%), a referral centre for metastatic disease.
   - The blind reviewer's framing carries little weight: it could not read the supplement or the raw file, and offered a first-diagnosis variant itself.
   - SEL-7 beyond its letter: the critic rests on USE-5, USE-3, USE-1; an amendment is due. USE-9's factor not relied on.
   - Remedy: B stands (567 first-tumour patients, `previous_ppgl` dropped, 20 x 3 folds), after a re-run task probe and a paired TP-4 (unpaired count 0.888 against 0.888-0.921). If the curator keeps A, both sides agree on the minimum wording: drop "(the source's stated use)"; add metastatic presentations to `row`; in `fit_reason` name the 19 or more recurrent positives whose metastases may have been found before the visit and that `tumour_category` describes later tumours; keep the first-tumour score in a note; correct the SEL-7 Cases row.
5. **Volume gaps (R4b): remedy conceded, one word disputed.** LEAK-6's "known cause" is tied to R1's open fact: if the first tumour's records are missing because the patient was referred with metastases, that is USE-3's "a field that is blank because the outcome already happened"; the note should say so.
6. **Double entry, group basis, time basis, SPLIT-32: conceded.**
7. **Wording: conceded.** For PRESCRIPT and NIH 00-CH-0093 quote the Zenodo text (the column audit found it names both; the claim audit found neither in the paper).

</details>
