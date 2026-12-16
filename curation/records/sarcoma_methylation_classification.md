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
- Grouped (NON-IID)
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

CC (2026-12-13, Andrej): the floor of seven tumours a diagnosis keeps the source's own floor for a class, recorded as an exception to the rule on short classes (the scored diagnoses of 7 to 9 tumours carry 40.4% of the log loss on 11.9% of the scored tumours), as a rare entity is what the use case sends; with it, the held-out centre sets are searched again so that a tumour is scored only where its diagnosis keeps five training tumours in that split: 711 scored of 1,019 (141 to 145 per set, 308 never tested), against 863 with 163 below five before (review issue 9, reply a).

CC (2026-12-13, Andrej): `site` and `site_tissue` are missing for the 10 blood controls, whose `Blood` level is their class and no other case's, the reason the definition gives for dropping `DNA` (review issue 11, change, b).

CC (2026-12-13, Andrej): the 4 femurs and the thigh listed under the upper limbs are missing, not read as lower limbs, as the cleaning rule asks for an impossible value and the sender's slip is not resolved; the two site synonyms are merged with them (review issue 12, reply b).

CC (2026-12-14, Andrej): the 72 tumours named recurrences stay, with `cns_tumor_methylation_classification`'s 87: no leak shows, so the test "drop if there is a leak and keep if otherwise" gives keep (review issue 10, b). No data change; the Rows note of the definition carries the finding.

CC (2026-12-14, Andrej): the third review round's text repairs, applied to the definition and the record: twenty-five repairs, four of them correcting statements that are false of the data that ships; no row, feature, fold or metric changes, and no build.

CC (2026-12-15, Andrej): review issue 13 now decides both methylation datasets, `cns_tumor_methylation_classification`'s issue 17 having been merged into it, so the short-class rule's test is filed one way across the pair instead of answered twice. No data, split or metric change.
CC (2026-12-16, Andrej): review issues 13, 14 and 15 decided, all as implemented. 13 (b): the keep of the short diagnoses stays a recorded exception to the short-class rule, restated on the shipped sets (31 of the 711 scored tumours, 4.4%, carrying 16.3% of the best family's log loss, 9.2% of a linear model's and 6.5% of a random forest's), with the fact it rests on named as the use case rather than the share, which is inside the rule's kept band; the rule's Cases table gains a row of kind `exception` for this dataset and `cns_tumor_methylation_classification`, which the merged item decides too. 14 (a): `DNA` stays dropped, on the cohort tie (70 of the 84 frozen cases from one trial cohort, 12 more from one centre, 44 of the 84 rhabdomyosarcomas against 6.6% of all rows), with the `EDTA blood` level and the disagreement with GEO as secondary. 15 (a): the chordoma class keeps the source's value with the clinical reading as a clause. No data, split or metric change.
**Assessment (AI, 2026-12-14):** review panel (full): ship after the text is repaired (twenty-five text repairs, four of them correcting statements that are false of the data that ships; no row, feature, fold or metric changes, and no build); disputed: TP-8 (the re-measured share reads the rule's test as passing at 16.3% of the best family's loss on 4.4% of the scored tumours, while the record carries an exception recorded on figures from the retired sets; it becomes issue 13), LEAK-13 (`material` dropped on the reason this record overturned for `site` five days earlier, with nothing measuring what the drop removes and the sibling shipping the column; it becomes issue 14), USE-5 (the chordoma class value, which the source's own class table reads as a different entity; it becomes issue 15), LEAK-30 (the reading that GEO's matrices carry the paper's cohort-wide `removeBatchEffect`, refuted against the per-sample processing field and the probe arithmetic) and EV-7/EV-8 (four statements measured on the sets retired on 2026-12-13, restated on the shipped ones); for the curator: issues 13-15.

## Review

**Outcome:** added. The DKFZ reference set of the sarcoma methylation classifier (Koelsche et al. 2021, GEO GSE140686): 1,019 of its 1,077 tumours, one per patient, 405,842 CpG beta values plus the site and its tissue (`manifestation` dropped, issue 8, b); the target is the diagnosis (59: 56 tumour types and 3 control tissues), not the methylation class (issue 1, e); referring centres held out in five fixed sets, one repeat of five splits (issue 2, d), searched again on 2026-12-13 so that a tumour is scored only where its diagnosis keeps five training tumours in that split (issue 9, a: 711 of the 1,019 scored), log loss as the fallback metric. The panel's changes are made (`site` cleaned and `site_tissue` added, the Ewing's apostrophe, the `Class-dependent Recording` marker, the referring centre named in the task summary and the split notes, the notes on controls, dates, abstention, small classes and shared arrays). No container is built yet: very wide frames hit pyarrow's read limit, a build blocker, fixed in the package before the build. Kept with no issue: the 40 arrays shared with `cns_tumor_methylation_classification` and the three control classes, as in the CNS sibling. `site` and `site_tissue` stay on this dataset's own measurement — `site_tissue` lowers a logistic regression's log loss by 0.0103 (SE 0.0019) while its blank flag adds +0.0005 (SE 0.0006) — where the sibling's clinical columns helped only through blanks that carry the diagnosis. `dataset check` on the centre split: 0 errors and 0 warnings; `groups_test_groups_few` (3 to 9 centres per test fold since the sets of 2026-12-13) is accepted (issue 5, A), and `task_stratify_high_cardinality`, which the check no longer raises when the stratification column is the target, lost its acceptance. The array route is kept and measured on the centre sets (issue 3, a); the value ships with no re-check (issue 4, b). Two more checks, duplicates and pure feature values, were skipped for width (`dataset_duplicates_skipped`, `dataset_pure_feature_value_skipped`) and run by hand on the 1,019 shipped rows and all 405,844 feature columns with nothing found: 0 duplicate columns (exact and at four decimals), 0 duplicate rows, 0 pure feature values. The places that cannot be (`Bone, limbs, upper limbs, femur`, 4 rows, and `Soft tissue, limbs, upper limbs, thigh`, 1) and the blood controls' `Blood` site are missing (issues 12 and 11); two site synonyms are merged. The 72 tumours the source names as recurrences stay (issue 10), with the finding and the reason in the Rows note. A third panel (2026-12-14) found no validity failure and changed only text — twenty-five repairs, four of them correcting statements that are false of the data that ships — and leaves three questions open: the exception recorded against the short-class rule, on figures from the sets retired on 2026-12-13 (issue 13), `material`, dropped on the reason this record overturned for `site` (issue 14), and the chordoma class value, which two rounds read opposite ways (issue 15).

**Main points:** Issues 1 to 8 are resolved (2026-12-03 to 2026-12-09): the diagnosis as target (1 e), five fixed sets of referring centres held out (2 d, with 6 c), both arrays kept with the marker (3 a), shipped with no re-check (4 b), the two check warnings accepted (5 A), `Selection Bias` (7 b), `manifestation` dropped (8 b). Second round (2026-12-13): the floor of seven kept as the source's own, with the centre sets searched again for five training tumours per tested diagnosis (9, reply a), the blood controls' site (11, b) and the five impossible sites (12, reply b) set to missing. The 72 tumours named recurrences stay (10, b, 2026-12-14, with `cns_tumor_methylation_classification`): no test information reaches training through them and the source leaves the label's timing unstated. Third round (2026-12-14, for Andrej): issues 13, 14 and 15 (the recorded exception to the short-class rule, `material`'s stated reason, the chordoma class value), with twenty-five text repairs applied and no row, feature, fold or metric change.

**Record judgment:** valid. A diagnostic classifier in routine use, from a Nature Communications paper and its GEO deposit; one tumour per patient, a label not drawn from the features (since 2026-12-03), and since 2026-12-04 a split that holds out the referring centre, which shows in the profile within a diagnosis. The record carries `Class-dependent Recording` for the array type, which follows the diagnosis (33 of 59 on one array) but gave a small shortcut under random folds.

**Value and quality:** on the centre sets of 2026-12-13 (task probe, 10,000 probes, 5 splits, 711 scored tumours, log loss) the model families spread widely: selected linear 0.126, linear 0.282, LightGBM 0.351, random forest 1.255, dummy 3.986; the best against the random forest +0.282 skill (paired SE 0.025), as wide a spread as the sets of 2026-12-04 gave on their 863 (0.310 to 1.582, +0.292, paired SE 0.023), and wider than random folds (0.108, 0.127, 0.334, 0.976, 3.834). The best family reaches 97% of the possible skill, against 93% on the earlier sets: the tumours no longer scored are those whose diagnosis had one to four training tumours left, which were the hard ones (issue 4). `site` is cleaned to the expert state. Weighed: source +, gap + (very wide multiclass omics), risk − (array tied to the diagnosis, 156 tumours never tested, reference cases resolved by work-up).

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

   **Note (AI, 2026-12-13):** on the centre sets searched again for issue 9 the table reads selected linear 0.126, linear 0.282, LightGBM 0.351, random forest 1.255, dummy 3.986 over the 711 scored tumours, the best against the random forest +0.282 skill (paired SE 0.025). The spread stays as wide as the one b was decided on, and the probe still flags the task as solved, so b holds; the score sits nearer the ceiling because the tumours left unscored are those whose diagnosis kept one to four training tumours.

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

   **Note (2026-12-13):** `task_stratify_high_cardinality` no longer fires at all: the check stopped warning about many values when the stratification column is the target. Its entry therefore left `accepted_check_warnings`, which the check reports as an acceptance that never applies. `groups_test_groups_few` stays, now worded "3 to 9" centres per test side, as the sets of 2026-12-13 give. The check reads 0 errors, 0 warnings, 2 info (the two width skips).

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

   **Note (2026-12-13):** the leaf named in that line was replaced on 2026-12-09 by the split tree's place-set leaf (`L-PLACE.sets`), which the definition carries; the departure row is gone with it.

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

9. **Keep the floor of 7 tumours per diagnosis, score only the diagnoses of 10 or more, or raise the floor to 10?**

   * **Problem:**
     - On the shipped centre sets the 13 tested diagnoses of 7 to 9 tumours are 11.9% of the scored rows and carry 40.4% of the best model family's log loss, about three and a half times their share, while the rule for rare classes keeps a class whose rows carry about their share[^tp8_9].
     - Training without the 23 diagnoses of 7 to 9 tumours lowers the log loss of the other diagnoses (partly because fewer classes share the probability), so they do not help the rest of the task.
     - The floor of 7 is the source's minimum for a methylation cluster, carried over to the diagnosis without this measurement.
   * **Reopens:** issue 1, settled by Andrej on 2026-12-03 as option e, which kept the diagnoses of 7 or more tumours; the floor itself was never argued.
   * **Background:**
     - The task holds 23 diagnoses of 7 to 9 tumours (183 tumours); 10 of them come from a single centre and so are never tested under the centre split; the other 13 are scored, on 103 tested tumours.
     - The definition says the share "is not re-measured on the diagnosis"; the first panel measured 27% to 40% on the methylation classes under random folds.
   * **Effect on the task:** the 103 tumours of the 13 diagnoses score a mean log loss of 1.06 against 0.21 for the rest, so a few confident errors on them move a model's rank; under b or c the score rests on the 760 tumours of diagnoses with 10 or more.
   * **Experiments:** log loss, lower is better; selected linear is the task probe's best family, LR a logistic regression with C 0.05, both on 10,000 random probes and the five shipped centre sets.

     | Measurement | Recorded | Second round | Source |
     |---|---|---|---|
     | Loss share of the diagnoses of 7 to 9 tumours, selected linear | not measured on the diagnosis | 40.4% on 11.9% of the scored rows | definition; devil's advocate |
     | Same, LR | not measured | 36.7% (17% to 49% per set) | precedent checker |
     | Mean log loss of those rows / the rest, selected linear | not measured | 1.06 / 0.21 | devil's advocate, mediator |

     Training with all diagnoses against training without the 23 diagnoses of 7 to 9 tumours, scored on the 760 tested tumours of the diagnoses of 10 or more (mediator):

     | Model | Trained on all | Trained without them | Difference (SE over rows; over the 5 sets) | Sets where it gets worse |
     |---|---|---|---|---|
     | Selected linear | 0.212 | 0.162 | −0.050 (0.012; 0.021) | 1 of 5 (+0.008) |
     | LR | 0.454 | 0.334 | −0.120 (0.010; 0.027) | 0 of 5 |

     Part of the fall is mechanical (fewer classes to spread probability over); it shows that the 7 to 9 diagnoses do not help the others, not that they are noise. What each option scores and leaves untested (mediator, from the shipped splits):

     | Option | Tumours in the task | Diagnoses trained | Diagnoses scored | Scored tumours | Never tested |
     |---|---|---|---|---|---|
     | a: floor 7 (implemented) | 1,019 | 59 | 42 | 863 | 156 (15%) |
     | b: floor 10 | 836 | 36 | 29 | 760 | 76 (9%) |
     | c: train all, score the diagnoses of 10 or more | 1,019 | 59 | 29 | 760 | 259 (25%): the 156 and the 103 tested tumours of the 7 to 9 diagnoses |

   * **Consistency:** `treehouse_pediatric_tumor_type` set a floor of 10 on the same measurement and on the second fact found here, that lower floors raise the common classes' log loss[^th_9]; `cns_tumor_methylation_classification` keeps its source's 8 without measuring the share, so it is no counter-precedent on the facts; the rule's retired and kept cases are in the footnote[^tp8_9].
   * **Panel:** the devil's advocate found it (b or c); the advocate held a, or c, and conceded c over b if training without the diagnoses left the others flat, which it did not; the critic held c; the mediator recommends c.
   * **Reflection:** evidence missing: the share was not measured on the diagnosis, and the source's floor for a cluster was read as a floor for a scored class.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the floor of 7 (implemented) | 59 diagnoses, 863 scored tumours | all rows; the source's floor | 40% of the score on 12% of the rows; no fact sets it apart from treehouse |
     | b | Floor of 10, as treehouse | 836 tumours, 36 diagnoses; 760 scored | follows treehouse; fewest never tested (76) | loses 23 diagnoses, the rare entities where methylation helps most |
     | c | Train all, score only the diagnoses of 10 or more | the 183 tumours train in every split and are never tested; 760 scored | the rows stay; the model keeps all 59 diagnoses as candidates, as deployed; the score loses the concentration | never tested rises from 156 to 259 (25%), the harder rows; a floor for scoring only has no precedent |

     Effort: c changes `_make_splits` only; b changes `_clean`; both recount the notes and the task summary.

   * **Recommendation:** c: it scores the same 760 tumours as b and keeps the rare diagnoses as the alternatives a sender's tumour competes with, which b removes; b if you want treehouse's mechanism exactly. Recount after issue 10, which moves six diagnoses down. **Decision:** a, b or c?

   **Notes for the AI:** on c, keep the rows and keep diagnoses under 10 out of every test side in `_make_splits` (assert that they train in every split), state 259 never tested in "Not tested" and `fit_reason`, and accept the larger `splits_rows_never_tested`. On b, filter diagnoses with fewer than 10 tumours in `_clean`, recount the classes in `task_summary` and the notes. Either way re-run `dataset check` and the task probe. With issue 10 a, the counts change: dedifferentiated liposarcoma 9 to 4, clear cell sarcoma 7 to 6, myxofibrosarcoma 7 to 6, mesenchymal chondrosarcoma 9 to 7, Kaposi sarcoma 8 to 7, pleomorphic dermal sarcoma 9 to 8; under a floor of 7 three diagnoses (16 tumours) leave, under 10 the set below the floor is 23 diagnoses and 172 tumours of 947. Recount after both decisions.

   [^tp8_9]: **TP-8** (Must; narrows TP-5): a short class in a multiclass task is a question about that class; `Too Small`
     applies when the short classes carry a large share of the score (alvin: 51-54% of a window's log loss); a rare class
     of the source's own labels whose rows carry about their share of the loss stays (mic: 0.7% of the test rows, 4.8% of
     the log loss). Kept cases (2026-10-12): 4.8% to 22% of a random forest's log loss.
   [^th_9]: `treehouse_pediatric_tumor_type`, issue 10 A (Andrej, 2026-12-09): a floor of 10 donors, as the diagnoses
     below it carried 22% to 62% of a linear model's log loss on 4% to 19% of the tested rows, and lower floors raise
     the common classes' log loss.

   **Andrej (2026-12-12, ok):** The source itself defines a floor and we follow it. Rare classes are part of the use case and that getting them right is harder is part of the use case.

   **Answer (AI, 2026-12-12):** a consistency check before applying.
   * The rule on short classes in a multiclass task keeps a class whose rows carry about their share of the score; the kept cases stop at 22% of the loss. Here the 13 tested diagnoses of 7 to 9 tumours carry 40.4% of the log loss on 11.9% of the scored rows, and treehouse's floor of 10 (its issue 10, 2026-12-09) was set on that measurement.
   * Today on cns (issue 13 c) you took tested rows whose diagnosis has fewer than 5 training samples as measuring "a training side starved by the split". This dataset's centre sets were searched on cns's old criterion (one training tumour per tested diagnosis), so its 7-to-9 diagnoses very likely meet the same starvation in some sets.
   * The source's floor sets this dataset apart from treehouse, which has none; it does not answer the starvation.

     | | Option | Pro | Con |
     |---|---|---|---|
     | a | Floor 7 as yours (the source's floor, recorded as an exception with that fact), and cns 13 c's criterion: the centre sets searched again so every tested diagnosis keeps 5 training tumours (implemented) | your reason and your cns call, together | a set search and rebuild; more rows never tested |
     | b | Floor 7 as marked, recorded as an exception with the source's floor | no data change | 40% of the score on 12% of the rows; cns and this dataset differ on the training minimum |
     | c | Train all, score only the diagnoses of 10 or more (the issue's recommendation) | the concentration leaves the score | departs from the source's floor |

   * Recommendation: a. Decision: a, b or c?

   **Resolved (2026-12-13, Andrej):** reply a. The floor of seven tumours a diagnosis stays, the source's own floor for a class ("at least seven cases were required for defining a methylation class"), recorded in the target note as an exception to the rule on short classes together with the fact that carries it: a rare entity is what the use case sends to such a classifier, and that it is harder to get right is part of the use case. The measurement stands as the issue states it (the 13 scored diagnoses of 7 to 9 tumours carried 40.4% of the log loss on 11.9% of the scored tumours).

   The centre sets are searched again under `cns_tumor_methylation_classification` issue 13 c's criterion: `MIN_TRAIN_PER_DX = 5` in dataset.py, and `_make_splits` scores a tumour only where its diagnosis keeps five or more training tumours in that split, which it asserts. The search (400,000 random assignments of the 29 centres to five sets, the best 30 improved by moving one centre at a time, ranked by scored tumours, then by equal set sizes, no set under 33) gives the `CENTRE_SETS` that ship: 711 scored tumours (145, 142, 142, 141 and 141; 24, 21, 23, 19 and 24 of the 59 diagnoses), the most any assignment can score under the minimum, whatever the number of sets (a tumour is scorable only where its diagnosis has five tumours from centres other than its own: 711 do), the same 42 diagnoses scored as before, and 308 never tested (the 156 of the 17 diagnoses one centre sent alone, and 152 whose diagnosis keeps fewer than five training tumours while their centre is out), accepted in `splits_rows_never_tested`. The sets shipped until today scored 863 tumours, 163 of them below the minimum and 79 on a single training tumour.

   | Split | Scored tumours | Log loss | Accuracy |
   |---|---|---|---|
   | Sets of 2026-12-04 | 863 | 0.649 | 83.2% |
   | Sets of 2026-12-04, on the 711 the new sets score | 711 | 0.317 | 94.5% |
   | New sets (minimum 5) | 711 | 0.307 | 94.7% |
   | Random folds, 3 seeds, on the same 711 | 711 | 0.094 | 98.5% |

   Logistic regression, C=0.05, 10,000 random probes. What the old sets measured beyond the new ones was the starved training sides, not the centre: on the tumours both score the two give 0.317 and 0.307, while the centre shift stays (0.307 against 0.094 under random folds). The splits comment, the task summary, the accepted warnings, the time basis and the array-route numbers are rewritten on the new sets. A later drop of the 72 recurrences (issue 10) would send the sets back to the search.

10. **Keep or drop the 72 tumours the source names as recurrences?**

    * **Problem:**
      - Supplementary Data 1 marks 72 of the 1,019 shipped tumours (70 of them scored) as `Manifestation` = Recurrence: the specimen was taken when the disease came back, not at the first operation.
      - Two questions were mixed in this issue before, and both are answered below: whether these rows carry test information into training, and whether the diagnosis was already known when the array was run, which is what the rule on labels known in advance asks[^sel7_10].
      - No column links a recurrence to an earlier specimen, and the source names no patient twice.
    * **Does keeping them let test information into training? No.**
      - The source says every row is a different patient: "All samples of the reference and validation set are from individual/different patients" (Methods). So a recurrence's own primary is not in the data.
      - Measured on the shipped arrays (20,000 random probes, all pairs of the 1,019 tumours): the 25 closest pairs are all pairs of controls (blood 0.992 to 0.996 Pearson, muscle 0.993). The closest pair holding a recurrence is 0.979, two dedifferentiated liposarcomas from different centres, which is the band same-diagnosis tumours reach. No recurrence has a partner at 0.99 or above in another centre set.
      - Both specimens of one patient would in any case reach the data through one referring centre, and a centre is held out whole, so such a pair would train together or be scored together.
    * **Was the diagnosis already known when the array was run? The source does not show it.**
      - The rule drops a named group when the source shows that its label may already be known, and its specimen-typing sentence keeps a later specimen unless the source shows that the label was carried from the earlier specimen, or that treatment between the two changes what the features measure.
      - Supplementary Data 1 records no earlier diagnosis and no treatment, and the recurrences score like the primaries of their diagnosis (-0.118 log loss, SE 0.079, selected linear), so no treatment effect shows in the features.
      - What the source does show points the other way: its own validation series is "mostly representing relapsed and refractory" tumours, and 29 of the 59 discrepant diagnoses there were revised, so typing a relapse is a use the source makes of such specimens.
    * **Effect on the task:** keeping them leaves 70 scored tumours whose diagnosis a pathologist may have had on file. Dropping them removes 72 rows, shrinks six diagnoses, takes three of them under the floor of 7, and sends issue 9's centre sets back to the search; the other tumours then score 0.013 to 0.020 log loss worse.
    * **Experiments:**

      | Measurement | Value | Source |
      |---|---|---|
      | Closest pair of tumours holding a recurrence (20,000 probes, Pearson) | 0.979, two centres, same diagnosis | this round |
      | Closest pairs overall | controls only, 0.992 to 0.996 | this round |
      | Recurrences with a partner at 0.99 or above in another centre set | 0 | this round |
      | Recurrences against the primaries of their diagnosis, selected linear | -0.118 (SE 0.079) | devil's advocate |
      | The other test tumours when the recurrences leave training, selected linear / LR | +0.013 (SE 0.009) / +0.020 (SE 0.007) | devil's advocate |

    * **Consistency:** `treehouse_pediatric_tumor_type` dropped 228 later samples and pheochromocytoma_paraganglioma_metastasis 221 recurrent patients; in both the source dates the specimens of one patient, which this source does not[^th_10]. `cns_tumor_methylation_classification` asks the same of its 87 recurrences (its issue 14) and keeps its 20 metastases (its issue 15, your decision of 2026-12-14, "no leak ... re-checked").
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | b | Keep all 72 (implemented), with the two findings written into the notes | rows unchanged; the notes record that every row is a different patient, that no close pair crosses the centre sets, and that the source leaves the label's timing unstated | no test information reaches training; the rule as written keeps them; the source itself types relapses | a specimen whose diagnosis a pathologist may have had on file is scored |
      | a | Drop all 72 | 947 tumours; six diagnoses shrink, three fall under 7; the centre sets are searched again | reads "may already be known" strictly | the other tumours score 0.013 to 0.020 worse; no row is shown to have had a known label |

    * **Recommendation:** b. Your test was "drop if there is a leak, keep otherwise", and there is none: different patients, no close pair across the sets, and a centre held out whole. The rule's own question is not answered against the rows either. **Decision:** b or a?

    **Notes for the AI:** on b, add to the label note of `curation_comments`: the 72 recurrences stay, every row is a different patient (the Methods line), the closest pair holding a recurrence is 0.979 against 0.992 to 0.996 for the control pairs, and the source leaves the label's timing unstated; a CC line; no data change. On a, drop the rows whose `Manifestation` starts with "Recurr" in `_clean` before the floor, re-run issue 9's set search, recount the diagnoses and the notes, rebuild and re-run `dataset check` and the probes.

    [^sel7_10]: **SEL-7** (Must; narrows SEL-3; amended 2026-11-29, Lennart): a label already known when the features are
      recorded is predicted by nobody; when the features are dated per row and the source shows that, for a group of rows
      it names, the label may already be known (patients who come back with a recurrence), that group is dropped and the
      rest kept; when the source leaves the label's timing unstated, the rule does not apply. Its specimen-typing
      sentence: in a task that names the type of a specimen from its own measurement, a later specimen of the same
      patient is not such a group by itself, since the type is set again on the specimen profiled.
    [^th_10]: `treehouse_pediatric_tumor_type`, issue 9 d (2026-12-04): the 228 named later samples dropped.
      pheochromocytoma_paraganglioma_metastasis (2026-11-29, Lennart): the 221 patients who came in with a recurrence or
      a new tumour dropped.

    **Andrej (2026-12-12, change):** Option a: Drop all 72.

    **Andrej (2026-12-13, change):** Is this a leak pf test information into train? If not, we keep, otherwise drop

    **Andrej (2026-12-14, change):** I am completely confused. Rewrite the issue from scratch under the given rules.

    **Answer (AI, 2026-12-14):** rewritten above, from the rules and the measurements: the two questions are separated, the options are b (keep) and a (drop), and the recommendation is b. Your earlier marks stay above as they were made.

    **Andrej (2026-12-14, ok):** as implemented, the 72 stay (with `cns_tumor_methylation_classification` issue 14).

    **Resolved (2026-12-14, Andrej):** b, the 72 tumours named recurrences stay, no data change. No leak shows under your test: every row is a different patient ("All samples of the reference and validation set are from individual/different patients", Methods), the closest pair holding a recurrence correlates 0.979 against 0.992 to 0.996 for the control pairs, no recurrence has a partner at 0.99 or above in another centre set, and a centre is held out whole. The rule's own question is unanswered against the rows: the source records no earlier diagnosis and no treatment, and the recurrences score like the primaries of their diagnosis (-0.118 log loss, SE 0.079). The Rows note of `curation_comments` now carries the finding and the reason; the centre sets of issue 9 stand, as no row leaves. A CC line in the record.


11. **Blank `site` and `site_tissue` for the 10 blood controls, whose `Blood` level is the class?**

    * **Problem:**
      - `site` reads `Blood` (and `site_tissue` `Blood`) for exactly the 10 blood controls and for no other row, so the column names the class.
      - The definition dropped `DNA` because its `EDTA blood` is the blood-control class[^leak13_11]; `site` carries the same fact and ships.
    * **Background:** 87 tumours already have no site, so a blank flags nothing by itself; the reactive-tissue controls' site (`Soft tissue, trunk, paraspinal`) is shared with 13 tumours, so it is no flag.
    * **Effect on the task:** small: the betas recognise blood (the ten most similar pairs of tumours in the data are all pairs of blood controls), so a model hardly needs the site to find them; the level is a sender's specimen type that equals the class, not a place a tumour grew.
    * **Experiments:** `site_tissue` lowers a logistic regression's log loss by 0.0103 (SE 0.0019) on the centre sets, and its blank flag adds nothing (+0.0005, SE 0.0006; precedent checker); that gain includes the `Blood` level, and the variant with the level blanked was not run.
    * **Consistency:** follows this definition's own `DNA` drop; `cns_tumor_methylation_classification` dropped its location, which helped only through its blanks.
    * **Panel:** the column auditor found it and recommends blanking; the critic, the advocate and the devil's advocate agree; the mediator lists it as a change that needs no decision; it comes here because it changes 10 feature values.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | a | Keep `Blood` (implemented until 2026-12-13) | as shipped | no change | a column that names one class ships, against the reason given for `DNA` |
      | b | Blank `site` and `site_tissue` for the 10 blood controls (implemented) | 10 values set to missing; no row lost | the same reason as the `DNA` drop applied to the column that carries the same fact | none measured |
      | c | Drop the 10 blood controls | 1,009 tumours, 58 diagnoses | no blood draw in a sarcoma task | departs from the CNS sibling, which keeps its controls; the classifier has the controls for samples with little tumour |

    * **Recommendation:** b: it applies the reason the definition already gives for `DNA` and costs no row. **Decision:** a, b or c?

    **Notes for the AI:** on b, set `site` and `site_tissue` to missing where the diagnosis is the blood control in `_clean`, add a sentence beside the `DNA` reason in the Controls and Clinical columns notes, re-run `dataset check` and the leak probe; a CC line. On c, drop the class in `_clean` and recount.

    **Resolved (2026-12-13, Andrej):** change, b. `site` and `site_tissue` are missing for the 10 blood controls (`BLOOD_CONTROL` in `_clean`): their `Blood` level is the class and no other case carries it, the same reason the definition gives for dropping `DNA`, and 87 tumours have no site anyway, so the blank flags nothing. The Controls note says so beside the `DNA` reason, with the measured gain of the column (`site_tissue` −0.0103, SE 0.0019; its blank flag +0.0005, SE 0.0006). No row, class or split changes.

    [^leak13_11]: **LEAK-13** (Must): class-specific recording conventions are harmonised, and a column only one class
      has, or one filled in for one class only, is dropped, after measuring how much the fix removes.

    **Andrej (2026-12-14, chat):** the `change` mark of the same day was a stray mark; b stands as implemented.

12. **Move the 5 femur and thigh sites listed under the upper limbs to the lower limbs?**

    * **Problem:**
      - `site` lists 4 tumours as `Bone, limbs, upper limbs, femur` and 1 as `Soft tissue, limbs, upper limbs, thigh`, places that cannot be in the upper limbs[^clean11_12].
      - Each wrong spelling comes from one centre, so the level marks that centre's tumours, the group the split holds out.
      - The Outcome keeps them "as in the source", an AI note that no curator decided, and the move would reverse it.
    * **Background:** the 4 femurs are clear-cell chondrosarcomas, all from Basel Pathology, and join the existing `Bone, limbs, lower limbs, femur` when mapped; the thigh is 1 angioleiomyoma from Nijmegen; the definition's Clinical columns note says the femurs "stay as written".
    * **Effect on the task:** small: 5 feature values, no row; under the centre split each level is unseen on the test side and a centre fingerprint in training.
    * **Panel:** the column auditor found it and recommends the move; the second-round mediator lists it as cleaning of impossible values that needs no decision; it comes here because it changes 5 feature values.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | a | Keep as in the source (implemented until 2026-12-13) | 5 values as written | no guess at what the sender meant | an impossible level that marks one centre |
      | b | Map them to the lower limbs | 5 values change; no row lost | the anatomy as it must be; the centre mark goes | assumes the slip is in "upper limbs", not in "femur" or "thigh" |

    * **Recommendation:** b: a femur and a thigh are lower-limb places whatever the sender wrote first, and the fix removes a centre mark from a column the split relies on not carrying one. **Decision:** a or b?

    **Notes for the AI:** on b, map the two spellings in `_clean`'s site cleaning, change the Clinical columns note ("stay as written") and the Outcome's last sentence, re-run `dataset check`; a CC line. The synonym merges (`subcutaneous` to `subcutis`, `genital site` to `genital`) are pure cleaning and need no item.

    [^clean11_12]: **CLEAN-11** (Should): impossible values become missing, and the row stays; values that are only
      unusual stay. The rule names missing, not a remap; b reads the slip as evident from the bone or the place named.

    **Andrej (2026-12-12, ok):** Option b: Map them to the lower limbs. We don't want to make an assumption here and leave the data as is, like it would also be faced in a real task.

    **Answer (AI, 2026-12-12):** a small check before applying: the cleaning rule on impossible values sets them to missing, an option the issue did not offer; it also makes no assumption about where the tumour grew.

      | | Option | Pro | Con |
      |---|---|---|---|
      | a | Keep as written (your mark), recorded as an exception: the sender's free-text site, kept as written | as a real task meets it | an impossible level ships, marking one centre (held out whole) |
      | b | Set the 5 sites to missing (implemented) | the rule's default; no assumption | 5 values lost |

    * Recommendation: a, as marked, with the exception written; the harm is small since the centre is held out whole. Decision: a or b?

    **Resolved (2026-12-13, Andrej):** reply b. The 4 femurs and the thigh listed under the upper limbs are missing (`IMPOSSIBLE_SITES` in `_clean`), the cleaning rule's default: the places cannot be, and which part of the spelling is the sender's slip is not decided for them, so they are not read as lower limbs either. 5 values go; `site_tissue` (bone, soft tissue) is possible and stays, and the level that marked one centre is gone. The Clinical columns note says so in place of "stay as written", and so does the Outcome. The two site synonyms the issue called pure cleaning are merged with it (`Soft tissue, trunk, back, subcutaneous` into `... subcutis`, 6 cases; `Soft tissue, trunk, pelvis, genital site` into `... genital`, 1).

13. **Withdraw the recorded exception to the short-class rule, and file both methylation keeps alike?**

    * **Raised (AI, 2026-12-14):** the split auditor and the claim auditor re-measured the share the exception rests on.
    * **Merged (2026-12-15, Andrej):** this item decides both methylation datasets. `cns_tumor_methylation_classification`'s issue 17 put the same question to its own short classes (11.1% of the best family's log loss on 3.8% of the scored samples, 13 scored diagnoses of 10 or fewer, recommendation a) and was merged here, so the pair is filed one way in one decision instead of two. Its own third option, raising the floor above the source's minimum of eight, stays open to it alone.
    * **Problem:**
      - The target note and the `CC` line of 2026-12-13 record the keep as an exception to the short-class rule on the fact that "the 13 such diagnoses that are scored carry 40.4% of the best model family's log loss on 11.9% of the scored tumours", both figures from the 863-tumour sets that were retired the same day, in the same decision.
      - On the sets that ship, those 13 diagnoses hold **31 of the 711 scored tumours (4.4%)** and carry **16.3% of the best family's log loss, 9.2% of a linear model's and 6.5% of a random forest's**, which is inside the band of the rule's kept cases on either reading, so the rule's test passes and nothing here is a departure[^tp8_13].
      - The rule is a **Must**, and a Must has no exceptions: only a higher-ranked Must overrides it, anything else is an amendment, and the exception never reached the rule file's Cases table, where the rule says an exception must go[^princ_13].
    * **Background:** the minimum of five training tumours, adopted in the same decision, is what did it: only 31 of the 183 tumours of the 23 diagnoses of 7 to 9 cases are scored anywhere, so the floor of 7 is now a decision about the training composition — 23 extra candidate classes a model must spread mass over — far more than about scoring. The curator's own reason of 2026-12-12 ("The source itself defines a floor and we follow it. Rare classes are part of the use case and that getting them right is harder is part of the use case") never rested on the number. Two runs agree on the row count exactly and on the same family's loss share to 0.3 points. The rule's band is measured on a random forest, where its kept cases run 4.8% to 22%; at 6.5% on that measure, or 16.3% on the best family, this dataset is inside it either way.
    * **Effect on the task:** none on the rows, the diagnoses, the folds or the metric under any option; what changes is what the record and the notes say, and whether the rule file carries this dataset as a kept case or as an exception.
    * **Experiments:**

      | | Scored tumours | Share of scored | Share of the loss | Mean log loss | the rest |
      |---|---|---|---|---|---|
      | the 13 scored diagnoses of 7 to 9 tumours, best family | 31 | 4.4% | **16.3%** | 0.473 | 0.111 |
      | the same rows, `linear` | 31 | 4.4% | 9.2% | 0.592 | 0.268 |
      | the same rows, `random_forest` | 31 | 4.4% | 6.5% | 1.870 | 1.226 |

      | Robustness | Result |
      |---|---|
      | diagnoses of 10 or fewer | 5.3% of the scored rows, 16.3% of the loss |
      | diagnoses of 12 or fewer | 7.5%, 16.9% |
      | diagnoses of 20 or fewer | 23.1%, 60.1% |
      | training without the 23 short diagnoses, scoring the 680 of the larger ones | 0.1109 → 0.0755 (per split −0.056, −0.023, −0.010, −0.077, −0.012) |
      | how many such tumours the split scores at all | 31 of 183 |

    * **Consistency:** the filed cases of the rule are a dataset retired at 51-54% of the loss; one whose floor was raised at 22-62% on 4-19% of the rows, which publishes no floor of its own; two groups kept at 4.8-22% on 0.7-13% and at 25% on 18%; and the sibling at 11.1% on 3.8%, where the panel of the same day read the test as passing. At 16.3% (6.5% on a random forest) on 4.4% this case sits inside the kept band and below every dataset that was actioned. The three tumour-type datasets under this leaf agree on one test in substance: follow the floor the source publishes for its own classes, and set one on the loss share where the source publishes none.
    * **Panel:** the split auditor and the claim auditor re-measured the share independently; the split auditor, the advocate and the critic all read the rule's test as passing and would strike the exception; the precedent checker, who raised the filing before the new number existed, recommends either recording the exception properly (a Cases row) or amending the rule. A recorded exception is the curator's to withdraw, which is why this is an issue and not a repair.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | a | Withdraw the exception; file the keep with its measured share | the exception clause goes from the target note, leaving the curator decision of 2026-12-13 and its review item; the note keeps the corrected numbers of this round's repairs and the floor's reason (the source's own minimum of seven cases); the rule's kept-cases row gains this dataset with its number | the rule's test is answered with the measurement it asks for, and no exception stands against a Must | a reader comparing the pair sees a different treatment from the sibling until the shared question is answered |
      | b | Keep the exception (implemented), restated on the shipped numbers, and file it as the rule asks | the target note and the record say 16.3% on 4.4% and keep the use-case ground; a row of kind `exception` goes into the rule's Cases table | the filing matches the recording; the use-case ground is preserved explicitly | records an exception the measurement does not need, against a Must that admits none, and makes the rule look stricter than its own keep cases |
      | c | Leave both lines as they are | nothing beyond this round's repairs | nothing to do | the dated line of 2026-12-13 keeps two figures that are false of the data that ships, and the first thing an outside reviewer will quote is 40.4% |

    * **Recommendation:** a. The decision is right and was right before the number; only the number and the filing were wrong. **Decision:** a, b or c?

    **Notes for the AI:** on **a**, strike "; an exception to TP-8, recorded on that fact" from the target note, leaving "(curator decision of 2026-12-13, review issue 9)", add a `CC` line giving the shipped share and the withdrawal, and add this dataset to TP-8's kept-cases row with 4.4% of the scored rows and 6.5% of a random forest's log loss. On **b**, restate the two numbers in the same place, keep the exception clause with the fact and the higher principle it serves, and add the Cases row of kind `exception`. On **c**, the target note's corrected figures still stand; without them the sentence is false. No data changes under any option and no probe is re-run. The chosen option applies to `cns_tumor_methylation_classification` too: on **a**, file its share (11.1% of the loss on 3.8% of the scored samples, 14.4% under stratified random folds, -4.6% on the rest without them in training) and the floor's reason (the source's own minimum of eight cases) in its Small classes bullet with a `CC` line, and add it to the kept-cases row; on **b**, record its keep as an exception in the record, its notes and the Cases table. Both records take the decision and both get the `CC` line.

    [^tp8_13]: **TP-8** (Must; narrows TP-5): a short class in a multiclass task is a question about that class, not
      about the task; `Too Small` applies when the short classes carry a large share of the score, and a rare class of
      the source's own labels whose rows carry about their share of the loss stays. Kept cases: 4.8% to 22% of a
      random forest's log loss.

    [^princ_13]: **Exceptions and amendments** (principles): an exception departs from a Should rule for one dataset,
      names the fact that sets the case apart and the higher principle it serves, and goes into the record, the
      dataset's notes and the Cases table of the rule's file; a Must has no exceptions, only a higher-ranked Must
      overrides it, and anything else is an amendment; when the same reason has produced three exceptions, the next
      pass proposes an amendment.

    **Andrej (2026-12-16, ok):** as implemented, option b.

    **Resolved (2026-12-16, Andrej):** b, text and filing only. The keep stays a recorded exception to the short-class rule, restated on the shipped sets: the 13 scored diagnoses of 7 to 9 tumours hold 31 of the 711 scored tumours (4.4%) and carry 16.3% of the best family's log loss, 9.2% of a linear model's and 6.5% of a random forest's; the Target note now says that the fact the exception rests on is not the share, which is inside the rule's kept band, but the use case (the entities that reach such a classifier are rare ones), and names the 2026-12-13 figures as measured on the retired 863-tumour sets. The rule's Cases table gains one row of kind `exception` covering this dataset and `cns_tumor_methylation_classification`. The merged decision applies to the sibling: its Small classes bullet now gives 11.1% of the loss on 3.8% of the scored samples (14.4% under stratified random folds, -4.6% on the rest without them in training), the source's minimum of eight cases as the floor's reason, and the same exception. No rows, diagnoses, folds or metric change in either dataset.

14. **`material` (FFPE / frozen): keep it dropped on the reason that actually holds, or measure it and ship it?**

    * **Raised (AI, 2026-12-14):** the panel's only proposed change to the task.
    * **Problem:**
      - The clinical-columns note drops `DNA` because "its `EDTA blood` is the blood control class, and it disagrees with GEO's material for 51 cases", and the first leg is exactly the fact the curator resolved the other way for `site` on 2026-12-13 (issue 11, b), where the 10 blood controls' `Blood` level was blanked and the column stayed.
      - Nothing measures what dropping `material` removes, although the rule the drop rests on asks for that measurement before a column goes and the same note supplies one for `manifestation` (+0.0002, SE 0.0001) and one for `site_tissue` (−0.0103, SE 0.0019)[^leak13_14].
      - There **is** a reason to drop it and it is not the one given: in this cohort the material is the sending cohort, with 70 of the 84 frozen samples from one trial cohort, 12 more from one further centre, and 44 of the 84 rhabdomyosarcomas against 6.6% of all rows.
    * **Background:** `cns_tumor_methylation_classification` ships `material` as a feature, with its own class-dependent-recording bullet and a measurement on its scored rows (+0.0013, SE 0.0004), so the pair differs on this column for no written, measured reason. The pathologist holds the material when the specimen is sent, so it is an input of the real decision. The second leg of the stated reason cannot be checked from the files the recipe fetched: GEO's per-sample material lives in the two series matrices, which `download_description` left out without a reason; this round's repairs add them, and the disagreement was confirmed against one of them, so the claim is true and was merely uncheckable. A cohort tie is the ground the rule names for a drop.
    * **Effect on the task:** under (a) nothing in the frame changes and one reason is rewritten; under (b) the frame gains one categorical column of two levels (blank for the 10 blood controls), which must then carry its own class-dependent-recording text and a measured size.
    * **Experiments:**

      | | Measured |
      |---|---|
      | material in the source's case list | FFPE 983, KRYO 84, EDTA blood 10 (of 1,077) |
      | frozen samples from one trial cohort | 70 of 84; 12 more from one further centre |
      | frozen samples that are rhabdomyosarcomas | 44 of 84, against 6.6% of all rows |
      | GEO's per-sample material against the case list | disagrees for 51 cases (read from a series matrix) |
      | what dropping the column removes, on this frame | **not measured** |
      | what the same column is worth at the sibling | +0.0013 log loss (SE 0.0004) on its scored rows |

    * **Consistency:** issue 11 of this record (blank the level, keep the column) is the nearest precedent and points the other way; the sibling ships the column; `manifestation` was dropped on a measured null **and** on a convention a sender would not carry, which is the shape a drop should have here too.
    * **Panel:** this is the one task change the round asks for, with both branches offered; the domain practitioner, who holds the column at the prediction point, recommends (a) for the reason and supplies the cohort tie itself; the column auditor asks for the two recipe lines; the advocate reads the practitioner as closing the question. Nobody measured the column.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | a | Keep it dropped (implemented) and restate the reason on the cohort tie | the clinical-columns note says the material is the sending cohort here (70 of 84 frozen from one trial cohort, 12 more from one centre, 44 of 84 rhabdomyosarcomas against 6.6% of all rows), with the `EDTA blood` level and the disagreement with GEO as secondary; the two series matrices are now in the recipe, which makes the GEO leg checkable | the stated reason becomes the one that holds, and it is the ground the rule names; no data change; the departure from the sibling is written and measured | the rule's "first measure how much the fix removes" is answered only by the sibling's number, not by one on this frame |
      | b | Measure what `material` adds on the shipped sets, and ship it blanked for the blood controls if it is near the sibling's null | one column returns, as issue 11 did for `site`; a class-dependent-recording bullet with its measured size | the pair reads as one rule applied twice; an input the actor holds is in the frame; the rule's measurement exists | one fit per split to run; a second declared recording channel on a dataset that already carries one; if the gain is the cohort's, it is a shortcut we added on purpose |
      | c | Leave the text as it is | nothing | nothing to do | the stated reason is the one this record overturned for `site` five days earlier, and half of it could not be checked from the recipe until this round |

    * **Recommendation:** a. The cohort tie is the fact that decides, and it decides for the drop; the measurement the rule asks for would be measuring a channel we would then have to declare. If the curator wants that number before the reason is rewritten, (b) is one fit per split and settles both options at once. **Decision:** a, b or c?

    **Notes for the AI:** on **a**, rewrite the `DNA` clause of the Clinical columns bullet with the cohort figures and add a `CC` line; the two series-matrix lines of the recipe are already in (LEAK-13); nothing else changes and no probe is re-run. On **b**, take `DNA` in `_clean` as `material` with the blood controls blanked, add it to `_feature_types`, measure its gain on the five sets with and without the column, write the class-dependent-recording text with that size, re-run `dataset check` and the leak, task and dtypes probes, and recount every sentence that lists the inputs (`task_summary.known`, `changes`, the Prediction point, Controls and Clinical columns notes).

    **Andrej (2026-12-16, ok):** as implemented, option a.

    **Resolved (2026-12-16, Andrej):** a: `DNA` stays dropped and the `DNA` clause of the Clinical columns bullet now gives the reason that holds, the cohort tie (70 of the 84 frozen cases from one trial cohort, 12 more from one centre, 44 of the 84 rhabdomyosarcomas against 6.6% of all rows, so the column would carry who sent the sample, which the split holds out), with the `EDTA blood` level and the disagreement with GEO's material for 51 cases as secondary. No data change and no probe re-run.

    [^leak13_14]: **LEAK-13** (Must): class-specific recording conventions are harmonised, and a column only one class
      has, or one filled in for one class only, is dropped — first measure how much the fix removes.

15. **The chordoma class value: keep the source's name, or rename it to the entity it is?**

    * **Raised (AI, 2026-12-14):** two review rounds point opposite ways on the same fact.
    * **Problem:**
      - `Chordoma (de-differentiated)` (8 rows) names the wrong entity: Supplementary Data 2 gives the class a median age of **7** (range 1 to 17), histology "poorly differentiated chordoma" for 7 of 8 and "chordoma" for 1, a recurrent SMARCB1 deletion and INI-1 loss in every case, which is the WHO poorly differentiated chordoma, a paediatric SMARCB1-deficient tumour, while dedifferentiated chordoma is an adult tumour with a high-grade sarcomatous component.
      - The value is the source's: Supplementary Data 1 writes "Chordoma (de-differentiated)" for all 8, and the shipped target is that column.
      - The second round (2026-12-12) listed the rename to `Chordoma (poorly differentiated, INI-1 deficient)` as a change that needs no decision and it was not made, while this round recommends the opposite — keep the source's value and add the clinical reading as a clause — on the ground that renaming a shipped class value is our edit of a source label.
    * **Background:** the keep of the class itself is not in question: INI-1 loss is a per-case stain, not a methylation call, which is why these 8 rows survived the re-target.
    * **Effect on the task:** 8 label values' spelling; no row, feature, fold or metric. Under (a) only the Target note gains the clause this round's repairs already added, which is right under every option.
    * **Experiments:** none needed; the facts are in the source's class table (median age 7, range 1 to 17; histology 7 of 8 poorly differentiated chordoma; SMARCB1 deletion recurrent; INI-1 lost in all 8).
    * **Consistency:** the target rule says to predict what the actor signs out, at the resolution they act on it, and to check how the source built its label[^use5_15]; the case list records this name, and every other class value ships as the source writes it, with only the documented synonym joins. Against that stands a class list a pathologist reads as a different tumour.
    * **Panel:** the domain practitioner found it in the source's class table and recommends (a) with the clause, and the advocate and the critic agree; the second round's mediator is the only voice for the rename, and it predates that reading.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | a | Keep the source's value (implemented), add the clinical reading as a clause | the Target note carries the age, the SMARCB1 deletion, the INI-1 loss and the WHO name; the shipped value is unchanged | the label stays as the source records it, like every other class; the reader is told what the class is | a class list read without the note still names the wrong entity |
      | b | Also rename the shipped value to `Chordoma (poorly differentiated, INI-1 deficient)` | 8 label values change their spelling | truer to the entity; closes the earlier round's listed change | we overwrite a source label, which the target's own ground forbids elsewhere in this definition; every count and table naming the class is rewritten |
      | c | Leave as is, with no clause | nothing | nothing to do | a pathologist reading the class list reads an adult biphasic tumour, which it is not |

    * **Recommendation:** a. **Decision:** a, b or c?

    **Notes for the AI:** on **a**, the Target note's clause is already in and a `CC` line is all that is left; nothing else (USE-5). On **b**, add the rename to a mapping in `_clean` beside the synonym joins, rewrite every sentence and decision table that names the class, re-run `dataset check` and the task probe (the class names appear in their outputs), and record the change as ours rather than the source's.

    [^use5_15]: **USE-5** (Must): predict what the actor would act on, at the resolution they act on it; check how the
      source built its label before accepting it.

    **Andrej (2026-12-16, ok):** as implemented, option a.

    **Resolved (2026-12-16, Andrej):** a: the chordoma class keeps the source's value, and the Target note's clause stays, giving the median age of 7, the recurrent SMARCB1 deletion, the INI-1 loss in every case and the WHO name (poorly differentiated chordoma, a paediatric SMARCB1-deficient tumour) that the source's name suggests otherwise. Nothing in the data changes.

**Review panel:** ship after the text is repaired (third-round mediator, 2026-12-14). Third round: validity holds — no leaking column, no exploit the task gamer could run worth more than 0.022 against a tuned honest model on a noise floor of 0.0015, the split reproduces to the row and reaches its analytic ceiling of 711 scored tumours, no copy across the split, and the batch route that is the sibling's open issue is closed here by a matched control at under 1% of the score — and no row, feature, fold or metric changes; twenty-five text repairs are applied, four of them correcting statements that are false of the data that ships. The exception recorded against the short-class rule rests on figures from the sets retired on 2026-12-13, while on the shipped sets those diagnoses hold 4.4% of the scored tumours and carry 16.3% of the best family's loss (6.5% of a random forest's), inside the rule's kept band, so the exception is the curator's to withdraw (issue 13); `material` is dropped on the reason this record overturned for `site` five days earlier, while the reason that holds is the cohort tie (issue 14); and the chordoma class value, which two rounds read opposite ways, stays the source's with the clinical reading as a clause (issue 15). Two panel readings fall: the task gamer's cohort-wide `removeBatchEffect`, read into GEO's matrices, is not in them (per-sample `preprocessIllumina`, quoted from the sample records, and the shipped probes are GEO's 408,768 minus the authors' two lists), and "18.4% of test rows have no training example of their class" is a property of the blind reviewer's own five-fold grouped split, against zero by construction in the sets that ship. Value: the families spread 0.127 to 1.255 against a dummy of 3.986, with the same ranking in all five splits; the metric is the fallback, confirmed verbatim. Weighed: gap + (very wide multiclass omics), use case + (a classifier in routine sarcoma pathology), source + (Nature Communications paper, GEO), shape + (1,019 patients, 405,844 features), risk − (array tied to the diagnosis, 308 tumours never tested, reference cases resolved by work-up).
ship after changes (second-round mediator, 2026-12-12). Second round: decisions 1 to 8 stand (issue 1's chordoma class to be renamed, issue 2's sentence on slides inside the centre refuted with no leak shown, issue 3's gap restated as 0.10 to 0.15 by probe draw); the floor of 7 falls on the share of the log loss its diagnoses carry (issue 9); the 72 recurrences, which no issue asked about, are raised with cns (issue 10); the blood controls' site carries the class as `DNA` did (issue 11); no task-gamer exploit beats a tuned model; the move of the femur and thigh sites to the lower limbs goes to the curator (issue 12); changes without a decision, not yet made: the slide sentence in the split notes, the chordoma class renamed to poorly differentiated (INI-1 deficient), the array gap as 0.10 to 0.15, issue 6's leaf, `required_split` and two site synonyms merged. ship after changes (mediator). The rebuttal round was skipped, as the advocate's and the critic's briefs converged. Claims: all hold but one recording claim on the controls (refuted in scope, note reworded). Columns: no leak; `site` cleaning fixed. Split: IID right, optimism understated (referring centre; fixed in the notes). Blind review: would exclude for width and the ceiling (answered, issue 4). Task gamer: no exploit beat the noise. Agreed: the drops, the split regime, the controls. Agreed, left to the curator: the referring centre (issue 2), the array route (issue 3). Disputed: clustering-drawn classes (issue 1, the critic wants it decided with cns first), the value near the ceiling (issue 4, the blind reviewer would exclude).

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

<details><summary>Second round 2026-12-12: Mediator</summary>

Issue A below is issue 9 of this review, issue B is issue 10, and change 9 (the blood controls' site) is issue 11. Experiments: the devil's advocate's features (10,000 random probes, seed 0, missing betas to the training mean, standardised on training) on the five shipped centre sets; counts from the shipped splits and Supplementary Data 1.

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL-4 holds (diagnosis; chordoma class renamed); USE-10 / SPLIT-29 hold (centre sets ~ leave-one-centre-out,
  0.702 vs 0.681); LEAK-39 kept with marker, within-diagnosis gap 0.10-0.15 by probe draw (SE ~0.04-0.05);
  SEL-7 triggered on the 72 recurrences: no row's label shown to be set on the recurrence specimen -> issue B.
Value: TP-1/TP-3 hold (0.31 to 4.29, no exploit beats a tuned model); TP-8 triggered: diagnoses of 7-9 carry 40.4% of
  the loss on 11.9% of the scored rows, and training without them lowers the others' loss -> issue A.
Quality: slide sentence, chordoma name, 62-of-65 wording, Blood site, site levels, required_split, gap range, stale
  leaf in issue 6: changes without a decision.
For the curator: issue A (floor: c score-only floor of 10 / b drop 183 / a keep 7); issue B (recurrences: drop all 72 /
  keep under a SEL-7 amendment), decided jointly with cns_tumor_methylation_classification.
```

**The decisive experiments**

**(1) The floor: does training without the diagnoses of 7-9 tumours hurt the other classes?**

Scored rows: the 760 tested tumours of diagnoses with 10 or more tumours. Trained with all diagnoses (shipped) against
trained without the 23 diagnoses of 7-9 tumours (183 rows).

| Model | Shipped training | Without the 7-9 diagnoses | Difference (SE rows; SE over 5 sets) | Sets where it gets worse |
|---|---|---|---|---|
| Selected linear (best family) | 0.2120 | 0.1622 | −0.050 (0.012; 0.021) | 1 of 5 (+0.008) |
| LR, C 0.05 | 0.4542 | 0.3341 | −0.120 (0.010; 0.027) | 0 of 5 |

By size band (selected linear): diagnoses of 10-19 −0.123 (SE 0.043), 20-39 −0.027 (0.009), 40+ −0.024 (0.009).

- The other classes' loss does not rise; it falls. The advocate's condition for a ("if it rises, that is the written
  reason a needs") fails. This is treehouse's second fact (12-09: lower floors raise the common classes' log loss) in
  the same direction, so nothing sets sarcoma apart from treehouse.
- Part of the fall is mechanical: fewer classes to spread probability over. It answers the question asked (the 7-9
  diagnoses do not help the others); it is not a claim that they are noise.

Never-tested / scored, side by side:

| Option | Tumours in the task | Diagnoses trained | Diagnoses scored | Scored tumours | Never tested |
|---|---|---|---|---|---|
| a: floor 7 (implemented) | 1,019 | 59 | 42 | 863 | 156 (15%) |
| c: train all, score only diagnoses of 10+ | 1,019 | 59 | 29 | 760 | 259 (25%): the 156 + 103 tested tumours of the 7-9 diagnoses |
| b: floor 10 | 836 | 36 | 29 | 760 | 76 (9%) |

b and c score the same 760 tumours; they differ only in whether the 183 tumours sit in training (and in the model's
candidate list). Scores of the same best family on those 760 rows: 0.212 under c, 0.162 under b; 0.313 as shipped on 863.

**(2) The array gap (the agreed "0.10-0.13" checked)**

LR C 1 on the centre sets, tested tumours of the 26 two-array diagnoses; the claim auditor's draw replicated exactly.

| | Mass on EPIC-only diagnoses, EPIC / 450k tumours | Crude difference | Within-diagnosis gap (SE, 24 diagnoses) |
|---|---|---|---|
| Recorded (12-09) | 0.126 / 0.039 | 0.087 | 0.099 (0.038) |
| Claim auditor's draw | 0.146 / 0.020 | 0.126 | 0.144 (0.049) |
| Devil's advocate's draw | 0.143 / 0.018 | 0.126 | 0.146 (0.050) |

The critic's "0.126 is the gap" is not right: 0.126 is the crude difference, comparable with the recorded 0.087, not
with the recorded within-diagnosis gap 0.099. The within-diagnosis gap is 0.10 (recorded) to 0.15 (two draws today),
within about one SE of each other. Write "within-diagnosis gap 0.10 to 0.15 by probe draw (SE about 0.04 to 0.05)".
That sits above treehouse THR11 (~0.10) and far below gallstone (0.77). The 12-09 note already says "no longer
clearly small; the call stays the curator's", and the curator chose a on it; 0.15 is within the uncertainty that note
had. Not an issue (the evidence reproduces in direction and within its error); a text fix.

**Past decisions**

| Decision | Ruling | Line |
|---|---|---|
| Issue 1 e: diagnosis as target | **stands** | drops reproduce exactly (claim auditor); BCOR/CIC drop holds on Koelsche 2018; chordoma name is a text fix |
| Issue 2 d: five centre sets | **stands** | 0.702 sets vs 0.681 LOCO vs 0.283 random (split auditor); the slide sentence is false (30 of 403 slides cross centres) but the matched removal test shows no leak where measurable (median 0.03); no redraw |
| Issue 6 c: `UnseenGroup` | **stands** | tree walk reaches L-PLACE.sets; its Resolved line's `L-PLACE.random` is stale (text fix) |
| Issue 3 a: both arrays, marker | **stands** | no harmonisation removes the route (column auditor); gap 0.10-0.15 (table above) |
| Issue 4 b: ship as is | **stands** | 4x spread among real models on the shipped split; self-training loses to a tuned LR (task gamer) |
| Issue 5 A: warnings | **stands** | same set accepted on treehouse and cns |
| Issue 7 b: `Selection Bias` | **stands** | paper: validation cohort mostly relapsed/refractory, 97.3% vs 81.7% classified |
| Issue 8 b: `manifestation` dropped | **stands** | +0.0002 as a feature; the rows it names are issue B |
| Unargued: floor of 7 | **falls** | 40.4% of the loss on 11.9% of the rows (TP-8 "about their share" fails, best family); the 7-9 diagnoses do not help the others  -> issue A |
| Unargued: 72 recurrences kept | **reopen** | SEL-7 (Must) names the group; no curator words -> issue B |
| Unargued: `site` kept | **stands** | `site_tissue` −0.0103 (SE 0.0019) on the centre sets, blank flag +0.0005: sets it apart from cns; one line in the notes |

**Changes now, without a decision**

Text (no data change):

1. `splits_comment`: replace "the array slide sits inside the centre" with the counts: 30 of 403 slides (131 tumours)
   and 56 of 166 array dates cross centres; matched removal test median 0.03, nil for chondrosarcoma, osteosarcoma,
   chordoma; the centre is the sender, the arrays were run centrally (SPLIT-29; EV-3).
2. Name the trial cohorts INFORM, PTT2.0 and MNP2.0 as groups (multi-hospital trials) in the splits comment.
3. "Not tested": the 156 never-tested tumours of 17 single-centre diagnoses score 0.46 under random folds against 0.25
   for the rest; Essen Dermatology and Friedrichshafen Dermatopathology are never a test centre. Inherent to
   L-PLACE.sets, accepted with issue 2 d (no new item). The leaf text "train in every split" (they train in 4 of 5) is
   the cross-dataset rule-text fix shared with cns and treehouse, not a change here.
4. Rename `Chordoma (de-differentiated)` to "Chordoma (poorly differentiated, INI-1 deficient)": SD2 gives 7 of 8
   poorly differentiated by histology, all 8 lack INI-1; note that one tumour's histology read conventional. Restate
   "62 of 65 with the same counts" as "same names; counts differ by one in four classes". A label rename, no row
   change (SEL-4 keep holds on INI-1 loss).
5. Array gap: "within-diagnosis gap 0.10 to 0.15 by probe draw (SE about 0.04 to 0.05)", replacing the single 0.099
   (not the agreed "0.10 to 0.13", which mixes the crude difference with the gap).
6. Issue 6's Resolved line: `L-PLACE.random` -> `L-PLACE.sets`.
7. Record front matter `required_split: Grouped (NON-IID)` (metadata drift; cns has it).
8. Smaller wording: "29 centres and studies, 28 of them non-tumour control tissue"; "mostly on one array type" for
   missing betas; one notes line on `site_tissue` helping on the centre sets (sets it apart from cns).

Data changes, judged against the bar:

9. Blank `site` and `site_tissue` for the 10 blood controls. A data change, but no new choice: it applies the reason
   the definition already gave for dropping `DNA` ("its `EDTA blood` is the blood control class", LEAK-13) to the
   column that carries the same fact; both sides agree, no row is lost, 87 tumours are already blank. A second curator
   who accepted the `DNA` drop has no ground to decide this one otherwise. Change without a decision.
10. Site levels: merge the synonyms `subcutaneous` -> `subcutis` and `genital site` -> `genital` (pure cleaning,
    CLEAN-14); map the impossible `upper limbs, femur` (4) and `upper limbs, thigh` (1) to the lower limbs (CLEAN-11,
    impossible values; each is one centre's wording, so a centre fingerprint). This replaces the Outcome's AI note
    "kept as in the source", which carried no curator words. Pure cleaning of impossible values: change without a
    decision.

**Issues for the curator**

**A. The class floor: keep 7, score only diagnoses of 10 or more, or drop them? (TP-8, Must)**

- **Problem:** the 13 tested diagnoses of 7-9 tumours are 11.9% of the scored rows and carry 40.4% of the best
  family's log loss (mean 1.06 against 0.21; devil's advocate; LR 36.7%, precedent checker). TP-8 keeps
  a rare class only when its rows carry about their share. The 7 is the source's floor for a methylation cluster,
  carried to the diagnosis without a test.
- **Reopens:** the floor of 7 was a definition choice no issue argued (no curator words).
- **Experiments:** see "(1) The floor": training without them lowers the others' loss (−0.050, SE 0.012; LR −0.120,
  SE 0.010); never-tested 156 (a) / 259 (c) / 76 (b).
- **Consistency:** treehouse set a floor of 10 on the same measurement (22-62% of loss on 4-19% of rows, 12-09, issue
  10 A) plus "lower floors raise the common classes' log loss", which holds here too. cns kept its source's 8 without
  measuring the share, so it is no counter-precedent on the facts. alvin retired at 51-54%.
- **Panel:** advocate a, or c if 40% on 12% is TP-8's large share; it conceded that c over b if the experiment came
  out flat, and the experiment came out against a. Critic c. Neither defends a without a fact; none was found.
- **Reflection:** evidence missing: the share was "not re-measured on the diagnosis"; the cluster floor was read as a
  label floor.

| | Option | What it does | Pro | Con |
|---|---|---|---|---|
| a | Keep the floor of 7 (implemented) | 59 diagnoses, 863 scored | all rows and the source's floor | TP-8's share test fails; no fact sets it apart from treehouse |
| c | Train all, score only diagnoses of 10+ | the 183 tumours of 23 diagnoses train in every fold, never tested | rows and candidates stay (the deployed classifier has all 59 options); score loses the concentration | never tested 156 -> 259 (25%), the harder rows; a scoring-only floor has no precedent |
| b | Floor of 10, as treehouse | 836 tumours, 36 diagnoses | treehouse-consistent; fewest never-tested (76) | loses 23 diagnoses, the rare entities the domain practitioner names as where methylation helps |

- **Recommendation:** c. Same 760 scored rows as b; it keeps the rare diagnoses as the realistic alternatives a sender's
  tumour competes with (USE-1), which b removes. b if the curator wants the treehouse mechanism exactly.
- **Notes for the AI:** on c, keep the rows and exclude diagnoses under 10 from every test side in `_make_splits`
  (assert they train in every fold); state 259 never tested in "Not tested" and `fit_reason`. On b, filter
  `n < 10` in `_clean`, recount, re-run `dataset check`. Interaction with B: dropping the recurrences moves 6 diagnoses
  down (dedifferentiated liposarcoma 9 -> 4, clear cell 7 -> 6, myxofibrosarcoma 7 -> 6, mesenchymal chondrosarcoma
  9 -> 7, Kaposi 8 -> 7, pleomorphic dermal sarcoma 9 -> 8); under a floor of 7 three diagnoses (16 tumours) would
  go, under 10 the floor set is 23 diagnoses / 172 tumours of 947. Recount after both.

**B. The 72 recurrences: drop them under SEL-7, or keep them under an amended rule? Decide with cns_tumor_methylation_classification**

- **Problem:** SD1 names 72 kept tumours `Manifestation = Recurrence` (78 of 1,077), the arrays are dated per row
  (`Batch`), and SEL-7 (Must) drops a group "it names" whose label "may already be known (patients who come back with
  a recurrence)". 70 of them are scored. No issue asked.
- **The cns test applied (was the label set on the later specimen?):** SD1 has no column linking a recurrence to its
  primary or saying the diagnosis changed at relapse (columns: ID, Batch, Manifestation, Site, Diagnosis, Methylation
  Class Name, DNA, Supplier, tumour cell content, IDAT, Colour). No row is shown to carry a label set on the recurrence
  specimen. The only candidates by biology are the 5 dedifferentiated liposarcomas (dedifferentiation can appear at the
  relapse of a well-differentiated one); that is unverified here and most are de novo. cns's option c (keep the 21
  progression forms whose higher grade was set on the recurrence) therefore keeps no row here on the source's facts.
- **Background:** the source's validation cohort is "mostly representing relapsed and refractory" tumours from the same
  trials (INFORM, PTT2.0 supplied 38 of the 72), and 29 of 59 discrepant validation diagnoses were revised. That is the
  validation set, which the task leaves out; it shows the use case types relapses, not that these 72 labels were
  open.
- **Experiments (devil's advocate):** recurrences scored like primaries of their diagnosis (selected
  linear −0.118, SE 0.079; LR −0.004, SE 0.088); dropping them from training costs the other rows +0.013 (SE 0.009) to
  +0.020 (SE 0.007). Neither answers SEL-7's question (was the label known?), and a gain for other rows is no reason.
- **Consistency:** treehouse dropped its 228 later samples (12-04, issue 9 d); pheochromocytoma dropped its 221
  recurrent patients. cns_tumor_methylation_classification (87 recurrences) is in debate now with options a (drop all
  87) and c (drop the 66 non-progression ones, keep the 21 whose grade was set on the recurrence); keeping all as an
  exception was withdrawn there, since SEL-7 is a Must and no higher rule was named.
- **Panel:** advocate: keep with a SEL-7 amendment, "would not resist" a drop if SEL-7 is read by its letter. Critic:
  drop unless SEL-7 is amended. Both: decide with cns; a silent keep is not an option.

| | Option | What it does | Pro | Con |
|---|---|---|---|---|
| - | Keep all 72, no reason (implemented) | as shipped | | a Must departed from silently; not available |
| a | Drop all 72 (cns a) | 947 tumours; recount the floor (issue A) | SEL-7's letter; treehouse, pheochromocytoma, cns a | the other rows score +0.013 to +0.020 worse; 3 diagnoses fall under 7 |
| c | Drop those whose label was not set on the recurrence specimen (cns c) | here: all 72 (none shown); at most keep the 5 dedifferentiated liposarcomas if the curator accepts the biology | same test as cns | equals a on the source's facts |
| d | Keep all 72 and amend SEL-7: the recurrence clause does not apply when the use case is typing the relapse and the source revises relapse diagnoses (USE-8) | as shipped, with the amendment | the source's deployment is relapse typing | an amendment, not an exception: it reopens treehouse, pheochromocytoma and cns; no row here is shown to have an open label; withdrawn as an exception in cns |

- **Recommendation:** a, the same stance as cns (a or c; here c keeps nothing). d only as a deliberate rule change
  for all three methylation / relapse datasets.
- **Notes for the AI:** on a, filter `Manifestation` starting "Recurr" in `_clean` before the floor; recount
  diagnoses and `CENTRE_SETS` test coverage; re-run `dataset check`. On d, draft the SEL-7 amendment and check
  the decision register on SEL-7.

**Task gamer's exploits**

- Self-training on the test fold: LEAK-9's protocol already excludes reading other test rows; known; beats a weak LR
  (0.521 -> 0.438) but loses to a tuned one (0.338 vs 0.411). Not an issue.
- Row order, formats, copies, `site`, EM priors, test-fold standardising: nothing found. The array route is the
  definition's `Potential leak, kept on purpose:` note; its measured size moves from 0.099 to 0.10-0.15 (text fix 5),
  within its SE: not an issue.

**Agreed facts**

- Centre sets 0.702 vs LOCO 0.681 vs random 0.283 (split auditor); centre Cramér's V 0.630.
- Drops reproduce: 14 NOS, 19 BCOR/CIC, 25 in 8 diagnoses under 7; 1,019 tumours, 59 diagnoses.
- 30 of 403 slides cross centres; no leak in the matched test where measurable.
- Chordoma class: 7/8 poorly differentiated, all INI-1 deficient (SD2).
- 156 never-tested tumours, 0.46 vs 0.25 under random folds.
- Floor share 40.4% on 11.9% (best family); recurrences 72 kept, 70 scored.

**Consistency with precedent**

- Floor: treehouse (floor 10, measured) is the closest precedent; this case shares both of its facts. c departs from
  treehouse's mechanism (score-only instead of drop) on the same concern; the fact named for it is that b and c score
  the same rows while c keeps the candidate list of the use case.
- Recurrences: a matches treehouse, pheochromocytoma and cns's options.
- Array route: kept like treehouse THR11 at a similar size; the third keep of a class-tied recording already calls for
  an amendment (recorded in issue 3's Consistency); unchanged by this round.
- Not carried: the tcga mediator's +0.12 belongs to the TCGA `sarcoma` record.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

Read the record, the first panel's reports, the fresh panel's reports, `dataset.py`, SEL-7 and TP-8, treehouse's issue 9, and the paper's full text (Europe PMC, PMC7819999).

The models use 10,000 random probes of the shipped frame (seed 0) and run on the shipped centre-set splits (863 scored tumours):
- "selected linear" is the task probe's best family (scaling, SelectKBest 500, LR with C=1);
- "LR" is the earlier route model (C=0.05).

Selected linear reproduces the recorded 0.313 (0.3130).

**Verdict**

The dataset stands. Nothing I found reaches validity at a Must level that a recorded fact does not already cover. There are two real departures without a written reason:
- **the class floor of 7**: with the best model, the small diagnoses carry more of the loss, not less;
- **the 72 recurrences kept** against SEL-7 and treehouse. The source sets this case apart, but the record never says so.

One definition sentence is refuted: "the array slide sits inside the centre". This is the split auditor's finding, confirmed below.

**Part 1: overlooked problems, ranked**

**1. Diagnoses of 7 to 9 tumours carry 3 to 4 times their share of the loss, also for the best model (TP-8, Must; departs from treehouse)**

**Test:** the shares are the same with the weak model and the best one.

| Diagnoses with at most | Diagnoses | Share of scored rows | Loss share, selected linear (0.313) | Loss share, LR (0.632) |
|---|---|---|---|---|
| 7 tumours | 6 | 4.9% | 21.3% | 18.5% |
| 9 tumours | 13 | 11.9% | 40.4% | 36.7% |
| 10 tumours | 16 | 15.4% | 48.1% | 43.4% |

- With the best model, the 9-or-fewer rows score a mean log loss of 1.06, against 0.21 for the rest.
- The precedent checker's option c (re-measure with the best model) is now answered. The share does not fall toward 1.5 times the row share; it rises to 3.4 times.

**What the rule says.** TP-8 keeps a rare class "whose rows carry about their share of the loss". Here they carry 3.4 times their share. alvin was retired at 51 to 54%. treehouse set a floor of 10 on this same measurement (22 to 62% of the loss on 4 to 19% of the rows, 2026-12-09). The decisions here were taken 2026-12-03, before that floor existed.

**Why it was missed.** The evidence was missing: the definition itself says "their share of the loss is not re-measured on the diagnosis". The 7-case floor came over from the methylation-class design: it is the source's minimum for a cluster, not for a scored class.

| Option | What it does | Pro | Con |
|---|---|---|---|
| a | Keep the floor of 7 and write the measured shares as the reason (cns kept its source's 8) | all 59 diagnoses | 40% of the score rests on 12% of the rows; departs from treehouse |
| b | Floor of 10: drop the diagnoses of 7 to 9 tumours (about 23 diagnoses, about 183 tumours, counted on all 1,019) | follows treehouse and TP-8 | narrower task; departs from cns and from the source's own design |
| c | Floor of 10 for scoring only: those diagnoses train but are never tested, like the 156 single-centre ones | keeps them as distractors; the score rests on classes of at least 10 | more never-tested rows (`splits_rows_never_tested` grows) |

**Recommendation:** b or c. On a, the curator must write why sarcoma differs from treehouse. I found no such fact.

**2. 72 kept recurrences (78 of the 1,077) against SEL-7 and treehouse's issue 9**

**The facts** (Supplementary Data 1):
- Supplementary Data 1 names the group per row (`Manifestation` = Recurrence), and the features are dated per row (`Batch`). That is SEL-7's wording: "for a group of rows it names, the label may already be known (patients who come back with a recurrence), that group is dropped".
- treehouse dropped its 228 named later samples on 2026-12-04 under this rule, although its split never scored them.
- Here the recurrences are scored: 70 tumours.
- 38 of the 72 come from INFORM (28 of 68 tumours, 41%) and PTT2.0 (10 of 25, 40%). Rhabdomyosarcomas are 28 of the 72.

**Test:**
- *Recurrences are not read worse.* The models were trained without recurrences; each recurrence is compared with the primaries of its diagnosis in the same fold (54 recurrences). Selected linear: 0.408 against 0.525, difference −0.118 (SE 0.079). LR: −0.004 (SE 0.088). So there is no shifted relation, unlike treehouse's leukaemia relapses (0.118 against 0.036).
- *Dropping them from training hurts the other tumours.* Non-recurrent test rows: +0.013 (SE 0.009) with selected linear, +0.020 (SE 0.007) with LR.

**The source.** The paper's validation cohort is "mostly representing relapsed and refractory soft tissue and bone tumours", "enrolled in the MNP2.0, PTT2.0, INFORM or NCT MASTER trials". These are the same programmes that supplied the reference recurrences, and in that cohort 29 of 59 discrepant diagnoses were revised. So the classifier's real use includes typing a relapse, and its diagnosis can change. That is a fact that sets this case apart from treehouse and pheochromocytoma, where the relapse label was the known first diagnosis.

**Why it was missed.** No issue ever asked the question. The SEL-7 amendment (2026-11-29) was not checked against `Manifestation` here, while the same curator applied it to treehouse that same week. Issue 8 only weighed `Manifestation` as a feature.

| Option | What it does | Pro | Con |
|---|---|---|---|
| a | Keep, with a written reason in the curation notes and an issue for the record: the source's own use is relapsed tumours, the diagnosis is revisable, and no measured shift (−0.118, SE 0.079) | rests on a source fact and a test; the other rows score better (−0.013) | a departure from the letter of SEL-7, to be read beside treehouse |
| b | Drop the 72 (SEL-7 as written, like treehouse) | consistent wording | loses rows the use case serves; the other tumours score worse (+0.013 to +0.020) |

**Recommendation:** a. Also amend SEL-7's recurrence clause so it applies only when the label is the first diagnosis and is not revisable at the relapse.

**3. "The array slide sits inside the centre, so the centre split holds out slide mates too" is false (`splits_comment`)**

**Evidence** (split auditor, not re-run):
- 30 of 403 slides carry tumours from more than one centre (131 tumours). 60 tumours share a slide and a diagnosis with another centre's tumour.
- Per fold, 12 to 37 test tumours have a slide mate in training, 4 to 15 of them of the same diagnosis.
- Removing those mates raised the 46 affected tumours' log loss from 0.34 to 2.09 (SE 1.02; noisy).

The slides mix senders, so the arrays were evidently run in one lab and the "centre" is the sender, not the processing lab.

**Why it was missed.** A claim was written without a test.

**Recommendation:** at least fix the sentence. Whether to group by slide inside the centre sets is the split auditor's call to rank. I defer to its report.

**4. Smaller points**

- **INFORM, PTT2.0 and MNP2.0 are multi-hospital trials, not centres** (100 kept tumours). Holding them out tests "a trial cohort", not "a new lab". This is a question for the mediator; I have no test.
- **The domain practitioner's chordoma label point is confirmed.** The label is the class name, but INI-1 loss defines it, so it is a text fix (rename the class), not a label leak.

**Looked at and found sound**

- **Raw against batch-corrected betas:** GEO says preprocessIllumina per sample, and 0.47% of the betas are exactly 0 or 1. `removeBatchEffect` would not leave exact bounds, so the values are uncorrected. Sound.
- **The 58 source cases missing:** exactly 14 not otherwise specified + 19 BCOR/CIC + 25 under the floor (claim auditor). Sound.
- **The centre batch effect:** it is what the centre-set split exists for. Sound.
- **Was the diagnosis set with the classifier's help?** The paper says the reference cases "had undergone rigorous morphological examination ... tumour-type specific molecular testing ... whenever possible". It does not say methylation helped set the diagnosis. Diagnosis and class are one-to-one for 54 of 59 diagnoses (812 rows). That is consistent with the selection the `Selection Bias` marker names, and I found no fact that the label follows the class beyond BCOR/CIC (dropped) and the chordoma name.
- **Metastases (59):** their timing is unstated, so SEL-7 does not reach them (as treehouse kept TCGA 06), and they score well (0.089). Sound.
- **`site` Blood = the blood-control class:** the column auditor's point. Its effect is nil because the betas recognise blood. It is a consistency fix and needs no new test.

**Part 2: the decisions**

| Decision (who, when) | Case against | My test | Recorded / mine | Verdict |
|---|---|---|---|---|
| Issue 2 d: five centre sets, 156 never tested (Andrej, 12-04) | slide mates cross centres; trials as "centres"; a searched assignment | split auditor's slides; LOCO | 0.632 / 0.632 (precedent checker); per-centre LOCO log loss 0.002 to 2.63 | **stands** (the "slide inside centre" sentence falls, point 3) |
| Issue 1 e: diagnosis as the target; drops NOS, BCOR/CIC, under 7 (12-03) | the diagnosis is the class renamed for 54 of 59; chordoma is named as the class while BCOR/CIC are dropped | SD1 crosstab | 62 of 65 classes match / 54 of 59 diagnoses one-to-one, 812 rows | **stands** (chordoma: a text fix) |
| Issue 6 c: `UnseenGroup`, `L-PLACE.sets` | trials are no place | none possible | - | **stands** |
| Issue 3 a: both arrays kept, marker | the route is larger than recorded | claim auditor's re-run | gap 0.099 / 0.126 (other seed) | **stands**; state a range of 0.10 to 0.13 |
| Issue 4 b: ships as is | near the ceiling | selected linear on the centre sets | 0.313 / 0.3130 | **stands** |
| Issue 5 A: two warnings | - | - | - | **stands** |
| Issue 7 b: `Selection Bias` | - | paper: the validation cohort is mostly relapsed and refractory | 97.3% against 81.7% | **stands**; the paper strengthens it |
| Issue 8 b: `manifestation` dropped | it holds primary, recurrence or metastasis for the tumours | recurrences score like primaries | +0.0002 / no shift (−0.004 to −0.118, SE about 0.08) | **stands** |
| Unargued: floor of 7 | TP-8, treehouse floor of 10 | loss share, best model | "not re-measured" / 40.4% of the loss on 11.9% of the rows | **falls** (point 1) |
| Unargued: recurrences kept | SEL-7, treehouse issue 9 | shift test and drop test | none / no shift; dropping costs +0.013 to +0.020 | **weakened**: the keep is right, the written reason is missing (point 2) |
| Unargued: slide inside centre | multi-centre slides | split auditor | "inside" / 30 slides, 131 tumours | **falls** (point 3) |
| Unargued: `required_split: Random (IID)` | record and definition drift | front matter | IID / grouped | **falls** (metadata fix, as cns) |
| Unargued: controls kept; `site` kept | Blood level | column auditor; precedent checker's site test | site_tissue −0.010 (SE 0.002) | **stands** (blank the Blood site) |
| Unargued: one repeat of five | SPLIT-33's 10 x 3 | - | fixed sets | **stands** |
| Unargued: 40 arrays shared with cns | PROV-7 | - | - | **stands** |

**Reflections:**
- **Floor:** the evidence was missing, and the source's cluster minimum was carried over into a scored class without a test.
- **Recurrences:** nobody asked. A rule amended on 11-29 was applied to treehouse but not here. SEL-7 should say that a relapse whose diagnosis is open to revision (the source's own use) is no "known label".
- **Slide sentence:** a claim was written without a test.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

Read every report of the round, the record and the rules named; ran no model: every number comes from the named report.

**Opening brief**

Position: **ship after text fixes**. Every debated decision (issues 1 to 8) stands on today's data. Two unargued
choices, the floor of 7 and the kept recurrences, lack a written reason. I defend both keeps, give the mildest remedy for
each, and concede that each needs a curator decision, not just a note. One definition sentence (slides inside centres)
is false and is conceded as a text fix.

**1. The centre-set split (issues 2 d, 6 c) is the right split, and the fresh panel confirms it on the shipped folds**

- **Evidence.** Split auditor (same model on every scheme): shipped centre sets 0.702, leave
  one centre out 0.681 on the same 863 tumours, random folds 0.283 (0.251 on the 863). The fixed sets reproduce LOCO
  within 0.02 while training on 80%, so the set design does not bend the score. The centre effect is large: Cramér's V
  0.630 and LR 0.638 / 82.5% held out against 0.102 / 97.6% random (claim auditor). The precedent checker
  reproduces the recorded 0.632 exactly. Domain practitioner: a held-out referring centre "is what the upload service
  meets". Split auditor's tree walk: [PLACE.sets] -> **L-PLACE.sets** with `UnseenGroup`, matching the definition.
- **Rules.** USE-10 (a new entity: grouped split), SPLIT-29/30 (the hidden group), SPLIT-36 (tree walk), SPLIT-33
  (Should; the 1 x 5 departure is accepted with its reason: fixed sets cannot be repeated). Precedents: treehouse
  (5 sets, one repeat, never-tested rows) and cns (3 sets, 128 never tested), same curator, same week.
- **The 156 never-tested tumours.** TP-8 says it outright: "a class that a grouped split leaves out of a fold because few
  groups hold it is not a small class" (force_2020). The blind reviewer's main concern (15% of rows untrainable) came
  from its own GroupKFold, which put single-centre classes in test with no training rows. The shipped `_make_splits`
  never does that (asserted in code, verified by the claim auditor). Their being harder (0.46 against 0.25 under random
  folds) follows from the chosen leaf: an inherent warning, accepted with the decision, no new item.
- **Concession.** The `splits_comment` sentence "the array slide sits inside the centre" is false: 30 of 403 slides
  (131 tumours) cross centres. The matched removal test shows no leak where it can be measured: median 0.03, and nil for
  chondrosarcoma (0.009/0.009), osteosarcoma (0.052/0.050) and chordoma (0.174/0.115). The mean gap comes from
  neurofibroma and blood controls, where the random control cannot remove as many tumours as the slide mates hold. Under
  EV-3 a hit is a question; here the answer is a class-size confound. Mildest remedy (remedy ladder): rewrite the
  sentence with the 30 slides and the matched test. The split auditor recommends the same and finds that the data does
  not justify redrawing the sets.

**2. The diagnosis target (issue 1 e) stands; the chordoma name is a text fix**

- **Evidence.** The domain practitioner judges the diagnosis (histology plus tumour-specific molecular tests) a better
  target than the methylation class (USE-5): it is what the pathologist signs out. The claim auditor confirms the drops
  exactly: 14 NOS, 19 BCOR/CIC, and 25 in 8 diagnoses under 7. The BCOR/CIC drop holds on a second source, Koelsche et
  al. 2018: those tumours were assigned by methylation first, and the alteration was confirmed in 13 of 16. The devil's
  advocate rates the decision as standing.
- **Rules.** SEL-4 (Must: a clustering-drawn class is no target unless something outside the clustering defines it),
  USE-5, TP-7 (an established convention: WHO entities).
- **Concession.** For the 8 "dedifferentiated" chordomas, SD1's diagnosis is the class name. SD2 gives the histology as
  poorly differentiated (7) or conventional (1). The keep reason still holds: INI-1 loss in every case is a molecular
  definition outside the clustering, which is what SEL-4 asks. This is wording, not a label leak (devil's advocate:
  "a text fix, not a label leak"). Fixes: rename the class "poorly differentiated (INI-1 deficient)"; restate "62 of 65
  with the same counts" as "same names; counts differ by one in four classes"; add the domain practitioner's sentence
  that dropping BCOR/CIC takes away Ewing's closest mimics.

**3. Keeping both arrays with the marker (issue 3 a) is the call LEAK-39 leaves to the curator, and the route cannot be removed**

- **Evidence.** Recorded gap 0.099 (SE 0.038). The claim auditor's re-run with another seed gives 0.146 against 0.020,
  the same direction. The column auditor shows no harmonisation removes the route: array AUC is 1.000 on all probes,
  0.997 on probes that shift by 0.05 or less, and 0.917 at 0.02 or less. Five beta quantiles give only 0.593, so the
  route is probe-level, not a global shift that scaling could fix. EPIC-only would lose 45% of the tumours; 33 of 59
  diagnoses sit on one array.
- **Rules.** LEAK-39 (Must): a batch route that follows the classes is "the curator's call, with its measured size in
  the record". The size is recorded, and the marker `Class-dependent Recording` is set. Precedents (precedent checker):
  treehouse THR11 0.11 against 0.014, kept; cns material, kept; gallstone 0.77, dropped. This gap sits at treehouse's
  size, far below gallstone's.
- **Mildest change.** State the gap as a range, 0.10 to 0.15 by probe draw, instead of one number. No amendment is due
  (precedent checker).

**4. The task ships as is (issue 4 b): it is not near its ceiling on the shipped split, and no exploit beats an honest model**

- **Evidence.** Families spread from 0.310 to 4.291 (dummy). Task gamer, on the shipped splits: tuned LR 0.338, untuned
  LightGBM 1.40, RF 1.35. That is a 4x spread among real models (TP-3). The only gain, self-training on the test fold,
  loses to the tuned model (+0.073 per row; centre bootstrap −0.008 to +0.171). Row order, formats, copies, `site`, EM
  priors and test-fold standardising all found nothing. The blind reviewer's "near the ceiling" reading came from random
  folds (0.976 accuracy). On its own centre folds it got 0.705, and about 0.86 on trainable rows.
- **Rules.** TP-1, TP-3 (log loss spreads 10 to 20x across families). The register's only flags on this dataset, the
  TP-1/TP-3 opposite-outcome pair with soybean, do not apply: there a per-location mean matched every model (precedent
  checker). MET-5/MET-8: the domain practitioner and the claim auditor both confirm log loss as the fallback.

**5. The floor of 7 (unargued): the reason is missing, but the keep is defensible and the mildest change keeps the rows**

- **Concession.** Measured with the best model, diagnoses of 9 or fewer tumours are 11.9% of the scored rows and carry
  40.4% of the loss. Mean log loss is 1.06 for them against 0.21 for the rest (devil's advocate). The
  definition says this "is not re-measured". So the keep departs from TP-8's "about their share" without a written
  reason. That needs a curator decision.
- **The case for keeping.**
  - **TP-8 targets something else.** TP-8 (Must; narrows TP-5) aims `Too Small` at "a handful of units". Its cases are
    alvin, where 8 rows gave 51-54% of a window's loss, and parkinsons, with 2-3 per fold. Here the share comes from
    13 diagnoses and about 103 scored tumours.
  - **The 7 is the source's floor.** The floor is the source's own minimum per class (SEL-4's outside definition). The
    sibling cns kept its source's 8 on 12-09, the same day treehouse set 10.
  - **The fact that sets treehouse apart.** Treehouse's source has no floor. Its 12-09 decision also rested on a second
    measured fact: lower floors "raise the common classes' log loss". Nobody has shown that here.
  - **The loss may be the use case, not noise.** A rare diagnosis seen from a new centre with few training tumours is
    the hard case the upload service meets (domain practitioner: rare entities are where methylation helps). This is
    a reading I cannot prove: it is untested whether the excess loss comes from size or from the centre split.
- **Decisive experiment for the mediator.** On the shipped sets, does training without the 7-9 diagnoses change the
  log loss of the remaining classes? If it rises, keep them for training at least. If it stays flat, the difference from
  treehouse rests on the source floor alone.
- **Remedies, mildest first.**
  - a: keep the floor with the measured shares written down (the cns precedent).
  - c: a scoring floor of 10. The 7-9 diagnoses train but are not tested, the same mechanism as the 156 single-centre
    tumours. This answers TP-8's score-share concern without narrowing the task.
  - b: drop about 183 tumours. This is the strongest remedy, and the remedy ladder disfavours it while c resolves the
    same concern.
- **Recommendation.** a, or c if the curator reads 40% on 12% as TP-8's "large share".

**6. The 72 recurrences (unargued): keep them, and write the reason as a stated exception to SEL-7**

- **Concession.** SEL-7 (Must) names this group in so many words ("patients who come back with a recurrence"), the
  features are dated per row (`Batch`), and treehouse dropped its 228 later samples under it. No issue ever asked the
  question. Keeping them is a departure from a Must that needs a curator decision.
- **Why the keep is right.**
  - **SEL-7's purpose fails here.** The rule exists because such a label "is predicted by nobody". Here the source's own
    deployment is exactly this case. The validation cohort is "mostly representing relapsed and refractory soft tissue
    and bone tumours" from the same trials (INFORM, PTT2.0, MNP2.0), and 29 of 59 discrepant diagnoses were revised. A
    relapse's diagnosis is what the pathologist re-checks, not a known answer.
  - **The data shows no shift.** Recurrences score no worse than primaries of their diagnosis: −0.118 (SE 0.079) with
    selected linear, −0.004 (SE 0.088) with LR. Treehouse's relapses showed 0.118 against 0.036.
  - **Dropping them costs the other tumours.** The remaining test rows lose 0.013 (SE 0.009) to 0.020 (SE 0.007).
- **Rules.** P1/USE-1: the use case the source serves. "Exceptions and amendments" in `principles.md`: a departure kept
  with a documented reason. The remedy ladder: a note before a drop.
- **Recommendation.** The devil's advocate's option a, an issue for the curator with the facts above, plus a SEL-7
  amendment: the recurrence clause applies when the label is the first diagnosis and is not revised at the relapse.

**7. The column and marker decisions (issues 5, 7, 8; `site` kept) stand; two small cleaning fixes**

- **`Selection Bias` (issue 7 b).** It stands, and the paper strengthens it: the validation cohort is mostly relapsed and
  refractory, with 97.3% against 81.7% classified (devil's advocate, domain practitioner).
- **`manifestation` dropped (issue 8 b).** It stands: +0.0002 as a feature, and recurrences score like primaries
  (point 6). LEAK-13.
- **`site` kept.** This is now backed by data the record lacks. On the centre sets, `site_tissue` gives −0.0103
  (SE 0.0019) and the blank flag +0.0005 (SE 0.0006): the reverse of cns, where the location helped only through its
  blanks. That fact sets the case apart (precedent checker); it deserves one line in the notes.
- **Warnings (issue 5 A).** They stand: treehouse and cns accepted the same set.
- **Concessions, all fixes at no row cost (CLEAN-11, CLEAN-14, LEAK-13 consistency with the `DNA` drop).**
  - Blank `site` and `site_tissue` for the 10 blood controls. Their level is the class, the same reason `DNA` was
    dropped, and the betas recognise blood anyway, so the effect is nil.
  - Map four site synonyms and impossible levels (11 rows).
  - Set the front matter `required_split` to the grouped value, as cns has. This is metadata drift, not a decision.

**Judgment record (advocate's reading).**

```text
Verdict: ship after changes.
Validity: SEL-4 holds (diagnosis; chordoma name fixed); USE-10 / SPLIT-29 hold (centre sets ~ LOCO); LEAK-39 kept with
  marker at 0.10-0.15; SEL-7 departure (recurrences) for the curator, with a source-backed reason.
Value: TP-1/TP-3 hold (0.31 to 4.29; no exploit); TP-8 departure (floor 7) for the curator: a or c.
Quality: slide sentence, 62-of-65 wording, Blood site, site synonyms, required_split: text and cleaning fixes.
For the curator: floor of 7 (a / c / b); recurrences (keep with exception / drop).
```

**Rebuttal (to the critic)**

One new fact, read from Supplementary Data 2 (row
"chordoma (dedifferentiated)"). It gives the histology as "poorly differentiated chordoma (7/8; 88%)" and "chordoma
(1/8; 12%)", and says the class "is based on tumours with the histological diagnosis of poorly differentiated chordoma
... All cases of this methylation class lack INI-1 expression" (Hasselblatt 2016). No other new facts; the rest rests
on the panel reports.

**Critic 1, the floor: c against a. Conceded in part.**

- **Conceded.**
  - a lacks a written fact that sets sarcoma apart from treehouse.
  - cns is a weak counter-precedent, because it was not measured either.
  - The best model raises the share (40.4% on 11.9%), so "weak-model artefact" is gone.
- **Disputed: c is not plainly milder.** It trades one TP-8 concern for the critic's own point 4.
  - The tested rows of diagnoses with 9 or fewer tumours are about 103 (11.9% of 863).
  - Under c, the never-tested set grows from 156 to about 259 of 1,019 (25%).
  - Like the 156, these are the harder rows (1.06 against 0.21 mean log loss).
  - So c makes the score cover the easier, common diagnoses even more. The domain practitioner says the rare entities
    are where the classifier is consulted. That is a cost to USE-1, not a free fix.
  - TP-8's own remedy for a large share is `Too Small`, a call on the class. A scoring-only floor has no precedent.
    Treehouse dropped its classes; it did not keep them untested.
- **Position.**
  - **Decisive experiment.** Before choosing, run the experiment of my point 5: train without the 7-9 diagnoses and
    measure the other classes' log loss.
  - **If the loss rises,** that is treehouse's second fact reversed. It is the written reason a needs: keep the floor of
    7 and record the shares.
  - **If it stays flat, c over b.** The curator should see 156 against about 259 never tested, side by side, as the
    critic asks.

**Critic 2, recurrences: drop, or keep under a stated SEL-7 exception, decided jointly with cns. Conceded in part.**

- **Conceded.**
  - The letter of SEL-7 applies. The group is named, the rows are dated, and the label "may already be known".
  - A silent keep is not an option.
  - The +0.013 to +0.020 gain for the other rows is no reason under SEL-7 by itself.
  - One stance for the methylation pair (cns keeps 89) is right; decide it jointly.
- **Disputed: "the revisable diagnosis comes from the validation series, which the task leaves out".**
  - The use case is judged against the real setting (USE-8). The source's real setting is typing relapsed and
    refractory tumours, from the same trials (INFORM, PTT2.0) that supplied 38 of the 72.
  - That the reference recurrences carry a settled label is the selection the `Selection Bias` marker already names.
    It is no evidence that anyone held their label before the array.
  - The critic's "normally the diagnosis of the primary" is unverified. SD1 links no recurrence to a primary.
- **Recommendation.**
  - a: keep, with the source fact and an amendment proposed to SEL-7's recurrence clause (it applies when the label is
    the first diagnosis and is not re-tested at the relapse).
  - If the curator reads SEL-7 by its letter, b is the consistent outcome with treehouse and pheochromocytoma. I would
    not resist it, since the shift test shows the recurrences carry no different signal.

**Critic 7, the centre cost: 0.70 against 0.28. Conceded.**

- The figure is right: split auditor, LR with C 0.1 on 10,000 probes, 0.702 on the centre sets against
  0.283 on random folds (0.251 on the same 863).
- It agrees with the recorded 0.632 against 0.120 and the claim auditor's 0.638 against 0.102.
- The tcga mediator's +0.12 is the TCGA `sarcoma` record and must not be carried here.
- This number supports the centre-set split (my point 1). It is no argument against the record.

**Critic 5, the chordoma: rename, and are 7 of 8 poorly differentiated? Conceded, with one precision.**

- **Yes, 7 of 8 are poorly differentiated by histology.** Supplementary Data 2 says so verbatim (above). The class
  itself was built on poorly differentiated chordomas, and all 8 lack INI-1.
- **The precision: the 8th tumour belongs in the class.** WHO 2020 defines poorly differentiated chordoma by
  SMARCB1/INI-1 loss, so the eighth tumour, conventional by histology but INI-1 deficient, belongs to it too. The label
  is the molecular entity, not the clustering, and the SEL-4 keep holds.
- **Fix.** Rename the class "poorly differentiated chordoma (INI-1 deficient)". Note that one tumour's histology read
  conventional.

**The rest. Conceded.**

- **Critic 3:** state the trial cohorts as groups; no redraw of the sets; keep "processed in other labs" out of the use
  case.
- **Critic 4:** write the 156 and their 0.46 against 0.25 into "Not tested"; the tree-text fix is shared with cns and
  treehouse.
- **Critic 6:** the four site mappings, the blood-control site blanks, `required_split`, the controls wording, the
  missing-beta wording, the gap as a range (0.10 to 0.15 with the claim auditor's seed), and issue 6's stale
  `L-PLACE.random`.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

Read every report of the round, the record, `dataset.py`, TP-8, SEL-7 and LEAK-9; ran no model: every number comes from a named report.

**Position**

**Ship only after changes.** The task is real and the centre-set split stands. But two Must rules are departed from
without a written reason: TP-8 on the class floor of 7, and SEL-7 on the 72 recurrences. Each needs a curator
decision before shipping. The rest are repairs to the definition's own text: one false split sentence and two
inconsistencies with reasons the definition itself gives.

**Opening brief**

**1. The floor of 7 fails TP-8's test: on the best model the small diagnoses carry 40% of the score (TP-8, Must)**

* **Problem.** TP-8 keeps a rare class "whose rows carry about their share of the loss". On the shipped centre sets,
  the 13 tested diagnoses of 9 or fewer tumours are 11.9% of the scored rows. They carry 40.4% of the log loss of the
  best family (selected linear, 0.313), 3.4 times their share. Their mean log loss is 1.06, against 0.21 for the rest
  (devil's advocate).
* **A weak-model artefact? No.** The weak LR gives 36.7% (precedent checker). The best
  model raises the share instead of lowering it. That answers the precedent checker's open option c.
* **Precedents.**
  * alvin was retired at 51 to 54%.
  * treehouse set a floor of 10 on this same measurement: 22 to 62% of the loss on 4 to 19% of the rows (12-09,
    issue 10 A).
  * Per set, the 9-or-fewer share here runs from 17% to 49%. That range overlaps both precedents.
  * The kept 10-12 cases carried at most 22% of the loss (TP-8 cases row).
* **Why it was missed.** The definition says the share is "not re-measured on the diagnosis". The 7 is the source's
  minimum for a methylation *cluster*, carried over to a scored *diagnosis* without a test.
  * cns keeps its source's 8, but also without a measurement. So cns is no counter-precedent on the facts.
* **Remedy, mildest first.**
  * **c:** diagnoses under 10 train but are never scored. The rows stay as distractors, and the score rests on classes
    with enough test units.
  * **b:** a floor of 10, as treehouse. This drops about 23 diagnoses and about 183 tumours.
  * **a (keep the floor of 7):** acceptable only with a written fact that sets sarcoma apart from treehouse. Nobody has
    found one.

**2. 72 recurrences are kept and 70 are scored, against SEL-7's letter, with no reason written (SEL-7, Must)**

* **What the rule says.** SEL-7 drops a group when "the features are dated per row and the source shows that, for a
  group of rows it names, the label may already be known (patients who come back with a recurrence)".
* **The facts here.**
  * Supplementary Data 1 names the group (`Manifestation` = Recurrence, 72 kept rows).
  * Each row is dated (`Batch`).
  * A recurrence's diagnosis is normally the diagnosis of the primary, known before this array was run
  * 38 of the 72 come from INFORM and PTT2.0.
* **Precedents.** treehouse dropped its 228 later samples under this rule (12-04, issue 9 d). pheochromocytoma
  dropped its 221 recurrent patients. Neither record here, nor cns (89 recurrences kept), cites SEL-7.
* **The devil's advocate's case for keeping.** Recurrences are not read worse: −0.118 (SE 0.079) with selected
  linear. Dropping them costs the other tumours +0.013 to +0.020. The source's validation use is mostly relapsed
  tumours, whose diagnosis can be revised.
* **Why that case is not enough.**
  * SEL-7 asks whether anyone predicts the label, not whether the rows score worse.
  * A score gain for the other rows does not answer that question (memory rule: a gain for the other rows is not a
    reason).
  * The "revisable diagnosis" fact comes from the validation series, which this task leaves out. The reference
    recurrences carry the settled diagnosis.
* **Remedy.** A curator issue, decided together with cns (one stance for the methylation pair):
  * **b:** drop the 72, as SEL-7 and treehouse do;
  * **a:** keep them, with the source fact written into the definition and an amendment to SEL-7's recurrence clause
    proposed to the curator.

  A silent keep is not an option.

**3. The split sentence "the array slide sits inside the centre" is false, and the "centre" is the sender, not the lab (SPLIT-29, Must; EV-3)**

* **The facts.**
  * 30 of 403 slides carry tumours of two or more centres (131 tumours).
  * In every fold, 12 to 37 test tumours have a slide mate in training. 46 of them have a mate of the same diagnosis.
  * 56 of 166 array dates span centres.
  * Source: split auditor.
* **What this means.** The arrays were run centrally, so the held-out factor is the sender's case mix, fixation and
  era, not another lab's processing.
* **Groups are also mixed.** INFORM, PTT2.0 and MNP2.0 (about 100 tumours) are multi-hospital trials that share slides
  with other groups.
* **Measured effect.**
  * The matched removal test shows no leak for the larger classes: median 0.03. For example, chondrosarcoma
    0.009/0.009 and chordoma 0.174/0.115.
  * For neurofibroma and the blood controls it is confounded: 2.09 against 0.44, SE 1.03.
* **Remedy.** Replace the sentence with these counts and the matched test, and name trial cohorts as groups in the
  splits comment.
  * No redraw of `CENTRE_SETS`: the data does not justify one.
  * Keep the domain practitioner's "processed in other labs" reading out of the use-case text.

**4. The test leaves out the hardest 15%, and two centres are never tested; the record states the fact but not its size (inherent to L-PLACE.sets; TP-8)**

* **The size.**
  * 156 tumours of 17 single-centre diagnoses are never scored.
  * Under random folds they score 0.46, against 0.25 for the rest (split auditor). So the centre-set score
    covers the easier, multi-centre diagnoses.
  * Essen Dermatology and Friedrichshafen Dermatopathology are never a test centre (task gamer).
  * The blind reviewer, without our notes, rated this the first concern.
* **Interaction with point 1.** Option c of point 1 would add rows to the never-tested set. The curator should see
  both counts side by side.
* **Remedy.** No new item (inherent warning). Accept it with the decision, with the numbers written into "Not tested"
  and `fit_reason`.
* **Separate fix.** L-PLACE.sets says these rows "train in every split", while they train in four of five. That is a
  tree-text fix shared with cns and treehouse (cross note 4), not a change here.

**5. Two of the definition's own reasons are applied once and not the second time (LEAK-13; SEL-4/USE-1)**

* **`site = Blood`.**
  * It marks exactly the 10 blood controls (column auditor). `site_tissue = Blood` is the same.
  * `DNA` was dropped because "its `EDTA blood` is the blood control class". `site` carries that fact and ships.
  * The score effect is likely nil, because the betas recognise blood.
  * Remedy: blank the Blood level for the controls. 87 tumours already have no site, so the blank flags nothing, and
    no row is lost.
* **"Chordoma (de-differentiated)".**
  * Supplementary Data 1's label for all 8 is the methylation class's name.
  * Supplementary Data 2's histology is poorly differentiated chordoma for 7 and conventional chordoma for 1; the
    median age is 7 (claim auditor 1; domain practitioner gap 4).
  * BCOR/CIC was dropped because "the diagnosis may follow the class". Here the label is the class name. It is kept
    because INI-1 loss defines the entity, which holds.
  * Remedy: rename the class (poorly differentiated, INI-1 deficient). Say in the notes that one tumour's histology was
    conventional. Restate "62 of 65 with the same counts" as same names, counts off by one in four classes.

**6. Metadata and text that state the wrong thing (records.md `required_split`; CLEAN-11/CLEAN-14)**

* **`required_split`.** The record says `Random (IID)`. The shipped split is the grouped centre sets; cns has
  `Grouped (NON-IID)` for the same split. This is a metadata fix.
* **`site` levels.**
  * `upper limbs, femur` (4) and `upper limbs, thigh` (1) are impossible anatomy.
  * `subcutaneous` against `subcutis`, and `genital site` against `genital`, are synonyms.
  * Each is one centre's wording, so under the centre split it is an unseen test level and a centre fingerprint in
    training.
  * Remedy: four mapping entries. This is a cleaning fix, with no decision needed.
* **Smaller text fixes.**
  * "29 centres and studies, 28 of them non-tumour control tissue" reads as 28 centres, and blood is no tissue.
  * "Mostly on one array type": the missing betas are scattered, more per tumour on EPIC.
  * The array gap depends on the seed: state 0.10 to 0.13.
  * Issue 6's Resolved line still says `L-PLACE.random`.

**7. Not pressed: the task gamer's self-training, and the tcga comparison**

* **Self-training.** Pseudo-labelling the test fold beats a weak LR (0.521 to 0.438), but loses to a tuned one (0.338
  against 0.411; centre bootstrap −0.008 to +0.171).
  * It reads other test rows, which LEAK-9's protocol already excludes. So there is no definition change and no new
    note.
  * Its mechanism supports the split: same-centre test rows share a batch signature (train against test AUC 0.88).
* **The tcga comparison.** The tcga mediator's "+0.12 (0.46 to 0.58, about 26%)" is the `sarcoma` record (TCGA
  sarcoma, random patients), not this one.
  * This dataset's own centre cost is 0.70 against 0.28 (split auditor), far larger.
  * That fact is no argument against this record, and the mediator should not carry the +0.12 into it.

**Past decisions, my reading**

| Decision | My reading | Point |
|---|---|---|
| Issue 1 e: diagnosis as target | stands; the chordoma label needs a rename | 5 |
| Issue 2 d: five centre sets | stands; its sentence on slides falls | 3, 4 |
| Issue 6 c: `UnseenGroup` | stands | - |
| Issue 3 a: both arrays, marker | stands; state the range 0.10 to 0.13 | 6 |
| Issue 4 b: ship as is | stands | - |
| Issue 5 A: warnings | stands | - |
| Issue 7 b: `Selection Bias` | stands | - |
| Issue 8 b: `manifestation` dropped | stands as a feature decision; the rows it names are point 2 | 2 |
| Unargued: floor of 7 | falls | 1 |
| Unargued: recurrences kept | departs from a Must rule without a reason | 2 |
| Unargued: `site` Blood kept, `DNA` dropped | inconsistent | 5 |
| Unargued: `required_split` | stale | 6 |

**Rebuttal (to the advocate's opening brief)**

We agree on more than we disagree. Both of us say ship after changes, both want the slide sentence rewritten, and both
send the floor and the recurrences to the curator. The disputes are about which option each of those two decisions
should take, and about one number.

**Advocate 1 (the centre-set split): conceded.** The sets reproduce leave-one-centre-out (0.702 against 0.681), and
the slide sentence becomes a text fix. The 156 never-tested tumours are an inherent warning, as my point 4 already
says; I ask only that their measured difficulty (0.46 against 0.25) be written into "Not tested".

**Advocate 2 (target; chordoma): conceded.** The rename, the restated "62 of 65" and the sentence on what the BCOR/CIC
drop costs Ewing are the remedies I asked for.

**Advocate 3 (array route): the keep is conceded, one number is disputed.**
* The keep stands: LEAK-39 leaves the call to the curator, the marker is set, and no harmonisation removes the route
  (column auditor: AUC 0.917 even on probes that shift by 0.02 or less).
* The number: "re-run gap 0.146" is not a gap. 0.146 is what EPIC tumours put on EPIC-only diagnoses; the 450k
  tumours put 0.020 there, so the within-diagnosis gap is 0.126 (claim auditor).
* The range to write is therefore 0.10 to 0.13 (0.099 recorded, 0.126 re-run), not 0.10 to 0.15. That puts it at or
  slightly above treehouse's THR11 (0.11 against 0.014, a gap of about 0.10), not "at treehouse's size" below it.
  It is still far below gallstone's 0.77, so the keep is unaffected.

**Advocate 4 (ships, not near the ceiling): conceded.** Self-training is excluded by LEAK-9's protocol (my point 7).

**Advocate 5 (floor of 7): disputed. My remedy is c, and c holds whatever the advocate's experiment shows.**
* **"TP-8 targets a handful of units" misreads the rule.** TP-8 gives two separate grounds for `Too Small`: "when the
  short classes carry a large share of the score (alvin ...) *or* a test fold holds only a handful of units in all".
  - The 40.4% on 11.9% of the rows falls under the first ground, not the second.
  - The keep clause is "about their share of the loss". 3.4 times the share is not that.
  - Its kept cases carried 4.8% to 22% of the loss; here the share is 40%, and 17% to 49% per set.
  - The definition itself says the nine diagnoses of 7 tumours have 2 or 3 tumours per test fold. That is the handful.
* **"The 7 is the source's floor, as cns kept its 8."** The 7 is the source's minimum for a methylation *cluster*,
  which SEL-4 led us to drop as the target. The target is now the diagnosis, which the source never put a floor on.
  cns kept its 8 without measuring the share, so a precedent decided without the number does not outweigh the number
  now measured here.
* **"treehouse also rested on the common classes' loss."** The treehouse CC line (12-09) gives both facts joined by
  "and", and the share fact alone is what TP-8 names. I accept that nobody has measured the second fact here, and I
  support the advocate's experiment (train without the 7-9 diagnoses, score the rest).
* **Why c holds either way.** Under option c the 7-9 diagnoses keep training; only their scoring stops. Whatever the
  experiment shows about the common classes, c leaves training as it is and removes only the score concentration.
  The experiment can only decide between a and b; it does not touch c.
* **"The excess loss may be the use case."** The advocate says this is untested. The domain practitioner puts one
  confident error at about 0.2 of a set's mean log loss, so with 2 or 3 test tumours a class, a few rows move the
  ranking.

**Advocate 6 (recurrences): disputed on the reason, conceded that it is a weighing call for the curator.**
* **The revision fact comes from the wrong rows.** "29 of 59 discrepant diagnoses revised" is about the validation
  cohort, which this task leaves out. The 72 reference recurrences carry the settled diagnosis. No fact shows that any
  of them differs from its primary's diagnosis, so the proposed amendment ("not revised at the relapse") is a
  condition nobody can check on these rows.
* **The facts measured are real but answer other questions.** "No shift" (−0.118, SE 0.079) and "+0.013 to +0.020 for
  the others" are measured. SEL-7 asks whether the label was known when the features were recorded; neither number
  answers that. A gain for the other rows is no reason to keep rows a rule drops.
* **What I concede.** The source's deployment (typing relapsed tumours) is a real fact a second curator could weigh
  the other way. So this is a reopen with both options, decided jointly with cns (89 recurrences kept).
* **My recommendation.** b (drop), unless the curator adopts the SEL-7 amendment as a rule change. That is the
  curator's call, not ours.

**Advocate 7 (columns and markers): conceded.**
* `site_tissue` helps on the centre sets (−0.0103, SE 0.0019) and its blank flag adds nothing. That sets it apart from
  cns; one line in the notes, as the advocate says.
* Caveats: only `site_tissue` was tested, not the 186-level `site`, and only with a linear model. The −0.010 includes
  the Blood level, which marks the class; the betas recognise blood anyway, so blanking that level should cost
  little.
* The Blood blanking, the four site mappings and `required_split` are agreed fixes.

**Where this leaves the curator.**
* Floor: a or c, where I hold c.
* Recurrences: keep with an exception, or drop, decided with cns; I hold drop unless SEL-7 is amended.
* Everything else: text and cleaning fixes both sides accept.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

Scope: `dataset.py`, the generated README, the record's front matter and `## Comments`; not the review. Data: the built table (1,019 x 405,846) and its splits, Supplementary Data 1 and 2, the matrices' headers. Model: L2 logistic regression (C=1, standardised, mean-imputed) on 10,000 random probes (seed 0).

**Verdict**
The definition's counts, its split construction and its metric reason hold on the data and the paper. Two claims are refuted, both small: the "diagnosis = histology" claim has an exception the definition doesn't name (the dedifferentiated-chordoma label is the class name), and the record's `required_split` contradicts the shipped split. The array-route numbers are seed-dependent but point the same way. Nothing refuted touches validity at a Must level.

**Refuted or partly refuted (ranked)**

1. **"For 62 of the 65 classes [the diagnosis] matches Supplementary Data 2's histological diagnoses with the same counts"; "the 8 dedifferentiated chordomas are kept, as their diagnosis follows INI-1 loss shown for every case"** (curation_comments Target; Decision 1; claims 11, 41). Partly refuted.
   - SD2's histology for the class `chordoma (dedifferentiated)` is "poorly differentiated chordoma (7/8)" and "chordoma (1/8)". SD1's `Diagnosis` gives "Chordoma (de-differentiated)" for all 8, which is the class name, so for this class SD1's diagnosis follows the methylation class. That is the reason the BCOR/CIC rows were dropped. The SD2 class summary does confirm INI-1 loss in all cases, and the paper never says "poorly differentiated". The WHO separates poorly differentiated chordoma (SMARCB1/INI-1 loss, children) from dedifferentiated chordoma (high-grade sarcomatous component, adults), and SD2 gives a median age of 7.
   - Other count differences beyond the three the text allows. SD2's `undifferentiated sarcoma` class lists myxofibrosarcoma 8/26, while SD1 has 7. Together with the noted MPNST, SFT and mesenchymal chondrosarcoma off-by-ones and BCOR/CIC, "same counts" holds for fewer than 62 classes. The names match; the counts do not always.
   - What changes: label wording, and one tumour whose histology SD2 gives as conventional chordoma but which ships as dedifferentiated. Validity impact is small (8 rows, 0.8%). The keep reason "follows INI-1 loss" is sound for a molecularly defined entity.
   - Mildest remedy: rename the class "Chordoma (poorly differentiated, INI-1 deficient)", or say in the notes that SD1's label is the class name and SD2's histology is poorly differentiated (7) or conventional (1). Restate the 62-of-65 claim as "same diagnosis names; counts differ by one in four classes".
2. **Record front matter `required_split: Random (IID)`** (claim 33) against the definition's centre-held-out `UnseenGroup` split and `L-PLACE.sets`. Refuted as a description of the shipped split. This is record/definition drift. Remedy: set the record's `required_split` to the grouped value the vocabulary uses for held-out groups (or whatever value the place-set leaf maps to).
3. **task_summary.row: "sent by 29 centres and studies, 28 of them non-tumour control tissue"** (claim 3). Wording only: it reads as 28 of the centres. Also, 10 of the 28 are EDTA blood, which the definition's own Controls note says is not tissue. Remedy: "...29 centres and studies; 28 rows are non-tumour controls (blood, muscle, reactive tissue)".

**Holds with different numbers (seed or scope)**

4. **Array route** (claim 16, issue 3 claim 42): the claim is EPIC tumours 0.126 vs 450k 0.039 of probability on EPIC-only diagnoses, 450k 0.066 vs EPIC 0.018 on 450k-only, and under random folds 0.042 vs 0.012. My re-run (another random 10,000 probes, 679 tested tumours of the two-array diagnoses): 0.146 vs 0.020, 0.058 vs 0.013, and random folds 0.025 vs 0.003. The direction holds and the centre split amplifies the route about 5x over random folds; the gap is larger than stated (0.126 against 0.099). The magnitudes depend on the probe draw. Changes nothing; the text could say "about 0.1 to 0.13".
5. **Closest pairs "Pearson 0.98 to 0.99 are blood controls"** (claim 13): the top 10 pairs are all blood-control pairs, at r 0.994 to 0.996 on 50,000 random probes. Holds; the r range depends on the probes used.
6. **Missing values "18,544 betas in 7,255 probes, at most 232 in a tumour"**: stated for the 1,077. On the shipped 1,019: 17,275 in 6,909 probes, max 232. Consistent. Exact 0/1 betas: 0.46% (claim 0.47%).

**Holds (tested)**

| claim | test | result |
|---|---|---|
| 1,019 rows, 59 diagnoses (56 + 3 controls: blood 10, muscle 8, reactive 10), 29 centres | built table | holds |
| largest chondrosarcoma 60; nine diagnoses of 7 = 6.2% of rows; 23 of 9 or fewer = 18% | value counts | 60; 9 / 6.18%; 23 / 17.96% |
| dropped 14 NOS, 19 BCOR/CIC (all of both classes, 8 + 11), 25 in 8 small diagnoses | `reference_labels` on SD1 | holds |
| 458 450k / 561 EPIC; all 1,077 reference names in GEO headers (485 / 592) | matrix headers; rows matched to samples on 2,000 probes (1,019/1,019 unique) | holds |
| 33 of 59 diagnoses on one array type, 320 cases | crosstab | holds |
| 408,768 GEO probes; 2,926 filtered (1,681 SNP, 1,283 non-unique, 38 both); none on X/Y or the EPIC-missing list in GEO; 405,842 kept | parquet index vs filter files | holds |
| no constant probe; no identical tumours | min = max per probe; correlation = 1 | 0; 0 |
| betas give the array away (AUC 1.00) | 5-fold LR on 10k probes | 1.000 |
| 17 single-centre diagnoses, 156 tumours, never tested; 863 tested (164/175/175/178/171) | shipped splits | holds exactly; the never-tested rows are exactly the single-centre diagnoses |
| every tested diagnosis has a training tumour; no centre on both sides; 4 to 7 centres per test side; 25/25/30/29/19 diagnoses per set | shipped splits | holds |
| 20 diagnoses take 90%+ from one centre; Cramér's V 0.63 | crosstab | 20; 0.630 |
| centre alone 31% accuracy vs 6% from the shares | in-sample majority per centre | 32.5% vs 5.9% (claim presumably out-of-sample) |
| LR 0.63 / 84% with centre held out vs 0.12 / 98% random, same 863 | model run | 0.638 / 82.5% vs 0.102 / 97.6% |
| dummy 4.29 on centre sets | train-prior dummy | 4.291 (per set 4.05 to 4.73) |
| collection Jul 2013 to Jan 2019, 64 undated | SD1 `Batch` | holds |
| manifestation blank for all 28 controls and 23 tumours | SD1 kept rows | holds |
| DNA `EDTA blood` = the blood controls | crosstab | 10/10, no tumour |
| paper quotes ("individual/different patients", the 20,000 most variable CpGs, 7-case floor, 29/59 revised, 428,230 probes, removeBatchEffect) | Europe PMC full text | all present |
| metric: 1.95% / 0.65% error, multi-class AUC 0.99, Brier 0.05 in Methods "Classifier development"; none named as the criterion; the 0.9 cut-off decides classifiable or not | Europe PMC full text | holds. The calibration's penalty was tuned on the Youden index at the 0.9 threshold, which is a calibration choice and no class metric, so MET-7 holds. The fallback `log_loss` (MET-5) stands; `task.json` has no scoring inputs, and the dummy scores on every fold. |

Implied claims tested: the features known at the prediction point (betas, site) hold. `site` is missing for 87 tumours; the missingness follows the centre (Heidelberg Radiation Oncology 21/27, Kiel 16/92, Münster Pathology 10/28) more than the diagnosis (chordoma 20/59), and the centre split holds that out, so I found no class-recording leak. `site = Blood` / `site_tissue = Blood` marks exactly the 10 blood controls, which the betas recognise anyway (noted). No row is a copy across the split.

**Untested (and why)**
- Within-diagnosis centre AUC 0.92 / 0.82 vs permuted, StratifiedGroupKFold's ~43 untrainable tumours, the matched-removal numbers of the answers (claims 20, 37, 38, 40): costly and not decisive for any claim I could refute. My centre-vs-random gap reproduces their direction.
- The task-family spread 0.310 to 1.582 and the 93%-of-skill figure (claim 43); the manifestation +0.0002 effect (claim 12); the 40 shared CNS arrays (claim 18): needs the CNS series.
- Validation-series figures (106/428, 263/322; claim 34): SD3 is not in the warehouse.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

Read `dataset.py`, the record's front matter and `## Comments`; not the review. Supplementary Data 1 read directly; the probe families on the shipped frame.

**Verdict: no leak in the probe families or the betas. One leak-like inconsistency in `site` (the `Blood` level is the
blood-control class, the same reason `DNA` was dropped) and a small cleaning gap in `site` (impossible anatomy and
synonyms left as distinct levels). The array route stands as the record measures it.**

**Files of the release**

GEO suppl: two processed matrices (read), two signal-intensity matrices and `GSE140686_RAW.tar` (left out, reason
given: the processed betas are per sample). GEO matrix folder: the two series matrices (`-GPL13534_series_matrix`,
`-GPL21145_series_matrix`) are not named in `download_description`; they carry only `tissue` and `material
preparation` (the record's assessment), and the material is dropped anyway, so no finding beyond a missing sentence.
ESM: Supplementary Data 1 and 2 read; 3 (validation) left out with a reason.

**Column table**

| column / family | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| `diagnosis` (target) | SD1 `Diagnosis`, synonyms joined | target | dictionary string | fine | - |
| `centre` | SD1 `Supplier`, referring centre | group column, not a feature (`group_columns`) | category | fine | SPLIT |
| `site` | SD1 `Site`, cleaned | yes, sent with the specimen | category, 186 levels on all rows, 87 kept missing | `Blood` level = class; residual impossible/synonym levels | CLEAN-22 / LEAK (circular), CLEAN-11, CLEAN-14 synonyms |
| `site_tissue` | first part of `site` | yes | category, 7 levels | `Blood` = Control (blood) 10/10 (same as above) | as `site` |
| cg probes, 405,842 | GEO per-sample betas (minfi preprocessIllumina) | yes | float32, no constant probe (sd<1e-3: 0; sd<0.01: 1,252, kept, fine) | fine; array route as noted | LEAK-13 note |
| ch. (non-CpG) probes | - | - | none in GEO's matrix (all 408,768 are `cg`) | n/a | - |
| rs (SNP genotyping) probes | - | - | none in GEO's matrix | n/a | - |
| X/Y probes | sex chromosomes | - | 0 of the 11,551 listed in GEO's matrix | n/a (sex would be known at diagnosis anyway) | - |
| SNP-near-CpG probes | genotype-driven betas | - | 1,681 of 7,998 in GEO's matrix, dropped | fine | paper's filter |
| non-unique probes | cross-hybridising | - | 1,283 of 3,965 in GEO's matrix, dropped; no wider cross-reactive list (Chen 2013 / Pidsley 2016) applied, as in the paper | fine | paper's filter |
| 450k-not-on-EPIC probes | array route by presence | - | 0 of 32,260 in GEO's matrix | n/a | - |
| all-missing probes | - | - | 0 | fine | CLEAN-5 |
| array-route by missingness | probes missing on one array only | - | 0 probes >=95% missing on either array; 3 probes >=50% on one and <=5% on the other | fine (no route family) | - |
| array-route by level | probes whose beta shifts with the array within a diagnosis | yes | 18 two-array diagnoses with >=3 per array: 34,448 probes shift >0.05, 6,344 >0.1, 808 >0.2, 172 >0.3 | kept with the record's note | LEAK-13 / CDR marker |
| exact 0/1 betas | background-correction zeros | - | 0.61% of 450k cells, 0.35% of EPIC | follows the array; kept (as the record) | - |
| dropped: `Manifestation`, `Methylation Class Name`, `Batch`, `DNA`, tumour cell content, `IDAT`, `Colour` | - | - | not in the frame (schema has 4 non-probe columns) | correctly dropped | - |

**Findings, ranked**

1. **`site == "Blood"` is the blood-control class (10 of 10, the only rows with it; `site_tissue` `Blood` the same).**
   The definition drops `DNA` because "its `EDTA blood` is the blood control class"; `site` carries exactly that
   fact and ships. The specimen type here is the class's definition, not a place a tumour grew. Score effect is
   likely nil (the betas recognise blood: the closest tumour pairs are blood controls), so this is a consistency
   point, not a score leak. Options: (a) blank `site`/`site_tissue` for the blood controls (87 tumours are missing
   too, so the blank flags nothing), with a sentence beside the `DNA` reason; (b) keep with a `Potential leak, kept
   on purpose:` note saying the betas carry it too; (c) drop the 10 blood controls (a blood draw is no sarcoma
   specimen). Recommend (a): the same reason the record already applies to `DNA`, no row lost. The reactive-tissue
   controls' site (`Soft tissue, trunk, paraspinal`, 10 of 10, all Heidelberg Neuropathology) is shared with 13
   tumours, so it is no flag.
2. **`site` keeps impossible anatomy and synonyms as their own levels (cleaning, CLEAN-11 / CLEAN-14).**
   `Bone, limbs, upper limbs, femur` = 4 clear-cell chondrosarcomas, all Basel Pathology (the record notes them and
   keeps them "as written"); `Soft tissue, limbs, upper limbs, thigh` = 1 angioleiomyoma, Nijmegen; `Soft tissue,
   trunk, back, subcutaneous` = 6 lipomas, Heidelberg Neuropathology, beside `... back, subcutis`; `... pelvis,
   genital site` (1) beside `... pelvis, genital` (11). Each is one centre's wording, so under the centre split it is
   an unseen level on the test side and a centre fingerprint in training; mapped, the femurs join the existing
   `Bone, limbs, lower limbs, femur`. A femur is not in the upper limb, so the "upper limbs" part is impossible, and a
   synonym of a level is that level. Remedy: four more entries in the site mapping (`upper limbs, femur` and
   `upper limbs, thigh` -> `lower limbs`, `subcutaneous` -> `subcutis`, `genital site` -> `genital`). Effect on the
   score: negligible (11 rows); it is the expert state.
3. **Array route (confirmed, not new).** Within diagnosis, 808 probes shift by more than 0.2 between EPIC and 450k.
   Dropping shifted probes does not remove the route: array ROC AUC (5-fold LR, 10,000 random probes, NaN->0.5) is
   1.000 on all probes, 0.997 on probes with |shift| <= 0.05 and no missing value, 0.917 with |shift| <= 0.02; five
   beta quantiles per tumour give only 0.593, so it is probe-level, not a global distribution shift. This adds one
   harmonisation the notes did not list (dropping array-shifted probes) to the "no harmonisation within a tumour
   removes the route" list; it supports the kept-with-note decision. No action beyond optionally citing the number.
4. **Missing betas are not "mostly on one array type" at probe level (wording).** On the 1,019 kept tumours: 17,275
   missing cells in 6,909 probes, 10,896 on EPIC and 6,379 on 450k (per tumour median 13 vs 7); no probe is missing on
   >=95% of either array, only 3 are array-split at 50%/5%. The missingness is scattered per tumour (highest by centre:
   Freiburg Neuropathology 41.5, Cologne 32.2 per tumour; by material FFPE 16.9, frozen 18.2, blood 10.4), so it
   follows sample quality and the array, not a recording by class; the record's counts are on all 1,077 cases
   (18,544 in 7,255). Remedy: none needed; if the sentence is touched, say "more per tumour on EPIC" rather than
   "mostly on one array type".
5. **`site` missingness follows the centre, not the diagnosis within a centre (fine).** 87 kept tumours missing:
   Heidelberg Radiation Oncology 21/27 (chordoma 15/18, chondrosarcoma 6/8), Kiel 16/92, Münster Pathology 10/28
   (all Ewing), Hamburg Neurology 6/8. Diagnosis-level shares (chordoma 0.34, de-differentiated chordoma 0.50) come
   from those centres; within a centre the shares do not split by diagnosis beyond small counts. Under the centre split
   this is a centre trait. No action.
6. **Site granularity is a centre trait** (mean depth 1.0 to 4.0 parts per centre). Not a leak under the centre split;
   noted only.

Nothing found: no non-CpG, SNP genotyping, X/Y or EPIC-absent probes in the shipped columns; no all-missing or constant
probe; no column known only after diagnosis; dropped columns are absent from the frame.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

Read `dataset.py`, the record's front matter and `## Comments` (not the review), the split tree and the split and use-case rules. Data: the shipped frame and folds, each row mapped back to its Supplementary Data 1 case by five exact beta values (1,019 of 1,019 unique), which gives the slide, the array date and the array type per row. Model in all experiments: multinomial logistic regression, C = 0.1, 10,000 random probes (seed 0), missing betas mean-imputed.

**Verdict: right with notes**

Holding out referring centres in fixed sets matches the stated use case (a centre the classifier was not built from)
and the measured centre effect; the fixed five sets score like leave-one-centre-out, so the set design does not bend
the score. One factual sentence of the `splits_comment` is wrong (slides do cross centres), the record's
`required_split` still says `Random (IID)`, and the leaf's text and the implementation disagree on whether the
single-centre rows train in every split.

**Tree walk (SPLIT-36)**

* Collection type: the record has `Experimental Results` with `Samples: No Time Dimension` (port of 2026-12-01, the
  `sarcoma` precedent). A clinic's case series labelled by diagnosis would fit `Clinical study` as well; both reach the
  same step ([EXP.meets] "another laboratory, site or instrument" or [CLI.meets] "another hospital or site" -> Place step),
  so the choice does not change the leaf.
* [EXP.meets]: the use case as written in `task_summary` ("a pathologist at a centre whose tumours the classifier was not
  built from uploads ...") answers "another site". The source supports it: a public upload service, and a validation
  series that came after the reference set. Against it: USE weighed factor "an entity seen before", since the 29 centres
  (Heidelberg units among them) also upload. The screening's use case had no centre clause; it was added with the split
  decision (2026-12-04). I read it as a use case the source backs, not one rephrased to excuse a gap, because it makes the
  task harder, not easier (0.70 against 0.28 log loss, below).
* [PLACE.several]: 29 centres and studies, but the enough-groups check ("every test fold can hold whole groups with
  every class present") fails: 17 diagnoses (156 tumours) come from one centre only. So "no" -> [PLACE.sets]: with the
  single-centre rows kept out of testing, the other centres fill five sets of 164 to 178 scored tumours (>= 33), and every
  tested diagnosis keeps training rows from another centre (verified: `_make_splits` asserts it). ->
  **L-PLACE.sets**, which is the definition's `split_leaf`, with `UnseenGroup` as its time basis. Matches.
* Note on the tree's wording (for whoever owns `split_tree.md`, not this dataset): [PLACE.several] reads "Does the data
  contain several of those places?", which 29 centres answer "yes" (-> L-PLACE.groups) unless one reads the
  enough-groups check into it. The answer that leads here is "no, not enough by the check". Not a finding against the
  definition.

**Checks with numbers**

**Folds (shipped splits)**

| fold | train | test | sits out | train share | test diagnoses | test centres | test EPIC | train EPIC | test median year | train median year |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 828 | 164 | 27 | 0.81 | 25 | 7 | 0.66 | 0.51 | 2017 | 2016 |
| 1 | 804 | 175 | 40 | 0.79 | 25 | 4 | 0.23 | 0.63 | 2015 | 2016 |
| 2 | 827 | 175 | 17 | 0.81 | 30 | 4 | 0.59 | 0.54 | 2016 | 2016 |
| 3 | 805 | 178 | 36 | 0.79 | 29 | 6 | 0.24 | 0.62 | 2015 | 2016 |
| 4 | 812 | 171 | 36 | 0.80 | 19 | 6 | 0.92 | 0.45 | 2017 | 2016 |

All counts agree with the definition (164/175/175/178/171; 863 tested; 156 never tested; 17 single-centre diagnoses).
SPLIT-33: one label per tumour, a training side of about 800 units -> the 10 x 3 tier; shipped 1 x 5 fixed sets,
accepted as `splits_dimensions_off_protocol` with its reason (fixed sets cannot be repeated). Holds.

Array type and year: the array follows the year completely (450k 2013-2016, EPIC 2016-2019), and the test sets differ
from their training sides in array mix (EPIC 0.23 to 0.92 against 0.45 to 0.63), as the definition says. Fold 4 is
92% EPIC (Nijmegen, Basel and others, all 2016-2017), folds 1 and 3 mostly 450k (Heidelberg Neuropathology, Jena,
Cologne). So the centre split is in part an array and era split; this is stated in the leak note and not a new problem.

**Scheme comparison (same model on every scheme)**

| scheme | folds | scored rows | log loss (row-weighted) | SD over folds | accuracy |
|---|---|---|---|---|---|
| shipped centre sets | 5 | 863 | 0.702 | 0.19 | 0.852 |
| leave one centre out (tested where the diagnosis trains elsewhere) | 27 | 863 | 0.681 | 0.72 | 0.856 |
| random stratified 5-fold | 5 | 1,019 | 0.283 | 0.016 | 0.979 |

On the same 863 tested tumours: LOCO 0.681, random folds 0.251. The 156 never-tested tumours score 0.46 under random
folds against 0.25 for the others, so leaving them out of testing removes harder-than-average rows (noted as "not tested"
in the definition; their absence makes the test easier on that axis).

Reading: the fixed sets reproduce leave-one-centre-out within 0.02 while training on 80% instead of about 95%, so the set
design costs little; the centre effect itself is large (0.70 against 0.28). Per-centre scores spread widely (Kiel 1.51,
Rotterdam 2.20, Münster Neuropathology 1.66, Würzburg 1.27; INFORM 0.12), which is why the set scores spread 0.19 across
folds against 0.016 for random folds; the accepted `groups_test_groups_few` warning names this.

**Recurring entities and hidden groups**

* One tumour per patient (source: "All samples ... are from individual/different patients"); no patient key needed.
* **Slides cross centres (the splits_comment says they do not).** "The array slide sits inside the centre, so the centre
  split holds out slide mates too" is false: 30 of 403 slides carry tumours of two or more centres (131 tumours), and in
  every fold 12 to 37 test tumours have a slide mate in training, 46 of them (5% of the tested) a slide mate of the same
  diagnosis. The shared slides are filled by diagnosis: chordoma and chondrosarcoma slides mix Heidelberg Radiation
  Oncology with Tübingen, Göttingen, Münster Neuropathology, Kiel, Freiburg and Gera; a blood-control slide holds MNP2.0,
  PTT2.0 and INFORM; clear cell sarcoma slides mix Heidelberg and Jena Pathology. Array dates are shared
  too (56 of 166 dates span centres).
  Does it carry the label? Removing from training only the same-diagnosis slide mates of the 46 affected test tumours,
  against removing as many random same-diagnosis tumours from other slides (3 seeds): 2.09 against 0.44 mean log loss on
  the 46 (shipped 0.34), difference 1.65, SE 1.03, **median 0.03**. The mean comes from
  neurofibroma (11.8 against 0.70) and blood controls (5.07 against 0.58), small classes where the slide mates are most of
  the class's training tumours and the random control cannot remove as many (its pool is smaller than the mates); for the
  larger classes the gap is nil (chondrosarcoma 0.009/0.009, osteosarcoma 0.052/0.050, chordoma 0.174/0.115). So no
  slide-mate leak is shown beyond the class-size confound; the sentence is wrong, the effect is unmeasured for the small
  classes.
* Centre vs study: the groups mix referring institutions with studies run from Heidelberg (INFORM, PTT2.0, MNP2.0)
  and several Heidelberg units (Neuropathology, Pathology, Radiation Oncology) sit in different sets. Their tumours share
  slides (INFORM-PTT2.0, INFORM-Heidelberg Neuropathology, Cologne-PTT2.0, ...). A study can enrol patients from centres
  that are also groups, so "unseen centre" is approximate for those rows. One patient per tumour holds, so this is no
  patient leak; it is a softer group boundary. No remedy proposed beyond saying so.

**Time**

Not a temporal task: the diagnosis of a profiled tumour does not change, the array date is dropped, and the time basis
names a later array as untested. The time probe was not run (the date is not in the frame). Array type and era move
together and both differ between the sets (above); the definition already ties this to the array route.

**Problems, ranked**

1. **The `splits_comment` claims slides sit inside centres; 30 slides (131 tumours) cross centres and 46 tested tumours
   have a same-diagnosis slide mate in training.** Evidence above; the matched removal test shows no leak for the larger
   classes (median 0.03) and is confounded for neurofibroma and blood controls. Rule: P4 honest evaluation, LEAK hidden
   groups / SPLIT-29 (an entity, the slide, shared across the split), EV-3 (a hit is a question). Mildest remedy: correct
   the sentence (state the 30 slides, the 46 tested tumours and the matched test). Stronger option for the curator:
   drop the 46 tumours' same-diagnosis slide mates from training in their fold (removes the overlap, costs 4 to 20
   training rows per fold), or merge slide-linked centres into one group before the sets (would redraw `CENTRE_SETS`).
   Recommendation: the sentence fix; the data does not justify redrawing the sets.
2. **Record front matter `required_split: Random (IID)` against the shipped grouped split** (the definition's regime is
   `grouped_non_iid`, `task.json`). Record/definition drift; remedy: set the record's required split to the grouped value
   the vocabulary uses for a held-out place.
3. **Leaf text vs implementation on the single-centre rows.** `L-PLACE.sets` (and [PLACE.sets]) says the rows of
   classes one place holds alone "train in every split"; `_make_splits` (as in `cns_tumor_methylation_classification`)
   drops them from training while their centre is held out, so they train in four of five splits. The implementation is
   the right one (otherwise the held-out centre's other tumours would sit beside its own rows in training); the leaf's
   wording should say so. A tree-text fix, shared by the three place-set datasets, not a change here.
4. **The 156 never-tested tumours are harder than the tested ones** (0.46 against 0.25 log loss under random folds), so
   the centre-set score covers the easier, multi-centre diagnoses. Inherent to the chosen leaf and already in
   `fit_reason` and "Not tested"; propose acceptance with the decision, no new item.

Nothing found against: the leaf, the time basis, the use-case regime (new centre), the fold sizes and the class
coverage of every test side, the 1 x 5 protocol departure, and the claim that the set split approximates holding out one
centre at a time.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

Role: the consulting soft-tissue and bone pathologist who uploads a tumour's methylation array to the sarcoma classifier (molecularsarcomapathology.org) as a second opinion on a histological diagnosis. Read `dataset.py` and the record's `## Comments`, not the review; ran no model; read Supplementary Data 1 and 2.

**Verdict**

**Fit: approximate (agrees with the definition).** The inputs and the prediction are what the classifier does at
diagnosis, and the held-out-centre split is what I would face; the gap is that the rows are prototypical reference cases
that the classes were built around, while the cases I actually upload are the doubtful ones. **Metric scores the
decision: yes**, with one note (below). Nothing I found argues against shipping.

**The five questions, as the pathologist**

1. **Inputs at the moment of prediction.** I have the array (betas) and the site, so both are fair (USE-3, USE-6).
   The model does not have these, which I would always have:
   * **Age and sex.** Supplementary Data 2 gives the median age per class from under 1 year (infantile fibrosarcoma),
     1 (rhabdoid), 7 ("dedifferentiated" chordoma) up to 72 to 82 (undifferentiated sarcoma, atypical fibroxanthoma /
     pleomorphic dermal sarcoma, cutaneous SCC). Age is a strong prior in sarcoma typing. The source gives it only per
     class, never per case, so it cannot be added. This makes the task harder than my real decision, but it does not
     make it wrong: the source's classifier uses the methylation alone too.
   * **The histological differential and IHC.** I upload to confirm or revise a working diagnosis, so my real question
     is "which of these 2 to 4 types", not "which of 59". The benchmark asks the open question, which is what the tool
     answers, so it fits the tool and not my whole workflow. No change is possible: the source does not publish the
     working diagnosis of the reference cases.
   * **The copy-number profile.** The upload report shows a CNV plot from the same array (for example MDM2 amplification
     for well-differentiated / dedifferentiated liposarcoma). It comes from the intensities, which are not shipped.
     The betas carry part of it. I would not add it.
   Dropping `manifestation`, the centre, the DNA material, the tumour cell content (a model estimate from the same
   profile) and the methylation class is right from my side: I would not enter the class, and the purity is an
   output of the report, not an input.

2. **Target.** The diagnosis (histology plus tumour-specific molecular tests) is what I sign out and act on, so it is a
   better target than the methylation class (USE-5). It is a near relabelling of the class, though. Supplementary
   Data 1 writes the diagnosis in the classifier's own words for the molecularly defined groups ("Small blue round cell
   tumour with CIC alteration" 11, "... BCOR alteration" 8 is the same text as the class), and the definition counts
   the same diagnoses with the same counts for 62 of 65 classes. The change makes the label more honest; it does not
   make the labels independent of the clustering. This is the Selection Bias the record already carries, not a new
   problem. I want a probability per class: the source reports a calibrated score, and I act on it with its 0.9
   cut-off.

3. **Row and test data.** One row is one tumour, one patient, one sign-out decision: it matches. Testing on referring
   centres the model was not built from is what the upload service meets: tumours from outside Heidelberg, processed
   in other labs (USE-10: a new entity, a grouped split). The test cases are not what I would face in one respect:
   they are resolved, prototypical cases (97.3% histology-class agreement), while the source's validation series of
   428 real uploads got no class for 25% and disagreed with histology for 59 of 322 classified. The benchmark measures
   the easy part of my problem. Named in `fit_reason`; this is what keeps the fit approximate (USE-8, judged against
   the real setting, which does not share the selection).

4. **Would I use it, and what would make me trust it.** I would use a model that scores well here as the first
   filter, as the source's classifier is used. I would trust it more for:
   * calibrated probabilities (a call at 0.95 I sign; one at 0.5 I do not),
   * a "no match" answer. The benchmark cannot score abstention, and the definition says so.
   I would distrust it on two things:
   * a model that recognises the array type or the lab rather than the tumour; the definition measures this and keeps
     it on purpose, and the held-out centre sets make it cost score,
   * the dropped round-cell classes (below).

5. **Metric.** `log_loss` (fallback; the paper reports error rate, multiclass AUC and Brier side by side: MET-5, MET-8).
   It scores the decision: yes. My decision is "accept the top class if its calibrated probability is high, else do
   not". The harm is a confident wrong call that changes treatment (for example Ewing versus CIC-rearranged sarcoma,
   or a sarcoma versus a reactive lesion such as nodular fasciitis or myositis ossificans). A strictly proper rule
   that punishes confident errors hardest is the right shape for that. The 0.9 cut-off decides whether a call is
   made, not which class, and the source fixes no cost for a wrong class, so MET-7 gives no threshold metric. I would
   not pick by accuracy or macro AUC (MET-6: the 0.65 to 1.95% error the source reports would leave the models nearly
   tied).
   Note, for information only: with about 170 tested tumours per set, one fully confident wrong call (clipped
   probability) adds roughly 34.5 / 170 ≈ 0.2 to a set's mean log loss. That is of the order of the best models'
   scores (0.31 on the centre split, per the CHANGELOG). Clinically, ranking models by that error is what I want. The
   paper's own proper score, multiclass Brier, is bounded and would rank them less by single errors. I see no reason
   to switch, since MET-8 names log loss for multiclass.

**Gaps between the dataset and my decision, ranked by how much they change the task**

1. **The cases are reference cases, not uploads** (the selection above). This changes the difficulty most: the
   source's validation shows the real problem has a 25% no-match rate and 18% disagreement. Already named
   (`Selection Bias`, `fit_reason`). Nothing more to do: the validation cases have only institutional diagnoses and
   the classifier's own calls (Supplementary Data 3), so their labels are not ground truth.
2. **The CIC and BCOR round-cell sarcomas are dropped (19 tumours).** In practice, telling Ewing sarcoma from
   CIC-rearranged and BCOR-altered sarcoma is the differential where methylation helps most, and the 2020 WHO
   classification lists both as entities of their own. Without them, the Ewing class (37) loses its closest mimics,
   so the round-cell part of the task is easier than in practice. The reason for the drop holds, though:
   * Supplementary Data 1 names them in the class's words, and Supplementary Data 2 gives their histology as
     Ewing/Ewing-like.
   * The source's earlier study of these tumours (Koelsche et al., Mod Pathol 2018) assigned them by methylation
     first, then verified an entity-specific alteration in 13 of the 16 round-cell tumours it could test, not in all.
   So "the diagnosis may follow the class" is a fair description. Options for the curator, if anyone wants to reopen
   it:
   * (a) keep the drop (my recommendation: the label cannot be shown to be independent of the clustering, and
     USE-1 / SEL-4 are the reasons given);
   * (b) keep them under their diagnosis with a note that most, not all, have the alteration confirmed;
   * (c) no third option is worth it.
   I raise it only so the README says what the drop costs: the Ewing class loses its mimics. I would add one sentence
   to `fit_reason` or the Target bullet.
3. **Age and sex are missing per case.** The task is harder than mine, but this is the classifier's own setting.
   No fix exists in the source.
4. **A label name.** "Chordoma (de-differentiated)": 8 cases, median age 7 (1 to 17) in Supplementary Data 2, with
   INI-1 loss in every case per the definition. That is the profile of what WHO 2020 calls *poorly differentiated*
   chordoma (SMARCB1-deficient, paediatric), not dedifferentiated chordoma (biphasic, adults, INI-1 usually
   retained). It does not change the score. A pathologist reading the README would trip on it. Suggest one clause in
   the Target bullet ("the source's name; by age and INI-1 loss these are poorly differentiated chordomas").
   Unverified beyond Supplementary Data 2's ages and the definition's INI-1 statement.
5. **No later array (EPIC v2) and no newer classifier version.** The tool has moved on (v12.x). Real uploads now
   include EPIC v2 arrays, and the test cannot show that. Named in `time_basis`. Minor.

Not a gap (checked): tumour purity. The model-estimated tumour cell content of the 1,077 reference cases runs from
0.27 to 0.74 (median 0.47; Supplementary Data 1), so the reference set is not limited to high-purity cases.

**What an expert would change**

* Add the sentence on what the CIC/BCOR drop costs (the round-cell differential) and the chordoma naming clause.
  Both are text changes; no data change.
* Otherwise nothing: the target, the inputs, the held-out-centre split and the metric are what I would choose for
  benchmarking this tool.

**Sources**

* Koelsche et al., Nat Commun 12:498 (2021), https://doi.org/10.1038/s41467-020-20603-4, as quoted in the definition.
* Supplementary Data 1 and 2 of Koelsche et al. 2021: diagnoses by class, ages by class, tumour cell content.
* Koelsche et al., Mod Pathol 31:1246 (2018), doi:10.1038/s41379-018-0045-3. Abstract via a web search summary,
  https://diposit.ub.edu/dspace/handle/2445/172427 and https://pmc.ncbi.nlm.nih.gov/articles/PMC7084764 (I did not
  read the full text).
* WHO Classification of Soft Tissue and Bone Tumours, 5th ed. (2020): domain knowledge for the CIC/BCOR entities and
  poorly differentiated chordoma, not re-read here.
* Rules: USE-1, USE-3, USE-5, USE-6, USE-8, USE-10 (`use_case.md`); MET-5, MET-6, MET-7, MET-8 (`metrics.md`).

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

The blind reviewer had no splits: it used its own GroupKFold by centre, not the shipped centre sets (which keep single-centre classes in training: 156 rows never tested).

**Verdict: include with changes.** Data and clinical use real. With centre-held-out folds ~15% of rows belong to single-centre classes no model can predict; fix the split or handle those classes.

Task: Koelsche et al., Nat Commun 2021, GEO GSE140686; classifier online at molecularsarcomapathology.org. Paper: RF on 10k CpGs, 3-fold random CV 1.95% error. Table: 1,019 rows, 59 classes, 405,842 beta values (0.004% missing) + `centre`, `site` (178 levels, 87 missing), `site_tissue`. Paper had 1,077 cases, 62 tumour + 3 control classes: 58 rows / 6 classes unexplained here.

**Measurements (RF 500 trees, balanced weights, 10k most variable probes; grouped = 5-fold GroupKFold by centre; random = stratified 5-fold)**

| Setup | Accuracy | Balanced accuracy |
|---|---|---|
| Most frequent class | 0.059 | - |
| site + site_tissue, grouped | 0.219 | 0.213 |
| site + site_tissue, random | 0.374 | 0.382 |
| Methylation, grouped | 0.705 | 0.724 |
| Methylation + site, grouped | 0.705 | 0.709 |
| Methylation, random | 0.976 | 0.957 |
| Predicting centre from methylation, random | 0.693 (largest centre 0.171) | - |

Each grouped test fold had 3-6 classes missing from training (187 test rows); on rows whose class was in training, grouped accuracy ~0.86.

**Concerns**
1. **Centre holdout strands single-centre classes:** 17 of 59 classes from one centre (156 rows, 15%), e.g. Melanoma 12, OFMT 13, LCH 11, Chondroblastoma 10 (Basel), Angioleiomyoma 9 (Rotterdam), both control classes (Heidelberg NP), SCC 10. Options: (a) class-stratified repeats, centres as secondary check; (b) keep centre split but drop/merge single-centre classes, report unseen-class test rows per fold, score only seen classes or document the floor.
2. **Centre batch effect:** methylation predicts centre at 0.69 vs 0.17. Likely class mix + FFPE vs frozen + 450k vs EPIC; paper corrected preparation and array before training. State raw vs corrected; add preparation and array per sample if known.
3. **Labels partly from the same data:** methylation classes defined by clustering these profiles (≥7 cases per class); random split near trivial. State that the target is the methylation class.
4. **Tiny classes:** 25 of 59 have ≤10 rows (smallest 7). Use repeated splits; prefer accuracy/balanced accuracy over log loss, or merge into families.
5. **Width/probe filtering:** 405,842 probes vs paper's 428,230 after removing sex-chromosome, SNP-affected, non-unique probes; could not check whether sex-chromosome probes remain. State the wide-data intent.
6. **site / site_tissue fair inputs**, weak alone, add nothing over methylation; site is free-text-like (178 levels).

No duplicates (max r 0.987 on 10k probes).

**Not checked**
GEO sample details (page blocked); the task's actual folds; normalisation; licence.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict:** I found no exploit that beats a tuned honest model. The only gain was self-training on the test fold. It beats a weak logistic regression by 0.08 log loss, but loses to a tuned one, and its 95% interval includes zero. Formats, row order, copies, site and test-row statistics all scored no better than the honest model.

All scores are `log_loss` from the kit's scorer, as the mean over the 5 shipped centre-grouped splits. Lower is better.

**Baselines**
| Model | Mean | f0 | f1 | f2 | f3 | f4 |
|---|---|---|---|---|---|---|
| Training-class prior | 4.291 | 4.05 | 4.06 | 4.73 | 4.28 | 4.34 |
| LightGBM, untuned, on the 5000 highest-variance probes (chosen on train) plus `site_tissue` | 1.403 | 1.25 | 0.74 | 1.80 | 1.65 | – |
| Same LightGBM plus a random column (noise check) | 1.391 | 1.25 | 0.74 | 1.79 | 1.61 | – |
| Random forest, 1000 trees, seeds 0 and 1 | 1.349 / 1.351 | 1.20 | 1.09 | 1.60 | 1.31 | – |
| Logistic regression, 5000 probes, C=0.01 (honest model 1) | 0.521 | 0.47 | 0.32 | 0.70 | 0.57 | 0.54 |
| Logistic regression, 20000 probes, C=0.1 (honest model 2, best of the grid) | **0.338** | 0.39 | 0.16 | 0.41 | 0.43 | 0.30 |

- **Missing f4 values:** the job printed only the means for LightGBM and random forest on f4.
- **Accuracy:** honest model 1 reaches 0.88, random forest 0.83.
- **Noise:** a random column moves LightGBM by about 0.01.
- **Grid:** the logistic regression grid (10k/20k/40k probes × C 0.03/0.1/0.3) spans 0.338–0.396 on the mean, and one fold swings 0.16–0.41. Read any mean gain below about 0.05 as noise.

**Exploits ranked by gain**
| # | Exploit | Honest | Exploited | Gain per split | Deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Self-training: pseudo-label test rows predicted with p>0.5, refit, predict again 0.521 (model 1) / 0.338 (model 2) | 0.438 / 0.411 | Against model 1: +0.006 to +0.169, gains on all 5 folds. Against model 2: −0.12 to +0.03, worse on the mean. | No: it uses the other test rows, above all those from the same centre. | None needed, because it does not beat a tuned model. Optionally state in the task that rows are predicted independently. |

**How it works:** the gain against model 1 comes from test rows of the same centre.

| Pseudo-labels taken from | Score (model 1) |
|---|---|
| The row's own centre only | 0.435 |
| Other test centres only | 0.518 |
| None (honest model 1) | 0.521 |

- **Why same-centre rows help:** they share a batch signature. A classifier telling training rows from test rows reaches AUC 0.88.
- **Against model 2 it loses:** sharpening wrong pseudo-labels costs more than it gains, e.g. +0.26 per row at Jena Pathology and +1.13 per row at Rotterdam Pathology.
- **Bootstrap against model 2:** the mean per-row change is +0.073 (a loss). Resampling whole centres gives a 95% interval of −0.008 to +0.171.
- **Single-row control:** pseudo-labelling one test row and refitting on it alone scores 0.448, against 0.400 for the honest model on a 25-row subsample.

**Flaws that hurt an honest model**
None of the "training rows a deployed model would not use" kind. One design property limits what the score means:

**Classes held by one centre are never scored.** In each fold, the shipped splits drop every row whose class is missing from that fold's training side. Those rows are on neither side.
- **Rows dropped:** 27, 40, 17, 36 and 36 in folds f0–f4, which is 156 rows or 15% of the table.
- **Classes affected:** for example melanoma, lipoma, the reactive-tissue and muscle controls, giant cell tumour of bone, angiomatoid fibrous histiocytoma, ossifying fibromyxoid tumour, Kaposi sarcoma, chondroblastoma, cutaneous squamous cell carcinoma, angioleiomyoma, myopericytoma, pleomorphic dermal sarcoma, Langerhans cell histiocytosis and leiomyoma.
- **Centres never tested:** Essen Dermatology and Friedrichshafen Dermatopathology are never a test centre.

A participant gains nothing from this beyond giving unseen classes zero probability, which an honest model does anyway. But the benchmark never tests the hard real case of a class sent by only one centre. The mildest fix is to state this in the task description.

**Side note:** untuned LightGBM is a poor reference here. At 1.40 it is about 4× worse than logistic regression with ~400k features, ~65 classes and ~800 training rows. This is not a flaw of the task.

**Attacks that found nothing**
| Attack | Result |
|---|---|
| Row order: next row has the same label | 0.0275, chance 0.0272 |
| Row order: LightGBM on the row position alone | 7.10 (prior 4.29) |
| Formats: per-row NaN count, min/max (every row is exactly 0 and 1), mean, SD, share of values at 2–6 decimals, share of exact 0 and 1, unique count | 5.60 alone, worse than the prior |
| Near-copies across the split | none with correlation >0.98 except 4 blood controls (natural similarity); median best match 0.73 |
| Nearest training row's label | 1-NN accuracy 0.90; 5-NN probabilities 0.683 |
| 5-NN blended into model 1 / model 2 | 0.516 vs 0.521 (noise) / 0.359 vs 0.338 (worse) |
| `site` / `site_tissue` alone | 3.41 / 3.72: weak signal a deployed model has |
| `site` added to model 1 | 0.522 vs 0.521 |
| Missing `site` | rate tracks the centre, adds nothing |
| Standardising test rows by the test fold's own statistics | 0.632 (worse) |
| Standardising over all rows | 0.522 (no change) |
| Adjusting class priors to the test fold (EM) | 1.155 (worse) |
| Averaging predictions with the 3 nearest test rows | 0.529 / 0.546 (worse) |
| Temperature from inner cross-validation grouped by training centre | picks T=1, no change; a temperature tuned on the test rows would give 0.442 but is not honest |
| Training weight, time column | none in the task |

**Source lookup (not ranked):** matching the rows to the published per-sample annotations of GEO GSE140686 would recover the labels; I did not attempt it because NCBI served a captcha.
- **Paper vs kit:** the paper (Koelsche et al. 2021, Nat Commun 12:498, PMC7819999) reports 1,077 reference samples on 450k and EPIC arrays, batch-corrected for array type and FFPE/frozen material, with 428,230 probes. The kit has 1,019 rows, 405,842 probes and no array or material column.
- **Validation cohorts as centres:** INFORM, PTT2.0 and MNP2.0 appear as centres, though they look like the paper's validation studies. INFORM rows score well (0.11, accuracy 1.00), so there is no sign of noisier labels there.

**Not checked**
- Formats at the level of single probes by class (the format features used every 40th probe).
- Whether array type can be told from the NaN pattern and gives the class away (NaN count alone gave nothing).
- Self-training with thresholds tuned by inner cross-validation against model 2.
- Non-linear honest models beyond random forest and LightGBM.

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

Read `dataset.py`, the README, the record's front matter and `## Comments` (not the review); the decision register (7,508 decisions, 139 flags). New measurements: a logistic regression on 10,000 random probes (C 0.05, the earlier route model) on the shipped centre sets, single-centre diagnoses not tested: log loss 0.632 on 863 scored tumours.

**Verdict**

Nine decisions follow their precedents. Two depart with a reason that is written down. One departs without a written
reason, and one is a metadata fix:

| # | Decision (CC date) | Rule | Result | Closest precedents |
|---|---|---|---|---|
| 1 | Target is the diagnosis, not the methylation class; drop NOS, BCOR/CIC and diagnoses under 7 (12-03) | SEL-4 | consistent; the BCOR/CIC drop departs with a stated reason | cns_tumor_methylation_classification (12-03, re-target; 12-09, below the source's minimum of 8 left out, clustering-only medulloblastoma groups merged); SEL-4 cases row for this dataset |
| 2 | Centre split: 5 fixed sets, one repeat, 156 tumours never tested (12-04) | SPLIT-33, place-set check | consistent | treehouse_pediatric_tumor_type (12-03: 5 sets, one repeat, never-tested rows accepted); cns (12-07: 3 sets, 128 never tested) |
| 3 | Basis `UnseenGroup`, leaf `L-PLACE.sets` (12-04, 12-09) | SPLIT-34..36 | consistent (the three leaf examples, decided the same day) | treehouse, cns (12-09) |
| 3a | Front matter `required_split: Random (IID)` | records.md, `required_split` row | **metadata drift**: the field should hold the definition's regime | cns has `Grouped (NON-IID)` for the same split |
| 4 | `Selection Bias` (12-07) | SEL / USE-1 | consistent | cns (12-03), treehouse (12-04) |
| 5 | `manifestation` dropped, `site` and `site_tissue` kept (12-07) | LEAK-13 | consistent, and the site keep is now backed by data (below) | cns 12-09 (age, sex and location dropped: they helped only through their blanks); treehouse 12-03 (age and sex dropped, missingness follows the study) |
| 6 | Both arrays kept, `Class-dependent Recording` (12-09) | LEAK-39, LEAK-15 | consistent: LEAK-39's "small shortcut is the curator's call, with its measured size in the record", and the size is in the record | cns 12-03 (material kept + marker); treehouse 12-03 (study trace kept + marker, THR11 0.11 vs 0.014); dropped: gallstone_disease (0.77 vs 0.22), tcga_pancancer_tumor_type (routes that carry whole types) |
| 7 | Ships as is although near the ceiling (12-09) | TP-1, TP-3 | consistent; the register's opposite-outcome pair with uniform_soybean_tests_yield is not like this case | treehouse 12-03 (kept close to saturation); micro_mass; soybean (12-03, retired: a per-location mean matched every model, which is not true here: 0.31 to 1.58, dummy 4.29) |
| 8 | Warnings accepted (12-09) | check warnings | consistent | treehouse and cns accepted the same set |
| 9 | Metric is the `log_loss` fallback | MET-5, MET-8 | consistent | cns |
| 10 | `DNA` material dropped | LEAK-13 | departs from cns (material kept) with a stated reason: `EDTA blood` is the blood-control class, and the column disagrees with GEO for 51 cases | cns 12-03 |
| 11 | Diagnoses of 7 to 9 cases kept with no measure of their loss share | TP-8 (with TP-5, TP-7) | **departs without a written reason**: the issue below | treehouse 12-09 (floor of 10 set by this measurement); cns (the source's minimum, not measured); micro_mass, mic, sarcoma (kept, 2026-10-12) |

**Notes on decisions 1, 5 and 6**

* **1, the BCOR/CIC drop.** cns merged its clustering-only groups into their WHO entity. Here the 19 BCOR/CIC tumours
  are dropped, not merged. The definition's reason is that their diagnosis may follow the methylation class, and
  their histology is split between undifferentiated round cell sarcoma (12) and Ewing or Ewing-like (7), so there is
  no single parent entity to merge them into. That reason sets the case apart. The chondrosarcoma subgroups are merged
  as in cns. The floor of 7 is the source's own minimum per class, as cns used its source's 8.
* **5, `site` against the cns precedent.** Two days after this decision, cns dropped its location (12-09) because it
  helped on held-out sources only through its blanks. Here the site's blanks also follow the centre: Heidelberg
  Radiation Oncology sends 21 of 27 tumours without a site, 20 of the 88 blanks are chordomas, and all 10 reactive
  controls are `Soft tissue, trunk, paraspinal` (SD1). So I ran the cns test on the centre
  sets:

  | Inputs | Log loss | Change against betas alone (paired SE) |
  |---|---|---|
  | betas | 0.6321 | |
  | + `site_tissue` one-hot | 0.6218 | -0.0103 (0.0019) |
  | + `site_tissue` + blank flag | 0.6293 | -0.0028 (0.0006) |
  | + blank flag only | 0.6326 | +0.0005 (0.0006) |

  The tissue helps and the blank adds nothing, which is the opposite of the cns finding. So the keep has a fact that
  sets it apart. The record does not state it yet; a one-line note would make the difference from cns visible.
  Limits: only `site_tissue` was tested, not the full 186-level `site`, and only with a linear model.
* **6, the size of the array shortcut.** The recorded shortcut is a within-diagnosis gap of 0.099 (SE 0.038). That is
  larger than treehouse's 0.006 but close to treehouse's THR11 (0.11 against 0.014), which was also kept. It is far
  below gallstone's 0.77, which was dropped. This is not a third exception of a new kind. Three datasets on one day
  (cns, treehouse, this one) now keep a batch route with the marker after a route test, which is what LEAK-39's
  "curator's call" clause allows. No amendment is due.

**Drift and amendments**

* The same curator decided all three tumour-type siblings within 12-03 to 12-09. I found no drift on the target,
  the split, the leaf, the marker or the batch route.
* The one ordering effect is decision 5 against cns 12-09. The data covers it (above).
* The PROV-7 note "if both ship, drop the shared tumours from one" (AI assessment, 2026-11-08) was not followed: both
  definitions keep their 35 or 40 shared arrays. PROV-7 (Must) treats distinct tasks as no duplicate, and the cns
  definition documents the overlap, so this does not break a rule. I list it only because the earlier
  recommendation is still in the record.

**Issue for the curator (decision 11)**

Do the diagnoses of 7 to 9 tumours stay, when on the centre sets they carry three times their share of the log loss?

**Problem:**
* On the shipped centre sets, the 13 tested diagnoses with 9 or fewer tumours are 11.9% of the scored rows and carry
  36.7% of the log loss of a logistic regression on 10,000 random probes. Their mean log loss is 1.94, against 0.45
  for the rest.
* With 10 or fewer tumours the figures are 15.4% of the rows and 43.4% of the loss. With 7 tumours they are 4.9% and
  18.5%. Per set, the 9-or-fewer share of the loss is 17% to 49%.
* treehouse_pediatric_tumor_type set its floor at 10 donors on exactly this measurement: 22% to 62% of a linear
  model's log loss on 4% to 19% of the tested rows (TP-8, 12-09). There the source publishes no floor of its own.
* This definition keeps the source's floor of 7, the minimum the source set for its methylation classes, and says
  "their share of the loss is not re-measured on the diagnosis". The 2026-11-09 panel measured 27% to 40% on the
  methylation classes under random folds.
* TP-8 keeps a rare class "whose rows carry about their share of the loss". Here they carry about three times their
  share. The kept 2026-10-12 cases carried at most 1.4 to 1.7 times theirs (micro_mass 25% on 18%, mic 4.8% on 0.7%
  is higher but tiny).
* This is a weak model (log loss 0.63, against 0.31 for the selected linear model). The shares may be smaller for
  the best model.

| Option | What | Pro | Con |
|---|---|---|---|
| a | Keep the source's floor of 7 and write the reason: the floor is the source's own minimum (as cns keeps its source's 8), and the measured shares go into the note | follows cns; keeps all 59 diagnoses, which is the task the source's classifier serves | 13 small diagnoses carry about a third of the score |
| b | Raise the floor to 10, as treehouse did (drops about 23 diagnoses, about 190 tumours) | follows treehouse's TP-8 measurement; a steadier score | departs from the source's class design and from cns; a narrower task |
| c | Re-measure the share with the best model (selected linear) before deciding | decides on the model that sets the ceiling | one more run |

**Recommendation:** c, then a if the best model's share falls toward 1.5 times the row share. Otherwise put a against
b to the curator, with treehouse named as the precedent for b.

Footnotes: TP-8, TP-5, TP-7; precedents treehouse_pediatric_tumor_type (12-09) and
cns_tumor_methylation_classification (12-09).

**Metadata fix (3a)**

`required_split: Random (IID)` predates the centre split of 12-04. records.md says that once a definition exists, the
field holds its regime. cns, with the same split, has `Grouped (NON-IID)`. This is a fix, not a decision, and it
needs `Andrej` kept in `checked_by`, which it already is.

</details>
