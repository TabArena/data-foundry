---
unique_name: sarcoma_methylation_classification
name: 'Sarcoma classification by DNA methylation profiling: reference set (1,077) and validation set (428), GEO GSE140686'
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
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: No Time Dimension'
- Experimental Results
original_source: Other
year: '2020'
collection_period: Jul 2013 - Jan 2019
domain: medical & healthcare
required_split:
- Random (IID)
problem_type: Multiclass Classification
source_links:
- https://doi.org/10.1038/s41467-020-20603-4
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE140686
- https://www.molecularsarcomapathology.org
v2_path: datasets/_dev/tabarena-v0pt2/sarcoma_methylation_classification/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: the DKFZ sarcoma reference set behind the online sarcoma methylation classifier, 1,077 tumours from as many patients in 62 tumour and 3 control classes. It is very wide, and its classes were designated by clustering the same profiles, though 48 of the 62 tumour classes match one WHO entity.
- Source: Koelsche et al., "Sarcoma classification by DNA methylation profiling", Nature Communications 12:498 (2021) (https://doi.org/10.1038/s41467-020-20603-4, read on Europe PMC, PMC7819999). Data: GEO GSE140686 (submitted 2019-11-19, public 2020-03-01), "DNA methylation classification reference set (1077) and validation set (428) of 1505 sarcoma samples" on 450k (GPL13534) and EPIC (GPL21145) arrays; a processed matrix and a signal-intensity matrix per platform, plus the IDATs (`GSE140686_RAW.tar`). The GEO sample characteristics carry no class ("tissue: sarcoma", "material preparation: FFPE"); "Supplementary Data 1 indicates the IDAT file names for each case", with age, sex and location. After the paper's probe filters, 428,230 probes remain.
- Use case: a pathologist confirms or revises the type of a soft-tissue or bone tumour from its methylation profile at diagnosis. The authors run "a free upload service" at molecularsarcomapathology.org; in the validation cohort, of 59 cases where histology and a confident prediction disagreed, "The initial diagnosis was revised in favour of the predicted methylation class in 29/59 cases". Fit direct for the reference classes. Regime IID by patient ("All samples of the reference and validation set are from individual/different patients"); the contributing centres were not checked.
- Siblings and duplicates: `sarcoma` (`Yes`, TCGA, 201 patients, 4 classes) is the same task from another source, so its own record and no duplicate (PROV-4). `cns_tumor_methylation_classification` (`TBD -> Yes`, the same lab's CNS reference set) and `srbct_prediction` (the small-round-cell differential, by expression) are related tasks. No other record of GSE140686. External collections: not checked (web search budget used up).
- Better data: found as better data for `sarcoma` (the data-scouting run of 2026-10-30/31); no further search.
- Papers and pages: the Nature Communications paper; molecularsarcomapathology.org.
- Metric: the paper reports for cross-validation "an estimated error rate of 1.95% for raw scores and 0.65% for calibrated scores and a multi-class area under receiver operating characteristic curve of 0.99 and a Brier score of 0.05" (Results, "Development of the sarcoma classifier"): three metrics side by side, none named as the criterion, so the fallback `log_loss` (MET-5, MET-8; as for `cns_tumor_methylation_classification`). The calibrated-score cut-off of 0.9 decides whether a case gets a class at all, not which one, so MET-7 does not apply. Inputs none.
- Risks for /add-dataset: the classes come from "Unsupervised clustering, respecting the minimal number of seven cases per group": 48 "corresponded to distinct WHO entities (category 1)", 9 are subsets of a WHO entity (category 2), 3 combine entities (category 3) and 2 are novel entities (category 4). SEL-4 asks to re-target the category 2 and 4 classes to the WHO entity or drop them; the curator decides. The paper corrected material and array type with `removeBatchEffect` over all samples: if the GEO processed matrix carries this, rebuild from the IDATs per sample or note it (LEAK-30). A probe selection must not see the test rows (LEAK-31). Classes of 7 cases leave 1-2 per test fold (TP-5, TP-8). The 3 control classes are not tumours (USE-8). The labels join by IDAT name; where the validation set's labels are published was not found.
- Priority: gap + (multiclass thin, 24 accepted), use case + (the source runs the classifier for diagnosis), source + (Nature Communications, GEO), shape 0 (1,077 samples, one kind of feature, classes of 7), risk - (clustering-designated classes, batch correction, probe selection).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through better data for `sarcoma`.
- as published: 1,505 sarcoma samples, one per patient: reference set 1,077 cases in 62 tumour + 3 control methylation classes, validation set 428; Illumina 450k (GPL13534) and EPIC (GPL21145) arrays, IDATs plus ...; target: methylation class / sarcoma type of the tumour (the same quantity as sarcoma's reviewed histological type, across 62 soft-tissue and bone types instead of 4); access: open (GEO; labels in the paper's Supplementary Data 1).
- Why: same task as sarcoma (type a sarcoma from its omic profile; the record's own use case cites Koelsche et al. 2021 as the real use) with the same kind of features (per-sample methylation beta values) known at diagnosis; also covers the small-blue-round-cell differential (Ewing, rhabdomyosarcoma, CIC/BCOR, an SBRCT ...
- Adds: 5x the patients (1,077 against 201), all sarcoma types instead of 5 TCGA types, per-sample IDATs so no all-patient preprocessing (the sarcoma record's kept leak); risks: very wide (450k/850k probes, two array types), category-4 classes were defined from methylation clusters (label partly derived from the features), ...

**Assessment (AI, 2026-11-08):** size check for the large-datasets review: 1,077 reference tumours (one per patient) x 428,230 probes (the 450K and EPIC intersection after the paper's filters), 65 classes; the call stands at priority 3. Array type and centre are tied to many classes, and 40 arrays are shared with the CNS set.
- As published: GEO GSE140686 (public 2020-03-01; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE140686) holds 1,505 samples: 485 on 450K (GPL13534, all reference cases) and 1,020 on EPIC (GPL21145: 592 reference, 428 validation), counted from the titles of the two series matrices. The processed matrices are `GSE140686_GPL13534_matrix_processed.txt.gz` (1.6 GB) and `GSE140686_GPL21145_matrix_processed.txt.gz` (3.3 GB), each a probe x (beta, detection p) table per sample (header previewed), processed with minfi `preprocessIllumina` per sample (GEO's processing field). The signal-intensity matrices are 3.3 GB and 6.9 GB; the IDATs are 3,010 files (1,505 x 2) in `GSE140686_RAW.tar` (18 GB). GEO gives only `tissue` and `material preparation`. The labels are in Supplementary Data 1 (https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-20603-4/MediaObjects/41467_2020_20603_MOESM4_ESM.xlsx), 1,077 rows with `ID`, `Batch` (173 dates from 2013-07-04 to 2019-01-10), `Manifestation` (Primary 876, Recurrence 78, Metastasis 67, blank 56), `Site`, `Diagnosis` (76 histological diagnoses), `Methylation Class Name` (65), `DNA` (FFPE 983, KRYO 84, EDTA blood 10), `Supplier` (31 centres), `Tumour cell content [absolute]`, `IDAT` and `Colour`. There is no age or sex per case; the screening block said there was, but they are only summarised per class in Supplementary Data 2. The join is SD1's `ID` (REFERENCE_SAMPLE n) to GEO's `Sample_description`, or `IDAT` to the Sentrix ID in the file names. The validation labels are in Supplementary Data 3 (MOESM6): 428 rows with `Institutional diagnosis` (55 values), the v12.2 classifier's call and score, and its result (concordant 263, unclassifiable 106, discrepant - reclassification 29, discrepant 26, discrepant - misleading 4). The paper's QC: "Illumina EPIC and 450k samples were merged ... by selecting the intersection of probes present on both arrays (combineArrays function, minfi)", then the X/Y (11,551), SNP (7,998) and non-unique (3,965) filters, "In total, 428,230 probes were kept" (Methods).
- The task's table: 1,077 rows x 428,230 probes (stated), one per patient ("All samples of the reference and validation set are from individual/different patients"), with `Site`, `Manifestation` and `DNA` as possible inputs. Classes: 65 (62 tumour classes; 3 control classes with 28 cases: reactive tissue 10, blood 10, muscle 8). There are 10 classes of 7 cases, 8 of 8 and 6 of 9; the largest is chordoma with 59 (counted in SD1). Supplementary Data 2 lists the categories as 48 in category 1, 8 in category 2, 3 in category 3 and 3 in category 4; the paper's text, which the screening block used, says 9, 3 and 2. Without the controls: 1,049 rows and 62 classes.
- Access: open on GEO, no login, no licence stated. 4.9 GB of processed matrices (both platforms) or 18 GB of IDATs; the labels are a 100 KB supplementary xlsx.
- Changes the call: (1) Array type and centre are tied to class: 32 of 65 classes are on one array type only (326 cases), and 38 have 90% or more on one; 19 of 65 have 90% or more of their cases from one supplier. The paper removed the array and material effects with `removeBatchEffect`. In a merged table the array type is a shortcut, both as a batch shift and as the pattern of missing probes. For /add-dataset: either the paper's intersection with a note, or EPIC only (592 reference cases, fewer classes). (2) The source has a second label: SD1's `Diagnosis`, 76 histological diagnoses (14 with fewer than 7 cases), not defined by clustering. So the SEL-4 re-target the screening asked for has a source column. (3) 40 of the 1,505 arrays are also in the CNS series (35 in GSE90496's reference set, 5 in GSE109379), with the same Sentrix IDs and matching classes (schwannoma, melanoma, solitary fibrous tumour, chordoma, Ewing sarcoma). See `cns_tumor_methylation_classification`: the tasks are distinct (PROV-7), but if both ship, drop the shared tumours from one. No supplier is TCGA, so there is no overlap with `sarcoma` (TCGA SARC). (4) `Tumour cell content [absolute]` is estimated from the methylation profile itself, so it is not an input. (5) The screening's LEAK-30 worry does not hold for the GEO matrices, which are processed per sample; the batch correction was part of the paper's analysis. The priority stays 3.
- Not checked: the processed matrices' probe row counts (1.6 and 3.3 GB, only their headers were read) and the size of the intersection before the filters; whether a `Batch` date is one array run.

CC (2026-11-08, Lennart): accepted for adding (`Yes`) in the screening review of the large candidates (most rows, most features).

**Assessment (AI, 2026-11-08):** distinct from cns_tumor_methylation_classification although 40 arrays are in both: a sarcoma classifier (65 classes) against a CNS tumour classifier (91 classes) (PROV-7).

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (made: `site` cleaned losslessly and `site_tissue` added, the Ewing's apostrophe, the `Class-dependent Recording` marker for the array type, task_summary and splits_comment naming the referring centre as the larger hidden group (+0.57 log loss against +0.019 for chip mates; a centre split leaves about 74 unseen-class test rows per fold), the Controls and clinical-columns notes reworded on the measured null, the date, abstention, small-class and shared-array note fixes); disputed: SEL-4 (clustering-only classes, one test with cns_tumor_methylation_classification), SPLIT-29/30/31 (referring centre), LEAK-39/LEAK-15 (array route kept, with tcga_pancancer_tumor_type's BCGSC), TP-1/TP-3 (near the ceiling); for the curator: issues 1-4. Priority 4: gap + (multiclass thin), use case + (classifier in routine sarcoma pathology, 29 of 59 discrepant cases revised), source + (Nature Communications paper, GEO), shape + (1,077 patients, 405,844 features), risk - (clustering-drawn labels, centre and array tied to the class, near the ceiling).

**Assessment (AI, 2026-12-01):** port onto main's collection facts: `Experimental Results` with `Samples: No Time Dimension`, as patient data whose target is a tumour's class measured on banked specimens (SPLIT-34, rule 5; the precedents `sarcoma` and `lung_adenocarcinoma_metastasis`). One tumour per patient and the class exists with the profile, so no `Time:`, `Target:` or `Entities:` fact. `collection_period` Jul 2013 - Jan 2019: Supplementary Data 1's `Batch` (the array date) runs from 2013-07-04 to 2019-01-10, with 64 of 1,077 cases undated. Split leaf L-EXP.random with the `Timeless` time basis; the shipped random split is unchanged. Whether the use case is a tumour from another centre instead (a forced random split with a group basis) is issue 6 of the review, tied to issue 2.

**Assessment (AI, 2026-12-07):** `Selection Bias` added (review issue 7, b). The 1,019 shipped tumours are reference cases with a resolved diagnosis, chosen to define the classes; in the source's validation series of 428 cases the classifier reached no class for 106 (25%), and the histology agreed with the class for 263 of the 322 it classified (81.7%), against 1,048 of 1,077 reference cases (97.3%).

CC (2026-12-03, Andrej): the target is the diagnosis from the source's case list (pathology and tumour-specific molecular tests), not the methylation class, which the source drew by clustering these same profiles; diagnoses that name no type, that name a BCOR or CIC alteration, or that have fewer than seven cases are dropped: 59 diagnoses, 1,019 tumours (review issue 1, change, e).

CC (2026-12-04, Andrej): the split holds out referring centres: the 29 centres and studies in five fixed sets, searched so that every tested diagnosis keeps a training tumour from another centre; the 156 tumours of the 17 diagnoses one centre sent alone are never tested; one repeat of five splits instead of SPLIT-33's 10 x 3, accepted (review issue 2, change, d).

CC (2026-12-04, Andrej): the split's declared basis is a tumour from a centre the classifier was not built from (`UnseenGroup`), and the use case says so; the walk's leaf, a random split forced from the centre, is listed as a departure in the split tree (review issue 6, change, c).

CC (2026-12-09, Andrej): the split's leaf is the split tree's place-set leaf (`L-PLACE.sets`: fixed sets of places held out, a fixed reference always trains), added for this design and shared by the three methylation and expression tumour-type datasets with held-out place sets; it replaces the departure listed before.

CC (2026-12-07, Andrej): `Selection Bias` is added: the reference cases are resolved diagnoses chosen to define the classes, while the use case's hard cases (no class reached, histology revised) are in the validation series only (review issue 7, b).

CC (2026-12-07, Andrej): `manifestation` (primary, recurrence or metastasis) is dropped: the source leaves it blank for every control, which a sample sent for typing would not carry; the inputs are the betas, `site` and `site_tissue` (review issue 8, change, b).

CC (2026-12-09, Andrej): both array types are kept with no extra preprocessing, as no harmonisation within a tumour removes the array route (0.126 against 0.039 on the centre sets) and the held-out sets differ in array mix, so leaning on the array costs score (review issue 3, a).

CC (2026-12-09, Andrej): shipped as is with no deferred re-check, as the model families already spread widely on the centre split (selected linear 0.313 to random forest 1.582) (review issue 4, b).

CC (2026-12-09, Andrej): the two check warnings on the 59 stratified diagnoses and the 4 to 7 centres per test side are accepted with their reasons (review issue 5, A).

## Review

**Outcome:** added. The DKFZ reference set of the sarcoma methylation classifier (Koelsche et al. 2021, GEO GSE140686): 1,019 of its 1,077 tumours, one per patient, 405,842 CpG beta values plus the site and its tissue (`manifestation` dropped, issue 8, b); the target is the diagnosis (59: 56 tumour types and 3 control tissues), not the methylation class (issue 1, e); referring centres held out in five fixed sets, one repeat of five splits (issue 2, d), log loss as the fallback metric. The panel's changes are made (`site` cleaned and `site_tissue` added, the Ewing's apostrophe, the `Class-dependent Recording` marker, the referring centre named in the task summary and the split notes, the notes on controls, dates, abstention, small classes and shared arrays). No container is built yet: very wide frames hit pyarrow's read limit, a build blocker, fixed in the package before the build. Kept as in the CNS sibling, with no issue: the 40 arrays shared with `cns_tumor_methylation_classification`, the three control classes, and `site` as an input. `dataset check` on the centre split: 0 errors and 0 warnings; `task_stratify_high_cardinality` (59 values, nine of 7 cases) and `groups_test_groups_few` (4 to 7 centres per test fold) are accepted (issue 5, A). The array route is kept and measured on the centre sets (issue 3, a); the value ships with no re-check (issue 4, b). Two more checks, duplicates and pure feature values, were skipped for width (`dataset_duplicates_skipped`, `dataset_pure_feature_value_skipped`) and run by hand on the 1,077 cases with nothing found. `Bone, limbs, upper limbs, femur` (4 rows) is kept as in the source and noted.

**Main points:** Resolved: issue 1, the target is the diagnosis (e, 2026-12-03); issue 2, referring centres held out in five fixed sets (d, 2026-12-04); issue 6, the declared basis is a tumour from a centre the classifier was not built from (c, with issue 2); issue 7, `Selection Bias` (b, 2026-12-07); issue 8, `manifestation` dropped (b, 2026-12-07); issue 3, both arrays kept with no extra preprocessing, the route re-measured on the centre sets (a, 2026-12-09); issue 4, shipped as is, no re-check (b, 2026-12-09); issue 5, the two check warnings accepted (A, 2026-12-09). Nothing is open.

**Record judgment:** valid. A diagnostic classifier in routine use, from a Nature Communications paper and its GEO deposit; one tumour per patient, a label not drawn from the features (since 2026-12-03), and since 2026-12-04 a split that holds out the referring centre, which shows in the profile within a diagnosis. Open on validity: the label's standing as a cross-check (issue 7). The record carries `Class-dependent Recording` for the array type, which follows the diagnosis (33 of 59 on one array) but gave a small shortcut under random folds.

**Value and quality:** on the centre split (task probe, 10,000 probes, 5 splits, log loss) the model families spread widely: selected linear 0.310, linear 0.654, LightGBM 1.039, random forest 1.582, dummy 4.291 (under random folds: 0.108, 0.127, 0.334, 0.976, 3.834). The best family still reaches 93% of the possible skill (issue 4). `site` is cleaned to the expert state. Weighed: source +, gap + (very wide multiclass omics), risk − (array tied to the diagnosis, 156 tumours never tested, reference cases resolved by work-up).

**Issues for the curator:**

1. **Apply one test for clustering-drawn classes to both methylation datasets: merge only the classes with no outside definition?**

   * **Problem:**
     - This dataset merges its four chondrosarcoma subgroups, which only the clustering separates, into the source's two class families.
     - `cns_tumor_methylation_classification` keeps its 27 subdividing classes for the same stated reason, the classifier's clinical use, and nothing written separates the two.
   * **Effect on the task:** small here; keeping the 65 source classes gives a log loss of 0.185 against 0.181 for the shipped 63, the four subgroups separate at 98.9% by construction and carry 9.3% of the loss.
   * **Background:** the classes come from "Unsupervised clustering, respecting the minimal number of seven cases per group" ([Koelsche et al. 2021](https://doi.org/10.1038/s41467-020-20603-4)); the other subgroup and non-WHO classes here each have an outside definition (a BCOR or CIC fusion, a MYOD1 or DICER1 mutation, retained H3K27 trimethylation, a histological subtype).
   * **Consistency:** the merge follows the retirements of `brca`, `glioblastoma` and `ov` for clustering-only subtypes[^sel4] and the TCGA `sarcoma` merge; the CNS sibling's issue 1 asks the same question from the other side.
   * **Panel:** the advocate holds the merge consistent and option a leaves this definition unchanged; the critic wants both datasets decided on one test before this one ships; the mediator finds no failure here, only the cross-dataset consistency call.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Merge only classes with no outside definition, in both (implemented until 2026-12-03) | this definition stays as it is; the CNS sibling checks its subclasses against WHO 2021 and merges the undefined ones | one written test for both; consistent with the 2026-10-12 retirements | a class-by-class reading of WHO 2021 in the sibling |
     | b | Keep the source classes in both | 65 classes here, 91 in the sibling | the classifier's own output | labels drawn from the same profiles; departs from the retirements |
     | c | Merge all subclasses in both | fewer classes, none below a WHO entity | no class rests on clustering | loses subtypes defined by a fusion or mutation |
     | d | Merge the four chondrosarcoma subgroups into one class, keep every other subclass (added 2026-12-03) | 62 classes: the 60 conventional chondrosarcomas become one class instead of the two families; the 10 other subgroup and non-WHO classes stay, each with its outside definition | no class boundary rests on the clustering alone, here; decided on this dataset's own classes, whatever the CNS sibling does | the IDH-mutant and IDH-wild-type families are lost as classes; tumours of the kept classes that lack their marker still got their class from the clustering |
     | e | Re-target to the diagnosis (added 2026-12-03) (implemented) | the target becomes Supplementary Data 1's `Diagnosis` instead of the methylation class: synonyms joined, the 14 tumours diagnosed "not otherwise specified" and the 19 with a BCOR or CIC diagnosis dropped, diagnoses under 7 tumours dropped; 59 classes, 1,019 tumours | the label comes from pathology and molecular tests, not from clustering the features; issue 1's class-by-class test is no longer needed; the same route as the CNS sibling's re-target to its diagnosis | 58 tumours and 4 classes fewer; the label becomes the specimen's own diagnosis, which the use-case rule treats as a cross-check unless a separate work-up found it (the `lung_cancer` retirement) |

   **Option d (AI, 2026-12-03):** the test applied to this dataset alone: a class is a label when a pathologist can assign it without the methylation profile, from a marker or a histological variant; a WHO name is not needed. Supplementary Data 2, class by class:

     | Class (cases) | Category | Defined outside the clustering by | Under d |
     |---|---|---|---|
     | Chondrosarcoma A (9), B (9), IDH A (29), IDH B (13) | subgroup | nothing: all 60 are histologically conventional chondrosarcoma; A and B differ by copy-number pattern | one class |
     | Chordoma, dedifferentiated (8) | subgroup | poorly differentiated histology, INI-1 lost in every case | kept |
     | Plexiform neurofibroma (7) | subgroup | the plexiform histological variant | kept |
     | Small blue round cell tumour, BCOR (8) | subgroup | a BCOR alteration ("most commonly" BCOR-CCNB3) | kept |
     | Small blue round cell tumour, CIC (11) | subgroup | a CIC fusion ("frequently" CIC-DUX2/4) | kept |
     | Rhabdomyosarcoma, MYOD1 (7) | not a WHO entity | a MYOD1 hotspot mutation | kept |
     | Sarcoma, RMS-like (17) | not a WHO entity | a DICER1 mutation (over 90%) | kept |
     | Sarcoma, MPNST-like (7) | not a WHO entity | MPNST morphology with H3K27 trimethylation retained | kept |
     | Angioleiomyoma/myopericytoma (16), atypical fibroxanthoma/pleomorphic dermal sarcoma (14), undifferentiated sarcoma (26) | combining entities | coarser than the histology, not finer | kept |

     - The two shipped families follow IDH status only roughly: the non-IDH family holds chondrosarcoma B, about 20% IDH-mutant, and IDH B is "mostly" mutant. Supplementary Data 1 has no IDH column, so no tumour's family can be checked against its marker; one class removes the last boundary drawn by the clustering alone.
     - Left after d: the kept classes whose marker is "most commonly" or "frequently" present (BCOR, CIC, DICER1) took their few unmarked tumours by the clustering; Supplementary Data 1 gives no marker per tumour, so this is stated in the target note, not removed.
     - Effect: not measured for 62 classes; 65 against 63 classes moved the log loss by 0.004 (0.185 against 0.181).

   **Option e (AI, 2026-12-03):** every class, not only the chondrosarcoma subgroups, is a cluster of the inputs. The paper's methods: "methylation data were analysed by unsupervised hierarchical clustering and t-Distributed Stochastic Neighbour Embedding (t-SNE) thereby identifying groups of tumours sharing methylation patterns (methylation classes)", the hierarchical clustering on "the 20,000 most variably methylated CpG sites across the dataset", and "Unsupervised clustering, respecting the minimal number of seven cases per group, led to the designation of 62 tumour methylation classes". The one label in the source not drawn from the clustering is the diagnosis of the "comprehensively pre-characterized cases" (Supplementary Data 1, `Diagnosis`).

   - Check of the diagnosis against the histology (Supplementary Data 1 per tumour against Supplementary Data 2's histological diagnoses per class):

     | Classes | Tumours | `Diagnosis` against the class's histology | Under e |
     |---|---|---|---|
     | 62 of 65 | 1,050 | the same diagnoses with the same counts (spelling aside); tumours whose histology differs from their class keep it (2 undifferentiated pleomorphic sarcomas in leiomyosarcoma, a glioblastoma and a primitive neuroectodermal tumour in sarcoma (RMS-like)) | kept as the label |
     | Small blue round cell tumour, BCOR (8) and CIC (11) | 19 | histology undifferentiated round cell sarcoma (12) or Ewing/Ewing-like sarcoma (7); `Diagnosis` "with BCOR alteration" or "with CIC alteration" for all 19, although the class notes say the alteration is present "most commonly" and "frequently" | dropped: the diagnosis may follow the class |
     | Chordoma, dedifferentiated | 8 | histology poorly differentiated chordoma (7) and chordoma (1); `Diagnosis` "Chordoma (de-differentiated)" for all 8, with INI-1 loss shown for every case | kept: the change follows a stain, not the methylation class |

   - The label: synonyms joined (`Embryonal rhabdomyosarcoma` and `Rhabdomyosarcoma (embryonal)`, the two spellings of mesenchymal chondrosarcoma, `Epithelioid sarcoma, classic` into epithelioid sarcoma, atypical lipomatous tumour into well-differentiated liposarcoma); the 14 "not otherwise specified" diagnoses dropped, as they name no type; 8 diagnoses under 7 tumours dropped (25 tumours: sclerosing epithelioid sarcoma 6, atypical fibroxanthoma 5, pleomorphic liposarcoma 4, spindle cell rhabdomyosarcoma 4, undifferentiated sarcoma 3, three single tumours). 59 classes and 1,019 tumours; keeping the 19 BCOR and CIC tumours gives 61 and 1,038.
   - Classes that change: the chondrosarcoma subgroups become one class (60); malignant peripheral nerve sheath tumour takes the 7 MPNST-like tumours (33); undifferentiated pleomorphic sarcoma gathers its 14 tumours from two classes; the classes that combine entities split into their diagnoses where 7 or more remain (angioleiomyoma 9, myopericytoma 7, pleomorphic dermal sarcoma 9, myxofibrosarcoma 7); the MYOD1 rhabdomyosarcomas go to embryonal rhabdomyosarcoma (2) or are dropped as too few (5).
   - The use-case rule: a label read from the specimen the features measure and settled before them leaves only a cross-check (`lung_cancer`, retired), while a label from a separate work-up is ground truth. The diagnosis here is pathology plus tumour-specific molecular tests ("whenever possible"); the curator decides whether that holds for the diagnoses settled by histology alone.
   - Measured after the change (task probe, 10,000 probes, 30 splits, log loss): selected linear 0.108, linear 0.127, LightGBM 0.334, random forest 0.976, dummy 3.834; on the 63 methylation classes selected linear was 0.062.

   * **Recommendation:** e (changed 2026-12-03 from d): the only option whose label is not drawn from the features; d if the curator reads a histology-only diagnosis as a cross-check under the use-case rule. Earlier: d (changed 2026-12-03 from a): it applies the test to this dataset's own classes and needs no decision on the CNS sibling; a stays the choice if IDH status is accepted as the families' outside definition. **Decision:** a, b, c, d or e? On a, b or c, decide alike with `cns_tumor_methylation_classification` issue 1; the shared test is the across-datasets item **Clustering-defined classes**[^sel4].

   **Notes for the AI:** the across-datasets item's full title is "Clustering-defined classes (SEL-4)". On a, nothing changes here beyond a sentence naming the test in the target note; on b, empty `CLASS_FAMILIES` and recount the classes in `task_summary` and the notes; on c, map every category-2 class of Supplementary Data 2 to its entity. On d, map all four chondrosarcoma subgroups to one class (`conventional chondrosarcoma`) in `CLASS_FAMILIES`, write the per-class test of the table into the target note with the unmarked-member caveat, recount the classes (62) in `task_summary`, the notes and the stratify text of issue 5, and re-run the task probe. On e, read `Diagnosis` as the target, apply the synonym map and the drops of the option e block (not otherwise specified, BCOR and CIC, under 7 tumours), recount classes and tumours in `task_summary`, the notes, issue 2's centre sets and issue 5's stratify text, rewrite the target bullet of `curation_comments` with the paper's methods quotes, and re-run `dataset check`, the task probe and the group probe on the cluster. Decide together with `cns_tumor_methylation_classification` issue 1; re-run `dataset check` after any change.

   **Resolved (2026-12-03, Andrej):** change, e. The target is Supplementary Data 1's `Diagnosis` with the synonyms joined; the 14 "not otherwise specified", the 19 BCOR and CIC diagnoses and the 25 tumours of the 8 diagnoses under 7 are dropped: 59 diagnoses, 1,019 tumours. The methylation class leaves the definition. `dataset check` passes with the one stratify warning (issue 5); the task probe's numbers are in the option e block. The CNS sibling made the same change (its issue 1, e).

   [^sel4]: **SEL-4** (Must): a label from unsupervised learning (a molecular subtype defined by clustering) is no real
     predictive task. Cases: brca_breast_cancer, glioblastoma, ov_ovarian_cancer (Lennart, 2026-10-12).

2. **Keep the random patient split, with the referring centre named as the larger hidden group?**

   * **Problem:**
     - The 29 referring centres and studies of the 1,019 tumours go with the diagnosis (Cramér's V 0.63) and show in the profile within a diagnosis (median ROC AUC 0.92), and with its centre held out a tumour scores 0.63 log loss against 0.12 under random folds.
     - A split by centre over all diagnoses leaves about 43 test tumours per fold (5 folds) whose diagnosis has no training tumour, as 17 diagnoses (156 tumours) come from one centre and 20 take 90% or more from one.
   * **Effect on the task:** under the random split the scores hold for a new patient from a known centre more than for a new lab; the chip effect (+0.019) sits inside the centre effect.
   * **Experiments:** split auditor: centre removed against matched random removal, +0.57 (approximate, as it scores only tumours whose class keeps a training tumour); centre GroupKFold 0.86 against 0.18 under IID; chip GroupKFold 0.41 with about 6 unseen-class rows per fold.
   * **Consistency:** follows the IID-with-stated-optimism calls for `sarcoma` (2026-10-26), `cns_tumor_methylation_classification`, `tcga_pancancer_tumor_type` and `treehouse_pediatric_tumor_type`[^split].
   * **Panel:** the advocate and the critic agree on keeping IID with the note; the domain practitioner notes that new labs increasingly send cases, which is the use option b would test.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | IID with the centre named (implemented until 2026-12-04) | random patients stratified by class; `task_summary` and `splits_comment` give the centre numbers | every class in every fold; the optimism is stated with its size | scores hold for known centres; rewards recognising the centre, which models do (answer of 2026-12-03) |
     | b | Grouped by centre, on classes with two or more centres | `Supplier` as the group, single-centre classes dropped | tests a new lab | loses 17 of the 59 diagnoses and 156 tumours (863 and 42 left); folds uneven (at 5 folds 44 to 385 test tumours, 4.9 per fold whose diagnosis has no training tumour) |
     | c | IID with the earlier note | the chip-only note | none found | understates the optimism |
     | d | Held-out centre sets (added 2026-12-03) (implemented) | all 1,019 tumours and 59 diagnoses stay; the 29 suppliers are assigned to 5 test sets (164 to 178 test tumours each) so that every tested diagnosis keeps a training tumour from another centre; the 17 single-centre diagnoses (156 tumours) are never tested and leave training while their centre is held out | every test tumour comes from a centre absent from training; every diagnosis stays in the data; no test tumour lacks its diagnosis in training (0 of 863) | 156 tumours of 17 diagnoses are never scored; one assignment gives one split of 5 folds (more repeats need other assignments without losses); the sets are searched, not a source key |
     | e | Grouped by centre on classes with three or more centres (added 2026-12-03) | `Supplier` as the group, `StratifiedGroupKFold` with 5 folds, the 32 diagnoses with one or two centres dropped | a standard grouped split | drops 32 diagnoses and 336 tumours (683 tumours, 27 diagnoses left); test folds of 22 to 316 tumours, 2.3 per fold whose diagnosis has no training tumour (it was 0 on the methylation classes) |

**Andrej (2026-12-03, discuss):** I don't quite get how problematic this is. This clearly means there is selection bias, right? You recommend keeping IID, but if there is a leak that can be exploited by models, this is not an option.

**Answer (AI, 2026-12-03):** yes on both counts: which centre sent a tumour says much about its class (a selection), the centre can be read from the methylation profile within a class, and models use it, so the random split is not an option. The earlier recommendation (a) was too lenient: it measured the centre effect and kept IID because a centre split loses classes, but that is a cost of the grouped split, not a reason to call the random one safe.
  - Selection: the reference set was assembled from 31 centres and studies, and specialist centres sent their entities. 16 of the 63 classes (161 tumours) come from a single centre and 18 take 90% or more from one; Friedrichshafen Dermatopathology (14 tumours) and Essen Dermatology (10) sent one class each, Barcelona IDIBELL's 53 are 68% gastrointestinal stromal tumours. Cramér's V between centre and class is 0.62; the centre alone (a smoothed class-by-centre table, 10 x 3 folds) predicts the class at 30% accuracy against 5.5% from the class shares, log loss 2.73 against 3.93. This is the kind of selection issue 7's `Selection Bias` question covers (the cases are not drawn as labs would send them); the marker decision stays with issue 7.
  - Centre in the features: within one class, a logistic regression on 10,000 random probes tells one centre's tumours from the class's other centres' at a median ROC AUC of 0.93 (52 class-centre pairs with 5 or more tumours on each side, 24 classes; 81% of pairs at 0.8 or more), against 0.49 with the centre labels permuted. Within one class and one array type it is 0.81 (32 pairs, 18 classes) against 0.43 permuted, so the centre is visible beyond the array type (issue 3), which also follows the centre (Nijmegen and Basel 100% EPIC, Heidelberg Neuropathology 16%).
  - Models use it, measured three ways (logistic regression, C=0.05, on the same 10,000 probes; 1-NN on correlation):

    | Test | Centre in training (random) | Centre held out | Note |
    |---|---|---|---|
    | Matched removal on the shipped folds (repeat 0): a test tumour's centre removed from training, against as many random same-class tumours of other centres removed; 747 test tumours of 13 centres with 10 or more | log loss 0.160, accuracy 97.7% | log loss 0.535, accuracy 87.3% | higher in 29 of 32 fold-centre pairs; +0.67 Nijmegen, +1.13 Kiel, +0.36 Heidelberg Neuropathology |
    | Classes with two or more centres (916 tumours, 47 classes), 5 folds x 3 seeds, scored on the same 887 tumours whose class keeps a training tumour under grouping | log loss 0.086, accuracy 98.8% | log loss 0.513, accuracy 87.1% (grouped by centre) | per seed +0.54, +0.38, +0.37 |
    | Option d (5 held-out centre sets) against 3 x 5 random folds over all tumours, scored on the same 916 tumours | log loss 0.099, accuracy 98.6% | log loss 0.530, accuracy 86.0% | with 3 sets: 0.732 against 0.118 |
    | 1-NN: share of test tumours whose nearest same-class training tumour is from their own centre (shipped folds, 3 repeats, 3,231 test tumours) | 69% observed | 49% expected from the class's centre mix in training | 63% against 39% where the class has more than one centre in training |

  - Split options without a random split (counts on the 1,077 tumours; `StratifiedGroupKFold` with `Supplier` as the group, 3 seeds):

    | Option | Tumours, classes | Folds | Test tumours per fold | Test tumours per fold whose class has no training tumour (mean, max) |
    |---|---|---|---|---|
    | Grouped by centre, all classes | 1,077, 63 | 5 | 36 to 496 | 40.9, 135 |
    | Grouped by centre, all classes | 1,077, 63 | 3 | 99 to 767 | 69.3, 204 |
    | b: grouped, single-centre classes dropped | 916, 47 | 5 | 10 to 376 | 5.7, 48 |
    | e: grouped, classes with three or more centres | 748, 33 | 5 | 33 to 307 | 0, 0 |
    | d: 5 held-out centre sets, single-centre classes never tested | 1,077, 63 (916 tested, 47 classes) | 5 | 175 to 190 | 0, 0 |
    | d with 3 sets | 1,077, 63 (916 tested) | 3 | 301 to 309 | 0, 0 |

  - Option d follows `treehouse_pediatric_tumor_type`, whose research studies always train while its partner hospitals are tested in held-out sets. Its 5 sets (by supplier): {Heidelberg Neuropathology, Basel, Singapore, Hamburg Neuropathology, Gera, MNP2.0}, {Heidelberg Pathology, Nijmegen, Münster Neuropathology, München LMU, both New York centres}, {Kiel, Münster Pathology, Tübingen, Heidelberg Radiation Oncology, Friedrichshafen, Würzburg, Luxembourg}, {INFORM, Barcelona, Cologne, Bamberg, Freiburg, Hannover}, {Jena, Rotterdam, PTT2.0, Hamburg Neurology, Essen, Göttingen}. The three Heidelberg departments and the Heidelberg-run studies (INFORM, PTT2.0, MNP2.0) are separate suppliers in Supplementary Data 1 and here; whether they share one lab's profile was not tested.
  - Not changed: the definition stays as implemented (random patients).

**Under the diagnosis (AI, 2026-12-03):** issue 1's change to the diagnosis leaves this issue open: the centre effect is the same size. Re-run on the 1,019 tumours and 59 diagnoses (logistic regression, C=0.05, the same 10,000 probes):

  | Measure | Methylation class (1,077, 63) | Diagnosis (1,019, 59) |
  |---|---|---|
  | Centres; single-centre classes (tumours); classes 90% or more from one centre | 31; 16 (161); 18 | 29; 17 (156); 20 |
  | Centre alone predicts the class: Cramér's V; accuracy against the shares; log loss against the shares | 0.62; 30% against 5.5%; 2.73 against 3.93 | 0.63; 31% against 5.9%; 2.63 against 3.83 |
  | Within one class, one centre against the others: median ROC AUC (pairs, classes), permuted | 0.93 (52, 24), 0.49 | 0.92 (46, 21), 0.47 |
  | The same within one class and array type, permuted | 0.81 (32, 18), 0.43 | 0.82 (31, 16), 0.44 |
  | Option d, 5 held-out centre sets against 3 x 5 random folds, on the same tested tumours: log loss, accuracy | 0.530 and 86.0% against 0.099 and 98.6% (916 tumours) | 0.632 and 83.7% against 0.120 and 98.4% (863 tumours) |
  | The same with 3 sets | 0.732 against 0.118 | 0.609 against 0.144 |

  - Option d's 5 sets on the diagnosis (by supplier): {Bamberg, Friedrichshafen, Heidelberg Radiation Oncology, INFORM, München LMU, Münster Neuropathology, Münster Pathology, Rotterdam}, {Hannover, Heidelberg Neuropathology, PTT2.0, Singapore}, {Gera, Heidelberg Pathology, Kiel, Tübingen}, {Cologne, Göttingen, Hamburg Neurology, Jena, Luxembourg, MNP2.0}, {Barcelona, Basel, Essen, Freiburg, New York NYU Langone, Nijmegen, Würzburg}; 164 to 178 test tumours each, none without a training tumour of its diagnosis. Two suppliers of the class-based sets hold only dropped tumours: Memorial Sloan Kettering (4 CIC, 3 sclerosing epithelioid sarcomas) and Hamburg Neuropathology (6 sarcomas not otherwise specified).
  - `task_summary` and `splits_comment` now carry the diagnosis numbers of this table for the shipped random split. Not re-run on the diagnosis: the matched-removal test and the 1-NN own-centre share of the answer above.


   * **Recommendation:** d (changed 2026-12-03 from a): the centre is visible within a diagnosis and costs about 0.5 log loss once held out, so a random split rewards recognising the centre; d tests every multi-centre diagnosis on unseen centres and keeps all 59 diagnoses in the data, at the cost of 156 tumours that are never scored. e is the plain grouped alternative if a searched assignment is not wanted. **Decision:** b, d or e (a and c are random splits)? Issue 6 follows: on b, d or e the declared basis becomes a tumour from a centre the data does not hold.

   **Notes for the AI:** on b, read `Supplier` from Supplementary Data 1 as the group column (not a feature), keep classes with two or more suppliers, rewrite the class counts, and re-run `dataset check` and the group probe. On d, keep `Supplier` as a split column that is no feature, write the 5 centre sets of the "Under the diagnosis" block into the definition as a fixed supplier-to-fold map (all rows of a held-out centre on the test side, except the rows of the 17 single-centre diagnoses, which leave that fold altogether), set issue 6 to its option b with a group basis on the centre, rewrite `task_summary.split` and `splits_comment` with the block's numbers, and re-run `dataset check`, the split tests and the probes. On e, drop the 32 diagnoses with one or two suppliers, recount the classes in `task_summary` and the notes, and group the folds on `Supplier`. Under any of them, re-check issue 4 (near the ceiling): the linear score is about 0.6 log loss, not 0.1.

   **Andrej (2026-12-04, chat):** do d for issue 2. Then, if necessary rewrite the use case and the issues.

   **Resolved (2026-12-04, Andrej):** d. dataset.py: `Supplier` ships as `centre`, the group column (`Grouping`, never a feature); `_make_splits` returns one repeat of five splits whose test sides are the centre sets of `CENTRE_SETS` (164, 175, 175, 178 and 171 tested tumours, 19 to 30 of the 59 diagnoses each), and asserts that the sets partition the 29 centres and that every tested diagnosis has a training tumour. A held-out centre's tumours of the 17 single-centre diagnoses (156 in all) sit that split out and train in the other four. Accepted: `splits_rows_never_tested`, `splits_class_missing`, `splits_dimensions_off_protocol`. The use case, `task_summary.split`, `fit_reason`, the time basis (issue 6) and `splits_comment` now name a centre the classifier was not built from. `dataset check`: 0 errors, two warnings left for issue 5.

   [^split]: **SPLIT-29** (Must), **SPLIT-30** and **SPLIT-31**: rows of one hidden group inform each other; a
     hidden-group hit is decided by the context and the use case, never by the gap alone, and a kept IID split states
     its optimism.

3. **Keep the array type's small shortcut, and is this the line for such keeps?**

   * **Problem:**
     - 33 of the 59 diagnoses were profiled on one array type only (320 tumours; it was 31 of 63 classes and 313 on the methylation class), and the betas give the array away (ROC AUC 1.00).
     - A model can route a tumour to the diagnoses of its array type; measured on the diagnosis (2026-12-03), EPIC tumours of the 26 two-array diagnoses put 0.042 of their probability on EPIC-only diagnoses, 450k tumours 0.012 (on the methylation class 0.044 against 0.024), and 450k tumours put 0.016 on 450k-only diagnoses, EPIC tumours 0.005.
   * **Effect on the task:** small; `gallstone_disease`'s recording shortcut was 0.77 against 0.22, the task gamer's NaN-count feature gained nothing (0.1119 to 0.1119), but it does not separate the two arrays, so it is no test of the route.
   * **Consistency:** the second keep of a class-tied recording (after `tcga_pancancer_tumor_type`'s BCGSC classes, issue 1 there), set apart by a measured route test BCGSC lacks; a third keep calls for a written amendment[^leak].
   * **Panel:** the mediator grades the shortcut weak by measurement, so keeping it with a note is the mildest fix that fits; the critic asks for the marker (now set) and a joint decision with tcga.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep with the note and the marker (implemented) | both arrays, the route test in the notes, `Class-dependent Recording` on the record | all 1,019 tumours and 59 diagnoses | a small shortcut stays |
     | b | EPIC only | 561 tumours | no array route | loses the 450k-only diagnoses and 45% of the tumours |
     | c | Ship the array type as a feature | a column `array` | the shortcut is explicit; the pathologist knows the array | does not remove the shortcut |

   * **Recommendation:** a, and state the line: a class-tied recording is kept when a route test on the mixed classes measures a small shortcut. **Decision:** a. Since 2026-12-09 this is a call for this dataset under the route rule (note below); it is no longer decided alike with `tcga_pancancer_tumor_type` issue 1 or through the across-datasets item.

   **Under issue 2's d (AI, 2026-12-04):** still open. The route was measured under random folds; under the centre split the array type also follows the held-out centre (Nijmegen, Basel, Rotterdam and Singapore are all EPIC, Heidelberg Neuropathology 15%), so a test set's array mix differs from training's, and the route test has not been re-run on the centre sets.

   **Notes for the AI:** decide together with `tcga_pancancer_tumor_type` issue 1; on b, filter to `platform == "EPIC"` in `_clean` and recount the diagnoses; on c, add `raw["platform"]` as a categorical column. Re-run `dataset check` and the leak probes on the reduced view.

   **Note (AI, 2026-12-09):** under the route rule set on 2026-12-09 (a batch route that follows the classes is kept with the marker when no shortcut is measured, removed when models use it, and a small shortcut is the curator's call per dataset), the array type is a small shortcut: EPIC tumours of the two-array diagnoses put 0.042 of their probability on EPIC-only diagnoses against 0.012 for 450k tumours. It is a call for this dataset, not one the rule makes. **Recommendation:** a (keep with the marker): the shortcut moves probability, not the call, and the alternative (EPIC only) loses 45% of the tumours and the 450k-only diagnoses. **Decision:** a, b or c?

   **Note (AI, 2026-12-09, re-run on the centre sets):** the route test of the Problem, re-run on the five shipped
   centre sets (logistic regression, 10,000 random probes, the tumours of the 26 two-array diagnoses that are tested):

   | Probability put on | EPIC tumours | 450k tumours | Gap within a diagnosis (SE) | Random folds before (EPIC / 450k) |
   |---|---|---|---|---|
   | EPIC-only diagnoses | 0.126 (313) | 0.039 (366) | 0.099 (0.038, 24 diagnoses) | 0.042 / 0.012 |
   | 450k-only diagnoses | 0.018 | 0.066 | 0.054 (0.017) | 0.005 / 0.016 |

   - On the centre split the route is about three times its random-fold size: the array follows the held-out
     centre (set 4 tests 129 EPIC and 13 450k tumours, set 3 19 and 124), so a test tumour's array is rarer in its
     training side and the model leans on the array's diagnoses more.
   - The size is no longer clearly small; the call stays the curator's. **Recommendation:** a, with these numbers in
     the curation notes, now with less margin; b (EPIC only) is the rule's removal if the shortcut counts as used.

   **Note (AI, 2026-12-09, harmonisation):** whether a harmonisation that crosses no tumours removes the route
   (logistic regression on 10,000 random probes, the five shipped centre sets, tumours of the 26 two-array diagnoses
   that are tested; array readable = ROC AUC of predicting the array within the two-array diagnoses, grouped by centre
   set):

   | Variant | Array readable | Mass on EPIC-only diagnoses, EPIC / 450k tumours | Mass on 450k-only diagnoses, 450k / EPIC tumours | Log loss | Difference to base (SE) |
   |---|---|---|---|---|---|
   | As shipped | 1.00 | 0.126 / 0.039 | 0.066 / 0.018 | 0.632 | |
   | Probes with any missing value dropped (9,826 of 10,000) | 1.00 | 0.127 / 0.038 | 0.065 / 0.018 | 0.632 | −0.0004 (0.0010) |
   | Each tumour's betas rank-transformed within itself | 1.00 | 0.126 / 0.039 | 0.063 / 0.017 | 0.590 | −0.042 (0.0096) |
   | `array` as a feature | 1.00 | 0.118 / 0.039 | 0.066 / 0.017 | 0.630 | −0.0024 (0.0016) |

   - No leak-free harmonisation (nothing crossing tumours) removes the route; the rank transform lowers the log loss
     but leaves the route as it is, a modelling gain any model can take, not a dataset fix; the source's correction
     over all samples (limma `removeBatchEffect`) would make each value depend on other cases, test cases included.
   - The held-out centre sets differ from their training sides in array mix, so a model leaning on the array pays for
     it in the score rather than gaining. The route on the centre sets is in the note above (0.126 against 0.039,
     within-diagnosis gap 0.099, SE 0.038).

   **Andrej (2026-12-09, chat):** all as suggested (a).

   **Resolved (2026-12-09, Andrej):** a (keep both arrays with no extra preprocessing, the route in the curation
   notes, `Class-dependent Recording` on the record). dataset.py: the array bullet of the curation notes ("Potential
   leak, kept on purpose") now gives the route on the centre sets and the harmonisation result, in place of the
   random-fold numbers as its headline. Record: these notes, Main points, Outcome, a CC line.

   [^leak]: **LEAK-39** and **LEAK-15** (Must when strong; amended 2026-10-27, Andrej, on gallstone_disease): a
     recording artefact tied to the class is fixed or kept by its measured size; a kept one carries the marker.

4. **Judge the value after the build, as the score is near the ceiling?**

   * **Problem:**
     - On the shipped centre split (issue 2, d) the best family, a linear model on selected probes, reaches log loss 0.310, 93% of the possible skill (macro ROC AUC 0.999), and the task probe still flags the task as solved; the reference set holds no "no match" cases, the hard part of the clinic's use.
   * **Effect on the task:** the families spread more than under random folds, so the task ranks methods:

     | Family | Centre split (2026-12-04, 5 splits) | Random folds (2026-12-03, 30 splits) |
     |---|---|---|
     | selected linear | 0.310 | 0.108 |
     | linear | 0.654 | 0.127 |
     | LightGBM | 1.039 | 0.334 |
     | random forest | 1.582 | 0.976 |
     | dummy | 4.291 | 3.834 |

     The best family against the random forest: +0.292 skill (paired SE 0.023), against +0.226 under random folds. The near-ceiling score of the random folds came partly from the centre; the rest is the reference cases' typicality (issue 7).
   * **Panel:** the blind reviewer would exclude it or cut the width; the advocate answers that log loss spreads by 10 to 20 times across model families and that width alone is no reason; the critic keeps it with the abstention note (now in `fit_reason`) and a re-check after the build[^tp].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Ship and re-check the spread with tuned methods | the tuned-method spread on log loss decides after the build | judged on the benchmark's own evidence | a decision deferred |
     | b | Ship as is (implemented) | no re-check | no extra run | a tie among strong methods would go unseen |
     | c | Leave out | the dataset leaves | none found | the spread already found argues against it |

   * **Recommendation:** a; the spread on the centre split is wide, so b is close behind. **Decision:** b.

   **Note (AI, 2026-12-09):** after `manifestation` was dropped (issue 8, b) the best family reaches 0.313 (was 0.310); the other rows of the table are from before the drop.

   **Notes for the AI:** after the build, compare the tuned methods' log loss with their standard errors; if they tie, raise it again. (Not needed since b, 2026-12-09: no deferred re-check.)

   **Andrej (2026-12-09, chat):** all as suggested (b).

   **Resolved (2026-12-09, Andrej):** b (ship as is, no deferred re-check): on the shipped centre split the families
   spread widely (selected linear 0.310, 0.313 after the `manifestation` drop, to random forest 1.582; the best
   against the random forest +0.292 skill, paired SE 0.023), which is what the rule on task-probe flags asks.
   dataset.py: nothing changes (it promises no re-check). Record: Decision, the (implemented) mark, Main points,
   Outcome, a CC line.

   [^tp]: **TP-1** and **TP-3**: a task-probe flag is checked against the benchmark's tuned methods before anyone acts
     on it; a task is kept when the model families spread on its metric.

5. **Accept the two check warnings with these texts?**

   * **Problem:**
     - `dataset check` warns that the stratification column, the target, has 59 distinct values, nine of them with 7 cases (on the diagnosis, 2026-12-03; it was 63 and ten on the methylation class).
     - Since issue 2's d (2026-12-04) it also warns that a test fold holds 4 centres (4 to 7 per fold, 29 in all), so a fold's score rests on few independent centres. This follows from holding out centres in five sets.
   * **Effect on the task:** none on the data. The centre sets fix the folds, so the stratification column no longer shapes them (it would only order a sample of a test side over the row budget, which none is). The few centres per fold make each fold's score noisy, which the five folds average.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Accept with the builder's text (implemented) | written into `dataset.py` on yes | the check reads clean and states why | none found |
     | B | Leave it unaccepted | the warning stays in every check | none found | a known, explained warning keeps showing |

   * **Recommendation:** A. **Decision:** A.

   **Note (AI, 2026-12-09):** `cns_tumor_methylation_classification` accepted the same two warnings for its three centre sets (`task_stratify_high_cardinality` and `groups_test_groups_few`, review issue 12 there, 2026-12-07), so A would align the two methylation datasets.

   **Notes for the AI:** on yes, add to `accepted_check_warnings` in `dataset.py`: `task_stratify_high_cardinality`: "59 diagnoses of 7 to 60 tumours; the centre sets fix the folds, so the stratification does not shape them", and `groups_test_groups_few`: "Each test side is a set of 4 to 7 of the 29 referring centres, as five sets are what keeps every tested diagnosis in training; the five folds average the per-centre noise". Re-run `dataset check`.

   **Andrej (2026-12-09, chat):** all as suggested (A).

   **Resolved (2026-12-09, Andrej):** A (accept the two warnings with the drafted texts; the counts hold: 59 diagnoses
   of 7 to 60 tumours, 4 to 7 tested centres per test side of 29). dataset.py: `task_stratify_high_cardinality` and
   `groups_test_groups_few` in `accepted_check_warnings`, the second worded "Each test side holds 4 to 7 of the 29
   referring centres". `dataset check`: 0 errors, 0 warnings, 2 info (the width skips). Record: Decision, the
   (implemented) mark, Main points, Outcome, a CC line.

6. **Declare the split's basis as a new patient's tumour, or as a tumour from a centre the data does not hold?**

   * **Raised (AI, 2026-12-01):** in the port of the definition onto main's split decision tree; neither option changes the split or the scores, only its declared basis and the README's time-basis line.
   * **Problem:**
     - The tree types a reference set of banked tumours as experimental results, and for a new item of the kinds the data holds it ends at a random split with the `Timeless` basis, which the port declares[^leaf].
     - If the use case is a tumour sent by a lab outside the 29 referring centres (the use issue 2's option b would test), the tree takes the place step instead, and with centres too concentrated by class to hold out it ends at a random split forced from a group, with a group basis naming the centre[^place].
   * **Effect on the task:** none on the data; the README says either that the class is fixed and other centres are untested, or that the split is random although the use case holds out a centre (the centre effect of issue 2).
   * **Consistency:** `cns_tumor_methylation_classification` (52 tissue sources in the paper's Supplementary Table 2, its own split basis open as issue 5), `sarcoma` and `lung_adenocarcinoma_metastasis` declare option a.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | A new patient's tumour (implemented until 2026-12-04) | `Timeless`: the class is fixed once assigned; other centres named as untested | matches the use case's wording and issue 2's recommendation; same as the siblings | the centre effect stays in the notes, not in the declared basis |
     | b | A tumour from another centre | `Timeless` plus a group basis on the referring centre (a random split forced from a group) | names the centre effect in the declared basis | departs from the siblings; fits only if the use case is a new lab |
     | c | A tumour from a centre the classifier was not built from, tested (with issue 2 d; added 2026-12-04) (implemented) | `UnseenGroup` with the referring centre held out in the five sets; `split_leaf = "L-PLACE.random"`, the leaf the walk reaches, listed as a departure | the declared basis is the use, and the split tests it; as `treehouse_pediatric_tumor_type` | a departure from the leaf, for a reviewer |

   * **Recommendation:** a, decided with issue 2: b only if issue 2 names a new lab as the use case. **Decision:** a or b?

   **Notes for the AI:** on b, set `split_leaf = "L-PLACE.random"`, keep the `Timeless` time basis and add `group_basis = GroupBasis(...)` (imported from `data_foundry.definition`) naming the referring centre (`Supplier`, 29 centres and studies), why it cannot be held out (about 43 test tumours per fold whose diagnosis has no training tumour) and the overlap left; re-run the split tests.

   **Resolved (2026-12-04, Andrej):** c, following issue 2's d. dataset.py: `TimeBasis("UnseenGroup", ...)` names a tumour from a centre the classifier was not built from as the use, the held-out centre sets as its test, and what stays untested (the 17 single-centre diagnoses on a new centre, a later array); `split_leaf = "L-PLACE.random"`: the 29 centres fail the enough-groups check (17 diagnoses come from one centre) and each patient has one tumour, so the walk ends at a random split forced from the centre; the shipped split is listed in the split tree's table of definitions that ship another split. The use case names a centre whose tumours the classifier was not built from, as the source's upload service receives them.

   **Updated (AI, 2026-12-09):** `split_leaf = "L-PLACE.sets"`, the leaf the split tree now has for held-out place sets with a fixed reference (Andrej, 2026-12-09); the departure row is removed, nothing else changes.

   [^leaf]: **SPLIT-34** (rule 5: patient data without dates is experimental results when a tumour's type is measured on banked specimens) and **SPLIT-36** (the split decision tree, walked from the collection type).
   [^place]: **SPLIT-35**: when the use case holds out a group the split cannot key or hold out, the split is random with `ForcedIIDFromGrouped` and a group basis that names the group and the overlap left.

7. **Mark the reference set `Selection Bias`, as its cases are ones whose diagnosis was already settled?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules (the field check of a score and the use-case rule amended on 2026-11-11), with the histology counted today in Supplementary Data 1; nobody raised it before.
   * **Problem:**
     - The reference cases are "comprehensively pre-characterized", resolved diagnoses, and since issue 1's change the target is that diagnosis; before it, the histology gave the methylation class for 1,048 of the 1,077 cases. In the source's validation series the classifier reached no class for 106 of 428 cases and disagreed with the institutional diagnosis for 59 of the 322 it classified.
     - The cases the use case is for, a tumour whose histology is unclear or wrong, are therefore nearly absent, which the fit states as "prototypical" reference cases but the record does not mark, although the selection-bias rule names "only typical or confirmed cases" and `sarcoma` carries the marker for that reason[^selbias7].
   * **Background:** on the methylation class (before issue 1's change), only 4 of the 76 diagnoses spanned more than one shipped class: chondrosarcoma (the IDH family 42, the other family 18), malignant peripheral nerve sheath tumour (26, the MPNST-like class 7), embryonal rhabdomyosarcoma (28, the MYOD1 class 2) and undifferentiated pleomorphic sarcoma (undifferentiated sarcoma 12, leiomyosarcoma 2). The label is still a separate work-up's (histology, molecular tests and the methylation class together), not a reading of the slide alone[^use1_7].
   * **Effect on the task:** none on the data; the scores hold for typical, resolved cases. They are in line with the source's own cross-validation on the same cases, so the field check finds no gap left to explain, and the gap to routine use is the selection[^tp11_7].
   * **Experiments:** counted on Supplementary Data 1 and 3 and today's task probe (10,000 of the probes, 30 splits):

     | Measure | Reference set (shipped) | Validation series (source) |
     |---|---|---|
     | Histology gives the class | 1,048 of 1,077 (97.3%) | 263 of 322 classified (81.7%) |
     | No class reached | not in the data | 106 of 428 (25%) |
     | Source's cross-validation | error 0.65% to 1.95%, AUC 0.99, Brier 0.05 | - |
     | Today's task probe, log loss | selected linear 0.062, linear 0.080, LightGBM 0.273, random forest 1.011, dummy 3.934 | - |

   * **Consistency:** `sarcoma` (five confirmed types) and `lung_adenocarcinoma_metastasis` (all resected adenocarcinomas) carry `Selection Bias` with an approximate fit. `lung_cancer` was retired (2026-11-10) because the slide settles its histology and the use case was ours; here the source runs the classifier in routine diagnosis and revised 29 of 59 discrepant cases, which sets it apart. `cns_tumor_methylation_classification` is a reference set of the same kind and should be decided alike.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Approximate fit, no marker | `fit_reason` names the prototypical cases; the record has no marker for it | no change | the record misses a concern its sibling `sarcoma` marks |
     | b | Add `Selection Bias` (implemented) | the marker on the record, the count in an Assessment line and in `fit_reason` | follows `sarcoma` and `lung_adenocarcinoma_metastasis`; names the evidence | none found |
     | c | Retire like `lung_cancer` | `No (Retired)`, `No Good Target / Scientific Discovery` | no task scored only on cases the histology already settles | the label is a separate work-up's and the tool is in routine use, unlike `lung_cancer`; departs from `sarcoma`, kept with the same gap |

   **Under the diagnosis (AI, 2026-12-03):** issue 1's change leaves this issue open and changes its weight.
   - Moot: the count "the histology gives the class in 97%". The target is now the diagnosis itself, so there is no class for the histology to give.
   - Stays: the selection. The rows are cases whose diagnosis the work-up settled, chosen to define the classes, while the use case's hard cases (no class reached, histology revised) are in the validation series only.
   - Weighs more: option c's question. The label is now the specimen's own diagnosis, settled before the array, which the use-case rule treats as a cross-check unless a separate work-up found it (`lung_cancer`, retired). For this dataset the diagnosis comes from histology and, "whenever possible", tumour-specific molecular tests (a fusion, a mutation, a stain, as for the dedifferentiated chordomas' INI-1 loss); Supplementary Data 1 does not say which cases had them. What still sets it apart from `lung_cancer`: the source runs the classifier in routine diagnosis and revised 29 of 59 discrepant cases in its favour.
   - The CNS sibling decided the same question on its WHO-diagnosis target: `Selection Bias`, kept (its issue 4, b).

   * **Recommendation:** b; the selection is a concern flag that leaves the verdict, and option c would treat a diagnostic tool in routine use, whose label rests on molecular tests where possible, like a cross-check of the slide; b matches the CNS sibling's decision on the same target. **Decision:** a, b or c?

   **Notes for the AI:** on b, add `Selection Bias` to `decision_markers`, an Assessment line with the validation series' counts (263 of 322 and 106 of 428), a clause in `fit_reason` ("the reference cases are resolved diagnoses chosen to define the classes"), and `Andrej` in `checked_by`. On c, the record goes to `No (Retired)` with the marker and a CC line, `v2_path` is cleared and the folder removed.

   **Andrej (2026-12-07, chat):** b, add Selection Bias.

   **Resolved (2026-12-07, Andrej):** change, b (add `Selection Bias`). Record: `Selection Bias` in `decision_markers`, an Assessment line with the validation series' counts (106 of 428 without a class, 263 of 322 with the histology agreeing), a CC line. dataset.py: `fit_reason` says the reference cases are resolved, prototypical diagnoses chosen to define the classes. No rows, classes or splits change.

   [^selbias7]: **Selection bias** (selection.md, Patterns; Andrej, 2026-10-20): rows not drawn from the population the
     use case predicts for, such as only typical or confirmed cases (`sarcoma`), are marked `Selection Bias`; the
     verdict is usually still `Yes`, and the gap is named in `fit_reason`.
   [^use1_7]: **USE-1** (Must; amended 2026-11-11, Lennart, on lung_adenocarcinoma_metastasis): a label read from the
     specimen the features measure and settled before them leaves only a cross-check (lung_cancer's histology); a label
     found by a separate work-up is ground truth, also for a retrospective series of resolved cases.
   [^tp11_7]: **TP-11** (Must): check the score against what the field reports; a gap from rows selected so that the
     classes differ more than in the population the use case serves is explained by the selection, and a score in line
     with the field needs nothing more.

8. **Drop `manifestation`, which is blank for every control by the source's convention, not by what a sender knows?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules; the panel kept the column on a measured null with no issue, and the rules on class-specific recording and on blanks that follow the outcome name the drop as the fix.
   * **Problem:**
     - `manifestation` is missing for all 28 controls, as a control tissue is no tumour, and for 23 of the 991 tumours kept on the diagnosis (28 of 1,049 before), so with the controls' six sites it flags the 28 controls and 1 tumour.
     - A sample sent for typing arrives as a suspected tumour with its manifestation entered, so the blank tells the class from a fact the sender does not hold[^leak13_8].
   * **Effect on the task:** none as measured on the methylation class: dropping `manifestation` alone moves the log loss by +0.0002 (SE 0.0001), inside the noise, since the betas recognise the controls too; not re-run on the diagnosis, which keeps the same 28 controls as its 3 control classes.
   * **Experiments:** the task gamer's logistic regression (3,000 top-variance probes with the clinical columns, 30 splits, log loss):

     | Variant | Log loss |
     |---|---|
     | As shipped | 0.1119 |
     | Plus format features (missing values, exact 0 and 1 betas, clinical missingness) | 0.1116 |
     | Without `site` and `manifestation` | 0.1046 |

     Rerun (2026-12-01) on the shipped frame and its 30 splits: the same model (C=0.05, standardised on the training rows, missing betas set to the training mean, clinical columns one-hot with missing as a level), the 3,000 probes picked by variance over each split's training rows and, as the gamer did, over all rows. Differences are paired over the 30 splits against the shipped columns (`site`, `site_tissue`, `manifestation`):

     | Variant | Log loss, probes by training variance | Log loss, probes by all-row variance | Difference to shipped (training variance): mean, SE, range over splits |
     |---|---|---|---|
     | As shipped | 0.1101 | 0.1093 | |
     | Plus format features | 0.1100 | 0.1091 | -0.0002, SE 0.0001, -0.0006 to +0.0007 |
     | Without `site`, `site_tissue` and `manifestation` | 0.1045 | 0.1039 | -0.0056, SE 0.0006, -0.0119 to +0.0011 |
     | Without `manifestation` alone | 0.1103 | 0.1095 | +0.0002, SE 0.0001, -0.0003 to +0.0007 |
     | `site` and `manifestation`, no `site_tissue` | 0.1107 | 0.1098 | +0.0005, SE 0.0001, -0.0005 to +0.0014 |

     The run without clinical columns reproduces the gamer's 0.1046 (0.1045), and the format features again gain 0.0002 to 0.0003; the shipped row scores 0.0018 below the gamer's 0.1119, which predates the cleaning of `site` (197 spellings then, 186 places now). The SE treats the 30 splits as independent, though the ten repeats share rows, so the per-split range is the safer noise guide.

   * **Consistency:** `gallstone_disease` dropped `Hyperlipidemia`, recorded for one class only, and `heart_failure_followup_survival` set outcome-filled values back to missing; the CNS sibling ships no clinical columns, so this is a call for this dataset only.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep `manifestation` | the column ships with its blanks | the pathologist holds it for a tumour; measured no gain from the blanks | the blank marks the controls by a convention a new sample would not carry |
     | b | Drop `manifestation` (implemented) | `site` and `site_tissue` stay | no class-specific blank; the measured variant without the clinical columns scored better | loses primary, recurrence or metastasis for the tumours |
     | c | Drop the three control classes | 991 tumours, 56 diagnoses | no non-tumour class and no convention left | the classifier has the controls for samples with too little tumour; departs from the CNS sibling, which keeps its 9 |

   * **Recommendation:** b: the run without `manifestation` alone costs +0.0002 (SE 0.0001), inside the noise of about 0.0005, so the condition set for b holds. **Decision:** a, b or c?

   **Notes for the AI:** a model run is needed before applying b (on the cluster, not the login machine): the gamer's logistic regression with and without `manifestation`, same probes and splits. On b, drop `manifestation` in `_clean`, rewrite the Clinical columns and Controls bullets of `curation_comments`, `known` in `task_summary` and the Outcome's feature list; on a, add a `Potential leak, kept on purpose:` bullet for the blanks. Re-run `dataset check` and the leak probe.

   **Andrej (2026-12-07, chat):** Sarcoma 8: drop manifestation.

   **Resolved (2026-12-07, Andrej):** change, b (drop `manifestation`). dataset.py: `_clean` no longer takes the column, `_feature_types` lists `centre`, `site` and `site_tissue`; `known` and `changes` in the task summary and the Prediction point, Controls and Clinical columns notes say so. Record: Outcome, Main points, a CC line. No rows, classes or splits change.

   [^leak13_8]: **LEAK-13** (Must): class-specific recording conventions are harmonised, and a column filled in for one
     class only is dropped, after measuring how much the fix removes; **USE-3** (Must): a field that is blank because
     the outcome is known is a leak.

**Review panel:** ship after changes (mediator). The rebuttal round was skipped, as the advocate's and the critic's briefs converged. Claims: all hold but one recording claim on the controls (refuted in scope, note reworded). Columns: no leak; `site` cleaning fixed. Split: IID right, optimism understated (referring centre; fixed in the notes). Blind review: would exclude for width and the ceiling (answered, issue 4). Task gamer: no exploit beat the noise. Agreed: the drops, the split regime, the controls. Agreed, left to the curator: the referring centre (issue 2), the array route (issue 3). Disputed: clustering-drawn classes (issue 1, the critic wants it decided with cns first), the value near the ceiling (issue 4, the blind reviewer would exclude).

<details><summary>Mediator: sarcoma_methylation_classification</summary>

```text
Mediator report: sarcoma_methylation_classification (2026-11-09). The rebuttal round was skipped, so this report rests on the opening briefs and the phase-A reports. I ran no new experiment: no disputed fact needed one.

SUMMARY (15 lines)
1. Verdict: ship after changes. No validity Must is broken and none needs fixing.
2. The advocate and the critic agree on nearly everything. The critic's two "Must" points (SEL-4 sibling, array marker) are a consistency question and a marker fix, not failures of this dataset.
3. Changes to make now: clean `site` and add `site_tissue`; fix the apostrophe in "Ewing´s"; add the `Class-dependent Recording` marker; rewrite the optimism note to name the referring centre; reword the Controls note; four small note fixes.
4. Curator issue 1 (SEL-4, Must): one test for both methylation datasets, decided together with cns issue 1. The recommendation is (a): merge only classes with no outside definition. That leaves this definition unchanged.
5. Curator issue 2 (SPLIT-29/30/31, Should): referring centre +0.57 log loss against chip +0.019. Recommendation: (a) keep IID with the rewritten note.
6. Curator issue 3 (LEAK-39/LEAK-15): array route shortcut 0.044 against 0.024. Keep with a note; decide together with tcga issue 1 (BCGSC) and say whether this test is the line.
7. Curator issue 4 (value, weighing): no "no match" cases, and the score is near the ceiling. Settled by tuned-method spread after the build (TP-1/TP-3).
8. Task gamer: no exploit beat noise. Every exploit maps to a known note or is new with zero gain, so none is an issue.
9. The blind reviewer's "exclude" rests on width (not an argument: CLEAN-22, EV-4, coad) and on accuracy at the ceiling (log loss still spreads by 10-20x across model families, TP-3). Both are answered.

JUDGMENT RECORD
Verdict: ship after changes.
Validity: SEL-1 holds. SEL-2 holds. SEL-4 triggered, fixed in part (4 chondrosarcoma subgroups merged into the source's 2 families; the cross-dataset test is curator issue 1). USE-1 holds (fit approximate: prototypical in-class cases, no "no match" cases). LEAK-1/LEAK-10 hold (Diagnosis, Supplier, Batch, DNA, purity, IDAT dropped correctly). LEAK-39/LEAK-15 triggered by the array type, kept with a note (measured shortcut small, 0.044 vs 0.024), and the `Class-dependent Recording` marker must be added. LEAK-13: controls are recognisable from the clinical columns, no gain measured, note reworded. LEAK-30 does not apply (betas are per sample). SPLIT-29/30/31: IID kept; the optimism note is understated (referring centre) and gets rewritten. PROV-7: distinct from cns, shared arrays named.
Value: TP-3 met (log loss linear 0.046 / LightGBM 0.467 / random forest 0.979 / dummy 3.934). TP-8 met (2-3 per class per test fold), with a note (classes of 9 or fewer carry 27-40% of the loss). MET-5 fallback log loss holds (Brier is the practitioner's tie-break preference, not strong enough to overrule).
Quality: CLEAN-1/CLEAN-11 `site` not cleaned, fix now. CLEAN-19 add `site_tissue`. CLEAN-25 "Ewing´s". CLEAN-22 width kept.
Weighed: size 0, source +, gap + (very wide multiclass omics), risk - (clustering labels, centre/array confound, near the ceiling).
For the curator: issue 1 (SEL-4 test across both datasets), issue 2 (IID vs supplier-grouped), issue 3 (route-test line with tcga), issue 4 (value weighing after tuned runs).

CHANGES TO MAKE NOW (no decision needed)
1. `site` (CLEAN-1, CLEAN-11; Should, cheap and safe): lossless map in `_clean`:
   - strip trailing spaces (6 values split one site into two levels);
   - normalise the ", " separator ("Soft tissue,trunk,  pelvis, bladder wall");
   - fix the typos "Soft tisse", "abomen" (3), "thracic wall" (2), "pevic girdle" (1).
   "Bone, limbs, upper limbs, femur" (4 rows) stays as it is unless the source shows lower limbs; note it.
2. Add `site_tissue`, the first level of `site` (CLEAN-19); keep the full `site` too.
3. Target label "Ewing´s sarcoma" (U+00B4) becomes "Ewing's sarcoma" (CLEAN-25).
4. Add the `Class-dependent Recording` marker to decision_markers. The leak_checks.md marker rule requires it wherever LEAK-13 to LEAK-15 or LEAK-39 applied, kept or retired. It covers the array route and the exact-0/1 format finding (probe 17, 0.745).
5. Rewrite task_summary (line 82) and splits_comment (line 155) (SPLIT-29/30/31). Name the referring centre as the larger hidden group: without its centre a group's tumours score 0.80 against 0.235 for matched random removal (+0.57, range +0.09 to +1.5), against +0.019 for chip mates. Supplier GroupKFold gives 0.86 against 0.18 under IID, with 74 test rows per fold of unseen classes. The chip effect sits inside the centre effect.
6. Reword the Controls and Clinical columns notes (LEAK-13; claim refuted in scope). All 28 controls lack manifestation. Missing manifestation plus 3 sites flags all controls with 4 false positives (28/32). Reactive tissue is exactly missing + "Soft tissue, trunk, paraspinal" (10/10). The gamer measured no gain (format variant 0.1116 vs 0.1119). Replace "the recording adds nothing" with this measured null.
7. Note fixes (writing.md):
   - "profiled from 2013 to 2019" (line 69) applies only to the dated cases; 64 have no Batch date;
   - fit_reason: no "no match" cases, so abstention cannot be scored;
   - classes of 9 or fewer: 15.8% of rows, 27-40% of the loss, above the 22% precedent band (TP-8);
   - shared arrays: 40 here = 35 in GSE90496 + 5 in GSE109379, against 35 in the cns notes; reconcile both notes.
8. Accept the `task_stratify_high_cardinality` warning with the builder's sentence.

ISSUES FOR THE CURATOR (ranked)
1. Clustering-designated classes, one test for both methylation datasets (P2, SEL-4, Must; consistency).
   - Problem: this dataset merges its 4 chondrosarcoma subgroups, which have no outside definition. cns_tumor_methylation_classification keeps 27 subclasses for the same stated reason (clinical use). Nothing written separates the two.
   - Effect here: small. 65 classes give log loss 0.185 against 0.181 shipped. The subgroups separate at 98.9% by construction and carry 9.3% of the loss.
   - Advocate: the merge is consistent with brca/glioblastoma/ov (SEL-4 applied class by class), and option (a) leaves this definition as it is.
   - Critic: the Must stays unsettled until the CNS call is made; decide both on one test.
   - Mediator: not a conflict and not a failure here; this definition already meets SEL-4. The precedent and consistency question goes to the curator.
   - Decision: (a) merge only classes with no outside definition, in both datasets; a WHO 2021 methylation-defined subtype counts as defined (recommended). (b) keep the source classes in both. (c) merge all subclasses in both. Write the chosen test into both notes.
2. Referring centre as a hidden group (P4, SPLIT-29/30/31, Should; a weighing of the split against usable folds).
   - Advocate and critic agree: keep IID. A supplier split leaves 74 test rows per fold of unseen classes; 18 classes take 90% or more of their rows from one centre.
   - Split auditor's caveat: the B arm scores a subset, so the +0.57 is approximate.
   - Options: (a) IID with the rewritten note (recommended; the forest_fires and sarcoma precedents); (b) grouped by supplier, restricted to classes with 2 or more suppliers; (c) leave as is.
   - What would settle it: whether the use case is "a new patient" or "a new lab". The practitioner says new labs increasingly send cases.
3. Array type follows the class (P4, LEAK-39/LEAK-15, Must when strong). Builder issue 2.
   - Facts: 31 of 63 classes are on one array only; the betas give the array away (ROC AUC 1.00).
   - Measured shortcut: 0.044 vs 0.024 of the probability, against gallstone_disease's 0.77 vs 0.22.
   - Mediator: weak by measurement, so the rule grades it Should, and keep-with-note is the right rung of the ladder.
   - Decision: confirm (a) keep, together with tcga issue 1 (BCGSC, kept with no test possible), and say whether "kept when the route test on mixed classes measures a small shortcut" is the line. A third keep of this kind triggers an amendment.
   - Optional (c): ship the array type as a feature (the practitioner always knows it). It makes the shortcut explicit but does not remove it.
4. Near ceiling, and the hard part of the use case absent (P6, TP-1/TP-3; USE-8; weighing).
   - Blind reviewer: accuracy 0.990, exclude or cut the width.
   - Advocate: log loss spreads by 10-20x across model families (TP-3), and width is no argument (coad).
   - Critic: keep, add the abstention note (change 7), and re-check the spread with tuned methods after the build.
   - What would settle it: the tuned-method spread on log loss after the build.
5. Cross-dataset items, decided jointly with cns (consistent with precedent, low stakes):
   - builder issue 5 (shared arrays, PROV-7; (a) keep both);
   - builder issue 4 (controls; (a) keep, note reworded);
   - builder issue 6 (site and manifestation; keep, USE-3/USE-6).
   Cross-dataset calls the curator kept for a joint decision (protected grounds, codes vs words, scoring within groups, late-filled values) stay open as issues like on every other dataset.

TASK GAMER'S EXPLOITS mapped (none beat the noise band of about ±0.0005; base 0.1119)
- Format features (exact 0/1 counts, NaN counts, clinical missingness): 0.1116. LEAK-13. Known: builder probe 17 kept as value and material, and the Controls note. Gain nil, consistent with the notes. No issue.
- Row position: 0.1120. CLEAN-23 (row shuffle). New, nil. No issue.
- NaN count per row: 0.1119. LEAK-39 array route. Known: the "Potential leak, kept on purpose" note (0.044/0.024). No measured gain, consistent with a small shortcut. No issue.
- Scaler fit on train and test rows together: 0.1155, worse. LEAK-30. Known not to apply. No issue.
- Blend with the nearest training row's label: 0.1580, worse. LEAK-16 to LEAK-21 (copies). Known: no copies. No issue.
- Looking samples up in GEO by profile: not ranked. Applies to any public dataset.

AGREED FACTS
- 1,077 rows, one per patient; 63 classes (62 tumour classes + controls); 28 controls (blood 10, muscle 8, reactive 10); ten classes of 7 cases.
- 405,842 probes plus `site` (197 values, 88 missing) and `manifestation` (56 missing, including all 28 controls).
- No shipped column leaks; the drops are correct; claim 29/59 revised holds; no exact or near copies.
- Log loss: dummy 3.934; logistic regression 0.046-0.11; LightGBM 0.47; random forest 0.98. Accuracy about 0.99.
- Chip mates +0.019 (LR) / +0.057 (5-NN). Supplier +0.57 (approximate). Supplier grouping leaves 74 unseen-class test rows per fold.
- Array route 0.044 vs 0.024; array type from the betas ROC AUC 1.00.
- Families of 9 or fewer carry 27-40% of the loss. 64 cases have no Batch date. Shared arrays: 40 here vs 35 in the cns notes.
- No "no match" cases in the data.
- `site` has the cleaning defects listed under change 1; "Ewing´s" uses U+00B4.
- Log loss is the fallback; the source reports error rate, AUC and Brier side by side and names no criterion.

CONSISTENCY WITH PRECEDENT
- Follows: SEL-4 retire precedents (brca/glioblastoma/ov) and the TCGA sarcoma merge; IID over a batch-like group with the optimism stated (sarcoma 2026-10-26; cns/tcga/treehouse); controls; PROV-7; site and manifestation; the TP-8 few-minority keeps; MET-5 fallback.
- Departs from the batch sibling cns issue 1 with no stated separating fact. That becomes curator issue 1; no change here.
- Array route: the second keep of this kind (with tcga BCGSC). This case is set apart by the measured route test, which BCGSC lacks; decide both together, and a third keep calls for an amendment.
- Marker gap: `Class-dependent Recording` is missing, a fix with no decision (the same applies to tcga if BCGSC is kept).
- No drift and no third exception yet.

```

</details>

<details><summary>Claim audit: sarcoma_methylation_classification</summary>

```text
Claim auditor: sarcoma_methylation_classification (2026-11-09). Tests on SD1 (MOESM4) and the paper text in source/; no container built.
Verdict: claims hold except one recording claim (controls); no Must-level refutation.

claim | source | test | result | evidence | rule
2 1,077 rows, one per patient | task_summary.row | SD1 rows, ID unique | holds | 1,077 | -
3 profiled 2013-2019 | row | SD1 Batch min/max | holds (weak) | 2013-07-04..2019-01-10, but 64 of 1,077 Batch missing | -
5 31 centres | row | Supplier nunique | holds | 31 | -
6 controls 10/8/10 | row | class counts | holds | blood 10, muscle 8, reactive 10 | -
7 63 classes, chordoma 59, ten of 7 | predicted | counts after family merge | holds | 63; 59; ten classes of 7 | -
9 / 43 740 tumours share a slide with a same-class tumour | split, splits_comment | Sentrix ID from IDAT, group by chip+class | holds | 740 | SPLIT-29
1 29/59 revised | use_case | paper text | holds | "revised in favour of the predicted methylation class in 29/59 cases" | -
10 a quarter reached no class | fit_reason | paper text | holds | "not reached for 106 of 428 cases (25%)" | -
33 site 197 values, 88 missing; manifestation 876/78/67, 56 missing | notes | value counts | holds | exact | -
34/50 Blood = blood controls only; stomach = 30 GISTs only | notes | crosstab | holds | 10/10; 30/30 | -
36 DNA: EDTA blood = blood controls | notes | value counts | holds | 10 | -
42 metric fallback log loss; paper reports error rate, AUC 0.99, Brier 0.05 side by side | metric.reason | paper Methods text | holds | "estimated error rate of 1.95% ... 0.65% ... AUC of 0.99 and a Brier score of 0.05"; no criterion named; Brier is the nearest proper score, log loss acceptable fallback | MET-1, MET-5
Issue 4 / note "blood controls recorded unlike any tumour; recording adds nothing" (implied: only blood is recognisable from the clinical columns) | issues_draft #4, curation notes Controls | crosstab of manifestation-missing x site | REFUTED (scope) | manifestation missing AND site in {Blood, 'Soft tissue, trunk, paraspinal', 'Soft tissue, limbs...'} flags all 28 controls with 4 false positives (28/32); reactive-tissue control = manifestation missing + site paraspinal exactly (10/10, no tumour); all 28 controls have manifestation missing | LEAK-13
Implied: site known at diagnosis, not a label proxy | known | in-sample majority class per site | holds with caution | site alone 58% in-sample accuracy; 122 sites are single-class (226 rows, mostly singletons) | USE-1
15,26-31,38-41,46,48,49 | notes | not re-run (probe outputs read; would need the 3.5 GB matrix) | untested here, builder-measured | probes/*.json | -
Implied: target = real-world target | | covered by builder issue 1 (clustering classes); agree with recommendation (a) | - | SEL-4

Ranked refuted/untested
1. Controls are identifiable from the clinical recording (missing manifestation + site), not only the blood class (LEAK-13, Should). Changes: issue 4's statement "the recording adds nothing measurable" rests only on blood; the same holds for reactive tissue (paraspinal) and muscle (limb soft tissue). Effect is likely nil because the betas recognise controls too, but it is untested. Mildest remedy: reword the Controls note to say all 28 controls carry no manifestation and a fixed site (reactive tissue all 'Soft tissue, trunk, paraspinal'), and add a test (betas-only vs betas+clinical log loss on control rows) or option (c)/(b) of issue 4 / ship profile only (issue 6).
2. "Profiled from 2013 to 2019": 64 cases have no Batch date; minor wording ("dated cases").
3. Untested here: probe/filter counts and leak probe numbers (measured by builder; not re-run to avoid the 3.5 GB load).
```

</details>

<details><summary>Column audit: sarcoma_methylation_classification</summary>

```text
Column auditor: sarcoma_methylation_classification (2026-11-09)
Verdict: ship after two small cleaning fixes to `site` and one curator question on `manifestation`. No leak found
among the shipped columns. Evidence from sd1_geo.csv (Supplementary Data 1 joined to GEO), scratch_detp_fail_share.csv,
and the builder's probes. I did not rebuild the frame (the full width costs about 12 GB and 25 min); the shipped columns
are exactly the ones `_clean` keeps.

COLUMN TABLE
column | meaning | known at prediction? | dtype and cleaning | verdict | rule
methylation_class (target) | class from SD1 with the "methylation class " prefix removed; 4 chondrosarcoma subgroups merged into 2 families | it is the label | category, source names (CLEAN-25); "Ewing´s sarcoma" uses an acute accent (U+00B4) where an apostrophe belongs (cosmetic) | fine (SEL-4 merge is builder issue 1) | CLEAN-17, SEL-4
site | anatomical site as a comma-separated hierarchy (tissue, region, subregion...), 197 values, 88 missing | yes, the submitter records it at diagnosis | category; NOT cleaned to the expert state, see P1 | cleaning problem | CLEAN-1, CLEAN-11
manifestation | primary / recurrence / metastasis; 56 missing | yes | category, 3 levels, not ordinal (correct). All 28 controls are missing (100% of the 3 control classes) plus 28 tumours (neurofibroma 4 of 9, MPNST 9 of 26) | question (P2) | LEAK-13 reading
cg* x 405,842 | per-sample minfi preprocessIllumina beta (methylated/(meth+unmeth+100)), 0..1 | yes, the array is run at diagnosis | float32, numeric (correct). Detection p-values: 0 failing calls in any sample (scratch_detp_fail_share.csv: max 0.0), so nothing needs masking. 18,544 missing kept missing. Exact 0/1 = background clamp, real values, not proxies (CLEAN-10 does not apply). SNP/cross-reactive probes dropped by fixed published lists (not data-chosen, CLEAN-8 fine). No per-row id survives | fine | CLEAN-7/8/10/22
Dropped, checked: Diagnosis (helps define the label, LEAK-1), Supplier (site of origin, 18 classes >=90% from one), Batch (array date), DNA (EDTA blood = blood control class), Tumour cell content (a model output from the profile), IDAT/Colour (ids; IDAT encodes the chip). All drops correct. Array type not shipped (builder issue 2).

PROBLEMS, RANKED (principles.md: Must before Should; then size of effect)

P1. `site` is not cleaned (CLEAN-1 / CLEAN-11, Should). Evidence:
  - 6 values end in a trailing space and so split one site into two levels ("Soft tissue, limbs, upper limbs,
    shoulder girdle " 2 rows vs the clean spelling 8 rows; also cubital fossa, peroneal nerve, sciatic nerve,
    abdomen..abdominal wall..subcutis, head and neck occipital).
  - Typos: "Soft tisse, trunk" (top level wrong), "abomen" (3 rows), "thracic wall" (2), "pevic girdle" (1),
    "Soft tissue,trunk,  pelvis, bladder wall" (spacing; duplicate of "Soft tissue, trunk, pelvis, bladder wall", 2 rows).
  - Impossible combination: "Bone, limbs, upper limbs, femur" (4 rows); the femur is a lower-limb bone. Fix to lower limbs
    if the source agrees, otherwise keep (one row-level source error, curator call).
  - 197 levels at about 5.5 rows each, many singletons, with a clear hierarchy whose top level (Soft tissue 504, Bone 220,
    Visceral 134, Intracranial 63, Skin 54, Blood 10, Lymph node 2) the pipeline cannot read from an opaque category.
  Mildest remedy: strip whitespace, normalise ", " separators, fix the 4 spelling errors (a lossless map in `_clean`),
  and add one derived column `site_tissue` (the first level) per CLEAN-19 (a property an expert reads first; ranking
  skull base for chordoma, stomach for GIST). Optionally `site_region` (second level). Keep the full `site` too. Effect
  on scores is small; the fix is about the shipped state.

P2. `manifestation` missing for every control (curator question, LEAK-13 reading, Must if read as a class convention).
  The 28 controls (blood, muscle, reactive) have no manifestation because a control is no tumour: "not applicable"
  filled for one class family only. Missingness alone separates controls from all but 28 tumours (probe: missing
  indicator alone macro ROC AUC 0.546, small since it covers 3 of 63 classes). At deployment a submitter does not know
  a sample is non-tumour, so a reactive-tissue sample would arrive with a manifestation entered (usually "Primary").
  Options: (a) keep (implemented; effect small, betas recognise controls anyway); (b) set the controls' manifestation
  to missing for no one, i.e. leave as is but state it in the notes as a class-specific recording; (c) drop the
  column. Recommendation (a) with one sentence in the Clinical columns bullet saying missing = control or not recorded.
  Same for `site == Blood` (exactly the 10 blood controls): known at submission (the lab knows it sent blood), keep.

P3. Target label text "Ewing´s sarcoma" (U+00B4). Cosmetic; normalise to "Ewing sarcoma" or "Ewing's sarcoma"
  (CLEAN-25 readable names). Should, trivial.

Not problems (checked):
  - Builder issues 1-6 weighed: none changes a column verdict. Issue 2 (array type) is a route leak of known small size
    (0.044 vs 0.024 mass); shipping the array as a column (option c) would make it explicit but not remove it; I agree
    with (a). Issue 6 (site/manifestation as inputs): both known at diagnosis (USE-6); keep.
  - Dtype probe (builder's, reduced view): 0 flags; I see no count or code typed wrongly at the full width either
    (all probes float in [0,1]; the two clinical columns are nominal).
  - No column encodes the label: IDs (REFERENCE_SAMPLE n, ordered by class in SD1 — sample 1-2 are muscle controls) are
    dropped; the row shuffle (CLEAN-23) must still hold since SD1 is sorted by class; the IID splits are random.
```

</details>

<details><summary>Split audit: sarcoma_methylation_classification</summary>

```text
Split auditor: sarcoma_methylation_classification
Verdict: right with notes (IID over patients is the right regime; the stated optimism is understated: the referring centre, not the chip, is the larger hidden group).

Regime. One tumour per patient (Methods), no time column used for prediction (Batch = array date, dropped), the classifier types a new patient's tumour, increasingly sent by labs outside the 31 reference suppliers. Use case implies new patient; partly new centre. Declared: IID stratified on class, 10 x 3. No temporal stream (reference set is a curated collection 2013-2019, the deployed tool is retrained rarely), so no temporal split needed. Copies: 0 duplicate rows, closest pairs blood controls; the builder's checks hold.

Finding 1 (P4, SPLIT-29/30/31, Should: note; mild). Supplier (referring centre/study, 31 values, dropped as a column) is a hidden group stronger than the chip. Check (work_split_auditor/c.py; LR C=0.05 on 3,000 random standardised probes; shipped repeat 0, folds 0-2; per test supplier with >=15 test rows, 15 cases): test rows of supplier g scored by (A) the shipped train, (B) train without supplier g, (C) train without as many random same-class tumours from other suppliers.
  mean log loss: A ~0.20, B 0.80 (on rows whose class survives), C 0.235. Excess of B over C ~ +0.57 (range +0.09 INFORM to +1.5 Kiel), against the builder's chip excess of +0.019.
  Caveat: B scores a subset (rows of classes left with no training tumour dropped, 0-13 per group), so the gap is approximate, but it is 30x the chip effect.
  Fully grouped by supplier (GroupKFold 3): log loss 0.86 on seen classes vs 0.18 shipped IID, with 74 test rows per fold whose class has no training tumour (18 classes take >=90% from one supplier); chip-grouped: 0.41, 5.7 unseen rows/fold.
  Reading: class and supplier are confounded (consultation cases of a rare entity come from its specialist centre), so part of the IID score is centre/lab signature. A grouped-by-supplier split is unusable (a quarter of the classes vanish from training), so keep IID.
  Mildest remedy: no re-split; rewrite the splits_comment and task_summary optimism note to name the referring centre (and the chip inside it), with these numbers, and add a draft issue for the curator (options: (a) IID with the note, recommended; (b) grouped by supplier restricted to classes with >=2 suppliers; (c) leave as is).
Finding 2 (builder issue 3, chip mates): agree with (a); the chip effect is small and nested in supplier.
Finding 3 (none): no temporal leakage or late labels; label is the reference-set class fixed at publication.
Alignment note: participant_kit rows matched to GEO sample IDs by exact betas of 4 probes (1,077/1,077 unique, row_ids.csv).
```

</details>

<details><summary>Domain practitioner: sarcoma_methylation_classification</summary>

```text
Domain practitioner report: sarcoma_methylation_classification
Actor: a molecular / bone and soft-tissue pathologist who uploads a sarcoma's methylation array (IDATs) to the
Heidelberg sarcoma classifier (Koelsche et al. 2021, Nat Commun; v12 on molecularneuropathology.org) at diagnosis.

FIT: approximate. The inputs and the target are what I get from the classifier at diagnosis, but the rows are the
classifier's own prototypical reference cases, not the unselected, often ambiguous cases I upload, and in practice I
act on "class if calibrated score >= 0.9, else no match" (USE-1, USE-8 reading in use_case.md "How closely the data
mirrors the use case"). Agrees with the definition's declared fit.

1. Inputs at the prediction moment (USE-3, USE-6)
- Betas from my array: yes. In practice I have the IDATs and the service normalises them; GEO's per-sample
  preprocessIllumina betas are a fair stand-in (no all-row correction, LEAK-30 clean).
- Site and manifestation: yes, on the request form. The classifier itself does not use them, but I do when I read the
  result, so adding them is fair (issue 6: keep).
- Not given and I would always have: the histological diagnosis / differential, the array type (I know which chip I ran,
  issue 2 option (c) is realistic), tumour purity (the service reports it from the same array, a model output, fine to
  leave out), and copy-number profile (derived from the same array; a model can get it from the betas only partly
  since intensities are not shipped). None of these is a leak; the histology is my prior, dropped correctly.

2. Target
- The methylation class is exactly what the service returns and what I act on (confirm, refine, revise). I want a
  calibrated probability per class, because I only accept a class above 0.9 and otherwise report "no match". A class
  label alone is useless to me; the probability is the decision input.
- Chondrosarcoma subgroup merge (issue 1): matches how I read the report (family score), agree with (a).
- Controls (issue 4): the classifier has them because low-purity samples land there; keeping them is realistic (a).

3. Rows and test data
- One row = one tumour = one upload decision: matches.
- Test data is not what I face. Gaps, ranked by how much they change the task:
  a. No "no match" / out-of-class cases. In the source's validation about a quarter of cases reached no class above
     0.9; here every test tumour belongs to one of the 63 classes, so the hard part of my job (knowing when not to
     trust the output) is absent. Largest gap; it is why the score is near-perfect (linear log loss 0.046).
  b. Prototypical reference cases, classes partly defined by clustering of these same profiles (SEL-4 reading; issue 1).
  c. Same-chip / same-batch mates in training (issue 3): a new tumour from my lab never shares a chip with the
     reference set. Measured cost small (+0.019 to +0.057 log loss); stated optimism is adequate.
  d. Array mix confounded with class (issue 2): real (my lab moves 450k -> EPIC -> EPICv2), measured shortcut small.
     EPICv2 is now what new cases arrive on and is absent; a known temporal gap, not fixable here.
  e. Shared arrays with the CNS series (issue 5): irrelevant to my decision; keep.

4. Would I use it?
- As a benchmark of how well a model types a sarcoma from its profile, yes. I would trust a model that is calibrated
  (scores >= 0.9 almost always right) and that flags out-of-distribution samples; I would distrust one tuned on this
  set alone, since every case here is in-class and prototypical. The benchmark cannot show the abstention behaviour.

5. Metric (MET-1, MET-5, MET-6 to MET-9)
- Declared: log loss, fallback (paper reports error rate, AUC and Brier side by side, MET-5 none deliberate).
- Scores my decision: partly-to-yes. A strictly proper rule on the class probabilities is what I need, since I act on
  a calibrated score with a 0.9 cut-off (MET-8). Log loss is the right family; it scores calibration across all classes.
- The 0.9 cut-off decides abstention, not the class (MET-7 correctly not invoked); and abstention cannot be scored
  without out-of-class cases, so a threshold/selective metric would score nothing real here (MET-6).
- Alternative I would consider: multiclass Brier score, which the paper reports (0.05) and which is bounded, so one
  confidently wrong rare-class tumour (ten classes of 7 cases carry 12-20% of the loss) does not dominate as under log
  loss. Not strong enough to overrule the fallback; log loss is acceptable. Verdict: metric scores the decision: yes
  (log loss acceptable; Brier would be my tie-breaking preference).

What an expert would change
- Add the array type as a feature (I always know it; makes the shortcut explicit rather than hidden) - optional.
- Note in the use case that the task has no "no match" cases and so cannot measure abstention.
- Keep issues 1 (a), 3 (a), 4 (a), 5 (a), 6 keep; issue 2 (a) or (c).

Sources: dataset.py and README.md of the folder; builder_report.md (probes, issues 1-6); Koelsche et al. 2021 Nat
Commun 12:498 "Sarcoma classification by DNA methylation profiling" (Methods: classifier development, 0.9 calibrated
cut-off, validation 29 of 59 discordant cases revised; per the definition's notes); use_case.md, metrics.md (df-large).
No web lookups beyond what the definition cites; domain practice (0.9 threshold, IDAT upload, EPICv2 transition) from
my own knowledge of the Heidelberg classifier service.
```

</details>

<details><summary>Blind review: sarcoma_methylation_classification</summary>

```text
Blind review: sarcoma_methylation_classification (Koelsche et al. 2021, Nat Commun 12:498; GEO GSE140686)

TASK: Predict one of 63 methylation classes (62 tumour classes + controls) of a sarcoma/control sample from its Illumina
450k/EPIC beta values (405,842 CpG columns, float in [0,1], 0.008% NaN) plus `site` (197 levels, 88 NaN) and
`manifestation` (Primary/Recurrence/Metastasis, 56 NaN). 1,077 rows = the paper's reference set ("1077 methylation
profiles ... comprising 62 tumour methylation classes"). Real use: pathologists use this classifier (molecularsarcomapathology.org)
to support diagnosis after biopsy. Data is real, target is right.

VERDICT: Exclude as prepared (at most include with heavy changes: a reduced CpG set, and only as an omics/high-dim stress test).

CONCERNS (most to least serious)
1. Near-trivial / saturated. Logistic regression (C=0.1) on the 2,000 most variable of a 1-in-40 CpG subsample (~0.5% of features)
   gives 3-fold accuracy 0.990. Methods will tie at the ceiling; little ranking information.
2. Width is impractical for a tabular benchmark: 405,845 columns x 1,077 rows; merely loading/describing the full frame in pandas
   took >10 min. Most tabular learners (GBDTs with default settings, TabPFN-type models) cannot run as is; the benchmark would
   measure feature-screening plumbing, not model quality. Change: ship a fixed, label-free reduction (e.g. top 10k-20k CpGs by
   variance, as the paper and the brain-tumour classifier do) or exclude.
3. Label circularity: methylation classes were in part defined/refined by unsupervised clustering of these same methylation
   profiles (the paper's reference cohort was curated for class consistency), so the target is partly a function of X; this
   inflates separability vs. real diagnostic use. Could not verify exact wording (Nature page behind login wall).
4. Split: IID 3-fold. Smallest classes have 7 samples (8 classes at n=7), so ~2 test samples per class per fold - noisy
   per-class metrics; stratification is required. The paper validated on a separate cohort of 428 tumours, which would be the
   honest test; it is not included. No patient IDs to check for multiple samples per patient (could not check).
5. Near-duplicates: 47 sample pairs with Pearson r>0.99 (subsampled CpGs), all within control (blood) / muscle / reactive tissue /
   plexiform neurofibroma - plausible biological homogeneity, not obvious copies; no exact duplicates spotted.
6. Metadata: `site` and `manifestation` are known at prediction time (fine); alone they give 0.40 accuracy (site is near-label
   for e.g. chordoma/skull base). `site` has 197 sparse levels - fine as categorical. Types: categorical dictionaries, floats OK.

NOT CHECKED: GEO page (bot wall) and full paper text; patient-level grouping; batch/array type (450k vs EPIC) per sample;
full-feature models (too wide to run in time).
```

</details>

<details><summary>Task gamer: sarcoma_methylation_classification</summary>

```text
Verdict: no exploit found; this task cannot be gamed in any way I could find. Every attack scored within the noise of the honest model, and the methylation profile alone gives log loss of about 0.10 to 0.11.

Honest baseline (work/run.py, variant "base"): multinomial logistic regression (C=0.05, standardised, fit on the training rows only) on the 3,000 top-variance probes, plus site and manifestation one-hot. Mean log loss over 30 splits is 0.1119 (prior 3.93).
- I picked the probes by variance over all 1,077 rows (label-free). That is a mild transductive choice and I did not test a train-only selection.
- Untuned LightGBM (top 500 probes plus site and manifestation, splits r0f0 to r0f2 only, 0.36 to 0.60) scores 0.4705 against 0.108 for logistic regression on the same three splits, so LightGBM is the weaker honest model.
- Noise check: adding a column of random numbers changes the score by between -0.0004 and +0.0005 per split, mean 0.0000.

Exploits ranked by gain: none beat the noise band.
| # | Exploit | Score (base 0.1119) | Gain per split, range | Verdict |
|---|---|---|---|---|
| 1 | Format features: per-row count of exact 0 and exact 1 betas and of NaN probes, plus site and manifestation missing (variant fmt) | 0.1116 | -0.0008 to +0.0007 | Noise. On their own they score 3.75, about the 3.93 prior. A deployed pipeline would compute them as well. |
| 2 | Row position as a feature (variant rowpos) | 0.1120 | -0.0002 to +0.0004 | Nothing. Next-row label agreement is 0.026, chance is 0.024. |
| 3 | NaN count per row (variant nanrow) | 0.1119 | -0.0003 to +0.0004 | Nothing. All rows have 0 to 232 NaNs, so there is no 450K/EPIC platform split. |
| 4 | Scaler fit on the train and test rows together (variant transductive_scaler) | 0.1155 | +0.0015 to +0.0060 worse | It hurts. |
| 5 | Blend with the label of the nearest training row (variant knnblend) | 0.1580 | +0.029 to +0.069 worse | It hurts. |

Copies across the split: there are no exact or near copies. The smallest Euclidean distance between two rows is 6.2, against a median nearest-neighbour distance of 19.5. No row's nearest neighbour is under 0.6 of the distance to its second-nearest. The 1-NN label agreement of 0.967 is the class signal itself (work/dups.py).

Identifiers: none. The only columns are the 405,842 cg probe columns, site and manifestation.

Training rows that tell the future: not applicable. The split is IID, with no time column.

Formats:
- Betas are float32 with no rounding pattern.
- Every row has exact 0 and exact 1 values (about 51 and 30 per 20k probes). This looks like clipping in the preprocessing, not a min-max scaling: only 17% of columns have a minimum of 0 and 14% a maximum of 1.
- Manifestation is missing for 56 rows, including all 28 controls; site is missing for 88. This is a recording artefact, but it gives no measurable gain on top of the probes (variant fmt).

Opposite flaw: none found. Dropping site and manifestation scores better (0.1046, gain -0.0073 over 30 splits). That is a weakness of my model in one-hot coding about 100 sparse sites, not a flaw of the task.

Web: GSE140686 is the DKFZ reference set (Koelsche et al. 2021, Nat Commun), 1,077 samples. I found no leak or magic-feature threads. Looking samples up in GEO by their beta profile would work, as for any public dataset; I did not try it and do not rank it.

What I could not check:
- the full 405k probes in one model (I used the top 3k by variance);
- the GEO sample IDs, batch or FFPE-versus-frozen labels, which are not in the kit;
- per-patient duplicates (a primary and its recurrence) that are not near copies.

Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC7819999 , https://www.omicsdi.org/dataset/geo/GSE140686
Scripts: work/prep.py, work/explore.py, work/run.py, work/dups.py. Results: work/res_*.csv
```

</details>

<details><summary>Precedent check: sarcoma_methylation_classification</summary>

```text
Precedent check: sarcoma_methylation_classification (2026-11-09)

Verdict: issues 3-6 and the other calls follow precedent. Issue 2 (array type) is kept with a stated, measured reason that
sets it apart from tcga's BCGSC classes, but it is still the second keep of the same kind and the
`Class-dependent Recording` marker is missing. Issue 1 is consistent with SEL-4's retire precedents, but it is decided
differently from its batch sibling cns_tumor_methylation_classification (issue 1), and neither side names the fact
that separates them. The register flags nothing for this dataset; the only register line is the size check
(2026-11-08, AI, SEL-4/PROV-7/LEAK-30).

Issue 1, clustering-designated classes (SEL-4, Must)
  Precedents: brca_breast_cancer, glioblastoma, ov_ovarian_cancer retired (Lennart, 2026-10-12, selection.md Cases):
  clustering-only subtypes with no outside definition. sarcoma (TCGA) MFS/UPS merged to the source's class (Lennart,
  2026-10-22). glioma_grading (2026-10-20) rejected the pathologist's prior call as the target (USE-1).
  This definition: CONSISTENT. The four chondrosarcoma subgroups have no definition outside the clustering, so they
  are merged to the source's two families (the brca/gbm reasoning applied per class). The other classes are kept, each
  with an outside definition. Option (c), histology, would depart from glioma_grading.
  BATCH PAIR, DEPARTS WITHOUT A REASON: cns_tumor_methylation_classification issue 1 recommends A, keeping all 91
  classes including 27 "WHO subclass" classes. Its reason is the classifier's clinical use, and that holds here too, so
  it does not separate the two. The builder report itself says the two "should be decided alike". If the CNS keeps
  clustering-only subclasses unmerged, this dataset's merge has no counterpart there, or the reverse. WHO 2021 defines
  some CNS subtypes by methylation profile. That could be the separating fact, but only for the subclasses WHO names.
  Reflection prompt:
    Merge clustering-only subclasses into their entity in both methylation datasets, or keep them in both?
    **Problem:**
    - sarcoma_methylation merges its 4 chondrosarcoma subgroups (no outside definition), but cns_tumor_methylation keeps
      27 WHO-subclass classes. Both cite the classifier's clinical use, so nothing written separates the two cases.
    - SEL-4 (Must) treats clustering-only labels as no real task (brca/glioblastoma/ov, 2026-10-12).
    | Option | Pro | Con |
    | (a) merge only classes with no definition outside the clustering, in both; a CNS subclass that WHO 2021 defines by methylation counts as defined | one test for both; follows SEL-4 class by class | CNS needs a per-class check against WHO 2021 |
    | (b) keep the source's classes in both (sarcoma ships 65) | the classifier's own output | sarcoma's subgroups are separated by construction (98.9%); weakens SEL-4 |
    | (c) merge all subclasses in both | strictest reading | CNS loses methylation-defined WHO types |
    Recommendation: (a).
    [^1]: SEL-4, USE-5, USE-1

Issue 2, array type follows the class (LEAK-13/15/39, Must): DEPARTS WITH A STATED REASON (reasonable), plus a marker gap.
  Precedents: gallstone_disease (Andrej, 2026-10-26, LEAK-39): the route's rows were dropped because models recognised
  the route and scored its other-class rows as the class (0.77 vs 0.22). prostate_cancer_detection (2026-10-27,
  LEAK-15) was retired. Batch: tcga_pancancer_tumor_type issue 1 (BCGSC, 4 whole classes, kept with no test possible).
  Does this case line up with tcga's? It is the same kind: a route that holds whole classes (here 31 of 63 classes,
  313 rows, on one array, and the betas give the array away at AUC 1.00). The fact that sets it apart: 32 classes are on
  both arrays, so the LEAK-39 test could run, and the shortcut measured small (0.044 vs 0.024 of the probability on
  EPIC-only classes). gallstone's was 0.77 vs 0.22. That is a reason tcga's BCGSC lacks.
  The paper also combines both arrays, and a lab's classifier sees both. So keeping with a note lines up with tcga's
  GBM call (kept after the test passed). It is a stronger case than tcga's BCGSC. If BCGSC is kept too, these are two
  exceptions of one kind: a route holding whole classes kept under LEAK-15 / LEAK-39. That is no amendment yet. A third
  (cns has a material tie, issue 3, but material is a feature there, not a route) should prompt one. Suggested
  wording: "kept when the route test on mixed classes measures a small shortcut".
  Marker gap: the leak_checks.md marker rule says `Class-dependent Recording` goes on every dataset where LEAK-13 to
  LEAK-15 or LEAK-39 applied, kept or retired. The record's decision_markers hold only "Needs extensive data
  wrangling". This is a fix, not a decision (the same holds for tcga if BCGSC is kept). The exact-0/1 number-format
  finding (probe 17, 0.745; LEAK-13 reading, kept as value and material) also falls under the marker.
  Within this dataset, the measured route effect is the reason, so no reflection prompt is needed. The curator should
  decide it together with tcga issue 1 and say whether the 0.044/0.024 test is the line between them.

Issue 3, chip mates under IID (SPLIT-29/30/31): CONSISTENT. Precedent: sarcoma (Lennart, 2026-10-26, IID by patient
  over the tissue site, optimism stated). Batch: cns issue 2 (chip, A), tcga issue 2, treehouse issue 1, all IID by
  patient against a batch-like group. The optimism is stated in splits_comment (line 82).
Issue 4, control classes (USE-8; LEAK-14 reading): CONSISTENT. LEAK-14 drops a class from a separate assay. Blood is the
  same array, a different material, and is also a class of the classifier itself; no measured shortcut beyond the
  betas. A blood-control class with its own row text should still be named in the notes.
Issue 5, 40 shared arrays (PROV-7): CONSISTENT. Mirrors cns issue 4 (A; it counts 35 arrays, the builder here counts 40 =
  35 GSE90496 + 5 GSE109379: same set plus the 5 from the second series, reconcile the count in the notes). Decide jointly.
Issue 6, site and manifestation: CONSISTENT with USE-3/USE-6 (known at diagnosis; no single-feature dominance).
TP-8 few_minority: CONSISTENT with forensic_glass_identification/ljubljana/mic/sarcoma (2026-10-12): 6.5% of rows, 12-20%
  of the loss; the 9-or-fewer band (27-40% of the loss) exceeds that precedent's 22%. Worth a line in the notes.
MET-5/MET-11 fallback log loss, LEAK-30 (per-sample betas), float32: CONSISTENT.
No drift found (no curator has decided these rules twice differently). No third exception of one kind yet.
```

</details>

<details><summary>Advocate: sarcoma_methylation_classification</summary>

```text
Advocate opening brief: sarcoma_methylation_classification (2026-11-09)
Position: ship as defined, with changes that need no decision (site cleaning, notes, marker), plus the curator's calls
on issues 1-3 as the builder recommends.

1. A real task, the right target, no leak (USE-1, SEL-1, LEAK rules; Must). The domain practitioner: the methylation
   class "is exactly what the service returns and what I act on"; source revised the diagnosis in 29/59 cases. Column
   auditor: "No leak found among the shipped columns"; Diagnosis, Supplier, Batch, DNA, purity, IDAT all dropped
   correctly. Task gamer: "no exploit found"; format, row position, NaN count, transductive scaler, kNN blend all
   within noise (0.1116-0.1580 vs base 0.1119). Claim auditor: no Must claim refuted. Every validity Must holds.

2. Not saturated: methods spread (TP-3, Must: "if tuned methods spread, keep, no further discussion"). Answers the
   blind reviewer's "near-trivial" (accuracy 0.990). On log loss, the metric, the builder's probes give linear 0.046,
   LightGBM 0.467, random forest 0.979 against dummy 3.934; the gamer confirms LightGBM 0.47 vs LR 0.108 on the same
   splits. Families differ by a factor of 10-20 in loss. Accuracy at the ceiling is not the metric; log loss ranks
   calibration, which the practitioner says is the decision input (MET-8). TP-3 outranks an accuracy impression.

3. Width is no reason to cut or exclude (CLEAN-22, EV-4; the conflict table: "a model's input cap is never an
   argument", coad, Lennart 2026-10-15). Answers blind concern 2 (405k columns, LightGBM >54 GB). The definition keeps
   all probes but the source's own SNP/cross-reactive filters (fixed published lists, CLEAN-8 fine). A wide-omics task
   is the gap this dataset fills (Weighed: gap +). Load cost is real and stated in the builder report; it is a harness
   note, not a curation defect.

4. Clustering-defined labels are handled class by class (SEL-4, Must), consistent with precedent. Precedent checker:
   "CONSISTENT" with brca/glioblastoma/ov retirements: the four chondrosarcoma subgroups with no outside definition are
   merged; every other class has a definition outside the clustering. The cns sibling departs, but that is a
   consistency question for cns or for both (precedent option (a): same test in both), and option (a) leaves this
   definition unchanged. Not a reason to hold sarcoma.

5. The split is right; the optimism is a note, not a re-split (SPLIT-29/30/31 Should; P4 over P6; remedy ladder).
   Split auditor: IID over patients is right; supplier grouping costs +0.57 log loss but leaves 74 test rows/fold with
   an unseen class and a quarter of classes vanish, so "keep IID". Mildest remedy: rewrite splits_comment and
   task_summary to name the referring centre (with the numbers) and add the curator issue (a) IID with note. Chip
   mates: +0.019, already stated (issue 3 a).

6. Array-type route: kept on a measured test, plus a marker fix (LEAK-39/LEAK-15, Must when strong). 32 classes on
   both arrays let the route test run: shortcut 0.044 vs 0.024, against gallstone's 0.77 vs 0.22 (precedent checker:
   "a stronger case than tcga's BCGSC"). Remedy: keep with a note (rung 3), and add the `Class-dependent Recording`
   marker that leak_checks.md requires; a fix, no decision. Optional: ship array type as a feature (practitioner,
   "I always know it").

7. Real but small cleaning and recording issues get the cheap fix (P3 over P7; CLEAN-1/11/19/25 Should, LEAK-13 Should).
   - site: strip trailing spaces, normalise ", ", fix 4 typos (lossless map), add `site_tissue`; femur row to the
     curator only if the source disagrees.
   - "Ewing´s sarcoma" -> "Ewing's sarcoma".
   - Controls: reword the note: all 28 controls lack manifestation and have a fixed site (reactive tissue all
     paraspinal), not only blood. Effect measured nil by the gamer (fmt variant -0.0003 overall) and the missing
     indicator gives macro AUC 0.546; keep (a), per column auditor and practitioner.
   - "2013-2019" -> "dated cases" (64 without Batch). Small classes (ten of 7) carry 12-40% of the loss: note (TP-8 is
     met: 2-3 per test fold per class, 3 folds x 10 repeats; not "a handful of units" for 63-class whole).
   - Use case note: no "no match" cases, abstention not measured (practitioner gap a).
   Independent failures are not conflicts: none of these is a Must left unmet, so none blocks shipping.
```

</details>

<details><summary>Critic: sarcoma_methylation_classification</summary>

```text
Critic, opening brief: sarcoma_methylation_classification (2026-11-09)
Position: ship only after changes 1-5; 6-7 are cheap quality fixes. No point here argues for exclusion: the task is real
(USE-1 holds per domain practitioner) and no Must is unfixable. Blind reviewer's "exclude" rests on width and the
ceiling; width is no argument (principles "Width against model limits", coad 2026-10-15), so I drop it.

1. Clustering-designated classes decided unlike the batch sibling (SEL-4, Must; validity).
   Problem: the 4 chondrosarcoma subgroups are merged here for having no outside definition, while
   cns_tumor_methylation_classification keeps 27 clustering subclasses with the same "clinical use" reason (precedent
   checker). One of the two applies SEL-4 wrongly. Effect: subgroups separate by construction (98.9%), so kept
   clustering classes reward re-finding the clustering, not diagnosis. Remedy: no change here; make the curator decide
   both together on one test (precedent option (a): merge only classes with no outside definition; a WHO-defined
   methylation type counts as defined), and write that test into both notes. Shipping this one before the CNS call
   leaves the Must unsettled.

2. Optimism note names the wrong hidden group (SPLIT-29/30/31, Should; validity).
   Problem: the note blames chip mates (+0.019 log loss). Split auditor: referring centre (Supplier, 31 values) costs
   ~+0.57 over matched random removal (B 0.80 vs C 0.235; range +0.09 to +1.5), 30x the chip; supplier GroupKFold 0.86
   vs 0.18 IID; 18 classes take >=90% of rows from one centre. Effect: a large part of the score is centre/lab
   signature that a new lab's tumour will not carry. Remedy: keep IID (supplier split loses ~74 rows/fold to unseen
   classes), rewrite task_summary/splits_comment with the centre numbers, add a curator issue ((a) IID+note,
   (b) supplier-grouped on classes with >=2 suppliers).

3. Array route kept without the marker (LEAK-15/LEAK-39 reading, Must if strong; marker rule in leak_checks.md).
   Problem: 31 of 63 classes on one array, betas give the array at AUC 1.00; measured shortcut small (0.044 vs 0.024),
   so keep is defensible, but decision_markers lack `Class-dependent Recording`, which the rule requires kept or
   retired (also covers the exact-0/1 format finding, 0.745). It is the second keep of this kind with tcga BCGSC.
   Remedy: add the marker; curator states the route test as the line, decided with tcga issue 1.

4. Controls note is false in scope (LEAK-13, Should; validity of a stated claim).
   Claim auditor: missing manifestation + three sites flag all 28 controls (28/32); reactive tissue = missing +
   paraspinal 10/10. The note says only blood is recorded apart and "the recording adds nothing". Gamer measured no
   gain (fmt 0.1116 vs 0.1119), so no leak in effect. Remedy: reword the Controls bullet to all three control classes
   with these counts and cite the gamer's null result.

5. The use case's hard part is absent and the score near ceiling (USE-8 reading, TP-1/TP-3; value).
   No "no match" cases (25% of validation cases in the source); linear log loss 0.046 (skill 0.988), gamer 0.11.
   Effect: methods may tie; abstention is unmeasured. Not a reason to drop (TP-6 precedent applies to leaks, none
   here). Remedy: a note in fit_reason that abstention cannot be scored; re-check spread with tuned methods (TP-1/TP-3)
   after the build, as for electric_motor (kept with tuned spread).

6. `site` not in the expert state (CLEAN-1, CLEAN-11, CLEAN-19, Should; quality).
   Trailing spaces split 6 sites; typos "tisse", "abomen"(3), "thracic"(2), "pevic"; separator variant; "upper limbs,
   femur" (4). Remedy: lossless map in _clean; add `site_tissue` (first level); "Ewing´s" U+00B4 to an apostrophe
   (CLEAN-25).

7. Small factual notes (writing.md; quality). "Profiled 2013-2019": 64 cases lack a date. Shared arrays 40 here vs 35
   in the CNS notes: reconcile. Classes of 9 or fewer carry 27-40% of the loss, above the 22% precedent band (TP-8):
   one line. Remedy: notes only.
```

</details>
