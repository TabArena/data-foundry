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

CC (2026-12-12, Andrej): each of the 23 patients with repeated arrays keeps the last array, not the first (review issue 9, change, B: "Last array."). The first arrays put 15 of the 23, nearly all benign, on one pilot scan day, which tied the class to the scan day (p 3e-5 by day). With the last arrays that link is gone (p 0.089). The same 639 patients, windows and cutoffs ship. The `Class-dependent Recording` marker stays, its note rewritten for the re-hybridisation that follows the class.

CC (2026-12-12, Andrej): the five windows stay; the two AEGIS-1 windows (trained on 37.4% and 31.0% of the patients) are left out on the 50% training floor, which keeps one exception (2013-11-20, 46.6%), not on their near-chance scores, which stay in the notes as facts (review issue 10, ok, A).

CC (2026-12-12, Andrej): the declared split (temporal on `scan_date`, five forward windows of whole scan days at the cutoffs 2013-12-10, 2013-12-04, 2013-11-27, 2013-11-26 and 2013-11-20, all testing AEGIS-2 patients, no gap) is checked, its ground for five windows now the 50% training floor with one exception at 46.6% (review issue 10, A).

**Assessment (AI, 2026-12-12):** second round applied (issues 9 B and 10 A). On the shipped rows (639 patients, 152 benign, 32,641 clusters and sex) the benign share runs from 3.6% (2011-02-24) to 36.6% (2013-01-17) by scan day, days of 10 or more arrays (chi-square p 0.089). By scan period it is 20.0%, 24.4%, 28.5% and 21.7% (p 0.42), and the scan day alone, target-encoded on random 5 x 5 folds, scores ROC AUC 0.546. L2 logistic regression on standardised inputs scores 0.848, 0.846, 0.813, 0.832 and 0.693 on the five windows, newest first (mean 0.806; 0.813 at C = 0.01; with first arrays 0.796 and the mediator's last-array run 0.809). `dataset check`: 0 errors, 0 warnings (2 accepted). Task probe: linear best (ROC AUC 0.822 on a 10,000-cluster sample, dummy 0.500, ahead on 5 of 5 splits), no flag. Leak probe: no exact copies, nearest-neighbour distance alone 0.521, number format 0.446. Its target-by-period check now puts the newest quarter (2013Q4, all AEGIS-2) out of band for rows per day (z +3.5, a rise; the benign rate is in band, z -0.8). That is the dense AEGIS-2 scan batch, which the last arrays no longer dilute in the older periods: by the probe's own reading it is drift, not right-censoring. The text fixes of the second round are applied too: the splits comment calls the scan date a processing order (patient number against scan time, Spearman 0.06 within AEGIS-2, 0.36 within AEGIS-1), and a line says why the intronic normgene clusters stay.

## Review

**Outcome:** added. Bronchial-airway gene expression of 639 smokers with a suspicious lung lesion from the AEGIS-1
and AEGIS-2 trials (Silvestri et al. 2015, GEO GSE66499): lung cancer or not, from 32,641 transcript clusters and
sex, one array per patient, scored by ROC AUC as the source built its classifier; since 2026-12-02 the values are
fRMA, built per array from the CEL files (issue 2), and the split is forward on the arrays' scan order, five windows of
whole scan days of AEGIS-2 patients (issue 3; five since 2026-12-03, issues 6 and 7), which test the later-scanned trial
on a later array batch, not later-enrolled patients (the trials enrolled over overlapping years). The AI recommends shipping it: valid (no leak, copy or exploit found; the scan batches are a
class-dependent recording, issue 5, that the forward windows keep from the score), worth benchmarking (logistic
regression 0.806 against a dummy at 0.500 over the five windows, 0.693 to 0.848, with each replicate patient's last array (issue 9); the two AEGIS-1 windows tried in issue 6 train under the 50% floor and are left out, issues 7 and 10), clean (no missing values). Weighed: a strong source; 639 rows; only two cohorts, too few groups
for a cohort split. Decided 2026-12-02: the use-case fit (issue 1, approximate with the population gap named) and the normalisation (issue 2, rebuilt with fRMA). Changed after
the review: the 102 control clusters (lab spike-ins, which carry the scan batch, and background probes) are dropped.
Together with the 554 clusters that copy another cluster (3 of the 557 copies were control clusters), 32,641 of the
33,297 clusters ship. The notes now name the 227 clusters with no annotated type and the 28 recruiting centres, which
cannot be tested as a group.

**Main points:** How to state the use-case fit (implemented: approximate, with the population gap named), and whether to keep the source's per-cohort normalised values as an exception although the raw files exist
(implemented until 2026-12-02: kept; now rebuilt with fRMA, issue 2 B). Port onto main (2026-12-01): issue 3 (a forward split on the arrays' scan order). Recheck (2026-12-01, for Andrej): issues 4 and 5 (scan periods as on the sibling, the recording marker). Round 3 (2026-12-02): issues 1, 2, 3 and 5 decided and applied; issue 6 (more windows through training shares under 50%) is new. Round 4 (2026-12-03): issue 4 resolved as the forward windows (the earlier random recommendation withdrawn), issue 6 C (seven windows) applied. Issue 7 (the two AEGIS-1 windows score near chance) raised and decided: b, five windows. Round 5 (2026-12-04): issue 8 (the diagnosis's delay as a gap) resolved as implemented: no gap, since the scan order is the processing order of two completed trials, not the time a patient is seen. Second round (2026-12-12, Andrej): each replicate patient keeps its last array, which removes most of the link between class and scan day (issue 9 B); the five windows stay, the two AEGIS-1 windows left out on the 50% floor, not on their score (issue 10 A). Nothing open.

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

9. **Keep each replicate patient's last array instead of the first?**

   * **Problem:**
     - 23 patients have 2 to 4 arrays of one specimen, 22 of them benign, and keeping each one's first array puts 15 of them on one pilot day (2010-12-06, 17 of its 26 kept arrays benign), so the benign share moves with the scan day (chi-square p 3e-5) and the scan period (p 4.5e-8).
     - With each patient's last array the share is flat (p 0.089 by day, 0.42 by period), on the same 639 patients, windows and cutoffs.
     - The choice reaches the score through the training side: the first-array set lies outside the range of ten random array choices on 4 of the 5 windows, and the last arrays raise the mean ROC AUC over the five windows by +0.013 to +0.024, depending on the regularisation.
   * **Background:**
     - GEO holds 680 arrays for 639 patients. All 23 replicate patients are AEGIS-1; their first arrays were scanned on 2010-11-23 (4), 2010-11-24 (1), 2010-12-06 (15), 2011-02-24 (2) and 2011-06-21 (1), their later arrays from 2011-02-24 to 2011-08-19 (devil's advocate).
     - Re-hybridisation itself follows the class: 22 of the 23 replicate patients are benign, against 130 of the 616 others (Fisher p 1e-13). So no choice is neutral; the last arrays spread the 22 over days that hold many arrays (2011-06-21, 06-22, 08-19), the first arrays concentrate them on one day.
     - Quality does not pick an array: correlation to the cohort median 0.989 for first arrays, 0.987 for later ones, 0.989 for patients with one array; 3 first and 7 later arrays lie below the single arrays' 5th percentile (devil's advocate).
     - Every test row is AEGIS-2 and no AEGIS-2 patient has a replicate, so the choice changes values of training rows only, never which patient sits on which side.
     - The `Class-dependent Recording` marker (issue 5) cites the scan-day share, which is mostly this choice. With last arrays the marker stays, its note rewritten for the re-hybridisation: a source route that follows the class is kept with the marker when no shortcut from it is measured[^r9b], and the kept last arrays are not recognisable within class (among the benign arrays of the days the last arrays fall on, centred per day, the 22 re-hybridised against the 8 others: ROC AUC 0.517). With first arrays it stays as it is, with its numbers corrected.
   * **Effect on the task:** every window trains on all of AEGIS-1, so with first arrays every training side holds a pilot day that reads as "benign"; random CV inside the 2010-11 to 2011-08 AEGIS-1 arrays, where the batch spans both sides, scores about 0.1 higher with first arrays than with last arrays (table). On the forward windows the effect is moderate and on the training side, not a test-side leak.
   * **Experiments:** fRMA values of the shipped build; L2 logistic regression on standardised inputs at C=1 and C=0.01; paired bootstrap of the test patients (2,000 draws per window, stratified by class).

     | Reading | Recorded | First array (shipped) | Last array | Source |
     |---|---|---|---|---|
     | benign share by scan day, days of 10+ arrays | 6% to 65% | 5.6% (2011-06-21) to 65.4% (2010-12-06) | 3.6% (2011-02-24) to 36.6% (2013-01-17) | notes; mediator |
     | chi-square by scan day: all / AEGIS-1 / AEGIS-2 | - | 3.0e-5 / 1.9e-5 / 0.33 | 0.089 / 0.105 / 0.33 | devil's advocate; mediator |
     | benign share by scan period (2010-11/12, 2011-02/08, 2013-01, 2013-11/12) | 58% to 8% (factor 7.2) | 57.5%, 11.2%, 28.5%, 21.7% | 20.0%, 24.4%, 28.5%, 21.7% | issue 4; mediator |
     | chi-square by scan period (4 periods) | p 4e-7 | 4.5e-8 | 0.42 | issue 5; mediator |
     | scan day alone, target-encoded, random 5x5 folds (ROC AUC) | - | 0.624 | 0.558 | mediator |
     | random CV inside the 2010-11 to 2011-08 AEGIS-1 arrays (ROC AUC) | - | 0.807 | 0.702 | devil's advocate |

     The five shipped windows, ROC AUC (higher is better); the difference is last minus first, with its bootstrap SD and the share of draws at or below zero (mediator):

     | Window (test patients, benign) | C=1: first / last / replicates out of training | C=1: last - first (SD, P) | C=0.01: last - first (SD, P) | 10 random array draws, C=1: mean (min-max) |
     |---|---|---|---|---|
     | 2013-12-10 (70, 14) | 0.807 / 0.855 / 0.827 | +0.048 (0.028, 0.03) | +0.064 (0.024, 0.002) | 0.846 (0.833-0.856) |
     | 2013-12-04, 12-06 (44, 11) | 0.857 / 0.860 / 0.846 | +0.003 (0.025, 0.49) | +0.014 (0.032, 0.37) | 0.855 (0.826-0.876) |
     | 2013-11-27 (109, 18) | 0.777 / 0.820 / 0.801 | +0.043 (0.035, 0.09) | +0.031 (0.035, 0.18) | 0.815 (0.793-0.828) |
     | 2013-11-26 (38, 10) | 0.871 / 0.814 / 0.846 | -0.057 (0.040, 0.95) | -0.018 (0.027, 0.79) | 0.854 (0.832-0.864) |
     | 2013-11-20, 11-21 (80, 21) | 0.667 / 0.697 / 0.743 | +0.030 (0.039, 0.21) | +0.029 (0.036, 0.20) | 0.692 (0.678-0.709) |
     | mean of the five | 0.796 / 0.809 / 0.813 | +0.013 (0.015, 0.17) | +0.024 (0.014, 0.03) | 0.812 |

   * **Consistency:** no earlier dataset decided which of a patient's repeated arrays to keep. breast_cancer_prediction keeps each woman's earliest exam because screening assesses her at the first exam, a use-case reason; here both arrays are one test of one specimen, so the use case picks neither[^r9a].
   * **Panel:** the devil's advocate found it and recommends the last array; the advocate and the critic agree on the last array; the critic argued the marker should go with the day-level evidence, the advocate that it stays with a new note, and the mediator ruled it stays, with a new note, by the rule for a class-linked route; the blind reviewer flagged the repeated arrays as undocumented.
   * **Reflection:** evidence missing. The one-row-per-patient rule settled how many arrays a patient keeps, not which; the replicate list and the benign-by-day table were both in the notes, but no one crossed them, so the marker (issue 5) and the scan-period evidence (issue 4) were measured on a share the row choice made.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | First array (implemented) | each replicate patient's earliest scan; the marker note kept, its numbers corrected | as signed off; quality equal | builds a benign-heavy pilot day into every training side; the marker's evidence rests on it; scores outside the range of other array choices on 4 of 5 windows |
     | B | Last array | each replicate patient's latest scan; same 639 rows, windows and cutoffs; the marker kept, its note rewritten for the re-hybridisation | class and scan day no longer linked (p 0.089 by day, 0.42 by period); mean ROC AUC +0.013 to +0.024 | later arrays have slightly more quality outliers (7 against 3); the 22 re-hybridised benign specimens still sit on a few later days |
     | C | Drop the 23 patients | 616 patients, 130 benign | no replicate at all | loses 22 of the 152 benign (AEGIS-1 benign 78 to 56); by scan day still p 0.034 |

     Effort: B and C rewrite the patients note, the marker note and the split note, and rerun the check, the probes and the window table.

   * **Recommendation:** B, with the marker kept and its note rewritten for the re-hybridisation: same patients, windows and cutoffs, and the class no longer moves with the scan day the training sides span. **Decision:** A, B or C?

   **Notes for the AI:**
   - A: keep the selection; rewrite the marker bullet's numbers ("5.6% to 65.4% by scan day, days of 10+ arrays, p 3e-5; 57.5% (2010-11/12) to 11.2% (2011-02/08) by scan period, p 4.5e-8") and replace "under the forward windows nothing of it reaches the score" with the sizes above; a CC line.
   - B: in `_load_raw`/`_clean` keep the array with the highest array number per patient (in place of the lowest); rewrite the patients bullet (why the last array), the marker bullet (the re-hybridisation route: 22 benign and 1 cancer specimen hybridised 2 to 4 times, the first arrays concentrated on 2010-12-06; by day p 3e-5 first against 0.089 last, scan day alone 0.624 against 0.558, kept last arrays not recognisable within class 0.517; last array kept) and the split note; rerun `dataset check`, the leak and task probes and the five-window table, the new numbers going into the notes, not into the closed issues; a CC line.
   - C: drop the 23 patients' rows in `_clean`; update the counts (616 patients, 130 benign), the patients and marker bullets and the split note; rerun the check, the probes and the window table; a CC line.

   [^r9a]: **LEAK-17** (Must): repeated entities leak across the split; "keep one row per entity when the use case is that row (USE-11), or group". **USE-11** (Must): "Take one row per entity only when the use case is that row"; its case breast_cancer_prediction keeps the earliest exam. Neither says which of two equal rows to keep.
   [^r9b]: **LEAK-39** (Must): a route that is a batch of the source and follows the classes "is judged by the shortcut models take from it ... with no measured shortcut it is kept with the marker". **LEAK-13** (Must): a recording convention that dates the row, where "the date tells the class", is fixed; "first measure how much the fix removes".

   **Andrej (2026-12-12, change):** Option B: Last array.

   **Resolved (2026-12-12, Andrej):** B: each of the 23 replicate patients keeps its last array; the same 639 patients, five windows and cutoffs. dataset.py: `_clean` keeps the highest array number per patient; `task_summary.changes`, the patients bullet (why the last array), the marker bullet (rewritten for the re-hybridisation route: 22 benign and 1 cancer specimen hybridised 2 to 4 times, first arrays concentrated on 2010-12-06; the class/day link and the array choice's effect on the score as sizes) rewritten. The `Class-dependent Recording` marker stays. On the shipped rows: benign share 3.6% to 36.6% by scan day (p 0.089), 20.0% to 28.5% by scan period (p 0.42), the scan day alone 0.546; L2 logistic regression 0.848, 0.846, 0.813, 0.832 and 0.693 on the five windows (mean 0.806). Record: a CC line. `dataset check`: 0 errors, 0 warnings.

10. **Drop the two AEGIS-1 windows on the 50% floor, or restore them?**

   * **Problem:**
     - Issue 7 dropped the windows of 2013-01-17 and 2013-01-22/23 because every model scored them near chance, while the rules choose test windows on statistics of the data, never on a model's score[^r10a].
     - The cause it gave ("the earlier AEGIS-1 patients do not carry to them") is not settled: random CV inside the 2013-01 AEGIS-1 arrays scores low, yet a model trained on AEGIS-2 reads the same patients well, and a model trained on that batch reads AEGIS-2 well (table below).
     - Both windows train under the 50% floor (37.4% and 31.0%), a ground the curator can give for the drop, but the record does not give it.
   * **Reopens:** issue 7, settled by Andrej on 2026-12-03 as option b (five windows), after issue 6 C (seven windows, the same day) had granted the two exceptions.
   * **Background:**
     - The five shipped windows test AEGIS-2 patients scanned within 20 days (2013-11-20 to 2013-12-10); the two AEGIS-1 windows are the only test windows in another trial and scan period, and the rules prefer windows spread over periods[^r10a].
     - Issue 7's Resolved line, the splits comment and the reason of the accepted under-half warning all give the score as the ground.
     - Keeping the last arrays (issue 9 B) does not raise the two windows (table).
   * **Effect on the task:** with five windows every test patient comes from 20 days of one trial and no AEGIS-1 patient is tested; with seven, two windows of 14 and 15 benign patients score near chance for every model tried and lower each model's mean by about 0.08 (issue 7, logistic regression: 0.719 over the seven windows against 0.803 over the four AEGIS-2 windows above the floor).
   * **Experiments:** ROC AUC of L2 logistic regression on standardised inputs (C=1 in the second round), the two AEGIS-1 windows as 2013-01-22/23 / 2013-01-17:

     | Reading | Recorded (2026-12-03) | Second round | Source |
     |---|---|---|---|
     | forward, first arrays (shipped rows) | 0.492 / 0.577 | 0.486 / 0.577 | issue 6; mediator |
     | forward, last arrays | - | 0.497 / 0.597 | mediator |
     | forward, 10 random array draws: mean (min-max) | - | 0.485 (0.467-0.514) / 0.602 (0.562-0.638) | mediator |
     | forward, replicate patients out of training | - | 0.487 / 0.562 | devil's advocate |
     | the two merged, one window | 0.504 | - | issue 7 |
     | random CV inside the 2013-01 AEGIS-1 arrays (151 patients, 3 folds) | - | 0.569 | devil's advocate |
     | trained on all 341 AEGIS-2 patients, scored on the two windows (backward, a diagnosis only) | 0.705 / 0.772 | - | issue 7 |
     | trained on the 2013-01 AEGIS-1 arrays, scored on all AEGIS-2 patients | - | 0.714 | devil's advocate |

   * **Consistency:** no case of the window rules drops a window for its score; the sibling lung_cancer_epithelial_genexp met the same fact (its oldest window below chance whatever trains) and read it as evidence about the order, not as a reason to drop the window. One window under the floor beside others above it, as option A keeps, follows nhamcs_ed_death_after_triage (39.5%), wisconsin_local_government_property_insurance_fund (40.6%) and ashrae_great_energy_predictor_iii_1m (49.47%)[^r10b]. The floor's exceptions exist for windows like these two: test periods the newest windows lack[^r10b].
   * **Panel:** the precedent checker found the drop to be the one departure without a ground in the rules and recommends A with the floor as the ground; the devil's advocate: the outcome stands, its cause misread; the advocate keeps the five windows on the floor, as a text fix; the critic accepts the floor if the curator names it, rejects "a window no model can score adds noise" as the score again, and keeps restoring the windows open.
   * **Reflection:** evidence misread and a rule not applied: the score was taken as the reason, and the cause it suggested was not tested, and the second round leaves it open.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Five windows, on the floor (implemented) | the windows as shipped; issue 6 C's two exceptions (37.4%, 31.0%) are withdrawn, so 2013-11-20 (46.6%) stays the only window under 50%; the CC line, the splits comment and the accepted warning name the 50% floor as the ground, the scores and the in-batch 0.569 as a note | the floor's default; five windows meet the minimum; the score is no longer the reason | every test window in 20 days of one trial |
     | B | Seven windows, issue 6 C restored | adds 2013-01-22/23 (37.4%) and 2013-01-17 (31.0%) | windows in the other trial and period; no window chosen by its score | two more exceptions; two small windows (14 and 15 benign) of a batch low in signal score near chance |
     | C | Six windows, the two merged | adds 2013-01-17 to 01-23 as one window of 100 patients, 29 benign (31.0%) | one window, less noise than two | one exception at 31.0%; measured near chance too (0.504) |

   * **Recommendation:** A, with a CC line naming the floor as the ground and the scores as a note: it keeps one exception, at 46.6%, and no longer rests the choice on a score; B if you want the other trial and scan period tested, which is what the floor's exceptions are for. **Decision:** A, B or C?

   **Notes for the AI:**
   - A: nothing changes in the windows; rewrite the splits comment, the reason of the accepted `splits_train_under_half` warning and the split note: the ground is the 50% floor with one exception (2013-11-20, 46.6%); the near-chance scores and the in-batch 0.569 stay as facts; drop "the earlier AEGIS-1 patients do not carry to them"; a CC line.
   - B: restore the cutoffs 2013-01-22 and 2013-01-17 of issue 6 C in `temporal`, accept `splits_train_under_half` for the three windows under 50% with the CC line, set `splits_dimensions_off_protocol`'s reason to 7 of 60, rewrite `splits_comment`, `task_summary.split` and the split note; rerun `dataset check` and the leak and task probes.
   - C: as B with the cutoff 2013-01-17 alone (one window of 100 patients, 29 benign, 31.0%), 6 of 60.

   [^r10a]: **SPLIT-15** (Must for the newest window, Should for the others): the other windows are the curator's choice, argued from the use case; "The evidence is statistics of the data, never a model's score"; it prefers windows in other periods.
   [^r10b]: **SPLIT-14** (Must): at least 3 windows, every window on at least 50% of the data; a window under 50% is the curator's exception down to 30%, with the record's CC line. Its cases list wisconsin (40.6%), ashrae (49.47%) and nhamcs (39.5%). Its reason for the exceptions: they "kept windows that added years, seasons, events or test rows the newest windows lack".

   **Andrej (2026-12-12, ok):** As implemented (A).

   **Resolved (2026-12-12, Andrej):** A: the five windows stay; the ground for leaving out the two AEGIS-1 windows (37.4% and 31.0%) is now the 50% training floor, which keeps one exception (2013-11-20, 46.6%). dataset.py: the split note, `splits_comment` and the reasons of the accepted `splits_train_under_half` and `splits_dimensions_off_protocol` warnings name the floor; the near-chance scores (0.492 and 0.577, 0.497 and 0.597 with last arrays) and the in-batch 0.569 stay as facts; "the earlier AEGIS-1 patients do not carry to them" is gone. The splits comment also calls the scan order a processing order, an arrival order only at the cohort step. Record: a CC line. `dataset check`: 0 errors, 0 warnings.

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: decisions 1 to 6 and 8 stand (issue 5's marker on another ground, the re-hybridisation route, if issue 9 B is taken); the first-array choice made most of the class/scan-day link (issue 9, new); the AEGIS-1 windows were dropped on their score, reopened (issue 10); text fixes only otherwise (marker numbers, the splits comment's order sentence, a line on the intronic controls); no task-gamer exploit established. ship after changes (mediator). Full panel; the rebuttal round was skipped because the advocate's and the critic's briefs converged, so the mediator ran no experiment. The final task probe: linear 0.750, no flag, on 5 of 60 splits. Claim audit: no claim refuted. Column audit: the 57 spike-in control clusters carry the scan batch (ROC AUC 0.621 alone; dropped). Split audit: IID right; the 28 centres untestable. Task gamer: no exploit (best 0.583 against an honest 0.731). The leak probe on the final definition finished late with no flag: 0.0% exact copies over 60 splits, nearest-neighbour distance alone ROC AUC 0.534. Blind review: would benchmark; asked for clinical covariates, which the release does not have (closed). Applied with no decision: the 102 control clusters (spike-ins, background) dropped (32,641 clusters and sex now ship; the reports below give 32,740, the count before this drop), notes on the 227 untyped clusters and the 28 centres, the record's source and metric fixed. Disputed and handed over: the use-case fit (issue 1), the LEAK-30 exception (issue 2).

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

<details><summary>Second round 2026-12-12: Mediator</summary>

Read: principles.md, LEAK-13/17/39 and the marker clause (leak_checks.md), SPLIT-14/15 (splits.md), ORDER.order and
the forced step (split_tree.md), the record's full `## Review` (issues 1-8), `dataset.py` (notes, splits comment),
the first round's decisions and debate, the panel context, every report of this round (claim, column, split
auditors, domain practitioner, precedent checker, blind reviewer, task gamer, devil's advocate, advocate and critic
with rebuttals).

Decisive experiment: fRMA values of the warehouse build, rows matched to the shipped data, the shipped five windows plus the two AEGIS-1 windows of issue 6; L2 logistic regression on standardised inputs at C=1 (the devil's advocate's) and C=0.01 (the task gamer's); paired bootstrap of the test patients (2,000 draws per window, 1,000 for the mean, stratified by class).

**Judgment record**

```text
Verdict: ship after changes.
Validity: USE-1/USE-8 hold (fit approximate, gaps named; issue 1 stands). LEAK-17/USE-11 hold (one array per
  patient), but which array is open: the first-array choice turns a class-linked re-hybridisation (22 of 23 replicate
  patients benign) into a benign-heavy scan day (LEAK-13, LEAK-39), new issue 9. LEAK-30 triggered, fixed by the
  fRMA rebuild (issue 2 stands). SPLIT-16/SPLIT-36: forward windows on the scan order stand (issues 3, 4, 8);
  SPLIT-15 "evidence is statistics of the data, never a model's score": the AEGIS-1 windows were dropped on their
  score, new issue 10 (reopens 7). No task-gamer exploit established.
Value: TP probes no flag (linear 0.794 vs dummy 0.500, 5 of 5 windows); ROC AUC the source's (MET-5).
Quality: CLEAN-22: intronic controls kept, one line of reason missing (text fix).
Weighed: source +, size 0 (639 patients, 152 benign; 10-21 benign per test window), population gap - (all
  bronchoscopy patients, no age/smoking).
For the curator: issue 9, keep the last array per replicate patient (a task change, agreed by both sides);
  issue 10, the ground for dropping the AEGIS-1 windows (floor, or restore them).
```

**Facts first**

Agreed by every report (no dispute): 23 replicate patients, 22 benign, all AEGIS-1; their first arrays put 15 of
2010-12-06's 26 arrays (17 benign) on one pilot day; QC does not prefer first or later arrays (correlation to the
cohort median 0.989 vs 0.987; 3 first and 7 later arrays below the singles' 5th percentile); all test rows are AEGIS-2
and no AEGIS-2 patient has a replicate, so the array choice changes training rows only; within AEGIS-2 the patient
number does not follow scan time (Spearman 0.059, p 0.28; AEGIS-1 0.358); random CV inside the 2013-01 AEGIS-1 arrays
scores 0.569.

Settled by my run (the points the sides disputed):

| Reading | First array (shipped) | Last array |
|---|---|---|
| benign share by scan day, days of 10+ arrays | 5.6% (2011-06-21) to 65.4% (2010-12-06) | 3.6% (2011-02-24) to 36.6% (2013-01-17) |
| chi-square by day: all / AEGIS-1 / AEGIS-2 / days of 10+ | 3.0e-5 / 1.9e-5 / 0.33 / 1.2e-5 | 0.089 / 0.105 / 0.33 / 0.071 |
| benign share by scan period (2010-11/12, 2011-02/08, 2013-01, 2013-11/12) | 57.5%, 11.2%, 28.5%, 21.7% | 20.0%, 24.4%, 28.5%, 21.7% |
| chi-square by period: 4 periods / 3 AEGIS-1 periods | 4.5e-8 / 6.4e-8 | 0.42 / 0.60 |
| scan day alone, target-encoded, random 5x5 folds | 0.624 | 0.558 |

* Re-hybridisation is class-linked: 22 of 23 replicate patients benign against 130 of 616 others (Fisher p 1e-13).
  Its kept arrays leave no trace the expression shows: among benign arrays of the days holding the last arrays
  (2011-06-21/22, 08-19), day-centred, re-hybridised against not scores ROC AUC 0.517 (22 against 8; small). The
  class-centred version on all 97 arrays of those days reads 0.105 against a within-day-and-class permutation null
  of 0.110 (95th percentile 0.165): at the null.
* Whether the array choice reaches the forward scores (point c):

| Window (test n, benign) | C=1 first / last / replicates out of training | last - first (bootstrap SD, P(diff <= 0)) | C=0.01 last - first (SD, P) | 10 random array draws, C=1: mean (min-max) |
|---|---|---|---|---|
| 2013-12-10 (70, 14) | 0.807 / 0.855 / 0.827 | +0.048 (0.028, 0.03) | +0.064 (0.024, 0.002) | 0.846 (0.833-0.856) |
| 2013-12-04/06 (44, 11) | 0.857 / 0.860 / 0.846 | +0.003 (0.025, 0.49) | +0.014 (0.032, 0.37) | 0.855 (0.826-0.876) |
| 2013-11-27 (109, 18) | 0.777 / 0.820 / 0.801 | +0.043 (0.035, 0.09) | +0.031 (0.035, 0.18) | 0.815 (0.793-0.828) |
| 2013-11-26 (38, 10) | 0.871 / 0.814 / 0.846 | -0.057 (0.040, 0.95) | -0.018 (0.027, 0.79) | 0.854 (0.832-0.864) |
| 2013-11-20/21 (80, 21) | 0.667 / 0.697 / 0.743 | +0.030 (0.039, 0.21) | +0.029 (0.036, 0.20) | 0.692 (0.678-0.709) |
| mean of the five | 0.796 / 0.809 / 0.813 | +0.013 (0.015, 0.17) | +0.024 (0.014, 0.03) | 0.812 |
| AEGIS-1 2013-01-22/23 (59, 14), dropped | 0.486 / 0.497 / 0.487 | +0.011 | -0.032 | 0.485 (0.467-0.514) |
| AEGIS-1 2013-01-17 (41, 15), dropped | 0.577 / 0.597 / 0.562 | +0.020 | +0.049 | 0.602 (0.562-0.638) |

  Read: the critic is right on the fact. The shipped first-array set lies outside the range of ten random array
  choices on three of five windows (below on 12-10, 11-27 and 11-20, above on 11-26); the mean moves +0.013 to
  +0.024, about one to two bootstrap SDs, and single windows by up to 0.06. So "under the forward windows nothing of
  it reaches the score" is false as a statement about the data as shipped: it was measured on the scan date and the
  batch clusters, never on the row choice. It is a training-side effect of moderate size, not a test-side leak.
* Last arrays do not rescue the AEGIS-1 windows (0.497 / 0.597 at C=1).

**Past decisions**

| # | Decision (Andrej) | Ruling | One line |
|---|---|---|---|
| 1 | fit approximate (12-02) | **stands** | DA, practitioner, both sides: gaps named in fit_reason; nothing in the release allows the triage subset. |
| 2 | fRMA per array (12-02) | **stands** | LEAK-30 repair from the CEL files; cost reproduced (0.796 vs 0.818 on the five windows); precedent coad; both sides agree. |
| 3 | forward windows on scan order (12-02) | **stands** | Tested: forward 0.786-0.796 vs all-other-days 0.809-0.812 and random 0.761; rests on the tree walk, SPLIT-16 and the in-class scan signature (0.84-1.00), which survive the row change. |
| 4 | scan periods held out, not random (12-03) | **stands** | Its cited share (8% to 58%, p 4e-7) is the first-array artefact (last arrays: 20% to 28.5%, p 0.42), but the forward windows (issue 3) decide it and the batch signature stands; text fix only. |
| 5 | `Class-dependent Recording` (12-02) | **stands, on another ground** | Its scan-day evidence falls with last arrays (p 0.089 by day, 0.42 by period); the marker stays under LEAK-39 for the re-hybridisation route (22 of 23 benign; no measured shortcut on last arrays, 0.517: "kept with the marker"). Handled inside issue 9, not a separate issue: dropping the marker is not open under LEAK-39. |
| 6 | under-half windows (12-03) | **stands** (superseded by 7) | - |
| 7 | drop the two AEGIS-1 windows (12-03) | **reopen** (issue 10) | Stated ground is the score, which SPLIT-15 excludes; its stated cause is refuted (in-batch CV 0.569). |
| 8 | no gap (12-04) | **stands** | Curator words on file; issue 8 offered E (forced, periods) and A was chosen knowing the order is a processing order; rho 0.059 vs recorded 0.00 changes nothing. |

**The disputed points**

**(a) The marker after the switch to last arrays: settled by rule, not a weighing**

* Critic: with last arrays no grouping carries the target (by day p 0.089, within AEGIS-2 0.33), so the premise
  fails; reopen with keep-renamed or plain batch note. Advocate: keep it, renamed for the re-hybridisation.
* Facts (my run): by period the share is flat with last arrays (p 0.42; AEGIS-1 0.60) and the scan day alone falls to
  0.558. So the critic is right that the day/period share no longer supports the marker. But re-hybridisation is a
  route of the source that follows the class (22 of 23 benign, Fisher p 1e-13), and LEAK-39 (Must) says such a route
  "is judged by the shortcut models take from it ... with no measured shortcut it is kept with the marker". The
  route test proper cannot run (one cancer patient on the route); the within-class recognisability of the kept last
  arrays is at chance (0.517). The marker clause covers an artefact "fixed, kept with a note or still open".
* Ruling: keep the marker, its note rewritten to name the re-hybridisation route (what: 22 benign and 1 cancer
  specimen hybridised 2-4 times, the first arrays concentrated on 2010-12-06; how much: by day 3e-5 first vs 0.089
  last, scan day alone 0.624 vs 0.558, kept last arrays not recognisable within class 0.517; what was done: last
  array kept, issue 9) and the scan batch stated as a batch with a weak class link. The "plain batch note" option is
  not a reasonable alternative under LEAK-39, so no curator item beyond issue 9. If issue 9 keeps the first array,
  the marker stands as is with the numbers corrected (text fixes).

**(b) The leaf and tag, given the AEGIS-2 scan order is a batch order: stands, text fix**

* Split auditor, DA, critic: ORDER.order wants an arrival order checked against something independent; the trial
  periods contradict scan order as arrival order and within AEGIS-2 it is a batch order (rho 0.059). Advocate: the
  cohort step is real (AEGIS-1 all before AEGIS-2; rho 0.358 inside AEGIS-1), the walk was confirmed "right with notes".
* Ruling: not an issue. Issue 8 offered the forced leaf (E, whole scan periods) with the same fact on file
  ("patient number gives no enrolment order ... 0.00 in AEGIS-2"; splits comment "not later-enrolled patients") and the
  curator chose A in his own words ("not the classic temporal dataset"). The second round adds no fact that bears on
  the choice (0.059 vs 0.00); relabelling to `L-FORCED.periods` would ship the same folds, which that leaf does not
  even describe (it trains on later periods too). Text fix: the splits comment's first sentence says the scan order
  "stands in for the order in which the patients came", which its own later sentence contradicts; say it is a
  processing order, an arrival order only at the cohort step and a batch order within AEGIS-2 (rho 0.06, p 0.28).

**(c) "Nothing reaches the score": the critic is right on the fact**

See the table above. The scan-day tests behind the sentence (date alone 0.47-0.57; batch clusters out -0.011 to
+0.005; stationary gap inconclusive) still hold for the batch. The row choice moves the mean by +0.013 (C=1, SD 0.015)
to +0.024 (C=0.01, SD 0.014) and single windows by -0.06 to +0.06. It goes into issue 9's numbers and the notes say it
with sizes, not "nothing".

**AEGIS-1 window drop: a reopen, not a text fix (issue 10)**

Both sides now accept "five windows, ground = the floor", but the critic asks for the curator's word and the advocate
calls it a text fix. It is a reopen: the curator granted the two exceptions in issue 6 C (seven windows) on the
window statistics, then withdrew them in issue 7 b after seeing the scores; the Resolved line, the splits comment and
the accepted warning all give the score as the reason ("fit the 30% limit but were dropped ... every model scored them
near chance"). Writing "the floor" in its place is a reason the curator never gave, for a choice SPLIT-15 forbids to
rest on a score, with a live alternative (restore them; SPLIT-15 prefers windows in other periods, and these are the
only test windows outside AEGIS-2's 20 days). The stated cause is also refuted (in-batch CV 0.569).

**Issues for the curator (ranked)**

**Issue 9 (new): Keep each replicate patient's last array instead of the first?**

* **Problem:** 23 patients have 2-4 arrays, 22 of them benign; keeping each first array puts 15 of them on one pilot
  day (2010-12-06, 17 of 26 benign), which makes the benign share move with the scan day (p 3e-5) and period (p 4.5e-8).
  With the last arrays the share is flat (p 0.089 by day, 0.42 by period), on the same 639 patients and windows.
* **Effect on the task:** training side only (all replicates are AEGIS-1, all test rows AEGIS-2). The first-array
  set lies outside ten random array choices on 3 of 5 windows; mean ROC AUC +0.013 (C=1) to +0.024 (C=0.01) with
  last arrays, single windows -0.06 to +0.06.
* **Experiments:** the two tables above (Facts first); the DA's random CV inside the 2010-11..2011-08 arrays 0.807
  first vs 0.702 last (the 0.10 is the batch read as "benign" when it spans both sides).
* **Consistency:** no precedent on which replicate to keep; lung_cancer (LEAK-39 case) repaired to one array per
  specimen. Remedy ladder: fix the definition.
* **Panel:** found by the DA (O1); advocate and critic agree on B; the blind reviewer flagged the undocumented repeats.
* **Reflection:** evidence missing: LEAK-17/USE-11 settled how many rows per patient, not which; nobody crossed the
  replicate list with the benign-by-day table, though both were in the notes.

| | Option | Pro | Con |
|---|---|---|---|
| A | First array (implemented) | as signed off; QC equal | builds a benign-heavy pilot day into every training side; the marker rests on it; scores off the range of other choices on 3 of 5 windows |
| B | Last array | same rows, windows, cutoffs; class/day link gone (p 0.089 day, 0.42 period); mean +0.013 to +0.024 | later arrays have slightly more QC outliers (7 vs 3 below the singles' 5th percentile); notes, marker note and issue 4/5/7 numbers rewritten |
| C | Drop the 23 patients | no replicate at all | loses 22 of 152 benign (AEGIS-1 benign 78 to 56); by day still p 0.034 |

**Recommendation:** B, with the marker kept and renamed for the re-hybridisation (LEAK-39). **Notes for the AI:** on
B, select `arr == max` per patient in `_load_raw`/`_clean`, rewrite the patients bullet (why last), the marker bullet
(re-hybridisation route, numbers above), the split note; rerun `dataset check`, the leak and task probes and the
window table of issue 7's Resolved block (as new numbers in the notes, not in the closed issue).

**Issue 10 (reopens 7, b, Andrej 2026-12-03): Drop the two AEGIS-1 windows on the 50% floor, or restore them?**

* **Problem:** issue 7 dropped the windows of 2013-01-17 and 2013-01-22/23 because every model scored them near
  chance; SPLIT-15 bases window choice on statistics of the data, never a model's score, and the stated cause ("the
  earlier AEGIS-1 patients do not carry to them") is refuted: random CV inside the 2013-01 arrays scores 0.569.
* **Experiments:**

| Reading (L2 LR) | Recorded (12-03) | Second round |
|---|---|---|
| forward, 01-22/23 / 01-17 | 0.492 / 0.577 | 0.486 / 0.577 (first), 0.497 / 0.597 (last array) |
| merged, one window | 0.504 | - |
| replicates out of training | - | 0.487 / 0.562 |
| random CV inside the 2013-01 AEGIS-1 arrays | - | 0.569 |

* **Consistency:** no SPLIT-14/15 case drops a window by its score; the sibling lung_cancer_epithelial_genexp read
  the same fact as evidence about the order; floor exceptions elsewhere stand at 31.5-49.5% (mercedes, ieee, nhamcs).
* **Reflection:** misread and a rule not applied: the score was taken as the reason, and the cause given was not
  tested inside the batch.

| | Option | Pro | Con |
|---|---|---|---|
| a | Five windows, ground = the floor: no exception beyond 46.6% (implemented outcome, reason reworded) | SPLIT-14's default; five windows meet the minimum; the score stays a note | all test windows in 20 days of one trial |
| b | Seven windows, issue 6 C restored (37.4%, 31.0%) | SPLIT-15's spread: the only windows in another trial and period; no selection by score | two more exceptions; two noisy windows (14-15 benign) that a batch low in signal makes near chance |
| c | Six windows, the two merged (31.0%) | one window, less noise | one exception at 31.0%; measured near chance too (0.504) |

**Recommendation:** a, with a CC line that names the floor as the ground and the scores as a note; b if the curator
wants the other trial tested. **Notes for the AI:** on a, rewrite the splits comment, the accepted warning's reason
and the split note (ground: the floor; scores and in-batch 0.569 as facts); on b/c, restore the cutoffs of issue 6 C
(or 2013-01-17 alone), accept `splits_train_under_half` for each window with the CC line, rerun check and probes.

**Not issues**

* Task gamer exploit 1 (smoothing predictions over ±5 neighbours in file order, +0.015 best of 8 settings, shuffled
  controls 0.754-0.780 vs 0.777): row order, leak probe 10 (leak_checks.md); new, not in a `Potential leak, kept on
  purpose:` note, not established, no gain beyond noise. Exploits 2-4 (transductive PCA, test-window z-scoring,
  centring) no gain. Nothing to decide.
* Intronic controls (column auditor, critic): keep (A), agreed; one line of reason (text fix).
* Population, missing age/smoking, few benign per window (practitioner, blind reviewer): known, in fit_reason; issue 1
  stands.

**Consistency with precedent**

Precedent checker: consistent on fRMA (coad; sibling kept RMA only without CEL files), the marker (sibling, gallstone),
the 46.6% exception (nhamcs 39.5%, wisconsin 40.6%, ashrae 49.47%), no gap (SPLIT-10 written on this case; the second
processing-order split will be the real test). Departures: forward windows vs the sibling's periods (fact that sets
it apart: 639 patients and windows of 33+ whole-day patients, SPLIT-16 ranks temporal first; stands); the AEGIS-1
drop by score (no fact sets it apart: issue 10).

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

fRMA values from the warehouse build; L2 logistic regression (C=1, standardised), on the shipped five windows (rows matched by value).

Verdict: ship stands, but one unargued definition choice (first array per patient) manufactures most of the
class-dependent batch that issues 3, 4, 5 and 7 rest on.

**Overlooked problems (confirmed)**

**O1. The "first array" choice creates the benign-heavy scan batch (validity, LEAK-13 / LEAK-17)**
- The 23 multi-array patients (22 benign) have their first arrays on 2010-11-23 (4), 2010-11-24 (1), **2010-12-06
  (15 of that day's 26 kept arrays)**, 2011-02-24 (2), 2011-06-21 (1); their later arrays on 2011-02-24..2011-08-19.
  The 65%-benign day of the marker (17 benign of 26) is 15 replicate patients.
- Benign share by scan day, chi-square: as shipped p 3e-5 (19 days; recorded 4e-7 on periods); without the 23 patients
  p 0.034; keeping each patient's **last** array instead p 0.089 (within AEGIS-1 0.105). Within AEGIS-2 (all test
  rows) p 0.33 as shipped.
- Effect: random CV within the 2010-11..2011-08 AEGIS-1 arrays scores 0.807 with first arrays, 0.702 with last arrays:
  0.10 of that AUC is the early batch read as "benign". Forward windows: first arrays 0.796 (0.807/0.857/0.777/0.871/
  0.667), last arrays 0.809 (0.855/0.860/0.820/0.814/0.697), replicate patients removed from training 0.813
  (2013-11-20 window 0.667 -> 0.743).
- QC does not decide between first and later: correlation to the cohort median 0.989 (first) vs 0.987 (later),
  singles 0.989; 3 first and 7 later arrays below the singles' 5th percentile.
- Options: (a) keep first array (as is): con, trains every window on a benign-labelled pilot batch; (b) keep the
  last array: removes most of the class/day association, +0.013 mean AUC, same rows; (c) drop the 23 patients: loses
  22 of 152 benign; (d) keep first array, name it. Recommendation: (b), then re-run the issue-5 numbers.
- Reflection: a question nobody asked. LEAK-17/USE-11 settled *which row per patient* on the use case ("one test per
  specimen") and nobody crossed the replicate list with the scan-day benign table, though both were in the notes.

**O2. The order inside AEGIS-2 is not a time (SPLIT-36 leaf)**
- AEGIS-2 patient number vs scan time: Spearman 0.059 (p 0.28; recorded 0.00); every AEGIS-2 day spans patients
  ~300-639. All test windows are AEGIS-2. So the five "forward" windows are batch hold-outs of one trial plus a
  cohort transfer; the README already says "not later-enrolled patients". Same test windows trained on all other
  patients (later days included): 0.812 vs forward 0.796. Effect small; the tag `Non-IID (Temporal)` overstates it.
  Option: ship as is with the wording (fine), or E of issue 8 (forced grouped by scan day). Question for mediator, not a
  validity fault.

**Looked and found sound**
- fRMA vectors (hugene.1.0.st.v1frmavecs 1.1.0) predate the GEO release (2015): no self-inclusion.
- Rows align: shipped data = first arrays, labels/scan dates match series matrix + CEL headers.

**Decisions**

| # | Decision (Andrej) | Case against | Test | Recorded | Mine | Verdict |
|---|---|---|---|---|---|---|
| 1 | fit approximate (12-02) | reword to triage | none possible (no bronchoscopy result) | - | - | stands |
| 2 | fRMA per array (12-02) | keep RMA, no measured gain | 5 windows LR | 0.803 vs 0.820 (4 win) | 0.796 vs 0.818 | stands (repair over exception, cost 0.02) |
| 3 | forward windows on scan order (12-02) | random patients | random 3x3 / windows trained on all others | random 0.764 | 0.761 / 0.812 | weakened: the batch-label link it cites is mostly O1; within AEGIS-2 none (p 0.33) |
| 4 | hold out scan periods, not random (12-03) | random | as 3 | benign 8-58% by period | without replicate first arrays p 0.034, last-array 0.089 | weakened (same cause) |
| 5 | Class-dependent Recording (12-02) | no marker | chi-sq by day | p 4e-7, 6%-65% | 3e-5; 0.089 with last arrays | weakened: the marker's 65% day is an artefact of a curation choice |
| 6 | under-half windows (12-03) | - | superseded by 7 | - | - | stands (superseded) |
| 7 | drop 2 AEGIS-1 windows (12-03) | keep (a) | forward / within-batch CV | 0.492/0.577 | 0.486/0.577; random CV inside the 2013-01 AEGIS-1 arrays only 0.569 | stands, reason misread: the 2013-01 batch is low-signal in itself, not "earlier patients don't carry"; replicate removal does not rescue it (0.487/0.562) |
| 8 | no gap (12-04) | E forced grouped | patient no. vs scan | rho 0.00 | 0.059 | stands; O2 supports reading the windows as batch hold-outs |

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

Read: dataset.py and README, the first round's decisions, all reports in this folder (devil's advocate, fresh panel,
blind reviewer, task gamer), principles.md, LEAK-13/17/30, USE-8/11, SPLIT-14/16/29/36, the marker's entry in
selection.md. One check of my own on the devil's advocate's table of all 680 arrays: benign share by
scan day with each patient's first vs last array (table under point 2).

Position: ship. Every past decision stands or survives with a reworded reason. The devil's advocate's O1 is real and
I concede it, but its remedy is a one-line definition fix that changes no window, no test row and no decision.

**1. The test side does not move under O1, so the split decisions (3, 4) stand**

- Claim: whichever array a replicate patient keeps, every test row and every training set is the same patient set.
- Evidence: all 23 replicate patients are AEGIS-1, all five test windows are AEGIS-2 (task gamer, DA). Every window
  trains on all of AEGIS-1, so first vs last array changes values of training rows only, not which patients sit on
  which side. Within AEGIS-2 the benign share by day is flat (DA: p 0.33). Forward mean AUC: first arrays 0.796, last
  arrays 0.809 (DA), a shift of 0.013 against a spread of 0.667-0.871 between windows.
- The forward split never rested on the 65% day alone. It rests on the tree walk (SPLIT-36 Should; Clinical Study ->
  rebuilt order -> L-ORDER.windows; the split auditor confirms "right with notes") and on the scan signature within
  class, AUC 0.84-1.00 (a batch effect that exists whatever the label share; column auditor: every cluster group
  tells the cohort at 0.999-1.000). SPLIT-16 (Must) ranks a measured order before grouping or IID, and the domain
  practitioner calls the design ("locked on AEGIS-1, applied to new samples in a central lab") closer to practice
  than IID.
- It is not lenient: forward is 0.017 below "all other days" at equal size (split auditor), and the task gamer found
  no exploit beyond noise (0.789 honest; best exploit +0.015, not established).
- Outranks: DA's "weakened" verdict on 3 and 4 by "independent failures are not conflicts" in reverse: one weakened
  piece of evidence does not undo a decision that has two independent grounds left.

**2. O1 conceded; mildest remedy is "fix the definition": keep the last array (DA option b)**

- Concede: first vs last array is not decided by the use case. Both are hybridisations of the same specimen, so
  USE-11/LEAK-17 (Must) require one row per patient but do not pick which; QC does not pick either (corr to median
  0.989 vs 0.987, DA). The first-array choice concentrated 15 replicate benign patients on 2010-12-06, which is a
  curation-made share by day, the kind LEAK-13 (Must) asks us to remove when a recording dates the row and the date
  tells the class.
- My check of the effect (days with >= 10 kept arrays, benign share):

  | choice | AEGIS-1 days | AEGIS-2 days |
  |---|---|---|
  | first array (shipped) | 6% (2011-06-21) to 65% (2010-12-06) | 17% to 32% |
  | last array | 4% (2011-02-24, n 28) to 37% (2013-01-17) | 17% to 32% (same) |

- Remedy (principles, remedy ladder: fix the definition before a note or exclusion): switch to the last array, same
  639 rows, same windows and cutoffs, +0.013 mean AUC; then re-run the marker's numbers. Option (d) (keep first,
  name it) is acceptable too but leaves a curation-made concentration in every window's training side for no gain.
- This is a new issue for the curator (the DA's O1), not a fall of any recorded decision.

**3. The `Class-dependent Recording` marker (5) stands; its numbers need rewriting**

- Claim: the marker's two questions (selection.md: does the recording vary within the group, and is the group scored
  across or within) are still answered yes / across after O1 is fixed.
- Evidence: the recording varies by scan day within class (AUC 0.84-1.00; spike-ins track the batch); with last
  arrays the benign share still runs 4% to 37% across AEGIS-1 days and 17% vs 26% between the cohorts' test days, and
  the windows score across days. The sibling lung_cancer_epithelial_genexp ships with the same marker on the same
  mechanism (precedent checker, consistent).
- Concede: the 65% day and p 4e-7 are partly the first-array artefact (last arrays: p 0.089 by day). The note must
  also unmix by-day and by-period figures (claim auditor: "factor 7.2" is 57.5%/8.0% by period, not 65/6 by day).
  Text fix, not a decision change: the marker is a warning to the reader and costs nothing if mild.

**4. fRMA per array (2) stands**

- Evidence: LEAK-30 (Must when strong) says rebuild from unprocessed values when the source has them; the CEL files
  exist. Per-cohort RMA co-normalised every AEGIS-2 test array with the AEGIS-2 arrays that train it (numpy RMA MAD
  0.036 per cohort vs 0.143 pooled). Precedent: coad rebuilt; the sibling kept RMA only for lack of CEL files.
  DA reproduced the cost (0.796 vs 0.818) and judged it "stands (repair over exception)". The column auditor found no
  value depending on another row; the domain practitioner: fRMA "matches how a clinical assay processes one specimen
  at a time".
- Outranks the objection "no measured gain": the remedy ladder puts repair from the origin first, and a normalisation
  per cohort cannot be measured as harmless because it also removes the cohort offset (recorded).

**5. Dropping the two AEGIS-1 windows (7) stands, on a corrected reason**

- Concede: the recorded reason ("the earlier AEGIS-1 patients do not carry to them") is misread. DA: random CV inside
  the 2013-01 AEGIS-1 arrays scores only 0.569, so that batch is low-signal in itself; replicate removal does not
  rescue the windows (0.487 / 0.562).
- Defend the outcome: both windows train on 31.0% and 37.4%, under SPLIT-14's (Must) half-data floor, while the
  kept five are 46.6%-89.0% with one signed exception. A window no model can score even with in-batch training adds
  noise, not a measurement. Precedent checker's option (a): keep the drop, state the floor as the ground and the
  near-chance score as a note, so it does not read as selection by score. Text fix.

**6. No gap (8) and O2 (AEGIS-2 order is a batch order) stand with one sentence**

- Evidence: DA and split auditor both find no time order within AEGIS-2 (rho 0.059, p 0.28); both recommend keeping
  the split. The README already says "not later-enrolled patients"; follow-up is closed in completed trials, so no
  label arrives after a window start (SPLIT-10 as reworded on this case). Split auditor option (a): add to
  splits_comment that the order holds at cohort level and is a processing-batch order inside AEGIS-2. Relabelling to
  ForcedGroupedFromTemporal (b) would ship the same folds under another tag; nothing measurable changes.
- The blind reviewer's first concern ("describe the split honestly") is met by that sentence.

**7. Fit approximate (1) and columns stand**

- Fit: DA "stands", domain practitioner "agree with the definition": the gaps (all bronchoscopy patients, not the
  nondiagnostic subgroup; no age/smoking) are named in fit_reason as USE-8 (Must) requires; nothing in the release
  allows the reword's subset.
- Columns: column auditor finds no leak or cleaning problem; for the 2,904 intronic controls it recommends keep (A),
  since the batch sits in every cluster group (main 1.000) and the split, not a column drop, handles it. ROC AUC is
  the source's metric (MET-5) and kept by the practitioner.

**Summary for the mediator**

| Decision | Advocate |
|---|---|
| 1 fit approximate | stands |
| 2 fRMA | stands |
| 3 forward windows | stands (two independent grounds left after O1) |
| 4 hold out scan periods | stands (same) |
| 5 marker | stands, numbers rewritten after O1 fix |
| 6 under-half windows | superseded by 7 |
| 7 drop AEGIS-1 windows | stands, reason reworded to the floor |
| 8 no gap | stands, one sentence on O2 |
| O1 first array | conceded: new issue, recommend last array (b) |

**Rebuttal to the critic**

No new experiments; the numbers are from the reports and my first-vs-last table above (point 2).

| Critic | Answer | Why |
|---|---|---|
| 1 first array makes most of the batch label signal | concede | Same remedy as my point 2: keep the last array (LEAK-17/USE-11 Must need one row per patient but do not pick which; LEAK-13 Must). Same rows and windows, +0.013. Then re-run the issue-4/5 numbers. |
| 2 marker and period evidence weakened | concede the numbers; dispute dropping the marker | By the critic's own fact, re-hybridisation went to 22 benign patients and 1 cancer patient: a lab process tied to the class. The marker's definition covers exactly that ("a class ... was measured ... differently", selection.md, LEAK-13/LEAK-39). With last arrays, the benign share by day still runs 4% to 37% on AEGIS-1 days with 10 or more arrays. So the marker stays, renamed to that reason (the critic's own fallback). I concede that "nothing of it reaches the score" must be re-measured (0.013 mean; oldest window up to +0.076 with replicates removed). Decision 4 stands, as the critic agrees, on the split tree and SPLIT-16. |
| 3 AEGIS-1 windows dropped by score (SPLIT-15) | concede the reason, keep the outcome | Same as my point 5: precedent checker option (a), ground = SPLIT-14 floor (31.0%, 37.4%) with no exception beyond 46.6%; the score and the in-batch 0.569 stay as a note. Against restoring them (b): two more floor exceptions on a batch that scores 0.569 even in random CV inside it. That adds noise to the per-window scores, not spread. |
| 4 batch order inside AEGIS-2; reconsider the leaf | concede the comment; dispute the relabel | The order is real at the cohort step: all AEGIS-1 arrays come before all AEGIS-2 arrays, and inside AEGIS-1 the patient number rises with scan time (Spearman 0.358). Every window trains on AEGIS-1 and tests later batches, which is deployment as the practitioner describes it. The relabel (b) ships the same folds under another tag, and SPLIT-36 is a Should that the walk the split auditor confirmed ("right with notes") already satisfies. Split auditor option (a): a sentence in the splits comment. |
| 5 7.2 / p mis-paired | concede | Text fix after the row change; name the grouping with every p. |
| 6 intronic controls | concede the one line | Keep (column auditor A), with the line saying intronic probes measure the sample's RNA (CLEAN-22). |
| 7 fit | agree | Stands. |

Net: we agree on ship after changes and on the same changes. We differ on two points. On the marker, I say keep it renamed; the critic says keep it only if a re-test supports it. On the leaf, I say add the comment only; the critic says also reconsider the leaf and tag. Decisions 1, 2, 6 and 8 stand on both sides. Decisions 3 and 4 stand. Decisions 5 and 7 stand after rewording.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

Read: dataset.py and its curation notes, the first round's decisions, the panel context, every report of this round (devil's
advocate, split, column, claim auditors, domain practitioner, precedent checker, blind reviewer,
task gamer), the rules in knowledge-curation (LEAK-13, LEAK-17, USE-11, SPLIT-10, SPLIT-14, SPLIT-15, ORDER.order,
CLEAN-22). No new experiments: every number below is from the reports named.

Position: ship only after changes. The task is real (domain practitioner, blind reviewer, task gamer agree, no exploit
beyond noise). But one unargued row choice manufactures most of the class/batch link that three decisions (3, 4, 5)
cite, and one decision (7) rests on a ground SPLIT-15 forbids.

**1. Keeping each replicate patient's FIRST array creates most of the scan-batch label signal (LEAK-17 / USE-11 Must; LEAK-13 Must)**

- Problem: 23 patients have 2-4 arrays, 22 of them benign. Their first arrays sit on 2010-11-23 (4), 2010-11-24 (1),
  **2010-12-06 (15)**, 2011-02-24 (2), 2011-06-21 (1). The marker's 65%-benign day (2010-12-06, 17 benign of 26) is
  15 of these replicate patients. (devil's advocate O1.)
- Benign share by scan day, chi-square: as shipped p 3e-5; keeping each patient's **last** array p 0.089 (within
  AEGIS-1 0.105); dropping the 23 patients p 0.034; within AEGIS-2 (all test rows) p 0.33 as shipped.
- Effect on the task: every forward window trains on this benign-heavy pilot batch. Forward-window mean ROC AUC (L2 LR)
  0.796 with first arrays, 0.809 with last arrays (same rows); the oldest window (2013-11-20, trained on AEGIS-1 alone)
  0.667 -> 0.697 (last) / 0.743 (replicates left out of training). Random CV inside the 2010-11..2011-08 AEGIS-1
  arrays: 0.807 first vs 0.702 last: 0.10 of AUC is the early batch read as "benign" whenever it spans train and test.
- Why it was missed: LEAK-17/USE-11 settled *how many* rows per patient ("one test per specimen"), not *which*. Both
  arrays are one test of one specimen; USE-11 does not prefer the first. QC does not prefer it either (correlation to
  the cohort median 0.989 first vs 0.987 later; 3 first and 7 later arrays below the singles' 5th percentile). Nobody
  crossed the replicate list with the scan-day benign table, though both are in the notes.
- Note that no choice is neutral: re-hybridisation itself was given almost only to benign patients (22 of 23), a
  class-linked lab process. Any row choice places 22 benign patients on some days; the last arrays spread them over
  days that already hold many arrays (2011-06-21, 2011-08-19), the first arrays concentrate them on one pilot day.
- Remedy (mildest that works): keep the last array per patient (DA option b: same 639 rows, removes most of the
  class/day association, +0.013 mean AUC), state the reason in the row note, then re-run the issue-5 and issue-4
  numbers. Fallback: keep first arrays, but name the choice and its measured cost in the curation notes (DA option d).

**2. The marker and the scan-period evidence for decisions 4 and 5 are weakened by point 1 (LEAK-13 Must; "markers name the reason")**

- Decision 5 (`Class-dependent Recording`) cites "6% to 65% by scan day, factor 7.2 between scan periods, p 4e-7".
  The 65% is point 1's artefact; with last arrays the class/day link is not significant (p 0.089); inside the test
  cohort it never was (p 0.33). The in-class day signature (AUC 0.84-1.00) and the spike-ins (0.621) show a *batch*
  exists, not that it is *class-dependent*.
- Decision 4 (hold out periods, not random) cites the same "benign 8-58% between periods". The decision itself still
  follows from the split tree (forward windows, SPLIT-16 ranks temporal before IID) and from the batch alone, so I do
  not ask to reverse it; its stated evidence must be redone.
- Remedy: after point 1, re-test the class/day association. Keep the marker only if it survives, and then name what is
  class-linked (the re-hybridisation of benign specimens, point 1), not a day-level benign share. Otherwise replace it
  with a plain batch-effect note. Also re-measure "under the forward windows nothing of it reaches the score": point 1
  shows 0.013 mean and 0.03-0.08 on the oldest window does reach it.

**3. Two AEGIS-1 windows dropped because of their score (SPLIT-15 Must: "the evidence is statistics of the data, never a model's score")**

- Decision 7 dropped the 2013-01-17 and 2013-01-22/23 windows because "every model scored them near chance" (LR 0.492 /
  0.577), with the stated cause "the earlier AEGIS-1 patients do not carry to them".
- That cause is refuted: random CV *inside* the 2013-01 AEGIS-1 arrays scores only 0.569 (DA decision 7): the batch is
  low-signal in itself, not a failure to carry. Leaving the replicate patients out does not rescue it (0.487 / 0.562).
- Precedent: no SPLIT-14/15 case drops a window by its score; the sibling lung_cancer_epithelial_genexp met the same
  fact (oldest window below chance) and read it as evidence about the order, not as a reason to drop a window
  (precedent checker). SPLIT-15 also prefers windows in other years/periods; the two AEGIS-1 windows are the only test
  windows outside a 20-day span of one trial.
- Remedy (curator's choice, needs a CC line): (a) keep the drop but on a rule ground: both windows sit under the 50%
  floor (31.0%, 37.4%) and the curator grants no exception beyond the one at 46.6%, with the near-chance score and the
  within-batch 0.569 as a note only (precedent checker's a); or (b) restore them (7 windows, two exceptions), which
  SPLIT-15's spread preference favours. Either way the current reason text goes.

**4. Scan order is a batch order inside AEGIS-2, not an arrival order (ORDER.order; SPLIT-36 Should; SPLIT-10's processing-order clause)**

- AEGIS-2 deposit patient number vs scan time: Spearman 0.059 (p 0.28); every AEGIS-2 scan day spans ids ~300-639
  (split auditor, DA O2). AEGIS-1 0.358. All five test windows are AEGIS-2, within 20 days.
- So the "forward" windows are batch hold-outs of one trial plus one cohort step. Trained on all other days instead of
  only earlier ones: 0.812 (DA) / 0.809 (split auditor) vs forward 0.796 / 0.786; the cost sits in the oldest window,
  trained on AEGIS-1 alone. ORDER.order asks for a rebuilt order checked against something independent; the only
  independent dates (ClinicalTrials.gov periods) contradict it as arrival order, as the definition itself says.
- Remedy (mildest): keep the folds; the splits comment states that the order is checked at cohort level only and is a
  processing-batch order within AEGIS-2, and the `Non-IID (Temporal)` tag/leaf is reconsidered against
  L-FORCED.periods (`ForcedGroupedFromTemporal`), the sibling's leaf (split auditor option a or b). No score change.

**5. A mis-paired number in the marker note (claim audit; writing: claims must match their unit)**

- "6% (2011-06-21) to 65% (2010-12-06) by scan day, a factor of 7.2 between scan periods (chi-square p 4e-7)": 65/6 =
  11.8; 7.2 is 57.5%/8.0% by period (Nov-Dec 2010 vs Feb-Jun 2011). p 4e-7 was not reproduced under any stated
  grouping (by period 1.4e-7 / 2.6e-7, by day 3.0e-5, by month 2.8e-6).
- Remedy: text fix, but only after point 1/2, since the numbers change with the row choice; name the grouping with
  every p value.

**6. Intronic controls kept while other controls left (CLEAN-22 Must: columns leave for what they are)**

- 2,904 `normgene->intron` clusters (background level, median 5.5) carry little target signal (0.605, about the dropped
  spike-ins' 0.621) and batch perfectly like every group (column auditor). The control clusters left because they
  "measure the processing run, not the patient"; the antigenomic background clusters left at 0.487.
- I do not claim a leak: the batch is in every group, the main genes included (cohort AUC 1.000), so dropping them
  fixes nothing about the batch. The question is consistency of the stated reason: intronic probes do measure the
  sample's (pre-)RNA. Remedy: keep (column auditor's A) and add one line saying why intronic controls stay while the
  antigenomic background leaves; drop only if the curator reads them as process measures.

**7. Known and accepted, raised only so the weighing is explicit (USE-8 Must, fit approximate)**

- Population is all bronchoscopy patients (76% cancer), not the nondiagnostic intermediate-risk subgroup the test is
  for; no age/pack-years (the source's classifier used age); 10-21 benign per test window (domain practitioner, blind
  reviewer). Decision 1 (approximate fit) stands; nothing is cuttable from the release. No change asked; with point 1
  the small benign counts are one more reason the oldest window's 0.03-0.08 swing matters.

**Summary of what I ask**

| # | Decision touched | Ask |
|---|---|---|
| 1 | row choice (no issue argued) | last array per patient (or name the first-array choice and its cost); re-run 4/5 numbers |
| 2 | 4, 5 weakened | re-test class/day link; marker only if it survives, naming the re-hybridisation |
| 3 | 7 | reason by floor/no-exception, or restore; current reason refuted |
| 4 | 3, 8 | splits comment: batch order within AEGIS-2; reconsider leaf/tag |
| 5 | 5 text | fix 7.2 pairing and p grouping after 1 |
| 6 | controls (no decision) | keep intronic, state why |
| 7 | 1 | stands; no change |

Stands in my reading: 1 (fit), 2 (fRMA; cost 0.02, repair over exception), 6 (superseded), 8 (no gap, consistent with
SPLIT-10's processing-order clause).

**Rebuttal to the advocate (one round)**

No new experiments; numbers from the reports and the advocate's own table. Marker definition read in selection.md.

| Advocate point | Reply |
|---|---|
| 1. Test side unchanged; 3, 4 stand on the tree walk and the in-class batch | **Concede the outcome**: the split does not change, and I asked for no reversal (my point 2). **Dispute one sentence**: "changes values of training rows only" is not "no effect". The training side is where the effect sits: oldest window 0.667 -> 0.697 (last) / 0.743 (replicates out), mean +0.013. So the curation note "under the forward windows nothing of it reaches the score" is wrong as written and must go (LEAK-13: "first measure how much the fix removes"). Decision 4's recorded evidence (benign 8-58% by period, p 4e-7) still has to be replaced. |
| 2. O1 conceded, last array | Agreed: last array (DA b), same rows and windows; a new issue for the curator, not a fall of a recorded decision. |
| 3. Marker stands, text only | **Dispute.** The marker requires "a class, or a grouping that carries the target" (selection.md). With last arrays the grouping barely carries it: by day p 0.089, within AEGIS-1 0.105, within AEGIS-2 0.33; the cohorts are 74% vs 78% cancer. The advocate's 4%-37% range across AEGIS-1 days is a range of small binomial counts that the chi-square reads as compatible with no difference. The in-class signature (0.84-1.00) and the spike-ins show a batch, which answers the marker's first question (the recording varies) but not its premise (the grouping carries the target). The only class-linked recording left is the re-hybridisation of 22 benign specimens, which the last-array row choice moves but does not remove. So: **reopen**, not text fix. Options for the curator: keep the marker, naming re-hybridisation and a weak day trend (p ~0.09); or drop it for a plain batch note. The sibling precedent had a clear 6% -> 81% trend along scan order; aegis would no longer match it. |
| 4. fRMA stands | Concede (my brief agreed). |
| 5. Drop of AEGIS-1 windows stands, reason moved to the floor | **Partly concede.** Option (a) is acceptable if the CC line names the floor and the curator's refusal of a second exception as the ground. **Dispute the added argument** "a window no model can score adds noise, not a measurement": that is the model's score again, the ground SPLIT-15 (Must) excludes, and the sibling read the same fact as information about the order. SPLIT-14 allows 30-50% as the curator's call and SPLIT-15 prefers windows in other periods, so (b) restore stays a live option. This is a curator decision to reopen, not a text fix. |
| 6. No gap stands; O2 gets one sentence | Concede no gap (SPLIT-10's processing-order clause). Concede the splits-comment sentence (split auditor a) as the remedy. Keep one note: the `Non-IID (Temporal)` tag overstates what is a cohort step plus batch hold-outs (ORDER.order asks for an arrival order checked against something independent, and none exists inside AEGIS-2). Low stakes, the folds don't change; I leave the tag to the curator. |
| 7. Fit and columns stand | Concede fit (1) and intronic keep (A), with one line saying why they stay (my point 6). |

Net after rebuttal: agreed between us: last array (new issue), fRMA, fit, no gap, splits-comment sentence, text fixes
(7.2 pairing, p grouping). Still disputed: whether the marker survives the last-array fix (reopen), and the ground for
dropping the AEGIS-1 windows (reopen; floor-with-CC acceptable, score not).

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

Data: the shipped table (639 kept arrays, lung_cancer and scan_date).

| claim | source | result |
|---|---|---|
| benign 6% (2011-06-21, 18) to 65% (2010-12-06, 26) by scan day | dataset.py curation note (Class-dependent recording), claims.md 20 | holds for days with >=10 arrays (1/18 = 5.6%, 17/26 = 65.4%); days of 1-2 arrays run 0-100% |
| "a factor of 7.2 between scan periods" | same sentence | refuted as written: 65/6 = 11.8. 7.2 = 57.5%/8.0%, i.e. the scan-period figures |
| benign 8% to 58% between scan periods, factor 7.2 | review answer (claims.md 41) | holds for periods Nov-Dec 2010 (23/40 = 57.5%) vs Feb-Jun 2011 (4/50 = 8.0%); ratio 7.19 |
| chi-square p 4e-7 | both | by period near (1.4e-7 with 5 periods, 2.6e-7 with 6); by scan day p 3.0e-5, by month 2.8e-6. Not reproduced exactly; grouping never stated |

Verdict: no contradiction in the data, a mixed sentence. Both ranges are true for their unit, but the dataset.py sentence pairs the by-day range with the by-period factor and p. Mildest remedy: in the curation note write "6% to 65% by scan day (days of 10 or more arrays); 8% (Feb-Jun 2011) to 58% (Nov-Dec 2010) by scan period, a factor of 7.2 (chi-square p ~1e-7)", naming the periods. Nothing changes for the split or the marker.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

Verdict: columns fine; no leak, no cleaning problem. One question for the curator.

Files: the GEO release has the series matrix and GSE66499_RAW.tar only; both are read (the matrix's RMA table is left out, with a reason: LEAK-30).
Series-matrix sample fields: 35 lines, only title, gsm, supplementary file (per array), gender, cancer_yes_no vary; tissue and everything else are constant (checked on the file).

| column | meaning | known at prediction? | dtype and cleaning | verdict |
|---|---|---|---|---|
| sex | GEO `gender` | yes | categorical Male 408 / Female 231, no missing | fine |
| scan_date | CEL header scan day | lab date; not a feature (temporal `on`) | timestamp | fine (order only) |
| lung_cancer | target, Y/N decoded to Yes/No | target | 487 Yes / 152 No | fine |
| 28,326 `main` clusters | gene-level fRMA, per array | yes (brushing) | float, 0 NaN, 0 constant, 0 exact duplicates | fine |
| 1,195 `normgene->exon` | housekeeping exon controls | yes | float | fine |
| 2,904 `normgene->intron` | intronic background controls (median level 5.5) | yes | float | question (below) |
| 216 untyped (IDs 8180192-8180418) | unknown (no type in pd.hugene 3.14.1) | yes | float, median level 8.0 | fine; record says 227 untyped on the platform, 11 of them leave as copies |

Preprocessing: fRMA per array with frozen vectors from other studies, no value depends on another row of the release; no selection by the target; controls (affx, antigenomic bgp) and probe-identical copies dropped by annotation only.
Strongest single cluster: |AUC-0.5|+0.5 = 0.689 (7989501); nothing near-perfect.

Per group, L2 LR, random 3-fold, orientation only:

| group | n | target AUC | cohort (AEGIS-1 vs 2) AUC | median univariate within-class cohort AUC |
|---|---|---|---|---|
| main | 28,326 | 0.758 | 1.000 | 0.572 |
| normgene->exon | 1,195 | 0.666 | 1.000 | 0.610 |
| normgene->intron | 2,904 | 0.605 | 1.000 | 0.585 |
| untyped | 216 | 0.674 | 0.999 | 0.569 |

Every group, the main genes included, tells the scan batch perfectly, so dropping the control clusters removed no batch signal; the split (whole scan days, forward) is what keeps it out, as the record says.

Question (curator): the 2,904 intronic controls are background-level probes that carry little target signal (0.605, about the dropped spike-ins' 0.621) and batch like everything else. Options: A keep (they measure the sample's RNA, like the exon controls; current state; recommended, since the batch is in every group and the split handles it); B drop them with the controls for consistency of the "measures the process" reason.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

Verdict: **right with notes**. The holdout itself (whole scan days, tested on AEGIS-2, trained on what was scanned
before) is sound; the leaf's premise, an arrival order, holds only at the cohort step.

**Tree walk**
Clinical Study -> CLI.meets: later patients examined the same way (the use case is the commercial test at any centre;
no centre id, so the Place step cannot run) -> CLI.dated: no -> ORDER.order: rebuilt order = CEL scan date. The
definition names L-ORDER.windows. ORDER.order asks for an *arrival* order checked against something independent.
The only independent dated facts (ClinicalTrials.gov periods: AEGIS-1 2009-2013, AEGIS-2 2010-2015) contradict
scan order as arrival order, and the definition says so itself ("not later-enrolled patients").

**Finding 1: within AEGIS-2 the scan order is a batch order**
Deposit patient number (title) against scan time, first arrays only:
| cohort | n | Spearman pid~scan | p |
|---|---|---|---|
| AEGIS-1 | 298 | 0.358 | 1.9e-10 |
| AEGIS-2 | 341 | 0.059 | 0.28 |
Every AEGIS-2 scan day spans nearly the whole id range (299-639).
Caveat: the id is a deposit index (AEGIS-2 continues at 299), not proven enrolment order, so this is weak evidence;
but nothing supports a time order inside AEGIS-2. Under ORDER.order = no the walk reaches FORCED.test (not flat:
benign share 6%-65% by day) -> L-FORCED.periods (ForcedGroupedFromTemporal), the leaf of the sibling
lung_cancer_epithelial_genexp, which also orders by scan.
Options: (a) keep L-ORDER.windows, write in splits_comment that the order is checked at cohort level only and is a
processing-batch order within AEGIS-2 (recommended: the split is unchanged and stricter than periods); (b) relabel
L-FORCED.periods with a ForcedGroupedFromTemporal time basis, same folds; (c) (b) plus more folds of whole days,
training on later days too.

**Finding 2: forward vs any other days (L2 LR C=0.001, standardised)**
| window (test n) | forward | all other days | other days, forward's train size |
|---|---|---|---|
| 12-10 (70) | 0.810 | 0.810 | 0.810 |
| 12-04/06 (44) | 0.815 | 0.829 | 0.829 |
| 11-27 (109) | 0.780 | 0.820 | 0.769 |
| 11-26 (38) | 0.846 | 0.829 | 0.814 |
| 11-20/21 (80) | 0.680 | 0.759 | 0.794 |
| mean | 0.786 | 0.809 | 0.803 |
The forward order costs 0.017 at equal size, almost all in the oldest window, trained on AEGIS-1 alone (a cross-cohort
test). Information, not a problem: it shows what the "temporal" label measures here is the cohort/batch step.

**Checked, nothing new**
5 windows of a 60 target, the 46.6% floor exception, no gap (completed trials, closed follow-up), whole days per side,
scan_date no input, splits.parquet matches the cutoffs. One row per patient (first array) removes the recurring units.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

Actor: the interventional pulmonologist who has just done a bronchoscopy on a smoker with a suspicious lesion and
must decide, if the bronchoscopy is nondiagnostic, between CT surveillance and a further invasive test (TTNA,
surgical biopsy). Read: dataset.py, README, record front matter and ## Comments (not ## Review), the panel context,
use_case.md (USE-1, 3, 5, 6, 8, 9, 10, 11), metrics.md (MET-1, 5-9). No experiments run (none needed for these
questions). Domain knowledge: Silvestri et al. 2015 NEJM; Whitney et al. 2015 BMC Med Genomics; the later Percepta
practice (CLIA single-sample assay, now RNA-seq "Percepta GSC"), from my own knowledge, not re-fetched.

**Fit: approximate (agree with the definition)**
The brushing, the moment and the label are real; the gap is the population and the missing clinical inputs, both
already named in `fit_reason`.

**The five questions, as the pulmonologist**
1. Inputs. I have the brushing (taken during the procedure, before any result) and sex: legitimate (USE-3, USE-6).
   I would always also have age, pack-years, current/former status, lesion size and location, and a pretest
   probability (Mayo/VA model); none ship. The source's classifier used age as its one clinical input, and the
   Percepta report is read against the pretest risk (it is indicated only at intermediate risk, roughly 10-60%).
   So a model here cannot reproduce the actual decision input set; it is a "genomics alone" task. Ranked gap 2.
   The scan date is correctly no input (a lab date I never hold).
2. Target. Cancer within the bronchoscopy or 12 months of follow-up is what I act on (USE-5). A probability is what
   I want; the clinical product turns it into "low risk" (downgrade to surveillance) at a high-NPV threshold.
3. Row and test data. One patient, one first array, one decision: right (USE-11). The real decision happens only in
   the nondiagnostic subgroup (about 4 in 10 AEGIS patients per Silvestri 2015, recalled), where cancer prevalence is
   lower than the 76% shipped; the subgroup cannot be cut (no bronchoscopy result released). Ranked gap 1: the score
   is on a broader, more cancer-heavy population (USE-8 "selection the setting does not share"). Test on a later
   trial and later array batch, trained on the earlier one, is what deployment looks like (locked on AEGIS-1,
   applied to new samples in a central lab); arguably closer to practice than IID.
4. Would I use it. fRMA per array matches how a clinical assay processes one specimen at a time with frozen
   references: a good choice, it removes the "normalised with the test cohort" artefact. I would distrust any model
   whose score rides on the scan-day batch (the Class-dependent Recording marker): with only one or a few scan days
   per window, part of the score difference between models may be batch robustness rather than biology. That is
   real-world relevant (lab drift), not a defect. Minor: the platform (HuGene 1.0 ST microarray) is superseded by
   RNA-seq in the current product; the biology (airway field of injury) carries over, the feature space does not.
5. Metric: partly. ROC AUC is the source's deliberate criterion (MET-5: Whitney build by cross-validated AUC,
   Silvestri report it per cohort) and threshold-free (MET-8), so it is defensible. My decision, though, lives at
   the high-sensitivity end (rule-out: sensitivity ~88-89%, NPV ~91%, specificity ~47% in Silvestri). The source
   fixes the locked classifier's cut-off, but as a score of that classifier, not as a probability or cost a new
   model could reuse, so MET-7 does not license a threshold metric; partial AUC or specificity at 90% sensitivity
   would score my decision more closely but is not the source's and would be noisy on test windows of 38-109
   patients with 10-21 benign. Keep `roc_auc`; log loss would additionally reward calibration, which I need for a
   risk number but which the shifted prevalence (gap 1) would distort anyway.

**Gaps ranked by how much they change the task**
1. Population: all bronchoscopy patients, not the nondiagnostic intermediate-risk subgroup (prevalence 76% vs lower).
2. No age / smoking / lesion size / pretest risk: the real decision combines them; the source's model used age.
3. Small benign test counts per window (10-21) make the AUC per window coarse; scan-batch effects ride on it.
4. Obsolete platform (microarray vs today's RNA-seq assay): small, the task is unchanged.

**What an expert would change**
Nothing cuttable from this release: the bronchoscopy result and clinical covariates are not deposited. If a later
release with age/pack-years exists (none found in this round, not searched further), prefer it. Keep fRMA, keep the
forward-on-scan-order split, keep ROC AUC.

**Verdict**
Real use case (a commercial rule-out test, Percepta, used in practice as a lab-developed test), fit approximate, metric partly scores the decision
(ROC AUC kept; specificity at fixed high sensitivity would be closer but is not fixed by the source). Ship.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: would benchmark changed.** Real, clean data; moderate signal matching the paper; a good wide clinical task.
But the "temporal" split is effectively a lab-batch split, and it tests on few negatives.

**The task:** current/former smokers undergoing bronchoscopy for a suspicious lesion; normal-appearing mainstem
airway brushings on Affymetrix HuGene 1.0 ST (32,641 gene columns, RMA log2 1.5–14.6, no missing). Target: lung
cancer diagnosis within 12 months, 487 Yes / 152 No. Only other input `sex`. The 639 rows are the paper's validation
patients (298 AEGIS-1 validation, 341 AEGIS-2); the classifier's training set is not included. Use case: after a
non-diagnostic bronchoscopy, decide on invasive work-up.

**Concerns (ranked)**

1. **`scan_date` is the array scan date, not a patient or label date.** 19 distinct days, up to 109 arrays/day; two
   blocks: late 2010–mid 2011 + early 2013 = 298 rows (AEGIS-1); 2013-11-20 to 2013-12-10 = 341 rows (AEGIS-2). Date
   order = lab processing order ≈ cohort membership. With date-ordered expanding windows (reconstruction: last 5 of 10
   chunks) all 5 test windows fall within three weeks of AEGIS-2 scanning, and some AEGIS-2 arrays are in training.
   Batch effects are strong: expression separates early vs late scan half with AUC 0.99. Change: describe the split
   honestly; better, train AEGIS-1 → test AEGIS-2 as the paper did, or group by scan batch.
2. **Few negatives per test window:** ~64 rows, 12–19 negatives each; logistic-regression AUC per window 0.70–0.87, a
   spread of about one SE; 152 negatives in total.
3. **Class rate shifts by scan batch:** 0.43 late 2010, 0.91–0.94 first half 2011, 0.72–0.78 in 2013. Scan date alone
   AUC 0.675 in test window 1 (0.55 overall). No batch of ≥5 arrays is all one class, so mild.
4. **Not the classifier's decision population:** the decision concerns the 272 patients with a non-diagnostic
   bronchoscopy, not identifiable here; the published classifier also uses age, absent (GEO has gender and cancer
   status only). Still valid as a pure-expression task.
5. **Repeat arrays undocumented:** GEO has 680 array files for 639 patients; one row per patient kept; no exact or
   near-duplicate rows found.

**Checks that passed**

| Check | Result |
|---|---|
| `sex` vs expression | 408 M / 231 F; top sex genes cluster perfectly with `sex` |
| Random 5-fold AUC | logistic regression 0.77, LightGBM 0.72 |
| Paper's reported AUC | 0.78 (AEGIS-1), 0.74 (AEGIS-2) |
| Columns known only after prediction | none: expression measured at bronchoscopy, before the 12-month label |

**Could not check**

Which repeat array was kept or whether repeats were averaged; how the benchmark builds its 5 windows (assumed equal
date-ordered chunks); whether RMA was normalised jointly across cohorts (the source says only "RMA normalization").

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

Verdict: no exploit beats the honest model beyond noise.

Kit: 639 rows (152 No / 487 Yes), 32,641 gene columns + sex, 19 scan days. Test windows are 1-2 scan days in late 2013; the last fold (r4) trains on exactly the first 298 rows (= AEGIS-1 count); all test rows are AEGIS-2.

**Honest baselines (ROC AUC)**

| Model | r0 | r1 | r2 | r3 | r4 | Mean |
|---|---|---|---|---|---|---|
| LightGBM default | 0.770 | 0.749 | 0.626 | 0.714 | 0.559 | 0.684 |
| L2 logistic (C=0.01, standardised on train) | 0.810 | 0.829 | 0.781 | 0.839 | 0.684 | 0.789 |

Random-column noise: LightGBM 0.674-0.684, logistic 0.789-0.790.

**Exploits vs. 0.789**

| # | Exploit | Honest | Exploited | Gain per split | Deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Smooth predicted rank with ±5 file-order neighbours (w 0.5) | 0.789 | 0.804 | 0 to +0.027 | No | Shuffle rows within scan day |
| 2 | PCA(100) on train+test | 0.742 | 0.751 | -0.038 to +0.044 | No | none (below 0.789) |
| 3 | Z-score test window by its own stats | 0.792 | 0.791 | ±0.009 | No | none |
| 4 | Centre test window | 0.792 | 0.792 | 0 | No | none |

Exploit 1 is not established: label runs in file order only on the last two scan days (runs-test z -1.67, -1.73; other 13 days |z|<0.7); +0.015 is the best of 8 settings chosen after scoring; shuffled-order controls 0.754-0.780 vs 0.777 on real order for the same setting.

Batch effect is strong (train vs test separable at AUC 0.95-1.00), but each test window is one scan batch and AUC is within it, so batch shifts cancel.

**Flaws that hurt an honest model**
None. Dropping AEGIS-1 rows from training lowers the score (0.731 vs 0.789). Per-sample normalisation 0.786; centring each training scan day 0.792.

**Attacks that found nothing**
Row position 0.467/0.533; scan date 0.452; format-only features 0.525 (5 decimals, no NaN, no sentinels); max cross-split row correlation 0.82 (one pair); kNN label k=1/5/15: 0.547/0.637/0.626; test-side expression smoothing 0.766; sex alone 0.545; no weights; scan_date excluded from features.

Not ranked: GEO GSE66499 lists cancer status per sample, so expression matching would return labels (lookup, not a task flaw). GEO has 680 arrays for 639 patients; repeats are all AEGIS-1 patients, so stay in training.

**Could not check**
Whether GEO RMA was run across all 680 files jointly (test rows influencing training values); why rows are ordered as they are within a scan day.

Sources: GEO GSE66499; Silvestri et al., NEJM 2015, doi:10.1056/NEJMoa1504601.

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

Inputs: dataset.py, README.md, record front matter + `## Comments` (CC lines 2026-12-02..04), the panel context,
the decision register (2026-12-12). Not read: `## Review`, decisions.md, debated.json.
Register flags naming aegis: only the broad SPLIT-14 / SPLIT-8 opposite_outcomes groups (85/2 and 65/4 keeps);
no aegis-specific drift or third-exception flag.

| Decision (CC) | Verdict | Closest precedents |
|---|---|---|
| fRMA per array in place of per-cohort RMA (12-02, issue 2 B) | consistent | LEAK-30 table: rebuild from unprocessed values when the source has them (coad); lung_cancer_epithelial_genexp kept RMA (Lennart 10-19) only because GSE4115 has no CEL files, "revisit if raw arrays appear" |
| `Class-dependent Recording` for scan batches, shipped (12-02, issue 5 B) | consistent | lung_cancer_epithelial_genexp (same research line, cancer share 6%->81% along scan order, same marker, ships); gallstone (marker, keep) |
| Temporal forward windows on scan order, not random (12-03, issue 4 C) | departs from sibling, with a stated reason | sibling ships grouped by scan period (ForcedGroupedFromTemporal, 11-12) because 187 arrays cannot score forward windows; aegis has 639 patients and windows of >=33 patients. SPLIT-16 order (temporal before grouped) favours aegis. |
| Floor exception: 2013-11-20 window on 46.6% (12-03) | consistent | SPLIT-14 amendments: nhamcs_ed_death_after_triage 39.5%, wisconsin 40.6%, ashrae 49.47% (all one window under the floor beside others above) |
| No gap on the scan order (12-04, issue 8 A) | consistent (self-precedent) | SPLIT-10 wording of 2026-12-04 (9643656e) was written on this case; the SPLIT-10 cases table lists aegis as the case. No independent precedent yet: the second dataset with a processing-order split will be the real test. |
| Drop the two AEGIS-1 windows because every model scored them near chance (12-03, issue 7 b) | departs, reason stated but score-based | SPLIT-14 window choice: windows follow use case, length, gap, floor, and prefer spread over walking back from the newest; no rule or case drops a window for its score. The sibling met the same fact (oldest window "below chance whatever trains") and took it as a reason the forward design fails, not to drop the window. Remaining five windows lie within 20 scan days, all AEGIS-2. |

**Reflection prompt (the one departure without a rule-backed reason)**

Should the AEGIS-1 windows be dropped because models score them near chance?

**Problem:**
* The five shipped windows (2013-11-20..12-10) all test AEGIS-2 arrays scanned within 20 days; the two AEGIS-1
  windows (37.4%, 31.0% train) were removed after every model scored them near chance.
* SPLIT-14 picks windows by use case, length, gap and floor, and prefers spread windows; no case drops a window by its
  score. A window that no model can score is either a valid finding (the relation shifts between batches) or a
  sign the order is not a usable time axis.
* lung_cancer_epithelial_genexp read the same fact (oldest window below chance) as evidence against forward windows
  and went to grouped scan periods.

| Option | Pro | Con |
|---|---|---|
| a. Keep as decided; the distinguishing fact: the AEGIS-1 windows train on 31-37% (below the 30%-exception band's comfort) and test the other trial's batch, so their failure is the floor, not the score | five scorable windows, already signed off | reason in the record is the score, not the floor; reword needed |
| b. Restore the AEGIS-1 windows (7 windows) | windows spread over both trials; no selection by score | two windows near chance add noise; both under the floor |
| c. Grouped by scan period, as the sibling | consistent with the sibling's design | discards a working forward order on 639 patients (SPLIT-16 ranks temporal first) |

Recommendation: a, with the splits comment stating the floor (31.0%, 37.4%) as the ground and the near-chance score
only as a note, so the drop does not read as a choice by score.

Rules: SPLIT-14 (window choice, floor), SPLIT-16, SPLIT-10, LEAK-30, principles.md "Consistent judgement".

</details>
