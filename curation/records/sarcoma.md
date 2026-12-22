---
unique_name: sarcoma
name: SARC
checked_by:
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
decision_markers:
- Selection Bias
- Class-dependent Recording
tags:
- Tiny Data
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- New (BeyondArena)
original_source: Website
year: '2018'
collection_period: 1994-2013
domain: medical & healthcare
required_split:
- Random (IID)
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://acgt.cs.tau.ac.il/multi_omic_benchmark/download.html
v2_path: datasets/_dev/tabarena-v0pt2/sarcoma/dataset.py
source_row: 783
type_adapter_id: curation-record-v1
---

## Comments

used in the TabPFN-Wide paper. from their download instructions: to map the methylation probe IDs to gene symbols, download the file from `https://webdata.illumina.com/downloads/productfiles/humanmethylation450/humanmethylation450_15017482_v1-2.csv`

**Assessment (AI, 2026-10-07):** No reason for `DF: Suspended` is recorded here or in git. TabPFN-Wide (arXiv 2510.06162v1, Sec. 5) classifies `histological_type`, so `problem_type` should be Multiclass Classification. That field is the submitted diagnosis: the TCGA sarcoma study (Cell 2017) confirmed 206 cases by expert review, excluded the others (QC failures, "3 probable melanomas", uncertain types) and reclassified 20. Added as `datasets/_dev/tabarena-v0pt2/sarcoma/` with the reviewed type from the study's GDC master patient table: 201 patients (the 5 MPNST dropped; LMS 80, DDLPS 50, UPS 44, MFS 17, SS 10) and 25,971 omic features. Open: the study treats UPS and MFS as one spectrum.

CC (2026-10-12, Lennart): Kept in TabArena v0.2 after the task-probe review (flag `few_minority`, multiclass). Synovial sarcoma has 10 rows, 3-4 per test fold. They are 5% of the test rows and 6.5% of a random forest's log loss (0.64 against 1.41 for the class shares). Too Small is for a task whose scored units are a handful; one rare class of the source's own labels that does not decide the score is part of the task.

CC (2026-10-19, Lennart): for the next pass, rebuild the methylation block from the GDC's per-sample beta values: the source kept 5,000 probes, by our notes chosen by variance over all patients and imputed with k-nearest neighbours over all patients. Kept as is until then.

**Assessment (AI, 2026-10-20):** priority 3 for the review of the added dataset: gap + (problem_type multiclass_classification), use case -, source +, shape -, no known risk. A very wide (26k features), tiny (201 patients) multiclass omics task that covers the wide-data regime; its use case is invented.

**Assessment (AI, 2026-10-20):** review panel (full): ship after changes; applied: the 61 `Methy_rs*` SNP genotype probes dropped, fit set to approximate (five confirmed types stand in for every referred sarcoma), the label note says the review required 12q15 copy-number gain for DDLPS (not shipped, so SEL-5 is not triggered), the source's all-patient preprocessing written as a kept potential leak, and a `splits_comment` added. The use case is real (molecular sarcoma typing, Koelsche et al. 2021), not invented. Open: merge MFS and UPS, and IID or site-grouped split (Review issues 3 and 4). Priority 3: gap +, use case -, source +, shape -, risk 0 (gap: multiclass; use case: fit approximate; shape: 201 patients; risk: the leak is weak and kept by the curator, and the open issues are weighing calls, not a leak or an unclear target).

CC (2026-10-21, Lennart): "let us stay with direct fit if the task (without leakage) would be a direct fit and only move to approximate fit if we had to change a lot to avoid the leak"; USE-8 amended. The fit stays approximate for the closed set of five confirmed types; the kept preprocessing over all patients is no longer a reason for it.

**Assessment (AI, 2026-10-21):** Metric declared under MET-1..13: fallback log_loss — The source (Rappoport & Shamir 2018) is a clustering benchmark without a label, and the TCGA study (Cell 2017) defines no prediction metric. The task paper the definition cites, TabPFN-Wide (Kolberg et al. 2025, arXiv 2510.06162), reports AUROC and accuracy on COAD/LGG/BRCA/GBM/OV, but SARC 'is only used for attention analysis' (Table 1 caption), so no metric is defined for this task.

CC (2026-10-22, Lennart): issue 3: merge myxofibrosarcoma and undifferentiated pleomorphic sarcoma. Issue 4: keep the IID split by patient. Record field `problem_type` takes the definition's value (multiclass).

**Assessment (AI, 2026-10-22):** four classes: leiomyosarcoma 80, undifferentiated pleomorphic sarcoma or myxofibrosarcoma 61, dedifferentiated liposarcoma 50, synovial sarcoma 10 (the TCGA study's single spectrum and the methylation classifier's one class, Koelsche et al. 2021). Random forest log loss 0.650 to 0.469, macro ROC AUC 0.958 to 0.984; the only probe flag is `few_minority` (synovial sarcoma, 3 per test fold). Holding whole sites out now raises the forest's log loss from 0.46 to 0.58 (stated in `splits_comment`). The best single feature (MDM2) reaches skill 0.24 against 0.75 for the best model. dataset check: 0 errors, 0 warnings. REVIEW.md removed (nothing left open). Not built yet.

CC (2026-10-26, Lennart): verdict ship.

**Assessment (AI, 2026-10-26):** the reason behind issue 4, from the cross-dataset item on TCGA tissue sites: the site is weakly visible from the features (one site against the rest ROC AUC 0.70-0.75, 0.69-0.73 within dedifferentiated liposarcoma), so IID by patient rests on the use case (a lab types new patients' tumours), not on a null gap; one site holds 101 of the 201 rows. In glioma_grading the features did not predict the site. Cases row in splits.md (SPLIT-29, SPLIT-31).

**Assessment (AI, 2026-10-31):** better data: the data-scouting run of 2026-10-30/31 found better data for the same task: `sarcoma_methylation_classification` (TBD -> Yes, priority 3); a related task: `cns_tumor_methylation_classification` (TBD -> Yes, priority 3). Each is screened in its own record; this record's verdict stays the curator's.

CC (2026-11-12, Andrej): reviewed under the rule for cuts of growing scientific catalogues. TCGA has closed: the GDC still lists the 261 sarcoma cases the 2017 study worked from, the plate code that marks a TCGA batch is recoverable only from the full GDC barcode (127 plates over the cohort, trimmed away in the benchmark's files), and the one date the index gives is the year of diagnosis (169 of 261 cases), which is not the date a case entered the programme; the random split over patients stands (Review issue 5, open).

CC (2026-11-12, Andrej): Review issue 5, A: the random split over patients stays. TCGA is closed, so no later wave exists; the aliquot plate is recoverable only from the GDC and stands for the source site, and the year of diagnosis (169 of 261 cases) dates the patient, not the entry into TCGA; recorded in a curation note.

CC (2026-11-18, Andrej): collection type stays `Experimental Results` (Review issue 7, A as implemented; full-information split check). Supersedes the Clinical Study mark of 2026-11-17 (issue 6):
- the type rule for undated patient data names this dataset as experimental results;
- as a clinical study the split would reopen on the GDC year of diagnosis, with no new fact for it.

CC (2026-12-12, Andrej): the declared split (random over patients, stratified 3-fold CV x 20) is checked, with the actor rewritten (Review issue 8, B): a sarcoma reference centre types its own new patients' tumours, the Koelsche classifier as context. "Option B: Random patients, actor rewritten." Institution folds (MSK = DX + IS, 103 rows) cost +0.09 (forest) / +0.15 (logistic) log loss against size-matched random folds, +0.03 / +0.06 beyond the class mix; written into `task_summary`, `splits_comment` and the split note.

CC (2026-12-12, Andrej): the source's preprocessing over all 269 samples is accepted with its measurement (Review issue 9, B): "Option B: Accept, with the measurement." No label used; a scaler fitted on training and test rows gains 0.0001 log loss over the 60 splits; the imputed share stays unknown. The rebuild promise of 2026-10-19 is dropped.

CC (2026-12-12, Andrej): marker `Class-dependent Recording` added (Review issue 10, B): "Option B: Add the marker with a note on its size." MSK holds 40 of the 50 dedifferentiated liposarcomas, shows within them at ROC AUC 0.69-0.73 and adds +0.03 (forest) to +0.06 (logistic) log loss beyond the class mix; the size is in the split note.

**Correction (AI, 2026-12-12):** the CC lines of 2026-11-12 and Review issues 5 and 6 carry facts the second round found wrong: the aliquot plates of the rows are 15 shipment batches of 3 to 8 sites each (DX on all 15), recoverable from the GDC API, so not the source site under another name, and holding plates out costs nothing (random forest log loss 0.496 against 0.511, logistic 0.342 against 0.351); the year of diagnosis covers 257 of 261 cases (199 of the 201 rows), 1994 to 2013, and 169 is the count from 2009 on; the rows hold 31 site codes, 29 institutions, not 32 sites; MSK holds 103 rows (DX and IS), not 101. The decisions stand; the curation note is corrected.

**Assessment (AI, 2026-12-12):** second-round marks applied (issues 8 B, 9 B, 10 B): text only, data and split unchanged (201 rows, 25,910 features, 60 random splits, train 134 / test 67). `task_summary` (use case, split, fit reason with the withheld tumour site), `splits_comment`, the metric reason (TabPFN-Wide v1 benchmarked SARC at AUROC 0.954 on 259 patients; the latest version only for attention) and the curation notes (leak, split, plate/year facts, SEL-5 drop test 0.296 / 0.302 / 0.306 logistic, 244 genotype-probe tests, `survival` not read) rewritten; marker `Class-dependent Recording` added.

## Review

**Outcome:** added. The TCGA sarcoma cut of the Rappoport & Shamir multi-omic benchmark: 201 patients whose
histological type expert pathologists confirmed, 25,910 expression, methylation and microRNA measurements, split at
random over patients. Shipped (Lennart, 2026-10-26); the second round (2026-12-12) kept the random split for a
sarcoma reference centre typing its own new patients, accepted the source's preprocessing over all patients with its
measurement, and added the marker `Class-dependent Recording` for the one centre that holds most dedifferentiated
liposarcomas.

**Main points:** Settled: the random split over patients stays, for a reference centre's own new patients, with the
institutions' cost stated (+0.09 to +0.15 log loss in total, +0.03 to +0.06 beyond the class mix; issue 8, B); the
TCGA batch and the year of diagnosis were checked as arrival keys (issue 5, A; two of its facts are corrected in the
notes); the collection type stays `Experimental Results` (issues 6 and 7); the preprocessing over all patients is
accepted with its measurement (issue 9, B); `Class-dependent Recording` is added (issue 10, B). Nothing is open.

**Issues for Andrej:**

5. **Keep the random split over patients, or split by when the case entered TCGA?**

   * **Problem:**
     - TCGA has stopped growing: the sarcoma cohort was closed with the study that supplies our label and the GDC
       still lists its 261 cases, so no case arrives after this cut[^5a].
     - The one date the parent source gives per case is the year of diagnosis (169 of the 261 cases, 1996 to 2013),
       which is when the patient was diagnosed, not when the case entered the programme.
     - Keep the random split over patients, split by the TCGA batch, or split by the year of diagnosis?
   * **Background:**
     - A wave here would be a TCGA batch: the tissue a source site shipped, typed on one aliquot plate. The plate
       code sits in the full TCGA barcode and is recoverable from the GDC (127 distinct plates over the 261 cases),
       but not from our rows: the benchmark trims every barcode to the sample (`TCGA.3B.A9HI.01`).
     - The family key is the tissue source site, the barcode's second field, and the curator already weighed it: one
       site holds 101 of the 201 rows and 40 of the 50 dedifferentiated liposarcomas, holding whole sites out raises
       a random forest's log loss from 0.46 to 0.58, and the IID split by patient was kept because a lab types the
       tumours of new patients (Lennart, 2026-10-22). That decision is not reopened here.
     - The use case fills in a collection that already exists: the model assigns one of four confirmed types that the
       study's review fixed, so a type the cohort does not hold cannot be predicted at all, whichever key splits it.
   * **Experiments:** the GDC's case index for TCGA-SARC, queried 2026-11-12: 261 cases, 169 with a
     `year_of_diagnosis` (64.8%, 1996 to 2013, 117 of them 2009 or later), every case with at least one aliquot
     barcode and 127 distinct plate codes over the cohort. No field in the index dates the accrual itself.
   * **Effect on the task:** a split by the year of diagnosis would hold out patients diagnosed late, which is not a
     wave of the catalogue but a property of the patients, and 35% of the cohort carries no year at all; a split by
     plate would hold out a shipment, which is the family key the source site already stands for.
   * **Consistency:** follows the screen whose only recoverable order predated the programme, where the family key
     was kept (`nci_aids_antiviral_screen`, 2026-11-11), and the company collection at the edge of the catalogue case
     (`bioresponse`); the four regulatory toxicity sets and the inventory screen kept their family key on the same
     reading.
   * **Sources:** the benchmark page, <https://acgt.cs.tau.ac.il/multi_omic_benchmark/download.html>; the TCGA
     sarcoma study, Cancer Genome Atlas Research Network, "Comprehensive and Integrated Genomic Characterization of
     Adult Soft Tissue Sarcomas", Cell 2017;171(4):950-965.e28, <https://doi.org/10.1016/j.cell.2017.10.014>; the
     GDC's project page, <https://portal.gdc.cancer.gov/projects/TCGA-SARC>.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the random split over patients (implemented) | no change; the finding goes in the notes | the cohort is closed, so there is no later wave to hold out; the lab's use case is new patients of the same referral stream | the optimism for a lab whose patients come from elsewhere stays, as the splits comment says |
     | B | Split by the TCGA batch (aliquot plate) | groups rebuilt from the GDC barcodes, the random split dropped | holds out a shipment of tissue | the plate is not in our data; a shipment is the source site under another name, and that key was already weighed and declined |
     | C | Split by the year of diagnosis | expanding windows on 169 of 261 cases | the only calendar the source gives | it dates the patient, not the entry into TCGA, and a third of the cohort has no year |

   * **Recommendation:** A: the catalogue is closed, so no key here holds out items that arrived later, and the two
     candidates either repeat the site key or date the wrong event. **Decision:** A, B or C?

   **Notes for the AI:** on A, a `curation_comments` bullet next to the split bullet recording that TCGA is closed,
   that the plate code is recoverable only from the GDC, and the dating numbers above; no data, split or score
   changes, and no rebuild. On B, the plate codes have to be fetched per aliquot from the GDC and joined on the
   patient barcode before any grouping is declared.

   [^5a]: **SPLIT-37** (Should): a dataset drawn from an expanding science catalogue, a cut of a database or testing
     programme that keeps growing, can be split by the item, by its family or by when it entered the catalogue, and
     where the actor predicts for items the catalogue does not hold yet the entry date holds out what a family key
     leaves in. A catalogue that is not growing, a recoverable date that is not the date items entered, and labels
     that are not final each put a dataset outside the case, and there the family key is the one that stands for the
     use case.

   **Resolved (2026-11-12, Andrej):** A: the random split over patients stays. A `curation_comments` bullet after the
   split bullet records that TCGA is closed, that the plate code is recoverable only from the GDC, and the dating
   numbers (year of diagnosis for 169 of 261 cases, 1996 to 2013); record CC line. Data, split and score unchanged;
   `dataset check` re-run.

6. **Collection type: `Clinical Study` instead of `Experimental Results` for TCGA's profiled sarcoma specimens?**

   * **Problem:**
     - the rule[^split-34]'s tie rule names this case: patient data without dates is experimental results when it has no time dimension ('a tumour's type measured on banked specimens'), and the record carries `Samples: No Time Dimension`.
     - TCGA is closed and its one date, the year of diagnosis (169 of 261 cases), dates the patient, not the case's entry, so no arrival order exists under either type.
     - Re-walked as a clinical study for later patients at the same lab, the folds stay random over patients and only the tag becomes `ForcedIIDFromTemporal`; the other-site branch gives site folds, measured (random forest log loss 0.46 to 0.58) and declined on 2026-10-22.
   * **The doubt:** A multi-site patient cohort (TCGA, 32 tissue source sites) is closer to a clinical study than to designed runs.
   * **What changes:** Nothing.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep `Experimental Results` with `Samples: No Time Dimension`: stratified random 3-fold CV × 20 repeats (seed 4267) over the 201 patients, test 67, train 134, `Timeless` (implemented) | No change. | Matches the rule[^split-34] rule 5 word for word; `Timeless` says what holds: a primary tumour's type does not change once assigned. | TCGA's patients did arrive over years from 32 tissue source sites, which the type does not show; site optimism (one site holds 101 of 201 rows) is left to the split note. |
     | B | Tag `Clinical Study` with `Samples: Over Time`: the same random 3-fold CV × 20 over the 201 patients, tagged `ForcedIIDFromTemporal` (later patients, order lost, one row per patient) | The record's type tag and `Samples:` fact change; `data_tags` `Timeless` → `ForcedIIDFromTemporal` and the `Time basis:` line rewritten; folds unchanged, container rebuilt for the tag. | Names the patients' arrival over time and the untested later period. | Breaks the rule[^split-34] rule 5, which puts banked tumour specimens without a time dimension under experimental results; the folds do not change, so nothing measured changes. |

   * **Recommendation:** A, because the rule[^split-34] rule 5 gives this exact case ('a tumour's type measured on banked specimens') to experimental results, and the folds are the same under both.. **Decision:** A or B?

   **Notes for the AI:** blind walk of 2026-11-17 (split tree at cd3877cb). On B: change the record's type tag to `Clinical Study`, re-walk the tree from it and check whether the leaf changes; update the type rules' examples.

   [^split-34]: **SPLIT-34** (Should): Every record of a definition names how its source collected the rows with one **data collection type**, set at screening from the source and true whatever task is built on it.

   **Andrej (2026-11-17, change):** Option B: Tag Clinical Study. Then rewalk

   **Answer (AI, 2026-11-17):** The type rules give this very case as their example of experimental results: change the
   type against them?

   * **Problem:**
     - The type rules sort undated patient data by how it arrived: experimental results when the data has no time
       dimension, "a tumour's type measured on banked specimens", which is the rules' own wording for this dataset[^sa1].
     - TCGA's specimens were banked by 32 tissue source sites and profiled later; nothing dates a patient's arrival.
     - The walk again as a clinical study depends on where the model is used: at another site, the 32 sites are
       enough to hold out (whole sites, `UnseenGroup`); at the same lab for later patients, the order is lost
       (random folds, `ForcedIIDFromTemporal`). As experimental results it is random folds, `Timeless`, as shipped.
   * **Background:** the definition measured holding out sites: log loss 0.46 rises to 0.58, and kept random folds for
     a lab typing new patients.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | `Clinical Study`, the model used at another site | type tag changes; folds hold out whole tissue source sites (32), `UnseenGroup` | tests the transfer to a new site, which costs 0.12 log loss | breaks the rule's own case; needs a written exception |
     | b | `Clinical Study`, the model used at the same lab | type tag changes; random folds, `ForcedIIDFromTemporal` | the reading you marked | breaks the rule's own case; the folds do not change |
     | c | Keep `Experimental Results` (implemented) | no change | the rule and its case agree | the specimens stay read as designed measurements |

   * **Recommendation:** c, unless the use case is another site; then the question is the split (a), not the type.
     **Decision:** a, b or c?

   [^sa1]: **SPLIT-34** (Should), rule 5: patient data without dates is a clinical study when the patients arrived
     over time, and experimental results when the data has no time dimension (a tumour's type measured on banked
     specimens).

   **Resolved (2026-11-18, Andrej):** superseded by issue 7, where `Experimental Results` is kept as implemented (A); the type tag and the folds do not change.

7. **Keep the type `Experimental Results`, as the type rules name sarcoma?**

   * **Problem:**
     - You marked `Clinical Study` (2026-11-17); the type rule for undated patient data names sarcoma itself as experimental results (tumour types measured on banked specimens)[^s34r5].
     - lung_adenocarcinoma_metastasis, the rule's other example, keeps `Experimental Results` by your ok of the same day.
     - As a clinical study it would be walked as later patients at one lab, with the GDC's year of diagnosis (169 of 261 cases) as an arrival date: a new split question, not only a tag.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | `Experimental Results` (implemented) | No change | What the type rule says | |
     | B | `Clinical Study` | The type rule and its cases are amended; the split is re-walked on the years of diagnosis | Your mark | The two TCGA sets differ for no stated reason; the split reopens |

   * **Recommendation:** A, because the type rule names this dataset and the split would reopen for no new fact. **Decision:** A or B?

   [^s34r5]: **SPLIT-34** rule 5 (Should): "Patient data without dates is a clinical study when the patients arrived over time (`Samples: Over Time`), and experimental results when the data has no time dimension (`Samples: No Time Dimension`: a tumour's type measured on banked specimens)." Its cases: "sarcoma, lung_adenocarcinoma_metastasis (experimental results)".

   **Andrej (2026-11-18, ok):** As implemented (A).

   **Resolved (2026-11-18, Andrej):** A, as implemented: `Experimental Results` with `Samples: No Time Dimension`, as the type rule's own example (a tumour's type measured on banked specimens); random folds over patients, `Timeless`. Nothing changes.

8. **Keep the random split over patients, or hold out institutions, now that the site's cost is split into class mix and recognition?**

   * **Problem:**
     - The use case cites the DNA-methylation sarcoma classifier of Koelsche and colleagues (2021), a reference service for tumours from centres it was not built from, and the split text says the scores are optimistic "for a lab whose patients come from elsewhere", which in the split tree reads as another site and leads to holding institutions out[^tree8].
     - The four tumour-type datasets decided after this one hold out sites or centres, `sarcoma_methylation_classification` with the same use case among them, while this one keeps random patients.
     - The fact that could set it apart is now measured: holding institutions out costs +0.09 (random forest) to +0.15 (logistic) log loss in total, of which +0.03 (forest) to +0.06 (logistic, about a fifth of its random-split log loss) remain beyond the shift in class mix, and +0.03 to +0.08 on the two folds where the control separates site from class: that is what a random split rewards for recognising the site[^split29_8].
   * **Reopens:** first round, issue 4, settled by Lennart on 2026-10-22 as the random split by patient; Andrej's marks on issue 5 (2026-11-12, A) and issue 7 (2026-11-18, A) kept the random split on other grounds (a closed catalogue, the collection type) and did not weigh sites again.
   * **Background:**
     - Memorial Sloan Kettering (MSK, site codes DX and IS) gives 103 of the 201 rows and 40 of the 50 dedifferentiated liposarcomas (DDLPS); the 31 site codes in the rows are 29 institutions (MJ and JV are both Baylor).
     - Two controls answer two questions: random test folds of the same size measure what a lab with another referral mix loses; random folds with the same size and the same class counts measure what is left once the class mix is reproduced, that is, whether a model recognises the site.
     - The rule text that keeps random patients here (the catalogue step that discloses a site a lab's new patients share with its earlier ones, and the cases row of the rule against random splits over a shared entity) was written from this record's own decision of 2026-10-22[^step6_8].
   * **Effect on the task:** under random patients the test tumours come from the same institutions as training, half from MSK, which fits a reference centre typing its own referrals; for a classifier used at another centre the scores read better by the total cost, most of which is MSK's DDLPS leaving training when MSK is held out.
   * **Experiments:** log loss, lower is better; a logistic regression (C 0.01, standardised log2(x+1) features, the task gamer's best model) and a random forest (500 trees); institution folds are MSK as one fold and the other 28 institutions in two stratified group folds; 10 seeds, three random control draws per fold (mediator).

     | Measurement | Recorded | Second round | Source |
     |---|---|---|---|
     | Random forest, random patients to sites held out | 0.46 to 0.58 (site-grouped folds, 3 seeds) | 0.474 (size-matched random) to 0.562 (institutions) | splits comment; mediator |
     | Logistic, random patients to institutions held out | not measured | 0.307 (size-matched random) to 0.456 | mediator |
     | Cost beyond the class mix (institutions minus class-matched random), forest / logistic | not measured | +0.029 / +0.061 | mediator |
     | Within a class, nearest neighbour shares the site (share of rows) | not measured | 0.318 against 0.306 by chance (p = 0.35) | devil's advocate |
     | MSK against the rest within DDLPS, ROC AUC | 0.69 to 0.73 (0.65 for shuffled labels, 95th percentile) | not re-run | first round |
     | Site looked up and added to the best model | not measured | gain 0.0008 (noise about 0.002) | task gamer |
     | MSK rows | 101 (code DX) | 103 (DX and IS) | claim auditor, devil's advocate |

     How the institutions' cost splits (mediator; the MSK fold's class-matched control must take 40 of the 50 DDLPS, 32 of them MSK's own, so only the two other folds separate site from class cleanly):

     | Log loss | Logistic | Random forest |
     |---|---|---|
     | Random patients, size-matched | 0.307 | 0.474 |
     | Random patients, class-matched | 0.394 | 0.533 |
     | Institutions held out | 0.456 | 0.562 |
     | Total cost (institutions minus size-matched) | +0.148 | +0.089 |
     | of it the class mix (class-matched minus size-matched) | +0.087 | +0.060 |
     | of it the site beyond the class mix | +0.061 (SD 0.12, 30 pairs) | +0.029 (SD 0.03) |
     | MSK fold: institutions / class-matched / size-matched | 0.488 / 0.463 / 0.301 | 0.729 / 0.710 / 0.505 |
     | Two other folds: institutions minus class-matched | +0.079 (SD 0.14) | +0.034 (SD 0.04) |

   * **Consistency:** the four tumour-type siblings, all decided after this one, hold out sites or centres (precedent checker). Within a class the site separates at a median ROC AUC of 0.90 and 0.92 in the two methylation sets and of 0.73 in `tcga_pancancer_tumor_type`, the same as here (0.69 to 0.73); the cost beyond the class mix was measured only here. The site's signal is a fact for the weighing, not the key, which follows who the actor is[^split4_8].

     | Dataset | Split | Site within a class (ROC AUC) | Random to site held out |
     |---|---|---|---|
     | sarcoma | random patients (Lennart, 2026-10-22) | 0.69 to 0.73 (DDLPS) | forest 0.46 to 0.58 |
     | `tcga_pancancer_tumor_type` | sites held out (Andrej, 2026-12-03) | median 0.73 | LightGBM 0.143 to 0.299 |
     | `sarcoma_methylation_classification` | referring centres held out (2026-12-04) | median 0.92 | 0.12 to 0.63 |
     | `cns_tumor_methylation_classification` | sources held out (2026-12-07) | median 0.90 | 0.37 to 0.81 |
     | `treehouse_pediatric_tumor_type` | partner hospitals held out (2026-12-03) | measured through the gap | LightGBM 0.62 to 0.88, linear none |

   * **Panel:** the split auditor walks the tree from the use case to holding institutions out and finds the departure unrecorded; the precedent checker finds no fact that sets the keep apart from the siblings; the advocate holds that a reference centre's new patients keep its referral mix and that the site is barely recognised, and offers to rewrite the actor; the critic answers that the rule text cited for the keep is this record's own call and that MSK holds 80% of the DDLPS, which are 39% of its rows against 10% elsewhere; the devil's advocate showed that most of the recorded cost is training size and class mix, against the split auditor's reading that it sits in the MSK fold beyond size; the mediator reconciled the two controls and calls it a weighing.
   * **Reflection:** evidence missing: the first round read a gap between site-grouped and random folds with no control, when one site is half the rows and holds 80% of a class, and a rule's cases row written from this record alone now reads back as a precedent for it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Random patients, text as now | nothing changes | no rebuild | the use case names a cross-centre classifier the split does not test; the cost in the text comes from one fold design with no control |
     | B | Random patients, actor rewritten (implemented) | the use case becomes a sarcoma reference centre typing its own new patients' tumours (Koelsche as context); the split notes give both controls with their fold design; the rule's cases row takes the new numbers | the text and the split agree; the measured fact that sets it apart from the siblings is written down | stays unlike `sarcoma_methylation_classification` on a similar actor |
     | C | Institutions held out | MSK as one fold and two stratified group folds over the 28 other institutions (IS merged into DX, JV into MJ); every test fold holds all four classes; the catalogue step and the cases row rewritten | one stance across the tumour-type sets; tests the cross-centre actor | MSK's fold trains on 10 DDLPS; the score is dominated by one 103-row fold |

     Effort: C needs a new split, a rebuild, `dataset check` and the probes; B changes text only.

   * **Recommendation:** B: the rules' current text (written from this record's own decision) and the measured reward for recognising the site (+0.03 forest, +0.06 logistic) support random patients for a centre's own referrals; C if you read the actor as cross-centre, as for `sarcoma_methylation_classification`. **Decision:** A, B or C?

   **Notes for the AI:** on B, rewrite `task_summary.use_case` (a sarcoma reference centre types its own new patients' tumours from their profiles; the Koelsche classifier as context) and `task_summary.split`; rewrite `splits_comment` and the split bullet of `curation_comments` with the institution fold design, MSK = DX + IS = 103 rows, and both controls (total +0.09 forest / +0.15 logistic, of which +0.03 / +0.06 beyond the class mix); update the SPLIT-29/31 cases row in `splits.md` with these numbers. On C, set `split_leaf = "L-PLACE.groups"` (`UnseenGroup`), groups by institution from the barcode's second field with IS→DX and JV→MJ, MSK one fold plus `StratifiedGroupKFold(2)` over the others, repeated over seeds; check every test fold holds all four classes and every training side at least 5 synovial sarcomas; rebuild, re-run `dataset check` and the probes; change the record's `required_split`; rewrite catalogue step 6's case and the SPLIT-29/31 cases row. On A, only the text fixes.

   [^tree8]: **SPLIT-36** (split tree, experimental results): at the step that asks where the model meets new items, "another site" leads to the Place step, and a dataset with several sites that are enough to hold out reaches `L-PLACE.groups`.
   [^split29_8]: **SPLIT-29** (Must): an IID split is wrong when many rows share an entity that new data would not have and the entity carries the label, because a random split then rewards recognising the entity. **SPLIT-30** (Must): a hidden-group hit is a question, re-split only when the context says new data would not share the entity.
   [^step6_8]: Catalogue step 6 in `splits.md`: "A structure the use case does not hold out is disclosed with its measurement, not grouped on: ... the tissue source site a laboratory's new patients share with its earlier ones" (cases: nci_aids_antiviral_screen, sarcoma). Cases row **SPLIT-29, SPLIT-31**: sarcoma, "IID by patient kept over a split by tissue source site ... a lab types the tumours of new patients" (2026-10-22, Lennart).
   [^split4_8]: **SPLIT-4** (Must): the split follows what the task does in reality, not the size of the gap; if new rows keep having the value, the column is a feature and the split stays.

   **Andrej (2026-12-12, change):** Option B: Random patients, actor rewritten.

   **Resolved (2026-12-12, Andrej):** B: the random split over patients stays, for a sarcoma reference centre typing its own new patients' tumours (the Koelsche classifier as context). `task_summary.use_case` and `task_summary.split`, `splits_comment` and the split note of `curation_comments` rewritten with the institution folds (MSK = DX + IS, 103 rows, one fold; the other 28 institutions in two stratified group folds; 10 seeds) and both controls: total +0.09 (forest) / +0.15 (logistic) log loss against size-matched random folds, of which +0.03 / +0.06 beyond the class mix; record CC line. The SPLIT-29/31 cases row goes to the knowledge files with these numbers. Data and split unchanged; `dataset check` re-run.

9. **Accept the source's preprocessing over all patients with its measurement, or rebuild the omics from the GDC?**

   * **Problem:**
     - The benchmark's filter of patients and features with over 20% missing values, its k-nearest-neighbour imputation and its choice of the 5,000 most variable methylation probes ran over all 269 samples, test rows included, and the definition keeps them "until the rebuild from the GDC's per-sample values", which has not happened since 2026-10-19.
     - These steps use no label; the source's own steps were not re-run, and a step of the same kind tried on the shipped data, a scaler fitted on training and test rows, moves the log loss by 0.0001; how many values were imputed stays unknown.
     - Accept the keep with this measurement and drop the promise, keep the promise, or rebuild?
   * **Reopens:** the keep of 2026-10-19 (Lennart, a comment line), written as a `Potential leak, kept on purpose:` bullet in the first round (its mediator's change 3); no issue put it to a curator[^leak30_9].
   * **Background:**
     - A test tumour's imputed cells were filled from its nearest neighbours among all patients, and the methylation probes were picked by their spread over all patients; neither step sees the type.
     - mRNA and miRNA are normalised per sample (RSEM, reads per million), so the leak touches only the missing-value filter, the imputation and the methylation probe choice.
     - A rebuild would fetch the GDC's per-sample values for the three omics and pick probes inside each training side or not at all: a new feature set to review again.
   * **Effect on the task:** if the imputation or the probe choice borrowed from test rows, a test tumour would look a little more like its neighbours than a new lab's tumour would; the measurements below find no trace of that, but they do not test the imputation itself.
   * **Experiments:** log loss over the 60 shipped splits, lower is better, logistic regression C 0.01 (task gamer); number format of the raw files (claim and column auditors).

     | Measurement | Recorded | Second round | Source |
     |---|---|---|---|
     | Scaler fitted on train and test against train only | not measured | 0.2958 against 0.2959 (gain 0.0001) | task gamer |
     | PCA fitted on train and test, then the regression | not measured | 0.746 against 0.496 for PCA on train only (worse) | task gamer |
     | Imputed values visible in the number format (mRNA, miRNA) | share unknown | 0 values beyond the block's precision, so the share stays unknown | claim auditor, column auditor |
     | Samples the methylation probes were chosen over | 269 | 269 (261 primary, 4 normal, 3 recurrent, 1 metastatic) | claim auditor |

   * **Consistency:** the rule keeps a weak transductive leak with a note and rebuilds when the source has unprocessed values; it lists this dataset's methylation among the rebuilds "(next pass)", next to coad, which was retired for a rebuilt task, while `lung_cancer_epithelial_genexp` (RMA over all arrays) and `bioresponse` are kept with a note[^leak30_9].
   * **Panel:** the advocate reads the keep as measured harmless; the critic answers that the scaler is not the imputation or the variance filter, so the bullet stays untested and needs a curator's decision; the task gamer found no gain from any step fitted on test rows; the mediator recommends accepting with the measurement.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep until the rebuild | the bullet as now | no change | a promise open since 2026-10-19 with no plan; the rule lists the dataset as to be rebuilt |
     | B | Accept, with the measurement (implemented) | the bullet gives the steps, that they use no label, the scaler gain of 0.0001 and the unknown imputed share, and drops "until the rebuild"; the rule's case moves to the kept ones | says what was measured; follows the other kept cases | the imputation and the probe choice themselves stay untested |
     | C | Rebuild from the GDC | the three omics from per-sample GDC files, probes chosen inside training or none, genotype probes left out at the source | removes the leak | a new feature set and a new review; no longer the benchmark's cut |

     Effort: C needs the GDC's per-sample files for the three omics, a new `_load_raw`, a rebuild, the probes and a review.

   * **Recommendation:** B: the steps are label-free and the same kind of step fitted on test rows gains nothing measurable (0.0001), though the imputation and the probe choice themselves stay untested; C only if a clean feature set is worth a new review. **Decision:** A, B or C?

   **Notes for the AI:** on B, rewrite the `Potential leak, kept on purpose:` bullet in `curation_comments` (the three steps over all 269 samples, no label used, scaler on train and test gains 0.0001 over 60 splits, no format footprint of imputed values so their share is unknown, accepted by the curator with the date) and drop "until the rebuild ... drop the genotype probes too"; drop the 2026-10-19 promise from `fit_reason` if it names it; in the LEAK-30 cases of `leak_checks.md` move sarcoma from "rebuilt ... (next pass)" to "kept with a note". On C, a new `_load_raw` from GDC open-tier files per aliquot (mRNA RSEM, miRNA, 450k betas) joined on the patient barcode, probe selection inside `_make_splits` or none, then rebuild, `dataset check`, all probes and a review panel.

   [^leak30_9]: **LEAK-30** (Must when strong, Should when weak): features the source transformed with statistics over all rows, test rows included (a variance filter among them), carry the test rows into every value; rebuild from unprocessed values when the source has them, otherwise keep with a `Potential leak, kept on purpose:` note; only a strong suspected leak makes it `No` (Lennart, 2026-10-19). Its cases: rebuilt, coad_colon_adenocarcinoma and "sarcoma's methylation (next pass)"; kept with a note, bioresponse, lung_cancer_epithelial_genexp (RMA) and others. Every such bullet goes to the curator as an issue.

   **Andrej (2026-12-12, change):** Option B: Accept, with the measurement.

   **Resolved (2026-12-12, Andrej):** B: the `Potential leak, kept on purpose:` note now gives the three steps over all 269 samples, that none uses the label, the scaler fitted on training and test rows (gain 0.0001 over the 60 splits) and the unknown share of imputed values (no footprint in the number format), accepted by the curator; the rebuild promise is dropped (`fit_reason` did not name it). The LEAK-30 cases move sarcoma to the kept ones (knowledge files). Data unchanged; `dataset check` re-run.

10. **Add the marker `Class-dependent Recording`, as the four tumour-type siblings carry it?**

   * **Problem:**
     - The site carries the class mix (MSK holds 40 of the 50 DDLPS; DDLPS are 40 of MSK's 103 rows against 10 of the other 98) and shows within a class (MSK against the rest within DDLPS: ROC AUC 0.69 to 0.73, against 0.65 for the 95th percentile of shuffled labels).
     - The four tumour-type siblings carry `Class-dependent Recording` for a grouping that carries the class and shows in the profile; this record carries only `Selection Bias`.
     - Here holding institutions out costs +0.03 (random forest) to +0.06 (logistic regression) log loss beyond the class mix, and a within-class nearest neighbour shares the site no more often than chance (p = 0.35), so the question is whether the marker applies at this size, with a note giving it[^cdr10].
   * **Background:** the marker names a class, or a grouping that carries the target, recorded differently enough that the recording can give the target away; the page and the register read it, and the definition's notes say how large it is. It changes no rows, columns or split.
   * **Experiments:** see issue 8; the numbers that bear on the marker:

     | Measurement | Value | Source |
     |---|---|---|
     | MSK against the rest within DDLPS, ROC AUC | 0.69 to 0.73 (0.65 for shuffled labels) | first round |
     | Nearest neighbour within a class shares the site | 0.318 against 0.306 by chance (p = 0.35) | devil's advocate |
     | Cost of institutions beyond the class mix, forest / logistic | +0.029 / +0.061 | mediator |
     | Site looked up and added to the best model | gain 0.0008 | task gamer |

   * **Consistency:** `tcga_pancancer_tumor_type`, `cns_tumor_methylation_classification`, `sarcoma_methylation_classification` and `treehouse_pediatric_tumor_type` carry the marker, with a grouping that separates within a class at a median ROC AUC of 0.73 (`tcga_pancancer_tumor_type`, the same as here) to 0.92; no threshold below which the marker is left off is written for any of them.
   * **Panel:** the precedent checker finds the keep-off departs from the siblings without a reason; the advocate finds keeping it off defensible on the 1-NN test and adding it cheap and consistent; the mediator recommends adding it with the size.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No marker | nothing changes | the site is barely recognised beyond the class mix | departs from the four siblings with no written threshold |
     | B | Add the marker with a note on its size (implemented) | the marker in the record; one sentence in the split notes with the measured size | consistent with the siblings; the size is stated | the marker also covers a site the features recognise by only +0.03 to +0.06 beyond the class mix |
     | C | Add it only if issue 8 goes C | the marker follows the split decision | ties the marker to the site being held out | the marker names the recording, not the split |

   * **Recommendation:** B: the marker names a grouping that carries the target and shows in the features, which holds here at the measured size (+0.03 to +0.06 log loss beyond the class mix), and the note gives it. **Decision:** A, B or C?

   **Notes for the AI:** on B (or on C with issue 8 C), add `Class-dependent Recording` to the record's `decision_markers` through the store API, and one sentence in the split bullet of `curation_comments`: MSK holds 40 of the 50 DDLPS, shows within DDLPS at ROC AUC 0.69 to 0.73, and adds +0.03 (forest) to +0.06 (logistic) log loss beyond the class mix when institutions are held out; the record carries the marker for it.

   [^cdr10]: The marker table in `selection.md`: `Class-dependent Recording`, "a class, or a grouping that carries the target, was measured, formatted or filled differently, so the recording can give the target away", rules **LEAK-13** (Must, class-specific recording harmonised) to **LEAK-15**, **LEAK-39** (Must, a separate recording route for one class), **LEAK-40**.

   **Andrej (2026-12-12, change):** Option B: Add the marker with a note on its size.

   **Resolved (2026-12-12, Andrej):** B: `Class-dependent Recording` added to `decision_markers`; the split note of `curation_comments` says MSK holds 40 of the 50 dedifferentiated liposarcomas, shows within them at ROC AUC 0.69 to 0.73, and adds +0.03 (forest) to +0.06 (logistic) log loss beyond the class mix when institutions are held out. No rows, columns or split change.

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: no decision falls on the data. The critic's case that dedifferentiated liposarcoma and synovial sarcoma are a rule on shipped columns is refuted: without the 12q15 genes, TLE1 and every feature that alone separates either class at ROC AUC 0.90 or more, the logistic regression scores 0.306 against 0.296 with all features; the SEL-5 note gains this test and TLE1 (no decision needed). Issue 5 (A) and issues 6 and 7 stand; two of issue 5's facts are wrong (the plates mix 3 to 8 sites and cost nothing held out; 257 of 261 cases have a year of diagnosis) and go to the text fixes. To the curator: the split, reopened on the use case now that the site's cost is split into class mix and recognition (issue 8), the preprocessing over all patients (issue 9), the marker (issue 10). Blind review: exclude as prepared (circular classes; answered by the drop test). Task gamer: no exploit beats the noise. First round: ship after changes (mediator). Claim audit: refuted the fit `direct`, "made from the tissue" for
the DDLPS label, "as in TabPFN-Wide ... histological type", the earlier MFS/UPS AUC of 0.73 and two record statements
(`problem_type`, "use case is invented"); the rest held (counts, checksums, the 20 relabels, MDM2 AUC 1.000). Blind
review: include with changes; main concern the undocumented label source (now documented). Agreed and applied: drop
the 61 `Methy_rs*` genotype probes, fit approximate, the label, leak and split notes, the MFS/UPS and leiomyosarcoma
reasons, the TabPFN-Wide citation. Settled by the mediator: the site is weakly visible within a type (the split
audit's site result was void and re-run). The precedent check's four consistency questions are answered: LEAK-30 wording (a, applied), DDLPS against coad's copy-number drop (a, the SEL-5 reason is written in the notes), MFS/UPS (issue 3), the site against glioma_grading (issue 4). To the curator: MFS/UPS (the mediator's issue 1, here issue 3) and the
split (the mediator's issue 2, here issue 4); the fit labels of other kept LEAK-30 datasets (the mediator's issue 3)
go to the working copy's REVIEW.md.

<details><summary>Second round 2026-12-12: Mediator</summary>

Read every report, both briefs and rebuttals, the earlier decisions, the first review, the record's review, `dataset.py` and the rules. Experiments on the participant kit (201 x 25,910): mRNA and miRNA log2(x+1), standardised; logistic regression C 0.01 (the task gamer's best), untuned LightGBM, random forest of 500 trees; rows mapped to their site code (labels checked 201/201).

**Recommendation**

**Ship after changes** (text changes now; one weighing call on the split). No decision falls on the data. The critic's
Must point (SEL-5 on DDLPS and synovial sarcoma) is refuted by the test both sides asked for: without the 12q15 amplicon
genes, TLE1 and every feature that alone separates DDLPS or SS at AUC >= 0.90, the logistic regression scores 0.306
against 0.296 with all features.

**Facts settled by experiment**

**1. SEL-5: drop the defining genes, score the rest (60 shipped splits, log loss)**

Dropped: A = the 134 mRNA genes at chr12:56-72 Mb (GRCh38, NCBI Gene; CDK4, HMGA2, MDM2, FRS2, CPM, YEATS4 and
neighbours) + `mRNA_TLE1`; B = A + every feature with one-vs-rest AUC >= 0.90 for DDLPS (18) or SS (3,114), chosen on
all rows (3,238 dropped; chosen with the label, so B errs towards harder, never easier).

| Model | All 25,910 | A: 12q13-15 + TLE1 out | B: A + every AUC >= 0.90 feature out | Prior |
|---|---|---|---|---|
| Logistic C=0.01 | **0.296** | 0.302 | 0.306 | 1.225 |
| LightGBM (untuned) | 0.337 | 0.457 | 0.589 | |

Per class (mean -log p of the true class; logistic / LightGBM):

| Class (rows) | All | A | B |
|---|---|---|---|
| DDLPS (50) | 0.215 / 0.044 | 0.224 / 0.361 | 0.227 / 0.423 |
| LMS (80) | 0.329 / 0.499 | 0.330 / 0.515 | 0.329 / 0.539 |
| SS (10) | 0.064 / 0.478 | 0.065 / 0.872 | 0.160 / 2.304 |
| UPS/MFS (61) | 0.356 / 0.335 | 0.366 / 0.379 | 0.362 / 0.514 |

Recall after B, logistic: DDLPS 0.90 (0.91 with all), SS 0.95 (1.00). One-vs-rest AUC after B: DDLPS 0.992, SS 1.000.

* The best model never needed the defining genes: the linear model reads DDLPS and SS from the whole profile (3,114
  single features separate SS at AUC >= 0.90; the best single feature left after B still reaches 0.90 for each). The
  trees lean on MDM2 and TLE1 as single splits and lose 0.12-0.25 without them, which is a property of trees, not of
  the label.
* The defining measurements (the 12q15 copy number, the SS18-SSX fusion status) are not shipped; MDM2 and TLE1 are
  downstream expression, measured by a lab at typing. So SEL-5's "rule from shipped columns" is not met, and the test
  shows the rest carries the task (SEL-5 first branch would keep it anyway). Not `Trivial` (TP-4): the 2-gene tree
  reaches accuracy 0.81, the models 0.90-0.93.
* Result: the SEL-5 keep stands; the reframe to LMS vs UPS/MFS and the retirement in favour of
  `sarcoma_methylation_classification` (critic 1 b/c, 7) lose their condition.

**2. Site cost: institution folds against both controls (10 seeds)**

Institution folds as the split auditor built them: MSK (DX+IS, 103 rows) one fold, the other 28 institutions (MJ+JV
merged) in two `StratifiedGroupKFold` folds; per site fold, 3 random test sets of the same size stratified on the
type (size-matched, the split auditor's control) and 3 with the same size and class counts (class-matched, the devil's
advocate's control).

| Log loss | Logistic C=0.01 | Random forest |
|---|---|---|
| Shipped random patients (15 splits) | 0.308 | 0.468 |
| Size-matched random | 0.307 | 0.474 |
| Class-matched random | 0.394 | 0.533 |
| Institution folds | 0.456 | 0.562 |
| **Site cost vs size-matched** (total) | +0.148 (+48%) | +0.089 (+19%) |
| of which class mix (class-matched minus size-matched) | +0.087 | +0.060 |
| of which the site beyond the class mix (site minus class-matched) | **+0.061** (sd 0.12, 30 pairs) | **+0.029** (sd 0.03) |
| MSK fold: site / class-matched / size-matched | 0.488 / 0.463 / 0.301 | 0.729 / 0.710 / 0.505 |
| Other folds: site minus class-matched | +0.079 (sd 0.14, 20) | +0.034 (sd 0.04, 20) |

* Both earlier measurements reproduce; they differ only in the control. The split auditor's +0.20 (MSK, logistic) is
  the total against a stratified draw; the devil's advocate's ~0 for MSK is against a class-matched draw.
* Caveat on the MSK fold: a class-matched draw must take 40 of the 50 DDLPS, 32 of which are MSK's own, so for that
  fold the control cannot separate site from class. The two other folds are the clean test: the site adds +0.03 (RF)
  to +0.08 (logistic) beyond the class mix.
* **Which control answers the rule:** SPLIT-29's question is whether a random split "rewards recognising the entity".
  That is the class-matched control: what stays after the test fold's class mix is reproduced at random. Answer: a
  little (+0.03 to +0.08), consistent with the within-class 1-NN test (0.318 vs 0.306, p = 0.35) and the task gamer's
  site lookup (+0.0008). The size-matched control answers a different question, the one of the use case (SPLIT-4,
  tree step [EXP.meets]): what a lab with another referral mix loses (+0.09 to +0.15, mostly because MSK holds 40 of
  the 50 DDLPS, so holding it out trains on 10). Both belong in the `splits_comment`; neither chooses the key
  (SPLIT-4, SPLIT-30).

**For `tcga_pancancer_tumor_type` issue 11 (relay)**

Issue 11's "+26% here for a random forest (0.46 -> 0.58)" is a total against random patients on another fold design.
Measured like for like on institution folds: +19% RF / +48% logistic in total, but of that only +0.03 RF / +0.06
logistic (+6% / +20%) is the site beyond the class mix; the rest is MSK's DDLPS share leaving training. In `tcga` each
code holds one type, so there the code is the label; in `sarcoma` the site shifts the class mix and is little
recognised within a class. The two costs are of about the same total size but not the same mechanism, so `sarcoma`'s
number is no evidence that its sites leak the way `tcga`'s codes would under random patients. Issue 11's option C
(reopen `sarcoma`'s split) is in effect taken up here (issue 1 below), on the use-case ground.

**Agreed facts**

* Number format 0.933 is the exact-zero pattern of expression (0.504 with zeros masked); no imputed-value footprint; no
  copies (closest pair r = 0.70); no task-gamer exploit beats the ±0.002 noise.
* Plates: 15 plates of 3-8 sites each, DX on all 15, recoverable from the GDC API; plate-held-out costs nothing (RF
  0.496 vs 0.511, logistic 0.342 vs 0.351).
* Year of diagnosis: 257 of 261 cases, 199 of the 201 rows, 1994-2013; 169 is the count from 2009 on.
* 31 TSS codes = 29 institutions; MSK = DX+IS = 103 rows, 40 of 50 DDLPS.
* TabPFN-Wide v1 reported SARC (259 patients, label unstated, AUROC 0.954); the latest version uses SARC only for
  attention.
* The 20 central-review relabels; all 8 into or out of DDLPS follow the 12q15 copy number, which is not shipped.

**Past decisions**

| Decision | Verdict | One line |
|---|---|---|
| Issue 5 A: random patients, no entry-date / plate / year split (Andrej 11-12) | **stands** | Closed catalogue (SPLIT-37) holds; plate split tested, no cost; the year dates the patient and issue 7's type (`Experimental Results`, `Timeless`: the type does not change once assigned) excludes a year key independently of the count. Two reasons were false (plate = site; 169 dated): text fixes. |
| Issues 6/7: `Experimental Results` (Andrej 11-17/18) | **stands** | SPLIT-34 rule 5 names this dataset; under `Clinical Study` the folds would not change. |
| First-round 4: random patients over site groups (Lennart 10-22) | **reopen** | Issue 1 below. |
| First-round 3: MFS+UPS merged | **stands** | Not contested; within-pair AUC 0.60-0.66, source calls them one spectrum. |
| Fit approximate (USE-8) | **stands** | Not contested; the case row names it. |
| Few-minority keep (SS 10 rows) | **stands** | 3-4 per fold; logistic SS log loss 0.064, recall 1.00. |
| All-patient preprocessing kept "until the rebuild" (Lennart 10-19) | **reopen** | Issue 2 below (a `Potential leak, kept on purpose` bullet never put to a curator with a measurement). |
| `mRNA_MDM2` kept (SEL-5 note) | **stands** | Tested today: the rest scores 0.302-0.306 against 0.296. |
| Metric fallback log loss | **stands** | v1's SARC benchmark is another task (259 patients, unstated label, 5+ types); text fix only. |
| Coexistence with `sarcoma_methylation_classification` | **stands** | The critic's retire option depended on SEL-5 collapsing; it did not. Different source, platform, classes. |

**The mediator's issues, ranked (in the review: 1 is issue 8, 2 is issue 9, 3 is issue 10)**

**1. Random patients or institutions held out, now that the site cost is split into class mix and recognition?**

* **Problem:** the use case cites the Koelsche classifier, a cross-centre reference service, and the `split` text says
  the scores are optimistic "for a lab whose patients come from elsewhere"; at [EXP.meets] that reads "another site",
  which leads to `L-PLACE.groups`. Four later siblings (`sarcoma_methylation_classification` with the same use case,
  `tcga_pancancer_tumor_type`, `cns_*`, `treehouse_*`) hold sites or centres out. The keep here was Lennart's (10-22);
  Andrej's 11-12/11-18 marks did not re-weigh sites.
* **Advocate's best:** catalogue step 6 and the SPLIT-29/31 cases row keep IID here; SPLIT-29's condition (the entity
  carries the label through recognition) is barely met: +0.03 RF / +0.06 logistic beyond the class mix, 1-NN p = 0.35;
  a reference centre's new patients keep its referral mix (SPLIT-4).
* **Critic's best:** the step-6 and cases-row text is this record's own call written into the rules (circular); MSK
  holds 80% of DDLPS against 10% elsewhere; the siblings decided later on the same kind of evidence went the other way.
* **What sets it apart, measured:** the siblings' sites show within a class strongly (median within-class site AUC
  0.73-0.92; random -> site 0.12 -> 0.63 in `sarcoma_methylation_classification`); here the site is little recognised
  beyond the class mix. That is a fact for the weighing, not the key (SPLIT-4): the key follows who the actor is.
* **Numbers:** recorded RF 0.46 -> 0.58 (one fold design); second round on institution folds RF 0.474 -> 0.562,
  logistic 0.307 -> 0.456 against size-matched; +0.029 / +0.061 beyond class-matched.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | A | Random patients, text as now (implemented) | nothing | no change | the use case names a cross-centre classifier the split does not test; the cost text quotes one fold design |
  | B | Random patients, actor rewritten | use case: "a sarcoma reference centre types its own new patients' tumours" (Koelsche as context); `splits_comment` gives both controls (total +0.09 RF / +0.15 logistic, of which +0.03 / +0.06 beyond the class mix); the SPLIT-29/31 cases row updated with these numbers | text and split agree; the measured fact that sets it apart from the siblings is written down | stays unlike `sarcoma_methylation_classification` on a similar actor |
  | C | Institutions held out (`L-PLACE.groups`, `UnseenGroup`) | MSK one fold + two stratified group folds over the 28 others, IS->DX and JV->MJ; every test fold holds all 4 classes; rebuild, probes; cases row and step 6 rewritten | one stance across the tumour-type sets; tests the cross-centre actor | MSK's fold trains on 10 DDLPS; scores 0.46-0.56 RF dominated by one 103-row fold |

* **Recommendation:** B: the rules' current text and the measured small recognition reward support random patients for
  a centre's own referrals; C if you read the actor as cross-centre, as for `sarcoma_methylation_classification`.
* **Reflection:** evidence missing: the first round read a grouped-vs-random gap without a control, when one site is
  half the rows and holds 80% of a class; and a rule case row was written from this one record, so it reads back as
  precedent.

**2. Accept the source's all-patient preprocessing with its measurement, or rebuild from the GDC?**

* **Problem:** kNN imputation, the >20%-missing filter and the 5,000-probe variance filter ran over all 269 samples;
  kept 10-19 "until the rebuild", which never happened. Label-free, transductive steps.
* **Measured:** refitting the scaler on train+test gains 0.0001; PCA on all rows makes it worse (0.746 vs 0.496);
  imputed values leave no format footprint (0 off-grid cells), so their share stays unknown.
* **Options:** A keep with the promise (implemented); B accept: rewrite the bullet with the measurements and drop
  "until the rebuild"; C rebuild the three omics from GDC per-sample values (new feature set, re-review).
* **Recommendation:** B. Rule: LEAK-30 (preprocessing over all rows), the potential-leak bullet convention.

**3. Add `Class-dependent Recording`, as the four siblings carry for a site that carries the class?**

* **Problem:** the site carries the class mix (MSK 40/50 DDLPS) and shows weakly within a class (AUC 0.69-0.73 against a
  0.65 null); the siblings carry the marker. Here the recognition beyond the class mix is +0.03 / +0.06.
* **Options:** A no marker (implemented); B add it with one note giving the measured size; C add only if issue 1 goes C.
* **Recommendation:** B: the marker names a grouping that carries the target and is visible in the features, which
  holds here, only weakly; the note carries the size. Rule: LEAK-13/LEAK-39, marker table in `selection.md`.

**Changes now, no decision needed**

* SEL-5 note: add TLE1 and SS, today's drop test (logistic 0.296 / 0.302 / 0.306; LightGBM 0.337 / 0.457 / 0.589), and
  the USE-1 distinction: a label set by a separate central review (20 reclassified), with `tcga_lung_histology` as
  the contrast (USE-1, SEL-5).

**Text fixes**

* Issue 5 text and the 11-12 curation bullet: plates are 15 shipment batches of 3-8 sites, recoverable from the GDC
  API, plate-held-out costs nothing (0.496 vs 0.511); year of diagnosis on 257/261 cases (199/201 rows), 1994-2013,
  169 from 2009; "1996" -> 1994.
* "32 sites" -> 31 codes, 29 institutions; "101 of 201" -> 103 (DX+IS).
* "305 tests" -> 244 (four classes).
* Metric reason and use case: TabPFN-Wide v1 benchmarked SARC (AUROC 0.954, 259 patients, unstated label); the latest
  version uses it only for attention; the fallback stays because v1's task is not this reviewed four-type label (MET-1).
* `splits_comment`: name the fold design behind any site number (under issue 1 A or B).
* `fit_reason`: the tumour site, known before profiling, is withheld (domain practitioner).

**Task gamer's exploits**

| Exploit | Gain | Rule | Note in the definition | New / known |
|---|---|---|---|---|
| Row position | none | LEAK (row order) | - | none |
| Decimal formats | none (worse than prior) | LEAK-13 | number-format probe note | known, benign |
| Scaler on train+test | 0.0001 | LEAK-30 | Potential leak bullet | known; size matches "weak" (issue 2) |
| PCA on train+test, self-training | worse | LEAK-30 | same | known |
| Nearest training label | worse | - | - | none |
| TSS lookup | 0.0008 | SPLIT-29 | `splits_comment` | known; consistent with +0.03 / +0.06 above |

**Today's rule changes**

10ebf130: the later-specimen rule does not apply (primary tumours only); the place-set wording matters only under
issue 1 C (all 4 classes reach every test fold, so no class is held by one place alone); the stratify warning no longer
fires on the target (check already clean). 7875bc77 (route on unscored rows): not applicable, every row is scored.

**Consistency with precedent**

The keep of random patients departs from the four siblings; the fact that sets it apart (recognition beyond the class
mix +0.03 / +0.06 against strong within-class site signal there) is now measured and goes to the curator in issue 1.
The SEL-5 keep is consistent with the Rappoport & Shamir cuts retired on cluster labels (`brca_breast_cancer`,
`glioblastoma`): here the label is an expert review, and the rest of the profile carries it.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

Data: the participant kit (201 x 25,910), rows mapped to patients through two miRNA columns (201/201, labels equal). Models: random forest (500 trees) and L2 logistic regression (C 0.01, standardised, log1p on mRNA/miRNA), log loss.

**Verdict: ship stands.** Nothing found that changes rows, target, split or metric. Two text claims are wrong, and the
site cost that `tcga_pancancer_tumor_type` issue 11 borrows from this record is mostly a training-size effect.

**Part 1: overlooked problems**

**1. The aliquot plate is not "the source site under another name" (issue 5's reason for option B is false)**

* **Evidence:** GDC files API (TCGA-SARC, primary-tumour aliquots of the three data types), joined on patient: all 201
  rows have a plate; 15 plates (methylation/miRNA; 16 for RNA, one with a single row), each holding **3 to 8 tissue
  source sites**; the MSK code DX spreads over all 15 plates. Plate codes rise with shipment order
  (A21R ... A418): a real entry-into-TCGA order, recoverable with one API call.
* **Class mix shifts over plates** (chi-squared p = 7e-6 on plates with >= 5 rows): no synovial sarcoma in the first
  109 rows (plates A21R-A33F), UPS/MFS concentrated in late plates, DDLPS in early ones.
* **Is the batch a shortcut under the random split?** 1-NN within the same class shares the plate 0.149 vs 0.096 by
  chance (permutation p = 0.01: weakly visible); a plate-grouped split (3 folds x 3 seeds) against a random split of
  the same test size and class mix: RF 0.496 vs 0.511, logistic 0.342 vs 0.351. **No batch cost.**
* **Effect:** none on the scores; the curation bullet ("a shipment is the tissue source site under another name",
  "recoverable only from the GDC") states a false fact. Issue 5's A still stands on its other ground (TCGA-SARC is
  closed: SPLIT-37 puts a non-growing catalogue outside the entry-date case).
* **Options:** (a) rewrite the bullet: plates are shipment batches mixing 3-8 sites, recoverable from the GDC API,
  plate-held-out costs nothing measurable (numbers above), class mix drifts with plate; (b) also ship the plate as a
  group basis note; (c) no change. **Recommend (a).**
* **Reflection:** evidence missing: the plate-equals-site equivalence was asserted, never joined; the issue's own AI
  note said "fetch per aliquot before any grouping", and option A was chosen without it.

**2. The site cost (0.46 -> 0.58) is mostly smaller training sets, not unseen sites**

* **Test:** site folds = MSK (DX+IS, the GDC table maps both to Memorial Sloan Kettering) and two halves of
  the other institutions (Baylor's MJ+JV merged), 3 seeds; control = random test sets with the same size and class
  counts as each site fold (3 draws each).

  | Split | RF | Logistic |
  |---|---|---|
  | shipped random (9 splits) | 0.458 | 0.303 |
  | site folds (recorded 0.58 RF) | 0.551 | 0.497 |
  | matched random (same sizes, class mix) | 0.515 | 0.360 |
  | MSK fold: site / matched | 0.705 / 0.709 | 0.488 / 0.477 |
  | other two folds: site / matched | 0.474 / 0.417 | 0.502 / 0.302 |

* **Effect:** holding out MSK costs nothing beyond losing half the rows and 40 of 50 DDLPS; the small-site folds cost
  +0.06 (RF) to +0.20 (logistic), on 9 folds with std 0.13-0.18. The `splits_comment` ("holding out whole sites
  raises ... 0.46 to 0.58 ... optimistic for a lab whose patients come from elsewhere") overstates the site part, and
  `tcga_pancancer_tumor_type` issue 11 compares its site cost with a number that is mostly training size.
* **Options:** (a) restate the splits comment with the matched control (site cost beyond size: RF +0.04, logistic
  +0.14, none for MSK); (b) leave it. Recommend (a), and tell the tcga issue 11 that the "+26% here" is not a like
  comparison. The random split is not shaken by this: it gets stronger.
* **Reflection:** evidence misread: a grouped-vs-random gap was read as a site effect without a size-matched control
  when one site is half the data.

**Looked at and found sound**

* **Number format 0.933 (leak probe):** benign. On a 10,000-column sample with the probe's LightGBM scorer: format
  0.925, zero-indicator alone 0.935, order-of-magnitude bin alone 0.985; methylation format 0.500 (all values 8+
  decimals); mRNA/miRNA decimals track magnitude (r = -0.74; values written to fixed significant digits) and zeros.
  It is expression level, not a recording difference.
* **"One hospital gives half the rows":** true. GDC code table: DX = Memorial Sloan Kettering (Sarcoma); IS (2 rows)
  is MSK too, so 103 rows; 31 codes = 29 institutions (MJ, JV both Baylor). The AI answer's "32 sites" is wrong (31).
  The tcga cross note ("TSS code is not a hospital") does not bite here.
* **Site visible from features:** within class, 1-NN shares the site 0.318 vs 0.306 by chance (p = 0.35), so no
  site-to-label shortcut beyond the class mix.

**Part 2: decisions**

| Decision | Who, when | Case against | Test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| Issue 5 A: random over patients, not entry/plate | Andrej 11-12 | plate is a recoverable entry order, not the site | GDC join; plate-grouped vs matched | "plate = site" vs 3-8 sites per plate; cost 0.496 vs 0.511 | stands (ground: closed catalogue); one reason false (problem 1) | SPLIT-37 |
| Issues 6/7: `Experimental Results` | Andrej 11-17/18 | a clinical cohort from 29 hospitals | read SPLIT-34, tree | rule names this dataset; Clinical Study changes the tag only | stands | SPLIT-34 |
| First-round 4: IID over site-grouped | Lennart 10-22 | Koelsche-style typing is used at any hospital; tcga holds sites out | size-matched control | site cost 0.46->0.58 vs mostly size (RF +0.04, logistic +0.14 beyond size; MSK 0) | stands; its number weakened (problem 2) | SPLIT-1, SPLIT-36 EXP.meets, SPLIT-28 |
| First-round 3: merge MFS+UPS | Lennart 10-22 | distinct reviewed labels | not re-run | 0.650->0.469 recorded | stands (not retested; source quote checked in record) | USE-5 |
| Fit approximate | Lennart 10-21 | - | - | - | stands | USE-8 |
| Few-minority keep (SS 10) | Lennart 10-12 | 3-4 per fold | not re-run; SS absent from first 109 plate-ordered rows (only matters for a temporal split) | - | stands | TP-5 |
| All-patient kNN imputation / variance filter kept | Lennart 10-19 | test rows shaped the features | not tested (imputed share unknown; rebuild still not done) | - | open question, not a finding | LEAK (preprocessing) |
| Metric fallback log loss | 10-21 | - | TabPFN-Wide uses SARC only for attention | - | stands | MET |
| Coexistence with `sarcoma_methylation_classification` | 10-31 | redundant task | not tested (different source, classes) | - | question for the curator | value |

No decision falls.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Position: ship as defined, after text fixes.** No decision falls on the data. Two reasons given for issue 5 are false
and are conceded; the split itself survives on its other ground and on the rules' own case rows.

**Opening brief (strongest first)**

**1. The random split over patients is what the rules prescribe for this dataset by name**

* **Claim:** a lab's new patients share the source site with its earlier ones; the site is disclosed, not grouped on.
* **Evidence:** `splits.md` catalogue step 6 names sarcoma as its case ("the tissue source site a laboratory's new
  patients share with its earlier ones"); the SPLIT-29/31 Cases row keeps IID "because a lab types the tumours of new
  patients" and states the optimism in `splits_comment`, as the definition does. SPLIT-31: IID over related entities
  can match the framing and makes the task "a candidate for a grouped variant, not a fix".
* **Does the site carry the label (SPLIT-29's condition)?** Not beyond the class mix. Within class, 1-NN shares the
  site 0.318 vs 0.306 by chance, p = 0.35 (devil's advocate); the task gamer's site lookup adds 0.0008 log loss, inside
  the ±0.002 noise; site alone scores 1.139 vs prior 1.225. A random split does not reward recognising the site.
* **Gap:** the devil's advocate's size-matched control puts the MSK fold at 0.705 site vs 0.709 matched (RF), i.e.
  the recorded 0.46 -> 0.58 is mostly training size. The split auditor's matched control disagrees (MSK 0.707 vs
  0.497). This is a factual conflict for the mediator (the two matched draws differ in design), but under SPLIT-4 and
  SPLIT-30 the gap does not choose the key either way.
* **Concession / mildest remedy:** the use case cites Koelsche's cross-centre classifier, which pulls [EXP.meets] toward
  "another site". Rewrite the actor to "a sarcoma reference centre types its own new patients" (the Koelsche reference as
  context, not the actor) rather than re-split. If the curator reads the actor as cross-centre, `L-PLACE.groups` by
  institution (DX+IS and MJ+JV merged) is feasible; that is a weighing call, not a fallen decision.
* **Rules:** SPLIT-4 (Must), SPLIT-29 (Must, condition not met), SPLIT-31 (Should), catalogue step 6.

**2. Issue 5 (no entry-date or plate split) stands on SPLIT-37; two of its reasons are conceded**

* **Stands:** TCGA-SARC is closed (261 cases, none added after 2017), so no later wave exists for an entry-date key
  (SPLIT-37). The plate order exists but costs nothing: plate-grouped 0.496 vs matched random 0.511 RF, 0.342 vs 0.351
  logistic (devil's advocate).
* **Conceded (false facts):** plates are not "the source site under another name" (15 plates, 3-8 sites each; DX spans
  all 15) and are recoverable from the GDC API; the year of diagnosis covers 257 of 261 cases (199 of 201 rows),
  1994-2013, and 169 is the count from 2009 on, not the count dated (claim auditor). Remedy: correct the curation note
  and issue 5's text. The year dates the patient's diagnosis, not a wave of a lab's later patients, and `Timeless`
  holds for a type that does not change; if the curator wants it tested, a year split is one run, not a reason
  to reopen now.
* **Rules:** SPLIT-37 (Should), SPLIT-4.

**3. Issues 6/7: `Experimental Results` is the type rule's own example**

* SPLIT-34 rule 5 names sarcoma (with lung_adenocarcinoma_metastasis) as experimental results against
  indian_liver_patient_dataset. Under `Clinical Study` the folds would stay random and only the tag changes. Devil's
  advocate: stands. Only text: the AI answer's "32 sites" is 31 codes, 29 institutions.
* **Rules:** SPLIT-34 (Should).

**4. No leak in the features; the task gamer found no exploit**

* Number format 0.933 is the exact-zero pattern of expression (0.961 alone; 0.504 once zeros are masked); methylation
  format 0.500 (column auditor; devil's advocate agrees). No imputed-value footprint (0 off-grid cells). No copies
  (closest pair r = 0.70). Every attack within noise; scaler/PCA on all rows gains nothing, so the kept LEAK-30
  preprocessing note is measured harmless.
* **Rules:** LEAK-13 (Must, not triggered), LEAK-30 (kept on purpose, measured), USE-12.

**5. The label is a separate expert work-up, not a cross-check; the task is not trivial**

* USE-1 (amended): a label found by a separate work-up is ground truth. TCGA's central pathology review reclassified 20
  of the submitted types; all 8 relabels into or out of DDLPS follow the 12q15 copy number, which is not shipped (SEL-5
  note; claim auditor). The blind reviewer's "MDM2/TLE1 alone separate DDLPS/SS" is the biology the work-up confirms,
  not the label rule copied into a column.
* Difficulty lives in the largest classes: LMS vs UPS/MFS is 141 of 201 rows; best single feature skill 0.24 vs 0.75
  for the best model (task probe); log loss 0.296 best vs 1.225 prior.
* **Concession:** write the USE-1 distinction into `use_case`/notes with tcga_lung_histology as the contrast (domain
  practitioner's option A).
* **Rules:** USE-1 (Must), SEL-5 (Must, handled), USE-2.

**6. First-round decisions stand unchallenged on the data**

* MFS/UPS merge: within-pair AUC 0.60-0.66, 0 of 51 MFS predicted; TCGA 2017 "a single spectrum of disease";
  Koelsche 2021 one class (USE-5; first-round mediator: a framing call, decided).
* Synovial sarcoma 10 rows kept: TP-8 case row (5% of test rows, 6.5% of RF log loss).
* Fit approximate: USE-8 case row names sarcoma.
* Metric fallback log loss: domain practitioner agrees (calibrated probability with a call threshold; MET-6/MET-8).

**7. Text fixes conceded (no decision changes)**

* `splits_comment`: restate the site cost with its fold design and a size-matched control (whichever the mediator
  confirms); MSK is DX+IS = 103 rows.
* Issue 5 / curation note: plate and year facts as in point 2.
* Metric reason and use case: TabPFN-Wide v1 benchmarked SARC (AUROC 0.954); the latest version uses it for attention
  only. Name both versions (MET-1).
* "32 sites" -> 31 codes, 29 institutions; "305 tests" -> 244; a clause that the release's `survival` file is follow-up,
  not read.

**Open for the curator, not defended as settled**

* `Class-dependent Recording` marker for site ~ class (precedent checker): the siblings carry it where the site shows
  within class strongly (median 0.73-0.92); here within-class 1-NN shows nothing (p = 0.35) and the record's 0.69-0.73
  barely clears its null (0.65). Keeping it off is defensible; adding it is cheap and consistent. No data change either
  way.
* Coexistence with `sarcoma_methylation_classification`: different source, platform and classes; not tested as
  redundant.

**Rebuttal to the critic (one round)**

Read the critic's brief and the blind reviewer's tree runs; no new model fitted.

**Critic 1 (MDM2 and TLE1 separate DDLPS and SS; a depth-3 tree matches LightGBM): concede the test, dispute the remedy**

* **Concede:** SEL-5's procedure (drop the rule's inputs, measure the rest) was never run for the 12q15 genes or for
  the SS program, and the SEL-5 note names neither TLE1 nor SS. The test is owed. It is one run: drop the 12q15
  amplicon genes (MDM2, CDK4, and the genes beside them) and the top SS markers, then score log loss on the shipped
  splits.
* **Dispute what it shows:**
  * The labels are thresholds on measurements we do not ship: the 12q15 copy number (`AMP_12q15_MDM2`) and the SS18-SSX
    fusion status. Expression is downstream biology of those lesions, not the rule's input. A lab's expression or
    methylation test reads the same biology; that is the use case (USE-1: a separate central review, 20 cases
    reclassified), not a copy of the label.
  * The tree's 0.93 needs miR-143, a smooth-muscle marker, as a third split. On MDM2 and TLE1 alone it reaches 0.811.
    The remaining errors are LMS vs UPS/MFS (9 + 2 of the 14 misclassified), which is 141 of 201 rows.
  * The tree was scored on accuracy from one seed, with its three genes chosen on all 201 rows. It is not a log-loss
    result on the shipped splits.
* **Mildest remedy:** run the SEL-5 test and write the USE-1 distinction into `use_case`. Reframing to LMS vs UPS/MFS,
  or retiring, are options only if the rest collapses once the rule's genes are dropped.

**Critic 2 (the split should hold sites out): dispute, with one concession**

* **Dispute:** catalogue step 6 and the SPLIT-29/31 case row name this dataset and keep IID. The critic concedes there
  is no site shortcut (p = 0.35), so what remains of SPLIT-29 is the class mix: MSKCC treats more DDLPS. A lab's new
  patients keep its own referral mix, so a feature new rows keep is not an entity to hold out (SPLIT-4: "if new rows
  keep having the value ... the split stays").
* **Concede:** the use case's Koelsche framing points across centres. The curator should choose between a recorded
  departure with the use case rewritten, and a split grouped by institution.

**Critic 3 (which control measures the site cost): dispute the reading**

* The class-mix shift is the label distribution moving between folds. That is prior shift, not a site effect on the
  features. The devil's advocate's class-matched control is the like-for-like comparison.
* **Concede:** the `splits_comment` states the fold design and both controls.

**Critic 4 (issue 5 rests on false facts): concede the facts, dispute the reopening**

* **Concede:** the plate and year facts were wrong; correct them in the notes and in issue 5's text.
* **Dispute:** reopening. The year of diagnosis dates the patient, not a wave of TCGA entries, and the catalogue is
  closed (SPLIT-37). The one recoverable entry order, the plate, costs nothing (0.496 vs 0.511).
* **Accept:** if the curator wants a split by year tested, list it as an option within the issue, not a fallen decision.

**Critic 5 (the all-patient preprocessing): concede**

* It goes to the curator as an acceptance with the measurement: refitting the scaler on all rows gains 0.0001, and
  imputed values leave no footprint in the format.

**Critic 6 (text fixes): concede all**

**Critic 7 (redundant with `sarcoma_methylation_classification`): dispute**

* The two differ in source (TCGA vs a reference series), in inputs (three omics with expert-reviewed labels vs one
  methylation array) and in classes. They are not the same task.
* Whether to keep both is a value question for the curator, and it depends on the result of critic 1's SEL-5 test.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Position: ship only after changes.** Two Must-level questions are open: whether two of the four classes are a rule
on shipped columns (SEL-5, USE-1), and whether the split matches the use case (SPLIT-36 tree, SPLIT-29). The rest are
text fixes.

**1. Two classes are defined by a measurement of the same tumour, and a proxy of it ships (SEL-5 Must, USE-1 Must)**

* **Evidence (blind reviewer, 3-fold CV, one seed):** `mRNA_MDM2` alone separates dedifferentiated
  liposarcoma (DDLPS), ROC AUC 1.000. `mRNA_TLE1` alone separates synovial sarcoma (SS), ROC AUC 1.000. A depth-3
  tree on MDM2, TLE1 and miR-143 reaches accuracy 0.93, the same as LightGBM on all 25,910 columns (0.93). The three
  genes were chosen on all 201 rows, so this number is slightly optimistic. It is accuracy, not log loss.
* **How the label gets there:** the expert review required the 12q15 gain for DDLPS. The claim audit found
  `AMP_12q15_MDM2` at 3.657 for 49 DDLPS and 2.948 for one more, and at most 1.349 for every other type. All 10 SS
  carry the SS18-SSX fusion status in the master table (domain practitioner). So each of these labels is a threshold
  on a TCGA measurement of the same specimen. MDM2 expression follows the amplicon, and TLE1 follows the fusion
  program. The first review counted 117 single genes with AUC >= 0.99 for SS.
* **What the earlier decision tested:** the SEL-5 note kept MDM2 on two grounds: "the defining measurement is not
  shipped", and the best *single* feature has skill 0.24 against 0.75 for the best model. It never tested a rule of
  two or three features, and it never names TLE1 or SS. SEL-5 asks us to drop the rule's inputs first and test what
  the rest predicts. This was not done for the 12q15 genes (MDM2, CDK4 at AUC 0.95, ...) or for the SS program.
* **USE-1 tension (domain practitioner, gap 1):** the label is settled on the specimen by a defining test, which is
  the pattern under which `glioma_grading` and `lung_cancer` were retired as cross-checks. The distinguishing fact (a
  central expert review that reclassified 20 cases) is real but not written down in USE-1 terms.
* **Remedy, mildest first:** (a) run SEL-5: drop the 12q15 amplicon genes and the SS markers, measure what the rest
  predicts, and write the USE-1 distinction into `use_case`; (b) if the rest is near-perfect only for LMS vs UPS/MFS,
  give the curator the option to reframe the task as LMS vs UPS/MFS (141 rows, binary), as the blind reviewer suggests;
  (c) retire in favour of `sarcoma_methylation_classification` (same use case, the classifier's own data, hard classes
  included).

**2. The use case reaches `L-PLACE`, not `L-EXP.random`, and every sibling holds sites out (SPLIT-36 tree, SPLIT-29 Must, SPLIT-1)**

* **Use case and text:** the use case cites the Koelsche classifier, a reference service for tumours from centres it
  was not built from. Our own `split` text says the scores are "optimistic for a lab whose patients come from
  elsewhere". At [EXP.meets] this meets "another site" and leads to the Place step (split auditor).
* **Siblings:** `sarcoma_methylation_classification` (the same use case and the same classifier) and
  `tcga_pancancer_tumor_type` (the same TCGA barcodes) were both decided after this one, as were `cns_*` and
  `treehouse_*`. All four hold out sites or centres on the same kind of evidence (precedent checker). The keep here is
  Lennart's from 10-22. Andrej's 11-12 and 11-18 marks kept the random split on other grounds and never re-weighed
  sites.
* **SPLIT-29:** MSKCC (DX+IS) holds 103 of 201 rows and 40 of 50 DDLPS, so the entity carries the label. A grouped
  split is feasible: MSKCC as one fold plus two stratified group folds over the other 28 institutions, with every
  class in every test fold (split auditor).
* **Not my ground:** the size of the gap (SPLIT-4), and a site shortcut. The DA's within-class 1-NN test gives p = 0.35,
  so I concede no shortcut.
* **Remedy:** a split grouped by institution (merge IS->DX and JV->MJ). The alternative is to keep IID as a recorded
  departure ("the lab is MSKCC-like") and rewrite the use case without the cross-centre classifier. Either way, update
  the SPLIT-29/31 cases row and catalogue step 6.

**3. The site cost: the two measurements conflict over the MSKCC fold, and both leave a cost beyond size (SPLIT-1, evidence)**

| Measurement | Control | Site cost beyond the control |
|---|---|---|
| Split auditor | random folds of the same size | RF +0.08, logistic +0.20; MSKCC fold 0.707 vs 0.497 |
| Devil's advocate | random folds of the same size *and the same class counts* | RF +0.04, logistic +0.14; MSKCC 0.705 vs 0.709 (none) |

* The two disagree because of the control. The DA's control keeps 40 DDLPS in the test fold, so it trains on 10
  DDLPS. That removes the class-mix shift the site causes, which is SPLIT-29's mechanism, not noise.
* On the non-MSKCC folds both measure a linear-model cost of +0.14 to +0.20. Neither measures zero.
* The recorded "0.46 -> 0.58" is a third fold design, and the claim audit gets +0.17 with yet another one.
* **Remedy:** the mediator settles the control (my reading: the class-mix shift counts). Then the `splits_comment`
  states the fold design and both controls.

**4. Issue 5 (A) was decided on two false facts (EV; SPLIT-37)**

* **Year of diagnosis:** the decision said "169 of 261 have a year". The real count is 257 of 261, and 199 of the 201
  rows (claim audit, GDC and the clinical file). 169 is the count from 2009 on.
* **Plate:** the decision said the plate is "the source site under another name". Each plate mixes 3 to 8 sites, the
  plates are recoverable from the GDC API in shipment order, and the class mix drifts over plates (p = 7e-6) (DA).
* **What still stands:** the closed-catalogue ground (SPLIT-37) holds, and a split by plate costs nothing (0.496 vs
  0.511).
* **What is open:** the issue was never asked with the true facts: does a split by year of diagnosis (199 of 201 rows
  dated) change it? `Timeless` rests on "no date" (claim audit) and is weakened.
* **Remedy:** reopen issue 5 with the corrected facts, and correct the notes.

**5. The all-patient preprocessing leak has been deferred since 10-19 (LEAK, Potential-leak bullet)**

* **What it is:** kNN imputation and the >20% missing filter ran over all patients, and the 5,000 methylation probes
  were picked by variance over all 269 samples. The rebuild from per-sample GDC values was promised "for the next
  pass" and is still not done.
* **What it costs, measured:** the task gamer finds that refitting the scaler on train+test rows gains 0.0001, so the
  label-free probe selection looks harmless.
* **What is still unknown:** the share of imputed values (claim audit: no format footprint).
* **Remedy:** a curator issue, as every `Potential leak, kept on purpose` bullet gets: accept with the measurement, or
  rebuild.

**6. Text fixes (MET-1; no data change)**

* The metric reason quotes the latest TabPFN-Wide ("SARC only for attention"), while the task and the "Sec. 5, Table
  A1" citation belong to v1, which reported SARC AUROC 0.954. Name both versions.
* There are 31 TSS codes in our rows, which are 29 institutions; the record says 32.
* "1996" should be 1994. "305 tests" was the five-class count; with four classes it is 244.
* MSKCC holds 103 rows (DX+IS), not 101.

**7. Redundancy with `sarcoma_methylation_classification` (value)**

* The domain practitioner says the other dataset is the better data for this use case: the classifier's own reference
  set, one platform as in practice, with the hard classes.
* This one adds two omics a lab rarely has, and it keeps only the four classes with defining tests.
* **Remedy:** a curator question that depends on point 1. If SEL-5 strips DDLPS and SS, retiring this one in favour
  of the other is a fair option.

**Concessions**

These I do not contest:

* The number format is benign: it is the exact-zero pattern, and with zeros hidden it scores 0.504 (column auditor).
* There are no copies, and no task-gamer exploit beats the noise.
* The UPS/MFS merge, the `Experimental Results` type, the log-loss fallback and the few-minority keep (SS 10 rows).

**Rebuttal to the advocate**

| Advocate point | Answer | Why |
|---|---|---|
| 1. Random split prescribed by name | **Dispute, partly concede** | Catalogue step 6 and the SPLIT-29/31 cases row are this record's own 10-22 call (Lennart) written into the rules, so citing them back is circular, not a precedent. The four siblings, decided later on the same kind of evidence, went the other way. SPLIT-29's condition is that "the entity carries the label", and MSKCC holds 40 of 50 DDLPS (80%, against 10% elsewhere). A within-class shortcut is not required (I conceded p = 0.35). I concede that the advocate's remedy (rewrite the actor as "a reference centre types its own new patients") is a valid option. That makes this a **reopen** (a weighing call), not a fallen decision. |
| 2. Issue 5 stands on SPLIT-37 | **Concede SPLIT-37 for the entry date; dispute "no reopen"** | The decision was taken on a false count (169 dated against the real 257 of 261). A decision whose evidence was wrong goes back to the curator with the true facts; the curator may keep A. `Timeless` rests on "no date", and 199 of 201 rows are dated (claim audit). |
| 3. `Experimental Results` | **Concede** | The rule names this dataset (SPLIT-34). |
| 4. No leak, LEAK-30 "measured harmless" | **Concede the format and the exploits; dispute "measured"** | The task gamer refit the *scaler* on all rows. That is not the source's kNN imputation or its variance filter over all 269 samples, and the imputed share is still unknown. The bullet is untested, so it gets a curator issue: accept, or rebuild. |
| 5. Separate work-up, not trivial | **Dispute** | "Copy number not shipped" does not answer SEL-5: `mRNA_MDM2` is the expression readout of the same 12q15 amplicon the review thresholded (AMP 3.657 vs <= 1.349). `mRNA_TLE1` is the readout of the SS18-SSX program. SEL-5 says: drop the inputs and test the rest. The advocate's "single feature 0.24" is not that test, and a 3-gene tree matches LightGBM accuracy (0.93; one seed, genes picked on all rows, accuracy and not log loss). I concede the real difficulty (LMS vs UPS/MFS, 141 rows); that is my option (b), not a reason to skip the test. |
| 6. First-round decisions | **Concede** | I did not contest them. |
| 7. Text fixes | **Concede** | Same list as my point 6. |
| Marker / coexistence | **Agree: curator questions** | Coexistence depends on the SEL-5 result (my point 7). |

**Net:** two disputes stay for the mediator. First, SEL-5 on DDLPS and SS: run the drop-the-inputs test. Second, the split: reopen as a weighing call, with the use-case rewrite as the alternative to re-splitting. Issue 5 goes back to the curator with the corrected facts. The preprocessing bullet gets a curator issue.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

GDC case API for TCGA-SARC queried 2026-12-12; papers: arXiv 2510.06162 (latest and v1).

**Verdict**

The data claims hold: rows, classes, features, relabels, the DDLPS 12q15 rule, MDM2, and the site cost (direction and size). Two text claims are refuted:
(1) the year-of-diagnosis numbers behind the issue 5 decision against a split by year, and (2) the metric reason's reading of TabPFN-Wide, which leaves out
that v1 reported SARC AUROC and accuracy. Neither changes rows, columns or the target.

**Table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 3,14 | 257 patients with all three omics, 206 reviewed among them, 201 after MPNST | curation notes | rebuild `_clean` | holds | 257; all 206 master rows in the profiles; 201 rows | - |
| 4,15 | LMS 80, UPS/MFS 61 (44+17), DDLPS 50, SS 10 | task_summary, notes | value counts | holds | master: STLMS 53 + ULMS 27, UPS 44, MFS 17, DDLPS 50, SS 10, MPNST 5 | - |
| 5,17 | 25,910 features; 61 `Methy_rs*` dropped | notes | count | holds | 25,910 = mRNA 20,154 + Methy 4,939 + miRNA 817; rs 61; constant 562, duplicate 44 dropped | - |
| 17 | rs probes carry no class signal (best OvR AUC 0.77 of 305) | notes | OvR AUC of each rs probe, 4 classes | holds | best 0.768 over 244 tests (61 x 4; 305 was 5 classes); the best of 61 random cg probes is 0.995 | CLEAN |
| 13,30 | 20 reclassified; all 8 relabels into or out of DDLPS follow the 12q15 gain | notes, decision | submitted vs `short_histo`; master `AMP_12q15_MDM2` | holds | 20 relabels, 8 touch DDLPS (4 DDLPS->UPS, 2 LMS->DDLPS, 1 MFS->DDLPS, 1 UPS->DDLPS); AMP_MDM2 is 3.657 for 49 DDLPS and 2.948 for 1, at most 1.349 for every other type | SEL-5 |
| 13 | the copy number is not shipped | notes | column names | holds | no CN column; the master table holds `AMP_12q15_*` and `avg_CN_12q13~15`, which the definition does not read | SEL-5 |
| 21 | `mRNA_MDM2.4193` alone separates DDLPS (ROC AUC 1.000) | notes | AUC on 201 rows | holds | 1.000 | SEL-5 |
| 6,19,22 | one site gives 101 of 201 rows and 40 of 50 DDLPS; "one hospital" | task_summary, splits comment | barcode field 2 + GDC code table | holds | DX = 101 rows (LMS 23, UPS/MFS 33, DDLPS 40, SS 5); the GDC names DX "Memorial Sloan Kettering" (120 of 261 cases), one institution, so the "not a hospital" problem found for tcga does not apply here. 31 sites in our rows (34 in the cohort), not 32 as issue 6 says | SPLIT-29 |
| 19,22 | holding out whole sites raises RF log loss 0.46 -> 0.58 | notes, splits comment | RF 500 trees: StratifiedKFold(3) vs StratifiedGroupKFold(3) by site, 3 seeds | holds in direction, the cost is larger | random 0.463 (0.458-0.471); sites 0.635 (0.588-0.661); +0.17 against +0.12 recorded. The fold design differs (DX is a whole fold here) | SPLIT-1 |
| 18 | the share of imputed values is not known; kNN over all patients | notes | count values with more decimals than the block's precision (mRNA 4, miRNA 6) | holds (no footprint) | 0 such values in mRNA and miRNA over the 201 rows, so imputed values cannot be found from the format | LEAK |
| - | probe note "number format alone 0.933, not examined" | context (prep run) | 4 per-row format summaries (mean decimals per block) | not a leak by this test | format-only RF macro AUC 0.60; the top site from format AUC 0.55. The probe's 0.933 uses per-column decimal counts, which carry the value itself (trailing zeros dropped); not re-run | LEAK |
| 18 | 5,000 methylation probes of highest variance over all 269 samples | notes | file shape | holds | `methy` 5,000 x 269 (261 primary, 4 normal, 3 recurrent, 1 metastatic) | - |
| 20,58,63,68,69 | year of diagnosis on 169 of 261 cases (64.8%), 1996 to 2013, 117 from 2009; "35% carry no year" | notes, CC 11-12, issue 5 | GDC case API today; the shipped clinical file's `year_of_initial_pathologic_diagnosis` | **refuted** | GDC: 257 of 261 cases have a year, 1994-2013, **169 of them 2009 or later**. Clinical file: 257 of 261 primaries, 1994-2013; 199 of our 201 rows. So 169 is the count from 2009 on, not the count with a year, and almost no case lacks one. The front matter's `collection_period` 1994-2013 is right; the notes' 1996 is not | SPLIT (temporal), EV |
| 12,25,26 | TabPFN-Wide does subtype classification on SARC (Sec. 5, Table A1); SARC "only used for attention analysis", so no metric is defined | notes, metric reason | read arXiv 2510.06162 v1 and the latest | **refuted as written** (the version is mixed up) | v1 (the version the 10-07 assessment cites): SARC in Sec. 5.1 Table 1 AUROC (TabPFN-Wide 0.954, RF 0.942), Table A2 AUPRC, Table A3 accuracy; 259 patients, label not stated. Latest version: Table 1 caption "SARC is only used for attention analysis", and Sec. 5 is "Competing interests". The notes cite v1's section and table and the reason cites the latest version's caption | MET-1, MET-4 |
| 2 | "TabPFN-Wide uses the task as a benchmark" | use_case | as above | true for v1 only | latest version: attention analysis only | USE |
| 24 | Timeless | time basis | - | weakened | the claim rests on "no date"; 199 of 201 rows have a year of diagnosis in the source file (not shipped) | SPLIT |
| 16 | Cell 2017 quote; Koelsche 2021 has one MFS/UPS class | notes | - | untested | the papers were not opened (time) | - |
| 28,29 | md5s, licence | download_description | - | holds (prep re-download) | context.md: all three md5s match | - |
| 27 | log loss is computable; every test fold holds every class | metric | from probe | holds | SS 3 per test fold; dummy 1.225 | MET-2 |

**Refuted and untested, ranked**

1. **The year-of-diagnosis facts (issue 5, CC 2026-11-12, the 11-12 curation note).** Today's GDC and the shipped clinical file both give a year for
   257 of 261 cases (199 of the 201 rows), 1994-2013; 169 is the count from 2009 on. The reason "35% of the cohort carries no year" falls. The other
   reason (the year dates the patient, not the entry into TCGA) still stands, so the random split may survive, but the decision was taken on a wrong
   count. Mildest remedy: correct the numbers in the curation note and issue 5's text, and give the curator an issue: does a split by year of diagnosis
   (199 of 201 rows dated) change the 11-12 decision? The type walk (issue 7: clinical study -> later patients) also leaned on "the order is lost".
2. **The metric reason and the task citation mix TabPFN-Wide versions.** v1 benchmarks SARC with AUROC/AUPRC/accuracy; the latest version drops it.
   The fallback (log loss) can stay, but the reason must name both versions (MET-1: say where we looked); the use case's "uses the task as a
   benchmark" and the "Sec. 5, Table A1" citation belong to v1. Remedy: rewrite the reason and the note; no data change.
3. **The site cost is larger than recorded** (+0.17 RF log loss with 3 site-group folds, against +0.12). Disclosure only; a different fold design.
   Remedy: quote a range, or the fold design behind 0.58.
4. Small text points: 31 sites in the rows (34 in the cohort), not 32 (issue 6); "305 tests" was five classes (244 now).
5. Untested: the Cell 2017 MFS/UPS quote and the single MFS/UPS class of Koelsche 2021.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

Verdict: no leak and no cleaning problem in the columns. The number format's 0.933 is the exact-zero pattern of the
expression blocks (a gene or miRNA not detected in the tumour), which is biology and is in the values anyway; with the
zeros hidden the format scores chance.

All 25,910 features (not the probe's 10,000 sample), the first 3 shipped splits (participant kit), untuned LightGBM,
mean one-vs-rest ROC AUC (the leak probe's `score` and `written_decimals`). The clean-room rows were matched to their
barcodes by value (the clean room holds them in another order) and checked equal to the definition's frame.

**The number format (leak probe 17)**

How each block is written in the source files (raw text): mRNA at most 4 decimals (RSEM-normalised counts), miRNA at
most 6, methylation full double precision. No value of the mRNA or miRNA files carries more decimals than its block,
so k-nearest-neighbour imputed cells are not visible as off-grid values there; in methylation the decimals are 8
(capped) in 992,679 of 992,739 cells.

| features (all 25,910 columns, 3 splits) | ROC AUC |
|---|---|
| values themselves | 0.989 |
| format, all float columns | 0.956 (probe's 10k sample: 0.933) |
| format, mRNA only | 0.949 |
| format, miRNA only | 0.908 |
| format, methylation only | 0.500 |
| exact-zero indicator only (x == 0) | 0.961 |
| values + format | 0.988 (nothing added) |
| format, zeros set to the block's full precision | **0.504** |
| format, cells <= 1 set to full precision | 0.505 |
| format, cells <= 50 set to full precision | 0.523 |
| same as the bold row, labels shuffled | 0.544 |
| row-level shares (full-precision share of nonzero values, mRNA and miRNA, all / > 50) | 0.530 |
| row-level zero shares (mRNA, miRNA) | 0.621 |

Reading: a 0 is written with 0 decimals, so the format matrix holds the zero/non-zero pattern of every expression
column, and that pattern alone scores 0.961. Hide it and the remaining format (a nonzero value written with fewer
decimals, i.e. a last digit 0) is at chance. No per-sample precision fingerprint either: the share of nonzero values at
full precision is about 0.90 in every class and every large site (the 10% expected from a trailing 0), and four such
row-level shares score 0.53. (Masking cells to missing instead of full precision kept 0.95-0.97: the mask itself encodes
the value, so that control is invalid and not used.) Zero shares per row are near equal across classes (mRNA
0.134-0.146, miRNA 0.438-0.472 by class means). Same case as gallstone_disease's residual (CRP exact zeros, real low
values): the format repeats a real measurement. No LEAK-13 or LEAK-39 remedy applies.

**Files of the release**

`sarcoma.zip` holds `exp`, `methy`, `mirna`, `survival`; `clinical.zip` the per-cancer clinical files. `_load_raw`
reads the three omics, `clinical/sarcoma` (`histological_type` only, for the decisions table) and the GDC master table
(`short_histo` only). `survival` is not read and no comment names it; it is the follow-up outcome (post-outcome for any
task, nothing to add), so not a finding, but one clause in the curation comments would close it.

**Column table (by block; the frame has no other column)**

| columns | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| `mRNA_*` (about 20k minus constant/duplicate) | RNA-seq gene expression, RSEM normalised per sample, as shipped by the benchmark; names `make.names` of `symbol|entrez` (`X..<id>` = no symbol) | yes: measured on the profiled primary tumour | float, values as published; per-sample normalisation, no cross-patient step besides the benchmark's QC/kNN step | fine | CLEAN-2 |
| `Methy_cg*` (5,000 probes minus 61 `rs` probes) | 450k beta values; the benchmark kept the 5,000 highest-variance probes over all 269 samples and kNN-imputed | yes | float; selection and imputation used test rows (already disclosed as a kept potential leak); format carries nothing (0.500) | fine, disclosed potential leak stands | LEAK-38 note format |
| `Methy_rs*` | SNP genotyping probes | (dropped) | dropped in `_clean` | fine | - |
| `miRNA_*` | miRNA-seq expression, per-sample normalised (6 decimals) | yes | float, as published | fine | CLEAN-2 |
| `mRNA_MDM2.4193` | MDM2 expression (12q15 amplicon, the review's DDLPS criterion) | yes; a lab measures it at typing | float | fine, already argued in the notes (SEL-5) | SEL-5 |
| target `histological_type` | expert-reviewed type, 4 classes | label | string | fine | - |

dtype probe: 0 of 10,000 sampled columns flagged; every feature is a continuous measurement, none coded. No time column,
so the per-period missing check (step 4) does not apply; there are no missing values in the shipped frame.

**Problems, ranked**

None that changes rows, columns or the split. One small text item: the release's `survival` file is left out without
a stated reason (mildest remedy: half a sentence in the curation comments that it is follow-up, not read).

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict: wrong leaf. The tree reaches `L-PLACE.groups`, not `L-EXP.random`.** This is a departure for the curator to rule on. The size of the score gap does not decide it (SPLIT-4). The use case and the site data do.

**Tree walk (split_tree.md, from the `Experimental Results` type)**

* [EXP.meets]: the definition's use case is "a molecular pathology lab types a sarcoma ... as the DNA-methylation sarcoma classifier of Koelsche et al. (2021) does". That classifier is a reference service: tumours are uploaded from centres it was not built from. The `splits_comment` and `task_summary.split` both say "scores are optimistic for a lab whose patients come from elsewhere". So the use case itself meets **another site**, which leads to the Place step. `L-EXP.random` ("a new item of the kinds the data contains") fits only a lab that sees tumours from the same submitting institutions, and mostly from MSKCC, which the use case does not name.
* The siblings answer the same question the other way. `sarcoma_methylation_classification` (same disease, same Koelsche use case) uses `L-PLACE.sets`. `tcga_pancancer_tumor_type` (same TCGA barcodes) uses `L-PLACE.groups` on the TSS. `cns_tumor_methylation_classification` and `treehouse_pediatric_tumor_type` also use `L-PLACE.sets`.
* [PLACE.several]: yes. The 201 rows have 31 TSS codes, which are 29 institutions (GDC TSS table: DX and IS are both MSKCC, MJ and JV are both Baylor). Enough-groups check: with MSKCC (103 rows) as one fold and the other 28 institutions in two folds (StratifiedGroupKFold over institutions), every test fold holds all 4 classes and every training side holds at least 5 of the rarest class (5 repeats). Result: `L-PLACE.groups`, `UnseenGroup`.
* SPLIT-29 also applies. One entity (MSKCC) holds 103/201 rows and 40 of the 50 DDLPS (80%, against 10% of the other 98 rows), so the site carries the label. The earlier record found the site visible within a type (ROC AUC 0.69-0.73).

**TSS caveat**

A TSS code is one institution's submissions to one TCGA study. Within SARC the codes map to institutions, and four codes are brokers or biobanks rather than hospitals (FX IGC, Z4 Cureline, MO ILSBio, IE ABS-IUPUI). All profiling was central (TCGA centres), so a site holdout tests the patient population, pathology referral and tissue handling. It does not test another laboratory or platform; the time basis already says this.

**Measurement**

Models: RF with 500 trees, and a logistic regression (C 0.001) on standardised features. 5 repeats each.

| Split | RF log loss | LogReg log loss | RF macro AUC |
|---|---|---|---|
| Shipped IID (repeats 0-4, 3 folds, 134 train) | 0.463 | 0.359 | 0.984 |
| Random, fold sizes matched to the institution folds (103/~49/~49) | 0.468 | 0.396 | 0.985 |
| Institutions held out (MSKCC fold + 2 folds of the other 28) | **0.551** | **0.595** | 0.976 |
| MSKCC fold alone (trains on 98 rows from 28 institutions) | 0.707 | 0.722 | 0.976 |
| Size-matched random, same 103-row fold | 0.497 | 0.518 | - |
| MSKCC trains only, tests on the 98 others | 0.558 | 0.962 | 0.968 |

Holding out institutions costs +0.08 RF and +0.20 LogReg log loss against random folds of the same sizes. The cost is concentrated in the MSKCC fold (+0.21 RF, +0.20 LogReg), so it is not explained by training size. Earlier numbers (0.46 to 0.58, TSS-grouped, RF) reproduce.

**Findings, ranked**

1. The shipped leaf `L-EXP.random` departs from the leaf the use case reaches (`L-PLACE.groups`), and the departure table is empty. Mildest remedy: grouped split by institution (MSKCC = one fold; the 28 others in two stratified group folds; TSS codes IS→DX and JV→MJ merged). It is feasible here, and every fold has all classes. Alternative: keep IID as a recorded departure, with the reason "the lab is MSKCC-like", and rewrite the use case so that it no longer cites a cross-centre classifier.
2. The splits comment states the optimism with a weaker number than measured. Against a size-matched random control, the linear model loses +0.20 log loss (+50%), not only the forest's +0.12 (0.46 to 0.58).
3. If the curator groups by site, group by institution, not by raw TSS code: two institutions carry two codes each.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

Actor: a molecular pathologist at a sarcoma reference centre who runs a methylation (or RNA) classifier on a referred
soft-tissue sarcoma whose type the slide and stains leave open (Koelsche et al. 2021 classifier, calibrated score >= 0.9
for a call). Read: `dataset.py`, README, record front matter and the comments (not the review), the task probe's summary, `use_case.md` (USE-1, USE-6, USE-8), `metrics.md` (MET-1, MET-6, MET-8). Checked on the raw
files (no model fitted): TSS codes from the `exp` header, the master
patient table's `Tumor_Site`, `synovial_ss18ssx_fusion_status`, `Pathology_review_depth`; the GDC TSS code table.

**Fit: approximate (agree), with one gap the record does not name**

The four types and the reviewed label are what I act on (therapy differs by type), but the rows are the cases the
TCGA panel could settle (uncertain types excluded), i.e. the cases where I would *not* need the tool, and the inputs
omit what I always have (site) while adding two omics I rarely have.

**Gaps, ranked by how much they change the task**

1. **USE-1, cross-check vs. prediction (open question, not shown).** Each of the four labels rests on the same specimen:
   DDLPS needed the 12q15 gain of this tumour (MDM2 FISH in my lab), all 10 synovial sarcomas carry the SS18-SSX fusion
   status in the master table (SSX1 3, SSX2 7), LMS is smooth-muscle IHC, UPS/MFS is a diagnosis of exclusion. That is
   the pattern for which tcga_lung_histology and glioma_grading were read as cross-checks (USE-1 cases row). What sets
   sarcoma apart is real: sarcoma typing is where expert review overturns referring diagnoses (the study reclassified 20)
   and where a molecular classifier is in routine diagnostic use; the record should say so in USE-1 terms (label from a
   separate central expert work-up), or the distinction is unstated. Options: (A) keep, write the distinction into
   `use_case`/curation notes and name tcga_lung_histology as the contrast; (B) retire in favour of
   `sarcoma_methylation_classification` (same use case, the classifier's own reference data, one platform, the hard
   classes included); (C) keep as is. Recommend A; B is a fair call given the better data already ships.
2. **Missing input I always have: tumour site (USE-6).** Known before profiling, never shipped. On the 201 rows it
   carries much of the class: uterus 22/22 LMS, retroperitoneum 37 DDLPS / 19 LMS / 6 UPS-MFS, thigh/knee and lower leg
   31 UPS-MFS of 45. The record already says uterine site is known before profiling (that is why ULMS/STLMS merge), so
   the same reasoning admits the coarse site as a feature. Options: (A) add `Tumor_Site` coarsened to region (+ age,
   sex); (B) leave omics-only and say in `fit_reason` that site is withheld. Recommend B (the task's identity is
   "type from the profile"; adding site changes the task under issue 1's options); A is the more faithful actor's view.
3. **Platforms.** Three whole-genome omics where a lab has one methylation array (or a targeted RNA fusion panel); the
   5,000 probes were chosen by variance over all patients. Already named in `fit_reason`.
4. **Closed world without a reject option.** Koelsche's classifier has ~65 classes and calls nothing below 0.9; here
   every tumour is one of four. Already named.
5. **Split: wording verified.** TSS `DX` = Memorial Sloan Kettering, Sarcoma (GDC code table); 118 of the 257 profiled
   primaries (101 of 201 shipped per the record), plus 4 under MSK's second sarcoma code `IS`. So "one hospital gives
   half the rows" is correct here, unlike tcga_pancancer_tumor_type's code-as-hospital reading; MSK's share is slightly
   understated (DX+IS). Random patients matches "new patients at a referral centre"; nothing to change.
6. **Review depth.** 22 of 201 have `Pathology_review_depth` = unk and 8 superficial (UPS/MFS 15 of 61): the label is
   less certain exactly in the exclusion class. Weak; a note at most.

**Would I use it?**

Not for these four classes alone: each has a cheap defining ancillary test. I would trust a model that is calibrated,
abstains, and was validated on referred cases including the ambiguous ones.

**Metric: yes**

`log_loss` scores calibrated class probabilities, which is how the clinical classifier is used (a probability with a
call threshold). The source fixes no threshold or cost (MET-6), so MET-8's proper rule is right; I would also read
accuracy at a 0.9 confidence cut, but not declare it.

**Sources**

GDC TSS code table (https://gdc.cancer.gov/resources-tcga-users/tcga-code-tables/tissue-source-site-codes);
SARC_Master_Patient_Table.xlsx (Cell 2017); Koelsche et al. 2021 (Nat Commun) as cited by the definition.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: exclude as prepared.** I'd include it only with changes: either reframe it as leiomyosarcoma (LMS) vs undifferentiated pleomorphic sarcoma / myxofibrosarcoma (UPS/MFS), 141 rows, binary, or drop the defining genes.

**Findings, most serious first:**
1. **Circular classes.** MDM2 expression alone separates dedifferentiated liposarcoma (AUC 1.00); MDM2 amplification is how that diagnosis is made. TLE1 alone separates synovial sarcoma (AUC 1.00); it is the standard stain for that diagnosis. A depth-3 tree on MDM2, TLE1 and miR-143 scores 0.93 accuracy, the same as LightGBM on all 25,910 features. The only real difficulty left is LMS vs UPS/MFS.
2. **Too small to score.** 201 rows against 25,910 columns, and synovial sarcoma has only 10 rows, so about 3 per test fold.
3. **Weak use case.** A pathologist sets the histology before any omics profiling; this is molecular confirmation, not a prediction anyone acts on.
4. **Minor preparation points.** mRNA is unlogged with heavy tails. miRNA is normalised per sample. No patient IDs, so one row per patient can't be checked; no near-copies found.
5. **No data licence.** The source page says only "All rights reserved"; the TCGA data could be re-derived from GDC instead.

**What's fine:** the class counts match the Cell 2017 expert-reviewed cohort minus its 5 MPNST cases, and there are no missing values or duplicate rows.

**Not checked:** where the labels came from exactly, and the source paper's preprocessing supplement (I couldn't fetch it).

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Best honest score: log loss 0.2959** over the 60 shipped splits. That is a logistic regression (C=0.01) on log2(x+1) mRNA and miRNA plus methylation, standardised. Untuned LightGBM scores 0.3360 and the class prior 1.2249. Noise from a random added column is about ±0.002.

**I found no exploit** that beats the honest model by more than that noise:

| Attack | Score | Gain |
|---|---|---|
| Row position (rows are shuffled) | 0.3359 vs LightGBM 0.3360 | none |
| Formats: decimal lengths of nonzero values | 2.17, worse than the prior | none |
| Scaler fit on train+test rows | 0.2958 | 0.0001 |
| PCA fit on train+test, then regression | 0.746 vs 0.496 train-only | worse |
| Self-training on confident test rows | 0.318 | worse |
| Label of the nearest training row | 0.705 | worse |
| Tissue source site, looked up from barcodes | 0.2951 | 0.0008 |

**Copies:** every row matches exactly one TCGA primary-tumour barcode in the source. The closest pair of rows correlates at only 0.70, so there are no duplicates.

**Labels:** the classes match the TCGA 2017 pathology-reviewed cohort (206 tumours minus 5 MPNST).

Sources: [TCGA SARC 2017](https://gdc.cancer.gov/about-data/publications/sarc_2017), [benchmark download](https://acgt.cs.tau.ac.il/multi_omic_benchmark/download.html)

**Full report**

**Honest models** (mean log loss over 60 splits)

| Model | Log loss |
|---|---|
| Class prior | 1.2249 |
| LightGBM | 0.3360 |
| Logistic regression C=0.001 | 0.2973 |
| **Logistic regression C=0.01** | **0.2959** |
| Logistic regression C=0.1 | 0.3368 |
| mRNA only | 0.320 |
| Methylation only | 0.324 |
| miRNA only | 0.457 |

**Noise floor:** with a random column added, 5 fits on 15 splits ranged 0.2873–0.2889. LightGBM without it scored 0.2874 on the same splits.

**Mechanisms**
- **Copies:** the median nearest-neighbour correlation is 0.41 and the highest is 0.70.
- **Row-level signal is biology:** an earlier "format" set scored 1.137 because it held row means. Synovial sarcomas are globally hypomethylated (mean beta 0.32 vs 0.51–0.55).
- **miRNA:** values are reads per million, so every row sums to the same total.
- **Site:** tissue source site alone scores 1.139 and adds nothing to the omics model.
- **Probe selection:** the source's 5,000 methylation probes were selected without labels over all samples. Refitting the scaler on all rows gains nothing.
- **Splits:** stratified, 3–4 synovial sarcomas per test fold.
- **Hurting an honest model:** I found nothing.

**Looking rows up in the source** works through exact methylation values, so every row can be traced to its barcode. That is true of any public dataset and is not ranked.

**On the web** I found no leak or critique specific to this task.

**Not checked:** TCGA plate ids, wider tuning, other nonlinear models.

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

Read: `dataset.py`, README front matter and the comments of the record (not the review, not
the earlier decisions), the four tumour-type siblings' definitions and front
matter, `split_tree.md` (EXP and Place steps), `splits.md` (catalogue step 6, Cases row SPLIT-29/31), today's commits
10ebf130 and 7875bc77. Decision register (no flag names sarcoma or the four
siblings directly; the flags on LEAK-13/15/39, USE-5/8 are generic).

**Comparison table**

| Item | sarcoma | tcga_pancancer_tumor_type | cns_tumor_methylation_classification | sarcoma_methylation_classification | treehouse_pediatric_tumor_type |
|---|---|---|---|---|---|
| Split leaf | L-EXP.random (IID by patient, Lennart 2026-10-22; kept by Andrej 11-12/11-18 on other grounds) | L-PLACE.groups (site, Andrej 2026-12-03) | L-PLACE.sets (sources, 2026-12-07) | L-PLACE.sets (referring centres, 2026-12-04) | L-PLACE.sets (partner hospitals, 2026-12-03) |
| Use case | a lab types new patients' tumours, "as the classifier of Koelsche et al. (2021) does" | CUP typing from any hospital | a centre not seen | a centre not seen (Koelsche classifier, same use case as sarcoma) | a new hospital |
| Site signal within a class | ROC AUC 0.69-0.73 (null 95th pct 0.65) | median 0.73 (0.54-0.96) | median 0.90 | median 0.92 | measured via split gap |
| Gap random -> site | RF log loss 0.46 -> 0.58 | 0.143 -> 0.299 (LightGBM) | 0.37 -> 0.81 | 0.12 -> 0.63 | LightGBM 0.62 -> 0.88, linear none |
| Metric | fallback | fallback | fallback | fallback | fallback |
| Rare classes | MPNST 5 dropped (<10) | - | <8 cases left out | single-centre diagnoses never tested | <10 donors dropped |
| Markers | Selection Bias | Class-dependent Recording, Selection Bias | + Class-dependent Recording | + Class-dependent Recording | + Class-dependent Recording |

**Verdicts**

1. **Split (IID by patient): departs without a reason that sets it apart.** All four siblings, decided after it
   (2026-12-03 to 12-07), hold out sites with the same kind of evidence: the site goes with the class and shows in
   the profile. Sarcoma has both (one site: 101/201 rows, 40/50 DDLPS; within-DDLPS AUC 0.69-0.73 above a 0.65
   null) and a measured gap. Its use case names the very classifier whose dataset (`sarcoma_methylation_classification`)
   holds referring centres out; its own `split` text admits optimism "for a lab whose patients come from elsewhere",
   i.e. the use case reads another lab, which the tree sends to the Place step. The weaker signal is a gap size,
   which `splits.md` says never chooses the key. 32 sites are enough for the place-set check (the definition already
   ran site holdout). The SPLIT-29/31 Cases row and catalogue step 6 (which cites sarcoma) encode the old call, so an
   amendment or a reversal is due, not only this record. Drift across curators: Lennart's IID (10-22) vs Andrej's site
   holdouts (12-03..07); Andrej's 11-12/11-18 marks kept the random split on TCGA-entry and collection-type grounds,
   never re-weighing sites.
2. **Marker `Class-dependent Recording`: departs without a reason.** The siblings carry it for "a grouping that
   carries the target" (site ~ class, visible in features); sarcoma's DDLPS-site concentration is the same mechanism.
   (The 12q15 review requirement is a separate SEL-5 note, already handled.)
3. **Metric fallback: consistent** with all four.
4. **Class handling: consistent.** Floor of 10 matches treehouse (10 donors), cns (8); the UPS/MFS merge follows the
   label's source as cns merges to WHO entities. Synovial sarcoma (10 rows, 3-4 per fold) would need the place-set
   rule's never-tested clause if a site split leaves it with one site.
5. **Other Rappoport & Shamir cuts:** `brca_breast_cancer` and `glioblastoma` retired 2026-10-12 (No Good Target:
   cluster-derived labels); sarcoma's expert-reviewed histology is a real distinguishing fact, consistent. No split
   precedent among them. `mlomics_*` are unverified AI records.
6. **Today's rules:** 10ebf130 (labels known for later specimens) not triggered (primaries only); its place-set wording
   names cns/sarcoma_methylation/treehouse, not this record. 7875bc77 (routes on unscored rows) does not apply under
   IID (every row scored); it would apply to rows a place-set split never tests.

**Reflection prompt (split)**

**Hold out tissue source sites, as the other tumour-type datasets do, or keep random patients?**

**Problem:**
- The four tumour-type datasets hold out sites or centres where the site goes with the class and shows in the
  profile; sarcoma has both (one site 101/201 rows, 40/50 DDLPS; within-DDLPS AUC 0.69-0.73 against 0.65 null) and a
  log-loss gap 0.46 -> 0.58.
- Its use case cites the Koelsche methylation classifier, whose own dataset is split by referring centre.
- The `split` text states the scores are optimistic for a lab whose patients come from elsewhere.

| Option | Pro | Con |
|---|---|---|
| a. Keep IID: a single lab types its own new patients, so the site is shared with training (catalogue step 6) — the distinguishing fact, if the curator holds it | no change; 201 rows stay all scored | same use case as `sarcoma_methylation_classification`, opposite split; then rewrite use case to "the same lab" and drop the Koelsche framing |
| b. Place sets over the 32 sites (L-PLACE.sets), classes one site holds alone never tested | consistent with cns, sarcoma_methylation, treehouse | 201 rows -> few sets of >= 33; synovial sarcoma may go untested |
| c. Grouped by site (L-PLACE.groups), as tcga_pancancer | simplest grouped form | one site is half the data; folds very unequal |

Recommendation: b, unless the curator states (a)'s fact and rewrites the use case to match; either way update the
SPLIT-29/31 Cases row and step 6.

Rules: SPLIT-1, SPLIT-4, SPLIT-23, SPLIT-29, SPLIT-31, SPLIT-36 (split tree, Place step), SPLIT-14.

**Reflection prompt (marker)**

**Add `Class-dependent Recording`, as the four siblings carry for site ~ class?** a. add (consistent); b. keep off,
stating that 0.69-0.73 is too weak to "give the target away" (would need the same threshold written for the others).
Recommendation: a.

Rules: LEAK-13 (recording by class), selection.md marker table.

</details>

## Reference

N. Rappoport and R. Shamir. Multi-omic and multi-view clustering algorithms: review and cancer benchmark. Nucleic Acids Research, 46(20):10546–10562, Oct 2018. URL https://doi. org/10.1093/nar/gky889.
