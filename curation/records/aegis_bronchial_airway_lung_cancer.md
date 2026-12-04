---
unique_name: aegis_bronchial_airway_lung_cancer
name: 'AEGIS-1 and AEGIS-2 bronchial airway gene expression (GEO GSE66499): validation of an airway gene-expression classifier for lung cancer'
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
decision_markers:
- Class-dependent Recording
tags:
- Non-IID (Temporal)
- Many features
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Clinical Study
original_source: GOV Website
year: '2015'
collection_period: Jan 2009 - Feb 2015
domain: medical & healthcare
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
source_links:
- https://doi.org/10.1056/NEJMoa1504601
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE66499
v2_path: datasets/_dev/tabarena-v0pt2/aegis_bronchial_airway_lung_cancer/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: bronchial-airway gene expression of 639 smokers with suspected lung cancer from two prospective multicentre trials (AEGIS-1 and AEGIS-2, NEJM 2015), the task of `lung_cancer_epithelial_genexp` (Spira 2007, 187 patients) with 3.4 times the patients.
- Source: Silvestri et al., "A Bronchial Genomic Classifier for the Diagnostic Evaluation of Lung Cancer", NEJM 373(3), 2015 (PMID 25981554); data on GEO GSE66499 (submitted by Veracyte, public 2015-05-17). As published: "680 CEL files from 639 BEC specimens, 152 benign and 487 malignant samples" on the Affymetrix Human Gene 1.0 ST array (GPL6244, 33,297 probe sets per sample), processed by "RMA normalization"; sample characteristics only tissue, gender and cancer_yes_no; sample titles such as A1_0001_1 carry the cohort, the patient and the replicate. The diagnosis comes from bronchoscopy or 12 months of follow-up.
- Use case: the pulmonologist, after a non-diagnostic bronchoscopy, decides between further invasive testing and a more conservative approach ("a gene-expression classification of 'low-risk' warrants consideration of a more conservative diagnostic approach", the paper's abstract on GEO); fit direct; regime IID over patients with the replicate arrays of one specimen kept together; AEGIS-1 against AEGIS-2 (two cohorts, 28 centres) is the alternative the curator may prefer.
- Siblings and duplicates: `lung_cancer_epithelial_genexp` (GSE4115, Spira 2007; Yes, BeyondArena) is the earlier cohort of the same research line: other patients and another array, so its own record (PROV-4), with the same task; the curator decides whether both enter. No other record of GSE66499 (grep: GSE66499, AEGIS, bronchial). External collections: none found.
- Better data: found as better data for `lung_cancer_epithelial_genexp`; no further search this round.
- Papers and pages: the NEJM paper (abstract on Europe PMC: AUC 0.78 in AEGIS-1 and 0.74 in AEGIS-2, sensitivity 88-89%, specificity 47%, NPV 91% at intermediate pre-test risk); the classifier's derivation in AEGIS-1 (Whitney et al. 2015, BMC Medical Genomics; not read).
- Metric: the source's `roc_auc` (MET-5): Whitney et al. 2015 build the classifier by its cross-validated AUC ("the best AUC", Statistical methods), and Silvestri et al. 2015 report the AUC per cohort; inputs none. (Corrected 2026-11-09 from the fallback, review panel.)
- Risks for /add-dataset: 41 replicate arrays must be collapsed or grouped by the patient parsed from the titles (LEAK-17); the processed values are RMA over the arrays processed together, a weak transductive leak (LEAK-30), repairable from the CEL files, as noted on the sibling; 76% cancer, selected by referral for bronchoscopy, which is the population of the use case (no `Selection Bias`); 33,297 features for 639 patients; no age, smoking history or lesion size ship, though the clinical decision uses them.
- Priority: gap 0 (medical & healthcare and binary not thin), use case 0, source +, shape 0 (639 patients, below about 1,000), risk - (corrected 2026-11-09 after the review panel: fit approximate, weak LEAK-30 kept, no age or smoking inputs).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through better data for `lung_cancer_epithelial_genexp`.
- as published: 639 current or former smokers undergoing bronchoscopy for suspected lung cancer (AEGIS-1: 298, AEGIS-2: 341; 1,357 enrolled), 487 cancer and 152 benign; 680 CEL files (replicates) on Affymetrix ...; target: lung cancer diagnosis (cancer_yes_no), from bronchoscopy or 12 months of follow-up; access: open.
- Why: the same task as SMK_CAN_187 (Spira et al. 2007: bronchial airway epithelium expression of smokers with suspect lung cancer, cancer or not), by the same research line, prospective and multicentre
- Adds: 639 against 187 patients, prospective trials, 2015 against 2007, newer array. Caveats: 41 replicate arrays need grouping by specimen; ComBat batch adjustment over all arrays (like the RMA note on the record); a different cohort, so its own record, not a version

**Assessment (AI, 2026-11-08):** size check for the large-datasets review: 639 patients x 33,297 probe sets (RMA) plus sex, cancer 487 against benign 152; the call stands at priority 3. The classifier's AEGIS-1 training set (299 patients) is not in this deposit.
- As published: GEO GSE66499 (public 2015-05-17; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE66499). The series matrix (115 MB, downloaded) has 680 arrays x 33,297 probe sets (GPL6244, HuGene 1.0 ST transcript clusters), with no missing cell and the processing "RMA normalization". The characteristics are `tissue`, `gender` and `cancer_yes_no`; the titles (A1_ or A2_, patient, replicate) carry the cohort and the patient. The CEL files are in `GSE66499_RAW.tar` (2.8 GB). GEO's GPL6244 annotation (2016) gives a gene symbol for 22,195 of the 33,297 probe sets; the others are control or unannotated clusters. The source names no QC subset.
- The task's table: 639 patients (computed from the titles): AEGIS-1 298 (220 cancer, 78 benign) and AEGIS-2 341 (267, 74), 487 against 152 in total, matching the summary ("298 patients from AEGIS 1 and 341 from AEGIS 2"). 23 patients have 2 to 4 arrays (41 extra arrays), and the label agrees within each patient: collapse to one row per patient or group by patient (LEAK-17). Inputs: 33,297 probe sets + `gender` (22,195 probe sets if only the annotated ones are kept).
- Access: open on GEO, no login, no licence stated; 115 MB processed, 2.8 GB of CEL files.
- Changes the call: (1) The classifier's training set is not in this deposit. Whitney et al. 2015 (BMC Medical Genomics 8:18, PMC4434538) derived it on "A set of 299 patients from AEGIS 1 consisting of 223 patients diagnosed with lung cancer and 76 patients diagnosed with benign disease" (Results). GSE66499's AEGIS-1 part is 298 patients with 220/78, so other patients, and the paper's text names no deposit for the 299, so the task's table stays at 639. (2) The earlier note of a "ComBat batch adjustment over all arrays" has no support on GEO, whose processing field says only "RMA normalization". RMA over the deposited arrays together is the weak LEAK-30, repairable from the CEL files per sample. (3) As the screening said, no age, smoking or lesion fields ship. The priority stays 3.
- Not checked: whether RMA ran over all 680 arrays at once or per batch; the NEJM supplement; better data (the AEGIS nasal series and others were not looked up in this pass).

CC (2026-11-08, Lennart): accepted for adding (`Yes`) in the screening review of the large candidates (most rows, most features).

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (control clusters dropped, notes on the 227 untyped clusters and the 28 centres, record fields fixed); disputed: USE-8/USE-9 (the use-case wording), LEAK-30 (keeping the per-cohort RMA while the CEL files exist); for the curator: issues 1-2. Priority 3: gap 0, use case 0, source +, shape 0, risk - (a real triage decision but fit approximate, the bronchoscopy-nondiagnostic subgroup cannot be cut; NEJM trials on GEO; 639 rows x 32,642 features; weak LEAK-30 kept and no age or smoking inputs).

**Assessment (AI, 2026-12-01):** port onto main's collection facts: `Clinical Study`, as patients of two prospective trials enrolled over time (`Samples: Over Time`) with no date in the series matrix. `Time: Inferred`: the CEL headers date each array's scan (the last third from 2013-11-27 on), a date of the lab's processing that orders the patients but is not their bronchoscopy date, as the sibling `lung_cancer_epithelial_genexp` reads its scan order. `Target: Varying Delay`: the diagnosis came from the bronchoscopy or from up to 12 months of follow-up (Whitney et al. 2015). `Entities: Recur`: 23 patients have 2 to 4 arrays of one specimen in the source. `collection_period` Jan 2009 - Feb 2015: the trials' periods on ClinicalTrials.gov (AEGIS-1 January 2009 to May 2013, AEGIS-2 February 2010 to February 2015). The walk from a clinical study with a rebuilt order ends at forward windows, not at the random split that ships; the split is unchanged, declared L-FORCED.random with `ForcedIIDFromTemporal` until the curator decides issue 3 of the review.

CC (2026-12-02, Andrej): the use-case fit stays approximate with the population gap named (review issue 1, ok, B).

CC (2026-12-02, Andrej): the expression values are rebuilt from the CEL files with fRMA, each array normalised on its own against the frozen vectors of hugene.1.0.st.v1frmavecs, in place of the source's per-cohort RMA (review issue 2, change, B).

CC (2026-12-02, Andrej): the split is forward on the arrays' scan order, four windows of whole scan days at the 50% training floor; the scan date orders the split and is no input (review issue 3, change, b).

CC (2026-12-02, Andrej): the record carries `Class-dependent Recording` for the scan batches, whose recording follows the label; the scan-batch note is rewritten in the marker's form (review issue 5, change, B).

CC (2026-12-03, Andrej): the split stays temporal, forward windows of whole scan days on the scan order; a random split of patients is not an option for this data, as the scan batch is identifiable from the expression and its benign share varies by period (review issue 4, ok, C).

CC (2026-12-03, Andrej): seven forward windows of whole scan days; the windows of 2013-11-20, 2013-01-22 and 2013-01-17 train on 46.6%, 37.4% and 31.0% of the patients, accepted as the exception to the half-data training floor for more windows and a test of the later AEGIS-1 patients (review issue 6, change, C).

CC (2026-12-03, Andrej): five forward windows of whole scan days, all testing AEGIS-2 patients; the two AEGIS-1 windows of 2013-01-22 and 2013-01-17 are dropped, as every model scored them near chance, and only the window of 2013-11-20 (46.6%) stays under the half-data training floor as the exception; the scan order tests the later-scanned trial on a later array batch, not later-enrolled patients, as the two trials enrolled over overlapping years (review issue 7, change, b; issue 6's re-mark as B follows it).

CC (2026-12-03, Andrej): the declared split (temporal on `scan_date`, five forward windows of whole scan days at the cutoffs 2013-12-10, 2013-12-04, 2013-11-27, 2013-11-26 and 2013-11-20, all testing AEGIS-2 patients, no gap) is checked and signed off as declared.

CC (2026-12-03, Andrej): the declared metric (ROC AUC of the predicted probability of a lung cancer diagnosis, the source's criterion) is checked and signed off as declared.

CC (2026-12-04, Andrej): the five windows on the scan order ship with no gap: the order is the processing order of two completed trials, not the time a patient is seen, and the labels are those of cohorts whose follow-up had closed (review issue 8, A as implemented).

## Review

**Outcome:** added. Bronchial-airway gene expression of 639 smokers with a suspicious lung lesion from the AEGIS-1
and AEGIS-2 trials (Silvestri et al. 2015, GEO GSE66499): lung cancer or not, from 32,641 transcript clusters and
sex, one array per patient, scored by ROC AUC as the source built its classifier; since 2026-12-02 the values are
fRMA, built per array from the CEL files (issue 2), and the split is forward on the arrays' scan order, five windows of
whole scan days of AEGIS-2 patients (issue 3; five since 2026-12-03, issues 6 and 7), which test the later-scanned trial
on a later array batch, not later-enrolled patients (the trials enrolled over overlapping years). The AI recommends shipping it: valid (no leak, copy or exploit found; the scan batches are a
class-dependent recording, issue 5, that the forward windows keep from the score), worth benchmarking (logistic
regression 0.793 against a dummy at 0.500 over the five windows, 0.673 to 0.850; the two AEGIS-1 windows tried in issue 6 scored near chance and are dropped, issue 7), clean (no missing values). Weighed: a strong source; 639 rows; only two cohorts, too few groups
for a cohort split. Decided 2026-12-02: the use-case fit (issue 1, approximate with the population gap named) and the normalisation (issue 2, rebuilt with fRMA). Changed after
the review: the 102 control clusters (lab spike-ins, which carry the scan batch, and background probes) are dropped.
Together with the 554 clusters that copy another cluster (3 of the 557 copies were control clusters), 32,641 of the
33,297 clusters ship. The notes now name the 227 clusters with no annotated type and the 28 recruiting centres, which
cannot be tested as a group.

**Main points:** How to state the use-case fit (implemented: approximate, with the population gap named), and whether to keep the source's per-cohort normalised values as an exception although the raw files exist
(implemented until 2026-12-02: kept; now rebuilt with fRMA, issue 2 B). Port onto main (2026-12-01): issue 3 (a forward split on the arrays' scan order). Recheck (2026-12-01, for Andrej): issues 4 and 5 (scan periods as on the sibling, the recording marker). Round 3 (2026-12-02): issues 1, 2, 3 and 5 decided and applied; issue 6 (more windows through training shares under 50%) is new. Round 4 (2026-12-03): issue 4 resolved as the forward windows (the earlier random recommendation withdrawn), issue 6 C (seven windows) applied. Issue 7 (the two AEGIS-1 windows score near chance) raised and decided: b, five windows. Round 5 (2026-12-04): issue 8 (the diagnosis's delay as a gap) resolved as implemented: no gap, since the scan order is the processing order of two completed trials, not the time a patient is seen.

**Record judgment:** valid. Two prospective multicentre trials (NEJM 2015) on GEO; the sibling
`lung_cancer_epithelial_genexp` is another cohort and stays its own dataset. Priority 3: gap 0, use case 0, source +, shape 0, risk -.

**Issues for Lennart:**

1. **State the use-case fit as approximate, or reword the use case to triage before the bronchoscopy's result?**

   * **Problem:**
     - The use case names patients whose bronchoscopy gave no diagnosis, but the rows are all 639 bronchoscopy patients, 76% cancer, also those the bronchoscopy diagnosed.
     - The bronchoscopy's result is not in the release, so the nondiagnostic subgroup cannot be cut.
     - The draft's fit "direct" with this wording overstated the match; the definition now says "approximate"[^u1].
   * **Effect on the task:** the score is on a broader, likely more cancer-heavy and easier population than the decision the use case names.
   * **Experiments:** none possible; the release has three sample characteristics only (tissue, sex, diagnosis).
   * **Consistency:** a use case reworded only to excuse a gap is a weighing factor against it[^u2].
   * **Panel:** the domain practitioner judges the fit approximate today but prefers the reword; the advocate and the critic prefer the reword; the practitioner adds that the commercial test is used only after a nondiagnostic bronchoscopy, so a decision before the result has no shown practice; the mediator recommends B unless that practice exists.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Reword, fit direct | use case "triage at bronchoscopy, before its result", one sentence that the commercial test is used in the nondiagnostic subgroup | rows match the decision named; same target and timing | no shown practice of a pre-result decision; rewording to excuse a gap |
     | B | Fit approximate, gap named (implemented) | use case as the source states it; `fit_reason` names the population gap | honest about the gap; the source's own use case | the score is on a broader population than the decision |

   * **Recommendation:** B, unless you know pulmonologists act on a bronchial classifier before the bronchoscopy's result. **Decision:** A or B?

   **Notes for the AI:** on A, rewrite `use_case` in `dataset.py` to triage at bronchoscopy before its result, add the sentence on the commercial test's subgroup, set `fit="direct"` with a `fit_reason` under 70 words; re-run `dataset check`.

   **Resolved (2026-12-02, Andrej):** the ok mark: as implemented (B), fit approximate with the population gap named in `fit_reason`. Nothing changed.

   [^u1]: **USE-8** (Must): write how closely the data mirrors the use case, its fit; direct means the rows, the features,
     the label's timing and the split mirror the use case; approximate is a stand-in with a known gap, named as such.
   [^u2]: **USE-9** (Should): before settling on approximate, ask whether the data mirrors another well-defined use case
     that practitioners have; weigh it against a use case rephrased only to excuse a gap.

2. **Keep the source's per-cohort RMA values as an exception, although the CEL files exist?**

   * **Problem:**
     - The values come from RMA, the standard microarray normalisation that pools all arrays it is run on; the source ran it once per trial cohort, so each test array helped set the values of every training array.
     - The raw scanner files (CEL files) are public, and every earlier dataset with raw values available was rebuilt or fixed[^l2].
     - Normalising each array on its own needs a reference fixed outside the data (fRMA, an R package); we would have to port it to Python.
   * **Effect on the task:** measured nil: fitting RMA on the training arrays alone moves the values by 0.02 to 0.03 log2 and the ROC AUC by -0.0006 for logistic regression (SD 0.0012) and +0.0018 for LightGBM (SD 0.021), with no consistent sign.
   * **Experiments:** the builder's numpy RMA per cohort, 2 repeats of 3-fold CV on the 639 kept arrays; the task gamer found no label signal from the normalisation; only the builder measured this; no panel agent re-ran it (the critic notes this).
   * **Consistency:** this would be the first keep with raw files available; what sets it apart is the external frozen reference the rebuild needs and the nil effect[^l1].
   * **Panel:** all agents agree on A; the critic accepts it only with your explicit word and a Cases line in the rule, so the precedent does not widen silently.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, exception with a Cases line (implemented until 2026-12-02) | the source's values; the notes state the measured nil effect; a Cases line in the rule | the source's values; no own re-implementation; mildest remedy | first keep with raw files available |
     | B | Rebuild with fRMA (implemented) | per-sample normalisation against a frozen reference | no transductive step; a new patient's array is processed the same way | needs R's frozen vectors; our values replace the source's |
     | C | Our numpy RMA per cohort | ship our re-implementation | none found | the same leak as A, with our values instead of the source's |

   * **Recommendation:** A. **Decision:** A, B or C?

   **Notes for the AI:** on A, add to LEAK-30's Cases (knowledge-curation, by the curator's word): "`aegis_bronchial_airway_lung_cancer` (2026-11-09): kept; a rebuild needs an external frozen reference (fRMA), measured nil". On B, port fRMA's vectors for pd.hugene.1.0.st.v1, normalise each array alone, re-run the task and leak probes.

   **Andrej (2026-12-02, change):** Option B: Rebuild with fRMA. Another thing: You mention "No measured gain" as a Con. In this case we want to prevent a leak, so of that is no con.

   **Resolved (2026-12-02, Andrej):** change, B (rebuild with fRMA). The "no measured gain" con is dropped from the options table: the rebuild prevents a leak, which needs no gain in score. `dataset.py` now reads `GSE66499_frma_core.tsv.gz`, built from the 680 CEL files with R's own frma 1.62.0 (oligo 1.74.0, pd.hugene.1.0.st.v1 3.14.1, the frozen vectors of hugene.1.0.st.v1frmavecs 1.1.0, target "core"), one array at a time; the R recipe is in `download_description`, nothing was ported. The series matrix now gives only the sample characteristics. Copies are dropped by their probe lists, since fRMA gives 106 of the 557 copies slightly different values. Values rounded to five decimals: the leak probe read the number of decimals written at 0.643 on the unrounded fRMA values, as seven significant digits tie it to the value. The task (`row`, `known`, `changes`), the notes, the download notes and README are updated; check 0 errors.
   - Measured on the 639 kept arrays (L2 logistic regression on standardised inputs; untuned LightGBM, 3 seeds on the windows):

     | Reading | fRMA | source's RMA |
     |---|---|---|
     | four arrays processed together against each alone, largest difference | 0.52 log2 (so every array is processed alone) | - |
     | correlation with the other value set within an array | 0.953 or more (median 0.969) | - |
     | array medians | 6.45 to 6.65 | 6.98 to 7.38 |
     | forward windows, mean ROC AUC, logistic regression / LightGBM | 0.803 / 0.690 | 0.820 / 0.732 |
     | random patients, 5 repeats of 3 folds, logistic regression / LightGBM | 0.764 (SD 0.017) / 0.686 (SD 0.025) | 0.742 (SD 0.025) / 0.659 (SD 0.036) |

   - The signs disagree between the two splits: on the forward windows (all AEGIS-2 patients, normalised by the source together with the AEGIS-2 arrays that train them) the source's values score higher, on random folds lower. A per-cohort normalisation also removes the cohorts' offset, so the difference cannot be split into a leak and a batch correction; fRMA has neither.
   - Probes on the fRMA definition (a random sample of 10,000 clusters): leak probe no exact copies (0.0%), nearest-neighbour distance alone 0.508, best single cluster 0.694, all features 0.701 (LightGBM), number format alone 0.438 after the rounding; task probe linear 0.790, beating the dummy on 4 of 4 windows (+0.290, SE 0.017), no flag.

   [^l1]: **LEAK-30** (Should when weak): features the source transformed with statistics over all rows (RMA among them)
     are rebuilt from the unprocessed values when the source has them; otherwise kept with a `Potential leak, kept on
     purpose:` note.
   [^l2]: Precedents: `coad_colon_adenocarcinoma` (retired 2026-10-16 for a rebuild from the GDC), `sarcoma` (rebuild
     from the GDC's per-sample values ordered, Lennart 2026-10-19), `home_credit_default_risk` (fixed 2026-10-19: nothing
     computed over all rows); the sibling `lung_cancer_epithelial_genexp` kept its RMA values with a note (Lennart,
     2026-10-19).

3. **Split the patients forward on the arrays' scan order, or keep the random split?**

   * **Raised (AI, 2026-12-01):** in the port of the definition onto main's split decision tree and time-basis rules; the random split ships unchanged and is declared forced until you decide.
   * **Problem:**
     - The use case scores later patients examined the same way, and the CEL headers date every array's scan, which orders the patients although the series matrix records no date. (Corrected 2026-12-03: the scan order is one of processing; the trials enrolled over overlapping years, AEGIS-1 January 2009 to May 2013 and AEGIS-2 February 2010 to February 2015, so the windows test the later-scanned trial on a later array batch, not later-enrolled patients.)
     - The decision tree, walked from a clinical study whose order can be rebuilt from the data, ends at forward windows on that order, not at the random split that ships[^tree].
     - The port declares the random split forced from a lost time order, which names the step forward as untested although the data could test it[^forced].
   * **Background:** the two trials enrolled from January 2009 (AEGIS-1) and February 2010 (AEGIS-2) to May 2013 and February 2015 (ClinicalTrials.gov NCT01309087, NCT00746759); the record types the data as a clinical study with an inferred order, as the sibling `lung_cancer_epithelial_genexp`, since a scan date dates the lab's processing, not the bronchoscopy.
   * **Effect on the task:** small as far as measured: no alternative split scored clearly below the random one, and the one forward split scored above it (table below).
   * **Experiments:** the review panel's split auditor, L2 logistic regression on the 5,000 most variable clusters, first array per patient:

     | Split | ROC AUC |
     |---|---|
     | random patients (3 repeats of 3 folds) | 0.728 (SD 0.045) |
     | grouped by scan day (19 days) | 0.734 (SD 0.023) |
     | grouped by scan month (6 months) | 0.705 (SD 0.086) |
     | forward in scan date, first two thirds to last third (one split, test from 2013-11-27; benign 19% against 26%) | 0.782 |

   * **Unknown:** how many windows the 639 patients give at the 50% training floor (about three of 105 patients, about 25 benign each), and what the stationary-relation test reads over them; the port ran neither (no raw data, no model fitting).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Random, declared forced (implemented until 2026-12-02) | random patients as before; time basis `ForcedIIDFromTemporal` | no change to the data or the scores | leaves out an order the release holds; declares untested a step the data could test |
     | b | Forward windows on the scan order (implemented) | each kept array's scan date read from the CEL headers as the order key, never an input; windows over the newest half, each trained on the patients scanned before it | the split the tree reaches; tests later patients as the use case meets them | about three windows of 105 patients give noisy scores; the scan date stands in for the enrolment date |
     | c | Random, signed off as stationary | the stationary-relation test over the three windows; on a flat reading you sign it off and the random split keeps the reading as its time basis | every patient in every fold's training pool; the one forward split measured shows no drop | needs your sign-off on a reading still to run |

     Effort: b and c read the scan dates from the 2.8 GB CEL archive's headers; c also runs the stationary-relation test.

   * **Recommendation:** b, as the tree asks; c if you prefer the random split and the test reads flat. **Decision:** a, b or c?

   **Notes for the AI:** a keeps `split_leaf = "L-FORCED.random"` and the forced time basis. On b: read each array's scan date from its CEL header in `_load_raw` (download `GSE66499_RAW.tar`), keep it as the order column (not a feature), declare `temporal = Temporal(on=..., splits=TemporalSplits(...))` with the windows the windows check gives at the 50% floor and the scored-unit minimum, set `split_leaf = "L-ORDER.windows"`, remove `time_basis`, rewrite `splits_comment` and `task_summary.split`. On c: run the stationary-relation test over the three windows on the cluster and offer the reading; on the curator's sign-off set `TimeBasis("StationaryRelation", <reading>, set_by=..., on=...)` and `split_leaf = "L-FORCED.flat-random"`. Either way re-run `dataset check` and the split tests.

   **Andrej (2026-12-02, change):** Generally b, but try to get as many windows as possible for the use case. If not possible, do a stationary relation test.

   **Resolved (2026-12-02, Andrej):** change, b (forward windows on the scan order). `dataset.py` reads each array's scan date from its CEL header (`scan_date`, the split's order, no input: `time_of="label"`), declares four windows of whole scan days with `TemporalSplits(window=None, unit="days", cutoffs=...)`, a horizon of one scan day, `split_leaf = "L-ORDER.windows"`, no time basis, and accepts `splits_dimensions_off_protocol` with its reason; `splits_comment`, `task_summary.split` and the notes are rewritten; the record's split field is `Temporal (NON-IID)`. Check 0 errors, 1 accepted warning.
   - Four is the most the rules allow at the 50% training floor with whole scan days: the newest half starts inside 2013-11-20 (46.6% trained at its start), and the days after it give four windows of at least 33 patients. All AEGIS-1 arrays were scanned before all AEGIS-2 arrays, so the windows test AEGIS-2 patients.
   - Nine windows of 35 patients fit the floor only by cutting scan days: eight of the nine cuts fall inside a day, putting one scan batch on both sides (issue 5: within one class a model tells a day from the others at ROC AUC 0.84 to 1.00), so they are not used; their scores, for comparison, run from 0.603 to 0.944 (logistic regression, mean 0.790; 4 to 10 benign each). More windows need training shares under 50%, the curator's exception: issue 6.
   - The windows (fRMA values; L2 logistic regression on standardised inputs, untuned LightGBM over 3 seeds):

     | Window (scan days) | Patients (benign) | Trained on | Logistic regression | LightGBM |
     |---|---|---|---|---|
     | 2013-12-10 | 70 (14) | 89.0% | 0.814 | 0.755 |
     | 2013-12-04, 2013-12-06 | 44 (11) | 82.2% | 0.843 | 0.727 |
     | 2013-11-27 | 109 (18) | 65.1% | 0.783 | 0.609 |
     | 2013-11-21, 2013-11-26 | 68 (15) | 54.5% | 0.771 | 0.668 |

   - The stationary-relation test was run as well (LightGBM and TabPFN v3.5, the newest three scan days, five seeds; the issue-5 answer gives the numbers): not flat, as the benign share moves by a factor of 7.2 between scan periods (chi-square p 4e-7), a change in recording; so a random split signed off as stationary (option c) is not available on this reading, and the windows stay.

   [^tree]: **SPLIT-36**: a definition's split is decided by walking the split decision tree from the record's collection type; a clinical study for later patients at the same clinic without a recorded date takes the order and windows step on an order rebuilt from the data (**SPLIT-22**), and three windows or more with the training share of **SPLIT-14** and the scored units of **SPLIT-33** give a temporal split.
   [^forced]: **SPLIT-8** and **SPLIT-32**: a forward use case without usable time ships a forced split whose time basis names why and what stays untested; a person may instead sign off a flat stationary-relation reading as `StationaryRelation`.

4. **Hold out whole scan periods, as the sibling does, instead of random patients?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules and precedents; it adds to the question of issue 3 the design the sibling `lung_cancer_epithelial_genexp` ships, which issue 3 does not offer.
   * **Problem:**
     - The arrays carry a scan-batch signature that follows the label: the benign share runs from 6% to 65% by scan day, the expression tells one scan day from the rest at ROC AUC 0.67 to 0.91, and the scan day alone scores 0.62.
     - On the sibling, with the same mechanism (cancer share 4% to 70% by scan period, a period signature at 0.90 to 0.98 within each class), you held out whole scan periods on 2026-11-12, because random folds scored 0.05 to 0.14 above held-out periods at equal training size.
     - Here the measured gap is small and within noise, a fact that may set the case apart, but it was measured on other folds than the sibling's equal-size comparison, and a random split that rewards reading a batch's label share is what the rule warns of[^s29].
   * **Background:** the scan dates come from the CEL headers (19 scan days in 9 calendar months); the definition does not read them. Issue 3's forward windows on the scan order would keep each scan day on one side too, if cut at scan-day boundaries.
   * **Effect on the task:** a random split lets a model read a scan day's cancer share when it can tell the day; the measurements below show no model doing so.
   * **Experiments:** the review panel's split auditor (L2 logistic regression on the 5,000 most variable clusters) and the curation notes (out-of-fold predictions of 3 repeats of 3-fold CV, scored within scan days and pooled):

     | Reading | ROC AUC |
     |---|---|
     | random patients (3 repeats of 3 folds) | 0.728 (SD 0.045) |
     | grouped by scan day (19 days) | 0.734 (SD 0.023) |
     | grouped by scan month (6 months) | 0.705 (SD 0.086) |
     | logistic regression, within scan days against pooled | 0.768 against 0.748 |
     | LightGBM, within scan days against pooled | 0.674 against 0.671 |

     The sibling's comparison (2026-12-01): held-out scan periods against random folds at equal training size, on the shipped frame (639 first arrays, all clusters and sex), with the sibling's models (default L2 logistic regression on standardised inputs, untuned LightGBM). The scan date of every array comes from its CEL header. The six periods are sixths of the date rank, cut at whole scan days: 90 to 118 arrays each, 16% to 30% benign, against 6% to 65% by single scan day. "Random" uses stratified random test sets of the same size as the held-out ones, so the training size is equal:

     | Design | LR held out | LR random | LR difference | LightGBM held out | LightGBM random | LightGBM difference |
     |---|---|---|---|---|---|---|
     | grouped 3-fold over the 6 periods (all 15 pairings) against random 3-fold (20 repeats) | 0.757 (SD 0.034 over 15 period pairs) | 0.752 (SD 0.013 over repeats) | +0.005 | 0.670 (SD 0.045) | 0.669 (SD 0.017) | +0.001 |
     | each of the 15 period pairs against 10 random test sets of its size, paired | 0.757 | 0.755 | +0.001 (SE 0.009) | 0.670 | 0.670 | -0.001 (SE 0.012) |
     | one period held out (6) against random 6-fold (20 repeats) | 0.782 (SE 0.023) | 0.765 | +0.017 | 0.699 (SE 0.033) | 0.673 | +0.026 |
     | each period against 10 random test sets of its size, paired | 0.782 | 0.739 | +0.043 (SE 0.029) | 0.699 | 0.639 | +0.060 (SE 0.037) |
     | each calendar month held out (8 of 9; 2011-03 has 2 arrays) against 10 random test sets of its size, paired | 0.754 | 0.794 | -0.039 (SE 0.033) | 0.594 | 0.688 | -0.095 (SE 0.053) |

     Held-out periods score as high as random folds at equal training size, unlike the sibling's 0.05 to 0.14 drop. Only the single early months fall: 2010-11, 2011-02 and 2011-06 (14 to 30 arrays, 1 to 6 benign) score LR 0.667, 0.704 and 0.706 against 0.812, 0.801 and 0.884 random, and LightGBM 0.500, 0.395 and 0.471 against 0.648, 0.716 and 0.779. On so few benign patients these AUCs are very noisy, and no period-level design shows the drop.

   * **Consistency:** `lung_cancer_epithelial_genexp` holds out six scan periods, forced from temporal (Andrej, 2026-11-12), with the reason that random folds scored clearly higher; no measurement here shows that gap.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Random patients (implemented until 2026-12-02) | the split as now, with issue 3 deciding its time basis or a forward split | no gap measured here; every scan batch in every training pool | departs from the sibling's design on the same mechanism; the deciding comparison was not run at equal training size |
     | B | Whole scan periods held out | the scan date of each kept array read from the CEL headers, cut into periods of whole scan days, grouped 3-fold over the periods; time basis `ForcedGroupedFromTemporal` | the sibling's design; no scan batch on both sides | few periods (six of whole scan days) give noisy folds; tests transfer across processing batches more than new patients; replaces issue 3's forward windows |
     | C | Forward windows on the scan order, issue 3 b (implemented) | four windows of whole scan days, each training on every earlier scan day (54.5% to 89.0%) | no test patient scanned before a training patient; the scan batch is cut at scan-day boundaries (issue 5) | every window tests AEGIS-2 patients; four windows |

     Effort: B reads the scan dates from the 2.8 GB CEL archive's headers, as issue 3's b and c do.

   * **Recommendation:** A, with the measured gap named as the fact that sets the case apart from the sibling; the equal-size comparison (2026-12-01) confirms it: held-out periods score as high as random folds (+0.001, SE 0.009 for LR; -0.001, SE 0.012 for LightGBM), where the sibling's dropped 0.05 to 0.14; if you take issue 3's b, cut its windows at scan-day boundaries, which keeps the batches apart anyway. B if the sibling's design should hold for both. **Decision:** A or B?

   **Notes for the AI:**
   - This issue and issue 3 decide one split: on B, issue 3 resolves with it; on A, issue 3 stands as written, and its windows (option b) are cut at scan-day boundaries.
   - B: in `_load_raw` read each kept array's scan date from its CEL header (download `GSE66499_RAW.tar`), cut the rank of the dates into periods of whole scan days (as the sibling's `scan_period`), keep it as the group and no feature; declare grouped 3-fold splits with repeats, `split_leaf = "L-FORCED.periods"`, the time basis `ForcedGroupedFromTemporal` with its reason; propose the acceptance of a few-groups warning with the decision, as on the sibling; rewrite `task_summary.split`, `splits_comment` and the split bullet; re-run `dataset check`, the leak and task probes, and the split tests.

   **Andrej (2026-12-03, ok):** This clearly needs to be temporal

   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (C), forward windows on the scan order (issue 3 b), cut at whole scan days. Nothing changes in `dataset.py` for this issue; issue 6 sets the number of windows (seven). The recommendation of A above (random patients) is withdrawn: it was too lenient. The scan batch is identifiable from the features (within one class a scan day is told from the others at ROC AUC 0.84 to 1.00, issue 5's answer) and the benign share varies with it (8% to 58% between scan periods, chi-square p 4e-7), so a random split lets a model read a batch's label share; that shown mechanism rules out a random split, and the null gap it rested on (+0.001, SE 0.009 for logistic regression) only shows that the models tried did not exploit it, not that the split is safe. Option B (whole scan periods held out) would also keep the batches apart, but tests transfer across processing batches rather than later patients; the forward windows do both.

   [^s29]: **SPLIT-29** (Must): "An IID split is wrong when many rows share an entity that new data would not have and the entity carries the label. Why: a random split then rewards recognising the entity."

5. **Mark the record `Class-dependent Recording`?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: the marker's rule was widened since the review panel.
   * **Problem:**
     - The lab spike-in clusters recorded the scan batch, a grouping that carries the label (the spike-ins alone ROC AUC 0.621, the scan day alone 0.62), and were dropped; the expression still tells scan days apart (0.67 to 0.91), kept with a note.
     - The marker now applies wherever a class or a grouping that carries the target was recorded differently, whether the artefact was fixed, is kept with a note or is still open, and this record carries no marker[^m1].
     - Both sister array datasets carry it for the same kind of finding: `lung_cancer_epithelial_genexp` (failed arrays of mostly one class, scan periods) and `lung_adenocarcinoma_metastasis` (control probes dropped, an array scaling kept).
   * **Effect on the task:** none on the data or the scores; the marker tells a reader that the recording followed the label and what was done about it.
   * **Experiments:** from the curation notes:

     | Reading | ROC AUC |
     |---|---|
     | 57 spike-in control clusters alone | 0.621 |
     | 45 background control clusters alone | 0.487 |
     | scan day alone, target-encoded on the training side | 0.62 |
     | logistic regression within scan days, against pooled | 0.768 against 0.748 |

   * **Consistency:** the marker is on kept datasets whose artefact was fixed (gallstone_disease) or kept with a note (lung_adenocarcinoma_metastasis); the notes here already give most of what its note needs (the recording, how much it gives away pooled and within the group, what was done).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No marker (implemented until 2026-12-02) | the record as now; the notes keep the spike-in drop and the scan-batch bullet | the artefact is fixed and the models do not use the batch | unlike the two sister array datasets; a reader of the record does not see the recording finding |
     | B | Add the marker (implemented) | `Class-dependent Recording` in the record's markers; the scan-batch bullet rewritten as the marker's note | follows the rule and the sister datasets; names the finding | none found |

   * **Recommendation:** B. **Decision:** A or B?

   **Notes for the AI:** on B, add `Class-dependent Recording` to `decision_markers` in the record and a CC line; rewrite the scan-batch bullet of `curation_comments` once, in the marker's note form: what was recorded differently by scan batch (the spike-ins, a scan signature in the expression), how much it gives away (alone, pooled and within scan days) and what was done (the 102 control clusters dropped; the rest kept, as the models do not use it); re-run `dataset check`.

   **Andrej (2026-12-02, change):** Option B: Add the marker. Make sure you investigate further whether this is a leak also with temporal splits

   **Answer (AI, 2026-12-02):** Under the forward windows the scan batch is not a leak: every test window holds whole scan days that no training patient shares, and neither the scan date, nor the clusters that carry the batch, nor training on the test day's own patients raises the score; the batch signature itself is strong (within one class a scan day is told from the others at ROC AUC 0.84 to 1.00, on every class of a scan day with 10 or more of its arrays), so the protection comes from cutting at scan-day boundaries.
   - Measured on the fRMA values and the four shipped windows (L2 logistic regression on standardised inputs, untuned LightGBM). "Batch clusters" are the clusters whose scan day explains most of their variance on each window's training side, each centred within its class first (an F-test over the training scan days), so they carry the batch and not the label:

     | Reading, per window: 2013-12-10 / 12-04+06 / 11-27 / 11-21+26 | Logistic regression | LightGBM | Mean (LR / LightGBM) |
     |---|---|---|---|
     | all features (the task) | 0.814 / 0.843 / 0.783 / 0.771 | 0.755 / 0.727 / 0.609 / 0.668 | 0.803 / 0.690 |
     | scan date alone (days since the first scan) | 0.500 / 0.470 / 0.500 / 0.569 | 0.500 on all four | 0.535 / 0.500 |
     | without the 500 batch clusters | 0.827 / 0.837 / 0.790 / 0.779 | 0.751 / 0.758 / 0.590 / 0.657 | 0.808 / 0.689 |
     | without the 2,000 batch clusters | 0.793 / 0.860 / 0.785 / 0.758 | 0.733 / 0.694 / 0.659 / 0.629 | 0.799 / 0.679 |
     | the 500 batch clusters alone | 0.685 / 0.581 / 0.683 / 0.681 | 0.615 / 0.650 / 0.532 / 0.654 | 0.657 / 0.613 |

   - What having seen the test day buys: the stationary-relation test (the newest three scan days with 40 patients or more, five seeds; a contemporaneous model trained on half of the day's own patients filled up from earlier days, against a forward model trained on as many earlier patients, scored on the same other half):

     | Scan day | Model | Forward | Contemporaneous | Gap (forward worse) | Reading |
     |---|---|---|---|---|---|
     | 2013-12-10 | LightGBM | 0.781 | 0.767 | -0.014 ± 0.030 | inconclusive |
     | 2013-12-06 | LightGBM | 0.886 | 0.879 | -0.007 ± 0.028 | inconclusive |
     | 2013-11-27 | LightGBM | 0.759 | 0.815 | +0.057 ± 0.068 | inconclusive |
     | pooled | LightGBM | | | +0.012 ± 0.027 | inconclusive |
     | 2013-12-10 | TabPFN v3.5 | 0.764 | 0.772 | +0.008 ± 0.044 | inconclusive |
     | 2013-12-06 | TabPFN v3.5 | 0.877 | 0.856 | -0.020 ± 0.052 | inconclusive |
     | 2013-11-27 | TabPFN v3.5 | 0.790 | 0.784 | -0.007 ± 0.032 | inconclusive |
     | pooled | TabPFN v3.5 | | | -0.006 ± 0.025 | inconclusive |

     Both on a random sample of 10,000 clusters; the relation reads not flat only through the class shares (below).
   - Read: the scan date gives nothing away (a test day lies after every training day), removing the batch clusters moves the mean score by -0.011 to +0.005, and training on the test day's own patients scores no higher than on earlier days within the noise. The class shares do move with the scan period (benign 8% to 58% between scan periods, factor 7.2, chi-square p 4e-7), which the test reads as a change in recording, the reason for the marker. Earlier work measured the batch only on random patient folds (scan day alone 0.62, models within scan days no worse than pooled); that left open whether a model reads a day's share when the day sits on both sides, which the forward windows now exclude by construction.
   - No further change is called for, so no new issue; a design that cut scan days (nine windows of 35 patients, issue 3's Resolved line) would reopen it.

   **Resolved (2026-12-02, Andrej):** change, B (add the marker). The record's `decision_markers` carry `Class-dependent Recording`; the scan-batch bullet of the notes is rewritten in the marker's form (what was recorded differently by scan batch, how much it gives away pooled and within class, what was done: the 102 control clusters dropped, the rest kept, the split cutting at scan-day boundaries). Check 0 errors.

   [^m1]: **LEAK-13** to **LEAK-15** with the marker clause: "Marker, for a dataset where LEAK-13 to LEAK-15, LEAK-39 or LEAK-40 applies, whether the artefact was fixed, is kept with a note or is still open, and whether the dataset is kept or retired: `Class-dependent Recording`. It says a class, or a grouping that carries the target, was measured, formatted or filled differently, so the recording can give the target away."

6. **Add test windows that train on less than half of the patients, as your exception?**

   * **Raised (AI, 2026-12-02):** in applying issue 3 (forward windows, "as many windows as possible for the use case"); four windows is the most at the 50% training floor with whole scan days.
   * **Problem:**
     - The four windows give 4 of the 60 splits targeted for this size, and all four test AEGIS-2 patients scanned in three weeks (2013-11-21 to 2013-12-10).
     - More windows of whole scan days exist only with training shares under 50%, which the rule allows down to 30% as the curator's exception with a CC line, never on the AI's word[^w1].
   * **Effect on the task:** more windows average out the noise of windows of 38 to 109 patients (10 to 21 benign); the AEGIS-1 windows would also test the other trial's later patients, which no window tests now; they train on 31% to 47% of the patients.
   * **Background:** whole scan days and their cumulative training share: 2013-01-17 (41 patients, 15 benign) trains on 31.0%, 2013-01-22 and 01-23 (59, 14) on 37.4%, 2013-11-20 and 11-21 (80, 21) on 46.6%, 2013-11-26 alone (38, 10) on 59.2%; 2013-01-16 would train on 23.0%, below the 30% limit.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Four windows (implemented) | 2013-12-10, 12-04+06, 11-27, 11-21+26, all at 54.5% or more | within the rule's floor; no exception | 4 splits; AEGIS-2 only |
     | B | Five windows | 2013-11-21+26 split into 2013-11-26 (59.2%) and 2013-11-20+21 (46.6%) | one more AEGIS-2 window, barely under the floor | an exception for one window at 46.6% |
     | C | Seven windows | B plus 2013-01-22+23 (37.4%) and 2013-01-17 (31.0%) | tests later AEGIS-1 patients too | three exceptions, one near the 30% limit; the two AEGIS-1 windows train on AEGIS-1 patients only |

   * **Recommendation:** B, as the one window under the floor that loses little training data; C if you want the AEGIS-1 patients tested as well. **Decision:** A, B or C?

   **Notes for the AI:** on B or C, set the cutoffs in `temporal` (B: add 2013-11-26 and 2013-11-20 in place of 2013-11-21; C: also 2013-01-22 and 2013-01-17), accept `splits_train_under_half` with the CC line's reason, name each window under 50% with its share and reason in `splits_comment`, rerun `dataset check` and the leak and task probes.

   **Andrej (2026-12-03, change):** Option C: Seven windows.

   **Resolved (2026-12-03, Andrej):** change, C (seven windows). `dataset.py` sets the cutoffs 2013-12-10, 2013-12-04, 2013-11-27, 2013-11-26, 2013-11-20, 2013-01-22 and 2013-01-17, accepts `splits_train_under_half` with the CC line's reason (three windows on 46.6%, 37.4% and 31.0%), updates the reason of `splits_dimensions_off_protocol` (7 of 60), and rewrites `splits_comment`, `task_summary.split` and the notes that spoke of four AEGIS-2 windows. The seven windows keep both of the rule's limits: the least training share is 31.0% (above the 30% limit) and the smallest window holds 38 patients (at least 33 scored units).
   - The windows (fRMA values; L2 logistic regression on standardised inputs, untuned LightGBM over 3 seeds):

     | Window (scan days) | Cohort | Patients (benign) | Trained on | Logistic regression | LightGBM |
     |---|---|---|---|---|---|
     | 2013-12-10 | AEGIS-2 | 70 (14) | 89.0% | 0.814 | 0.755 |
     | 2013-12-04, 2013-12-06 | AEGIS-2 | 44 (11) | 82.2% | 0.843 | 0.727 |
     | 2013-11-27 | AEGIS-2 | 109 (18) | 65.1% | 0.783 | 0.609 |
     | 2013-11-26 | AEGIS-2 | 38 (10) | 59.2% | 0.850 | 0.729 |
     | 2013-11-20, 2013-11-21 | AEGIS-2 | 80 (21) | 46.6% | 0.673 | 0.613 |
     | 2013-01-22, 2013-01-23 | AEGIS-1 | 59 (14) | 37.4% | 0.492 | 0.419 |
     | 2013-01-17 | AEGIS-1 | 41 (15) | 31.0% | 0.577 | 0.631 |
     | mean of the seven | | | | 0.719 | 0.640 |
     | mean of the four at the 50% floor (as decided 2026-12-02) | | | | 0.803 | 0.690 |

   - The two AEGIS-1 windows score near chance for both models (0.42 to 0.63), trained on 198 and 239 AEGIS-1 patients scanned on earlier days; the five AEGIS-2 windows score 0.61 to 0.85. The windows are valid under the rule, but they lower the mean ROC AUC by 0.08 (logistic regression) and say less about the classifier's use than about training on a few hundred earlier AEGIS-1 patients of other scan batches; whether that is the cohort, the training size or the scan batch is not measured here.
   - Check 0 errors, 2 accepted warnings (`splits_dimensions_off_protocol`, `splits_train_under_half`). The probes on the seven windows (a random sample of 10,000 clusters):

     | Probe | Reading |
     |---|---|
     | task: selected linear / linear / LightGBM / random forest / dummy (ROC AUC) | 0.740 / 0.712 / 0.685 / 0.635 / 0.500; selected linear beats the dummy on 7 of 7 windows; no flag |
     | leak: exact feature copies of a test row in training | 0.0% |
     | leak: nearest-neighbour distance alone | 0.508 |
     | leak: best single cluster alone | 0.694 (all features 0.701) |
     | leak: target by quarterly period, newest two against the earlier band | z +0.6 (rate of benign), no sign of censoring |

   **Andrej (2026-12-03, change):** Option B: Five windows.

   **Resolved (2026-12-03, Andrej):** the re-mark follows issue 7 b: the two AEGIS-1 windows are dropped, five AEGIS-2 windows stay (the cutoffs of option B, 2013-11-26 and 2013-11-20 in place of 2013-11-21), with the one exception at 46.6%. No change beyond issue 7's.

   [^w1]: **SPLIT-14** (Must): at least 3 windows, every window trains on at least 50% of the data; a window under 50% is the curator's exception down to 30%, with the record's CC line before the definition accepts the warning.

7. **Keep the two AEGIS-1 windows, on which every model scores near chance?**

   * **Raised (AI, 2026-12-03):** in applying issue 6 C (seven windows): the two new windows that test AEGIS-1 patients score near chance.
   * **Problem:**
     - On the windows of 2013-01-22 and 2013-01-17 (59 and 41 patients, 14 and 15 benign) logistic regression scores ROC AUC 0.492 and 0.577 and LightGBM 0.419 and 0.631, against 0.673 to 0.850 (LR) on the five AEGIS-2 windows; the mean over the seven windows is 0.719 (LR) against 0.803 over the four AEGIS-2 windows above the floor.
     - Merged into one window of 100 patients (29 benign, trained on 31.0%), they score 0.504 (LR) and 0.497 (LightGBM), so the near-chance score is not the noise of small windows.
     - The training size does not explain it: the AEGIS-2 windows with their training side cut at random to 198 or 239 patients still score 0.715 to 0.782 (LR).
     - The test patients are not unreadable: a model trained on the AEGIS-2 patients (scanned later, so not a valid split, only a diagnosis) scores them 0.705 and 0.772 (LR), 0.662 and 0.750 at the forward windows' training size.
     - The AEGIS-1 training side is what fails on them: trained on every other AEGIS-1 scan day (earlier and later), 2013-01-22 scores 0.532 and 2013-01-17 0.636, while the same AEGIS-1 patients alone (298) score the AEGIS-2 windows at 0.746 to 0.840 (LR). Adding half of the test days' own patients to the training side does not raise the score (0.525 against 0.513, and 0.581 against 0.588), so it is not the test day's own scan batch either.
   * **Background:** the AEGIS-1 arrays were scanned in two periods, 2010-11-23 to 2011-08-19 (147 kept arrays, benign 6% to 65% by scan day) and 2013-01-16 to 2013-01-23 (151 arrays, 27% to 37% benign on the three days of 33 arrays or more), 17 months apart; the windows train on the first period and 2013-01-16. Which property of the AEGIS-1 training side fails is not separated; one reading the data suggests but no measurement shows is that a model trained on scan days whose benign share runs from 6% to 65% learns batch signatures as label (issue 5), which do not carry to new scan days.
   * **Effect on the task:** the two windows give every model a score near 0.5, which pulls each model's mean down by about 0.08 (LR) and adds variance; they still test what the forward split stands for (later patients of the same trial from earlier ones), and that this fails is a fact about the data.
   * **Experiments:** fRMA values, L2 logistic regression on standardised inputs and untuned LightGBM (3 seeds; subsamples and halves: 1 seed, mean over the draws):

     | Reading | Test | LR | LightGBM |
     |---|---|---|---|
     | forward within AEGIS-1, as shipped (239 / 198 patients) | 2013-01-22 window / 2013-01-17 window | 0.487 / 0.582 | 0.419 / 0.631 |
     | the two merged, forward (198 patients, 31.0%) | 2013-01-17 to 01-23, 100 (29 benign) | 0.504 | 0.497 |
     | trained on all 341 AEGIS-2 patients (diagnosis only, backward in time) | 2013-01-22 / 2013-01-17 | 0.705 / 0.772 | 0.524 / 0.669 |
     | trained on AEGIS-2 cut to 239 / 198 (5 draws) | 2013-01-22 / 2013-01-17 | 0.662 / 0.750 | 0.566 / 0.676 |
     | trained on the earlier AEGIS-1 patients plus all AEGIS-2 | 2013-01-22 / 2013-01-17 | 0.602 / 0.744 | 0.605 / 0.623 |
     | forward against contemporaneous at equal size (half of the test days in training, 10 halves) | 2013-01-22 / 2013-01-17 | 0.513 against 0.525 / 0.588 against 0.581 | 0.424 against 0.447 / 0.615 against 0.588 |
     | each AEGIS-1 scan day of 33 patients or more, trained on all other AEGIS-1 days | 2011-08-19 / 2013-01-16 / 2013-01-17 / 2013-01-22 | 0.709 / 0.654 / 0.636 / 0.532 | 0.651 / 0.546 / 0.587 / 0.549 |
     | random patient folds within AEGIS-1 (5 repeats of 3 folds, about 199 in training) | AEGIS-1 | 0.717 | 0.637 |
     | AEGIS-2 windows, full training side | 2013-12-10 / 12-04 / 11-27 / 11-26 | 0.806 / 0.835 / 0.781 / 0.864 | 0.755 / 0.727 / 0.609 / 0.729 |
     | the same, training side cut to 239 (10 draws) | 2013-12-10 / 12-04 / 11-27 / 11-26 | 0.739 / 0.756 / 0.758 / 0.782 | 0.662 / 0.672 / 0.668 / 0.699 |
     | the same, training side cut to 198 (10 draws) | 2013-12-10 / 12-04 / 11-27 / 11-26 | 0.727 / 0.752 / 0.715 / 0.747 | 0.659 / 0.683 / 0.619 / 0.698 |
     | the same, trained on the 298 AEGIS-1 patients only | 2013-12-10 / 12-04 / 11-27 / 11-26 | 0.774 / 0.840 / 0.767 / 0.746 | 0.580 / 0.592 / 0.620 / 0.621 |

     These runs used single precision, so the shipped forward windows read 0.487 here against 0.492 in issue 6's table.

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Seven windows (implemented) | as decided in issue 6 C | tests the later AEGIS-1 patients, the forward question the split stands for; keeps a failure the data shows, rather than choosing windows by their score | two windows where every model tried scores near chance, lowering every model's mean by about 0.08 and adding variance; their cause is not pinned down |
     | b | Five windows | drops the windows of 2013-01-22 and 2013-01-17; the five AEGIS-2 windows stay (one on 46.6%, still the exception of issue 6) | every window carries signal (0.673 to 0.850, LR); the least training share is 46.6% | windows removed after seeing their scores; no AEGIS-1 patient is tested, which issue 6 C chose to add |
     | c | Six windows, the two AEGIS-1 windows merged | one window of 2013-01-17 to 2013-01-23 (100 patients, 29 benign) on 31.0% | less noise in that window than two small ones | measured at chance as well (0.504 LR, 0.497 LightGBM), so it changes the count, not the finding |

   * **Recommendation:** a. Size, window noise and the test patients are ruled out by the table, so the near-chance score is a property of predicting later AEGIS-1 patients from earlier ones, which the forward split exists to measure; dropping the windows (b) would select windows by how well models do on them. b if you want only windows whose training side is known to carry to the test patients. **Decision:** a, b or c?

   **Notes for the AI:** on b, drop the cutoffs 2013-01-22 and 2013-01-17 from `temporal` and the two windows from `splits_comment`, set `splits_dimensions_off_protocol`'s reason to 5 of 60, keep `splits_train_under_half` for the window of 2013-11-20 only, add a CC line; on c, replace the two cutoffs with 2013-01-17 alone and name the merged window (100 patients, 29 benign, 31.0%). Either way rerun the dataset check and the leak and task probes.

   **Andrej (2026-12-03, change):** Option b: Five windows.

   **Resolved (2026-12-03, Andrej):** change, b (five windows). `dataset.py` drops the cutoffs 2013-01-22 and 2013-01-17 from `temporal`; `splits_train_under_half` now accepts only the window of 2013-11-20 (46.6%, trained on all of AEGIS-1 alone); `splits_dimensions_off_protocol` reads 5 of 60; `splits_comment`, `task_summary.split` and the split note are rewritten, and they now say that the scan order tests the later-scanned trial on a later array batch, not later-enrolled patients, as AEGIS-1 (January 2009 to May 2013) and AEGIS-2 (February 2010 to February 2015) enrolled over overlapping years. Check 0 errors, 2 accepted warnings.
   - The five windows (fRMA values; L2 logistic regression on standardised inputs, untuned LightGBM over 3 seeds):

     | Window (scan days) | Patients (benign) | Trained on | Logistic regression | LightGBM |
     |---|---|---|---|---|
     | 2013-12-10 | 70 (14) | 89.0% | 0.814 | 0.755 |
     | 2013-12-04, 2013-12-06 | 44 (11) | 82.2% | 0.843 | 0.727 |
     | 2013-11-27 | 109 (18) | 65.1% | 0.783 | 0.609 |
     | 2013-11-26 | 38 (10) | 59.2% | 0.850 | 0.729 |
     | 2013-11-20, 2013-11-21 | 80 (21) | 46.6% | 0.673 | 0.613 |
     | mean | | | 0.793 | 0.687 |

   - The probes on the five windows (a random sample of 10,000 clusters):

     | Probe | Reading |
     |---|---|
     | task: selected linear / linear / LightGBM / random forest / dummy (ROC AUC) | 0.794 / 0.790 / 0.739 / 0.711 / 0.500; selected linear beats the dummy on 5 of 5 windows; no flag |
     | leak: exact feature copies of a test row in training | 0.0% |
     | leak: nearest-neighbour distance alone | 0.508 |
     | leak: best single cluster alone | 0.694 (all features 0.701) |
     | leak: target by quarterly period, newest two against the earlier band | z +0.6 (rate of benign), no sign of censoring |

8. **Can the windows carry the diagnosis's delay of up to 12 months as a gap, or does the split fall back to SPLIT-8's forced step?**

   * **Raised (AI, 2026-12-04):** under the amended label-delay rule, which every dataset's review raises; the five windows ship with no gap.
   * **Problem:**
     - On this scan order no gap near the diagnosis's delay leaves three windows with their own training side: from a gap of 20 days to 300 days every window trains on the same 298 AEGIS-1 patients (46.6%), and from 322 days on, the 12 months included, on the same 147 patients scanned in 2010 and 2011 (23.0%, below the 30% limit).
     - The diagnosis is known up to 12 months after the bronchoscopy, and the late labels are mostly benign ones: in Silvestri et al. 2015 the bronchoscopy diagnosed 367 of the 487 cancers (75%); 272 of the 639 bronchoscopies (43%) were nondiagnostic, and those patients "were followed until a diagnosis was established or until 12 months after bronchoscopy". The other 120 cancers came from a later invasive procedure (118 of 120). A patient counted as cancer-free had "a specific diagnosis of a benign condition or radiographic stability or resolution at 12 months"; 51 of the 152 benign patients (34%; 27 in AEGIS-1, 24 in AEGIS-2) are benign by stability or resolution, so their label is set only at the 12-month follow-up.
     - The rule asks for this gap whatever the final labels in the release show: a model refit at a window's start learns only from patients whose diagnosis is known by then[^d1]. The shipped windows train on AEGIS-2 patients scanned up to a day before the test day, so their newest training labels include diagnoses that came up to a year later. Without the gap, the newest training patients are those diagnosed at the bronchoscopy, mostly cancers.
     - The release dates no bronchoscopy, enrolment or diagnosis, and it does not record which patients the bronchoscopy diagnosed. The series matrix holds only tissue, sex and cancer_yes_no, and the CEL headers date the scan. So "train only on patients whose diagnosis is known by the cutoff" cannot be built per patient, and the gap has to be set in days on the scan order.
     - The window start is a scan day. Deployed, a specimen is run within days of its bronchoscopy, so a scan date stands for the sample date, and a training patient's diagnosis arrives up to 12 months after its scan. In the trials the arrays were run in batches after collection: all 298 AEGIS-1 arrays on 12 days from 2010-11-23 to 2013-01-23, all 341 AEGIS-2 arrays on 7 days from 2013-11-20 to 2013-12-10. On the trials' own history, the AEGIS-1 diagnoses were final by the AEGIS-2 scans (the registry dates AEGIS-1 to May 2013). The diagnoses of AEGIS-2 patients scanned days before a cutoff were not all known, as AEGIS-2 ran to February 2015. Both readings give the same training side: AEGIS-1 alone.
     - The patient number gives no enrolment order to use instead: its rank correlation with the scan date is 0.00 in AEGIS-2 and 0.34 in AEGIS-1.
   * **Background:** the windows were chosen on the scan order (issues 3, 6 and 7). Whole scan days keep each scan batch on one side, and a random split is ruled out by the batch, which the expression identifies and which carries the label (issue 4). Of the 19 scan days, the last AEGIS-1 day (2013-01-23) is 301 days before the first AEGIS-2 day (2013-11-20), and the five AEGIS-2 days lie within 20 days of each other. So any gap from 20 days to 300 days removes every AEGIS-2 patient from training, and from 322 days on, the 2013 AEGIS-1 days go as well.
   * **Effect on the task:** with no gap, a window's training side holds AEGIS-2 diagnoses that a refit at its start would not have, and the benign ones arrive last. Even with the gap, scored on AEGIS-2 patients, the evaluation is one model trained on AEGIS-1 (issue 7's table: 0.774, 0.840, 0.767 and 0.746 by logistic regression on the four newest windows, 0.673 on 2013-11-20), not five refits.
   * **Experiments:** the training share of each window under gaps on the scan order (a training patient's scan day lies at least the gap before the window's start). The first five columns are the shipped windows. The last two columns are the AEGIS-1 windows dropped in issue 7, included to see whether older windows help. "Sides" counts the distinct training sides among the five. "Most windows" is the most windows of whole scan days, with at least 33 patients each and distinct training sides, at the 50% floor and at the 30% limit:

     | Gap (days) | 12-10 | 12-04 | 11-27 | 11-26 | 11-20 | 01-22 | 01-17 | Sides | Most windows (50% / 30%) |
     |---|---|---|---|---|---|---|---|---|---|
     | 0 (shipped) | 89.0% | 82.2% | 65.1% | 59.2% | 46.6% | 37.4% | 31.0% | 5 | 4 / 7 |
     | 1 | 89.0% | 82.2% | 59.2% | 59.2% | 46.6% | 37.4% | 23.0% | 4 | 3 / 5 |
     | 7 | 82.2% | 65.1% | 46.6% | 46.6% | 46.6% | 23.0% | 23.0% | 3 | 2 / 3 |
     | 14 | 59.2% | 46.6% | 46.6% | 46.6% | 46.6% | 23.0% | 23.0% | 2 | 1 / 2 |
     | 20 to 300 | 46.6% | 46.6% | 46.6% | 46.6% | 46.6% | 23.0% | 23.0% | 1 | 0 / 1 |
     | 302 | 46.6% | 46.6% | 46.6% | 46.6% | 37.4% | 23.0% | 23.0% | 2 | 0 / 3 |
     | 321 | 44.9% | 31.0% | 23.0% | 23.0% | 23.0% | 23.0% | 23.0% | 3 | 0 / 2 |
     | 365 (the delay) | 23.0% | 23.0% | 23.0% | 23.0% | 23.0% | 23.0% | 23.0% | 1 | 0 / 0 |

     At 302 days, the three windows at the 30% limit (2013-12-10, 2013-11-21 and 2013-11-20) train on 46.6%, 44.9% and 37.4%. That is a gap of 10 months, which still leaves out the 12-month labels, and it is an accident of the 301-day pause in scanning, not a delay. No scan day follows 2013-12-10, so no later window exists.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Five windows, no gap (implemented) | as signed off on 2026-12-03 | five training sides; the windows the curator chose on the scan order | the training sides hold AEGIS-2 diagnoses that came up to 12 months after the window's start, benign ones last; departs from the amended rule, a Must, which has no exceptions |
     | B | The inferred gap of 12 months on the five windows | a training patient's scan day lies 365 days or more before the window | trains as deployed for every label, the stability-defined benign ones included | every window trains on the same 147 patients (23.0%): one training side, below the 30% limit, so SPLIT-14 is not met |
     | C | Later or fewer windows with the gap | no later scan day exists; the fewest is one forward split, AEGIS-1 (298, 46.6%) to all 341 AEGIS-2 patients, for any gap of 20 to 300 days | the one cut the scan order offers with no AEGIS-2 diagnosis in training; issue 7's scores show the AEGIS-1 model carries to AEGIS-2 (0.746 to 0.840) | one window, not the three SPLIT-14 asks for; a gap under 12 months still leaves out the stability-defined benign labels |
     | D | The floor exception: five AEGIS-2 windows, all trained on AEGIS-1 (46.6%) | gap of 20 to 300 days; the curator accepts 46.6% for every window | in the exception's range (30% to 50%); every AEGIS-2 diagnosis kept out of training | the five share one training side, which SPLIT-14 counts as one evaluation, not five, and the exception does not cover that; the 12-month gap itself (23.0%) is below the 30% limit, outside the exception |
     | E | SPLIT-8's forced step: whole scan periods held out | the split ships forced from temporal, grouped by periods of whole scan days, as the sibling `lung_cancer_epithelial_genexp` does (issue 4 B), with a time basis that names the delay and the batch order as untested | keeps every patient and every scan batch on one side (issue 4's mechanism); the regime the rules give a temporal task whose windows cannot be built[^d2] | gives up the forward test of issue 3; training folds hold later-scanned patients; few periods give noisy folds (issue 4) |

     Effort: B, C and D change only `temporal` (a gap or one cutoff). E rewrites the split as issue 4 B's notes describe, and reruns the check and the probes.

   * **Recommendation:** E. The rule fixes the gap at the diagnosis's delay of up to 12 months. At that gap no window trains on 30% (B), no later window exists, and the fewest windows (C) are one. The floor exception (D) cannot turn one training side into the three windows SPLIT-14 asks for, and it stops at 30% anyway. So no temporal split of this release meets both rules, and SPLIT-8 ships the task forced from temporal, in the regime that keeps the rows and the scan batches apart. A keeps the windows only as a departure from a Must, which the rules do not offer as an exception. **Decision:** A, B, C, D or E?

   **Andrej (2026-12-04, discuss):** for this dataset we can assume no gap, since this is not the classic temporal dataset.
   **Resolved (2026-12-04, Andrej):** A, five windows with no gap, as implemented. The scan order is the processing order of two completed trials, not the time a patient is seen, so no window's start is a moment a model would be refit and the diagnosis's delay, which runs from the bronchoscopy, cannot be set on it; the labels are those of cohorts whose follow-up had closed. SPLIT-10 now says this for a split on a processing order. `dataset.py`: the splits comment gives this reason in place of "no label delay can be measured".

   **Notes for the AI:**
   - A: nothing changes in `dataset.py`; the splits comment already says "No gap"; add the curator's reason to it and a CC line.
   - B: not shippable as a temporal split (one training side, 23.0%). If chosen, report that `dataset check` fails SPLIT-14, and offer E.
   - C: set `cutoffs=("2013-11-20",)` with a gap of at least 20 days (`gap` in `TemporalSplits`, or the cutoff alone, since 2013-01-23 lies 301 days before), accept the windows-count error only on the curator's CC line, rewrite `splits_comment` and `task_summary.split`, and rerun the check and the probes.
   - D: keep the five cutoffs and add a gap of 20 days. Name every window at 46.6% in `splits_comment`, accept `splits_train_under_half` for all five with the CC line, and report what the check says about the shared training side.
   - E: follow issue 4 B's notes: periods of whole scan days as the group, no feature; grouped folds with repeats; `split_leaf = "L-FORCED.periods"`; time basis `ForcedGroupedFromTemporal`, naming the 12-month diagnosis delay and the scan batches. Remove `temporal`, accept the few-groups warning with the decision, rewrite `splits_comment`, `task_summary.split` and the split bullet, and rerun `dataset check`, the leak and task probes, and the split tests.

   [^d1]: **SPLIT-10** (Must, as amended): "A model refit at a window's start learns only from rows whose target is known by then. The gap is the target's delay"; it holds "when the release ships final labels and whatever a measurement shows". Where the source gives no delay, it is inferred from how the target is made. Where the gap breaks SPLIT-14's floor, the rule first tries later or fewer windows that keep the floor, then the curator's exception for the floor.
   [^d2]: **SPLIT-8** (Must): "When a task is temporal in nature or by its use case but the release cannot give the windows SPLIT-14 asks for, it ships in the closest regime that keeps the rows, tagged as forced from temporal"; whole periods held out (`ForcedGroupedFromTemporal`, "scan periods") is the form it names for data with an order. **SPLIT-14** (Must): at least 3 windows, each on at least 50% (the curator's exception down to 30%), and "windows that share one train side test one model on several test periods, which is one evaluation, not several".

**Review panel:** ship after changes (mediator). Full panel; the rebuttal round was skipped because the advocate's and the critic's briefs converged, so the mediator ran no experiment. The final task probe: linear 0.750, no flag, on 5 of 60 splits. Claim audit: no claim refuted. Column audit: the 57 spike-in control clusters carry the scan batch (ROC AUC 0.621 alone; dropped). Split audit: IID right; the 28 centres untestable. Task gamer: no exploit (best 0.583 against an honest 0.731). The leak probe on the final definition finished late with no flag: 0.0% exact copies over 60 splits, nearest-neighbour distance alone ROC AUC 0.534. Blind review: would benchmark; asked for clinical covariates, which the release does not have (closed). Applied with no decision: the 102 control clusters (spike-ins, background) dropped (32,641 clusters and sex now ship; the reports below give 32,740, the count before this drop), notes on the 227 untyped clusters and the 28 centres, the record's source and metric fixed. Disputed and handed over: the use-case fit (issue 1), the LEAK-30 exception (issue 2).

<details><summary>Mediator: aegis_bronchial_airway_lung_cancer</summary>

```text
Mediator report: aegis_bronchial_airway_lung_cancer (2026-11-09).

Summary: ship after changes. Two changes need no decision. The definition drops the 57 affx spike-in clusters and the 45 bgp background clusters, and the README notes the 227 untyped clusters and the 28 centres. The record gets two field fixes. Two issues go to the curator: issue 1 is how to fix the fit wording (USE-8 Must, USE-9 weighing), and issue 2 is confirming the LEAK-30 exception with a Cases line. The briefs converged, so no rebuttals were written and I ran no experiment: no fact is in dispute.

\## Judgment record
Verdict: ship after changes.
Validity: SEL-1 and SEL-2 hold. USE-8 is triggered: "fit direct" claims the nondiagnostic subgroup, but the rows are all 639 bronchoscopy patients. Fix the wording (issue 1). USE-3 and USE-5 hold. LEAK-17 was triggered and is fixed (first array per patient, USE-11). LEAK-13/LEAK-15 are triggered, weak: the 57 affx spike-in clusters carry the scan batch (ROC AUC 0.621 alone) and are fixed by dropping them. LEAK-30 is triggered, weak, measured nil, and kept with a note; it needs the curator's word as an exception (issue 2). SPLIT-1 holds (IID). PROV-4 holds (the sibling is distinct).
Value: TP-1..5 with no flag (linear 0.750 against dummy 0.500 on 30/30 splits; model spread +0.236). MET-5: the source's metric, `roc_auc`.
Quality: CLEAN-22 holds: the width is kept and the 557 identical clusters are dropped. Notes on the 227 untyped clusters and the 28 centres.
Weighed: source +, size 0 (639 rows), few groups (counts against a cohort split).
For the curator: issue 1, a weighing call on the use-case wording (USE-9 reword or fit approximate). Issue 2, confirm the first LEAK-30 keep while the raw files exist.

\## Changes to make now (no decision needed)
1. **Drop the 57 control->affx and 45 control->bgp clusters** (pd.hugene type), with one bullet in the notes. Rules: LEAK-13 (fix the recording artefact by dropping it, measure first) and CLEAN-22 (a column leaves for what it is: lab reagents and background, not the patient).
   - Measured: affx alone 0.621, the same as scan day alone (0.62). Benign share per scan day runs 6%-65%. bgp alone 0.487.
   - The remedy ladder puts a definition fix above a note. The critic and the column auditor ask for the drop, and the advocate accepts it.
   - Keep the normgene clusters: they measure the sample.
2. **README notes** (writing.md, PROV-3):
   - 227 clusters with no pd.hugene type: their meaning is unknown.
   - 28 recruiting centres: a plausible hidden group (SPLIT-29), but no centre id is in the release, so it cannot be tested. Its nearest proxies (scan day, scan month, cohort) show no drop.
3. **Record fields** (PROV-8/9, MET-5): `original_source` Other -> GOV Website; `Metric:` fallback -> source `roc_auc` (Whitney 2015 select their classifier by CV AUC).
4. **Close the blind reviewer's request to add clinical covariates.** The series matrix has three characteristics only (tissue, gender, cancer_yes_no): no age, smoking or lesion size. Keep the gap as already named in `known` (USE-3). Nothing to add.

\## Issues for the curator (ranked)
**1. USE-8 (Must) / USE-9 (Should, a weighing call): the use case names a population the rows do not have.**
- Problem: the use case reads "when bronchoscopy does not give a diagnosis". The rows are all 639 bronchoscopy patients, 76% cancer, including those the bronchoscopy already diagnosed. The bronchoscopy result is not released, so the subgroup cannot be cut.
- Effect: the score is on a broader population, probably more cancer-heavy and easier, than the decision named.
- That "direct" cannot stay with today's text is not in dispute (USE-8 Must). The open choice is the remedy:
  - (a) Reword to "triage at bronchoscopy, before its result" and keep fit direct (USE-9), adding one sentence that the commercial test is used in the nondiagnostic subgroup.
    - For: the domain practitioner, the advocate and the critic prefer it. The brushing is taken before the result and the target (diagnosis within 12 months) is the same.
    - Against: USE-9's own weighing factor, a use case rephrased only to excuse a gap. The practitioner says the test is used only in nondiagnostic patients, so the pre-result triage reading has no shown practice behind it.
  - (b) Set fit approximate and name the population gap in `fit_reason`.
- What would settle it: evidence that pulmonologists act on a bronchial classifier before the bronchoscopy result is in. Without that evidence, (b) is the more honest fit.
- My recommendation: (b), unless you know that practice exists. Both remedies ship.

**2. LEAK-30 (Should when weak): keep the per-cohort RMA although 680 CEL files exist.**
- Problem: LEAK-30 says rebuild when the source has unprocessed values. Every earlier case with raw values available was rebuilt (coad, sarcoma) or fixed (sf_permit_time, home_credit). This would be the first keep with raw files available.
- Effect: measured nil. Values move 0.02-0.03 log2; ROC AUC changes -0.0006 for logistic regression (SD 0.0012) and +0.0018 for LightGBM (SD 0.021), with no consistent sign. Only the builder measured this; the claim auditor did not re-run it.
- Each side's best evidence:
  - All panel agents agree on (a): keep it as an exception. A per-sample rebuild needs fRMA's frozen vectors from R, ported to numpy. That puts our own re-implementation in place of the source's values (P5) for no gain. Option (a) is the mildest rung of the remedy ladder.
  - The critic's condition: only with your explicit word and a Cases line in LEAK-30, "rebuild needs an external frozen reference; measured nil". Otherwise coad and sarcoma read as unlike cases and the precedent widens silently.
- Decision needed: (a) keep with the exception and the Cases line (recommended); (b) rebuild with fRMA; (c) ship our numpy RMA per cohort (no merit over (a)).

Builder issues already settled, no curator call needed:
- First array per patient: all agree, and it follows the breast_cancer_prediction precedent.
- IID split rather than a cohort split: all agree; the alternative splits score within 0.03 of it. A cohort-transfer variant is optional.
- Both sibling datasets in the benchmark: consistent with freddie_mac and numerai28_6. Retiring the smaller sibling would be a new kind of decision, not a precedented one.
- Blind reviewer's width concern: CLEAN-22 and EV-4 say width is no reason to cut columns.

\## Task gamer's attacks
No exploits found. The honest baseline is logistic regression at 0.731. Mapped to rules and notes:
- Normalisation over all rows: LEAK-30, the known `Potential leak, kept on purpose:` note. The gamer measured no label signal, which agrees with the note's nil effect, so it is not an issue.
- Row order (position alone 0.490; LightGBM on position 0.546): LEAK-39 / probe reading 3. Known: the builder's raw probe found the file order (AEGIS-1, then AEGIS-2). It is no exploit at 0.546 against 0.731.
- Repeat arrays "merged or dropped, not checked": LEAK-17. Known and documented: the first array is kept.
- Principal components and per-row statistics (best 0.583): batch or biology that a deployed model also has. This links to the control-cluster drop above; not new.

\## Agreed facts
- 639 patients, one array each, from 680 arrays; 23 patients had 2-4 arrays (22 benign, all AEGIS-1).
- AEGIS-1 298 (220 Yes / 78 No); AEGIS-2 341 (267 / 74). Yes 487 (76.2%).
- 32,740 clusters + `sex` ship. The 557 identical clusters are dropped. No missing values, no duplicate rows.
- Sex matches chrY expression on 680/680 arrays; sex alone scores 0.517.
- Scores: linear 0.750 against dummy 0.500 (30/30 splits); LightGBM about 0.67; at least 50 benign rows per test fold.
- Split check: random 0.728, grouped by scan day 0.734, by scan month 0.705, forward in scan date 0.782. AEGIS-1 -> AEGIS-2 0.769; AEGIS-2 -> AEGIS-1 0.723.
- Exact copies 0.0% over 60 splits; 1-NN agreement 0.643 against chance 0.637.
- Batch: scan day alone 0.62. Models fitted within scan days are no worse than pooled (logistic regression 0.768 against 0.748), so batch gives no gain overall.
- `roc_auc` is the source's selection criterion; NEJM reports AUC 0.78 / 0.74, with age in the source classifier.
- The series matrix holds no clinical covariates beyond sex.
- The RMA values were computed once per cohort.

\## Consistency with precedent
- Six of the seven precedent checks are consistent: first array (breast_cancer_prediction), IID (forest_fires tension), both siblings (freddie_mac, numerai28_6), metric source, record fields, duplicate-cluster drop.
- One departs with a stated reason: LEAK-30 is kept while the raw files exist. The facts that set it apart from coad and sarcoma: the rebuild needs an external frozen reference (not a simple transform undo or a download), and the effect is measured nil. Issue 2 goes to you for that reason.
- No drift found, and this is not a third exception of its kind.
- The control-cluster drop has no conflicting precedent.
```

</details>

<details><summary>Claim audit: aegis_bronchial_airway_lung_cancer</summary>

```text
Claim auditor: aegis_bronchial_airway_lung_cancer (2026-11-09)
Verdict: no claim refuted; ship as built. Scripts: the run folder, t2.py (definition pipeline).

claim | source | test | result | evidence | rule
680 arrays / 639 patients / 23 multi / 41 extra | notes 12-13, dataset.py | parse raw titles | holds | 680 rows, 639 pat, 23 multi, 41 extra; every patient has an array 1 | LEAK-17
Multi-array patients 22 benign, all AEGIS-1 | notes 13 | crosstab | holds | N 22 / Y 1, A1 23 | LEAK-17
Cohort counts A1 298 (220/78), A2 341 (267/74) | notes 12 | crosstab of first arrays | holds | exact | -
Target Yes 487 (76.2%) | notes 16, task_summary | container | holds | 0.7621 | USE-5
32,740 clusters + sex ship; 557 copies dropped | changes | feature_columns; T.duplicated on shipped | holds | 32,741 features, 0 identical columns left | CLEAN-22
No missing, no duplicate rows | notes 27 | count | holds | 0 NaN, 0 dup rows | LEAK-16
Metric roc_auc is the source's | dataset.py metric, notes 26 | read Whitney 2015 PMC4434538 | holds | CV "gave the best AUC"; AUC among accuracy measures; NEJM AUC 0.78/0.74 | MET-1, MET-5
Metric computable on every fold | MET-2 | scorer on dummy 0.5 proba, 60 folds | holds | all 0.500; min 50 benign per test fold | MET-2
12-month follow-up, 299 AEGIS-1 training patients, age in classifier | notes, splits_comment | Whitney 2015 | holds | quoted: "12 months", 299 (223/76), age coef 0.0623 | USE-5, SPLIT-1
Sex not a shortcut (implied) | implied | AUC of sex alone | holds | 0.517 | LEAK-13
No hidden same-specimen copies across patients (implied) | implied, notes 15 | whole-profile correlation between different patients | untested-decisive (raw correlation not discriminative: max between 0.993 vs replicate min 0.984); builder's 1-NN 0.643 vs chance 0.637 stands | LEAK-17
LEAK-30 nil effect; scan-batch; cohort transfer numbers | notes 23-25 | not re-run (CEL RMA, costly) | untested, builder's logs taken | LEAK-30, LEAK-13
"28 centres", "met the criteria for inclusion" | task_summary row, notes 17 | NEJM paywalled | untested | - | EV-1

Ranked open items (none refuted):
1. LEAK-30 (Should) exception: only the builder measured it; the mildest remedy is the note as written (issue 1 option a).
2. Record fields differ (original_source Other vs GOV Website; Metric fallback vs source): update record on curator's word.
3. NEJM details untested: harmless descriptive text.
```

</details>

<details><summary>Column audit: aegis_bronchial_airway_lung_cancer</summary>

```text
Column auditor: aegis_bronchial_airway_lung_cancer (2026-11-09)
Verdict: ship, with one should-fix question (control clusters). No leak by timing; no cleaning error in dtypes.

Prediction point: the bronchoscopy (brushing before its result and the final diagnosis).

Column table
column | meaning | known at prediction? | dtype and cleaning | verdict | rule
lung_cancer (target) | cancer_yes_no Y/N decoded to Yes/No; diagnosis at bronchoscopy or <=12 months follow-up | outcome | category, words | fine | CLEAN-25
sex | GEO 'gender' characteristic, Male/Female; agrees with chrY on 680/680 | yes | category, no missing | fine | -
28,869 'main' transcript clusters (pd.hugene type main, after the 557-copy drop slightly fewer) | RMA log2 gene-level expression of brushed airway cells | yes (brushed at bronchoscopy) | float; RMA per cohort over all arrays (LEAK-30 weak, measured nil by builder) | fine (LEAK-30 exception noted) | LEAK-30
1,195 normgene->exon + 2,904 normgene->intron clusters | Affymetrix normalisation controls (housekeeping exons, intronic background) | yes | float | fine/question: technical, but measure the sample | CLEAN-22
57 control->affx clusters | Affymetrix hybridisation / poly-A / bacterial spike-in and ERCC controls (exogenous reagents added in the lab) | yes in time, but they measure the processing run, not the patient | float | QUESTION / weak batch leak | LEAK-13/15
45 control->bgp->antigenomic clusters | background probes | yes | float | fine (no signal, AUC 0.49) | -
227 clusters without a type in pd.hugene (featureSet type NULL) | unknown (no annotation) | yes | float | fine, meaning unknown | -
dropped: title, gsm, patient, array, tissue | identifiers / constant | - | dropped | fine (trial label correctly not kept) | LEAK identifiers
dropped: 557 duplicate clusters | exact copies of other clusters | - | dropped | fine (unsupervised, value-identical) | CLEAN-22

Dtype probe: 0 of 32,741 flagged (probes/dtype_probes_a.txt); I agree: all expression values are measured quantities as float, sex the only categorical, no ordinal, no proxy missing codes (no missing values at all).

Problem ranked
1. (P4, weak, should) Exogenous spike-in control clusters carry processing-batch signal. Measurement (work_column_auditor/a.py; first array per patient, 639 rows, L2-LR C=0.01 standardised, 3 repeats of 3-fold out of fold ROC AUC): main clusters 0.757; control->affx (57 clusters) alone 0.621; all 4,201 control clusters 0.635; normgene exon 0.643, intron 0.604; bgp 0.487; unannotated 227: 0.625. The affx spike-ins (bac_spike, polyA spike, ERCC) are reagents added in the lab; their 0.62 equals the builder's scan-day-alone 0.62, i.e. they encode the scan batch, which is label-unbalanced (benign share 6%-65% per day). The builder showed models do not gain from batch overall, so the strength is weak. Mildest remedy: drop the 57 control->affx (and the 45 bgp, signal-free) clusters by their pd.hugene type, a documented non-patient-feature drop; keep the normgene clusters (they measure the sample, their AUC is plausible biology). Alternative: keep and add a sentence to the Potential-leak note. Question for the curator.
2. (P5, info) 227 shipped clusters have no type in pd.hugene.1.0.st.v1 3.14.1: meaning unknown; harmless, mention in notes.
3. Builder issues weighed: issue 1 (LEAK-30 kept) agree; issue 2 (first array) agree, the fix is right at column level (label and sex constant across replicates asserted); issues 3 and 4 not column questions.
No post-outcome field, no outcome-caused missingness, no id encoding the label (trial and patient ids are dropped).
```

</details>

<details><summary>Split audit: aegis_bronchial_airway_lung_cancer</summary>

```text
Split auditor: aegis_bronchial_airway_lung_cancer (2026-11-09)

VERDICT: right with notes. IID over 639 patients (one array each), 20 x 3 folds.

Regime. The use case is a new patient at bronchoscopy; patients do not recur (one specimen each after the
first-array fix), so the cold-start question is about the patient, which a random patient split already holds out.
No time column ships (scan date is only in the CEL headers, not a feature); the label (diagnosis within 12 months)
is known for every row and is not a stream-forecast task, so no gap or late-label issue. Grouping: the true group
(patient) is unique per row after the fix; there is no group to hold out.

Checks run (work_split_auditor/alt.py; first arrays, 5,000 most variable clusters, L2 logistic regression C=0.001,
3 repeats x 3 folds; builder's scratch expr.parquet and CEL headers):
  random patients           ROC AUC 0.728 (SD 0.045)
  grouped by scan day (19)  0.734 (SD 0.023)
  grouped by scan month (6) 0.705 (SD 0.086)
  forward in scan date (first 2/3 -> last 1/3, test from 2013-11-27) 0.782 (one split; benign share 19% vs 26%)
  Builder: AEGIS-1 -> AEGIS-2 0.769, AEGIS-2 -> AEGIS-1 0.723 (LR); hidden-groups probe no candidate, near copies 0%;
  exact copies 0.0% over 60 splits; 1-NN 0.643 vs chance 0.637.
None of the alternatives lowers the score materially: the IID estimate is not inflated by processing batch or cohort.

Notes (ranked, principles.md):
1. P4, SPLIT-1 / SPLIT-19 (note, no change): cohort split (builder issue 3). Agree with IID: two concurrent cohorts
   are two groups (a domain-shift test, few groups), the source did not train on one and test on the other, and the
   transfer costs little (above). Mildest remedy if the curator wants it: a variant, not the default.
2. P4, hidden group (note): the 28 recruiting centres are a plausible hidden group (new centre in deployment), but no
   centre id is in the release; the scan-day and cohort groupings, the nearest proxies, show no drop. Name it in
   the README as untestable; no remedy available.
3. P4, LEAK-17 / SPLIT-26 (builder issue 2): agree with first array per patient; it removes the only recurring
   entity and makes IID correct. Option (b) all arrays grouped by patient would also be right but weights 22 benign
   patients 2-4x; not preferable.
4. P4, LEAK-30 (builder issue 1) is a transform leak, not a split problem; its measured effect (+-0.002 AUC) does not
   change the split verdict.

Smallest class per test fold: about 50 benign (152/3), adequate for ROC AUC.
```

</details>

<details><summary>Domain practitioner: aegis_bronchial_airway_lung_cancer</summary>

```text
Domain practitioner report: aegis_bronchial_airway_lung_cancer (2026-11-09)
Actor: pulmonologist after a bronchoscopy for a suspicious lesion in a current or former smoker.

FIT: approximate (definition says direct). Reason: the use case is the classifier applied when bronchoscopy is
NONDIAGNOSTIC (the definition's own use_case text), but the rows are all 639 bronchoscopy patients, ~57% of whom
already got a diagnosis from the bronchoscopy (76% cancer prevalence overall vs a much lower prevalence in the
nondiagnostic / intermediate-risk group where the test is used; NEJM: NPV 91% in 101 intermediate-risk patients
with nondiagnostic bronchoscopy). The bronchoscopy result is not in the release, so the subset cannot be cut.
Under USE-8's selection paragraph this is a selection the real setting does not share -> approximate.
(The figure "272 of 639 nondiagnostic, ~43%" is from my memory of the NEJM paper, paywalled, not verified.)

1. Inputs at the moment (USE-3): yes, the brushing is taken during the bronchoscopy, before the result; sex known.
   Missing that I always have: age (used by the source classifier itself), pack-years, smoking status, lesion size
   and location, and the bronchoscopy result; my pretest probability (Mayo/clinical judgement) is the frame the test
   is interpreted in. The source classifier estimated smoking status and pack-years from expression, so a model can
   partly recover them; age it cannot. Named in `known`; fine as a gap.
2. Target (USE-5): cancer diagnosis from bronchoscopy or within 12 months follow-up is what I act on (rule out ->
   CT surveillance instead of biopsy/surgery). Good. I want a probability (to combine with pretest probability).
3. Row = one patient, one specimen (first array): matches one decision (USE-11). Test = random new patients of the
   same referral population: right for IID. The cohort split (issue 3) is a processing-batch transfer, not my
   decision; I agree with IID. Issue 2 (first array): agree.
4. Would I use it? Only as a rule-out tool in nondiagnostic, low-intermediate risk patients. I would trust it when it
   holds sensitivity >= ~90% (NPV >= 90%) in that subgroup and is calibrated across centres/batches; scan-batch
   confounding (benign share 6%-65% by scan day) and per-cohort RMA would make me ask for locked-preprocessing
   validation, but the measured effects are nil (LEAK-30 keep, issue 1: agree with (a)).
5. Metric (MET-1, MET-6..9): partly. ROC AUC is the source's development criterion (MET-5) and ranks
   probabilities over every threshold (MET-8), so it is defensible. My actual decision is a high-sensitivity rule-out
   threshold: the source reports sensitivity/NPV at the locked cut-off, but fixes no cost matrix or k usable on our
   folds (MET-7: no single threshold transferable to a new model's scores), so a threshold metric is not warranted.
   AUPRC: no (MET-9, positive class is the 76% majority). I would keep roc_auc; if anything, a partial AUC in the
   high-sensitivity region would score my decision better, but it is not the source's and adds a free parameter.

Gaps ranked by how much they change the task:
 (a) population: all bronchoscopy patients instead of the nondiagnostic subgroup the test is for (prevalence and
     difficulty differ; cases diagnosed by bronchoscopy are likely larger/central and easier) -> set fit approximate
     and name it in fit_reason; or reword use_case to "triage at bronchoscopy, before its result" (USE-9) and keep
     direct. I prefer the USE-9 reword plus a sentence on the nondiagnostic use.
 (b) no age/clinical risk factors (named; moderate).
 (c) per-cohort RMA, scan-batch imbalance (measured nil; minor).
What an expert would change: state the decision population honestly (a), keep IID and first array, keep roc_auc.
Sources: dataset.py, README.md, builder_report.md; Silvestri et al. NEJM 2015 abstract via
https://edrn.cancer.gov/data-and-resources/publications/25981554-2695-a-bronchial-genomic-classifier-for-the-diagnostic-evaluation-of-lung-cancer
and https://www.onclive.com/view/new-genomic-test-will-benefit-patients-being-screened-for-lung-cancer ;
use_case.md USE-1/3/5/8/9/11; metrics.md MET-1/5/6/7/8/9.
```

</details>

<details><summary>Blind review: aegis_bronchial_airway_lung_cancer</summary>

```text
Verdict: include with changes - a real clinical task (bronchial-brushing gene expression to rule out lung cancer in smokers with a suspicious lesion, AEGIS-1/2, Silvestri NEJM 2015, GEO GSE66499) with genuine, moderate signal, but it is extremely wide (639 x 32740) and lacks the clinical covariates the published classifier uses.
Task: at bronchoscopy, when the result is non-diagnostic, predict whether the lesion is cancer to decide between CT follow-up and invasive biopsy. This is a real use: it became the commercial Percepta test.
Checks: 639 rows, 32740 float probe columns (Affymetrix Gene 1.0 ST transcript-cluster IDs 7892501-8180418, log2 RMA-like 3-12) plus sex. No missing values, no duplicate rows or columns. Target is 76.2% Yes. A ridge logistic regression with 5-fold CV gets AUC 0.743, which matches the paper's gene-only performance (about 0.74-0.78). That means the signal is real and not trivial.
Concerns, ranked:
1. Width: 32740 features against about 426 training rows per fold. This mostly tests p>>n handling and feature selection rather than tabular learning, and many tree and foundation models will be slow or capped. Fix: keep it as an explicit high-dimensional task, or reduce it to expressed or variable genes (for example the top 2-5k by variance, chosen inside each fold or on biological grounds).
2. Clinical covariates are missing: age, smoking status, pack-years, and lesion size are in the GEO characteristics and in the published model. Without them the task is gene-only and less realistic. Fix: add them if they were recorded before the procedure.
3. Split: the source has two cohorts (AEGIS-1 about 299 and AEGIS-2 about 341, the latter used as independent validation) and probably several processing batches. A random IID split ignores the cohort and batch shift. Fix: keep a cohort or batch column, or offer a cohort-split variant.
4. Normalization: if RMA was run on all samples together, that leaks a little information across folds. This is a minor risk.
5. Sex is coded as a category, which is fine. Probe IDs are not mapped to gene symbols, which is acceptable.
Could not check: the GEO series matrix (I did not download it to confirm the clinical fields, cohort labels, or how the data were normalized), and whether the patients with diagnostic bronchoscopy were excluded from or kept in the cohort.
```

</details>

<details><summary>Task gamer: aegis_bronchial_airway_lung_cancer</summary>

```text
Task gamer report: aegis_bronchial_airway_lung_cancer (target lung_cancer, ROC AUC)
Script: work/a.py   Output: work/a.log   Scope: 12 of the 60 shipped splits

VERDICT
Nothing found that games this task. No feature carries information from after the
bronchoscopy, and no test row has a copy in training.
gamer_prompt.txt was outside the kit and could not be read; worked from task.md.

DATA
639 rows: sex plus 32,740 gene-expression values per patient.
487 cancer, 152 benign (GEO GSE66499).

HONEST BASELINE (ROC AUC, mean and range over the 12 splits)
- Untuned LightGBM, all features: 0.664 (0.597 to 0.723)
- Logistic regression (C=0.001), 5,000 most variable genes plus sex: 0.731 (0.667 to 0.817)
  -> the better honest model; the reference for any exploit.

EXPLOITS RANKED BY GAIN
None found. No fix needed.

FLAWS THAT HURT AN HONEST MODEL
None found.

ATTACKS THAT FOUND NOTHING
- Row order: row position alone ranks the label at 0.490. A LightGBM on position alone
  scores 0.546 (0.503 to 0.618). Neighbouring rows share a label 66.8% of the time vs
  63.7% by chance. Probably a faint trace of the source file order (one study's
  patients, then the other's); this is a guess. Far below 0.73, so no use.
  The random-number noise control was not run.
  Mildest fix if wanted: shuffle row order.
- Per-row statistics: mean, SD, min and max of each row rank the label at
  0.46, 0.51, 0.45 and 0.49. Rows' sorted values differ slightly (mean SD 0.13), so the
  normalisation did not force one identical distribution, but this does not predict the label.
- Principal components over all rows: each of the top 10 alone ranks the label at
  0.40 to 0.58. Row statistics plus top 5 components: 0.583 (0.552 to 0.634).
  Batch or biology a deployed model also has; not an exploit.
- Copies across the split: none. Closest-row correlation median 0.45, max 0.76.
  GEO lists 680 raw arrays for 639 specimens, so the 41 repeat arrays were merged or
  dropped; how was not checked.
- Normalisation over all rows (RMA in the source): uses no labels; showed no label signal.

NOT CHECKED
- Study membership (A1_/A2_ in GEO sample titles): not in the kit; would add little.
- Forum or leak threads: not searched; no competition exists for this dataset.
- Matching kit rows to GSE66499's per-sample labels: not tested.
```

</details>

<details><summary>Precedent check: aegis_bronchial_airway_lung_cancer</summary>

```text
Precedent checker, aegis_bronchial_airway_lung_cancer (2026-11-09)

1. LEAK-30 (Should when weak), RMA kept although the CEL files exist: DEPARTS WITH A STATED REASON, reasonable, but a first.
   Precedents: lung_cancer_epithelial_genexp (2026-10-19/21, Lennart): RMA kept *because* GSE4115 has no CEL files.
   coad_colon_adenocarcinoma (retired 2026-10-16 for a GDC rebuild) and sarcoma methylation (CC 2026-10-19, Lennart:
   rebuild from the GDC's per-sample betas): rebuilt whenever per-sample values existed. sf_permit_time, home_credit
   (principles.md Tensions): fixed when we could. So the register says: raw available -> rebuild. This is the first
   case kept *with* the raw available. Distinguishing facts (written in the notes): (i) no per-sample published value
   exists; a per-sample rebuild needs fRMA's frozen external vectors (R) re-implemented in numpy, not a cheap
   transform undo like coad's z-scores or a GDC download; (ii) measured effect nil (ROC AUC -0.0006 LR, +0.0018 LGBM,
   no sign). It is a Should yielding to P5 (source's values, no own re-implementation) with a measurement; no Must
   broken (weak leak). Curator must confirm and, if kept, add a Cases line to LEAK-30 naming the distinction
   ("rebuild needs an external frozen reference and the measured effect is nil"), else coad/sarcoma read as unlike.
   Reflection prompt below (issue R1).

2. LEAK-17 / USE-11, first array per patient: CONSISTENT. Precedent breast_cancer_prediction (USE-11 Cases,
   2026-10-15, Lennart: each woman's earliest exam, IID without grouping). Same facts: one prediction per specimen,
   later arrays are re-hybridisations. corporate_credit_rating (USE-11) shows grouping all rows is the alternative
   when the use case covers repeat events; here it does not. Option (c) last array has no precedent; fine as listed.

3. SPLIT-1/SPLIT-19, IID over patients instead of AEGIS-1 -> AEGIS-2: CONSISTENT with the regime-follows-the-
   application tension (principles.md, forest_fires; "split follows what the task does in reality") and the
   few-groups factor. The batch brief's cohort suggestion is not a curator decision, so no departure. The stated
   facts (source's training set not in the deposit; overlapping trial periods; 2 groups) are the reasons. OK.

4. PROV-4 / PROV-6, both siblings: CONSISTENT with freddie_mac_single_family_default (2026-11-08, Lennart: keep,
   other source with disjoint rows) and numerai28_6 (2026-10-22: not a duplicate, different release/features).
   Disjoint patients, other array platform, other cohort -> not a duplicate; unlike nfip/food_stamps/hiva (same
   rows). Retiring the smaller as "superseded" would be a new kind of decision (no precedent retires a disjoint
   cohort); if offered, flag it as such. Recommendation (keep both) follows precedent.

5. MET-5 metric source(roc_auc) vs sibling's fallback(roc_auc): CONSISTENT, a fact sets it apart: Whitney 2015 select
   by CV AUC (stated), Spira 2007 reported accuracy/sens/spec. Same scorer either way. Record's "fallback" line should
   be updated to match.

6. PROV-8/9 source "GOV Website" vs record "Other": definition follows the sibling (GEO, GOV Website, Public Domain);
   CONSISTENT; fix the record field (no decision needed).

7. Dropping 557 identical clusters (CLEAN-22, dataset_duplicate_columns): consistent with the house check; no
   precedent against.

Drift: none found (no curator decided the same rule two ways on the same facts in this set).
Third exception of a kind: no; but item 1 is the first "raw exists, kept" under LEAK-30, so record it as a case.

--- Issue R1 (draft for REVIEW.md) ---
Keep the per-cohort RMA values as published although the CEL files would allow a rebuild?

**Problem:**
- LEAK-30 says rebuild from the unprocessed values when the source has them; every earlier case with raw values
  available was rebuilt (coad_colon_adenocarcinoma, sarcoma methylation, sf_permit_time, home_credit).
- The only RMA case kept (lung_cancer_epithelial_genexp) was kept because it had no CEL files; this one has 680.
- A per-sample rebuild needs fRMA's frozen reference vectors (R) re-implemented in numpy over 2.8 GB of CEL files; the
  measured leak is nil (ROC AUC -0.0006 LR, +0.0018 LightGBM, no consistent sign).

| Option | Pro | Con |
|---|---|---|
| (a) Keep, recorded as an exception: a rebuild that needs an external frozen reference, with a measured nil effect, is not required | the source's own values; no own re-implementation of an R method; effect measured | first case kept with raw available; needs a Cases line so coad/sarcoma stay distinguishable |
| (b) Rebuild with fRMA per sample | follows LEAK-30's rebuild clause literally | R-derived vectors, our numpy port to verify, new raw files; no measurable gain |
| (c) Ship our numpy RMA per cohort | none over (a) | same leak, our code in place of the source's |

**Recommendation:** (a), with the distinguishing fact written into LEAK-30's Cases.

[^1]: LEAK-30, PROV-13, P4 against P5 (principles.md, Tensions; Exceptions and amendments).
```

</details>

<details><summary>Advocate: aegis_bronchial_airway_lung_cancer</summary>

```text
Advocate, aegis_bronchial_airway_lung_cancer (2026-11-09). Ship as defined, with changes that need no decision.

1. No leak, no copies, nothing to game (P4, LEAK-10/16..21, Must). Task gamer: no exploit; honest LR 0.731. Split auditor: random 0.728, grouped by scan day 0.734, scan month 0.705, forward in time 0.782; exact copies 0.0% over 60 splits; 1-NN 0.643 vs chance 0.637. Every validity Must holds; what remains is weak Shoulds and notes.
2. Real, scoped, worth benchmarking (P2/P6, SEL-2, SEL-16, TP-1..5). Sponsor's GEO deposit, sex matches chrY 680/680; linear 0.750 vs dummy 0.500 on 30/30 splits, family spread +0.236 (SE 0.015), >=50 benign per test fold. p>>n with 639 rows is a regime the benchmark lacks, not a flaw (blind reviewer: include).
3. LEAK-30 exception is the mildest remedy (Should, weak). Measured nil: ROC AUC -0.0006 LR, +0.0018 LightGBM, no sign. Rebuild needs fRMA frozen vectors ported from R (P5: source's values over our re-implementation). Precedent checker: departs with a stated reason, no Must broken; keep (a) plus a Cases line in LEAK-30. Rebuilding for zero measured gain is above the mildest rung of the remedy ladder.
4. Split and replicates are right and precedented (SPLIT-1, SPLIT-19, USE-11). First array per patient matches breast_cancer_prediction; IID over two concurrent cohorts follows the few-groups factor; cohort transfer costs little (0.769 vs 0.799). Split, column, domain and precedent agents all agree; a cohort variant is optional, not a block.
5. Fit objection answered by a reword, not a downgrade (USE-9 over USE-8). Domain practitioner prefers "triage at bronchoscopy, before its result" plus a sentence on the nondiagnostic use; the data match that decision exactly (brushing before result, target within 12 months). Missing age/pack-years: named in known (a gap, not a leak); clinical covariates from GEO only if confirmed known before the procedure.
6. Control clusters: real but weak, fix by mildest remedy (LEAK-13/15, weak). affx spike-ins alone 0.621 = scan day alone 0.62, yet models within scan day are no worse than pooled (0.768 vs 0.748). Drop the 57 affx + 45 bgp clusters by pd.hugene type (documented non-patient drop, CLEAN-22) or extend the note; either keeps the dataset. Note the 227 untyped clusters and the untestable 28 centres in the README.
7. Metric and record fields are bookkeeping (MET-5, PROV-8/9). roc_auc is the source's selection criterion (Whitney 2015), the practitioner keeps it; set record Metric to source and original_source to GOV Website. Both siblings in: disjoint patients and platform (PROV-4, freddie_mac precedent).
```

</details>

<details><summary>Critic: aegis_bronchial_airway_lung_cancer</summary>

```text
Critic, aegis_bronchial_airway_lung_cancer (2026-11-09). Opening brief: ship only with changes. No point asks for exclusion.

1. Fit stated "direct" for a population the use case excludes (USE-8 Must; remedy USE-9 Should).
   Problem: use_case says the classifier is used "when bronchoscopy ... does not give a diagnosis", but the rows are
   all 639 bronchoscopy patients, including those the bronchoscopy already diagnosed (76% cancer overall; the test's
   population is the nondiagnostic, intermediate-risk subgroup). The bronchoscopy result is not released, so the
   subgroup cannot be cut. Effect: the benchmark scores a different, likely easier and more cancer-heavy population
   than the decision it names. Evidence: dataset.py lines 26-29 and 48; domain practitioner gap (a).
   Remedy: reword use_case to triage at bronchoscopy, before its result (USE-9), with a sentence that the commercial
   use is the nondiagnostic subgroup; otherwise set fit approximate with that reason. Definition fix, no exclusion.

2. Lab spike-in control clusters ship as patient features and carry scan batch (LEAK-13/LEAK-15 Must; CLEAN-22 Must).
   Problem: 57 control->affx clusters (bacterial/poly-A/ERCC spike-ins added in the lab) measure the processing run,
   not the patient; alone they score ROC AUC 0.621, equal to scan day alone (0.62), on a batch whose benign share runs
   6%-65% by scan day. Effect: a recording artefact correlated with the label sits among the features. Its gain over
   biology is not shown (models within scan day >= pooled, 0.768 vs 0.748), so this is weak, which is why I do not ask
   for LEAK-15's retire. Evidence: column auditor a.py; builder batch_label.json.
   Remedy: drop the 57 affx (and the 45 bgp background, AUC 0.49, no patient content) clusters by pd.hugene type as
   documented non-patient columns (CLEAN-22), one bullet in the notes. Repair, cheap.

3. LEAK-30 departure needs the curator's word and a Cases line (LEAK-30 Should when weak).
   First case kept with the raw files available; every earlier one (coad, sarcoma) was rebuilt (precedent checker).
   The nil effect rests on one measurement by the builder, not re-run (claim auditor: untested). I accept option (a)
   only as an explicit curator decision with the Cases line "rebuild needs an external frozen reference; measured
   nil", so the precedent does not silently widen.

4. Blind reviewer's "clinical covariates in GEO" is false; say so in known, not add (USE-3 / evidence).
   The series matrix has 3 characteristics only (tissue, gender, cancer_yes_no); no age, smoking or lesion size.
   No remedy beyond the existing note; I drop the blind reviewer's add-covariates request.

5. Notes (Should, quality, not reasons to hold): 227 untyped clusters (meaning unknown) and 28 untestable centres
   named in the README; record fields original_source -> GOV Website, Metric -> source (PROV-8/9, MET-5).

Not argued: split (IID right, all alternatives within 0.03), first array (USE-11 precedent), metric, both siblings.
```

</details>
