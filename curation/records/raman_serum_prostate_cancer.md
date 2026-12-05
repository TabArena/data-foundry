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
dropped, and the paper's wavenumber axis. No review panel has run yet.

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
