---
unique_name: raman_serum_prostate_cancer
name: Prostate Cancer SERS Serum
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> 2nd Tier
priority: 3
decision_markers:
- Selection Bias
- Too Small
- Available on Request
tags:
- AI-Filled (Verify)
- Non-IID (Grouped)
- Tiny Data
- Many features
- Spectral Data
- 'Samples: Unknown'
- 'Entities: Recur'
- Clinical Study
collections:
- RamanBench
original_source: Other
year: '2024'
collection_period: Unknown
domain: medical & healthcare
required_split:
- Grouped (NON-IID)
problem_type: Multiclass Classification
source_links:
- https://doi.org/10.1016/j.xcrm.2024.101579
- https://figshare.com/articles/dataset/ComFilE_for_PCa/28107395
- https://arxiv.org/abs/2605.02003
- https://doi.org/10.6084/m9.figshare.28107395.v1
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

CC (2026-11-25, Andrej): `TBD -> 2nd Tier` becomes `TBD -> Yes`. Selection and confounding are the only reasons the screening held it back: gap, use case and source are all plus, and the shape is 62 participants with about 200 spectra each. The controls from a check-up centre against patients from urology, a possible batch by class and the public subset of 424 participants are questions a probe settles while the dataset is added, not before. The `Selection Bias` marker stays until it is.

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> 2nd Tier`, priority 3: a clinical liquid-biopsy task (prostate cancer against benign hyperplasia and controls from serum SERS spectra) from a Cell Reports Medicine study, but the public release holds 62 of the 424 participants, about 200 spectra each, the controls came from a check-up centre while the patients came from urology, and the groups may have been measured in different batches.
- Source: Bi, Wang, Xue, He, Liu, Chen et al., "SERSomes for metabolic phenotyping and prostate cancer diagnosis", Cell Reports Medicine 5(6), 2024 (https://doi.org/10.1016/j.xcrm.2024.101579; full text PMC11228451). The spectra are on figshare as "ComFilE for PCa" by Bingsen Xue (https://doi.org/10.6084/m9.figshare.28107395.v1, 2024-12-30, CC BY 4.0; description only "The SERS serum spectra of Prostate Cancer, Benign Prostatic Hyperplasia and Control"), released with the ComFilE paper (Xue et al., Nature Machine Intelligence 2025, https://doi.org/10.1038/s42256-025-01027-5). As published on figshare (file list read): 63 PyTorch tensor files of about 581 kB, one per serum sample, prefixed [1] (24 files), [2] (23) and [3] (16); raman-data reads 62 distinct samples ("1Ag125 ships both baseline-corrected and not"), about 200 spectra x 724 points (600-1800 cm-1) each, 12,601 spectra in RamanBench (whose axis is an index 0-724). The paper's cohort is larger: "A total of 424 clinical samples were collected for this study"; data statement: "All data is available from the lead contact upon request" and "the model weight and partial test dataset have been deposited". The file counts (24/23/16) are close to the internal test cohort (24/23/21 PCa/BPH/control), so the release is probably part of it (inference).
- Use case: a urologist decides on biopsy for a man with suspected prostate disease, with a serum test the paper says "dramatically improves the diagnosis of PCa ... compared to conventional biomarkers, like prostate-specific antigen (PSA)"; "Each BPH and PCa patient has been confirmed by transrectal prostate biopsy". Fit direct for PCa against BPH, approximate for the controls. Regime grouped by participant (200 spectra per serum sample; "All the samples were from distinct participants").
- Siblings and duplicates: `raman_comfile_stroke` (the same lab's ComFilE releases for Alzheimer's disease and stroke, same SERSome protocol, other participants); `prostate_cancer_detection` (NCI-FDA serum proteomics, retired) is another assay and source. No duplicate (grep over the records for SERSome, ComFilE, the DOIs). External collections: RamanBench (raman-data groups by participant; its macro-F1 near 1.0 on its own splits is no evidence for our task, EV-4).
- Better data: a candidate of the benchmark RamanBench; no new search (run brief).
- Papers and pages: Bi et al. 2024 (full text read: cohorts, methods, data availability); Xue et al. 2025 (title only); RamanBench Tables 3, 11; raman-data `FigshareLoader`.
- Metric: the paper reports accuracy as its headline ("a diagnosis accuracy of 80.8% on the internal test set and 73% on the external validation set") and "A ROC analysis and AUC were used to evaluate model performance for diagnosis", several side by side with no threshold fixed, so the fallback `log_loss` (MET-5, MET-6); RamanBench scores macro-F1. Inputs: the participant id as the group (in the file names).
- Risks for /add-dataset: `Selection Bias`: "104 samples (training: 73 controls, validation: 10 controls, test: 21 controls) were collected from the Physical Examination Center", the patients "from the urology department", cases and controls collected apart; class-dependent recording to check (LEAK-13 to LEAK-15): controls drawn at another site, and file-name patterns that differ across the groups (names of letters only occur under [3]), so a measurement batch may follow the class; the paper reaches 80.8% per participant, a reference for a probe that scores far higher; 62 participants and 16 in the smallest group, so 3-5 per class per grouped test fold (TP-5, TP-8); which prefix is which class is unverified; a binary PCa-against-BPH task would match the clinical decision better (USE-5); the full 424-participant cohort is "available ... upon request" (`Data Requested` if the curator asks); raw spectral bins weigh against (SEL-15).
- Priority: gap + (multiclass thin), use case + (diagnosis and the PSA comparison named by the source), source + (paper with full methods, figshare), shape 0 (62 participants), risk - (controls from another centre, a possible batch by class, a public subset).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the benchmark RamanBench (https://arxiv.org/abs/2605.02003).
- as published: 12,601 spectra x 725 wavenumber features; 3 classes (raman-data id: serum_prostate_cancer); target: diagnosis (PCa / BPH / control).
- Why: Classify prostate cancer, benign prostatic hyperplasia or healthy control from serum SERS spectra
- Notes: Raw Raman spectral bins (725 wavenumber points, 0-724 cm-1) as features; SEL-15 judges such signals case by case. 424 serum samples, ~200 spectra per sample (SERSome): grouped by patient. HF mirror: https://huggingface.co/datasets/HTW-KI-Werkstatt/RamanBench/tree/main/serum_prostate_cancer

## Review

**Outcome:** added as `raman_serum_prostate_cancer` and built; verdict dont (2026-12-03, Andrej): the folder is removed and the
record stays `TBD -> 2nd Tier` while the full cohort is requested (issue 1, a mix of C and D). The probe the record asked for has run
and it confirms the `Selection Bias` marker: **six numbers describing the recording — the spectrum's mean, spread,
extremes and baseline slope, with no spectral shape at all — reach 0.947 participant accuracy on prostate cancer
against controls.** The controls came from a check-up centre and the patients from the urology department, so class
and site are confounded by construction and no probe on this release can separate serum chemistry from recruitment
route. Within the one site, PCa against BPH, the ordering flips and the spectrum does the work. Everything else is
clean: no feature copies across train and test, no dominant single band, significant signal across participants
(permutation p = 0.010), a split gap of 0.201 that shows the grouping is needed, and 0 errors from the bundle checks.

**Main points:** All six issues are settled by the curator's marks of 2026-12-03, and the verdict is `dont`. The
dataset does not ship; it carries `Too Small` and `Selection Bias`, and the record is parked at `2nd Tier` rather
than retired, because the authors state the full 424-participant cohort is available on request and that cohort
would settle both the size and the confound. Issue 2 is settled the same way the size question had to be settled:
20 to 21 scored participants per test fold is looser than the `bacteria_id_raman` precedent that was retired at 25.
Issues 3 to 6 stand as implemented, so a later round that receives the larger cohort inherits a definition that is
already decided: the class mapping, the one differently prepared participant dropped, the detector edge channel
dropped, and the paper's wavenumber axis. No review panel ran in the first round.
Second round (2026-12-11, for Lennart): issues 7 and 8 (park, ship prostate cancer against hyperplasia on the main
series or retire; six corrections for any rebuild, which undo issue 4's drop of `1Ag124` and issue 5's reason).

**Issues for Andrej and Lennart:**

1. **Two of the three class pairings are separable from the recording alone. What should the task be?**

   * **Problem:**
     - Six numbers per spectrum that carry no spectral shape — mean, sd, min, max and a baseline slope and
       intercept — reach participant accuracy 0.947 on PCa against control and 0.877 on BPH against control.
     - Both of those comparisons cross a site boundary, and within the one site, PCa against BPH, the same six
       numbers drop to AUC 0.700 while the spectral shape rises to 0.826.
     - A SERS spectrum's intensity scale is set by the substrate, the laser focus and the sample spot, so this is
       the class-dependent recording the record feared[^1-rec].
   * **Evidence:** HistGradientBoosting, grouped 3-fold by participant:

     | comparison | sites | groups | scale (6) AUC | shape/SNV (724) AUC | scale participant acc |
     |---|---|---|---|---|---|
     | PCa vs BPH | one | 45 | 0.700 | **0.826** | 0.688 |
     | BPH vs control | two | 39 | 0.799 | 0.770 | 0.877 |
     | patients vs control | two | 61 | 0.821 | 0.806 | 0.837 |
     | PCa vs control | two | 38 | **0.879** | 0.933 | **0.947** |

     On the three-class task the same six numbers reach participant accuracy 0.622 against the full spectrum's 0.722,
     and on the declared metric they *beat* it: log_loss 1.001 against 2.191. With the labels shuffled across
     participants the model falls to 0.346, so the task is not an artefact outright — the signal is real, but a large
     part of it sits on the recording.
   * **Effect on the task:** as a three-class problem the benchmark partly measures which clinic a man walked into.
   * **Consistency:** the `Selection Bias` marker was added for exactly this pattern; `dermatology` carries it for a
     clinical-only cohort. Nothing in the copy ships a class that is separable from the recording at 0.947.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship three classes, marker documented | as built; these numbers go in the notes | the largest task; the signal is real | two of three pairings are partly a site classifier |
     | B | Ship binary PCa vs BPH | one site; shape beats scale; the clinical decision[^1-use] | the honest task | 45 participants, 15 test groups per fold: under the floor, see issue 2 |
     | C | Do not ship: `Too Small` + `Selection Bias` (implemented) | the folder is removed | consistent with bacteria_id_raman and raman_mlrod | loses a well-documented clinical dataset |
     | D | Ask the authors for the full 424-participant cohort | `Data Requested`; the paper says all data is available from the lead contact on request | 424 participants would clear the floor and let the confound be tested instead of assumed | slow, and may not come |

   * **Recommendation:** D, with C as the fallback. The released subset is only the study's internal test cohort; at
     424 participants the within-site task would be comfortably large and the confound testable. I would not defend
     A to a reviewer, and B fails the group floor. **Decision:** which of A to D?

   **Notes for the AI:** on B, filter to the two patient classes and the problem type becomes binary; the group floor
   warning will fire. On C, remove the folder and set the record to `No (Retired)`.

   **Andrej (2026-12-03, change):** I choose a mix of C and D. We do not Ship and add the tags, but we also keep the
   dataset as TBD 2nd Tier because of the issues we found here as well as the need to request data for the larger cohort.

   **Resolved (2026-12-03, Andrej):** C and D together. The folder is removed and the record carries `Too Small` beside
   `Selection Bias`, but the record is parked at `TBD -> 2nd Tier` rather than retired, because the paper states the full
   424-participant cohort is available from the lead contact on request and that cohort would settle both the size and
   the site confound. `Available on Request` records what the source offers; the request itself has not been sent.


   [^1-rec]: **LEAK-13** to **LEAK-15** (Must): a feature that records how the row was measured rather than what was
     measured, where the measurement follows the class.
   [^1-use]: **USE-5** (Should): the task matches the decision the user actually faces.

2. **61 participants give 20-21 test groups per fold. Is that enough, against the bacteria_id_raman precedent?**

   * **Problem:**
     - The three-class task has 61 participants and 20 to 21 test groups per fold, one group over the floor.
     - `bacteria_id_raman` was retired as `Too Small` at 50 scored patients and 25 per test fold, which is *more*
       test groups per fold than this dataset has.
     - The binary task of issue 1 option B has 45 participants and 15 test groups per fold, under the floor.
   * **Evidence:** 20 repeats x 3 folds, 61 groups, test groups per fold min 20 max 21. The row counts are large
     (12,201 spectra) but the scored units are participants, not spectra: 200 spectra of one serum are repeat
     measurements of one drop, and the split gap of 0.201 (IID 0.995 against grouped 0.794) is the measure of how
     near-copy they are.
   * **Consistency:** bacteria_id_raman `Too Small` at 50 patients / 25 per fold; raman_mlrod `Too Small` at 2 rocks.
     Shipping this at 20 per fold would be looser than both.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Large enough (implemented) | the dataset stays at 61 participants | the floor is met; 12,201 spectra | one group of slack, and looser than a retired precedent |
     | B | Too small | points to issue 1 option C or D | consistent with bacteria_id_raman and raman_mlrod | loses the dataset unless the full cohort arrives |

   * **Recommendation:** B, which points to issue 1 option C or D. **Decision:** A or B?

   **Andrej (2026-12-03, change):** Option B: Too small.

   **Resolved (2026-12-03, Andrej):** B. 20 to 21 scored participants per test fold is too few, and shipping it would
   be looser than `bacteria_id_raman` (retired at 25 per fold) and `raman_mlrod`. This is the second reason behind
   issue 1's C and D: the folder is removed and the full 424-participant cohort is what would clear the floor.

3. **Which prefix is which class is inferred, not stated.**

   * **Problem:**
     - The release names its files `[1]`, `[2]` and `[3]`, and its description only lists the three groups.
     - Nothing in the release or the paper states which prefix is which.
   * **Evidence:** the release holds 24/23/16 files by prefix; the paper's internal test cohort is "another distinct 68
     participants (24/23/21, PCa/BPH/control)". BPH matches exactly, PCa is one short because one participant ships
     twice, and the controls are five short. Participant codes made only of letters (`LJW`, `WSX`, `XSB`, `ZGQ`,
     `ZXY`) occur under `[3]` alone, which fits controls recorded at the check-up centre rather than in urology.
   * **Effect on the task:** if the order were wrong the labels would be permuted and the dataset meaningless.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the mapping, evidence in the notes (implemented) | as built | the counts and the code patterns agree | still an inference |
     | B | Ask the authors to confirm | one mail, can ride with issue 1 option D | settles it | slow |

   * **Recommendation:** A if the dataset stays as it is, B if it ships. **Decision:** A or B?

   **Resolved (2026-12-03, Andrej):** A, as implemented: `[1]`, `[2]`, `[3]` read as PCa, BPH and control, with the
   file counts and the control code pattern as the evidence, and the inference stated in the notes. A confirmation from
   the authors rides with the request for the full cohort rather than being asked on its own.

4. **One participant ships only baseline-corrected, and I dropped it.**

   * **Problem:**
     - 61 of the 62 participants ship a `NoBase` file, the spectra before baseline correction.
     - `1Ag125` ships both, and we take its `NoBase` copy.
     - `1Ag124` ships only the corrected file.
   * **Evidence:** keeping it would put one differently prepared participant beside 61 others; the class counts go from
     22/23/16 to 23/23/16.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Drop it (implemented) | 61 participants, all in one state | every row prepared the same way | one participant fewer, and PCa drops to 22 |
     | B | Keep it and say so | 62 participants, 23/23/16 | the fuller release | one participant preprocessed unlike the rest |

   * **Recommendation:** A. **Decision:** A or B?

   **Resolved (2026-12-03, Andrej):** A, as implemented: `1Ag124` is dropped, so all 61 participants ship in the one
   preparation state, before baseline correction.

5. **The first of the 725 columns is dropped as not part of the spectrum.**

   * **Problem:**
     - The files are 725 columns wide.
     - The paper's serum range is 724 points from 600 to 1,800 cm-1, one fewer.
   * **Evidence:** column 0 has spread 572 against about 125 for its neighbours, and correlates **0.004** with
     column 1, where neighbouring channels run 0.77 to 0.99. It is a detector edge channel, not a band.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Drop it, read 724 as the paper's range (implemented) | 724 bands on a cm-1 axis | matches the paper exactly; the edge channel is measured, not assumed | one column of the release is not shipped |
     | B | Keep all 725 on an index axis | as RamanBench does | nothing dropped | a detector edge sits among the bands, and the physical scale is lost |

   * **Recommendation:** A. **Decision:** A or B?

   **Resolved (2026-12-03, Andrej):** A, as implemented: column 0 is a detector edge channel, not a band, and the
   724 that remain are read as the paper's 600 to 1,800 cm-1.

6. **The wavenumber axis comes from the paper, not from the files.**

   * **Problem:**
     - The release ships bare tensors with no wavenumber axis.
     - We assign 724 evenly spaced points from 600 to 1,800 cm-1 on the paper's STAR Methods.
   * **Evidence:** the paper states the serum range and the point count; the acquisition settings in the file names
     (638 nm, 10x objective, 5 s, full power) match its Methods exactly and are identical for every participant, so
     the files and the paper describe one protocol.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | The paper's axis (implemented) | 600 to 1,800 cm-1 | a physical scale; the spectral encodings apply | the spacing is assumed even |
     | B | A bare index | 0 to 723 | assumes nothing | loses the scale and the recommended encodings |

   * **Recommendation:** A. **Decision:** A or B?

   **Resolved (2026-12-03, Andrej):** A, as implemented: the paper's axis, 724 evenly spaced points from 600 to
   1,800 cm-1.

7. **Keep it parked, ship prostate cancer against hyperplasia on the main recording series, or retire it?**

   * **Problem:**
     - Issue 2 found the release too small by counting 20 to 21 test participants per fold against a warning threshold
       and against `bacteria_id_raman`'s fold total, while the size rule counts the participants of each class per
       test fold, and on that count B on the main series (5 to 6 hyperplasia per test fold) sits where one precedent was kept
       and another retired[^7-tp5].
     - Issue 1 turned down option B (prostate cancer against benign hyperplasia, the one-site task) on the same count,
       and as offered B also mixed in a second recording series (8 of its 46 participants, 7 with hyperplasia, whose
       files name no acquisition settings), which a participant-level model tells from the main series at AUC 1.000
       within hyperplasia[^7-leak].
     - Restricted to the main series, B has 38 participants (22 prostate cancer with `1Ag124` kept as issue 8 proposes, 16 hyperplasia) and a real spectral
       signal, so waiting for the full cohort, shipping that task now or retiring is a weighing for the curator.
   * **Reopens:** issue 1, settled by Andrej on 2026-12-03 as C and D together (not shipped, parked at
     `TBD -> 2nd Tier`), where option B was turned down as "under the floor"; and issue 2, settled by Andrej on
     2026-12-03 as B (`Too Small`, "looser than `bacteria_id_raman` (retired at 25 per fold)"). Issue 1's rejection of
     the three-class task stands.
   * **Background:**
     - Each `.pt` file is a zip archive, and the folder name inside it says how the sample was recorded: 50 files read
       `1Ag-1downclear 638nm 100%2525 5s 10xobj patientN NoBase` (the main series), 13 read only `[k]-patientN NoBase`
       (the bare series, with participant codes 625 to 776 or initials). The bare series records lower in every class,
       and a participant-level model tells the two series apart at AUC 1.000 within the hyperplasia patients. Files
       per class and series (the 23 main-series prostate cancer files are 22 participants: `1Ag125` ships two
       SERSomes):

       | Class (file prefix) | Main series | Bare series |
       |---|---|---|
       | prostate cancer `[1]` | 23 | 1 |
       | benign hyperplasia `[2]` | 16 | 7 |
       | control `[3]` | 11 | 5 |

     - The "20" of issue 2 is the check that warns when a test fold holds fewer than 20 groups, not a size floor; the
       size rule counts the units of each class per test fold, in the unit the task is scored on[^7-tp5].
     - The source diagnoses a man from his whole SERSome of about 200 spectra, so any rebuild scores one prediction
       per participant (issue 8, row 6)[^7-unit].
     - Issue 1's rejection of three classes holds in the second round: within the main series, prostate cancer
       against control still reaches participant AUC 0.998 from six numbers that carry no spectral shape (the
       devil's advocate).
   * **Effect on the task:** B on the main series is the urologist's decision (cancer or benign enlargement, both
     confirmed by biopsy, both from the urology department) without the check-up centre and without the second
     series, scored once per man[^7-use]; its score rests on 16 men with hyperplasia, so one participant can carry more
     than a third of a fold's log loss. B on all participants would partly score which series a sample was recorded in.
   * **Experiments:** prostate cancer against hyperplasia, gradient boosting per spectrum with participants held out
     in 3 folds, ROC AUC per participant (higher is better); "scale" is the six numbers with no spectral shape (mean,
     sd, min, max, baseline slope and intercept), "shape" the spectrum after SNV. The recorded numbers are issue 1's,
     per spectrum, on all participants. The devil's advocate's 0.473 was a low draw: it lies inside the mediator's
     range over 30 repeats. Issue 1's numbers are on 45 participants, without `1Ag124`.

     | Features, participants | Recorded (issue 1) | Devil's advocate (5 repeats) | Mediator |
     |---|---|---|---|
     | scale, all 46 | 0.700 | 0.677 | 0.691 ± 0.049 (30 repeats) |
     | scale, main series 38 | not run | 0.473 (a low draw) | 0.629 ± 0.081 (30 repeats; range 0.344 to 0.767) |
     | shape, all 46 | 0.826 | 0.810 | 0.788 ± 0.060 (10 repeats) |
     | shape, main series 38 | not run | 0.774 (0.805 over 3 repeats; permutation p = 0.016, 60 permutations) | 0.811 ± 0.078 (10 repeats) |

     Size as the rule counts it: participants of a class per test fold, from the devil's advocate's two repeats of
     unstratified grouped 3-fold (a split stratified by class puts 5 to 6 hyperplasia in each test fold), and the
     largest share of a fold's log loss that one participant carries[^7-tp8].

     | Task | Participants per class | Per class per test fold | Worst participant's share of a fold's log loss | Source |
     |---|---|---|---|---|
     | three classes, as built (61) | 22 / 23 / 16 | 3 to 9 | 18% to 26% | devil's advocate |
     | B, all participants (46) | 23 / 23 | 6 to 9 | 27% to 31% | devil's advocate |
     | B, main series (38) | 22 / 16 | 2 to 8 hyperplasia (5 to 6 if stratified) | 29% to 37% | devil's advocate, mediator |
     | `bacteria_id_raman` (retired, also `Trivial`) | 10 per class (treatment group) | 5 per class | 13% to 34% | mediator |
     | `lung_adenocarcinoma_metastasis` (kept) | 15 metastases | 5 | not measured | the size rule's cases |

   * **Consistency:** B on the main series sits at the count where the two precedents of the table split, kept for
     `lung_adenocarcinoma_metastasis` and retired for `bacteria_id_raman` (which was also `Trivial`);
     `parkinsons_biomedical_voice_measurements` was retired below it and `musk` kept well above it[^7-prec]. The
     per-participant unit follows `bacteria_id_raman`, and keeping the three-class task out follows the
     `Selection Bias` use on `dermatology`.
   * **Panel:** this round ran only a devil's advocate and a mediator, with no fresh panel and no debate. The devil's advocate finds B's rejection and `Too Small`
     weakened (the wrong unit, and the series missed) and recommends parking with the request sent, B on the main
     series offered again if the authors do not answer; the mediator reopens both and leaves the choice to the curator
     because the count lands between a kept and a retired precedent.
   * **Reflection:**
     - Issue 2's count was misread: the 20-group warning stands beside the group floor check in the check registry
       and its documentation and reads like a floor, and `bacteria_id_raman` was compared by its fold total, not per
       class.
     - The second series was missed because nobody opened the `.pt` archives (evidence missing), although the
       class-linked marker probe already asks to look at "any marker in the file names or metadata"[^7-probe].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep parked (implemented) | stays `TBD -> 2nd Tier` with `Selection Bias`, `Too Small` and `Available on Request`; `Too Small` restated per class per test fold for B; the request to the authors is sent (the full cohort, each sample's recording series and date, age and PSA, and why `1Ag63` and `1Ag67` differ) | waits for the 424 participants that would settle the size and the site confound; no doubtful task ships | nothing ships meanwhile; the authors may not answer |
     | B | Ship binary prostate cancer against hyperplasia on the main series | 38 participants (22 / 16), one prediction per participant, the binary fallback metric; the bare series and the controls left out with a note; scored with and without `1Ag63` and `1Ag67` | the urologist's decision at one site and in one series; a real signal (participant AUC 0.77 to 0.81, permutation p = 0.016); the count of the kept lung precedent; the only clinical Raman task in PR #134 | 16 hyperplasia, 5 to 6 per test fold; one participant carries up to 37% of a fold's log loss; the series is read from internal names, not documented; two hyperplasia participants (`1Ag63`, `1Ag67`) whose spectra look unlike all others, unexplained |
     | C | Retire | `No (Retired)` with `Too Small` and `Selection Bias` | closes the record; the count of the retired bacteria precedent | gives up a clinical task the full cohort could settle; the request is not sent |

     Effort: B needs the removed definition rebuilt (the loader, the series filter, the per-participant unit; issue
     8, row 6) and its checks and probes re-run.

   * **Recommendation:** A, with the request actually sent, and B put to the curator again if the
     authors do not answer; `Too Small` is restated for the task that would ship (16 hyperplasia, 5 to 6 per test
     fold, one participant up to 37% of a fold's log loss), not as 20 groups per fold. **Decision:** A, B or C?

   **Notes for the AI:** the definition was removed in 8827c516; the record has no `v2_path`. Whatever the choice,
   apply issue 8 first. The CC line is the main session's, in Lennart's words; a draft per option:

   - On A: front matter unchanged. CC draft: "CC (<date>, Lennart): review issue 7, A: parked at `TBD -> 2nd Tier`
     with `Selection Bias`, `Too Small` and `Available on Request`. `Too Small` is counted per class per test fold for
     the task that would ship, prostate cancer against benign hyperplasia on the main recording series (16
     hyperplasia, 5 to 6 per test fold, one participant up to 37% of a fold's log loss), not as 20 groups per fold.
     The request to the lead contact is sent; if the authors do not answer, B comes back to the curator." Draft the
     mail to the lead contact of Bi et al. 2024 for Lennart to send (the full 424-participant cohort; each
     sample's recording series and date; age and PSA; why the hyperplasia SERSomes `1Ag63` and `1Ag67` differ:
     strongest band near 1,460 cm-1 against 1,490, correlation 0.08 and 0.10 with the pooled median spectrum); the
     AI sends nothing.
   - On B: restore `datasets/_dev/tabarena-v0pt2/raman_serum_prostate_cancer/dataset.py` from
     `git show 8827c516^:datasets/_dev/tabarena-v0pt2/raman_serum_prostate_cancer/dataset.py` and change:
     `_load_raw` matches `r"\[(\d)\](.+?)( NoBase|_NoBase)?\.pt$"`, opens each `.pt` with `zipfile` and reads the
     series from the top folder of its first entry (`"1Ag-1downclear" in name` for the main series), keeps classes
     `1` and `2` of the main series only, keeps `1Ag124` and takes `1Ag125 NoBase.pt` (not `1Ag125.pt`, a second
     SERSome); `problem_type = "binary_classification"`; `Grouping(on="participant", labels="per_group",
     prediction_unit="group", aggregation="mean", context="all_rows", ...)` as in `bacteria_id_raman`, with grouped
     folds stratified by class so each test fold holds 5 or 6 hyperplasia; `Metric.fallback` with the reason
     rewritten for the binary task; `Spectrum(state="processed")` and the description, `curation_comments`,
     `time_basis` and `task_summary` corrected by issue 8 (the two series, the controls and the bare series left out,
     38 participants, `fit` kept `approximate` for the test-cohort subset). Run `dataset check`, the leak, task and
     group probes, and a with/without score for `1Ag63` and `1Ag67`; regenerate the README, set `v2_path`, take
     `Too Small` off the markers, set the suggestion as Lennart says, and add a CHANGELOG entry. CC draft:
     "CC (<date>, Lennart): review issue 7, B: ships as binary prostate cancer against benign hyperplasia on the main
     recording series (38 participants, 22 / 16), one prediction per participant; the controls and the bare series
     are left out."
   - On C: `suggestion: No (Retired)`, markers `Too Small` and `Selection Bias` (drop `Available on Request`), no
     folder. CC draft: "CC (<date>, Lennart): review issue 7, C: retired as `Too Small` with `Selection Bias`; the
     full cohort is not requested."

   [^7-tp5]: **TP-5** (Must): `Too Small` means a handful of units of a class, per test fold and in total, counted in
     the unit the task is scored on. The check `groups_test_groups_few` warns when a test fold holds fewer than 20
     groups; definitions.md accepts it with real signal across groups and more than a handful of groups of each class
     per fold.
   [^7-tp8]: **TP-8** (Must; narrows TP-5): `Too Small` applies when the short classes carry a large share of the
     score (alvin: the 8 rows of the rarest classes give 51-54% of a window's log loss).
   [^7-leak]: **LEAK-15** (Must): a recording artefact that runs through several features that would matter for
     prediction, and that cannot be undone, retires the dataset; here it can be undone by keeping one series.
     **LEAK-13** (Must) harmonises class-specific recording conventions; **LEAK-14** (Must) drops a class that comes
     from a separate source or assay once the paper confirms it.
   [^7-unit]: **SPLIT-23** (Must): the source's use case, cited, decides what one prediction is (a row, or a whole
     group) and what is known about a new group when predicting.
   [^7-use]: **USE-5** (Must): predict what the actor would act on, at the resolution they act on it.
   [^7-prec]: The size rule's cases (task_probes.md): `lung_adenocarcinoma_metastasis` kept at 15 metastases, 5 per
     test fold (2026-11-11, Andrej; confirmed by Lennart, review issue 2, A); `parkinsons_biomedical_voice_measurements`
     retired at 8 healthy people, 2 to 3 per test fold (2026-10-05); `musk` kept at 13 musk molecules per fold
     (2026-10-06); `bacteria_id_raman` retired as `Too Small` and `Trivial`.
   [^7-probe]: Probe 7 (task_probes.md, leak_checks.md): a marker in the file names or metadata that follows the class.

8. **Correct six statements the files and the source's code refute, issue 4's drop of `1Ag124` among them?**

   * **Problem:**
     - The second round found six statements in the record and in the removed definition that the files or the
       source's own code refute, each with one fix and nothing to choose.
     - None changes issue 7's choice, but a rebuild that took them as written would ship the wrong spectrum state,
       drop a participant for no reason and fail to load the files under the names figshare serves today.
   * **Reopens:** issue 4, settled by Andrej on 2026-12-03 as A (drop `1Ag124` as "baseline-corrected only"), in row 2
     only: its premise falls. Issues 3, 5 and 6 stand; rows 3 and 4 only correct the evidence they rest on.
   * **Background:** the definition was removed when the dataset was parked, so the corrections go into the record, as
     a dated AI line under `## Comments`, which is the rebuild note; the closed issues stay as written. A
     measurement on the files and the source's own code outrank the inferences the closed issues rested on[^8-ev].
   * **Corrections:**

     | # | What the record or the removed definition says | Correction | Evidence | Source |
     |---|---|---|---|---|
     | 1 | the spectra ship "before baseline correction", `Spectrum(state="raw")` | `processed`: the baseline was removed, and "NoBase" means baseline removed (the state picks the spectral encoding the benchmark recommends)[^8-state] | every file holds 15% to 25% negative values, its lowest-10% mean runs from -29 to -128; the source's code reads from `BgRemoved`; the paper applies LabSpec 6 baseline removal | devil's advocate, mediator |
     | 2 | issue 4: `1Ag124` ships only baseline-corrected and is dropped | issue 4's premise falls: `1Ag124` is in the same state as the rest, so a rebuild keeps it (62 participants, 23 / 23 / 16; 22 / 16 prostate cancer / hyperplasia in the main series); `1Ag125.pt` is a second set of spectra from the same man, not a corrected copy, and a rebuild still takes only `1Ag125 NoBase.pt` | its inner folder reads `patient124-1 NoBase`; 17.1% negative values, lowest-10% mean -52, like every other file | devil's advocate, mediator |
     | 3 | issue 3: the mapping of `[1]`, `[2]`, `[3]` is inferred from file counts | the mapping rests on the source's code | `test/test_model.py` takes `int(item[1])` and one-hot encodes `label-1` over 3 classes; `utils/evaluation.py` names them `['PCa','BPH','Control']` | devil's advocate, mediator (both read the code) |
     | 4 | issue 5: column 0 is a detector edge channel | column 0 is the scan position (the stage position, in μm, where each spectrum was taken), and it stays dropped | median correlation 0.999 with the spectrum's index, rising 9.95 from one spectrum to the next, the paper's 10 μm step | mediator (devil's advocate: 0.991, 9.96) |
     | 5 | `time_basis`: the settings are "identical for every participant", "no batch order can be recovered" | names the two series from the inner folder names, with counts by class[^8-leak] | main series 23 / 16 / 11 files, bare series 1 / 7 / 5 (prostate cancer / hyperplasia / control) | devil's advocate, mediator |
     | 6 | the removed definition: one prediction per spectrum; the loader expects `_NoBase` | a rebuild makes one prediction per participant from all its spectra[^8-unit], and its loader accepts ` NoBase` or `_NoBase` and reads the series from the inner folder name | the source diagnoses from the whole SERSome; the first build read files named `<figshare id>_[<class>]<participant code>_NoBase.pt` (the removed definition's notes), but the names figshare serves today use a space (`[1]1Ag110 NoBase.pt`), so that loader skips every file and `pd.concat([])` fails | devil's advocate, mediator |

   * **Panel:** the devil's advocate found rows 1 to 6, rows 3 and 4 from the source's code repository, which nobody
     had read; the mediator confirmed each on the files and the code, corrected the column 0 numbers, and rules them
     corrections with no decision.
   * **Reflection:**
     - Rows 1 and 2: the suffix "NoBase" and the outer file names were read by their sense in English, not tested on
       the values and the inner folder names (evidence misread).
     - Rows 3 and 4: the source's code repository was never opened (a question nobody asked).
     - Row 5: the `.pt` archives were never opened (issue 7).
     - Row 6: the scored unit was never argued, and the loader was not run on the names figshare serves (questions
       nobody asked).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Apply all | the dated AI line of the notes goes under `## Comments` | the record says what the files and the source show; a rebuild starts right | none found |
     | B | Apply all but named rows | as A, without the rows the note names | the curator can keep a row out | a row left out keeps a statement the files refute |
     | C | Leave as written (implemented) | the record keeps today's text | no change | a rebuild would ship the wrong state, drop `1Ag124` and fail to load the files |

   * **Recommendation:** A: each row has one answer, measured on the files or read in the source's code, and the
     record should not keep a statement the files refute. **Decision:** A, B (name the rows) or C?

   **Notes for the AI:** on A, add this line under `## Comments`, after the last line, through the store API (a fresh
   `load_record`, then `save_record`); on B, leave out the bullets of the rows named. Front matter, `v2_path` and the
   closed issues stay as they are; nothing is built.

   ```text
   **Assessment (AI, 2026-12-11):** second round (focused tier: a devil's advocate and a mediator, for Lennart), review issue 8: corrections for any rebuild of the removed definition; none changes the parking (issue 7).
   - Spectrum state (row 1): the release ships the spectra after baseline removal, so a rebuild declares `Spectrum(state="processed")` and drops the "before baseline correction" wording. Every file holds 15-25% negative values and its lowest 10% of channels average -29 to -128; the source's code reads them from `BgRemoved`; the paper applies LabSpec 6 baseline removal. "NoBase" in the names means baseline removed (EV-2, CLEAN-26).
   - `1Ag124` (row 2): in the same state as the rest (inner folder `patient124-1 NoBase`, 17.1% negative values, lowest-10% mean -52), so review issue 4's premise falls and a rebuild keeps it: 62 participants, 23/23/16 PCa/BPH/control, 22/16 PCa/BPH within the main series. `1Ag125.pt` is a second SERSome of participant 125 (correlation 0.976 with `1Ag125 NoBase.pt`), not a corrected copy; a rebuild keeps the `NoBase` file only.
   - Class mapping (row 3): `[1]`/`[2]`/`[3]` = PCa/BPH/control is stated in the source's code (Zenodo 10.5281/zenodo.11068334, mirrored on GitHub as streamflowmaster/SERS-Serum-Prostate-Cancer-Diagnosis): `test/test_model.py` takes `int(item[1])` and one-hot encodes `label-1` over 3 classes, and `utils/evaluation.py` names the classes `['PCa','BPH','Control']`. No longer an inference from the file counts.
   - Column 0 (row 4): the scan position, not a detector edge (median correlation 0.999 with the spectrum's index, about 10 per spectrum, the paper's 10 μm step). It stays dropped; the source's own code keeps it (`[:200,:724]`).
   - Two recording series (row 5): the folder inside 50 files reads `1Ag-1downclear 638nm 100%2525 5s 10xobj patientN NoBase` (the main series), inside 13 only `[k]-patientN NoBase` (the bare series, codes 625-776 or initials); files by class 23/16/11 and 1/7/5 (PCa/BPH/control). The bare series records lower in every class and a participant-level model separates the two at AUC 1.000 within BPH (LEAK-13 to LEAK-15). A rebuild's `time_basis` names the two series in place of "the acquisition settings ... are identical for every participant".
   - Rebuild (row 6): one prediction per participant from all its spectra (`prediction_unit="group"`, `aggregation="mean"`, `context="all_rows"`, as in bacteria_id_raman; SPLIT-23); the loader matches `\[(\d)\](.+?)( NoBase|_NoBase)?\.pt$` (the figshare names use a space, `[1]1Ag110 NoBase.pt`; `(_NoBase)?` skipped every file) and reads the series from the inner folder name.
   ```

   [^8-ev]: **EV-2** (Must): evidence ranks; a measurement on the data, then the source's primary documents (its paper
     and code), outrank an inference.
   [^8-state]: **CLEAN-26** (Should) and the spectrum guide (spectra.md): the spectrum ships in the source's state, declared in
     `Spectrum(state=...)`, which picks the recommended encoding.
   [^8-leak]: **LEAK-13** to **LEAK-15** (Must): a recording convention or artefact that follows the class is
     harmonised, fixed or, if it cannot be undone, retires the dataset.
   [^8-unit]: **SPLIT-23** (Must): the source's use case decides what one prediction is.

**Review panel:** keep it parked at `TBD -> 2nd Tier` with the reasons corrected and the request to the authors sent, and offer prostate cancer against hyperplasia on the main recording series again if they do not answer (second-round mediator, 2026-12-11). No first-round panel ran: the dataset was settled on its issues alone. Second round (focused tier: a devil's advocate and a mediator): issue 1's rejection of the three-class task stands; option B's rejection and issue 2's `Too Small` are reopened as issue 7; issue 4's premise and four unargued choices of the removed definition (the spectrum state, the scored unit, `time_basis`, the loader) fall and become the corrections of issue 8. The devil's advocate's 0.473 for the scale numbers within the main series was a low draw: the mediator's 30 repeats give 0.629 ± 0.081.

<details><summary>Second round 2026-12-11: Mediator</summary>

**Mediator ruling: raman_serum_prostate_cancer (second round, focused tier, 2026-12-11, for Lennart)**

The precedent checker did not run in this tier, so I checked the precedents myself from the records and the Cases table in task_probes.md.

**Judgment record**

```text
Verdict: don't ship (keep parked at `TBD -> 2nd Tier`); correct the record; one issue for the curator.
Validity: SEL holds (CC BY 4.0, de-identified codes). USE-5 points to PCa vs BPH. LEAK-13 to LEAK-15 are triggered on
  the three-class task: the control site is confounded with the class and this release cannot fix it, so three
  classes stay out. LEAK-15 is also triggered on PCa vs BPH: a second recording series holds 7 of the 8 bare-series
  patients as BPH and is separable at AUC 1.000. Fixable by keeping only the main ("1Ag") series. SPLIT-23 is
  triggered: the definition predicts per spectrum, but the source predicts per participant; fixed in any rebuild.
  SPLIT-24/29 (grouped by participant) hold.
Value: TP-5 on the fixable task (1Ag series, 22 PCa / 16 BPH, 5-6 BPH per test fold) sits between a kept precedent
  and a retired one: a weighing. The signal is real (participant AUC 0.77-0.81, p = 0.016).
Quality: spectrum state is wrong (`raw`, should be `processed`); the stated reason for dropping column 0 is wrong;
  the loader does not match the file names.
Weighed: gap + (the only clinical Raman task in PR #134), source + (paper, code, CC BY), size -, risk - (the series
  is inferred from internal names; two BPH SERSomes look odd).
For the curator: issue 7 (reopens issues 1 and 2): park, ship the one-series binary task, or retire.
```

**Rulings on the past decisions**

| # | Decision (Andrej, 2026-12-03) | Ruling | What was tried / the fact |
|---|---|---|---|
| 1 | Issue 1: do not ship three classes; park (C+D) | **stands** | The site confound holds. DA: PCa vs control from 6 scale numbers gives participant AUC 0.951 (recorded acc 0.947), and 0.998 within the 1Ag series. Controls 51/52/58, numbered among the patients, still get P(control) 0.61-0.93. |
| 1b | Issue 1: option B rejected as "under the floor" | **reopen** (issue 7) | The "floor" was the `groups_test_groups_few` warning (fewer than 20 test groups), not TP-5. As offered, B also carried the bare-series batch. |
| 2 | Issue 2: `Too Small`, "looser than bacteria_id_raman at 25 per fold" | **reopen** (issue 7) | Counted in the wrong unit. TP-5 counts units of a class per test fold. bacteria_id_raman was retired at 5 per group per fold (10 per group in total, plus `Trivial`). This release has about 5-8 per class per fold on three classes. |
| 3 | Issue 3: [1]/[2]/[3] = PCa/BPH/control | **stands**, now on a primary source | I read the source's repo myself: `test/test_model.py` does `label = int(item[1])`, `one_hot(label-1, 3)`; `utils/evaluation.py` labels the axes `['PCa','BPH','Control']`. |
| 4 | Issue 4: drop `1Ag124` as "baseline-corrected only" | **falls** | Its inner folder is `...patient124-1 NoBase`, with 17.1% negative values and a lowest-10% mean of -52, the same as every other file. |
| 5 | Issue 5: drop column 0 | **stands**, reason corrected | Column 0 is the scan position, not a detector edge: median correlation with the spectrum index 0.999, slope 9.95 per spectrum (the paper's 10 μm step). |
| 6 | Issue 6: axis 600-1,800 cm-1 | **stands** | DA: the paper's bands at 765-820 and 1,465-1,520 match peaks only on this axis. I did not retest this. |
| - | Unargued: `Spectrum(state="raw")` | **falls** | See O2. |
| - | Unargued: one prediction per spectrum | **falls** for any rebuild | SPLIT-23. The source diagnoses from the whole SERSome. bacteria_id_raman settled the same question per patient. |
| - | Unargued: `time_basis` "settings identical for every participant" | **falls** | 13 of 63 files carry no settings and belong to another series (O1). |
| - | Unargued: group by participant, 3 folds; fallback log_loss; keep `1Ag125 NoBase`, drop `125-1` | **stand** | `125-1` is a second SERSome of the same participant (correlation 0.976), not a corrected copy. |
| - | Parking with `Available on Request` | **stands** | selection.md allows `Too Small` as `TBD -> 2nd Tier`. The request has not been sent. |
| - | Loader regex | **falls** (rebuild note) | The figshare API names use a space (`[1]1Ag110 NoBase.pt`). `(_NoBase)?` never matches, so every file lands under "corrected" and is skipped, and `pd.concat([])` fails. |

**Rulings on the devil's advocate's overlooked findings**

- **O1, second recording series: confirmed, with one number corrected.**
  - Inner folder names: 50 files read `1Ag-1downclear 638nm 100%2525 5s 10xobj patientN NoBase`. 13 read only `[k]-patientN NoBase`.
  - Bare files by class: 1 PCa, 7 BPH, 5 control.
  - Within a class, the series is separable from participant-level features: BPH AUC 1.000 (scale and shape); controls 0.972 (scale) and 1.000 (shape).
  - The series alone gives AUC 0.630 for BPH among PCa/BPH.
  - The DA's claim that "all of the scale signal comes from it" does not reproduce:

  | PCa vs BPH, HGB per spectrum, grouped 3-fold, participant AUC | DA (5 reps) | mine |
  |---|---|---|
  | scale6, all 46 | 0.677 | 0.691 ± 0.049 (30 reps) |
  | scale6, 1Ag only, 38 | **0.473** | **0.629 ± 0.081** (30 reps; range 0.344-0.767) |
  | SNV shape, all 46 | 0.810 | 0.788 ± 0.060 (10 reps) |
  | SNV shape, 1Ag only, 38 | 0.774 (0.805 over 3 reps; permutation p = 0.016) | 0.811 ± 0.078 (10 reps) |

  The DA's 0.473 was a low draw: its 5 repeats fall inside my range. The series is still a class-linked batch (LEAK-15). The shape signal holds within one series.
- **O2, "NoBase" means baseline removed: confirmed.**
  - Every file has 15-25% negative values; the lowest-10% means run from -29 to -128.
  - The source's `utils/dataset.py` reads `../Data/BgRemoved/center1/`.
  - The paper says LabSpec 6 baseline removal was applied (DA quote; I did not refetch it).
- **O3, the source's code settles the mapping: confirmed** (see decision 3). The source slices `[:200,:724]`, which keeps column 0.
- **O4, column 0 is the scan position: confirmed.** Note only.
- **O5, two BPH SERSomes (`1Ag63`, `1Ag67`) look different: a question, not tested by me.** It goes into the request to the authors, and into a with/without test if B ships.
- **O6, the control separation is not measurement order: confirmed by the DA's numbers.** It strengthens decision 1.

**(1) Record corrections that need no decision (issue 8)**

The definition is removed, so these go into the record, outside the closed issues, and into the notes for any rebuild:

1. The spectrum state is `processed` (baseline removed), not `raw`. Remove the "before baseline correction" wording. Evidence: the negative-value share, `BgRemoved` in the source's code, the paper. (Spectrum guide, state; EV-2.)
2. `1Ag124` is in the same state as the rest. Any rebuild keeps it, giving 62 participants (23/23/16), or 22/16 PCa/BPH within the 1Ag series. (EV-2; issue 4's premise is refuted.)
3. The class mapping now rests on the source's code, not on counts. (EV-2.)
4. Column 0 is dropped because it is the scan position (correlation 0.999 with the index, step about 10), not a detector edge. (CLEAN; EV-2.)
5. `time_basis` should name the two series from the inner folder names, with counts by class (1Ag 23/16/11, bare 1/7/5). (LEAK-13 to LEAK-15.)
6. Any rebuild:
   - makes one prediction per participant from all its spectra (SPLIT-23, as in bacteria_id_raman);
   - parses `( NoBase|_NoBase)?` and reads the inner folder name for the series.
7. When the cohort is requested, also ask for:
   - each sample's measurement series and date;
   - age and PSA;
   - the two odd BPH SERSomes.

**(2) Issues for Lennart**

**Issue 7 (reopens issue 1, option B's rejection, and issue 2, `Too Small`; Andrej, 2026-12-03). Park, ship PCa vs BPH on the main series, or retire?** Validity and value: LEAK-15 (Must) is fixable by a filter. TP-5 (Must) on what remains is a weighing between precedents.

- **Problem.** Issue 2 counted test groups per fold (20-21) against the 20-group warning and against bacteria_id_raman's fold total, not per class per fold as TP-5 does. Option B was turned down on that count, and as offered it carried a second recording series that is almost all BPH.
- **Effect.** The honest one-site task exists in this release, restricted to the 1Ag series: 38 participants (22 PCa, 16 BPH), 5-6 BPH per test fold, scored per participant.
- **Experiments** (the table above):
  - recorded: shape 0.826, scale 0.700 (all, per spectrum);
  - second round: shape 0.77-0.81 on the 1Ag series (permutation p = 0.016, DA, 60 permutations), scale 0.63;
  - the worst participant carries 29-37% of a fold's log loss (DA), against bacteria's 13-34%.
- **Consistency:**
  - lung_adenocarcinoma_metastasis: kept at 5 minority units per fold, 15 in total (2026-11-11);
  - bacteria_id_raman: retired at 5 per group per fold, 10 per group in total, also `Trivial`;
  - parkinsons: retired at 2-3 per fold;
  - musk: kept at 13 per fold.

  Option B sits at the boundary these precedents draw.
- **Best evidence for parking or retiring:** 16 BPH in total; one participant carries up to a third of a fold's loss; the series is inferred from internal names, not documented; two BPH SERSomes are unexplained (O5).
- **Best evidence for shipping B:** a real signal within one site and one series; the clinical decision (USE-5); the precedent count matches the kept lung case; the gap (no other clinical Raman task in the PR).
- **Reflection:**
  - Issue 2's count was misread: the `groups_test_groups_few` warning sits beside `groups_below_floor` in registry.py and check_slugs.md and reads like a floor.
  - The series was missed because nobody opened the .pt archives (evidence missing), though task_probes.md already asks for probe 7 on "any marker in the file names or metadata".

| | Option | What it does |
|---|---|---|
| A | Keep parked at `TBD -> 2nd Tier` with `Selection Bias`, `Too Small`, `Available on Request` (implemented), reasons corrected | Correct the count and the series in the record; send the request. |
| B | Ship binary PCa vs BPH on the 1Ag series | 38 participants, per-participant unit, fallback metric. Add a note on the dropped bare series and test the score with and without `1Ag63`/`1Ag67`. |
| C | Retire, `No` with `Too Small` | Close the record. |

- **Recommendation:** A, with the request actually sent. Offer B again if the authors do not answer. Restate `Too Small` for the task that would ship (16 BPH, 5-6 per fold, one participant up to 37% of a fold's loss), not as "20 groups per fold".
- **Decision needed:** A, B or C.

There are no other issues. Issues 3, 5 and 6 stand. Issue 4 and the unargued state, unit, `time_basis` and loader choices fall on facts, and only one choice is left for each, so they are corrections, not issues.

**(3) Cross-dataset points** (drafts for the curator to confirm)

1. **TP-5 / definitions.md.** Say that `groups_test_groups_few` (fewer than 20 test groups) is a warning, not a size floor, and that `Too Small` is counted per class per test fold. This case misread it.
2. **The spectrum guide.** Set `state` from the values (the share of negative values, the level between bands) and from the source's code, never from a file-name suffix.
3. **Probe 7 (task_probes.md / leak_checks.md).** "Metadata" includes names inside a container file: a .pt zip's inner folder, HDF5 attributes. Read them in /add-dataset.
4. **Same-lab ComFilE/SERSome releases.** `raman_alzheimer` (2nd Tier) and `raman_comfile_stroke` (`No`) come from the same lab's .pt releases. Before either is reconsidered, check their inner names for the same two-series split.

**Agreed facts** (the devil's advocate and I agree; the record is not contradicted except where shown above)

- The release is 63 .pt files (35 MB, CC BY 4.0): 62 participants, about 200 spectra × 725 columns each. It is the paper's internal test cohort (23/23/16 here against the paper's 24/23/21).
- The controls came from a check-up centre and the patients from urology.
- Grouping by participant is needed (split gap 0.201).
- The TP-11 numbers do not exceed the paper's (paper one-vs-rest AUCs 0.868 / 0.835 / 0.994).
- PCa and BPH sample numbers do not differ (Mann-Whitney p = 0.32).

**Consistency with precedent:**

- Keeping three classes out follows the `Selection Bias` use (dermatology).
- The per-participant unit follows bacteria_id_raman (SPLIT-23).
- The `Too Small` question lands between lung_adenocarcinoma_metastasis (kept) and bacteria_id_raman (retired) at the same count of 5 per fold. That is why it goes to the curator rather than being settled here.
- No departure without a distinguishing fact.

</details>

<details><summary>Second round 2026-12-11: Devil's advocate</summary>

**Devil's advocate: raman_serum_prostate_cancer (focused tier, 2026-12-11)**

The raw files are the 63 .pt files from the figshare API (35 MB), read without torch.

**Verdict.** Not shipping the public release still holds, but some of the recorded reasons do not. Four facts were missed:

1. **A second recording series runs through the data.** It sits inside the one-site comparison (prostate cancer, PCa, against benign hyperplasia, BPH) that the review called the honest task. All of that comparison's "scale" signal comes from it. (Not reproduced: the 0.473 below was a low draw; the mediator's 30 repeats give 0.629 ± 0.081.)
2. **The spectra are baseline-removed, not raw.**
3. **`1Ag124` was dropped as "baseline-corrected only", but it is in the same state as every other file.**
4. **The source's own code, which nobody read, settles the class mapping.**

The `Too Small` reasoning in issue 2 counted the wrong thing. It compared the total test groups per fold against a warning threshold, and against a precedent counted in another unit. Counted the way TP-5 counts (units of a class per test fold), the release sits between one precedent that was kept and one that was retired.

PCa against BPH, restricted to the main series, has a real signal: participant ROC AUC 0.805, permutation p = 0.016. Whether to ship it is therefore the curator's weighing call, not a settled `Too Small`.

**Part 1: what everybody overlooked (confirmed, most fundamental first)**

**O1. A second recording series confounds PCa against BPH (P4; LEAK-13/15, Must).**

- **Evidence.** Each .pt file is a zip, and the folder name inside it says how the spectra were recorded. Nobody had read those names.
  - 50 files read `[k]1Ag-1downclear 638nm 100%2525 5s 10xobj patientNNN NoBase`.
  - 13 files ("bare") read only `[k]-patientNNN NoBase`. They carry no acquisition settings and use another code system (numbers 625-776, or initials).
- **Files per class and series:**

  | class | 1Ag | bare |
  |---|---|---|
  | PCa [1] | 23 | 1 |
  | BPH [2] | 16 | 7 |
  | control [3] | 11 | 5 |

- **The spectrum recognises the series.** A participant-level logistic regression separates the two series at AUC 1.000 within BPH and 1.000 within controls, from the SNV shape and from the six scale numbers alike.
- **The bare series records lower in every class**: median level 103-113 against 158-187. So it is a measurement batch, and it follows the class: 7 of the 8 bare patients are BPH.
- **What this does to the recorded numbers.** Gradient boosting per spectrum, grouped 3-fold x 5:

  | PCa vs BPH | scale6 participant AUC | SNV shape participant AUC |
  |---|---|---|
  | all 46 participants (recorded: scale 0.700, shape 0.826, per spectrum) | 0.677 | 0.810 |
  | 1Ag series only, 38 participants | **0.473** (a low draw: the mediator's 30 repeats give 0.629 ± 0.081) | **0.774** |

- **The shape signal survives within one series.** Over 3 repeats it scores 0.805. Shuffling the labels across participants 60 times gives a null mean of 0.470 and a 95th percentile of 0.650, so p = 0.016, the smallest p that 60 permutations allow.
- **Effect.** Option B of issue 1 ("one site; shape beats scale") was not clean as offered: the series alone gives ROC AUC 0.63 for BPH.
- **Options.**
  - (a) B on the 1Ag series only: 38 participants, 22 PCa and 16 BPH. One site, one series, and a real signal; but only 5-6 BPH per test fold.
  - (b) B on all participants, with the batch noted. This breaks LEAK-15: the spectrum names the batch at 1.000 and the batch predicts the class.
  - (c) Do not ship, as now.
- **Recommendation.** (a) if B ever ships. The request to the authors should also ask for each sample's measurement series and date.
- **Why it was missed: evidence missing.** `time_basis` says the settings are "identical for every participant ... no batch order can be recovered", read from the figshare file names, which do not carry the settings. The rule was already there: task_probes.md says to run probe 7 on "any marker in the file names or metadata". It was run on the controls' letter codes only.

**O2. "NoBase" means baseline removed (P5; the spectrum guide's state rule).**

- **Evidence.**
  - The paper says, as fetched: "all SERS spectra have been preprocessed by baseline removal with the software LabSpec 6" (poly, degree 10).
  - The source's code reads from `../Data/BgRemoved/center1/`.
  - In the data, 18.4% of the values are negative. The median spectrum sits near 0 between the bands. The mean of the lowest 10% of channels is -50 per spectrum.
- **Effect.** `Spectrum(state="raw")` and the "before baseline correction" wording are wrong. The state picks the recommended encoding.
- **Recommendation.** `processed`.
- **Why it was missed: evidence misread.** The suffix was read by its English sense instead of being tested on the values. spectra.md could add one test: the share of negative values and the level between the bands.

**O3. The source's repository was never read.** It is Zenodo 10.5281/zenodo.11068334, mirrored on GitHub as `streamflowmaster/SERS-Serum-Prostate-Cancer-Diagnosis`, and holds the same 63 files.

- **Class mapping.** `test/test_model.py` does `label = torch.tensor(int(item[1]))` then `one_hot(label-1, num_classes=3)`, and `evaluation.py` labels the axes `['PCa','BPH','Control']`. This settles issue 3.
- **Columns.** The source slices `[:200,:724]`, which keeps column 0 and drops the last column.
- **Why it was missed: a question nobody asked.**

**O4. Column 0 is the scan position, not a detector edge.** Column 0 = -1000 + 10 x the spectrum index: correlation 0.991 with row order, slope 9.96, matching the paper's "step size of 10 μm". Its offset differs by series (median -1018 for 1Ag, -1057 for bare). RamanBench's copy and the source's model both keep it, which is a note only (EV-4).

**O5. Two BPH participants have a different spectrum altogether (a question).**

- `1Ag63` and `1Ag67` have their strongest band at about 1,460 cm-1, against about 1,490 in the pooled median.
- Their per-spectrum correlation with the pooled median is 0.08 and 0.10, against 0.94 for a typical participant. They also hold 7 and 32 values beyond ±5,000.
- Both are in one class. Ask the authors; if B ships, test the score with and without them.

**O6. The control separation is not measurement order; this strengthens issue 1.**

- Controls 51, 52 and 58 sit among patients 4-92 in the sample numbering. Leave-one-out still gives them P(control) of 0.90, 0.61 and 0.93, while neighbouring patients get 0.001-0.04.
- Within the 1Ag series, PCa against control reaches participant AUC 0.998 from the six scale numbers.
- The paper's own one-vs-rest control AUC is 0.994. The release cannot tell site or pre-analytics from chemistry, so rejecting option A stands.

**Gaps looked at and found sound**

- **Class mapping**: stated in the source's code.
- **The release is the internal test cohort**: 23/23/16 participants against the paper's 24/23/21.
- **TP-11 against the paper**: the paper reports one-vs-rest AUCs of 0.868, 0.835 and 0.994 from about 241 training participants; we get 0.81 for PCa vs BPH and 0.95-1.00 for the controls. No excess.
- **PCa and BPH sample numbers**: they do not differ (Mann-Whitney p = 0.32).
- **Ethics and licence**: CC BY 4.0, de-identified codes.
- **Siblings**: `raman_comfile_stroke` (`No`) and `raman_alzheimer` (2nd Tier) are other cohorts. PR #134 has no other clinical Raman task, so the gap is real.
- **Grouping by participant**: the recorded split gap is 0.201.

**Part 2: the decisions**

| # | Decision (who, when) | Case against | Test | Recorded | Mine | Verdict | Rule |
|---|---|---|---|---|---|---|---|
| 1 | Issue 1: do not ship, park (C+D); A and B rejected (Andrej, 2026-12-03) | the remedy ladder re-targets before it excludes; `Selection Bias` alone does not retire; B was turned down on "the floor" | reproduced the table; split by series; permutation test | scale PCa vs control AUC 0.879, acc 0.947; PCa vs BPH scale 0.700 / shape 0.826 | 0.871 per spectrum, participant AUC 0.951, acc 0.928; PCa vs BPH scale 0.677, **0.473** on 1Ag (a low draw: the mediator's 0.629 ± 0.081 over 30 repeats); shape 0.810 / 0.774 (0.805 over 3 repeats), p = 0.016 | A rejected and not shipping now: **stand**; B's rejection: **weakened** | USE-5, LEAK-15, TP-5 |
| 2 | Issue 2: `Too Small` (Andrej, 2026-12-03) | TP-5 counts units of a class per test fold; "20" is the warning `groups_test_groups_few`, not a floor | per-class counts; worst participant's share of a fold's log loss | 20-21 groups per fold, "looser than bacteria's 25" | 16-23 per class in total, 3-9 per class per fold; bacteria_id_raman had 10 in total and 5 per fold (retired, also `Trivial`); lung_adenocarcinoma_metastasis had 5 per fold (kept); worst participant 18-26% of a fold (bacteria: up to a third) | **weakened** | TP-5, TP-8 |
| 3 | Issue 3: class mapping | inferred from counts | the source's code | inference | stated in the code | **stands** (now on a primary source) | EV-2 |
| 4 | Issue 4: drop `1Ag124` | its inner name is `patient124-1 NoBase` | inner names; values | "only corrected" | 17.1% negative, lowest-10% mean -52, like the other files; `1Ag125.pt` is likewise `-1 NoBase` | **falls** | EV-2 |
| 5 | Issue 5: drop column 0 | is it a band? | column 0 against row order | corr 0.004 with column 1 | corr 0.991 with the index; 10 μm steps | **stands**, with the reason corrected | CLEAN |
| 6 | Issue 6: axis 600-1,800 | the paper also says "724 datapoints within the spectral range of 200–2000 cm−1" | peak positions under both axes | 600-1,800 | the paper's bands at 765-820 and 1,465-1,520 match peaks at 766 and 1,491 only on 600-1,800 | **stands**; note the second range | PROV-16 |
| 7 | Unargued: state "raw" | O2 | values; the paper | raw | baseline-removed | **falls** | spectra.md |
| 8 | Unargued: one prediction per spectrum (`prediction_unit="row"`, no context) | SPLIT-23: the source diagnoses from the whole SERSome; bacteria_id_raman settled the same question per patient | paper; code | per spectrum | per participant, from all spectra | **falls** for any rebuild | SPLIT-23 |
| 9 | Unargued: `time_basis` "identical settings" | O1 | inner names | identical | 13 of 63 files in another series | **falls** | LEAK-13/15, EV-7 |
| 10 | Unargued: grouped by participant, 3 folds | | | gap 0.201 | not rerun | **stands** | SPLIT-24/29 |
| 11 | Unargued: fallback log_loss | | the paper reports several metrics | fallback | same | **stands** | MET-5/6 |
| 12 | Unargued: keep `1Ag125 NoBase`, drop `125-1` | both files are in one state | correlation | "the corrected copy" | a second SERSome (corr 0.976) | **stands**, with the premise corrected | SPLIT-24 |
| 13 | Parking: `TBD -> 2nd Tier` with `Available on Request` | EV-4 | selection.md | parked | allowed: `Too Small` is "`No` or `TBD -> 2nd Tier`"; the request was never sent | **stands** | selection.md, EV-4 |
| 14 | Unargued: the loader | the API serves names with a space (`[1]1Ag110 NoBase.pt`); the regex wants `_NoBase` | the names from the API | | every file is skipped, so `pd.concat([])` fails | **falls** (quality) | rebuild |

**Weakened or fallen, in short**

- **Issue 1, B's rejection (weakened).** B's "floor" was the 20-group warning, not TP-5. B as offered also carried the bare batch.
  - Options: (i) keep it parked and correct the reasons; (ii) ship B on the 1Ag series: binary, ROC AUC / log loss fallback, one prediction per participant, 38 participants, 5-6 BPH per fold, the worst participant 29-37% of a fold's loss; (iii) ship B on all participants, which breaks LEAK-15.
  - Recommendation: (i), and offer (ii) again if the authors do not answer.
  - Why it went wrong: a rule misled. The warning `groups_test_groups_few` is listed beside `groups_below_floor` in registry.py, so it reads like a floor. TP-5 should say that the 20-test-group warning is no size floor and that `Too Small` is counted per class per test fold.
- **Issue 2 (weakened).** Recommendation: keep `Too Small`, but restate it for the task that would ship (the 1Ag-series B, 16 BPH, 5-6 per fold) and count the bacteria comparison per class. Why it went wrong: the precedent was counted in the wrong unit.
- **Issue 4 (falls).** Keep `1Ag124` in any rebuild, giving 23/23/16. Why it went wrong: the outer file name was read, not the contents.
- **State, scored unit, time_basis, loader (fall).** For any rebuild: state `processed`; one prediction per participant from all its spectra (mean of the spectra's predictions); `time_basis` names the two series and their counts by class; the loader parses `( NoBase|_NoBase)?` and reads the inner names.

**Decisions for you.**

1. **Confirm the parking and correct the record's reasons:** the `Too Small` count, the second series, NoBase meaning baseline-removed, and `1Ag124` kept. When the 424-participant cohort is requested, also ask for each sample's measurement series and date, age and PSA, and about the two odd BPH SERSomes.
2. **A weighing call if the authors do not answer:** ship B on the 1Ag series (38 participants, ROC AUC 0.805 with untuned gradient boosting, p = 0.016), or keep it parked. It sits between bacteria_id_raman (retired) and lung_adenocarcinoma_metastasis (kept).

</details>
