---
unique_name: breast_cancer_prediction
name: Breast cancer prediction
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: No (Retired)
decision_markers:
- Trivial
tags:
- New IID
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
- Clinical Study
collections:
- TabSTAR
original_source: GOV Website
year: '2014'
collection_period: Jan 2005 - Dec 2008
domain: medical & healthcare
required_split:
- Random (IID)
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.bcsc-research.org/index.php/datasets/mammography_dataset
- https://www.kaggle.com/datasets/haithemhermessi/breast-cancer-screening-data-set
- https://www.openml.org/search?type=data&id=43687&sort=runs&status=active
source_row: 677
type_adapter_id: curation-record-v1
---

## Comments

Cancer type and Is_Binary_Indicator_Of_Cancer_Diagnosis and Radiologists_Assessment might be target cols

"Some women contribute multiple examinations to the dataset." -> some leakage / problems

**Assessment (AI, 2026-10-07):** The original is the BCSC Digital Mammography Dataset (bcsc-research.org, 2014; download after a registration form, "teaching tool only"). Our file is byte-identical to the BCSC's `dataset.csv`; Kaggle and OpenML 43687 drop two duplicate rows. Target: cancer within one year, the BCSC's own question ("predict occurrence of any cancer using patient characteristics and mammography assessment"). Cancer type encodes the label and is dropped; TabSTAR keeps it. 3,133 of 36,714 women (`ptid`) have 2-4 exams; the 20 of them with cancer are positive only on their last. Grouped by woman. The BI-RADS assessment alone gives AUC 0.907, boosted trees 0.93; without the radiologist's readings, logistic regression reaches 0.58. Open: does the breast_w image rule cover these readings?

CC (2026-10-15, Lennart): The BI-RADS readings are valid tabular inputs: screening programmes run tabular risk models on them, so the image-scoring rule (breast_w) does not apply; the real-world use decides. One exam per woman, her earliest, with IID folds: the use case is one woman's screening read and most women have one exam.

**Assessment (AI, 2026-10-15):** One exam per woman keeps 36,714 rows and 239 of the 259 cancers (the 20 women with cancer and several exams are positive only on their last exam). Untuned LightGBM scores alike either way (ROC AUC 0.928 earliest exam, 0.923 latest, 0.925 all exams grouped). Regularised LightGBM 0.929 and a random forest 0.927 beat the assessment alone (0.914) on 8 of 9 splits.

CC (2026-10-15, Lennart): Ship (review of the 2026-10-07 run).

CC (2026-10-21, Lennart): "yes we should have one clear way to treat 0/1 flags": every 0/1 flag (a feature holding only 0 and 1, plus missing values; booleans too) is categorical (CLEAN-14, amended). Typed categorical here: comparison_mammogram_available, current_hormone_therapy, prior_breast_biopsy, prior_mammogram, family_history_breast_cancer.

**Assessment (AI, 2026-10-21):** Metric declared under MET-1..13: fallback roc_auc — The BCSC page poses the question (predict any cancer from patient characteristics and the mammography assessment) but names no metric; it suggests the data for 'statistical methods for binary outcomes'.

**Assessment (AI, 2026-10-30):** Dtype review (branch ordinal-and-censored-levels; the column decisions with their codebook evidence are on the review board): left unordered: `birads_assessment` (a level outside the scale is a state of its own); ordinal scales shipped as numbers, left as numbers for the curator's review: `birads_breast_density`.

CC (2026-10-31, Lennart): marks on the review board of PR #37 (ordinal scales in the codebook's order, also when shipped as numbers; a state outside a scale missing when the column has no other missing value, else the lowest level; cycles ordered; codes shipped as numbers as categories): 1 ordinal scales shipped as numbers are ordered categories (point 3); 1 columns with a state outside the scale ordered, the state placed by the rule.

**Assessment (AI, 2026-10-31):** better data: the data-scouting run of 2026-10-30/31 found a related task: `bcsc_risk_estimation` (TBD -> Yes, priority 3). Each is screened in its own record; this record's verdict stays the curator's.

CC (2026-11-01, Lennart): the decode rule (a code whose codebook says in words what each level is carries the words; a score without them is a number): 1 coded columns carry their words.

CC (2026-11-17, Andrej): the declared split (random, 3x3 folds, `ForcedIIDFromTemporal`) is checked: the split decision tree, walked without the current split, reaches the split it ships (blind split walk).

CC (2026-11-18, Andrej): the forced tag stays (Review issue 1, A; stationarity reasoning, SPLIT-32 as amended today): no reason to take later samples as interchangeable. The main feature is a reading that technology and BI-RADS coding changed; changed coding is a fact against.

CC (2026-11-27, Andrej): the task as defined is not a forecast but the radiologist's own read, and the source is a teaching set (Review issue 2 open).
- Source: the BCSC Digital Mammography Dataset is "recommended for use as a teaching tool only; they should not be used to conduct primary research" (BCSC page), for "teaching data analysis, epidemiological study design, or statistical methods for binary outcomes or correlated data". It is a random sample of 20,000 film and 20,000 digital screening mammograms (2005-2008), with cancers found by linking to cancer registries, which "are used in assessing mammography accuracy".
- No prediction task from the source: overview and codebook pose none. The "source's own question" in `dataset.py` is question 4 of a linked example exam ("Construct a model to predict occurrence of any cancer using patient characteristics and mammography assessment"); the exam's main questions compare the sensitivity, specificity and PPV (share of positive reads that are cancer) of digital and film reads. The task came in through TabSTAR (OpenML 43687), which also keeps the cancer type, a copy of the label.
- The read is the follow-up decision, not a prediction of it: BI-RADS (the radiologist's 0-5 category for the mammogram) 0 means more imaging, 4-5 a biopsy, 1-2 routine screening. Cancers are found through that work-up: women read 0, 4 or 5 (8% of women) hold 87% of the cancers; women read 1-2 can only show up later as interval cancers (found between screens).
- So the score measures the read's accuracy, which the dataset was made to teach: ROC AUC 0.914 for the read alone, 0.93 for the models. Without the radiologist's readings logistic regression reaches 0.58; the BCSC's published risk model at the screening visit, before the read, reaches a c statistic (ROC AUC) of 0.62-0.63 (Barlow WE, White E, Ballard-Barbash R, Vacek PM, Titus-Ernstoff L, Carney PA, Tice JA, Buist DSM, Geller BM, Rosenberg R, Yankaskas BC, Kerlikowske K. Prospective breast cancer risk prediction model for women undergoing screening mammography. J Natl Cancer Inst. 2006;98(17):1204-1214. doi:10.1093/jnci/djj331).
- Lennart's 2026-10-15 argument for the readings cites the BCSC Risk Calculator, which takes the density reading, not the assessment.

CC (2026-11-27, Andrej): review issue 2, B: the radiologist's BI-RADS assessment is dropped; the task is the risk at the screening visit, before the read (fit approximate: the one-year label and this exam's density stand in for the longer horizon and prior density of the decisions). It is the same question as `bcsc_risk_estimation` on other data (2005-2008, 36,714 women, other inputs), kept as a second dataset of that task.

CC (2026-11-27, Andrej): the declared metric (ROC AUC of the predicted probability of a cancer within a year, the binary fallback; the BCSC page names none) is checked and stays as declared.

CC (2026-11-27, Andrej): ship as defined (review of 2026-11-27), as the risk task before the read (issue 2, B).

CC (2026-11-29, Lennart): review issue 3, B (second round): the radiologist's BI-RADS assessment is an input again, and the task is the decision after the read: once the screening mammogram is read, the breast imaging team estimates the chance of a cancer within a year from the read and the risk factors, to set the follow-up the category leaves open (a biopsy or a short-interval check after a probably benign or suspicious read, extra imaging after a negative read for a woman at high risk). The source's own question 4 asks for this model. This changes Andrej's decision of 2026-11-27 (issue 2, B, the risk before the read), for Andrej to approve.

**Assessment (AI, 2026-11-29):** applied in `dataset.py` (the read restored as before 7f196d3d: levels 1-5 ordered, 0, the recall, missing by the placement rule of 2026-10-31; fit approximate: the final category only, no descriptors of each finding, and a one-year label). Evidence: BCSC example question 4 ("Construct a model to predict occurrence of any cancer using patient characteristics and mammography assessment"); Ayer et al. 2010 (Cancer 116:3310), a post-read model of BI-RADS findings and demographic factors, ROC AUC 0.965 against 0.939 for the radiologists; the registries follow the women sent back to routine screening (27 of the 239 cancers come from the 33,679 women read 1-2). Consistency check: follows the rules and Lennart's calls (2026-10-15 on this dataset; the USE-6 rows of 2_month_survival_rate_prediction, brazilian_ecommerce and bias_correction; regensburg_pediatric_appendicitis, where the decision to operate stayed out of the inputs, set apart by the follow-up the read leaves open). `dataset check`: 0 errors, 0 warnings. Untuned task probe (5 of 9 splits): linear ROC AUC 0.923, LightGBM 0.920, random forest 0.917, the assessment alone 0.915; flags `one_feature` (TP-4: settled 2026-10-15, regularised LightGBM and a random forest beat the read on 8 of 9 splits) and `no_spread` (TP-3: the families within 0.012, paired SE 0.007; to re-check with tuned results).

CC (2026-11-30, Lennart; agreed with Andrej): retired, `No (Retired)` with `Trivial` (TP-4; review issue 3, C, with this marker instead of `No Good Target / Scientific Discovery`). The use case is real: refining a radiologist's BI-RADS read with the woman's other data to set her follow-up is done in clinics, and the read is a valid input for it (the call of 2026-10-15 stands). This file cannot measure that task. The follow-up turns on a woman's absolute risk within her read, and on log loss, which scores that risk, no model beats the read's category rates; on ROC AUC the models gain 0.017 by ordering women inside a category, too little to move a woman across a follow-up threshold. Inside a category the file offers only nine coarse risk factors and few cancers, and neither more rows of this kind nor stronger models change that: the per-finding BI-RADS descriptors would. Not `Too Small` (about 80 cancers per test fold) and not `No Good Target` (a decision fits); merging read categories was weighed and left out as a constructed task. The question before the read stays with `bcsc_risk_estimation`; a task where models refine an expert's reading is still wanted.

**Assessment (AI, 2026-11-30):** one exam per woman (36,714 women, 239 cancers), 3 folds x 10 repeats, paired per split against the read alone (its category rates on the training side). Log loss: read alone 0.0263, regularised LightGBM 0.0261 (paired -0.0002, sd 0.0005, ahead on 17 of 30 splits), logistic regression C=1 0.0262 (ahead on 15), C=0.1 0.0276 (ahead on 1): a match. ROC AUC: read alone 0.914, LightGBM 0.931 (+0.017, sd 0.0095, ahead on 28 of 30), logistic regression 0.923 (+0.009). Inside a read: read 0 (2,847 women, 185 cancers) ROC AUC 0.53-0.58 for every model, reads 1-2 (33,679 women, 27 cancers) 0.57-0.66, reads 4-5 below 0.55; a model trained inside each read does no better (0.58, 0.63). Only 11.1% of the (cancer, no cancer) pairs share a read, so even a perfect ranking inside every read would reach 0.973, and a within-read AUC of 0.60-0.65 gives 0.929-0.934. Learning curve (40, 80, 159 training cancers): LightGBM overall 0.916, 0.925, 0.929; logistic regression 0.916, 0.920, 0.922; a larger, unregularised LightGBM falls to 0.913. Folder removed, `v2_path` cleared.

## Review

**Outcome:** added, then retired as `Trivial` (issue 3, C, Lennart and Andrej, 2026-11-30): the radiologist's read alone predicts as well as the models on log loss, so the file cannot measure how well a method refines the read. Before that, the read was dropped for the risk before it (issue 2, B, 2026-11-27) and given back for the decision after it (issue 3, B, 2026-11-29). Stationarity reasoning of 2026-11-18: the definition reaches the forced step with no time to measure; decided below (issue 1, A, 2026-11-18).

**Main points:** Nothing is left open: retired as `Trivial` (issue 3, 2026-11-30). The read is a valid input for the decision after it, but inside a read category the file holds only coarse risk factors and few cancers; `bcsc_risk_estimation` keeps the question before the read. Second round (2026-11-29, for Lennart): issue 3 (the radiologist's assessment as an input after the read).

**Issues for Andrej:**

1. **Keep `ForcedIIDFromTemporal`, or tag `AssumedStationaryRelation`?**

   * **Problem:**
     - Time: Lost: BCSC Digital Mammography Dataset, exams January 2005 to December 2008, no exam date in the file; film/digital is a stratified 20k/20k draw, not a time proxy.
     - Use: A screening programme estimates 1-year cancer risk after a read, years after 2005-08.
     - Mechanism: The radiologist's BI-RADS assessment carries most signal (ROC AUC 0.914 alone); it depends on imaging technology and reading practice, both of which changed (digital, tomosynthesis, BI-RADS 5th ed. 2013).
   * **Background:** similar datasets[^asr].

     | Similar dataset or source | What was measured | Verdict | Why similar |
     |---|---|---|---|
     | Lehman CD et al., 'National performance benchmarks for modern screening digital mammography: update from the BCSC', Radiology 2017;283:49-58 | recall, sensitivity, cancer detection 2007-2013 vs film-era benchmarks | not flat: recall and detection moved with digital mammography | same consortium and task |
     | BI-RADS Atlas 5th ed. (ACR, 2013) (literature, cited from memory: check) | redefined density categories | changed coding | breast density is a feature |

   * **For a stationary use case:**
     - four years of a large registry.
     - a fixed one-year label window.
   * **Against:**
     - imaging technology changed (film share falls, DBT after 2011)
     - BI-RADS density coding changed in 2013.
     - recall practice moves the assessment-to-cancer relation.
     - use is years after 2008.
   * **Earlier views:**
     - CC 2026-11-17 (Andrej): random 3x3 ForcedIIDFromTemporal checked by blind walk.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep `ForcedIIDFromTemporal` (implemented) | The folds stay; the Time basis line names the reasoning below | Claims only what is known | The split stands for later samples only as far as the use case is stationary |
     | B | `AssumedStationaryRelation` | The folds stay; you give the reason (eight words or more) | Documents why random folds stand for later samples | imaging technology changed (film share falls, DBT after 2011); BI-RADS density coding changed in 2013 |

   * **Recommendation:** A, the main feature is a reading that technology and BI-RADS coding changed; changed coding is a fact against. Confidence: high. **Decision:** A or B?

   [^asr]: **SPLIT-32** (Should; amended 2026-11-18, Andrej): "where it holds none, the review reasons whether the use case can be taken as stationary, from the domain's mechanism and from similar datasets ..., where the AI offers `AssumedStationaryRelation` with a recommendation for a person to decide." `AssumedStationaryRelation` keeps the forced split's folds and replaces only the tag; its line opens `AssumedStationaryRelation (<person>, <date>): <reason>`.

   **Andrej (2026-11-18, ok):** as implemented.

   **Resolved (2026-11-18, Andrej):** A, as implemented: the forced tag stays; the `Time basis:` line gives the reasoning (The main feature is a reading that technology and BI-RADS coding changed; changed coding is a fact against.)

2. **Retire the dataset, or keep one of the tasks this file can carry?**

   * **Problem:**
     - The main feature, the BI-RADS assessment (the radiologist's 0-5 category for the mammogram), is the follow-up decision itself: 0 sends a woman to more imaging, 4-5 to a biopsy, 1-2 back to routine screening.
     - The label is found through that decision: women read 0, 4 or 5 (8%) hold 87% of the cancers, so the score (ROC AUC 0.93) measures how accurate the read is.
     - The source is a teaching set ("recommended for use as a teaching tool only; they should not be used to conduct primary research") with no prediction task of its own.
   * **Background:** the BCSC's published risk model at the screening visit, before the read, reaches a c statistic (ROC AUC) of 0.62-0.63 on 2.4M exams[^barlow]; its data are the BCSC Risk Estimation Dataset, `bcsc_risk_estimation`, now being added (no teaching-only clause; citing Barlow 2006 is required).
   * **Experiments:** one exam per woman (first in file order, 246 cancers), 3x3 stratified folds, regularised logistic regression (LR) and LightGBM, ROC AUC:

     | Task | Rows | Cancers | LR | LightGBM |
     |---|---|---|---|---|
     | as implemented (all features) | 36,714 | 246 | 0.915 | 0.927 |
     | the assessment alone | 36,714 | 246 | 0.903 | 0.908 |
     | before the read: no assessment, density kept | 36,714 | 246 | 0.606 | 0.563 |
     | recalled women only (read 0), before the work-up | 2,858 | 188 | 0.569 | 0.542 |
     | negative or benign reads only (1-2): interval cancers | 33,670 | 31 | 0.650 (sd 0.068) | 0.697 (sd 0.067) |

   * **Effect on the task:** every variant without the assessment is a weak task; the interval-cancer one has about 10 cancers per test fold.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Retire, `No Good Target / Scientific Discovery` | `No (Retired)`; the risk task before the read is taken by `bcsc_risk_estimation` | No task built on the decision it would support; no use against the source's teaching-only terms; the risk task on the source made for it (2.4M exams, the published model) | Loses a v0.2 dataset; the marker is a judgment (no precedent of a label found through a feature's decision) |
     | B | Risk before the read | Drop `birads_assessment`; keep density, as the BCSC risk model does; use case: tailor screening at the visit | A real decision (who gets extra screening); keeps the slot | ROC AUC 0.56-0.61; the same question as `bcsc_risk_estimation` on a later, much smaller teaching sample |
     | C | Recalled women only | Keep rows read 0; predict which work-ups find cancer | The read's decision is fixed, so it is not a feature | Every recalled woman is worked up anyway, so no decision changes; ROC AUC 0.54-0.57; 2,858 rows |
     | D | Interval cancers | Keep rows read 1-2; predict a cancer missed by the read | A real question (supplemental screening after a negative read) | 31 cancers, about 10 per test fold: too few to rank methods |
     | E | Keep (implemented) | The read stays a feature; the use case is restated as the read's accuracy | No change | The task is the radiologist's decision and its consequence; the score is the read's accuracy, which the dataset was made to teach |

   * **Recommendation:** A, the task needs the decision as a feature, and the risk task before it is better served by `bcsc_risk_estimation`. Confidence: high for not keeping E, medium for the marker. **Decision:** A, B, C, D or E? For A, the marker?

   **Notes for the AI:** A: record `suggestion: No (Retired)`, the marker in the record tags as on other retired records, folder removed as for audiology_diagnosis, CHANGELOG entry. B: drop `birads_assessment` in `_clean`, rewrite `task_summary` and `curation_comments`, rerun `dataset check` and the task probes (TP-2, shuffled labels).

   [^barlow]: Barlow WE, White E, Ballard-Barbash R, Vacek PM, Titus-Ernstoff L, Carney PA, Tice JA, Buist DSM, Geller BM, Rosenberg R, Yankaskas BC, Kerlikowske K. Prospective breast cancer risk prediction model for women undergoing screening mammography. J Natl Cancer Inst. 2006;98(17):1204-1214. doi:10.1093/jnci/djj331.

   **Andrej (2026-11-27, discuss):** Is B really an exact copy of the same task as bcsc_risk_estimation?

   **Answer (AI, 2026-11-27):**
   * You asked whether option B (this file without the radiologist's assessment) is an exact copy of `bcsc_risk_estimation`.
   * No. It is the same question on other data: the same prediction point (the screening visit, with density read from this mammogram and its assessment left out) and the same label (in situ or invasive cancer within a year), but other exams, other years and other inputs. Option B's con, "a smaller copy", overstates it.

     | | Option B (this file) | `bcsc_risk_estimation` |
     |---|---|---|
     | Exams | 2005-2008, film and digital (20,000 each) | 1996-2002, film |
     | Women | 36,714, aged 60-89 | 1,007,660, aged 35-84 |
     | Cancers | 239 (0.65%) | 7,319 (0.73%) |
     | Inputs besides density | age in years, BMI, family history (yes/no), earlier biopsy, earlier mammogram, hormone therapy, comparison film at hand, film or digital | age band, menopause and its kind, race, Hispanic, BMI band, age at first birth, number of relatives with breast cancer, earlier procedure, last mammogram result, hormone therapy |
     | ROC AUC on its folds | logistic regression 0.606, LightGBM 0.563 | logistic regression 0.648, LightGBM 0.658 |
     | Source terms | teaching only, "not ... primary research" | citation required, no teaching clause |

   * Both are BCSC registry samples, so some women may be in both, but no exam can be: the years do not overlap, and neither file has an id to link them.
   * What the difference changes: option B is the later, digital-era sample, which speaks against the age concern that `bcsc_risk_estimation` carries (`Outdated` as a note). Against it: its signal is weak and unstable (about 80 cancers per test fold, LightGBM below logistic regression), and its source asks not to be used for research.
   * **Options:** unchanged (A retire, B risk before the read, C recalled women, D interval cancers, E keep as implemented); option B's con now reads "the same question as `bcsc_risk_estimation` on a later, much smaller teaching sample".
   * **Recommendation:** A still, now with medium confidence: B is a defensible second dataset of the risk task, worth it if a later sample matters more to you than size and the teaching-only terms. **Decision:** A or B (or C, D, E)?

   **Andrej (2026-11-27, change):** Option B: Risk before the read.

   **Resolved (2026-11-27, Andrej):** B: `birads_assessment` dropped in `_clean`; task summary, notes and decision table rewritten for the risk before the read; fit approximate.

3. **Keep the risk before the read, or give the radiologist's assessment back as an input, for the decision taken after the read?**

   * **Problem:**
     - Issue 2 dropped the BI-RADS assessment because the cancers are found through the work-up it orders, so with it the score was mostly the read's accuracy (ROC AUC 0.914 alone, 0.93 with the models).
     - The assessment is known when the next decision is taken, the follow-up after the read (a biopsy or a short-interval check after a suspicious read, extra imaging after a negative read for a woman at high risk), and the source's own exercise asks for that model.
     - The version as implemented asks the question `bcsc_risk_estimation` asks on 27 times fewer women, which is why PR #158 asks whether to retire this dataset.
   * **Reopens:** issue 2, settled by Andrej on 2026-11-27 as option B (the risk before the read), against its recommendation A (retire) and replacing Lennart's call of 2026-10-15 that the BI-RADS readings are valid inputs.
   * **Background:**
     - The source poses the task with the read: question 4 of the BCSC's example exercise for this dataset reads "Construct a model to predict occurrence of any cancer using patient characteristics and mammography assessment. Which patient characteristics provide additional information beyond mammography assessment?"[^bcscq] Issue 2 read the exercise as one on the read's accuracy; questions 1 to 3 are, question 4 asks for this prediction model.
     - Published models take the read as their input: Ayer et al. 2010 trained a neural network on 62,219 consecutive mammography findings coded in the BI-RADS lexicon, with demographic risk factors, matched to the Wisconsin cancer registry, and reached ROC AUC 0.965 against 0.939 for the radiologists' own BI-RADS categories[^ayer]. Its inputs include the lexicon's descriptors of each finding (margins, calcifications), which this file does not have.
     - The BCSC links the facilities to "cancer registries that collect data on all cancer cases occurring in the region"[^bcscq], so a woman sent back to routine screening is still followed: 31 of the 246 cancers come from women read negative or benign (issue 2's table), found within the year without a work-up the read ordered.
   * **Effect on the task:** the field check that led to issue 2[^tp11] compared the 0.93 with the risk models before the read (Barlow et al. 2006, 0.62-0.63); at the moment after the read the field's numbers are the read itself (0.903-0.914 here) and the published post-read models (0.965), so the 0.93 is not above the field for that question.
   * **Experiments:** from issue 2 (one exam per woman, 246 cancers, 3 x 3 stratified folds) and the assessment of 2026-10-15; ROC AUC:

     | Task | LR | LightGBM | Note |
     |---|---|---|---|
     | after the read: all features | 0.915 | 0.927 | regularised LightGBM and a random forest beat the read alone on 8 of 9 splits (2026-10-15) |
     | the read alone | 0.903 | 0.908 | |
     | before the read (implemented) | 0.606 | 0.563 | LightGBM below LR; untuned task probe linear 0.580 |
     | `bcsc_risk_estimation`, before the read | 0.648 | 0.658 | 1,007,660 women, 7,319 cancers |

   * **Consistency:** regensburg_pediatric_appendicitis was retired on 2026-11-06 because its label was the surgeon's decision and kept again on 2026-11-16 on Lennart's reading that the children not operated were observed, so their label is an outcome[^regensburg]; the women read 1-2 here are followed through the registry in the same way. The difference: there the decision is not an input, here the read is the strongest input, and a cancer the read missed that surfaces only after the year counts as none. For C: polish_companies_bankruptcy was retired as replaced once american_companies_bankruptcy was added (Andrej, 2026-11-26), though it also had a recording fault this file does not have.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Risk before the read (implemented) | No change: the task of `bcsc_risk_estimation` on a later, smaller sample | No input is the read | ROC AUC 0.56-0.61, LightGBM below LR; the same question as `bcsc_risk_estimation` on 27 times fewer women; the source's teaching-only terms |
     | B | After the read | The assessment back as an input; use case: once the screening mammogram is read, the chance of a cancer within a year from the read and the risk factors, to set the follow-up (the source's question 4) | The source's own question; the read is known at that moment; a question `bcsc_risk_estimation` does not ask, so both datasets keep a role; registry follow-up gives the label of women not worked up | The score is mostly the read (0.90-0.91 alone), the models add 0.01-0.02 on about 80 cancers per test fold; only the final category, not the descriptors published models use; a missed cancer found after the year counts as none; the source's teaching-only terms |
     | C | Retire | `No (Retired)` with `No Good Target / Scientific Discovery`; the risk before the read stays with `bcsc_risk_estimation` | No weak or duplicate task; no use against the teaching-only terms | Loses the one screening task after the read; the marker is a judgment with no precedent |

   * **Recommendation:** B: the read is known at the decision after it, the source asks for exactly this model, and it gives the dataset a question `bcsc_risk_estimation` does not ask; C if a margin of 0.01-0.02 over the read on 246 cancers is too thin to rank methods. Confidence: medium. **Decision:** A, B or C?

   **Notes for the AI:** B: restore `birads_assessment` as before 7f196d3d (the `ASSESSMENT` map in `_clean`, its levels, the category, the accepted `dataset_pure_feature_value` warning); the old `set_missing` made "0: Needs additional imaging" missing under the placement rule for states outside a scale, though 0 is the recall that holds 188 of the 246 cancers: keep it a level of its own unless the curator says otherwise. Keep `fit="approximate"` with a new reason (the final category only, no descriptors; the one-year label); rewrite question, use case, known, changes, the curation bullets (post-read use case, question 4, Ayer 2010, the registry follow-up) and the metric reason; rerun `dataset check` and the task probe (the read alone against the models fold by fold); a CC line that names Andrej's decision of 2026-11-27 it changes; CHANGELOG entry; and `bcsc_risk_estimation`'s notes where they call this dataset the same question. C: as issue 2's notes for A.

   [^bcscq]: BCSC, Digital Mammography Dataset, example question: https://www.bcsc-research.org/datasets/mammography_dataset/example_question (read 2026-11-29).

   [^ayer]: Ayer T, Alagoz O, Chhatwal J, Shavlik JW, Kahn CE Jr, Burnside ES. Breast cancer risk estimation with artificial neural networks revisited: discrimination and calibration. Cancer. 2010;116(14):3310-3321. doi:10.1002/cncr.25081 (abstract; the full text did not load).

   [^tp11]: **TP-11** (Must): find what the field reports "for the same question at the same prediction point"; breast_cancer_prediction is its first case row.

   [^regensburg]: CC 2026-11-06 and 2026-11-16 (Andrej) on regensburg_pediatric_appendicitis; TP-11's case row: "an explained gap need not retire".

   **Lennart (2026-11-29, change):** Option B: After the read.

   **Resolved (2026-11-29, Lennart):** B: `birads_assessment` is an input again, as before 7f196d3d (levels 1-5 ordered, 0 missing by the placement rule of 2026-10-31); the question, use case, known inputs, changes, fit reason and notes are rewritten for the decision after the read, the follow-up the category leaves open (a biopsy or a short-interval check after a probably benign or suspicious read, extra imaging after a negative read for a woman at high risk); fit approximate. It changes Andrej's decision of 2026-11-27 (issue 2, B), for Andrej to approve.

   **Andrej (2026-11-30, discuss):** Retire: the BI-RADS category already sets the follow-up for reads 0, 3, 4 and 5, so the follow-up is open only inside a category, and there the models do no better than a model trained on the category alone (read 0 ROC AUC 0.55-0.57, reads 1-2 0.62-0.66 with about 9 cancers per test fold, reads 4-5 below 0.5); the overall 0.92 is the read's ranking across categories. Subsets do not rescue it. Recommends retiring with `No Good Target / Scientific Discovery`; if kept, read 0 as its own level.

   **Answer (AI, 2026-11-30):**
   * Measured on one exam per woman (36,714 women, 239 cancers), 3 folds x 10 repeats, paired per split against the read alone (its category rates from the training side):

     | Model | Log loss | Ahead of the read (log loss) | ROC AUC | Ahead of the read (AUC) |
     |---|---|---|---|---|
     | the read alone | 0.0263 | | 0.914 | |
     | regularised LightGBM | 0.0261 | 17 of 30 | 0.931 | 28 of 30 |
     | logistic regression, C=1 | 0.0262 | 15 of 30 | 0.923 | 24 of 30 |
     | logistic regression, C=0.1 | 0.0276 | 1 of 30 | 0.923 | 25 of 30 |

   * On log loss, which scores the absolute risk the follow-up turns on, no model beats the read's category rates. The AUC gain comes from ordering women inside a category: read 0 0.53-0.58 for every model, reads 1-2 0.57-0.66; only 11.1% of the (cancer, no cancer) pairs share a read.
   * It is a limit of the inputs more than of the sample: the learning curve flattens (LightGBM 0.916, 0.925, 0.929 with 40, 80 and 159 training cancers), a larger LightGBM falls to 0.913, and the risk factors' signal tops out near 0.65 even on a million women (`bcsc_risk_estimation`).
   * The marker that fits: `Trivial`[^tp4]. On log loss the read matches the methods; on ROC AUC the methods win, by a gain too small to move a woman across a follow-up threshold. Not `Too Small` (about 80 cancers per test fold), and `No Good Target` would deny the decision after the read, which is real.

   **Lennart (2026-11-30, change):** Retire as `Trivial`: the use case is real, but this dataset cannot measure it; inside a read category there is too little to learn from. Merging categories would be a constructed task.

   **Resolved (2026-11-30, Lennart and Andrej):** C, retired: `No (Retired)` with `Trivial` instead of `No Good Target / Scientific Discovery`; folder removed and `v2_path` cleared; the TP-4 and TP-11 case rows say why.

   [^tp4]: **TP-4** (Must): a feature that matches the methods makes the dataset a candidate to drop, retired as `Trivial` on the curator's call; where the methods beat it, step 2 asks whether the gain is large enough to change the decision the use case makes.

## Reference

Other
