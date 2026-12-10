---
unique_name: cns_tumor_methylation_classification
name: DNA methylation-based classification of human central nervous system tumors [reference set], GEO GSE90496
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 4
decision_markers:
- Needs extensive data wrangling
- Class-dependent Recording
- Selection Bias
- Outdated
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: No Time Dimension'
- Experimental Results
original_source: Other
year: '2018'
collection_period: 2011-2015
domain: medical & healthcare
required_split:
- Grouped (NON-IID)
problem_type: Multiclass Classification
source_links:
- https://doi.org/10.1038/nature26000
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90496
v2_path: datasets/_dev/tabarena-v0pt2/cns_tumor_methylation_classification/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: the DKFZ reference set behind the CNS tumour methylation classifier used in routine neuropathology, 2,801 samples in 91 classes. It is wide (450k probes, 9.2 GB of beta values), and part of its classes were defined by clustering the same profiles.
- Source: Capper et al., "DNA methylation-based classification of central nervous system tumours", Nature 555:469-474 (2018) (https://doi.org/10.1038/nature26000, read on PMC6093218). The data is GEO GSE90496 "[reference set]" (submitted 2016-11-25, public 2018-01-14), a sub-series of GSE109381, which also holds the prospective validation set; read 2026-10-31. As published: 2,801 Illumina 450k profiles ("from n=2801 patients"), a 9.2 GB matrix of beta values (`GSE90496_beta.txt.gz`), 23 GB of IDATs and a class description file. The label is the sample characteristic "methylation class": 82 tumour classes and 9 control classes, at least eight cases per group.
- Use case: a neuropathologist assigns a CNS tumour to a diagnostic class from its methylation profile after surgery. The authors offer "a free online classifier tool" and apply it "in a routine diagnostic setting", "resulting in a change of diagnosis in up to 12% of prospective cases" (abstract). Fit direct. Regime IID over patients (one sample each; the contributing centres were not checked).
- Siblings and duplicates: `sarcoma` (`Yes`, TCGA, 201 patients) is a related task; its use case cites the same lab's sarcoma classifier. `sarcoma_methylation_classification` (a new record of this run, Koelsche et al. 2021) applies the same method to sarcomas, a different task (PROV-7). `glioblastoma` (`No`, SEL-4) and `lgg_low_grade_glioma` (`No`) are TCGA cuts. No record of GSE90496 or GSE109381 existed before this run. External collections: not checked (web search budget used up).
- Better data: found next to `sarcoma` (a related task, the data-scouting run of 2026-10-30/31); no further search.
- Papers and pages: the Nature paper. Maros et al. (Nature Protocols 2020) compare classifiers on this set (not read here).
- Metric: Capper et al. assessed the cross-validated classifier "by the misclassification error, multiclass area under the curve (AUC) and the multiclass Brier score" (Methods, "Classifier performance measures"). These are three metrics side by side, none named as the criterion, so the fallback `log_loss` (MET-5, MET-8). The paper's calibrated-score threshold of 0.9 decides whether a sample gets a class at all, not which class, so MET-7 does not apply. Inputs none.
- Risks for /add-dataset: the label comes partly from unsupervised clustering. "All histopathological entities and variants were analysed by unsupervised clustering"; of the 82 tumour classes, "Twenty-nine of these were equivalent to a single WHO entity (category 1), 29 represented subclasses within a WHO entity (category 2)", and 11 cut across WHO boundaries (category 4). SEL-4 then calls for re-targeting to the WHO entity or to the eight methylation class families, or for keeping only the classes the clinic diagnoses; the curator decides. The 485k probes in a 9.2 GB file need a probe selection that must not see the test rows (LEAK-31). The smallest classes have about 8 samples, 2-3 per test fold (TP-5, TP-8). The control tissue classes are not tumours: keep or drop them (USE-8).
- Priority: gap + (multiclass is thin, 24 accepted), use case + (the source runs it in routine diagnostics), source + (Nature paper, GEO), shape 0 (2,801 samples, but one kind of feature and classes of about 8), risk - (clustering-defined classes, probe selection).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through a related task next to `sarcoma`.
- as published: 2,801 patients (2,682 tumours in 82 CNS tumour classes plus controls), Illumina 450k array per sample; the methylation class is a GEO sample characteristic; target: CNS tumour methylation class (multiclass); access: open (GEO).
- Why: the strongest public methylation-classification task: a real diagnostic tool in routine use, a documented label per sample, 14x the units of sarcoma; no record for it (glioblastoma, lgg_low_grade_glioma are MLOmics/TCGA cuts)
- Adds: a second wide-omics multiclass task at scale; risks as for the sarcoma reference set (some classes defined by methylation clustering, 450k probes wide)

**Assessment (AI, 2026-11-08):** size check for the large-datasets review: 2,801 tumours and controls (one per patient) x 428,799 probes after the paper's filters (485,577 on the array), 91 classes; the call stands at priority 3. Only the reference set has usable labels: the validation set's classes are the classifier's own calls.
- As published: GEO GSE90496 [reference set] (public 2018-01-14, a sub-series of GSE109381; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90496) holds 2,801 samples, "n=2801 patients" (overall design) and "2,801 biologically independent samples" (Extended Data Fig. 1). `GSE90496_beta.txt.gz` is 9.2 GB: a probe x (beta, detection p) table whose header has 5,603 columns (ID plus 2 x 2,801; previewed). GEO's processing is minfi `preprocessIllumina`, applied per sample. `GSE90496_RAW.tar` is 23 GB, with 5,602 IDATs (two per sample, `filelist.txt`), plus a 17 KB class-description xlsx. The 102 KB series matrix carries `methylation class` (91 values) and `material` (FFPE 1,878, Frozen 923). The validation set, GSE109379, has 1,104 samples, `GSE109379_processed_data.txt.gz` (373 MB), 9.0 GB of IDATs, `methylation class` (69 values, 16 of them with one sample) and `material` (DNA_FFPE 1,094, DNA_KRYO 10). The paper's QC subset is "removal of probes targeting the X and Y chromosomes (n=11,551), ... single-nucleotide polymorphism ... (n=7,998), probes not mapping uniquely ... (n=3,965), and probes not included on the Illumina EPIC array (n=32,260). In total, 428,799 probes targeting CpG sites were kept" (Methods). The classifier then used the 10,000 probes with the highest random-forest importance, a supervised selection that belongs inside the folds (LEAK-31).
- The task's table: 2,801 rows x 428,799 probes (stated; the filters use only the manifest and SNP annotation, no labels), plus `material`; 485,577 probes without the filters. Classes: 91 (82 tumour classes, 9 control classes with 119 samples). The smallest: 7 classes of 8 samples, 18 classes of 10 or fewer, 41 below 20 (counted in the series matrix). Under 5 folds an 8-sample class has 1-2 per test fold (TP-5, TP-8 to check). Without the controls: 2,682 rows and 82 classes.
- Access: open on GEO, no login, no licence stated; 9.2 GB of betas or 23 GB of IDATs.
- Changes the call: (1) The validation set's labels are model output. The paper assigned the 1,104 cases "as either 'matching to a defined DNA methylation class' (calibrated score ≥0.9) or as 'no match' cases (highest score <0.9)" (Results, "Clinical implementation"), yet GEO gives every one of the 1,104 a class, so the GEO class is the classifier's top call and not a diagnosis (USE-5). The pathology diagnosis of each validation case is in Supplementary Table 4 (not read). The task is the 2,801 reference samples. (2) Material is tied to class: 35 of 91 classes are FFPE only or frozen only (591 samples), and 47 have 90% or more of one material. The paper removed it per probe with `removeBatchEffect`, estimated inside the cross-validation. The GEO betas are per sample and do not carry that correction, so LEAK-30 does not apply, but material is a shortcut to check. It is known to the lab, so it is a fair input. (3) 35 reference arrays (and 5 validation arrays) are also in `sarcoma_methylation_classification`'s GSE140686. They share the same chip and position IDs in both file lists, and both give them the matching class: schwannoma 10, melanoma 8, solitary fibrous tumour 7, chordoma 7, Ewing sarcoma 3. The tasks are distinct (PROV-7), but if both ship, drop the shared tumours from one. (4) Better data: the Heidelberg classifier v12.8 is trained on 7,495 profiles in 184 subclasses (Sill et al., medRxiv 2025, seen in a search result); no public deposit was found. The priority stays 3.
- Not checked: Supplementary Table 2 (the reference cohort's centres and patient fields); the beta file's probe row count and missing values (9.2 GB, only the header was read); the v12.8 cohort beyond one search.

CC (2026-11-08, Lennart): accepted for adding (`Yes`) in the screening review of the large candidates (most rows, most features).

CC (2026-12-03, Andrej): the target is the pathologists' WHO 2016 diagnosis from the source's case list, not the methylation class, which was partly drawn by clustering the same profiles (review issue 1, change, e).
CC (2026-12-03, Andrej): the stratification by the 74 diagnoses is accepted, every diagnosis having 8 or more samples (review issue 3, change, a).
CC (2026-12-03, Andrej): the reference set is marked `Selection Bias`: re-reviewed cases of 70% tumour content or more in diagnoses of 8 or more cases, while the source's prospective series left 127 of 1,104 cases without a class (review issue 4, change, b).
CC (2026-12-03, Andrej): the split's basis is a tumour from a centre the data does not hold: random, forced from the tissue source, which cannot be held out with every diagnosis present (review issue 5, change, b).
CC (2026-12-03, Andrej): the tissue material stays a feature, with the `Class-dependent Recording` marker (review issue 6, ok, a).
CC (2026-12-03, Andrej): age, sex and the location's compartment from the source's case list ship as inputs, blanks as missing; whether to harmonise the blanks is issue 11 (review issue 8, change, b).

CC (2026-12-04, Andrej): `Outdated` added as a note: the diagnoses follow WHO 2016, which WHO 2021 (CNS5) replaced, renaming several entities and defining some types by their methylation profile; the task stays (review issue 10, change, b).

CC (2026-12-07, Andrej): the split holds out whole tissue sources in three fixed sets (885, 884 and 885 tested samples), as the source is readable from the profile and models gain from it; the 128 samples of the 10 single-source diagnoses train but are never tested (review issue 12, chat, b with 3 sets).

CC (2026-12-09, Andrej): the two clustering-defined medulloblastoma groups are merged as non-WNT/non-SHH and the low-tumour-content glioblastoma joins glioblastoma, IDH-wildtype; the 10 diagnoses below the source's minimum of 8 cases are left out (review issue 9, a).
CC (2026-12-09, Andrej): no family column or family score: the source reports its eight methylation class families beside the classes, never weighted against them, and the diagnosis target already sits at the family level for most of them; the own WHO-chapter mapping is dropped (review issue 2, a, re-deciding b1).
CC (2026-12-09, Andrej): the protocol line on rebalancing a test fold's probabilities is dropped, as no method that reads the test block as a whole pays on the held-out source sets (review issue 7, b).
CC (2026-12-09, Andrej): age, sex and location leave the frame, as on the held-out source sets they helped only through their blanks, which carry the diagnosis across sources (review issue 11, e).

**Assessment (AI, 2026-11-08):** distinct from sarcoma_methylation_classification although 40 arrays are in both (35 of GSE90496, 5 of GSE109379): a CNS tumour classifier (91 classes) against a sarcoma classifier (65 classes), two tasks of one source line (PROV-7). /add-dataset decides whether the shared arrays leave one.

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (five text fixes made: the 27/29 count, the 10-15% chip optimism in splits_comment, the `Class-dependent Recording` marker for the material, the 35/40 shared-array note, the fit note; plus a LEAK-9 protocol line on test-batch rebalancing); keep the 91 classes until a class-by-class check against WHO 2021; disputed: SEL-4 (clustering-drawn subclasses), MET-5 (optional scoring column); for the curator: issues 1-3 (3: accept the stratification warning). Priority 4: gap + (multiclass thin), use case + (classifier in routine neuropathology), source + (Nature paper, GEO), shape + (2,801 patients, 428,800 features), risk - (open SEL-4 Must on part of the classes). Up from the screening's 3: shape moves from 0 to +, because the width is what the curator chose the large-candidates batch for (CC 2026-11-08).

**Assessment (AI, 2026-12-01):** port onto main's collection facts: `Experimental Results` with `Samples: No Time Dimension`, as patient data without dates whose target is a tumour's class measured on banked specimens (SPLIT-34, rule 5; the precedents `sarcoma` and `lung_adenocarcinoma_metastasis`). The series records no date per sample, one sample per patient, and the class exists with the profile, so no `Time:`, `Target:` or `Entities:` fact. `collection_period` Unknown: the source gives no profiling years; the submission date (2016-11-25) only bounds them. Split leaf L-EXP.random (a new patient's tumour, one row each) with the `Timeless` time basis; the shipped random split is unchanged.

**Assessment (AI, 2026-12-03):** `Selection Bias` (review issue 4): every reference case was re-assessed histologically, cut from an area of 70% tumour content or more and belongs to a diagnosis of 8 or more cases; in the source's prospective series 127 of 1,104 profiled cases (11.5%) reached no class at a score of 0.9, 838 matched the pathologist and 139 disagreed, 129 of them revised in favour of the class (Capper et al. 2018, Results, "Clinical implementation"; Supplementary Table 2, https://static-content.springer.com/esm/art%3A10.1038%2Fnature26000/MediaObjects/41586_2018_BFnature26000_MOESM3_ESM.xlsx).

**Assessment (AI, 2026-12-03):** `collection_period` 2011-2015 (review issue 5): Supplementary Table 2 gives each array's processing date, 2011-06-10 to 2015-12-18 for all 2,801 arrays (170 dates); the date dates the profiling, not the diagnosis, and the frame does not ship it.

## Review

**Outcome:** added. The DKFZ reference set of the CNS tumour methylation classifier (Capper et al. 2018, GEO GSE90496): 2,801 samples, one per patient, 428,799 CpG beta values plus the tissue material, 91 methylation classes, random 3 x 10 folds stratified by class, log loss as the fallback metric. The panel recommends shipping after changes; six text changes are made (the count of subdividing classes (27), the 10-15% chip optimism in the split comment, the `Class-dependent Recording` marker, the note on the 35 arrays shared with sarcoma_methylation_classification, the note on clinical fit, and a protocol line forbidding test-batch rebalancing), and the one Must left is whether the classes drawn only by clustering stay (issue 1, decided together with `sarcoma_methylation_classification`). The 91 classes stay until then. No container is built yet: the build fails because frames this wide exceed a read limit of pyarrow, the library that reads the data files; that fix is a package change, outside this review. The model probes ran on 2,000 to 10,000 high-variance probes, never on all 428,799. The claim auditor did not re-run the material and chip probes. No probe was re-run after the text changes, which change no data. Since 2026-12-07 the split holds out whole tissue sources in three fixed sets (issue 12, b): 885, 884 and 885 tested samples, the 128 samples of the 10 single-source diagnoses never tested. Since 2026-12-09 the protocol line is dropped (issue 7, b) and age, sex and location are left out (issue 11, e).

**Main points:** Decided 2026-12-07: the split holds out three fixed sets of tissue sources (issue 12, b), as the centre is readable from the profile and models gain from it. Decided 2026-12-09: age, sex and location leave the frame, as their blanks carry the diagnosis across sources (issue 11, e, reversing issue 8, b); the protocol line on test-fold rebalancing is dropped (issue 7, b); no family column or score, as the source never weighs its class families against the classes (issue 2, a, re-deciding b1). Nothing is open. Since 2026-12-03 the target is the pathologists' WHO 2016 diagnosis (issue 1, e); the merges and the 19 samples left out are confirmed (issue 9, a, 2026-12-09), the `Outdated` note added (issue 10, 2026-12-04). Before: check each subdividing class against WHO 2021 and merge only those with no outside definition (issue 1)? Add a scoring column for the 0.9 sign-out threshold or for class families (issue 2)? Accept the one check warning (issue 3)? Recheck (2026-12-01, for Andrej): issues 4, 5, 6, 7 and 8 (`Selection Bias` for the reference set, the split's basis now that the source names each centre, keeping the class-tied material, the protocol line on test-fold rebalancing, age, sex and location from the source's table).

**Record judgment:** valid since the re-target of 2026-12-03 (issue 1, e): the methylation classes were partly drawn by clustering these profiles (SEL-4), the pathologists' WHO 2016 diagnosis is not; the use case (the integrated diagnosis from one array) is a secondary one, so the fit is approximate. The record now carries `Class-dependent Recording` for the material, which is tied to the class (35 classes have one material only) but measured to give no shortcut (material alone: log loss 4.04 against 4.19 for the class shares).

**Issues for the curator:**

1. **Check each subdividing class against WHO 2021 and merge only those with no outside definition?**

   * **Problem:**
     - Some of the 27 classes that subdivide a WHO entity may have no definition outside the clustering of these same profiles.
     - For such classes the score partly measures how well a model recovers the clusters that made the labels.
   * **Effect on the task:** a linear model reaches a macro ROC AUC of 1.000 and a sample's nearest neighbour has its label in 0.909 of cases; log loss still spreads from 0.11 (linear) to 0.48 (LightGBM) to 0.80 (random forest), so the task is not trivial, but part of that separability comes from the label origin.
   * **Background:** the paper states that "all histopathological entities and variants were analysed by unsupervised clustering" ([Capper et al. 2018](https://doi.org/10.1038/nature26000)); the WHO classification of 2021 (CNS5) defines several tumour types and subtypes by their methylation class ([Louis et al. 2021](https://doi.org/10.1093/neuonc/noab106)).
   * **Experiments:** the classifier changed the diagnosis in 129 of 1,104 prospective cases (11.7%, checked); the class description lists 36 classes one to one with a WHO entity, 27 as subclasses of one, 19 not equivalent to one, plus 9 control classes.
   * **Consistency:** `brca`, `glioblastoma` and `ov` were retired on 2026-10-12 for clustering-only subtypes[^sel4]; the sibling `sarcoma_methylation_classification` merges its clustering-only subgroups, with the same "clinical classifier" argument on the other side; keeping all 91 here would depart from both with no fact that sets this case apart, while a class WHO defines by methylation is such a fact, class by class.
   * **Panel:** the advocate, the critic and the precedent checker all back option a; the advocate stresses that the 91 classes are what the classifier in clinical use outputs, the critic that clustering-only classes were retired before.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Check class by class (implemented until 2026-12-03) | the 91 classes kept until the check; then each of the 27 subdividing classes is checked against WHO 2021; a class WHO names, or with another outside definition, stays; the rest merge into their WHO entity; the same way in `sarcoma_methylation_classification` | keeps the subtypes WHO defines by methylation; consistent with the 2026-10-12 retirements and the sibling | a class-by-class reading of WHO 2021; the class count changes |
     | b | Keep all 91 here and undo the sibling's merge | the classes as published in both datasets | the classifier's own output | contradicts the 2026-10-12 retirements |
     | c | Merge every subclass into its entity | fewer classes, none below the WHO entity | no class rests on clustering | loses the subtypes WHO defines by methylation |
     | d | Retire | the dataset leaves | none found | most classes are WHO entities with outside definitions, so a smaller fix is enough |
     | e | Re-target to the pathologists' WHO 2016 diagnosis (implemented) | the target becomes the case list's "Pathological Diagnosis (WHO 2016)" (Supplementary Table 2), the medulloblastoma groups 3 and 4 merged into WHO's non-WNT/non-SHH entity, diagnoses below 8 cases left out: 2,782 samples, 74 diagnoses | the label comes from outside the profiles; the molecular part of the integrated diagnosis is what the array replaces in a lab | not the source's task; the clinic uses the array to refine the histology, not to reproduce it; WHO 2016 vocabulary |

   * **Recommendation:** a, applied the same way in both methylation datasets. **Decision:** a, b, c or d? Decide alike with `sarcoma_methylation_classification` issue 1; the shared test is the across-datasets item **Clustering-defined classes**.

   **Notes for the AI:** on a, list the 27 classes whose relation in `GSE90496_methylationclassdescription.xlsx` is a subclass of a WHO entity, look each up in WHO CNS5 (Louis et al. 2021, the types and subtypes and their "essential and desirable criteria"), map the unnamed ones to their entity in `_clean` with a dict and the reason per class in a `Decision` table; recount the subdividing classes in the curation notes (the 27 / 29 sentence), the task summary's 91 / 82 and the smallest classes; re-run `dataset check`, the log-loss fallback check (2 test and 5 train rows per class) and the light probes; do the same in `sarcoma_methylation_classification`.

   **Andrej (2026-12-03, change):** a is not an option: the clustering is against our rules, and if the rules do not say so clearly enough they are to be adapted. No version of the source task fits the rules, so re-target to the histological diagnosis (e).

   **Answer (AI, 2026-12-03):** no version of the methylation-class task stays within SEL-4: only 29 of the 82 tumour classes equal a WHO entity, and keeping just the classes that match a diagnosis one to one leaves the diagnosis itself as the label, on 1,057 cases.
     - The source's case list (Supplementary Table 2) gives each case's WHO 2016 diagnosis, after a central neuropathology review for 2,492 of 2,801 cases. It is not the clustering's: 30 of the 74 shipped diagnoses span two or more methylation classes, and cases diagnosed as ganglioglioma, pilocytic astrocytoma or pleomorphic xanthoastrocytoma sit in the methylation class of reactive tissue.
     - Two of its diagnoses read as methylation results and are merged: the provisional medulloblastoma groups 3 and 4 (215 cases, no definition outside molecular profiling) into WHO's "non-WNT/non-SHH" entity, and the low-tumour-content glioblastoma (24, the inflamed-tissue class one to one) into glioblastoma, IDH-wildtype.

   **Resolved (2026-12-03, Andrej):** change, e (re-target to the pathologists' WHO 2016 diagnosis). `dataset.py` reads the case list (`41586_2018_BFnature26000_MOESM3_ESM.xlsx`, joined on the Sentrix id) and ships `diagnosis` instead of the methylation class: 2,782 samples, 74 diagnoses of 8 to 391; the merges and the 19 samples left out are issue 9. The task summary, the curation notes, the decision tables, the metric reason and the download notes are rewritten. SEL-4 now says that a clinical classification or classifier adopting a clustering-drawn subtype does not lift the rule, with this dataset in its Cases. `sarcoma_methylation_classification` keeps its own issue 1 (its histology gives the class for 1,048 of 1,077 cases).

   * **Probes on the WHO-diagnosis target (AI, 2026-12-03):** run on the re-targeted definition before the clinical fields were added; the diagnosis is harder than the methylation class but still near the `solved` line.

     | Probe | Diagnosis (74 classes) | Methylation class (before) |
     |---|---|---|
     | Log loss, linear / selected linear / LightGBM / random forest / dummy | 0.452 / 0.395 / 0.644 / 0.921 / 3.708 | 0.134 / 0.133 / 0.326 / 0.884 / 4.189 |
     | Macro ROC AUC, selected linear | 0.996 (`solved` flag) | 1.000 (`solved` flag) |
     | Exact feature copies across train and test | 0.0% | |
     | 1-NN label agreement (chance) | 0.778 (0.043) | 0.909 |
     | Flags | `solved`, `few_minority` (29 diagnoses under 5 test rows in a fold) | `solved` |

   **Andrej (2026-12-03, ok):** (set on the page before the change to e was decided the same day.)
   **Resolved (2026-12-03, Andrej):** the page's ok mark predates the decision for e above, which stands; nothing more changes.

   [^sel4]: **SEL-4** (Must): "A label from unsupervised learning is no real predictive task: a molecular subtype
     defined by clustering (PAM50, expression subtypes, NMF clusters)." Cases: brca_breast_cancer, glioblastoma,
     ov_ovarian_cancer (Lennart, 2026-10-12).

2. **Add a scoring column for the 0.9 sign-out threshold or for class families?**

   * **Problem:**
     - The clinic signs a sample out only at a calibrated score of 0.9 or more, and reports "no match" otherwise (about 12% of prospective cases; the domain practitioner's figure, not checked).
     - A mistake within a class family weighs less for the pathologist than one across families, which log loss does not see.
   * **Effect on the task:** none on validity; a second view of the score closer to the clinic's use.
   * **Panel:** the domain practitioner proposed it; neither the advocate nor the critic pressed it; the mediator left it optional.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Note only | the fit note in the curation notes names the threshold and the "no match" share | no extra column; the metric stays the fallback | the benchmark score ignores the threshold and the families |
     | b | Add a scoring column | the class family per row as a scoring column, for a family-level or thresholded secondary score | closer to the clinic's decision | a second score the benchmark does not use yet; a family mapping to curate |

   * **Recommendation:** a; no benchmark score uses a scoring column yet, and a family mapping would have to be curated first. **Decision:** b (as b1 below).

   **Notes for the AI:** on b, add the family from the class description (its methylation class family column) as a column listed in `task_metadata.scoring_columns`, never a feature.

   **Andrej (2026-12-03, change):** Option b: Add a scoring column. We want a realistic task and that it is a new second score should never be seen as negative.
   **Answer (AI, 2026-12-03):** the framework refuses b as specified: the dataset check fails a scoring column that the metric does not read (`task_scoring_column_unused`, an error, which cannot be accepted like a warning), and no benchmark metric reads a class family.
     - Under the new target the family is the diagnosis's WHO 2016 chapter, not the methylation class family the notes named. `dataset.py` now holds the mapping (`FAMILY`, 17 families: the CNS chapters, the pituitary adenomas by the WHO classification of endocrine tumours, chordoma, esthesioneuroblastoma and retinoblastoma by organ, the 7 normal tissues as one) and asserts that it covers every shipped diagnosis; the column itself is not in the frame.
     - The 0.9 sign-out threshold stays a note under any option: a threshold is no column.

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | b1 | Ship the family once the framework allows a scoring column for a secondary score (decided; `FAMILY` in the definition until the framework change) | a framework change in its own PR (a scoring-column role no metric reads, kept out of the features); then `diagnosis_family` ships from `FAMILY` | the decision as made; other datasets can use the same role | waits for the framework change |
     | b2 | A family-aware metric | the primary metric reads the family (e.g. log loss plus a family-level log loss) | the column ships now | a metric of our own instead of the source's fallback, a departure from the metric rules |
     | b3 | Keep the mapping only | `FAMILY` in the definition, documented in the curation notes | nothing waits | no benchmark can score by family from the frame |

   * **Recommendation (2026-12-03):** b1, with the framework change as its own PR. **Decision:** b1.

   **Andrej (2026-12-03, change):** the page mark, without a note, after the answer above.

   **Answer (AI, 2026-12-04):** a change mark without a note does not say which of b1, b2 and b3 it takes, so the issue
   stays open. b1 (recommended) needs a framework change in its own PR first; nothing in this dataset changes until
   then.

   **Andrej (2026-12-09, chat):** all as suggested (b1).

   **Resolved (2026-12-09, Andrej):** b1 (the family ships as a scoring column once the framework allows a scoring column that no metric reads, in a framework change of its own). dataset.py: nothing changes; `FAMILY` stays, and the curation notes say it ships after the framework change. Record: decision set, CC line added.
   **Reversed (2026-12-09):** decision a below drops `FAMILY`; this decision stays as history.

   **Andrej (2026-12-09, chat):** no metric whose weight between the two levels cannot be justified; asked whether the source gives a basis for the metric.
   **Answer (AI, 2026-12-09):** the source gives no basis for a weight, and our family mapping has none.
     - Capper et al. 2018 defined eight methylation class families: "The vast majority of cross-validation misclassifications occurred within eight groups of histologically and biologically closely related tumour classes, distinction of which is currently without clinical impact (with the possible exception of choroid plexus tumours)". Scores within a family are summed.
     - It reports the two levels side by side, never combined: error 4.28% on the classes, "1.14%" for "the clinically relevant groupings"; also multiclass AUC and Brier score.
     - Our `FAMILY` (17 WHO chapters) is no grouping of the source.
     - Under the WHO 2016 diagnosis target (issue 1, e) the families map as follows:

       | Source family | Cases | Diagnoses of its cases |
       |---|---|---|
       | ATRT | 112 | one |
       | ENB | 39 | one |
       | MB, SHH | 136 | one |
       | MB, G3/G4 | 215 | groups 3 and 4, merged in issue 9 |
       | GBM | 306 | glioblastoma IDH-wildtype 300, gliosarcoma 6 |
       | LGG, PA | 176 | pilocytic astrocytoma 156, six small diagnoses 20 |
       | PLEX | 83 | papilloma 24, atypical papilloma 31, carcinoma 28 |
       | GLM, IDH | 204 | diffuse and anaplastic astrocytoma IDH-mutant, oligodendroglioma and anaplastic oligodendroglioma, glioblastoma IDH-mutant |

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Note only, drop `FAMILY` | the curation notes cite the source's families, the two error rates and the mapping | log loss on the 74 diagnoses stays; no unsupported mapping | no family-level score from the frame |
     | b | Score at the source's family level | log loss on the diagnoses collapsed by the eight families | the source's "clinically relevant" level, no weight | merges at scoring the grades and 1p/19q status the target keeps apart, plexus tumours included |
     | c | Keep b1 | as decided | — | a promise on a framework change, with families of our own |

   * **Recommendation (2026-12-09):** a. **Decision:** a.

   **Andrej (2026-12-09, chat):** yes, go with a and drop FAMILY.

   **Resolved (2026-12-09, Andrej):** a, re-deciding b1. dataset.py: `FAMILY` and its assert removed; the curation note cites the source's eight families, the two error rates and how they map onto the diagnoses. Record: decision set, CC line replaced.


3. **Accept the check's warning about stratifying by the 91 classes?**

   * **Problem:**
     - `dataset check` warns that stratifying by `methylation_class` uses 91 distinct values.
     - That column is the target, and stratifying by class keeps every class in every fold (at least 2 test and 5 train rows each, checked on all 30 splits).
   * **Effect on the task:** none; without stratification the 8-sample classes could miss a fold, and the log loss would not be computable there.
   * **Panel:** the claim auditor confirmed the per-fold class counts; the task gamer's rebalancing exploit rests on these stratified folds and is covered by the protocol line in the split comment (a model scores each test sample on its own).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Accept the warning | the text below goes into `accepted_check_warnings` | every class in every fold | the class-stratified folds allow the test-batch rebalancing (about 8% lower log loss), which the protocol line forbids |
     | b | Leave it open (implemented) | the warning stays unaccepted | none found | the check keeps warning |

   * **Recommendation:** a. **Decision:** accept the warning, yes or no?

   **Notes for the AI:** on yes, add to `accepted_check_warnings` in `dataset.py`: `{"task_stratify_high_cardinality": "Stratified by the target, 91 classes of 8 or more samples: every test fold holds 2 or more and every train side 5 or more samples of each class (30 splits checked), which the log loss needs."}`, then a light check (no full `dataset check` needed beyond the warning list).

   **Andrej (2026-12-03, change):** Option a: Accept the warning.
   **Resolved (2026-12-03, Andrej):** change, a (accept the warning). `accepted_check_warnings` holds `task_stratify_high_cardinality` for the 74 diagnoses of 8 or more samples (2 or more of each in every test fold), with the protocol line of issue 7 as the reason the fixed shares matter.
   **Note (AI, 2026-12-07):** the held-out source sets of issue 12 (b) replace the stratified folds, so the split no longer stratifies and the acceptance is dropped from `accepted_check_warnings`; the decision above stands for the split it was made on.

4. **Mark the reference set `Selection Bias`, as it holds only re-reviewed cases of high tumour content that each belong to a class?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules (the selection-bias pattern, the field check of a score and the use-case rule amended on 2026-11-11), with the paper's Supplementary Table 2 counted today; decided alike with the same issue in `sarcoma_methylation_classification` (issue 7) and `tcga_pancancer_tumor_type` (issue 5).
   * **Problem:**
     - Every reference case was histologically re-assessed, cut from an area of 70% tumour content or more and belongs to a class of eight or more cases, while in the source's prospective series 127 of 1,104 profiled cases (11.5%) reached no class and 139 got a class that disagreed with the pathologist.
     - The definition names this in `fit_reason` and the fit note, but the record has no `Selection Bias`, which the selection-bias pattern gives for "only typical or confirmed cases" and which `sarcoma` and `lung_adenocarcinoma_metastasis` carry[^selbias4].
   * **Background:** unlike the sarcoma sibling, the histology does not settle the class here: Supplementary Table 2's diagnosis (WHO 2016) maps to a single class for 1,057 of the 2,801 cases (57 of 88 diagnoses), and its most frequent class covers 2,077 (74.2%); glioblastoma, IDH-wildtype (367 cases) spans 14 classes and pilocytic astrocytoma (164) 6. So the label is a separate work-up's, not a reading of the slide, and the use-case rule's cross-check clause does not apply[^use1_4]. The "no match" share, noted as the domain practitioner's unchecked figure, is now checked: 977 of 1,104 matched at a score of 0.9 or more (Results, "Clinical implementation").
   * **Effect on the task:** none on the data; the scores hold for typical, classifiable cases, and the gap to routine use is the selection.
   * **Experiments:** today's task probe (10,000 probes drawn at random, 30 splits) against the source's cross-validation:

     | Measure | Value | Source |
     |---|---|---|
     | Log loss, linear / selected linear / LightGBM / random forest / class shares | 0.134 / 0.133 / 0.326 / 0.884 / 4.189 | task probe |
     | Macro ROC AUC, linear | 1.000 (`solved` flag) | task probe |
     | Classifier's cross-validated error / AUC | 4.3% / 0.99 | Capper et al. 2018 (as in the curation notes) |
     | Prospective cases with a class at a score of 0.9 or more | 977 of 1,104 (88.5%) | Capper et al. 2018 |
     | Prospective classes concordant with pathology / revised in favour of the class | 838 / 129 of 139 discordant | Capper et al. 2018 |

   * **Consistency:** `sarcoma` and `lung_adenocarcinoma_metastasis` carry the marker with an approximate fit; `lung_cancer` was retired (2026-11-10) because the slide settles its label, which Supplementary Table 2 shows is not the case here. The score is in line with the source's own cross-validation, so the field check finds no gap left to explain[^tp11_4].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Approximate fit, no marker (implemented) | `fit_reason` names the selected samples; no marker | no change | the record misses a concern its siblings mark |
     | b | Add `Selection Bias` | the marker, an Assessment line with the counts above, the checked 11.5% in the fit note | follows `sarcoma` and `lung_adenocarcinoma_metastasis`; names the evidence | none found |
     | c | Retire like `lung_cancer` | `No (Retired)` | no task scored only on resolved cases | the histology gives the class for only 74% of cases, so the label is no cross-check; the classifier is in routine use |

   * **Recommendation:** b; a concern flag that leaves the verdict, and here the case for c is weaker than for the sarcoma sibling, as the histology does not settle the class. **Decision:** a, b or c (decide alike with `sarcoma_methylation_classification` issue 7 and `tcga_pancancer_tumor_type` issue 5)?

   **Notes for the AI:** on b, add `Selection Bias` to `decision_markers`, an Assessment line (Supplementary Table 2 of Capper et al. 2018, https://static-content.springer.com/esm/art%3A10.1038%2Fnature26000/MediaObjects/41586_2018_BFnature26000_MOESM3_ESM.xlsx: 1,057 of 2,801 cases in single-class diagnoses, 2,077 in the diagnosis's most frequent class; prospective 977 of 1,104 matched, 838 concordant, 139 discordant, 129 revised), replace "the domain practitioner's figure, not checked" in the fit note by "127 of 1,104, Results", a CC line and `Andrej` in `checked_by`. On c, `No (Retired)` with the marker and a CC line, `v2_path` cleared, the folder removed.

   **Andrej (2026-12-03, change):** Option b: Add Selection Bias.
   **Resolved (2026-12-03, Andrej):** change, b (add `Selection Bias`). The record carries the marker and an Assessment line with the counts; the fit note names it. Under the new target the histology-gives-the-class count above is moot (the diagnosis is the label); the selection of re-reviewed, high-purity cases of diagnoses with 8 or more cases is what the marker names.

   [^selbias4]: **Selection bias** (selection.md, Patterns; Andrej, 2026-10-20): rows not drawn from the population the
     use case predicts for, such as only typical or confirmed cases (`sarcoma`), are marked `Selection Bias`; the
     verdict is usually still `Yes`, and the gap is named in `fit_reason`.
   [^use1_4]: **USE-1** (Must; amended 2026-11-11, Lennart, on lung_adenocarcinoma_metastasis): a label read from the
     specimen the features measure and settled before them leaves only a cross-check; a label found by a separate
     work-up is ground truth, also for a retrospective series of resolved cases.
   [^tp11_4]: **TP-11** (Must): check the score against what the field reports; a score in line with the field needs
     nothing more.

5. **Declare the split's basis as a new patient's tumour, or as a tumour from a centre the data does not hold, now that the source names each case's centre?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's split decision tree; the port declared the random leaf on the reading that "the centres of the samples are not in the data", which the paper's Supplementary Table 2 contradicts; decided alike with `sarcoma_methylation_classification` issue 6 and `tcga_pancancer_tumor_type` issue 6.
   * **Problem:**
     - Supplementary Table 2 gives each case's tissue source (52 centres, trials and registries, keyed by the Sentrix id GEO also carries) and its array processing date (2011-06-10 to 2015-12-18), while the definition, its time basis and the split auditor say neither is known.
     - The classifier is an online tool that other centres use (the source reports five external centres with reclassification rates of 6% to 25%), so a new centre is the use case; on that reading the tree takes the place step, where the centres fail the enough-groups check, and ends at a random split forced from a group with a group basis naming the centre[^place5].
   * **Background:** 12 classes (155 cases) come from one source only and 25 classes take 80% or more from one; Heidelberg alone sends 782 cases; the chip grouping the panel measured already left 9 to 29 test samples of an absent class in 4 of 6 splits. The class does not change once assigned, so the `Timeless` basis stays under either option; the array date dates the profiling, not the label.
   * **Effect on the task:** none on the rows or the folds; the README and the data tags say either that other centres are untested or that the use case holds out a centre the split cannot (`ForcedIIDFromGrouped`).
   * **Consistency:** `sarcoma` and `lung_adenocarcinoma_metastasis` declare the first; `pheochromocytoma_paraganglioma_metastasis` and `deafness_gene_carrier_hearing_loss` reach the forced place leaf; `tcga_pancancer_tumor_type` issue 6 recommends the second, `sarcoma_methylation_classification` issue 6 the first unless a new lab is the use case.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | A new patient's tumour (implemented) | `Timeless` on the random leaf; other centres named as untested | no change; same as `sarcoma` | rests on "no centre in the data", which no longer holds; the use case's external centres stay in prose |
     | b | A tumour from a centre the data does not hold | `Timeless` plus a group basis on the tissue source, the forced place leaf | the tag says the use case asks for more than the split tests; same as `tcga_pancancer_tumor_type`'s recommendation | departs from `sarcoma` unless the siblings move too |

   * **Recommendation:** b, decided with the two siblings: the source itself reports the tool's use at other centres. Under either option the claims that no centre and no date per sample exist are corrected. **Decision:** a or b?

   **Notes for the AI:** on b, set `split_leaf = "L-PLACE.random"`, keep the `Timeless` time basis and add `group_basis = GroupBasis(...)` (imported from `data_foundry.definition`) naming the tissue source of Supplementary Table 2 (52 sources), why it cannot be held out (12 classes from one source, 25 with 80% or more from one) and the overlap left (every test case's centre is in training); re-run `dataset check` and the split tests. Under either option: the time basis's "with no date per sample" and the splits comment's "The centres of the samples are not in the data" become "the source's Supplementary Table 2 gives the centre and the array date (2011 to 2015), which the frame does not ship"; `collection_period` from the array dates (profiled 2011 to 2015) instead of `Unknown`, with its Assessment line.

   **Andrej (2026-12-03, change):** Option b: A tumour from a centre the data does not hold.
   **Resolved (2026-12-03, Andrej):** change, b. `split_leaf = "L-PLACE.random"`, the `Timeless` time basis kept, and a `group_basis` on the tissue source (set by Andrej, 2026-12-03): 52 sources, 10 diagnoses (128 samples) from one source only, 25 with 80% or more from one, every test sample's source in training but for the 3 single-sample sources. The time basis and the splits comment now say the case list gives the centre and the array date (2011-06-10 to 2015-12-18), which the frame does not ship; `collection_period` is 2011-2015 with its Assessment line. The rows and folds do not change.
   **Note (AI, 2026-12-07):** issue 12 (b, 2026-12-07) supersedes this declaration: the split now holds out whole tissue sources in three fixed sets, so the time basis is `UnseenGroup` and the `group_basis` (random, forced from the source grouping) is gone; the leaf is now `L-PLACE.sets` (fixed sets of whole places held out). The use case declared here (a tumour from a centre the data does not hold) is the one the new split tests.

   [^place5]: **SPLIT-35** (Should): when the use case holds out a group the split cannot hold out, the split is random
     with `ForcedIIDFromGrouped` and a group basis that names the group and the overlap left. **SPLIT-36** (Should):
     the split decision tree, walked from the collection type; for banked specimens its first question is whether the
     model meets a new item of the kinds held, or another laboratory, site or instrument.

6. **Keep the tissue material as a feature, though 35 classes come from one material only?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules on class-dependent recording; the panel kept the material and added the `Class-dependent Recording` marker as a change needing no decision, so no curator has ruled on the keep; decided alike with `sarcoma_methylation_classification` issue 3 and `tcga_pancancer_tumor_type` issue 1 as the line for such keeps.
   * **Problem:**
     - FFPE or frozen tissue is tied to the class (34 classes FFPE only, one frozen only, 591 samples), and the betas carry it (ROC AUC 0.976), so a model could read the material as a class cue.
     - The rules on class-dependent recording fix an artefact or keep it with a note, and every keep of this kind is a curator's call[^cdr6].
   * **Effect on the task:** measured as none: material alone lowers the log loss from 4.19 to 4.04, a random forest scores 0.728 without it and 0.731 with it, and samples of their class's rarer material score 0.64 against 0.65 (curation notes).
   * **Consistency:** the record's marker, as on `sarcoma`, `lung_adenocarcinoma_metastasis` and `lung_cancer_epithelial_genexp`; the sarcoma sibling keeps its array type's small shortcut (its issue 3, open); every reference array here is a 450k array, so no array-type route exists.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the material, with the marker (implemented) | `material` ships; the notes give the measured null | the lab knows it; the authors' classifier corrects for it; measured no gain | the class tie stays in the data |
     | b | Drop `material` | betas only | no class-tied column | removes nothing: the betas carry the material at ROC AUC 0.976 |

   * **Recommendation:** a; the measured null and the betas' own signal leave the drop without effect. **Decision:** a or b?

   **Notes for the AI:** on b, drop `material` in `_clean` and `_feature_types`, rewrite the Material bullet and `known`; re-run `dataset check` and the leak probe. On a, add a `Potential leak, kept on purpose:` lead to the Material bullet with its numbers.

   **Andrej (2026-12-03, ok):**
   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (a), `material` kept with the `Class-dependent Recording` marker; the Material bullet now leads with "Potential leak, kept on purpose:" and its numbers (37 of the 74 diagnoses FFPE only, 634 samples).

   [^cdr6]: **LEAK-13 to LEAK-15** (Must): class-specific recording is harmonised or dropped after measuring what the
     fix removes; an artefact confined to features a practical model would not rely on is fixed or kept with a note;
     the `Class-dependent Recording` marker says whether it was fixed, kept with a note or is still open.

7. **Keep the protocol line that forbids rebalancing a test fold's probabilities?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules; every kept potential leak or protocol line of a definition gets its own decision, and this line was added by the panel as a change needing none.
   * **Problem:**
     - Rescaling a test fold's predicted probabilities so their class totals match the training shares lowers a logistic regression's log loss from 0.117 to 0.108 (3 of 30 splits, task gamer), because the folds are stratified by class (issue 3).
     - The splits comment forbade it (until 2026-12-09) as a method that reads the test block as a whole, which the rule on evaluation leaks fixes by a protocol line[^leak9_7].
   * **Effect on the task:** an honest model scores each sample alone, as the deployed classifier does; the line only names the exploit.
   * **Consistency:** the same kind of line as `medical_facility_operational_data`'s and the sweep's six temporal datasets (2026-11-30), there for a later row, here for the batch's class mix.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the protocol line | the line in `splits_comment` | names a measured 8% exploit; costs nothing | a line the benchmark has to check |
     | b | Drop the line (implemented) | no protocol text | a shorter comment | the exploit goes unnamed |
     | c | Folds not stratified by class | the exploit loses its fixed class shares | no line needed | the 8-sample classes can miss a fold, and the log loss cannot be computed there (issue 3) |

   * **Recommendation:** a, decided with issue 3 (before 2026-12-09; see the note). **Decision:** b.

   **Note (AI, 2026-12-09):** re-measured on the three centre sets of issue 12, which replaced the stratified folds
   (option c is now how the folds are drawn). Logistic regression on the 5,000 most variable probes plus material, the
   same tested samples under both splits:

   | Split | Log loss | Rescaled to the training shares (iterated) | One-step prior correction | Test mix against training (total variation) |
   |---|---|---|---|---|
   | 3 centre sets | 0.632 (SE 0.095) | 1.773 | 0.934 | 0.47 |
   | 3 x 3 random folds, same samples | 0.342 (SE 0.007) | 0.327 | 0.329 | 0.02 |

   - The exploit the line names no longer pays: a held-out centre set's diagnoses differ from training's by 0.47 of
     their mass, so pulling the predictions to the training shares raises log loss from 0.632 to 1.773.
   - A method that estimates the test set's own class mix from the test block (an EM prior adaptation) could gain
     from that shift instead; it reads the test block as a whole as the line forbids (measured in the next note: it
     does not gain).

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a2 | Keep a protocol line, rewritten | the splits comment forbids adapting predictions to the test block as a whole, without the old numbers | names the exploit the centre sets open (the test mix differs) | an exploit not measured |
     | b | Drop the line (implemented) | no protocol text | the measured exploit is gone | an adaptation to the test mix goes unnamed |

   * **Recommendation (2026-12-09):** a2. **Decision:** b.

   **Note (AI, 2026-12-09):** the EM prior adaptation measured as well. Logistic regression on the 5,000 most variable
   probes plus material; the three centre sets against 3 x 3 random folds on the same tested samples; mean over the
   splits:

   | Split | Log loss as predicted | Pulled to the training class shares (iterated) | Adapted to the test set's own class mix (EM prior adaptation, Saerens et al. 2002) | Test mix against training (total variation) |
   |---|---|---|---|---|
   | 3 centre sets | 0.632 | 1.773 | 2.182 | 0.47 |
   | 3 x 3 random folds, same samples | 0.342 | 0.327 | 0.664 | 0.02 |

   - No method that reads the test block as a whole pays on the shipped split: both raise the log loss, so there is
     no exploit to name; option a2's premise (an EM adaptation could gain) does not hold.

   **Andrej (2026-12-09, chat):** all as suggested (b).

   **Resolved (2026-12-09, Andrej):** b (drop the line: no protocol text, as no test-block method pays on the held-out source sets). dataset.py: the "Protocol: ..." sentence is removed from `splits_comment`. Record: decision set, the EM measurement added as a note, CC line added.

   **Notes for the AI:** on b, remove the "Protocol:" sentence from `splits_comment`; on c, see issue 3 (no option there supports it).

   [^leak9_7]: **LEAK-9** (Should): an evaluation-level leak, where a model can read other test rows, is fixed in the
     scoring or by a protocol line the benchmark checks; a method that learns from the test block is called out and
     not benchmarked.

8. **Add the age, sex and tumour location that the source's Supplementary Table 2 gives for each case?**

   * **Raised (AI, 2026-12-01):** in a recheck of the claims the review rests on: the curation notes say "GEO gives none besides the class and the material" and the fit note that age and location "are not in the data", but Supplementary Table 2, keyed by the Sentrix id GEO carries, has them for most cases.
   * **Problem:**
     - The neuropathologist always has the age and the tumour's location, and the domain practitioner names both as strong cues (ependymoma subgroups by site, medulloblastoma against adult tumours by age); the sarcoma sibling ships its site and manifestation from its paper's table.
     - Their blanks follow the class in part: age is missing for 299 cases, 92% of one control class and 88% of another, and location for 430, up to 59% of one glioblastoma subclass, which the rule on class-specific recording asks to measure before shipping[^leak13_8].
   * **Effect on the task:** none measurable on the score: with the betas, the three columns change the log loss by -0.0002 (SE 0.0002) and their blanks alone by -0.0001 (SE 0.0001); the inputs would be nearer the pathologist's, and the task moves from the classifier's betas-only view to the actor's.
   * **Experiments (2026-12-01):** the task gamer's logistic regression (C=0.05, standardised on the training rows) on the 5,000 probes of highest variance over each split's training rows plus `material`, the shipped 30 splits, log loss. Supplementary Table 2 joined on the Sentrix id for all 2,801 cases (its material agrees with GEO's for 2,797); age as a number with the training median for blanks and a missing flag, sex and the location's first part (supratentorial, posterior fossa, spinal, mesenchyme, meningeal unspecified, peripheral nerve) one-hot with missing as a level; blanks: age 299, sex 57, location 430. Differences are paired over the 30 splits:

     | Variant | Log loss | Accuracy | Difference to betas and material: mean, SE, range over splits |
     |---|---|---|---|
     | Betas and material (as shipped) | 0.1149 | 0.969 | |
     | Plus age, sex and location | 0.1147 | 0.969 | -0.0002, SE 0.0002, -0.0018 to +0.0024 |
     | Plus only the three missing flags | 0.1149 | 0.970 | -0.0001, SE 0.0001, -0.0011 to +0.0017 |
     | Material only, no betas | 4.061 | 0.064 | |
     | Material and the three missing flags, no betas | 3.952 | 0.093 | |
     | Material, age, sex and location, no betas | 3.191 | 0.201 | |

     The setup reproduces the gamer's baseline: 0.1170 on the first three splits, as reported (0.1174 with the probes picked over all rows, as the gamer did; 0.1148 over all 30 splits). Without the betas the blanks carry some class information (4.06 to 3.95) and the three columns more (3.19), but the betas already hold it. The SE treats the 30 splits as independent, though the ten repeats share rows, so the per-split range is the safer noise guide.
   * **Consistency:** `sarcoma_methylation_classification` ships `site` and `manifestation` and has the blank question open (its issue 8); `tcga_pancancer_tumor_type` ships no clinical column. The histology stays out in every option, as in the sarcoma sibling (it is part of the work-up that set the class).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Betas and material only (implemented) | as now; the two claims corrected to "in the source's table, not shipped" | the DKFZ classifier's own inputs; no class-tied blanks | the actor's age and location are left out though the source has them |
     | b | Add age, sex and the location's compartment | three columns from Supplementary Table 2, after a run with and without them and with their blanks alone | inputs the actor holds; consistent with the sarcoma sibling | class-tied blanks to measure; a fourth source file to download |

   * **Recommendation:** b: the run shows the blanks alone give no gain beyond the noise (-0.0001, SE 0.0001), so the condition set for b holds; the columns themselves add nothing measurable to this model either, so b is a matter of the actor's inputs, not of the score. Either way the two claims are corrected. **Decision:** a or b?

   **Notes for the AI:** a model run is needed before b (on the cluster): logistic regression as the task gamer's (5,000 probes plus material, 30 splits) with and without age, sex and location, and with only their missing flags. On b, download Supplementary Table 2 (https://static-content.springer.com/esm/art%3A10.1038%2Fnature26000/MediaObjects/41586_2018_BFnature26000_MOESM3_ESM.xlsx) in `download_description`, join on the Sentrix id, keep `Age (years at operation)` as a number, `Sex` and the first part of `Tumour Location` (supratentorial, posterior fossa, spinal, ...) as categories with "not available" as missing; drop the diagnosis, centre, review mode, stage, purity, TCGA class, date and array id; rewrite `known`, the Prediction point and fit note; re-run `dataset check` and the leak probe. On a, change the two sentences only.

   **Andrej (2026-12-03, change):** Option b: Add age, sex and the location's compartment. Make sure be very careful with class-tied blanks
   **Resolved (2026-12-03, Andrej):** change, b. `dataset.py` ships `age` (number), `sex` and `location` (the compartment, the first part of "Tumour Location") from Supplementary Table 2, "not available" as a blank (age 298, sex 56, location 429 of 2,782). The blanks were measured again on the new target: they carry diagnosis information that the betas do not fully cover (−0.0022 log loss, SE 0.0002, from the blanks alone), so the question whether to harmonise them is issue 11, not settled here.
   **Reversed (2026-12-09):** issue 11 (e) drops the three columns again; this decision stays as history.

   [^leak13_8]: **LEAK-13** (Must): class-specific recording conventions are harmonised, and a column filled in for
     one class only is dropped, after measuring how much the fix removes; **USE-3** (Must): a field blank because the
     outcome is known is a leak.

9. **Merge the two clustering-defined medulloblastoma groups and the low-tumour-content glioblastoma, and leave out the diagnoses below 8 cases?**

   * **Raised (AI, 2026-12-03):** with the re-target of issue 1 (e).
   * **Problem:**
     - Medulloblastoma groups 3 (77) and 4 (138) are WHO 2016's provisional variants, defined by molecular profiling with no single marker: kept apart, they would bring back classes of clustering[^sel4_9].
     - "Low tumour cell content glioblastoma, IDH wildtype with high inflammatory cell infiltration" (24) is the diagnosis glioblastoma plus a description of the sample, and it matches the methylation class of inflamed tissue one to one.
     - 10 diagnoses have fewer than 8 cases (19 samples: anaplastic meningioma 5, anaplastic astrocytoma IDH-wildtype 3, paediatric diffuse astrocytoma of unresolved status 3, anaplastic ganglioglioma 2, six with one case each).
   * **Background:** the source required "a minimum of eight cases per group" for its classes; at 8 a stratified test fold holds 2 cases of the diagnosis and its training side 5, which the log loss needs. Tanycytic ependymoma (1) and one fetal normal pituitary are written as their entity, as WHO lists them under it. "CNS embryonal tumour, NOS" (71) stays a diagnosis: WHO 2016's own category when the markers do not resolve an embryonal tumour.
   * **Effect on the task:** 74 diagnoses on 2,782 samples instead of 88 written diagnoses on 2,801.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Merge and leave out as described (implemented) | groups 3 and 4 as "medulloblastoma, non-WNT/non-SHH"; the low-content glioblastoma as glioblastoma, IDH-wildtype; diagnoses below 8 cases left out | no clustering class; the source's own minimum | 19 samples and 10 rare diagnoses leave |
     | b | Keep the 19 by merging into broader diagnoses | the rare grades and variants join a sibling diagnosis (anaplastic and rhabdoid meningioma with atypical meningioma, the IDH-wildtype astrocytomas with glioblastoma, IDH-wildtype, ...) | every sample stays | merges WHO keeps apart, chosen by us |
     | c | Keep the low-content glioblastoma as its own class | the 24 samples keep their written diagnosis | the case list as written | a class that equals a methylation class one to one, the sample's purity rather than its diagnosis |

   * **Recommendation:** a. **Decision:** a.

   **Andrej (chat, 2026-12-09):** "5: Yes" (merge and leave out as described).

   **Resolved (2026-12-09, Andrej):** a, as implemented: groups 3 and 4 as "medulloblastoma, non-WNT/non-SHH", the low-content glioblastoma as glioblastoma, IDH-wildtype, and the 10 diagnoses below 8 cases (19 samples) left out; 74 diagnoses on 2,782 samples. Nothing in `dataset.py` changes. Under the centre sets of issue 12 the floor of 8 rests on the source's own minimum per class; the stratified-fold count in the Background belongs to the random split it replaced.

   [^sel4_9]: **SEL-4** (Must): a label from unsupervised learning is no real predictive task; a clinical
     classification or classifier that adopts such a subtype does not lift the rule.

10. **Mark the task `Outdated`, as its diagnoses follow WHO 2016, which WHO 2021 replaced?**

   * **Raised (AI, 2026-12-03):** with the re-target of issue 1 (e).
   * **Problem:**
     - The target is the WHO 2016 integrated diagnosis; WHO 2021 (CNS5) renamed several entities and defines some types by their methylation profile, so a lab today reports other names for part of these tumours.
     - The case list cannot be mapped to WHO 2021 without a new review of each case.
   * **Effect on the task:** none on the data; a note on what the labels stand for.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | No marker (implemented) | the fit note names WHO 2016 and its replacement | the labels are a real, reviewed diagnosis | a reader may take the labels for today's classification |
     | b | Add `Outdated` as a note | the marker, naming WHO 2021 as what replaced the vocabulary | says plainly what a newer task would use | none found |

   * **Recommendation:** b, as `Outdated` is a note on a kept dataset when today's task would use other labels[^sel18_10]. **Decision:** a or b?

   **Andrej (2026-12-04, change):** Option b: Add Outdated as a note.

   **Resolved (2026-12-04, Andrej):** change, b. The record carries the `Outdated` marker; `dataset.py`'s curation notes
   gain an Outdated note naming WHO 2021 (CNS5) as what replaced the WHO 2016 vocabulary; the fit reason already names
   it. Nothing in the data changes. The record has the CC line.

   [^sel18_10]: **SEL-18** (Should): `Outdated` alone does not leave a dataset; on a kept one it is a note, and the
     record names what replaced it.

11. **Harmonise the blanks of age, sex and location, which follow the referring centre and through it the diagnosis?**

   * **Raised (AI, 2026-12-03):** with issue 8 (b), on Andrej's instruction to be very careful with class-tied blanks; measured on the WHO 2016 target.
   * **Problem:**
     - The blanks are the recording of a source, not of a patient: the age is blank for every commercial sample (BioChain, 19: 12 of the 13 normal cortex, 7 of the 8 normal cerebellum), the location for every sample of the NOA trial cohort (38, anaplastic gliomas) and for 101 of Burdenko's 378; through the sources, the share of blanks differs by diagnosis (age blank for 50% of pilomyxoid astrocytomas, 37% of diffuse midline gliomas, 25% of glioblastomas IDH-wildtype; 0% for most others)[^leak13_11].
     - With the betas, the three missing flags alone lower the log loss by 0.0022 (SE 0.0002; 28 of 30 splits lower), 80% of what the three columns with their values give (0.0028); the gain sits in small diagnoses whose blanks cluster in one source (pilomyxoid astrocytoma 0.087, gliosarcoma 0.066 lower log loss from the flags).
     - Without the betas, the flags lower the log loss from 3.58 to 3.48, and 2.8 of that per-sample gain falls on the two commercial normal tissues (normal cortex 5.01 to 3.35).
   * **Experiments (2026-12-03):** the task gamer's logistic regression (C=0.05, standardised on the training rows) on the 5,000 probes of highest variance over each split's training rows plus `material`, 30 random splits of the 2,782 samples stratified by diagnosis (10 x 3 folds), log loss; differences paired over the splits:

     | Variant | Log loss | Accuracy | Difference to betas and material: mean, SE, range |
     |---|---|---|---|
     | Betas and material | 0.3465 | 0.889 | |
     | Plus age, sex and location (as shipped) | 0.3437 | 0.889 | −0.0028, SE 0.0002, −0.0064 to −0.0014 |
     | Plus only the three missing flags | 0.3443 | 0.889 | −0.0022, SE 0.0002, −0.0043 to +0.0004 |
     | Material only, no betas | 3.580 | 0.141 | |
     | Material and the three flags, no betas | 3.477 | 0.163 | |
     | Material, age, sex and location, no betas | 2.830 | 0.276 | |

   * **Consistency:** the centre itself is a leak of this dataset (issue 12); the blanks are one of its channels, readable from the table rather than the profile. `sarcoma_methylation_classification` has the same question open for its `manifestation` (blank for every control).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the blanks | the three columns as the case list gives them | the inputs as a lab receives them | a source's recording habit, tied to diagnoses, reaches the model (−0.0022 measured) |
     | b | Blank the column for a whole source where it is mostly blank | a source that leaves a field blank for most of its samples ships it blank for all (BioChain age; NOA and Burdenko location, ...), so a blank says "this source" and no more within it | removes the within-source pattern | the source pattern stays, as the centre itself does under a random split |
     | c | Drop the column whose blanks carry the most | measure each column's flag alone, drop the one that carries the gain (likely the location) | removes that channel | loses an input the actor holds |
     | d | Decide with the split (issue 12) | under held-out centres a source's habit no longer helps on a test source it never saw; re-measure the flags under that split and decide then | measures the blanks where the use case puts them | measured 2026-12-07: the gain stays (−0.0032), so d decides nothing by itself |
     | e | Drop the three columns (implemented) | age, sex and location leave the frame | removes every blank channel; on the held-out source sets their values add nothing to the betas (+0.0011, SE 0.0011) | reverses issue 8 (b): loses inputs the actor holds, which carry signal without the betas (log loss 4.18 to 3.60 from material alone) |

   * **Recommendation:** e (new 2026-12-07; was d); on the held-out source sets the three columns help a model only through their blanks (−0.0069 against the same columns with blanks imputed), the gain is spread over all three columns so dropping one (c) leaves most of it, and their values add nothing beside the betas. **Decision:** e.

   **Notes for the AI:** on b, per column list the sources with 80% or more blanks and blank that column for all their samples in `_clean`, with a decision table; on c, run the gamer's model with each flag alone first. Re-run `dataset check` and the leak probe either way.

   [^leak13_11]: **LEAK-13** (Must): class-specific recording conventions are harmonised, and a column filled in for
     one class only is dropped, after measuring how much the fix removes.

   **Answer (AI, 2026-12-07):** on the held-out source sets of issue 12 the blanks still help: the three missing flags lower the log loss by 0.0032 (SE 0.0009, paired over the 2,654 tested samples), more than under random folds on the same samples (0.0020), while the columns' values without their blanks add nothing (+0.0011); so recommendation d's premise does not hold, and the blanks are a class-dependent recording that crosses sources, not only a source's habit.
   - Setup as in the earlier measurement: multinomial logistic regression (C=0.05, standardised on the training rows) on the 5,000 probes of highest variance over each split's training rows plus `material`; the three shipped centre-set splits against 3 repeats of 3 random folds stratified by diagnosis, both scored on the 2,654 samples the centre sets test (random: mean per sample over the repeats); differences per sample, mean and SE over the samples. "Values" sets a blank age to the training median and a blank sex or location to no category, so the model sees the values and not the blanks.

     | Variant (with betas and material) | Centre sets: log loss | Difference to betas and material (SE) | Random folds, same samples: log loss | Difference (SE) |
     |---|---|---|---|---|
     | Betas and material | 0.6318 | | 0.3503 | |
     | Plus age, sex and location as shipped (blanks as missing) | 0.6261 | −0.0057 (0.0012) | 0.3476 | −0.0027 (0.0007) |
     | Plus only the three missing flags | 0.6286 | −0.0032 (0.0009) | 0.3483 | −0.0020 (0.0006) |
     | Plus the values, blanks imputed (no flags) | 0.6330 | +0.0011 (0.0011) | 0.3495 | −0.0008 (0.0005) |
     | Shipped columns against the values without blanks | | −0.0069 (0.0011) | | −0.0019 (0.0006) |

   - Per centre set (885, 884 and 885 tested samples) the flags change the log loss by −0.0035, −0.0002 and −0.0059, the shipped columns by −0.0057, −0.0055 and −0.0060; the values alone by −0.0024, +0.0020 and +0.0038.
   - No single column carries the gain (option c), measured in a second run (base 0.6315 there):

     | Added to betas and material | Centre sets: difference (SE) | Random folds, same samples: difference (SE) |
     |---|---|---|
     | Age's missing flag only | −0.0034 (0.0008) | −0.0013 (0.0004) |
     | Sex's missing flag only | −0.0025 (0.0007) | +0.0005 (0.0003) |
     | Location's missing flag only | −0.0010 (0.0007) | −0.0006 (0.0003) |
     | Age and sex as shipped, no location | −0.0022 (0.0009) | −0.0011 (0.0005) |
     | Sex and location as shipped, no age | −0.0040 (0.0011) | −0.0011 (0.0006) |

   - Without the betas (material plus the variant): log loss 4.177 from material alone, 4.123 with the three flags (−0.054, SE 0.007), 3.601 with the values (blanks imputed), 3.568 with the columns as shipped. The flags' largest per-source gains on held-out sets fall on Burdenko (378 samples; location blank for 101) and the International Cancer Genome Consortium (224).
   - So the blanks reach the diagnosis across sources: a model trained on other sources reads them in a source it never saw. Per diagnosis, glioblastoma IDH-wildtype (391 samples) carries the largest summed gain of the flags. Option b (blank a column for a whole source) is not measured; under held-out sources it changes a test source's blanks only where that source is mostly blank, so the cross-source pattern of the rest stays.

   **Andrej (2026-12-09, chat):** all as suggested (e).

   **Resolved (2026-12-09, Andrej):** e (drop the three columns: on the held-out source sets they helped only through their blanks, −0.0069 against the same columns with blanks imputed, their values add nothing beside the betas, +0.0011, SE 0.0011, and the blanks carry across held-out sources). dataset.py: `_clean` no longer ships `age`, `sex` and `location` (the `CLINICAL` mapping and its reader are removed), `_feature_types` lists `material` and `centre` only, and the task summary (`known`, `changes`), the Prediction point and the clinical-fields note say the columns are left out and why. Record: decision set, the reversal noted under issue 8, CC line added.

12. **Hold out sets of referring centres instead of the random split, as the centre can be read from the profile and models gain from it?**

   * **Raised (AI, 2026-12-03):** after the same finding in `sarcoma_methylation_classification` (its issue 2); measured here on the WHO 2016 target. It corrects the premise of issue 5 (b): that the centres cannot be held out with every diagnosis present.
   * **Problem:**
     - The centre is identifiable within a diagnosis from the profile: one centre against the diagnosis's other centres scores a median ROC AUC of 0.90 (0.48 with the labels permuted; 0.84 within FFPE and 0.79 within frozen samples alone).
     - The diagnosis follows the centre, which alone predicts it at 30% accuracy against 14% from the shares (log loss 2.76 against 3.71), and 10 diagnoses (128 samples) come from one centre only.
     - Models use it: with a centre's training samples removed, its test samples score a log loss of 0.75 against 0.37 when as many samples per diagnosis leave from other centres (higher in 41 of 43 centre-fold pairs).
   * **Background:** held-out centre sets that lose no diagnosis exist: the centres split into 3 (or 5) sets so that every test diagnosis has training samples, with only the 10 single-centre diagnoses never tested (they stay in training).
     The nearest same-diagnosis training sample comes from the sample's own centre for 61% (37% expected). The chip (array slide) carries the diagnosis within a centre too (chip-mates share it in 59% of pairs, 10% on other chips of the same centre); held-out chips raise the log loss from 0.36 to 0.48 on the same rows.
   * **Experiments (2026-12-03):** multinomial logistic regression (C=0.05, standardised) on 10,000 random probes plus material; same test rows compared across schemes:

     | Split | Scored samples | Log loss | Accuracy | Same rows under random folds: log loss, accuracy |
     |---|---|---|---|---|
     | Held-out centre sets, 3 | 2,654 | 0.807 | 0.770 | 0.373, 0.883 |
     | Held-out centre sets, 5 | 2,654 | 0.794 | 0.780 | 0.360, 0.887 |
     | Grouped by centre, single-centre diagnoses in training | 2,654 | 0.919 | 0.743 | 0.379, 0.883 |
     | Grouped by chip | 2,773 | 0.477 | 0.857 | 0.363, 0.887 |

     | Held-out centre sets, 3 | Test samples | Unseen diagnoses | Training samples |
     |---|---|---|---|
     | per set | 885, 884, 885 | 0 | 1,798 to 1,869 |

   * **Effect on the task:** the score falls from about 0.37 to about 0.80 log loss: the shipped random split rewards reading the centre, which a new centre's sample does not offer.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Random, forced from the centre grouping | as now (issue 5, b) | every diagnosis tested | the centre leak stays in the score (0.37 against 0.80) |
     | b | Held-out centre sets, 3 or 5 (implemented: 3) | `grouping` on a fixed centre-set column from Supplementary Table 2, the 10 single-centre diagnoses (128 samples) always in training | tests the use case (a new centre); no diagnosis lost from training | one assignment, so one split of k folds; uneven centre mixes; the single-centre diagnoses are never scored |
     | c | Grouped by centre, diagnoses with 3 or more centres | 2,413 samples, 50 diagnoses | plain group folds | drops 24 diagnoses |
     | d | Grouped by chip | `grouping` on the chip | removes the chip channel, all diagnoses kept | the centre stays shared (most chips hold one centre) |

   * **Recommendation:** b with 3 sets (885 test samples each); the mechanism is shown (the centre is in the profile and models gain 0.4 log loss from it), so a random split is no option, and the sets keep every diagnosis in training. **Decision:** b with 3 sets (Andrej, 2026-12-07).

   **Notes for the AI:** on b, add the case list's tissue source as a group key in `_clean` (not a feature), a fixed assignment of centres to sets (a dict, with how it was searched), `grouping` on it with `split_leaf` and `group_basis` rewritten, `splits_train_under_half` if a set trains under half; drop the stratification warning acceptance if it no longer applies; re-run `dataset check` and the split, task and leak probes. Decide with `sarcoma_methylation_classification` issue 2.

   **Andrej (2026-12-07, chat):** CNS 12: b, three centre sets.
   **Resolved (2026-12-07, Andrej):** b with 3 sets (held-out centre sets). `dataset.py`: the case list's `Tissue source` ships as `centre`, the group column (`Grouping`, never a feature); `CENTRE_SETS` fixes the 52 sources in three sets (the search of 2026-12-03: 100,000 random assignments, the best 30 improved by single-source moves, ranked by tested samples without a training sample of their diagnosis, 0, then by the spread of the set sizes); `_make_splits` gives one repeat of three splits with 885, 884 and 885 tested samples (55, 64 and 54 of the 74 diagnoses) and 1,869, 1,798 and 1,897 training samples, and asserts that no source is on both sides, every tested diagnosis trains and each set tests 33 or more samples. The 128 samples of the 10 single-source diagnoses sit out the split that holds out their source and train in the other two. Time basis `UnseenGroup`; the `group_basis` and the stratification acceptance (issue 3) are dropped; `splits_rows_never_tested`, `splits_class_missing` and `splits_dimensions_off_protocol` are accepted with their reasons. Split leaf `L-PLACE.sets` (fixed sets of whole places held out), as for `sarcoma_methylation_classification`. Task summary, splits comment and curation notes rewritten; `required_split` is Grouped (NON-IID).
   Check: 0 errors; the warnings that follow from the split are accepted with reasons (rows never tested, a diagnosis missing from a test set, one repeat of three splits, 17 or 18 sources per test set, Heidelberg's 28% of the rows, and the stratification column the metadata still names). Leak probe: no exact copies across the splits. Task probe on 10,000 random probes, the three shipped splits against the random 3 x 10 folds before (2026-12-03):

   | Model | Source sets: log loss | Random folds before: log loss |
   |---|---|---|
   | Class shares | 4.183 | 3.708 |
   | Logistic regression, selected | 0.695 | |
   | Logistic regression | 1.034 | 0.452 |
   | Random forest | 1.420 | 0.921 |
   | LightGBM | 1.508 | |

**Review panel:** ship after changes (mediator). The five text changes are made; the one Must left is the classes drawn by clustering (issue 1), with advocate, critic and precedent checker agreeing on a class-by-class check. Claims: none refuted. Blind review: exclude as prepared, unless cut to the top 5-10k probes or moved to a high-dimensional track; dropped, because width is no reason to drop features and the curator picked this dataset for its width (2026-11-08). Task gamer: only test-batch rebalancing, about 8% log loss, now a protocol line. The rebuttal round was skipped: the advocate's and the critic's opening briefs converged.

<details><summary>Mediator: cns_tumor_methylation_classification</summary>

**Recommendation (judgment record)**
- **Verdict:** ship after changes.
- **Dataset:** cns_tumor_methylation_classification. 91 classes. IID split, 3x10, by patient (the authors' makefolds). Metric: log_loss as the fallback. Features: all 428,799 probes plus material.
- **Deciding rule:** SEL-4 (Must; some classes were drawn by clustering these same profiles).
  - Remedy, by the ladder: fix the definition class by class. Retiring the dataset is not needed.
  - Keep the 91 classes until the class-by-class check is done.
- **Rules that hold:** P4 / LEAK-1/13/15/16-21/27-31; SPLIT-1/29/30; MET-5; TP-3/8.
- **Owner:** the curator (Lennart), decided jointly with sarcoma_methylation_classification issue 1.

**Changes to make now (no decision needed)**
1. Fix the count of classes that subdivide a WHO entity: the notes say 29, the builder says 27. Rule: PROV (claims match the evidence). Recount when the check in issue 1 is done.
2. splits_comment: replace "batch signal is weak" with the measured optimism. On a new chip or centre, log loss is about 10-15% worse: 0.83 with folds grouped by chip, against 0.73 with random folds. Rule: SPLIT-29/30, as in the tcga_pancancer, treehouse and sarcoma precedents.
3. Add the `Class-dependent Recording` marker to the record. Material is tied to class (35 classes have one material only). Rule: the leak_checks.md rule for LEAK-13/15. The same gap was found in sarcoma_methylation.
4. PROV-7 note, in this dataset and in sarcoma_methylation: the 35 shared arrays are the GSE90496 part of sarcoma's 40. The other 5 come from GSE109379, which this dataset excludes. Keep A in both; there is no leak within either dataset.
5. A note on fit (USE-1/USE-8, fit approximate):
   - The clinic signs out at a calibrated score of 0.9 and has a "no match" outcome, which about 12% of prospective cases get.
   - Samples were selected for tumour content of 70% or more.
   - Age, location and histology are absent.
   - Effect: scores overstate performance on routine cases. Both sides agree.

**Issues for the curator, ranked**
**1. SEL-4 (Must, validity): classes drawn partly by clustering these profiles.**
- **Problem:** some subclass classes may have no definition outside the clustering of these same data. For those, the score partly measures how well a model recovers the clusters.
  - A linear model reaches macro AUC 1.000.
  - The nearest neighbour has the same label in 0.909 of cases.
- **Advocate's best evidence:**
  - The 91 classes are what the clinical classifier outputs and what the neuropathologist signs out.
  - WHO 2021 defines several CNS types by methylation class.
  - 129 of 1,104 prospective diagnoses were revised by the classifier (11.7%, checked).
- **Critic's best evidence:**
  - The paper says every entity was analysed by unsupervised clustering.
  - brca, glioblastoma and ov were retired on 2026-10-12 for clustering-only subtypes.
  - Sibling sarcoma_methylation merges its clustering-only subgroups and gives the same "clinical classifier" reason.
- **Settled by:** both sides and the precedent checker back option (a). Check the 27 (or 29) subdividing classes one by one against WHO 2021 CNS5. Keep every class WHO names or that has another outside definition; merge the rest into their entity.
- **Decision needed:** confirm (a), applied the same way in both datasets.
- **Options rejected:**
  - (b) Keep all 91 here and undo sarcoma's merge. This contradicts the 2026-10-12 retirements.
  - (c) Merge all subclasses. This loses the subtypes WHO defines by methylation.
  - (d) Retire. Most classes are WHO entities with outside definitions, so the ladder rules it out.

**2. Optional (Should, value): add a scoring column for the 0.9 threshold or for class families.**
- The domain practitioner proposed it; neither side pressed it.
- **Decision needed:** add it or leave it as a note.

**Points dropped, with the reason**
- **The blind reviewer's width exclusion** (p/n about 150, load takes more than 5 minutes, cut to the top 10k CpGs). This is not a validity conflict. CLEAN-22 / EV-4 and the coad precedent say width is no reason to drop features. The curator accepted this dataset on 2026-11-08 in the large-candidates batch, picked for most rows and most features. A probe cut is the method's own choice.
- **"Near-trivial":** no. Log loss spreads from 0.11 (linear) to 0.48 (LightGBM) to 0.80 (RF).

**Task gamer's exploits, mapped to rules**
- **Rebalancing the test batch's probabilities to the train class proportions** (Sinkhorn): log loss 0.117 -> 0.108, about 8%, on 3 of 30 splits. The oracle using the true test counts reaches 0.105.
  - Rule: LEAK-9, an evaluation-level leak. A method that learns from the test block is called out and not benchmarked.
  - It also uses the class-stratified folds, which rests on the warning task_stratify_high_cardinality (editor's note: not yet accepted, issue 3).
  - A deployed model scores one sample at a time, so it does not have this.
  - Status: new, as far as I can tell (I found no `Potential leak, kept on purpose:` note covering it; editor's note: now covered by the protocol line in splits_comment, LEAK-9). It is minor, and both sides drop it.
  - Optional: a protocol line under LEAK-9. No decision is needed.
- **Nothing else found:** row order, copies (only one pair above corr 0.98, same class), number formats, identifiers, standardising over all rows (+0.0004), material (no gain).
- The gamer's own top-10k variance selection over all rows is in its own script, not in the shipped data. The dataset uses per-sample preprocessing (LEAK-30 is not triggered).

**Agreed facts**
- No exact copies across splits. Closest pair corr 0.951 in the copy check; the gamer found one pair above 0.98 on 5,000 probes (same class).
- Material alone scores 4.037 log loss against 4.19 for the prior. Rows with the rarer material score 0.64 against 0.65: no shortcut.
- One sample per patient. The IID folds equal the authors' makefolds.
- Chip-mate effect 0.97 vs 1.00. Folds grouped by chip leave 9-28 test rows of classes unseen in training, in every seed.
- Log-loss fallback is correct and computable on all 30 folds (at least 2 test and 5 train rows per class).
- 18 classes with 10 samples or fewer carry 12.0% of the loss on 5.6% of rows (TP-8, as in forensic_glass, ljubljana and sarcoma).
- Linear macro AUC is 1.000, so AUC saturates; log loss does not.
- The 35 vs 40 shared-array counts reconcile through GSE109379.

**Consistency with precedent**
- **Issue 1:** keeping all 91 classes departs, with no stated reason, from sarcoma_methylation and the 2026-10-12 retirements. Option (a) removes the departure. The fact that separates this case is per class: WHO 2021 defines some CNS types by methylation. "Clinical use" does not separate it.
- **Chip split:** consistent with tcga_pancancer, treehouse, sarcoma and sarcoma_methylation, all of which picked A. Here the batch signal is the weakest of the set. Their condition, stating the optimism in splits_comment, is change 2.
- **Material:** consistent. It is a declared feature, not a third exception of the recording-route kind. It still needs the marker (change 3).
- **TP-8, MET-5, LEAK-30/31 and the stratification warning:** consistent.


Short summary: ship after changes. There are five text fixes: the 27/29 count, the optimism number in splits_comment, the Class-dependent Recording marker, the 35/40 note, and the fit note. One Must goes to the curator: confirm option (a) for SEL-4 (check each class against WHO 2021, merge only those with no outside definition), jointly with sarcoma_methylation. Keep the 91 classes until then. The width exclusion and the rebalancing gain are dropped; the rebalancing exploit is minor, falls under LEAK-9, and a deployed model does not have it.

</details>

<details><summary>Advocate: cns_tumor_methylation_classification</summary>

Advocate opening brief: cns_tumor_methylation_classification (2026-11-09)
Position: ship as defined (91 classes, IID 3x10, log_loss fallback, all 428,799 probes + material), with three
no-decision text fixes. Issue 1 (SEL-4) is the one real question; I argue the mildest fix there, not a denial.

1. No leak, no copies, no shortcut, and the gamer could not break it (P4, LEAK-1/13/15/16-21/27-31, Must).
   Evidence: 0.0% exact copies over 30 splits, closest pair corr 0.951; material alone 4.037 vs prior 4.19 (claim
   auditor re-ran); rarer-material rows 0.64 vs 0.65; per-sample preprocessIllumina, no supervised probe selection;
   column auditor: only betas + material ship, title and chip id kept out. Task gamer: "hard to game"; the only gain is
   test-batch rebalancing (0.117 -> 0.108) that needs the batch's joint composition, unavailable to a deployed
   per-sample model. Every P4 Must holds; this is the top-ranked block and it passes.

2. The target is what the actor acts on (P3, USE-5, USE-1 fit approximate). Domain practitioner: the 91 classes are
   exactly what the clinical MNP classifier outputs and what the neuropathologist signs out at score >= 0.9; WHO 2021
   defines several CNS entities by methylation class; merging (builder's B) "would throw away resolution I use".
   129/1,104 prospective diagnoses revised by it (claim auditor checked 11.7%).

3. SEL-4 (Must) is real for part of the classes; the remedy is per class, not retirement (remedy ladder: fix the
   definition > exclude). I concede the precedent checker's point: "clinical use" alone does not separate this from
   sarcoma_methylation's merge or the 2026-10-12 retirements. But WHO-named methylation types/subtypes have an outside
   definition, which brca/glioblastoma/ov subtypes lacked. So adopt precedent option (a): merge only classes with no
   outside definition, jointly with sarcoma_methylation. Until that per-class check is done, A (keep 91) is the
   honest default since most classes are WHO entities; retirement (d) is ruled out by the ladder.

4. Width is the point of the batch, not a defect (P6 vs curator's decision). The record carries Lennart's CC of
   2026-11-08 accepting it in the large-candidates review chosen for "most rows, most features". The blind reviewer's
   p/n 150 and load time are the reason it was picked; a top-10k cut would be our supervised/unsupervised selection
   (LEAK-31 risk if label-informed) and is a benchmark-side choice a method can make itself. Independent failure of
   some methods to scale is not a conflict with any validity rule.

5. Not solved in the metric that ships (TP-3, TP-8, MET-5/8). Macro AUC saturates (linear 1.000) but log loss spreads
   0.11 (linear) to 0.48 (LightGBM) to 0.80 (RF) at K=2,000; 18 classes of <= 10 samples carry 12.0% of the loss on
   5.6% of rows. Log loss is the proper rule that scores the practitioner's calibrated 0.9 threshold; the source names
   no single metric, so the fallback is correct (claim auditor: holds; MET-2 computable on all 30 folds, min 2 test /
   5 train per class).

6. IID split is right and the alternative is unscoreable (P4 over P6, SPLIT-1/29/30, "the split follows the
   application; a small signal is no reason to retire"). One sample per patient; = authors' makefolds; chip-mate effect
   0.97 vs 1.00; StratifiedGroupKFold by chip leaves 9-28 unseen-class test rows in every seed (split auditor). Four
   batch precedents (tcga_pancancer, treehouse, sarcoma, sarcoma_methylation) picked A; this one has the weakest signal.

7. No-decision fixes (keep with a note, bottom of the ladder): (i) splits_comment states ~10-15% optimism in log loss
   for a new chip/centre (0.83 vs 0.73), as tcga/sarcoma; (ii) add `Class-dependent Recording` marker (leak_checks.md
   rule for LEAK-13/15); (iii) PROV-7 note: 35 shared = GSE90496 part of sarcoma's 40 (other 5 from GSE109379), decided
   jointly, A in both (no within-dataset leak). Optional README line: practitioner's 0.9 sign-out threshold and missing
   age/location (makes the task harder, not leakier).

</details>

<details><summary>Critic: cns_tumor_methylation_classification</summary>

Critic opening brief: cns_tumor_methylation_classification (2026-11-09)
Position: ship only changed. Point 1 is a Must and has to be settled before the dataset ships. Points 2-5 are notes or fixes to the record.

1. Validity, SEL-4 (Must): some of the 91 classes are drawn only from clustering of these same profiles, and keeping them all departs from precedent without a reason.
   Effect: for those classes the model recovers clusters from the data that made them, so the score partly measures cluster recovery and not a diagnosis (linear macro AUC 1.000; 1-NN label agreement 0.909).
   Evidence: dataset.py notes quote the paper ("All histopathological entities and variants were analysed by unsupervised clustering"). Precedent checker: brca/glioblastoma/ov were retired for clustering-only subtypes (2026-10-12). The batch sibling sarcoma_methylation merges its clustering-only subgroups and gives the same "clinical classifier" reason, so that reason does not separate the two cases. The counts also disagree: the notes say "29 of the 82 tumour classes subdivide a WHO entity", the builder says 27.
   Remedy, the mildest that works: precedent option (a). Check the subdividing classes one by one against WHO 2021 CNS5. Keep every class that WHO names or that has another definition outside the clustering. Merge the rest into their entity, decided together with sarcoma_methylation issue 1. Fix the 27/29 count. I do not ask for retirement: most classes are WHO entities with outside definitions.
2. Value, USE-8/USE-1 (fit approximate): the clinical decision has a "no match" outcome at a calibrated score of 0.9, and about 12% of prospective cases fall there. Tumour purity is 70% or more, and age and location are absent. The README states only the 0.9 threshold, inside the metric reason. Effect: scores overstate how the model does on routine cases. Remedy: add a note in the task summary or notes (domain practitioner).
3. Split, SPLIT-29/30: the splits_comment says only "batch signal is weak". The precedents (tcga_pancancer, treehouse, sarcoma) state the measured optimism in splits_comment. Here the chip-grouped log loss is 0.83 against 0.73 random, about 10-15%. Remedy: put that number in splits_comment (split auditor, precedent checker).
4. LEAK-13/15 marker: material is tied to class (35 classes have one material). leak_checks.md asks for the `Class-dependent Recording` marker on the record whenever LEAK-13/15 applied. The record lacks it. Remedy: add it (a fix, not a decision).
5. PROV-7: the note gives 35 shared arrays, while the sarcoma dataset gives 40 (these 35 plus 5 from GSE109379, which is excluded here). Remedy: say so in both notes so the counts reconcile.

Dropped, not backed by the rules:
- The blind reviewer's width/p-n exclusion: CLEAN-22/EV-4 and the coad precedent say width is no reason to drop features.
- "Near-trivial": log loss spreads from 0.11 to 0.80 across models.
- The gamer's Sinkhorn rebalancing gain (-8%): it needs the batch of test rows together, which a deployed model does not have. Minor.

</details>

<details><summary>Claim audit: cns_tumor_methylation_classification</summary>

Claim auditor report: cns_tumor_methylation_classification (2026-11-09)
Verdict: no claim refuted by my tests. Ship per builder issue 1 decision.
Script: the run folder (on the builder's cached ProbeInput top-2000: shipped target + 30 splits; no build).

claim | source | test | result | evidence | rule
7 split / warning acceptance (2+ per class per test fold, 5+ per train side) | dataset.py split, builder warning text | class counts per fold over all 30 splits | holds | every test fold 91 classes, min 2 or 3; every train side 91 classes, min 5; each repeat's test folds partition 2,801 rows | SPLIT-1, TP-8
Metric log_loss fallback | dataset.py metric, README Metric | MET-5 table: paper reports error, mAUC, Brier side by side, none named; MET-8 prefers a proper rule | holds | MetricSpec origin=fallback, proba, reason quotes Methods; consistent with metrics.md line 298 | MET-5, MET-8
Metric computable | MET-2 | dummy class-share predictions per fold, log loss with all 91 labels | holds | 4.184-4.192 on all 30 folds (builder 4.19); every class in every fold | MET-2
25 material alone 4.04 vs 4.19 | curation notes | material x class table (+0.5 smoothing), 30 splits | holds | 4.037 | LEAK-13/15
17 closest pair 0.951 | curation notes | builder cache nn_corr.npy | holds (re-read, not recomputed independently) | max 0.9514 | LEAK-16
1,5 91 classes | task summary | unique targets | holds | 91 | -
2 12% of 1,104 | task summary | arithmetic | holds | 129/1104 = 11.7% ~ 12% | EV
39 metric reference text | dataset.py | not re-opened PMC6093218 | untested (time) | builder quotes Methods verbatim | MET-1
26,27,32-34 material/chip probe numbers | notes | not rerun | untested (cost: RF on 10k probes) | builder JSON exists | SPLIT-29/30
Implied: features known at prediction point | - | field list: betas + material only | holds | lab knows material at profiling | LEAK-1
Implied: target real-world | - | judgment, classes partly from clustering the same profiles | open (builder issue 1, SEL-4 Must) | not testable on data | SEL-4

Ranked open items (none refuted):
1. SEL-4 issue 1 (label partly from clustering same profiles): judgment, not data-refutable; mildest remedy is A (keep) with the glioblastoma consistency note in REVIEW.md.
2. SPLIT-29/30 chip batches: builder numbers not reproduced by me; mildest remedy: keep IID, state it in splits_comment (already done).
3. Metric reference quote not re-read by me (MET-1): low risk.

</details>

<details><summary>Column audit: cns_tumor_methylation_classification</summary>

Column auditor: cns_tumor_methylation_classification (2026-11-09)

Verdict: ship. No leak column and no cleaning problem found. One question for the curator (material) and one note.

Prediction point (first bullet): the sample has been profiled on the 450k array; class assigned from betas + material.

Column table (2,801 rows x 428,801 columns: 428,799 betas, material, target)
column | meaning | known at prediction? | dtype and cleaning | verdict | rule
cg* (428,799) | beta value: methylated share at one CpG site, per-sample minfi preprocessIllumina (GEO) | yes: the measurement itself | float64, lossless from file; on the 10,000 top-variance probes min 7.3e-6, max 0.9995, no 0/1, no NaN (none in full frame per builder); no constant/duplicate column; probe set = paper's 428,799 exactly; dtype probe 0 flags at full width | fine | LEAK-27..31 (no cross-sample step, no supervised selection), CLEAN-12/14
material | FFPE (1,878) or Frozen (923), series characteristic | yes: lab knows it at profiling | category, 2 levels, no unknown code | fine; question (below) | LEAK-13/15
methylation_class (target) | DKFZ methylation class, abbreviation decoded to class description name | outcome | category, 91 levels; decoded names are unique (92 description rows, 0 duplicate names), so no two classes merge | fine | CLEAN-25, SEL-4 (curator issue 1)
Not shipped: GSM accession (identifier, correctly dropped), Sentrix/chip id (batch; dropped), detection p-values (quality measure; dropped), title (encodes the class, "<class>, sample n": correctly not shipped).

Problems, ranked
1. (P4, question) material tied to class: 35 classes single-material (591 samples). The builder measured no shortcut (alone 4.04 vs 4.19 log loss; RF 0.728 vs 0.731; rarer-material samples 0.64 vs 0.65; betas predict material AUC 0.976). Mildest remedy: keep as is (option A); I agree. It is a recording-by-class property of the reference cohort, not a post-outcome field.
2. (P5, note) detection p-values left out: correct; they are a recording-quality field, and missing-by-quality patterns could encode material/centre. No action.
3. (note) The title column, which literally contains the class, and the chip id (same-class chip-mates, 34% vs 2% chance) are both kept out of the frame. Keep them out; a future edit adding "sample metadata" must not re-add them.
Nothing else: no identifier, no timestamp, no outcome-caused missingness, no proxy codes, no ordinal scale.

</details>

<details><summary>Split audit: cns_tumor_methylation_classification</summary>

Split auditor: cns_tumor_methylation_classification
Verdict: RIGHT WITH NOTES (IID, 3 folds x 10 repeats, stratified by class).

Regime. Use case: type the tumour of a new patient from one 450k profile. Entity = patient; the source states one
sample per patient (n=2801 patients; 2,801 biologically independent samples), so random rows = new patients. No time
column (GEO gives none besides class, material, Sentrix id); no temporal regime is implied by the data available.
Hidden groups: builder probe hidden_top2000 found 0 candidates, 0.0% near copies; closest pair corr 0.951. Exact
copies across 30 splits 0.0%. Nothing to group on among the columns.

Finding 1 (P4, SPLIT-29/30, note not defect): array chips. 691 chips of 1-12 samples, 59% of samples have a
same-class chip-mate. In deployment a new sample is always on a new chip, so the faithful split would group by chip.
Builder's chip-grouped RF (10k probes, 6 splits): log loss 0.826 +- 0.045 vs random 0.728 +- 0.007 on seen classes,
accuracy 0.925 vs 0.950; but 9-29 test rows of unseen classes in 4 of 6 splits. I re-checked the mildest alternative,
StratifiedGroupKFold(3) by chip, 5 seeds: unseen-class test rows still 9-28 in at least one fold of every seed, and
classes with 0 train samples in most seeds -> a chip-grouped split is not scoreable for a 91-class log loss.
Chip-mate-in-train effect is small (0.97 vs 1.00 log loss). Part of the 0.10-nat gap is class concentration
(whole-class chips leave training thin), not batch leakage. Remedy: keep IID (= authors' makefolds.R); the
splits_comment already says chips fall on both sides. Optional: state in the comment that scores may be ~10-15%
optimistic in log loss for a sample from a new batch/centre (chip-grouped estimate 0.83 vs 0.73).

Finding 2 (P4, note): centre and year are not in the data, so the test stands for the same centres and years
(declared honestly in task_summary.split). No remedy possible.

Finding 3 (P6/P4, fine): smallest classes (8 samples) give 2-3 test rows per fold and >=5 train; stratification
needed and present.

Builder issue 2 (chip grouping): agree with recommendation A. Issue 4 (35 arrays shared with
sarcoma_methylation_classification): cross-dataset, no effect on this split.

</details>

<details><summary>Domain practitioner: cns_tumor_methylation_classification</summary>

Domain practitioner report: cns_tumor_methylation_classification (2026-11-09)
Actor: a neuropathologist (or the molecular lab of a neuropathology department) who, after surgery or biopsy, runs the
tumour's DNA on a methylation array and uploads it to the DKFZ/MNP classifier (molecularneuropathology.org) to get a
class and a calibrated score, which is then integrated with histology into the WHO 2021 integrated diagnosis.

VERDICT
Fit: approximate (agree with the definition, USE-8). The inputs and the 91 classes are exactly what the clinical v11b4
classifier saw and outputs, so a model here does the classifier's job; but the cohort is curated (high tumour content,
confirmed class), so routine cases (low purity, no-match tumours) are easier here than in the clinic.
Metric scores the decision: partly-yes. Log loss (fallback, MET-8) is the right choice; I would keep it.

1. INPUTS AT THE PREDICTION POINT (USE-3, USE-6)
- Beta values at 428,799 CpGs: yes, I have them the moment the array is read (I would have the IDATs and normalise
  myself; GEO's per-sample preprocessIllumina betas are a faithful stand-in, no cross-sample step to undo). OK.
- Material (FFPE/frozen): yes, the lab always knows it. The authors adjust for it; shipping it as a feature is
  legitimate (USE-6). Agree with builder issue 3 option A.
- What I always have that is missing: patient age, tumour location (posterior fossa / supratentorial / spinal), and
  the histological impression. In practice these strongly disambiguate (e.g. ependymoma subgroups by site, medullo-
  blastoma vs. adult tumours by age). GEO does not ship them, so the gap is unavoidable; it makes the task slightly
  harder than mine, not easier. Also the copy-number profile, but that is derived from the same array (implicit).
- Nothing in the features is unavailable to me at decision time. No leak.

2. TARGET (USE-5)
- The methylation class is what the classifier reports and what I act on (class + family; the family carries most
  treatment consequences, the class refines prognosis/trial eligibility). Not a proxy. It is the classifier's
  training labels, not an independent ground truth, and some classes were defined by clustering these same profiles
  (builder issue 1). For my use that is fine: I want to reproduce the reference classes, which since WHO 2021 define
  several entities. Agree with option A; option B (merging into WHO entities) would throw away resolution I use.
- What I want out: a calibrated probability per class (the MNP tool reports calibrated scores and I sign out a class
  only at score >= 0.9, otherwise "no match"/refer). So probabilities, not a hard class.

3. ROW AND TEST DATA (USE-1, USE-10)
- One row = one patient's tumour sample = one diagnostic decision. Matches.
- Test data: random stratified folds of the reference cohort = new patients from the same centres and era. What I
  actually face differs in three ways, ranked by impact:
  a) Routine cases include low tumour purity and tumours of no reference class (in the prospective 1,104 cohort, ~12%
     no-match / not classifiable). The benchmark has no "none of these" outcome. Biggest gap; it is not fixable from
     this data (the validation set's labels are classifier calls, correctly left out).
  b) New centres and the EPIC array (most labs now run EPIC/EPICv2): a model trained here meets a platform and batch
     shift. The probe set already restricts to EPIC-shared CpGs, which is good.
  c) Array chip batch: weak (0.97 vs 1.00 nats); random split acceptable (builder issue 2 option A). A new patient
     arrives on a new chip, so a chip-grouped split would be closer in principle, but it removes whole classes from
     training; I accept A.
- Shared arrays with the sarcoma dataset (issue 4): irrelevant to my decision; A is fine.

4. WOULD I USE IT / TRUST
- I would use a model whose cross-validated log loss beats the reference (paper: error 4.3%, AUC 0.99) only after
  calibration on my lab's FFPE/EPIC cases and a check on low-purity samples. Trust rises with: good calibration on the
  rare classes (18 classes <= 10 samples carry 12% of loss), low confident-wrong rate within family. Distrust: high
  scores on low-purity samples, confidence on samples of no class. Small classes are real clinical entities; keeping
  them is right.

5. METRIC (MET-1, MET-6 to MET-9)
- Source names no single criterion (error, multiclass AUC, Brier; code adds log loss), so fallback is correct (MET-5).
- My decision acts on a calibrated probability against a 0.9 threshold; a strictly proper rule over the full
  probability vector scores exactly that (MET-8). Log loss is right and separates models where macro AUC (1.000 for
  logistic regression) is saturated, so AUC would not let me choose (MET-9 spirit). Accuracy/error (MET-6) would hide
  calibration, which is what my 0.9 rule needs.
- Why only "partly": the real cost structure is asymmetric and family-aware (a wrong family is far worse than a wrong
  subclass in the same family; abstaining below 0.9 has a cost too). No source fixes a cost matrix (MET-7 not
  applicable), so log loss is the best declarable choice. Would I pick it over the multiclass Brier score? Log loss
  punishes confident errors on rare classes hard, which matches my fear of a confident wrong call; I would keep log
  loss, with Brier as the second option.

EXPERT CHANGES (none blocking)
- Mention in the README that the clinical decision thresholds the calibrated score at 0.9 and has a "no match" outcome
  that this benchmark lacks; and that age/location, always known clinically, are absent.
- Optional: ship the 8 class families (Fig. 2b) as a scoring column for a family-level report (not as the target).

SOURCES
Capper et al. 2018 Nature 555:469 (Methods: reference cohort, calibrated score 0.9, 1,104 prospective cases, 12%
changed diagnosis); Louis et al. 2021 WHO CNS5 (methylation-defined types); mnp_training repo (makefolds, batchadjust,
CVresults); GSE90496 description; dataset.py, README.md, builder_report.md; use_case.md (USE-1,3,5,6,8,10),
metrics.md (MET-5 to MET-9).

</details>

<details><summary>Blind review: cns_tumor_methylation_classification</summary>

Blind review: cns_tumor_methylation_classification (Capper et al. 2018, Nature, GSE90496)

TASK: Predict the DNA-methylation class (91 classes) of a CNS tumour from Illumina 450K beta values
(428,799 CpG columns) plus tissue material (FFPE/Frozen). 2,801 rows. Real clinical use: the
Heidelberg/DKFZ MNP classifier is used by neuropathologists at diagnosis to assign tumour type.
All features are measured on the resected tissue at diagnosis, so no temporal leakage.

VERDICT: Exclude from a general tabular benchmark as prepared (include only with changes, e.g. a
reduced feature set, in a dedicated high-dimensional track).

CONCERNS (most to least serious):
1. Shape is not tabular-benchmark scale: 2,801 x 428,801 (p/n ~ 150). Just reading the parquet took
   >5 min here; most tabular methods (TabPFN-style, GBDT with 30 splits, AutoML) will be infeasible or
   dominated by feature-selection choices. Change: preselect e.g. top 5-10k most variable CpGs (as
   Capper did, 10k probes) or move to an omics track.
2. Near-trivial ceiling: a plain logistic regression on 2,000 high-variance probes from a 1/40 column
   subsample gives 96.5% 3-fold accuracy. Capper report ~98% CV for their RF. Little room to separate
   strong methods; headroom lives mainly in rare classes.
3. Target circularity: classes were defined by unsupervised clustering of these same methylation
   profiles (paper: reference classes "defined by ... unsupervised clustering"), so the task partly
   recovers clusters from the data that created them; labels are not independent histology.
4. Rare classes: 91 classes, smallest have 8 rows (e.g. plasmacytoma, melanotic schwannoma), so a
   3-fold split leaves ~2-3 test rows per class; per-class metrics are noisy. Stratification is required.
5. Batch confound: material is FFPE 1,878 / Frozen 923 and strongly class-dependent (anaplastic
   pilocytic astrocytoma 21/0, PXA 43/1). Material alone gives only 6% accuracy, so not a leak, but
   models may learn preservation artefacts. Keep it, but note it.
6. Possible near-duplicates/same-patient samples: max inter-sample correlation on subsampled probes
   ~0.96, no exact duplicates found in subsample; GEO does not expose patient IDs, so same-patient
   multi-sample leakage across random folds could not be ruled out.
7. Preparation: types OK (float betas in [0,1], no NaN in subsample - suggests source NaNs were
   imputed or absent; unchecked which). Target and material are categorical. Control-tissue classes
   (e.g. cerebellar hemisphere) are included as classes; acceptable, matches source.

NOT CHECKED: full-feature models, exact duplicates across all 428k columns, patient overlap, how
missing betas/detection p-values were handled, normalization used (raw vs. preprocessed GEO matrix).

</details>

<details><summary>Task gamer: cns_tumor_methylation_classification</summary>

VERDICT: hard to game. The one gain is small: the stratified 3-fold splits let you rebalance the test batch, which lowers log loss by about 8%. No leakage, copies, identifiers or format artefacts.

Setup: top 10,000 probes by variance over all rows were cached (work/prep.py). That is a mild transductive selection; refitting the selection per split was not checked.
Honest baseline (work/base.py): L2 logistic regression (C=0.05) on the top 5,000 probes plus material, standardised on train.
Measured on r0 f0-f2 only (3 of 30 splits; time).
- log loss 0.1170 (0.1205 / 0.1076 / 0.1230).
- Random-column noise: 0.1176 (+0.0006).
- Without material: 0.1174.
- Prior only: 4.19.

| # | Exploit | Script | Honest | Exploited | Gain per split | Deployed has it? | Fix |
| 1 | Rebalance test-batch probabilities (Sinkhorn, 3 iterations) so that the class totals match the train class proportions. The shipped splits are stratified: the test/train count ratio is 0.33-0.67 for every class. | work/transd.py | 0.1170 | 0.1080 | -0.0068 / -0.0100 / -0.0104 | No. It uses the joint composition of the test batch and the stratification; a deployed model scores samples one at a time. | Score per row (already true); accept as minor, or use non-stratified folds. |
| (1b) | The same rebalancing to the true test class counts (an oracle, needs the labels) | work/transd.py | 0.1170 | 0.1053 | -0.010 / -0.012 / -0.014 | No | n/a: upper bound only. |

Attacks that found nothing:
- Row order: class vs position, Kruskal p=0.43. Next-row label agreement 0.025 vs 0.020 expected. The neighbour-row label rule scores 4.57, worse than the prior's 4.19 (work/order.py).
- Copies across the split: no exact duplicates on the top 2,000 probes. Maximum row correlation on the top 5,000 probes is 0.983. Only one pair is above 0.98 (rows 948/1522, same class). Nearest-neighbour label agreement is 96%, but that is legitimate methylation signal.
- Formats: no NaNs, no exact 0 or 1 values, full float precision (15-19 significant decimals) in every row and in both materials. No format feature exists.
- Identifiers: there are none (only probe columns, material and the target).
- Future rows: none apply (IID task, no time column).
- Transforms over all rows: standardising on all rows instead of train gives 0.1174 vs 0.1170, no gain.
- Material (FFPE/Frozen) is an allowed input; dropping it changes nothing.
- Web: no leak or magic-feature threads for GSE90496 / Capper 2018. Looking the GSM samples up in GEO would recover the labels; that is not a task flaw.

Not checked: LightGBM baseline (91 classes x 429k columns is too costly; LR used instead); the other 27 splits; a per-split probe selection; whether hidden replicate or same-patient samples exist beyond correlation 0.98 (GEO does not provide patient IDs here).

</details>

<details><summary>Precedent check: cns_tumor_methylation_classification</summary>

Precedent check: cns_tumor_methylation_classification (2026-11-09)

Verdict: issues 2, 3, 4 and the other calls follow precedent. Issue 1 (keep 91 classes, SEL-4 Must) DEPARTS WITHOUT A
REASON from its batch sibling sarcoma_methylation_classification (merges its 4 clustering-only chondrosarcoma subgroups)
and from the 2026-10-12 retirements (brca_breast_cancer, glioblastoma, ov_ovarian_cancer: clustering-only subtypes).
The register flags nothing for this dataset beyond the size-check line (2026-11-08, AI).

Issue 1, classes drawn by clustering these profiles (SEL-4, USE-5)
  Precedents: brca/glioblastoma/ov retired (Lennart, 2026-10-12, selection.md Cases); sarcoma (TCGA) MFS/UPS merged to
  the source class (Lennart, 2026-10-22); batch sibling sarcoma_methylation issue 1 (merge clustering-only subgroups).
  The builder's separating fact, "clinical use of the classifier", holds equally for sarcoma_methylation (same lab,
  same classifier family), so it does not separate the two. WHO 2021 defining some CNS types by methylation is a real
  separating fact, but only per class: it covers the WHO-named methylation types/subtypes, not every one of the 27
  "WHO subclass" classes. Option B (merge all 27) over-merges WHO-defined types; A keeps clustering-only ones.
  Reflection prompt:
    Which of the 91 classes have a definition outside the clustering of these profiles, and should the rest be merged
    into their entity, as in sarcoma_methylation_classification?
    **Problem:**
    - Sarcoma_methylation merges its clustering-only subgroups; this dataset keeps 27 subclass classes, and both cite the
      same clinical-use reason, so nothing written separates the cases.
    - SEL-4 (Must) retired clustering-only subtypes (brca/glioblastoma/ov, 2026-10-12); a class with no outside
      definition is the same kind of label here.
    | Option | Pro | Con |
    | (a) merge only classes with no definition outside the clustering, in both datasets; a class WHO 2021 names (type or subtype defined by methylation) counts as defined | one test for both; SEL-4 applied class by class like sarcoma | per-class check of the 27 against WHO 2021 CNS5; some relabelling |
    | (b) keep all 91 here and undo sarcoma's merge (keep both as published) | the classifier's own output, clinical label | contradicts 2026-10-12 retirements; separation by construction (linear AUC 1.000) |
    | (c) merge all 27 subclasses into WHO entities (builder's B) | strict, simple | merges methylation-defined WHO 2021 subtypes, losing real diagnostic classes |
    | (d) retire | strictest SEL-4 reading | most classes are WHO entities with outside definitions |
    Recommendation: (a), decided together with sarcoma_methylation issue 1.
    [^1]: SEL-4, USE-5, USE-1
  Note: the domain practitioner (line 26) also reads the labels as partly clustering-defined.

Issue 2, chip batches, IID by patient (SPLIT-29/30): CONSISTENT. Precedents: sarcoma (TCGA, Lennart 2026-10-22/26, IID by
  patient over tissue site, optimism stated). Batch: tcga_pancancer issue 2 (site; holding out costs 35-70% log loss,
  IID kept, cost in splits_comment), treehouse issue 1 (study; donor split, optimism stated), sarcoma_methylation
  issue 3. All four batch cases pick A. This case has the weakest batch signal of the set (chip-mate 0.97 vs 1.00) and
  the same unscoreability (unseen classes in 4 of 6 grouped splits) as treehouse, so A is a stronger fit than tcga's.
  Condition from precedent: state the chip optimism in splits_comment as tcga/sarcoma do; check it is written.

Issue 3, material (LEAK-13/15): CONSISTENT (a feature, not a recording route; no shortcut, 0.64 vs 0.65). Marker: the
  leak_checks.md rule puts `Class-dependent Recording` on every dataset where LEAK-13/15 applied, kept or retired;
  the same gap was found in sarcoma_methylation. A fix, not a decision: add the marker if the record lacks it.
  Not a third exception of the route kind (tcga BCGSC, sarcoma_methylation array type): material is a declared feature.

Issue 4, shared arrays (PROV-7): CONSISTENT, and the counts reconcile: 35 = GSM in GSE90496 shared with sarcoma; sarcoma's
  40 = these 35 + 5 from GSE109379, which this dataset excludes (validation set). Both notes should say so. Decide jointly
  (A in both; no within-dataset leak; B would drop chordoma 9->2, melanoma 12->4).

TP-8 few_minority (12.0% of loss on 5.6% of rows): CONSISTENT with forensic_glass/ljubljana/sarcoma (2026-10-12).
MET-5 fallback log_loss, LEAK-30/31 (per-sample betas, all probes, no supervised selection): CONSISTENT.
Warning acceptance task_stratify_high_cardinality: consistent with class-stratified folds elsewhere.
No drift; no third exception of one kind yet.

</details>
