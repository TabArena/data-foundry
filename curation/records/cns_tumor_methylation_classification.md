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

CC (2026-12-14, Andrej): the three held-out source sets are searched again under a floor of five training samples per tested diagnosis, "Option c: Search the sets again with a minimum of 5 as the first criterion": 2,389 of the 2,782 samples are tested (796, 796 and 797; 64 diagnoses), 393 are never tested, and no row or feature changes (review issue 13, change, c).

**Assessment (AI, 2026-12-14):** issue 13 (c) applied, issue 14 measured and left open. The new `CENTRE_SETS` test 2,389 samples (796 / 796 / 797; 51, 52 and 54 of the 74 diagnoses, 64 over the three splits) against training sides of 1,832 / 1,937 / 1,795, the most any assignment can test with five training samples per tested diagnosis, whatever the number of sets; 393 samples are never tested (the 128 of the 10 single-source diagnoses and 265 below the floor), 18 diagnoses are tested on 1 to 4 samples, and 28 of the 52 sources change set. Logistic regression (C=0.01, standardised, 10,000 random probes): log loss 0.579 and 82.2% accuracy on the new sets, 0.581 and 82.3% for the sets of 2026-12-07 over the same samples, 0.840 and 75.8% over the 2,654 those tested, 0.389 and 87.6% under random folds on the same samples, so what the old sets measured beyond the new ones was the training sides the split starved, not the source. For issue 14, on 20,000 random probes (each row centred, Pearson over all pairs of the 2,782 rows) the closest pairs are normal-tissue pairs (0.9969 down to 0.9926, 24 of the 25 inside one source), the closest pair holding one of the 87 named recurrences is 0.9907 (two centres, a diagnosis of 8 samples, below the 99th percentile of 0.9925), one recurrence has a partner at 0.99 or above in another source set, 115 of the 129 pairs at 0.99 or above sit inside one source, and the source states one row per patient ("n=2801 patients", GEO's overall design); on the probe-centred betas the Rows note uses, no pair reaches 0.99 and the closest pair holding a recurrence is 0.8602, inside one source.

CC (2026-12-14, Andrej): the 87 rows named recurrences stay, with `sarcoma_methylation_classification`'s 72: no leak shows, so the test "drop if there is a leak and keep if otherwise" gives keep (review issue 14, b). No data change; the Label origin note of the definition carries the finding.

CC (2026-12-14, Andrej): the third review round's text repairs, applied to the definition and the record; no row, feature, fold or metric changes, and no build.
- The chip sentence is corrected on the shipped sets (62% of the tested samples have no training sample on their chip, 68% / 60% / 59% per split; 5 to 9% have a same-diagnosis chip-mate there), and the claim that a route test on the processing date shows no pull towards a date-mate's class is struck: it was run on the retired 91-class target and the retired sets. What replaces it is review issue 16.
- The shipped-split chip sentences leave the note labelled "before the re-target" for a second note, "the array batch on the shipped target and sets, measured 2026-12-14": 240 of the 541 chips with two or more samples hold samples of several sources, and 590 of the 2,389 tested samples (23% / 26% / 26% per split) have a training sample of their own diagnosis on their processing date. Neither key is shipped.
- The record's Outcome and Record judgment stop describing the retired task: the reference cohort's 2,801 samples with log loss as the fallback metric, the WHO 2016 diagnosis since 2026-12-03 (74 diagnoses on 2,782 rows), and the material measured on the shipped target (alone a log loss of 3.96 against 3.69 for the training-side class shares, 0.0013 (SE 0.0004) beside the betas).
- Four claims that the data does not support are repaired: the class description names the alteration for three of the four molecularly defined classes, with the WNT class's "(almost) pathognomonic" quote added; the melanoma sentence becomes the fact that all 12 malignant melanoma rows are named metastases in the case list; the families quote is restored the right way round; and the material note drops the random-fold contrast that does not reproduce.
- The use case now says the lab writes the integrated diagnosis with the slide beside the array; the metric reason carries the 0.9 sign-out threshold sentence again; and the accepted few-groups reason counts the sources a set scores (7, 20 or 24), not those it holds out.
- Added where the text was silent: why three sets and not five; that the three splits are three populations, not three draws (0.370, 0.706 and 0.610 on the same model); what the score never covers (3 of the 72 control samples ever scored, and the 393 never-scored samples the easier ones, 0.321 against 0.396 under random folds); the free 0.005 to 0.007 the public scoring rule hands every participant; the array laboratory and the central review in the time basis's "Not tested"; the 17 sources that sent both materials (1,933 rows); the tumour-purity column computed from the same betas; and the material bullet renamed to the class-dependent recording convention.
- Open for the curator: issues 16 (the array batch, 4.1% of the score), 17 (the short classes' 11.1% of the loss on 3.8% of the scored samples) and 18 (the merge criterion the definition states against the one it applies).

CC (2026-12-15, Andrej): review issue 17 merged into `sarcoma_methylation_classification`'s issue 13, which puts the same question to the sibling's short classes and now decides both; the option chosen there applies here. Raising the floor above the source's minimum of eight stays open to this dataset alone. No data, split or metric change.
CC (2026-12-15, Andrej): review issue 16 retired, the split and the sets unchanged: the array batch is not a leak (nothing of a test sample reaches training, neither the chip nor the date is shipped, and voting with the chip-mates scores worse than the prior) but a recording that follows the diagnoses, which the `Class-dependent Recording` marker already names. Its size is recorded in the array-batch note: 0.093 (SE 0.024) by date and 0.121 (SE 0.030) by chip on the samples that have such a mate, 0.023 of the 0.5618 shipped over all scored samples, so the score is about 4% optimistic as a measure of transfer to a new centre.
CC (2026-12-16, Andrej): review issues 17 and 18 decided. 17 (merged into `sarcoma_methylation_classification`'s issue 13, ok as implemented, option b): the short diagnoses stay with the source's own minimum of eight cases, and the keep is filed as a recorded exception to the short-class rule together with the sibling, on the use case rather than on the share; the Small classes bullet now gives 11.1% of the best family's log loss on 3.8% of the scored samples (14.4% under stratified random folds, -4.6% on the rest without them in training), and the rule's Cases table carries both datasets. 18 (ok as implemented, option a): the diagnoses stay as the case list records them and the written merge criterion is corrected to the one that was applied, so the three WHO 2016 variants that reach the floor as their own diagnosis stay. No data, split or metric change.
**Assessment (AI, 2026-12-14):** review panel (full): ship after the text is repaired (nineteen text repairs, four of them correcting statements that are false of the data that ships; no row, feature, fold or metric changes, and no build); disputed: LEAK-39 (the advocate holds the batch route disposed of by a sentence, the critic that the call has never been made on the shipped data and the rule asks for it; it becomes issue 16), EV-7 and EV-8 (whether the two sentences claiming a route test that was never run on the shipped sets are blocking Musts or conceded text repairs), TP-8 (the split auditor, the advocate and the critic read the short-class test as passing at 11.1% of the loss on 3.8% of the scored samples, the precedent checker asks for the sibling's recorded exception; it becomes issue 17), SEL-4 (the blind reviewer's reading that the target is a relabelling of a clustering of these same arrays, refuted against the case list: one methylation class holds three different diagnoses, 30 of the 74 diagnoses span two or more classes, glioblastoma IDH-wildtype 15) and USE-5 against the definition's own merge criterion (pilomyxoid astrocytoma, 8 samples at 3.8% of the whole score and accuracy 0; it becomes issue 18); for the curator: issues 16-18.

## Review

**Outcome:** added. The DKFZ reference set of the CNS tumour methylation classifier (Capper et al. 2018, GEO GSE90496): 2,801 samples of the reference cohort, one per patient, 428,799 CpG beta values plus the tissue material, log loss as the fallback metric. The panel recommends shipping after changes; six text changes are made (the count of subdividing classes (27), the 10-15% chip optimism in the split comment, the `Class-dependent Recording` marker, the note on the 35 arrays shared with sarcoma_methylation_classification, the note on clinical fit, and a protocol line forbidding test-batch rebalancing), and the one Must left is whether the classes drawn only by clustering stay (issue 1, decided together with `sarcoma_methylation_classification`). The 91 classes stay until then. No container is built yet: the build fails because frames this wide exceed a read limit of pyarrow, the library that reads the data files; that fix is a package change, outside this review. The model probes ran on 2,000 to 10,000 high-variance probes, never on all 428,799. The claim auditor did not re-run the material and chip probes. No probe was re-run after the text changes, which change no data. Since 2026-12-03 the target is the pathologists' WHO 2016 diagnosis from the source's case list, 74 diagnoses on 2,782 rows (issue 1, e). Since 2026-12-07 the split holds out whole tissue sources in three fixed sets (issue 12, b): 885, 884 and 885 tested samples, the 128 samples of the 10 single-source diagnoses never tested. Since 2026-12-09 the protocol line is dropped (issue 7, b) and age, sex and location are left out (issue 11, e). Since 2026-12-14 a sample is tested only where its diagnosis keeps five or more training samples once its source is held out, and the three sets are searched again under that floor (issue 13, c): 2,389 tested samples (796, 796 and 797), 393 never tested; the 20 named metastases stay (issue 15, a), and so do the 87 named recurrences (issue 14, b). A third panel (2026-12-14) found no validity failure and changed only text — nineteen repairs, four of them correcting statements that are false of the data that ships — and leaves three questions open: the array-batch channel, now measured at 4.1% of the score (issue 16), the short classes' share of the loss against the sibling's recorded exception (issue 17), and the merge criterion the definition states against the one it applies (issue 18).

**Main points:** The 87 rows named recurrences stay (issue 14, b, 2026-12-14, with `sarcoma_methylation_classification` issue 10): no test information reaches training through them, so the curator's test ("drop if there is a leak and keep if otherwise") gives keep. Decided before and standing: the WHO 2016 diagnosis as target (issue 1, e), three held-out sets of tissue sources (issue 12, b), searched again under a floor of five training samples per tested diagnosis (issue 13, c), the 20 named metastases kept (issue 15, a), age, sex and location left out as they add nothing beside the profile (issue 11, e), the merges and the floor of 8 (issue 9, a), `Outdated` (issue 10), no family column (issue 2, a), the protocol line dropped (issue 7, b). Third round (2026-12-14, for Andrej): issues 16, 17 and 18 (the array batch kept with its measured size, the short-class share filed with the keep, the merge criterion written as applied).

**Record judgment:** valid since the re-target of 2026-12-03 (issue 1, e): the methylation classes were partly drawn by clustering these profiles (SEL-4), the pathologists' WHO 2016 diagnosis is not; the use case (the integrated diagnosis from one array) is a secondary one, so the fit is approximate. The record now carries `Class-dependent Recording` for the material, which is tied to the diagnosis (37 of the 74 diagnoses are FFPE only, 634 samples) but measured to give no shortcut: on the shipped target the material alone scores a log loss of 3.96 against 3.69 for the training-side class shares, and beside the betas it is worth 0.0013 (SE 0.0004) on the scored samples.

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
   **Note (AI, 2026-12-14):** issue 13 (c) searches these sets again under a floor of five training samples per tested diagnosis; the held-out sources and the three sets stay, the assignment and the counts above are those of the sets of 2026-12-07.
   Check: 0 errors; the warnings that follow from the split are accepted with reasons (rows never tested, a diagnosis missing from a test set, one repeat of three splits, 17 or 18 sources per test set, Heidelberg's 28% of the rows, and the stratification column the metadata still names). Leak probe: no exact copies across the splits. Task probe on 10,000 random probes, the three shipped splits against the random 3 x 10 folds before (2026-12-03):

   | Model | Source sets: log loss | Random folds before: log loss |
   |---|---|---|
   | Class shares | 4.183 | 3.708 |
   | Logistic regression, selected | 0.695 | |
   | Logistic regression | 1.034 | 0.452 |
   | Random forest | 1.420 | 0.921 |
   | LightGBM | 1.508 | |

14. **Drop the 87 rows the source names as recurrences, whose diagnosis was on file before the profile was taken?**

   * **Problem:**
     - The case list's `Disease Stage` names 87 kept rows `recurrence`, and no earlier issue, CC line or panel report looked at the column.
     - For a recurrence, the diagnosis of the same tumour is on file from the first operation when the new specimen is profiled, and the rules drop a group the source names whose label may already be known when the features are recorded[^sel7_14].
     - 21 of the 87 are forms that often arise at progression (glioblastoma IDH-mutant 7 of its 28, anaplastic pilocytic astrocytoma 6 of 18, anaplastic astrocytoma IDH-mutant 5 of 53, anaplastic ependymoma 3 of 91), for which the higher grade may have been set on this specimen; the other 66 are entities diagnosed at the first operation.
   * **Background:**
     - The stage is named for 885 rows (32%: 778 initial operation, 87 recurrence, 20 metastasis; 1,897 "not available"), 39 of the 87 recurrences from Heidelberg; unnamed recurrences stay under any option, as in `treehouse_pediatric_tumor_type`.
     - One row per patient, so no primary tumour of these 87 patients is in the data; the processing date of every array is in the case list, so the features are dated per row.
     - The test for this dataset and `sarcoma_methylation_classification` (its issue 10) alike: was the label set on the later specimen? For the 66 it was not, as the entity was on file from the first operation (the WHO 2016 re-review applies to every row, not to recurrences). For the 21 it was only where the first operation showed a lower grade, which the case list does not record, and these forms also occur at first diagnosis, so for each of them the label "may already be known".
     - Two diagnoses fall below the source's minimum of 8 cases under a and under c alike, as their recurrences are not progression forms: desmoplastic infantile astrocytoma and ganglioglioma (8 to 7) and diffuse leptomeningeal glioneuronal tumour (8 to 6); they leave with the floor of issue 9.
   * **Effect on the task:** a recurrence asks the model to confirm a diagnosis the pathologist already holds, which nobody needs predicted; the drop removes the named ones.
   * **Experiments:** counts from the case list on the 2,782 rows shipped today (mediator, verified); the relation test is logistic regression on 10,000 random probes, per-row log loss of the recurrences against the other rows of their diagnoses (devil's advocate):

     | Option | Recurrences dropped | Rows leaving with the floor of 8 | Rows | Diagnoses |
     |---|---|---|---|---|
     | b, keep (implemented) | 0 | 0 | 2,782 | 74 |
     | a, drop all 87 | 87 | 13 (6 + 7) | 2,682 | 72 |
     | c, drop the 66 non-progression recurrences | 66 | 13 (6 + 7) | 2,703 | 72 |

     | Folds | Recurrences: log loss (rows) | Same diagnoses' other rows | Difference (SE) |
     |---|---|---|---|
     | Random 3-fold | 0.714 (87) | 0.652 | +0.062 (0.104) |
     | Shipped source sets | 1.255 (84) | 1.003 | +0.252 (0.134) |

     No shifted relation shows under random folds; `treehouse_pediatric_tumor_type` did not accept "no shift" as a reason to keep (its issue 9).
   * **Consistency:** `treehouse_pediatric_tumor_type` dropped the 228 samples its source names as taken after the diagnosis, recurrences with an unchanged relation included (Andrej, 2026-12-04, its issue 9 d); `pheochromocytoma_paraganglioma_metastasis` dropped its recurrent presentations; `sarcoma_methylation_classification` keeps its 72 recurrences and is decided with this issue (its recommendation: drop all, as its source cannot show any label set on the recurrence specimen)[^sel7cases_14].
   * **Panel:** the devil's advocate found it and leans to a for consistency with `treehouse_pediatric_tumor_type`; the critic asks for a, or c only with the reading written; the advocate withdrew "keep with a written exception" (the rule must be met, and no higher rule overrides it) and argues c, since for the 21 the new grade was set on this specimen; the mediator recommends a, as the case list cannot tell which of the 21 had a lower grade first.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Drop all 87 | the named recurrences leave before the floor of 8; the two diagnoses that fall below it leave; 2,682 rows, 72 diagnoses | follows the rule's "may already be known" without a per-row assumption the data cannot check; matches `treehouse_pediatric_tumor_type` | 21 rows leave whose grade may have been set on this specimen |
     | b | Keep all 87 (implemented) | 2,782 rows, 74 diagnoses | no rows lost | a named group whose label was on file stays, against a rule that must be met; departs from `treehouse_pediatric_tumor_type` |
     | c | Drop the 66 non-progression recurrences, keep the 21 progression forms | the same two diagnoses leave; 2,703 rows, 72 diagnoses | keeps 21 rows on the reading that a higher grade at recurrence is a new label | the case list does not record the first grade; no earlier dataset keeps recurrences on a grade reading; `sarcoma_methylation_classification` must follow the same reading |

   * **Recommendation:** a: the source names the group, the label of each row may already be known, and the drop matches `treehouse_pediatric_tumor_type`; c is a weighing call, to be chosen only with its reading (a higher grade at recurrence is a new label) written and applied to `sarcoma_methylation_classification` too. Decide with that dataset's recurrence issue. **Decision:** a, b or c?

   **Notes for the AI:**
   - a: read `Disease Stage` from the case list in `_clean` and drop the rows whose value, stripped, is `recurrence` (the file writes `'recurrence '` with a trailing space) before the floor of 8; asserts 2,682 rows and 72 diagnoses; the Rows and changes notes, the task summary's row and changes, the Label origin or a new SEL-7 note (the 87, the 13 rows that leave with the floor, unnamed recurrences remain in the 1,897 "not available"); then re-run the set search of issue 13 on the new rows; `dataset check` and the probes; a CC line; the same reading in `sarcoma_methylation_classification`.
   - c: as a, but keep the recurrences of glioblastoma IDH-mutant, anaplastic pilocytic astrocytoma, anaplastic astrocytoma IDH-mutant and anaplastic ependymoma; asserts 2,703 rows and 72 diagnoses; write the reading (a higher grade at recurrence is a new label) into the note and the record, and apply it to `sarcoma_methylation_classification`.

   [^sel7_14]: **SEL-7** (Must; amended 2026-11-29, Lennart): a label already known when the features are recorded is
     predicted by nobody; when the features are dated per row and the source shows that for a group of rows it names
     the label may already be known (patients who come back with a recurrence), that group is dropped and the rest
     kept; when the timing is unstated, the rule does not apply.
   [^sel7cases_14]: SEL-7 Cases: `pheochromocytoma_paraganglioma_metastasis` (2026-11-29, Lennart: the 221 patients
     who came in with a recurrence or a new tumour dropped); `treehouse_pediatric_tumor_type` issue 9 d (2026-12-04,
     Andrej).

    **Andrej (2026-12-12, change):** Option a, drop all 87: a, drop all 87.

    **Answer (AI, 2026-12-12):** a consistency check before applying: this mark and issue 15's follow the rule on labels already known as it read before today's specimen-typing sentence.
    * Under the rule as it reads since today, a later specimen in a task that types a specimen is kept unless the source shows its label was carried from the earlier specimen, or treatment between the two changes what the features measure. That sentence was added at 19:08 on my reading, before your marks were in; your drops of the recurrences (cns 14 a, sarcoma_methylation_classification 10 a) and of cns's 20 metastases (cns 15 b) take the other reading. The three issues need one reading.
    * Facts: no source shows a carried label for any of these rows; the relation test shows no shift on the recurrences (cns +0.062, SE 0.104; sarcoma_methylation_classification -0.118, SE 0.079). On metastases the precedents keep them: sarcoma_methylation_classification keeps its 59 (issue 10's background), treehouse kept TCGA's metastatic samples (its issue 9); cns 15 drops melanoma as a class with them.
    * Treehouse's 228 later samples (its issue 9 d) were dropped under the old reading; under the current sentence only its 137 treated leukaemia marrows keep a ground (the treatment clause: log loss 0.118 against 0.036).

      | | Option | Pro | Con |
      |---|---|---|---|
      | a | Keep the current sentence: cns 14 and sarcoma_methylation_classification 10 keep their recurrences, cns 15 keeps the metastases; treehouse 9 reopened for its non-leukaemia later samples | one reading, as committed | reverses three of your marks and reopens a settled drop |
      | b | Keep your three marks: the sentence becomes the strict reading (a later specimen is dropped), dated as your amendment | keeps today's calls and treehouse 9 | cns 15 then departs from sarcoma_methylation_classification's 59 kept metastases and treehouse's TCGA metastases, which need issues of their own |
      | c | Recurrences dropped (cns 14 a, sarcoma_methylation_classification 10 a as marked), metastases kept (cns 15 to a); the sentence says so: a recurrence's type is on file from the first operation, a metastasis may come without a known primary | one reading across all four tumour-type datasets; keeps melanoma; reverses one mark only | still a rule amendment, dated as yours |

    * Recommendation: c. Decision: a, b or c? Until then nothing of cns 13 to 15 or sarcoma_methylation_classification 10 is applied (cns 13's set search depends on the rows left).

    **Andrej (2026-12-14, change):** Since this is connected to sarcoma methylation, I'd like to decide this together and drop if there is a leak and keep if otherwise.

    **Answer (AI, 2026-12-14):** no leak shows, so your test gives keep (option b), as in `sarcoma_methylation_classification` issue 10, whose recommendation is the same. The issue's own Recommendation above (a) was written before this test. Measured as there: 20,000 random probes, each row centred, Pearson between every pair of the 2,782 rows.

      | Measurement | Value |
      |---|---|
      | Closest pairs overall | normal-tissue pairs, 0.9969 down to 0.9926; 24 of the 25 closest sit inside one source |
      | Closest pair holding a recurrence | 0.9907: two samples of desmoplastic infantile astrocytoma and ganglioglioma, the recurrence from Heidelberg, the other an initial operation from Freiburg, in different source sets |
      | Nearest neighbour of the 87 recurrences | max 0.9907, median 0.9613 (all rows: max 0.9969, median 0.9617, 99th percentile 0.9925) |
      | Recurrences with a partner at 0.99 or above in another source set | 1 of 87 |
      | Pairs at 0.99 or above in the data | 129, of which 115 inside one source and 118 inside one source set |
      | Closest pair holding one of the 20 metastases | 0.9592; none of the 20 reaches 0.98 |

    * The source says its rows are different patients: "n=2801 patients" (GEO's overall design) and "2,801 biologically independent samples" (Extended Data Fig. 1). A recurrence's own earlier specimen is therefore not in the data, and no column links two specimens.
    * The one recurrence pair above 0.99 is not the signature of a patient twice over: 0.9907 is below the 99th percentile of the nearest-neighbour correlations here (0.9925) and below cross-centre pairs of one diagnosis that cannot be one patient (normal pineal gland, Frankfurt and Heidelberg, 0.9936); its two samples come from two centres and belong to a diagnosis of 8 samples.
    * Holding a source out whole keeps most of the close band on one side: 115 of the 129 pairs at 0.99 or above sit inside one source and 118 inside one set, so they train or are tested together. The recurrence pair above is one of the 11 that cross sets.
    * On the measure the record's Rows note uses (the betas centred per probe as well), the whole band is lower: the closest pair of the data is 0.9523, the two normal cerebellum samples that note names, no pair reaches 0.99, and the closest pair holding a recurrence is 0.8602, two meningiomas of one centre, which a whole-source hold-out keeps on one side.
    * The rule's own question is unanswered against the rows as well: in a task that types a specimen it keeps a later specimen unless the source shows the label was carried from the earlier one, or treatment between the two changes what the features measure, and the case list records neither.
    * Recommendation: b, keep the 87, together with `sarcoma_methylation_classification` issue 10 b. **Decision:** b or a?

    **Andrej (2026-12-14, ok):** as implemented, the 87 stay (with `sarcoma_methylation_classification` issue 10).

    **Resolved (2026-12-14, Andrej):** b, the 87 rows named recurrences stay, no data change. Your test was "drop if there is a leak and keep if otherwise", and no leak shows: the source gives one row per patient ("n=2801 patients", GEO's overall design), the closest pair holding a recurrence correlates 0.9907 against a 99th percentile of 0.9925 and control pairs up to 0.9969, 1 of the 87 has a partner at 0.99 or above in another source set, and 118 of the 129 pairs at 0.99 or above sit inside one set, held out whole. The rule's own question is unanswered against the rows as well: the case list records neither a carried-over diagnosis nor treatment between two specimens. The Label origin note of `curation_comments` says so beside the metastases of issue 15; the source sets of issue 13 stand, as no row leaves. A CC line in the record.

13. **Search the held-out source sets again so that every tested diagnosis keeps at least 5 training samples?**

   * **Problem:**
     - The three source sets were searched only for one training sample per tested diagnosis, so in 29 diagnosis-set pairs the training side holds 1 to 4 samples of the diagnosis (choroid plexus carcinoma: 1 training sample for 27 tested rows).
     - Those 342 tested rows (13% of the tested rows) carry 1,039 of the 2,234 log-loss units (46%): a log loss of 3.04 on the shipped sets against about 0.65 for the same rows under random folds.
     - A deployed classifier trains on the whole reference cohort, so these rows measure a training side starved by the split, not a new centre's sample, and about 57% of the gap the splits comment quotes against random folds is this starvation.
   * **Reopens:** issue 12, settled by Andrej on 2026-12-07 as option b (three fixed sets of tissue sources); the held-out sources stay, the minimum of training samples per tested diagnosis is the question.
   * **Background:**
     - A diagnosis that one source sent almost alone is tested on that source's rows while its training side holds the few rows other sources sent: adamantinomatous craniopharyngioma 24 tested on 1, schwannoma 22 on 1, retinoblastoma 21 on 1 (split auditor).
     - A minimum of 5 extends the reasoning already accepted for the 10 single-source diagnoses (128 rows never tested): a diagnosis that other sources hold fewer than 5 times is treated like a single-source one, and the accepted count of rows never tested rises from 128 to 393.
     - With 3 sets the new search reaches the most rows any assignment can test at a minimum of 5 (2,389; the bound is the same with 4 and 5 sets); 18 near-single-source diagnoses are then tested on 1 to 4 rows each, the data's limit, as only that many of their rows come from outside their main source.
   * **Effect on the task:** under the shipped sets a method that learns a class from one example, or spreads probability onto rare classes, gains on 12% of the rows and nearly half the score; the ranking of models is compressed (random forest against logistic regression 1.16 times the log loss on the starved rows, 2.02 on the rest, devil's advocate).
   * **Experiments:** logistic regression on 10,000 random probes (second round: C=0.01, standardised, seed 0, the claim auditor's model; recorded: C=0.05 with `material`, issue 12), log loss (lower is better) and accuracy, each variant against stratified random 3-fold out-of-fold predictions on the same rows; all counts on the 2,782 rows shipped today, so they change with issue 14:

     | Split | Tested rows | Rows with 1-4 training samples | Log loss held out / random, same rows | Accuracy held out / random | Source |
     |---|---|---|---|---|---|
     | Shipped sets, recorded | 2,654 | not counted | 0.807 / 0.373 | 77.0% / 88.3% | issue 12 |
     | Shipped sets (a) | 2,654 | 342 | 0.842 / 0.401 | 75.8% / 87.6% | split auditor (claim auditor 0.848 / 75.2%) |
     | Shipped sets, rows with 5 or more training samples (b) | 2,312 (767 / 744 / 801) | 0 | 0.518 / 0.364 | 83.8% / 88.3% | split auditor |
     | New search, minimum 5, 3 sets (c) | 2,389 (796 / 796 / 797) | 0 | 0.579 / 0.389 | 82.3% / 87.6% | split auditor; devil's advocate reproduced |
     | New search, minimum 5, 5 sets | 2,389 (450 to 586) | 0 | 0.545 / 0.389 | 83.7% / 87.6% | split auditor |
     | New search, minimum 8, 3 sets (54 of 64 testable diagnoses tested) | 2,281 | 0 | 0.529 / 0.342 | 84.3% / 88.9% | split auditor |

     Per-row log loss on the shipped sets by the training samples of the row's diagnosis in its split (split auditor):

     | Training samples of the diagnosis | Rows | Shipped sets | Random 3-fold, same rows | Loss units, shipped |
     |---|---|---|---|---|
     | 1 | 186 | 3.49 | 0.50 | 648 |
     | 2-3 | 130 | 2.54 | 0.72 | 330 |
     | 4 | 26 | 2.32 | 1.40 | 60 |
     | 5-10 | 221 | 1.16 | 0.97 | 257 |
     | 11-30 | 642 | 0.84 | 0.49 | 539 |
     | more than 30 | 1,449 | 0.28 | 0.22 | 401 |

     The source shift stays once the starved rows go (0.579 against 0.389 on the same rows under c), so holding out sources still earns its place. The record's matched-removal control (0.75 against 0.37) cannot be matched for the starved diagnoses, whose other sources hold 1 to 3 rows.
   * **Consistency:** `sarcoma_methylation_classification` and `treehouse_pediatric_tumor_type` also hold out fixed sets of places; the minimum per tested class has not been set in either.
   * **Panel:** the split auditor found it and recommends c; the claim auditor found the same independently (43% of the loss on 1 to 3 samples); the devil's advocate, the advocate and the critic all agree on the new search (the devil's advocate lists it as his option b); the split auditor also offers 5 sets or a minimum of 8 (the source's own class minimum, 10 more diagnoses never tested).
   * **Reflection:** evidence misread: the loss on the shipped split was read as source shift without splitting it by the training count of the row's diagnosis, and the place-set check ("every tested class keeps training rows from other places") let one sample count[^tp8_13].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Three sets searched for 1 training sample (implemented) | `CENTRE_SETS` as decided; 2,654 tested rows | most rows tested; no change | 342 rows tested on 1 to 4 training samples carry 46% of the loss; the held-out gap overstates the source shift |
     | b | Keep the sets, test only rows with 5 or more training samples | `CENTRE_SETS` unchanged; a row whose diagnosis has fewer than 5 training samples in its split sits that split out; 2,312 tested | sets unchanged; no starved rows | sets uneven (744 to 801); 77 rows fewer than c |
     | c | Search the sets again with a minimum of 5 as the first criterion | new `CENTRE_SETS`, the minimum asserted; 2,389 tested (796 / 796 / 797), all 64 testable diagnoses tested, 393 rows never tested | most rows any assignment can test at 5; balanced sets; no starved rows | 28 of 52 sources change set; 18 diagnoses tested on 1 to 4 rows |

     Effort: c needs the set search re-run and a rebuild; b only a filter in `_make_splits`.

   * **Recommendation:** c: it removes the starved rows at the least cost in tested rows, keeps three balanced sets and every testable diagnosis, and extends the reasoning already accepted for the single-source diagnoses. Run the search after issue 14, whose row drop changes the counts above[^split36_13]. **Decision:** a, b or c?

   **Notes for the AI:**
   - c: after issue 14's rows are settled, re-run the set search of issue 12 (100,000 random assignments, the best 30 improved by single-source moves) ranked first by "every tested diagnosis has 5 or more training samples in its split", then by tested rows, then by the spread of set sizes, no set under 33; a diagnosis whose other sources hold fewer than 5 rows trains in every split that does not hold out its main source and is never tested; replace `CENTRE_SETS`, add `MIN_TRAIN_PER_DX = 5` and assert it in `_make_splits`; update the asserts on single-source diagnoses, the `splits_rows_never_tested` acceptance (393 on today's rows), the splits comment (quote the minimum-5 numbers, 0.579 against 0.389 on today's rows, in place of the 0.81 / 0.37 sentence and the matched-removal control), the task summary's split and the curation notes; `dataset check`, the split, task and leak probes; a CC line.
   - b: in `_make_splits`, move the rows whose diagnosis has fewer than 5 training samples in the split to the split's unused rows; the same texts and checks.
   - Either way, the record's issue-12 numbers stay as recorded; the new numbers go into the Resolved line.

   [^tp8_13]: **TP-8** (Must; narrows TP-5): a short class is a question about the class, and `Too Small` applies
     when the short classes carry a large share of the score. **L-PLACE.sets** (split tree, place step): fixed sets of
     whole places; every tested class keeps training rows from other places.
   [^split36_13]: **SPLIT-36** (Should): the split is decided by the tree walked from the collection type; here the
     place step ends at fixed place sets. **TP-5** (Must): a handful of units of a class per test fold is what makes a
     class too small; the minimum of 5 mirrors the task probe's few-minority threshold (split auditor).

    **Andrej (2026-12-12, change):** Option c: Search the sets again with a minimum of 5 as the first criterion.

    **Resolved (2026-12-14, Andrej):** c, the source sets searched again. `dataset.py` carries `MIN_TRAIN_PER_DX = 5`, and `_make_splits` tests a sample only where its diagnosis keeps five or more training samples once its source is held out, which it asserts. The search (100,000 random assignments of the 52 sources to three sets, the best 30 improved by moving one source at a time, ranked by the samples a split can test under the minimum, then by the spread of the sets, no set under 33) gives the `CENTRE_SETS` that ship: 2,389 tested samples (796, 796 and 797; 51, 52 and 54 of the 74 diagnoses, the same 64 ever tested as before), training sides of 1,832, 1,937 and 1,795, and 393 samples never tested (the 128 of the 10 diagnoses one source sent alone, and 265 whose diagnosis keeps fewer than five training samples while their source is out), accepted in `splits_rows_never_tested`. 2,389 is the most any assignment can test under the minimum, whatever the number of sets: a sample is testable only where its diagnosis holds five samples from sources other than its own, and 2,389 do. 18 diagnoses are tested on 1 to 4 samples each, the data's limit. 28 of the 52 sources change set; Heidelberg (776 samples, 586 of them tested) is now in the third set, with six other sources. No row and no feature changes. Searched on the 2,782 rows as they stand; should issue 14 drop the 87 named recurrences, the search is run again on the rows left.

    | Split | Tested samples | Log loss | Accuracy |
    |---|---|---|---|
    | Sets of 2026-12-07 | 2,654 | 0.840 | 75.8% |
    | Sets of 2026-12-07, on the 2,389 the new sets test | 2,389 | 0.581 | 82.3% |
    | New sets (minimum 5) | 2,389 | 0.579 | 82.2% |
    | Random folds, 3 stratified, on the same 2,389 | 2,389 | 0.389 | 87.6% |

    Logistic regression, C=0.01, standardised, 10,000 random probes, the model the issue's table uses. What the old sets measured beyond the new ones was the training sides the split starved, not the source: on the samples both test the two give 0.581 and 0.579, while the source shift stays (0.579 against 0.389 under random folds). The splits comment, the task summary's split, the group definition, the time basis and the accepted warnings are rewritten on the new sets, and the material and clinical-field notes on the numbers measured without the starved samples (issue 6 and issue 11 stand). The rebuilt folder passes the bundle check with 0 errors and 0 warnings; the stratification warning no longer fires and left the accepted list, which is now five entries. The task probe reads log loss 0.562 for the selected linear model (macro AUC 0.993) against the dummy's 3.685, on all three splits. The leak probe finds no shortcut: 0.968 macro AUC on all probed features against 0.743 for the best single column, 0.601 and 0.643 for a shallow tree of depth 2 and 3, nothing from missing indicators or from the number format, and dropping either of the two strongest columns leaves the whole at 0.969 and 0.968; its remaining per-column ablations did not finish in the time allowed.

15. **Keep the 20 rows the source names as metastases, though a metastasis is a later specimen of a tumour whose type is usually on file?**

   * **Problem:**
     - The case list's `Disease Stage` names 20 kept rows `metastasis`: malignant melanoma 12 (all 12 rows of the class), Ewing sarcoma/PNET 4, esthesioneuroblastoma 2, pineoblastoma 1, myxopapillary ependymoma 1; 12 from Heidelberg.
     - As worded, the rule on labels already known covers them: the source names the group, and the primary's type is usually on file when the metastasis is profiled[^sel7_15]; a brain metastasis of unknown primary, a real use, is not covered, and the source does not mark which these are.
     - Dropping them removes melanoma as a class (0 rows), whose only form in the brain is a metastasis.
   * **Background:** the rule names recurrences as its example. With issue 14's a or c, Ewing sarcoma (14 rows: 3 recurrences, 4 metastases) falls to 7 and leaves with the floor of 8; with issue 14's b it stays at 10.
   * **Effect on the task:** a kept metastasis may ask the model to confirm a primary the clinician already knows; dropped, the task loses the brain metastases of non-CNS tumours as a class.
   * **Experiments:** rows and diagnoses after the drop, arithmetic on the mediator's counts; the relation test as in issue 14 (devil's advocate; the same-diagnosis rows cover the four diagnoses other than melanoma, which has no other rows):

     | Issue 14 | Keep the 20 (a): rows / diagnoses | Drop the 20 (b): rows / diagnoses |
     |---|---|---|
     | a, drop all recurrences | 2,682 / 72 | 2,655 / 70 |
     | b, keep | 2,782 / 74 | 2,762 / 73 |
     | c, drop 66 | 2,703 / 72 | 2,676 / 70 |

     | Folds | Metastases: log loss (20 rows) | Same diagnoses' other rows |
     |---|---|---|
     | Random 3-fold | 0.253 | 0.206 |
     | Shipped source sets | 1.951 | 0.397 |

     The gap on the shipped sets is melanoma's: it is a near-single-source diagnosis tested on a starved training side (issue 13), and the same-diagnosis column has no melanoma rows; under random folds the relation is unchanged.

   * **Consistency:** no precedent drops metastases under this rule; `sarcoma_methylation_classification` dropped its `manifestation` column (primary, recurrence or metastasis) for its blanks, not its rows.
   * **Panel:** neither the advocate nor the critic asks to drop them, and both leave it to the curator's reading of "may already be known"; the devil's advocate found the relation unchanged under random folds.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the 20 (implemented) | rows unchanged | keeps melanoma, a real brain-tumour class; the rule's example is recurrences | a named group whose label may be known stays |
     | b | Drop the 20 | the metastases leave, and with them the classes that fall below 8 (melanoma; Ewing sarcoma under issue 14 a or c) | reads "may already be known" strictly, as issue 14 a | melanoma leaves as a class; a brain metastasis of unknown primary, a real use, is no longer tested |

   * **Recommendation:** a, with a line in Label origin that the 20 are named metastases whose primary may be known: the rule's example is a recurrence, and dropping them removes a whole class whose only form in the brain is a metastasis; if you read "may already be known" strictly, as for issue 14 a, b drops them for the same reason. **Decision:** a or b?

   **Notes for the AI:**
   - a: add to the Label origin note: "20 rows are named metastases (malignant melanoma 12, Ewing sarcoma/PNET 4, esthesioneuroblastoma 2, pineoblastoma 1, myxopapillary ependymoma 1); the primary's type may be on file, as for a recurrence; they stay, as the rule names recurrences and melanoma reaches the brain only as a metastasis (review issue 15, a)"; no data change.
   - b: drop the rows whose `Disease Stage`, stripped, is `metastasis` with issue 14's drop, before the floor of 8; update the asserts (rows, diagnoses) and the notes; re-run the set search of issue 13 after it; a CC line.

   [^sel7_15]: **SEL-7** (Must; amended 2026-11-29, Lennart): when the features are dated per row and the source shows
     that for a group of rows it names the label may already be known (patients who come back with a recurrence), that
     group is dropped and the rest kept.

    **Andrej (2026-12-12, change):** Option b: Drop the 20.

    **Answer (AI, 2026-12-12):** the same check as issue 14, whose options decide this issue too (option c there keeps the 20 metastases).

    **Andrej (2026-12-14, ok):** We can keep since in this case there is no leak and those samples can simply be seen as re-checked.

    **Resolved (2026-12-14, Andrej):** a, the 20 metastases stay, no data change: the Label origin note of `curation_comments` now lists them by diagnosis, says that the primary's type may be on file as for a recurrence, and gives the reason they stay (the rule names recurrences, melanoma reaches the brain only as a metastasis, and typing the specimen is a re-check the use case asks for). A CC line in the record.

16. **Keep the array-batch channel, now that it is measured at about 4% of the score, or close it by re-splitting?**

   * **Raised (AI, 2026-12-14):** the matched batch control of this round contradicts the sentence that disposed of the channel in round one.
   * **Problem:**
     - Removing a scored sample's same-diagnosis training batch-mates from the training side and refitting costs 0.093 log loss by date (SE 0.024) and 0.121 by chip (SE 0.030) beyond removing as many random training rows of that diagnosis, which is 0.023 of the shipped 0.5618 and 4.1% of the score.
     - The arrays were not run at the sending centre, so holding out a tissue source holds out neither the array laboratory, nor the chip, nor the processing day: 590 of the 2,389 scored samples (24.7%) share a processing day with a training sample of their own diagnosis and 169 (7.1%) share a chip with one.
     - No `CC` line and no numbered issue ever settled this channel, and the clause that disposed of it in round one — "a route test on the processing date, which the source hold-out does not hold out either, shows no pull towards a date-mate's class" — claims a test that was run on the retired 91-class target and the retired sets[^leak39_16].
   * **Background:** the rule is a Must: a source batch that follows the classes is judged by a route test, with no measured shortcut it is kept with the marker, a shortcut models use is removed, and a small shortcut is the curator's call for each dataset, with its measured size in the record. The exception that needs no call — a shortcut sitting only on rows the split never scores — does not apply here, because these are scored rows. Two arms rule out the cheap explanations: a batch-mate of *another* diagnosis goes with a higher loss (0.94 against 0.62 by chip, 0.92 against 0.57 by date), so "cohort samples are simply easier" does not fit; and sharing a chip or a day raises profile correlation as much between diagnoses as within (+0.0086 against +0.0075 by chip, +0.0039 against +0.0091 by date), so the lift is technical, not a shared subtype.
   * **Effect on the task:** none on the rows, the features or the folds under the recommended option. Neither the chip nor the date is shipped, so no participant can target the route; a model picks it up only through the betas, and every participant picks it up equally, which is what the task gamer measured from the other side (the chip-mate vote is worse than the prior, blending it in costs 0.07, and on chip-sharing test rows the honest model shows no consistent sign). What it changes is what the headline number means: about 4% of it is a batch neighbourhood that a new centre's sample would not have, so the score is that much optimistic as a measure of transfer.
   * **Experiments:**

     | Batch key | Scored samples with a same-diagnosis training mate | Loss as fitted | Mates removed | As many random same-diagnosis rows removed | The route pays |
     |---|---|---|---|---|---|
     | chip | 169 (7.1%) | 0.2927 | 0.4288 | 0.3077 | **0.121** (SE 0.030) |
     | processing date | 590 (24.7%) | 0.3549 | 0.4709 | 0.3775 | **0.093** (SE 0.024) |

     Six control draws; the arms are matched to within 2% of the gap. Per split the route pays 0.124 / 0.047 / 0.112 by date — smallest in the split whose scored samples come mostly from one external sender, largest where the source's own centre is scored.

     | Mean log loss within the diagnosis | Chip (18 diagnoses) | Date (19 diagnoses) |
     |---|---|---|
     | a training sample of the **same** diagnosis on it | 0.62 | 0.57 |
     | training samples on it, all of **other** diagnoses | 0.94 | 0.92 |
     | no training sample on it | 0.74 | 0.78 |

     Closing it by chip was measured in round one: log loss 0.73 to 0.83, with 9 to 29 test samples of an absent class in 4 of 6 splits.
   * **Consistency:** the pattern for a sequencing route or batch that follows the classes names only the sibling collection of tumour profiles, and only its drops; the kept cases of the same kind (this dataset's material, the sibling's array type) were measured by the same route test and found to carry no shortcut. This is the first time one of these datasets measures a route that *does* carry something, which is exactly the branch the rule gives the curator.
   * **Panel:** the split auditor measured it and recommends accepting it in writing, not re-splitting ("nothing I measured argues for changing a row, a feature, a fold or the metric"). The advocate concedes the finding in full and calls the remedy a sentence. The critic agrees on the remedy but holds that the call itself has never been made on the shipped data and that the rule asks for it. The task gamer could not use the channel from the participant's side. The practitioner asks, independently, that the text stop claiming the array laboratory is held out.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the channel (implemented), and put its size on file | the splits comment, the class-dependent recording bullet and the record say that a quarter of the scored samples share a processing day with a training sample of their diagnosis, that removing those mates costs 0.093 log loss (SE 0.024) beyond a matched removal of as many random training rows of that diagnosis — about 4% of the score — and that neither key is shipped | nothing a participant can target; keeps the 2,389 scored samples and every tested diagnosis in training; the size is on file, as the rule asks | the headline score stays about 4% optimistic as a measure of transfer to a new centre |
     | b | Hold out whole chips instead of tissue sources | the group becomes the array slide | closes the chip part of the route | measured: 0.73 to 0.83, 9 to 29 test samples of an absent class in 4 of 6 splits — the starvation the floor of five was adopted to remove; and it drops the source hold-out, which is the use case |
     | c | Hold the processing day out inside the source sets | each split also drops the training samples sharing a scored sample's processing day | closes most of the route and keeps the source sets | removes a quarter of the scored samples' training neighbourhood and runs into the floor of five, so diagnoses leave the scored set; the sets must be searched again |
     | d | Drop the route's rows from scoring | the 590 scored samples with a same-diagnosis training date-mate are not scored | no batch neighbourhood among the scored samples | gives up a quarter of the score for a 4% effect; these are ordinary cohort submissions, not a recording artefact |

   * **Recommendation:** a. The mildest rung that resolves it: repair at the origin is not available (there is no cleaner recording to go back to), and fixing the definition costs more than the 4% it buys and breaks the floor that the previous round introduced. **Decision:** a, b, c or d?

   **Notes for the AI:** on **a**, write in the splits comment, in place of the clause struck in the third round's text repairs: "a quarter of the tested samples have a training sample of their own diagnosis on their processing date; removing those batch-mates and refitting costs 0.093 log loss (SE 0.024) beyond removing as many random training samples of that diagnosis, about 4% of the score, and 0.121 (SE 0.030) over the 7.1% that share a chip — the chip and the date are not shipped, so a model can only pick the batch up through the betas"; add the same two numbers to the class-dependent recording bullet (the convention asks it to say how much the recording gives away) and one line to `fit_reason` ("part of the score rests on a batch neighbourhood a new centre's sample would not have"); add a record `CC` line with the size and the decision. Nothing in the data changes; no probe is re-run; the generated report is rebuilt. On **b** or **c**, the sets must be searched again under the floor of five, every count in the splits comment, the task summary, the group definition and the accepted warnings changes, and the split and task probes are re-run; expect scored samples to fall below 2,389, which is the analytic ceiling under the floor. On **d**, the same, plus a new acceptance text for the rows that stop being scored.

   **Resolved (2026-12-15, Andrej):** retired, the split and the sets unchanged, with the measured size recorded.
   It is not a leak: nothing of a test sample reaches training, and what the model picks up is a chip and date
   artefact that follows the diagnoses - the same kind this record already carries `Class-dependent Recording` for.
   Nor can it be used: neither key is shipped, and the task gamer that voted with the chip-mates did worse than the
   prior. The 0.093 and 0.121 are on the 24.7% and 7.1% of samples that have such a mate; over the score they are
   0.023 of 0.5618, about 4%. What is true and worth keeping is that a new centre's sample would not have the
   neighbourhood, so the score is about 4% optimistic as a measure of transfer; that sentence and the two figures
   are now in the array-batch note. Re-splitting was measured and is worse (log loss 0.73 to 0.83, with 9 to 29
   test samples of an absent class in 4 of 6 splits). The record has the CC line.

   [^leak39_16]: **LEAK-39** (Must): a route that is a batch of the source (a sequencing centre, run, array type, tissue
     material) and follows the classes is judged by a route test: with no measured shortcut it is kept with the marker;
     a shortcut models use is removed; a small shortcut is the curator's call for each dataset, with its measured size
     in the record. A shortcut sitting only on rows the split never scores, whose removal does not improve the score,
     needs no call. Marker: `Class-dependent Recording`.

17. **File the short-class share with the keep, or record the keep as an exception, as the sibling's was?**

   * **Raised (AI, 2026-12-14):** the precedent checker's consistency check of this round, now with the number it asked for.
   * **Problem:**
     - The 19 diagnoses of 10 or fewer samples (13 of them scored, 90 scored samples) carry **11.1% of the best family's log loss on 3.8% of the scored samples**.
     - The short-class rule keeps a rare class of the source's own labels whose rows carry about their share of the loss, and applies the marker when the short classes carry a large share of the score, measured on the split that ships[^tp8_17].
     - The record carries no exception line, and the Small classes note gives counts rather than a share and no reason for the keep beyond the source's own floor of 8.
   * **Effect on the task:** none on the rows or the folds under any option; the question is what the record says and whether the two methylation datasets read as one rule applied twice.
   * **Experiments:**

     | | Scored samples | Share of scored | Share of the loss | Mean log loss | Accuracy |
     |---|---|---|---|---|---|
     | 19 diagnoses of 10 or fewer samples | 90 | 3.8% | **11.1%** | 1.653 | 61.1% |
     | the other 55 diagnoses | 2,299 | 96.2% | 88.9% | 0.519 | 85.0% |

     | Robustness | Result |
     |---|---|
     | the same classes under stratified random folds | 14.4% of the loss on the same 3.8% — a *larger* share, so the source hold-out does not inflate what they cost |
     | other model families | 12.5% (`linear`), 9.1% (`random_forest`) |
     | per split | 17.6%, 5.8%, 13.2% |
     | fitting without the short diagnoses in training | the other diagnoses' loss falls 0.5191 to 0.4952 (−4.6%); at the sibling the same test gave −24% |
     | what the 11.1% contains | a third of it is one diagnosis of 8 samples whose profiles sit in another diagnosis's methylation classes (issue 18) |

   * **Consistency:** the filed cases are a dataset retired at 51-54% of the loss, one whose floor was raised at 22-62% on 4-19% of the rows, the sibling kept as an exception at 40.4% on 11.9%, and the rule's own named keep at 4.8% of the loss on 0.7% of the test rows — a higher multiple of its share than this dataset's. At 11.1% on 3.8% this case sits below every dataset that was actioned and above the one that was not.
   * **Panel:** the split auditor, the advocate and the critic all read the rule's test as passing here and ask for the number to be filed with the keep rather than an exception recorded. The precedent checker, who raised the check before the number existed, recommended recording the exception on the sibling's ground. The answer to a consistency check is the curator's, which is why this is an issue and not a text repair.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the floor (implemented), and file the measured share with it, no exception | the Small classes note gains the share (11.1% of the loss on 3.8% of the scored samples, 14.4% under random folds, −4.6% on the rest without them in training) and the floor's reason (the source's own minimum of 8 cases) | the rule's test is answered with the measurement it asks for; the fact that sets it apart from the sibling is written (11.1% against 40.4%, −4.6% against −24%) | a reader comparing the two methylation datasets sees an exception on one and none on the other |
     | b | Record the keep as an exception, as the sibling's | an exception line in the record and in the notes, on the sibling's ground: a rare entity is what the use case sends to such a classifier | the two datasets read alike | records an exception the measurement does not need, and makes the rule look stricter than its own keep case |
     | c | Raise the floor above the source's 8 | the short diagnoses leave the target | the share falls | departs from the source's own minimum per class, which both methylation datasets rest on; loses 19 diagnoses the use case meets |

   * **Recommendation:** a. **Decision:** a, b or c?

   **Notes for the AI:** on **a**, one sentence in the Small classes bullet and one `CC` line; the filed cases row of the short-class rule gains this dataset with its number. On **b**, the same plus an exception line in the record, the dataset's notes and the rule's Cases table, naming the fact and the higher principle it serves. On **c**, a target change: a new floor in the definition, every count in the task summary, the notes and the decision tables, a new search of the sets under the floor of five, and the split and task probes re-run.

   **Resolved (2026-12-15, Andrej):** merged into `sarcoma_methylation_classification`'s issue 13, which asks the
   same question of the sibling's short classes and now decides both. The two were one question answered twice: the
   short-class rule's test on a pair of methylation datasets, with the same recommendation on each. The chosen option
   there applies here, and this record takes the `CC` line with it.

   [^tp8_17]: **TP-8** (Must; narrows TP-5): a short class in a multiclass task is a question about that class, not
     about the task; `Too Small` applies when the short classes carry a large share of the score, and a rare class of
     the source's own labels whose rows carry about their share of the loss stays.

18. **Does the merge criterion "a variant WHO 2016 lists under its entity" reach the variants that ship as their own diagnosis?**

   * **Raised (AI, 2026-12-14):** from the loss decomposition; the split auditor flagged it as a target question and no practitioner answered it. The classification fact below I checked myself.
   * **Problem:**
     - The definition merges tanycytic ependymoma into ependymoma as "a variant WHO lists under its entity", and ships pilomyxoid astrocytoma — a variant WHO 2016 lists under pilocytic astrocytoma — as its own diagnosis of 8 samples.
     - Two further WHO 2016 variants appear to ship as their own diagnosis as well, gliosarcoma, IDH-wildtype (8) and melanotic schwannoma (8), which a practitioner should confirm before anything is merged.
     - The criterion the definition applied is narrower than the one it states: a label with no definition outside molecular profiling (the two medulloblastoma groups), a sample description that is not a diagnosis (the low-tumour-content glioblastoma), and a one-sample variant that the floor of 8 would otherwise have dropped (tanycytic ependymoma, and the fetal normal pituitary)[^use5_18].
   * **Background:** WHO 2016 lists pilomyxoid astrocytoma as a variant of pilocytic astrocytoma and suppressed the grade it carried in 2007 ("the suggestion was made to suppress grading of pilomyxoid astrocytomas until further studies clarify their behavior" — Louis et al., *Acta Neuropathologica* 131:803-820, 2016, doi:10.1007/s00401-016-1545-1; "pilomyxoid astrocytomas (a variant of pilocytic astrocytoma)" — Wesseling and Capper, *Neuropathology and Applied Neurobiology* 44:139-150, 2018, doi:10.1111/nan.12432).
   * **Effect on the task:** the 8 pilomyxoid astrocytoma samples carry **3.8% of the whole benchmark score at accuracy 0**, their profiles sitting in the methylation classes of pilocytic astrocytoma (164 samples), which the shipped target keeps apart from them. Merging them would remove that 3.8%, remove one scored diagnosis and change 8 labels; merging all three candidates would change 24 labels and remove three diagnoses.
   * **Experiments:**

     | Diagnosis | Rows | Scored | Mean log loss | Share of the whole score | Accuracy |
     |---|---|---|---|---|---|
     | Pilomyxoid astrocytoma | 8 | 8 | 6.381 | 3.8% | 0% |
     | Pilocytic astrocytoma | 164 | 164 | — | — | — |

     The same structure dominates the score outside the short classes: ependymoma and anaplastic ependymoma together carry 23.5% of the loss and share two methylation classes, and the target keeps them apart by grade.
   * **Consistency:** the merges were settled with the floor of 8, where the background names tanycytic ependymoma and the fetal pituitary as "written as their entity, as WHO lists them under it"; pilomyxoid astrocytoma was never considered, so this is a new question, not a reopening. Against it stands the target rule: predict what the actor signs out, and the case list records "pilomyxoid astrocytoma"[^use5_18].
   * **Panel:** the split auditor raised it and recommends leaving it ("the loss is honest signal about what a methylation profile cannot separate, which is what the benchmark is for"); the critic notes it and does not press it; the advocate argues against merging on the ground that the target was settled. None of the three checked whether WHO 2016 lists the diagnosis as a variant, which is the fact the definition's own criterion turns on.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the diagnoses as the case list records them (implemented), and make the written criterion match what was applied | the merge reason in the notes and the code comment says what it did: a label with no definition outside molecular profiling, a sample description, and a variant of one sample the floor would otherwise drop | no target change; the pathologist's recorded sign-out stays the label; the 3.8% is a true limit of the measurement, which a benchmark should show | a reader who knows the classification sees two WHO variants treated differently, settled only by a sentence |
     | b | Merge pilomyxoid astrocytoma into pilocytic astrocytoma | 8 labels change, 73 diagnoses remain | applies the stated criterion to the one case where it is confirmed and large | removes 3.8% of the score, which is a real confusion the clinic also has; the case list's own name is overwritten |
     | c | Apply the criterion to every WHO 2016 variant in the list | the practitioner checks each of the 74 diagnoses against the WHO 2016 variant list; the variants merge into their entity | one rule, applied once, everywhere | a class-by-class reading; up to three diagnoses and 24 labels change; a target change this late needs the probes re-run |

   * **Recommendation:** a. The merges that were made all remove a label the source did not sign out as a diagnosis or keep a row the floor would drop; pilomyxoid astrocytoma is neither, and its loss is the measurement's own limit. **Decision:** a, b or c?

   **Notes for the AI:** on **a**, one clause in the Target bullet and in the merge dictionary's comment, plus a `CC` line; nothing else changes. On **b**, add the diagnosis to the merge dictionary, recount everything that names 74 diagnoses (task summary, notes, decision tables, accepted warnings), re-run `dataset check`, the split and the task probe, and re-measure the short-class share of issue 17. On **c**, the practitioner first lists which of the 74 diagnoses WHO 2016 names as a variant of another shipped diagnosis, with the quote per diagnosis; then as for b.

   [^use5_18]: **USE-5** (Must): predict what the actor would act on, at the resolution they act on it; check how the
     source built its label before accepting it.

   **Andrej (2026-12-16, ok):** as implemented, option a.

   **Resolved (2026-12-16, Andrej):** a: the diagnoses stay as the case list records them, and the written criterion now says what the merges did. The merge dictionary's comment and the Target note give the common ground of the four merges — a label with no definition outside molecular profiling (the two medulloblastoma groups), a sample description that is not a diagnosis (the low-tumour-content glioblastoma), and a one-sample variant and a fetal sample that the minimum per class would drop — and state that being a WHO 2016 variant is not itself a reason to merge, so pilomyxoid astrocytoma (8), gliosarcoma IDH-wildtype (8) and melanotic schwannoma (8) stay as signed out. The 8 pilomyxoid samples carry 3.8% of the whole score at accuracy 0, a limit of what a profile separates, which the note now records. No target, row or fold change.

**Review panel:** ship after the text is repaired (third-round mediator, 2026-12-14). Third round: validity holds — no leaking column, sixteen failed attacks by the task gamer, the split reproduces to the row, no exact copy across the split and no missing-indicator or number-format channel — and no row, feature, fold or metric changes; nineteen text repairs are applied, four of them correcting statements that are false of the data that ships. One open route, the array batch, is measured at 4.1% of the score and needs the curator's call with its size on file (issue 16); the short classes carry 11.1% of the loss on 3.8% of the scored samples, which the curator files against the sibling's exception (issue 17); and the merge criterion the definition states is not the one it applies (issue 18). Against the blind reviewer and the task gamer: "~6% of test rows are in classes with no training example, so log loss is unusable" is measured on a three-fold grouped split the reviewer built himself, and "393 rows are silently dropped" misreads the rule (fewer than five training samples, not zero); the reading that the target is a relabelling of a clustering of these same arrays is refuted against the case list (one methylation class holds three different diagnoses, 30 of the 74 diagnoses span two or more classes, glioblastoma IDH-wildtype 15). Value: the dummy's 3.685 against 0.562, with a real spread between model families; the metric is the fallback, confirmed verbatim. Weighed: gap +, use case + (a classifier in routine neuropathology), source + (Nature paper, GEO), shape +, risk − (one accepted batch channel, declared).
ship after changes (second-round mediator, 2026-12-12). Second round: decisions 1 to 11 stand; the reasons of issues 6 (material) and 11 (clinical fields) are rewritten, as their measured gains came from the starved rows of issue 13, and the fit gets a line on the grade; the three source sets of issue 12 test 342 rows on 1 to 4 training samples of their diagnosis, 46% of the loss (issue 13, a minimum of 5); the 87 named recurrences were never checked against the rule on labels already known (issue 14, decided with `sarcoma_methylation_classification`), the 20 named metastases are a narrower question (issue 15); text fixes otherwise. Task gamer (second round): no exploit beyond using the test rows together (issue 7, b); nothing reopens. ship after changes (mediator). The five text changes are made; the one Must left is the classes drawn by clustering (issue 1), with advocate, critic and precedent checker agreeing on a class-by-class check. Claims: none refuted. Blind review: exclude as prepared, unless cut to the top 5-10k probes or moved to a high-dimensional track; dropped, because width is no reason to drop features and the curator picked this dataset for its width (2026-11-08). Task gamer: only test-batch rebalancing, about 8% log loss, now a protocol line. The rebuttal round was skipped: the advocate's and the critic's opening briefs converged.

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

<details><summary>Second round 2026-12-12: Mediator</summary>

**Recommendation**

**Ship after changes.** Judgment record: validity holds (no leak, target fit for the use case, the grouped split
stays); two task changes need the curator (the split's training minimum, the named recurrences); one narrower
question (the metastases). Everything else is text.

**Per decision**

| # | Decision | Verdict | One line |
|---|---|---|---|
| 1 e | WHO 2016 diagnosis as target, 74 classes | stands | grade pairs read 0.72-0.99 AUC against 0.41-0.65 permuted (`da_models.out`); add the `fit_reason` grade line |
| 2 a | no family column or score | stands | source never weighs levels; unattacked |
| 3 a | stratification warning (later dropped) | stands | moot since the splits stopped stratifying |
| 4 b | `Selection Bias` | stands | text fix on the "≥70%" wording only |
| 5 b | centre basis (superseded by 12) | stands | carried by 12 |
| 6 a | `material` kept, marker | stands | note re-measured: −0.0011 (SE 0.0003) on non-starved rows, no blanks; rewrite the note |
| 7 b | protocol line dropped | stands | rebalancing does not pay on held-out sets (0.632 -> 1.773 / 2.182) |
| 8/11 e | age, sex, location dropped | stands | stated reason falls (blanks +0.0002, SE 0.0005 on k=5 sets) but the outcome holds on "values add nothing" (−0.0008, SE 0.0007); rewrite the note |
| 9 a | merges, floor of 8 | stands | source's own minimum |
| 10 b | `Outdated` | stands | unattacked |
| 12 b | three held-out source sets | reopen (parameter) | the shift is real (k=5: 0.579 vs 0.389), but the "≥1 training sample" search puts 342 starved rows (12% of tested, 46% of the loss) in the score |

**Changes now, no decision needed**

* `fit_reason`: the grade within a type is a slide fact the profile predicts only in part (USE-5; issue 1 stands).
* Label origin: the source's class notes give the alteration in every case for the five 1:1 diagnoses (366 rows),
  unlike sarcoma's "frequently" for BCOR/CIC; the source does not say how the marker was tested (SEL-4; precedent
  checker a). This is the fact that sets cns apart from sarcoma's drop; no departure.
* Material note and Clinical-fields note rewritten with today's numbers (LEAK-39, LEAK-13; issues 6 and 11 stand).
* Leaf `L-PLACE.sets` text: "train in every split that trains their place" (SPLIT-36; cross item with sarcoma and
  treehouse, nothing changes here).
* Text fixes (P5): the chip sentence (27-39% of held-out rows have their chip in training; column auditor's
  replacement); the "0.81 / 77% against 0.37 / 88%" sentence restated from the k=5 numbers (0.579 / 0.389), and the
  matched-removal control (0.75 vs 0.37) not quoted as clean shift evidence, since it cannot be matched for the
  starved diagnoses; the dead "README's probe" pointer; "≥70% tumour content" -> areas selected at ≥70% by histology
  (case-list purity median 0.657); the 4 GEO / case-list material mismatches (keep GEO).

**Issues for the curator (ranked)**

**Issue 13. Re-search the held-out source sets so that every tested diagnosis keeps at least 5 training samples?**

* **Problem.** The set search accepted one training sample per tested diagnosis; 342 tested rows (29 diagnosis-set
  pairs) have 1-4 and carry 1,039 of 2,234 loss units (split auditor `model_compare.out`; claim auditor 43%).
* **Effect.** About 57% of the recorded held-out gap is starvation, not source shift; a deployed model trains on the
  whole cohort.
* **Numbers.** Recorded: LR 0.81 / 77% held out vs 0.37 / 88% random. Second round: starved rows 3.04 vs 0.50 random;
  k=5 sets 0.579 vs 0.389 (82% vs 88%).
* **Options.** (implemented) b: three sets searched for ≥1 training sample; c: new search with ≥5 per tested diagnosis
  as first criterion, asserted (2,389 tested, 796/796/797, all 64 testable diagnoses; `splits_rows_never_tested` 393);
  b': keep `CENTRE_SETS`, test only rows with ≥5 (2,312, sets 744-801).
* **Panel.** Advocate and critic agree on c; devil's advocate b'.
* **Recommendation: c** (TP-5/TP-8, SPLIT-36). Run the search after the row decision of issue 14: the counts above are
  on 2,782 rows and change with it.
* **Reflection.** Evidence misread: the loss on the shipped split was read as source shift without splitting it by
  the training count of the row's diagnosis.

**Issue 14. Drop the 87 rows the source names as recurrences (SEL-7)?**

* **Problem.** The case list's `Disease Stage` names 87 kept rows `recurrence`; no issue, CC line or panel report
  before this round looked at the column. SEL-7 (Must): when the features are dated per row and the source names a
  group whose label may already be known ("patients who come back with a recurrence"), the group is dropped.
* **Background.** 21 of the 87 are forms that often arise at progression (GBM IDH-mutant 7 of 28, anaplastic
  pilocytic 6 of 18, anaplastic astrocytoma IDH-mutant 5 of 53, anaplastic ependymoma 3 of 91); the other 66 are
  entities diagnosed at the first operation. Stage is named for 885 rows (32%), 39 of the 87 from Heidelberg; unnamed
  recurrences remain under any option, as in treehouse. One row per patient, so no primary of these rows is in the data.
* **Numbers (mediator's count on the case list, verified).** Under a and under c the same two diagnoses fall below the floor of 8:
  desmoplastic infantile astrocytoma/ganglioglioma 8 -> 7, diffuse leptomeningeal glioneuronal tumour 8 -> 6, **13
  rows** (6 + 7; the advocate's 14 and its 2,702 are off by one). Their recurrences are not progression forms.
  a: 2,782 − 87 − 13 = **2,682 rows, 72 diagnoses**; c: 2,782 − 66 − 13 = **2,703 rows, 72 diagnoses**. Relation test:
  recurrences against their diagnosis's other rows +0.062 (SE 0.104) random, +0.252 (SE 0.134) shipped (devil's
  advocate); treehouse rejected "no shift" as a reason to keep (issue 9 d).
* **Options.**

  | | Option | Rows / diagnoses |
  |---|---|---|
  | (implemented) | keep all 87, never checked | 2,782 / 74 |
  | a | drop all 87, as treehouse (issue 9 d); the two diagnoses below 8 leave (issue 9 floor) | 2,682 / 72 |
  | c | drop the 66 non-progression recurrences, keep the 21 progression forms; the two diagnoses below 8 leave | 2,703 / 72 |

  Option "keep with a written exception" is out: SEL-7 is a Must and neither side names a higher Must (both sides
  agree in their rebuttals).
* **The test, decided jointly with sarcoma's recurrences:** was the label set on the later specimen? If yes, the label
  was not known before the features and SEL-7 does not reach the row; if no, the row is dropped. For the 66 the answer
  is no (the entity was on file from the first operation; a WHO 2016 re-review applies to every row, not to
  recurrences). For the 21 it is yes only where the first operation showed a lower grade, which the case list does not
  record: these forms also occur at first diagnosis (an anaplastic ependymoma can recur as an anaplastic ependymoma),
  so for each of the 21 the label "may already be known" in the rule's words.
* **Recommendation: a.** It follows SEL-7's "may already be known" without a per-row assumption the data cannot check,
  and matches treehouse. c is the curator's weighing call: it keeps 21 rows on the reading that a higher grade at
  recurrence is a new label; choose it only with that reading written, and apply the same reading to sarcoma.
* **Consistency.** treehouse issue 9 d (dropped 228 named later samples, unchanged relation included);
  pheochromocytoma_paraganglioma_metastasis (recurrent presentations dropped). Sarcoma keeps its recurrences today
  without citing SEL-7; same test there.
* **Notes for the AI.** a: drop `Disease Stage` = `recurrence ` (trailing space) rows before the floor of 8; c: keep
  the four progression diagnoses' recurrences. Re-run the set search of issue 13 after this drop.

**Issue 15. Are the 20 rows the source names as metastases in SEL-7's reach?**

* **Problem.** `Disease Stage` = `metastasis` on 20 rows: malignant melanoma 12 (all 12 rows of that class), Ewing
  sarcoma/PNET 4, esthesioneuroblastoma 2, pineoblastoma 1, myxopapillary ependymoma 1; 12 from Heidelberg (job
  1538817).
* **Reach.** By the rule's wording yes: the source names the group, and a metastasis is a later specimen of a tumour
  whose type is usually on file (the same test: the label was set on the primary, not on this specimen). The exception
  is a brain metastasis with an unknown primary, a real use the source does not mark.
* **Effect of dropping.** Melanoma leaves as a class (0 rows), and with issue 14 a, Ewing sarcoma falls to 14 − 3 − 4
  = 7, below the floor; about 70 diagnoses. Relation test: 0.25 vs 0.21 random (devil's advocate), no shift.
* **Options.** (implemented) keep; drop all 20 (and the classes that fall below 8).
* **Panel.** Neither side asks to drop them; both leave it to the curator's reading.
* **Recommendation: keep**, with a line in Label origin that the 20 are named metastases whose primary may be known.
  The rule names recurrences as its example; dropping removes a whole class whose only form in the brain is a
  metastasis. A weighing: if the curator reads "may already be known" strictly, as for issue 14 a, drop them for the
  same reason.

**Agreed facts**

* 2,782 rows, 74 diagnoses, 428,799 betas; no leak in the columns (probe filter matches the authors' lists; chip and
  processing date pass the route test).
* Within-pair grade AUC 0.72-0.99 vs 0.41-0.65 permuted (random folds; centre confounding not excluded).
* Source shift real once starvation is removed: k=5 sets 0.579 vs 0.389.
* Clinical values add nothing (−0.0008, SE 0.0007); material −0.0011 (SE 0.0003) on non-starved rows.
* 87 named recurrences (21 progression forms), 20 named metastases; the floor counts above (mediator's count).

**Consistency with precedent**

* Grouped split: sarcoma 2 d, treehouse 1 D, tcga 3 B all hold out places.
* SEL-4 1:1 keep vs sarcoma's BCOR/CIC drop: set apart by the class-notes fact, once written.
* Clinical columns dropped as in treehouse 2 B; material kept as sarcoma's array type (3 a).
* SEL-7: issue 14 a matches treehouse 9 d; c would be the first recurrence group kept on a grade reading, and sarcoma
  must follow the same test.

**Task gamer**

Reported after the issues were filed; nothing reopens. No exploit beyond using the test rows together, which a model
scoring one sample at a time does not do:

| Exploit | Log loss, 3 splits (LR reference 0.444 / 0.784 / 0.647) | Maps to |
|---|---|---|
| Average each test row with its 5 nearest test rows | 0.421 / 0.782 / 0.630 | test-batch use, as issue 7 (b, protocol line dropped) |
| Re-estimate the class prior from the test rows (EM, damped) | 0.404 / 0.820 / 0.614 | issue 7; no setting helps all three splits |

- The 128 rows of single-source diagnoses that are never tested are issue 12 (b). The 19 samples left out are issue 9 (a).
- `material` changes the LR by 0.000 to 0.002. Copies across the split: no pair above r 0.98. Row order and number formats carry nothing.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Verdict**

Ship after changes. Nothing found breaks validity outright, but one fact undercuts several decisions at once: the
shipped source sets starve 342 tested rows (1 to 4 training samples of their diagnosis), and those rows carry 46% of
the loss. Measured again with the starved rows taken out (the split auditor's option c), three gains the record
used as reasons disappear: the clinical blanks (issue 11), the material (issue 6, a gain that appeared only on the
new split) and half of the "source effect" (issue 12). The decisions themselves mostly survive; their stated reasons
do not. One rule nobody applied: SEL-7 on the 87 recurrences the case list names, which treehouse dropped.

**Part 1: overlooked problems, most fundamental first**

**O1. The shipped split's starved rows drive the evidence of three decisions (P4; SPLIT; EV-1)**

* **Problem.** The split auditor showed that 342 tested rows (1-4 training samples of their diagnosis) carry 46% of
  the shipped log loss. Nobody checked what this does to the *other* measurements taken on the same split. I did:

  | Measurement (LR, 10k random probes + material) | Shipped sets, all rows | Shipped, rows with 1-4 train (342) | Shipped, rows with 5+ train (2,312) | k=5 sets (2,389) |
  |---|---|---|---|---|
  | Blank flags of age/sex/location vs base | −0.0029 (SE 0.0005) | −0.0167 (SE 0.0035) | −0.0008 (SE 0.0003) | +0.0002 (SE 0.0005) |
  | Columns as shipped vs values with blanks imputed (the record's "blank effect", −0.0069) | −0.0053 (SE 0.0005) | | | +0.0002 (SE 0.0003) |
  | Values (blanks imputed) vs base | +0.0044 (SE 0.0008) | +0.0377 | −0.0005 (SE 0.0006) | −0.0008 (SE 0.0007) |
  | `material` vs betas only | −0.0053 (SE 0.0005) | −0.0341 (82% of the gain) | −0.0011 (SE 0.0003) | not run |
  | `material` vs betas only, random 3-fold | +0.0000 (SE 0.0002) | | | |

  Sources: `da_clinical.out`, `da_material.out`. The material gain falls on diagnoses a held-out source sent almost
  alone (adamantinomatous craniopharyngioma −0.082 per row, DLBCL −0.108, retinoblastoma −0.064, gonadotroph adenoma
  −0.074; Erlangen alone −4.9 of −14.2 summed): with one training sample, the material shifts the prior a little.
* **Effect.** (1) Issue 11's reason ("the blanks' gain carries across held-out sources, so it is a class-dependent
  recording, not a source's habit") is an artefact of the starved rows: on the k=5 sets the blanks give nothing. The
  outcome (drop the columns) still holds, because the values add nothing either (−0.0008, SE 0.0007). (2) Issue 6:
  on the current target and split the material now pays (−0.0053, SE 0.0005), where the record says it adds
  nothing; the gain is again starved rows, −0.0011 elsewhere. (3) Issue 12: about 57% of the "0.81 against 0.37"
  gap quoted in the splits comment is starvation (split auditor; my reproduction 0.842/0.579/0.396). (4) Benchmark
  value: the starved rows compress model differences. RF minus LR is 0.50 (random), 0.52 (shipped), 0.47 (k=5), but
  as a ratio RF/LR is 2.27 / 1.62 / 1.81; on the starved rows alone it is 1.16 (LR 3.04, RF 3.52) against 2.02 on the
  rest. Nearly half the shipped score is near-random one-shot guessing, which dilutes the ranking the benchmark exists for.
* **Options.** a) keep the split and rewrite the three reasons (splits comment, clinical note, material note) with the
  decomposition; b) the split auditor's option c (new set search with ≥5 training samples per tested diagnosis,
  2,389 tested, the most any assignment can test at k=5), the three notes rewritten from the k=5 numbers; c) keep
  `CENTRE_SETS`, test only rows with ≥5 training samples (2,312, unbalanced sets).
* **Recommendation: b**, with the notes rewritten: issue 11 stays e ("values and blanks add nothing on held-out
  sources", +0.0002 / −0.0008); material stays (−0.0011, SE 0.0003 on the k=5-like rows, a legitimate lab input).
* **Reflection:** evidence misread. Every measurement on the shipped split was read as "source shift" without
  splitting the loss by the training count of the row's diagnosis; the sets were searched only for "≥1 training
  sample". The rule that misled is the `L-PLACE.sets` check: "every tested diagnosis keeps training samples from
  other sources". It should say "keeps enough training samples to be learned (5 or more, as TP-5)".

**O2. SEL-7: 87 recurrences the source names are kept; treehouse dropped its later samples (P2/P3, Must)**

* **Problem.** The case list's `Disease Stage` names 87 kept rows as `recurrence` (and 20 `metastasis`, 12 of them
  melanoma); no issue, panel report or CC line mentions the column. SEL-7 (amended 2026-11-29): "When the features
  are dated per row and the source shows that, for a group of rows it names, the label may already be known
  (patients who come back with a recurrence), that group is dropped". Treehouse (Andrej, 2026-12-04, issue 9 d)
  dropped 228 later samples on this rule, including solid-tumour recurrences whose relation was unchanged; sarcoma
  keeps its 78 recurrences (only the `manifestation` column left). Here the array date is per row in the case list.
* **Test.** Recurrence rows against the same diagnosis's other rows, LR: random OOF +0.062 (SE 0.104), shipped
  +0.252 (SE 0.134). No shifted relation (as treehouse's solid tumours). 21 of the 87 are higher-grade forms that
  often arise at progression (GBM IDH-mutant 7, anaplastic astrocytoma 5, anaplastic pilocytic 6 of its 18,
  anaplastic ependymoma 3), so for part of them the diagnosis was set on the recurrence specimen, not known before.
  Dropping all 87 pushes two diagnoses below 8 (diffuse leptomeningeal glioneuronal tumour 8→6, desmoplastic infantile
  astrocytoma/ganglioglioma 8→7). Heidelberg sent 39.
* **Options.** a) drop the 87 (and the two diagnoses that fall under 8), as treehouse; decide with sarcoma's 78;
  b) keep, with a written exception: the WHO 2016 diagnosis is made per operated specimen (grade can change at
  recurrence), which sets it apart from treehouse's first-diagnosis labels; c) drop only recurrences whose diagnosis
  is not a higher-grade form (66), keeping progression cases.
* **Recommendation:** b is defensible only if written; otherwise a. I lean **a** for consistency: the rule is a Must,
  the source names the group, and treehouse dropped samples with an unchanged relation too. Decide with sarcoma.
* **Reflection:** a question nobody asked. The recheck of 2026-12-01 read Supplementary Table 2 for age, sex,
  location, centre and dates, but not `Disease Stage`; SEL-7's amendment came two days before and was applied to
  treehouse, not to the two methylation siblings.

**O3. The splits comment's chip sentence is false (P5, text)**

Confirmed (`da_meta.out`): 240 of 541 multi-sample chips span sources; 27%, 39% and 34% of the held-out rows have
their chip in training. "The array chip sits inside the source for most chips, so the split holds out chip-mates too"
overstates it. The column auditor's route test (no pull) makes it no leak. Fix the sentence (column auditor's text).
Reflection: evidence missing (the sentence was written without counting).

**O4. The grade question (domain practitioner b1): the array carries grade, so b1 is a weighing call, not a fix**

Binary LR within each grade pair, 5-fold (`da_models.out`): diffuse vs anaplastic astrocytoma IDH-mut AUC 0.751,
anaplastic astro vs GBM IDH-mut 0.794, oligodendroglioma II vs III 0.831, ependymoma II vs III 0.783, meningioma vs
atypical 0.927, PXA vs anaplastic 0.881, pilocytic vs anaplastic pilocytic 0.986, CPP vs atypical CPP 0.719
(permuted 0.41-0.54, max 0.65). The profile predicts grade well above chance (partly via subtype, e.g. PF-A vs PF-B
ependymoma; centre confounding not excluded). Collapsing the five b1 pairs after the fact lowers LR log loss
0.842→0.691 (shipped), 0.396→0.297 (random); the grade-pair rows carry 27% of the shipped loss.
Options: a) keep 74 and add to `fit_reason` that grade is a slide fact the profile predicts only in part
(recommended); b1) merge the five pairs (69 diagnoses). The practitioner's premise "the grade comes from the slide,
never from the array" does not hold on the data, so the label is not noise and b1 is not required; WHO 2021's
molecular grade markers (CDKN2A, TERT) point the same way. Reflection: none needed (new question, answered).

**O5. Molecular diagnoses one-to-one with a methylation class (precedent checker, finding 1)**

Confirmed the count logic; the separating fact (the class descriptions say the alteration is present in every case
of these classes, sarcoma's say "frequently") is real but unwritten. Could the marker have been called from the same
array (e.g. 1p/19q from the CNV profile)? Untestable here: the case list has no assay column. Recommendation as the
precedent checker: a) write the fact into Label origin. Question for the mediator: whether 1p/19q status was read from
the 450k copy-number profile (affects 81 oligodendroglioma rows); I found no source sentence either way.

**Looked at and found sound**
* The 19 "missing" samples (blind reviewer): the 10 diagnoses below 8 cases, documented in the README (row, changes,
  Target bullet); task.md alone lacked it. Sound.
* Material mismatches: 3 GEO frozen / list FFPE, 1 the reverse (2,797 agree): sound, as the column auditor says.
* Normal tissues as 7 region classes: 2-5% of the loss, collapsing them moves LR 0.842→0.824; under k=5 only 3 normal
  rows are tested. Held-out normals get P(any normal) 0.25 against 0.84 under random folds, a source effect on few
  rows. Sound as is; sarcoma keeps its controls likewise.
* Tumours in the reactive/inflammatory control classes (43 rows: 27 GBM, 8 GG, 6 PA, 2 PXA): the model predicts their
  diagnosis (random OOF top calls GBM 25, GG 10, PA 8), 2.3% of the loss. Sound.
* Reference-cohort selection on agreement with the profile (were discordant cases left out?): Methods say only
  "re-assessed according to the current WHO classification" and "≥70%" areas; a later Heidelberg paper calls the set
  "unambiguously diagnosed". Covered by `Selection Bias`; not testable further.
* Metastasis rows (20): same relation under random folds (0.25 vs 0.21). Sound.

**Part 2: the decisions**

| # | Decision (who, when) | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| 1 | Target = WHO 2016 diagnosis (Andrej, 12-03, e) | the array is used to refine histology, not reproduce it; grade noise | grade separability, b1 collapse | AUC 0.72-0.99 per pair; grade rows 27% of loss | stands (add the grade fact to fit) | SEL-4, USE-5 |
| 2 | No family column/score (12-09, a) | clinic acts on family | none needed | source never weighs levels | stands | MET-5 |
| 3 | Stratification warning (12-03 → moot 12-07) | — | — | — | stands (moot) | SPLIT |
| 4 | `Selection Bias` (12-03, b) | — | claim auditor: purity median 0.657 | "≥70% tumour content" imprecise | stands, text fix | SEL patterns |
| 5 | Place basis (12-03, b) | superseded by 12 | — | — | superseded | SPLIT-35/36 |
| 6 | Keep `material` (12-03, ok/a) | it now pays on the split | LR ± material, shipped / random | "no gain" (old target) vs −0.0053 (SE 0.0005) shipped, −0.0011 (SE 0.0003) on 5+ rows, 0.0000 random | weakened (reason outdated; keep stands) | LEAK-13/39 |
| 7 | Drop the rebalancing protocol line (12-09, b) | prior shift exists under sets | not re-run | 0.632→1.773 / 2.182 | stands | LEAK-9 |
| 8/11 | Clinical fields added, then dropped (12-09, e) | blanks' gain is starvation | flags/values on shipped and k=5 | −0.0069 blanks vs −0.0053 shipped, +0.0002 on k=5; values +0.0011 vs −0.0008 (SE 0.0007) | outcome stands, reason falls | LEAK-13 |
| 9 | MB G3/G4 merge, low-content GBM merge, <8 left out (12-09, a) | the 24 low-content GBM profiles show inflammation | per-row loss of control-class tumours | 1.18 shipped, 2.3% of loss | stands | SEL-4, TP-5 |
| 10 | `Outdated` note (12-04, b) | — | — | — | stands | SEL-18 |
| 12 | Three fixed source sets (12-07, b) | 342 starved rows, 46% of loss | reproduced; RF beside LR | 0.81 vs 0.37 recorded; 0.842 / 0.579 (k=5) / 0.396 | weakened → option c | SPLIT, TP-5 |
| — | Recurrences kept (no decision) | SEL-7, treehouse drop | relation shift test | +0.06 (SE 0.10) random | open (O2) | SEL-7 |
| — | 1:1 molecular diagnoses kept (no decision) | sarcoma dropped BCOR/CIC | — | — | stands if the fact is written (O5) | SEL-4 |
| — | One repeat × 3 sets | SPLIT-33 | — | — | stands (fixed sets) | SPLIT-33 |
| — | Log loss fallback | Brier | — | — | stands | MET-5/8 |

**Issue 12 (split), weakened**
* **Case:** the sets were searched for ≥1 training sample per tested diagnosis; 29 (diagnosis, set) pairs have 1-4,
  and those 342 rows score like guesses (LR 3.04) while scoring 0.50 under random folds. A deployed model trains on
  the whole cohort, so these rows measure training starvation, not a new centre.
* **Evidence:** O1 table; RF/LR ratio 1.16 on starved rows against 2.02 on the rest.
* **Options:** shipped (2,654 tested, 0.842); c (k=5 search, 2,389, 0.579, bound-reaching); b (shipped sets with a
  ≥5 filter, 2,312); e (k=8, 54-56 diagnoses tested).
* **Recommendation:** c. **Reflection:** evidence missing: the loss was never split by training count; the leaf's
  check ("keeps training samples") let one sample count.

**Issue 6 (material), weakened**
* **Case:** the "no gain" numbers are from the methylation classes under random folds; on the diagnosis under the
  shipped split material lowers log loss by 0.0053 (SE 0.0005), about the gain for which issue 11 dropped three
  columns.
* **Evidence:** 82% of it on the 342 starved rows; −0.0011 (SE 0.0003) on the rest; 0.0000 under random folds.
* **Options:** a) keep, update the Material note with today's numbers (recommended: a lab fact, the authors' classifier
  reads it, the residual gain is tiny); b) drop for parity with issue 11 (removes −0.0011; the betas carry the material
  at AUC 0.98 anyway).
* **Reflection:** a rule changed since (target and split changed; the note was not re-measured).

**Issue 11 (clinical fields), reason falls**
* **Case:** the stated reason, blanks that carry the diagnosis across held-out sources, holds only on the starved rows
  (−0.0167) and vanishes on the k=5 sets (+0.0002, SE 0.0005). If option c ships, re-adding age, sex and location costs
  nothing in leakage. They still add nothing to the score (−0.0008, SE 0.0007).
* **Options:** e) keep dropped, rewrite the reason to "add nothing beside the betas" (recommended; fewer columns, no
  class-tied blanks to explain); b) re-add under option c as the actor's inputs (domain practitioner: location is on
  every report), now with no measured blank channel.
* **Reflection:** evidence misread (O1).

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Position**

Ship after changes. The panel attacked nine of the twelve decisions and none of them falls. Four have stated reasons
that need rewriting: issues 6, 11 and 12, and the target's fit text under issue 1. One parameter should change: the
training minimum per tested diagnosis under issue 12. One question no earlier decision covered is open: SEL-7 on the
named recurrences. I concede it reaches at least part of them.

**Opening brief (strongest first)**

**1. The target (issue 1 e) stands: the WHO 2016 diagnosis, kept at 74 classes, grades included**

* **Claim.** The diagnosis is the right target, and the grade pairs are real labels the profile partly reads. They
  are not slide-only noise that has to be merged.
* **Evidence.**
  * The blind reviewer reached the same target without our notes. It calls the histology target "legitimate" and
    the methylation class "partly circular, because those classes were defined by clustering these same profiles".
  * The devil's advocate tested the domain practitioner's premise that "the grade comes from the slide, never from
    the array" (`da_models.out`, binary LR within each grade pair, 5-fold). AUC: diffuse vs anaplastic astrocytoma
    0.751, anaplastic astrocytoma vs GBM IDH-mutant 0.794, oligodendroglioma II vs III 0.831, ependymoma II vs III
    0.783, meningioma vs atypical 0.927, PXA vs anaplastic 0.881, pilocytic vs anaplastic pilocytic 0.986. With the
    labels permuted: 0.41-0.54, at most 0.65.
  * The practitioner's own measure, H(dx | class) = 0.274 nats, uses the clustering class as a proxy for the profile.
    It is therefore an upper bound on the grade noise, not a measure of it.
* **Rules.** SEL-4 (Must): no clustering-drawn label. USE-5: the resolution the actor acts on. SEL-18: `Outdated`
  is already set for the WHO 2016 standard.
* **Why it outranks b1.** Merging five pairs (69 classes) gives a hybrid of WHO 2016 and WHO 2021 that no
  pathologist signs, so it leaves the target's stated standard. The data refute b1's premise. On the remedy ladder,
  "keep with a note" comes before a task change.
* **Mildest remedy.** The practitioner's and the devil's advocate's option a: add to `fit_reason` that the grade
  within a type is a slide fact the profile predicts only in part.
* **The 1:1 molecular diagnoses.** These are H3 K27M, RELA, WNT, SHH and C19MC: 366 rows. Keep them, and write into
  Label origin the fact the precedent checker found (its finding 1, option a). The source's class descriptions give
  the alteration "in every case" (for example "all cases of reference cohort" for ETMR). Sarcoma's notes say BCOR and
  CIC are present only "frequently". That fact separates the two decisions, so this is not a departure from the
  sarcoma precedent.

**2. Holding out source sets (issue 12 b) stands; concede the training minimum and fix it inside the decision**

* **Claim.** The source shift is real once the training starvation is taken out, so the grouped split stays. The
  defect is the "≥1 training sample" criterion of the set search, not the choice to hold out sources.
* **Evidence that the decision holds.**
  * With the starved rows removed, held-out sources still score worse than random folds on the same rows:
    * k=5 sets: 0.579 against 0.389 (82% against 88% accuracy);
    * shipped sets, rows with ≥5 training samples: 0.518 against 0.364.
  * The record's matched-removal control, as written in issue 12: removing a centre's own training samples costs
    0.75 against 0.37 when as many samples per diagnosis leave from other centres, higher in 41 of 43 centre-fold
    pairs.
  * The centre can be read from the profile: within-diagnosis ROC AUC 0.90 against 0.48 permuted.
  * The blind reviewer independently chose a split by centre: "a new hospital is the honest deployment test".
  * All three siblings hold out places: sarcoma issue 2 d, treehouse issue 1 D, tcga issue 3 B.
* **Concession.** The search counted one training sample as enough. As a result, 342 tested rows have 1-4 training
  samples of their diagnosis and carry 46% of the loss: LR 3.04 on them, against 0.50 on the same rows under random
  folds. About 57% of the "0.81 vs 0.37" gap quoted in the splits comment is starvation. A deployed model trains on
  the whole cohort, so these rows measure nothing in the use case (P4, honest evaluation; TP-5 / TP-8).
* **Mildest remedy.** The split auditor's option c: a new search with "≥5 training samples per tested diagnosis" as
  its first criterion, asserted in `_make_splits`.
  * It tests 2,389 rows, the bound for k=5, in three balanced sets of 796-797.
  * All 64 testable diagnoses stay tested.
  * It extends the reasoning the curator already accepted for the 10 single-source diagnoses
    (`splits_rows_never_tested`), and it keeps the leaf `L-PLACE.sets`.
  * Option b (keep `CENTRE_SETS` and filter the rows) also works, with unbalanced sets of 744-801.
* **Text fix.** Restate the splits-comment numbers as the starvation and shift parts of the gap.
* **Rule text, outside this dataset.** The leaf wording "train in every split" becomes "train in every split that
  trains their place" (precedent checker finding 2 a; split auditor b). The definition is right and the text is
  loose.

**3. Dropping age, sex and location (issue 11 e) stands; concede that its stated reason falls**

* **Concession.** On the k=5 sets the blanks give +0.0002 (SE 0.0005), so "the blanks' gain carries across held-out
  sources" was an artefact of the starved rows (devil's advocate O1).
* **Why the outcome still holds.**
  * The values add nothing on every split measured: +0.0011 (SE 0.0011) as recorded; −0.0005 (SE 0.0006) on rows
    with 5+ training samples; −0.0008 (SE 0.0007) on the k=5 sets.
  * The blanks (298 age, 56 sex, 429 location) follow the source. That is the case treehouse issue 2 B dropped
    (age and sex, whose missingness follows the study).
  * Re-adding the columns buys no score and brings back a source-tied recording channel. That channel is neutral
    only under one particular set assignment.
* **Rule.** LEAK-13, class-dependent recording.
* **Remedy.** Keep e and rewrite the clinical note: "values add nothing beside the betas on held-out sources; blanks
  follow the sending source".
* **Weighing call I accept.** The practitioner holds location at sign-out. If the curator weighs that above column
  economy, re-adding the columns under c is defensible, and I would not fight it.

**4. `material` stays a feature (issue 6 a) with the `Class-dependent Recording` marker; the decision stands, the note is re-measured**

* **Evidence.**
  * No value nearly equals a class: the largest class share is 11% within FFPE and 20% within frozen (column
    auditor).
  * The material is a fact the lab holds, and the authors' classifier reads it.
  * No single probe reads material above AUC 0.707.
  * Its gain on rows that are not starved is −0.0011 (SE 0.0003), and 0.0000 under random folds. 82% of the
    shipped −0.0053 sits on the 342 starved rows, which point 2 removes.
* **Rules and precedents.** LEAK-39 as amended names tissue material: a route test, and with no measured shortcut
  the column is kept with the marker. Same as sarcoma's array type (issue 3 a) and tcga's kept routes (issues
  9 a / 10 a).
* **Why the parity objection with issue 11 does not hold.** The clinical columns were dropped for adding nothing
  and carrying source-tied blanks. `material` has no blanks.
* **Remedy.** Replace the note's old-target numbers (4.04 vs 4.19, 0.728 vs 0.731) with today's diagnosis-target
  numbers. State the 4 GEO / case-list mismatches (column auditor option a: keep GEO).

**5. SEL-7 on the 87 named recurrences: no earlier decision exists; I concede the rule reaches them, and argue for the narrowest application**

* **Concession.**
  * SEL-7 is a Must, and the case list names the group (`Disease Stage` = recurrence).
  * Treehouse issue 9 d dropped named later samples, including solid-tumour recurrences whose relation was
    unchanged (0.051 against 0.061). So "no shifted relation" does not by itself exempt these rows.
* **What sets this case partly apart.**
  * Here the label is the WHO 2016 diagnosis given to the profiled specimen on re-review. The arrays date from
    2011-2015, before WHO 2016. Treehouse's later samples carry the patient's first diagnosis.
  * 21 of the 87 are higher-grade forms that typically arise at progression: GBM IDH-mutant 7, anaplastic
    astrocytoma IDH-mutant 5, anaplastic pilocytic 6, anaplastic ependymoma 3. For these the label was set on this
    specimen and was not known before.
  * The relation test shows no shift: +0.062 (SE 0.104) under random folds.
* **Options, mildest first.**
  * b) Keep all 87, with the specimen-level re-review written as an exception (principles, Exceptions). This needs
    the curator's acceptance.
  * c) Drop the 66 whose diagnosis is not a progression form. Keep the 21, for which the label was not known before
    the features.
  * a) Drop all 87, as treehouse did.
* **Costs.** Under a and c, two diagnoses fall below the source's floor of 8 (6 and 7). They either leave (14 rows)
  or keep their recurrences.
* **Caveat.** The stage is named for only 885 rows (32%) and mostly by Heidelberg, Tübingen and Frankfurt. Under any
  option, unnamed recurrences remain among the 1,897 "not available" rows, as in treehouse.
* **Sibling.** Decide together with sarcoma's 78 `Manifestation = Recurrence` rows (cross-dataset note).

**6. The decisions nobody attacked stand: issues 2, 4, 7, 9, 10, plus the metric**

* **Issue 2 (no family column or score).** The source never weighs the levels: 4.28% error on classes against 1.14%
  on families. Consistent with treehouse issue 3 A (MET-5).
* **Issue 4 (`Selection Bias`).** Consistent with sarcoma 7 b, treehouse 6 b and tcga 5 b. Text fix: the source
  selected tissue areas of "≥70% tumour cell content by histology"; the case list's estimated purity has a median of
  0.657 (claim auditor finding 3).
* **Issue 7 (protocol line dropped).** LEAK-9 as amended makes such a line redundant. On held-out sets, rebalancing
  does not pay: 0.632 → 1.773 / 2.182.
* **Issue 9 (merges and the floor of 8).** It is the source's own minimum (TP-5). The low-content GBM rows cost 2.3%
  of the loss, which the devil's advocate found sound.
* **Issue 10 (`Outdated`).** SEL-18, with the protein_model_quality precedent.
* **Metric.** Log loss as the fallback (MET-5, MET-8). The domain practitioner and the claim auditor agree.

**7. Columns and rows are clean; what remains is text**

* **No leak found.**
  * No non-probe column nearly equals a class.
  * The probe filter matches the authors' lists exactly: 0 X/Y, 0 SNP-list, 0 ambiguous probes.
  * The detection p-values are all 0.
  * The processing date and the chip pass the LEAK-39 route test: no pull toward co-dated classes, mean 0.0101
    against 0.0093, higher in only 41% of pairs.
* **The blind reviewer's other concerns are answered.** The 19 missing rows are the documented issue 9 floor. Its
  width concern was settled earlier on CLEAN-22 / EV-4.
* **Text fixes, none of which changes a decision.**
  * The chip sentence: 27-41% of tested samples have chip-mates in training (column auditor's rewrite).
  * The dead "README's probe" pointer (claim auditor finding 2).
  * The ≥70% wording (point 6).

**Rebuttal to the critic**

We already agree on the verdict (ship after changes) and on points 2, 4, 5, 6 and 7. Only two points remain in
dispute: the recurrences (point 1) and the claim that issues 6 and 11 contradict each other (point 3).

**Point 1 (SEL-7, recurrences): I move from b to c; I dispute a for the 21 progression rows**

* **What I concede.**
  * SEL-7 is a Must. I named no higher-ranked rule that would justify an exception, and treehouse issue 9 d dropped
    recurrences whose relation did not shift.
  * My point, that the label is the diagnosis of this specimen re-reviewed under WHO 2016, does not hold for the 66
    non-progression recurrences. The tumour type was on file from the first operation, so their label "may already be
    known" in the rule's words.
  * I withdraw b. The 66 should be dropped.
* **What I dispute.** Option a also drops the 21 progression forms: GBM IDH-mutant 7, anaplastic astrocytoma
  IDH-mutant 5, anaplastic pilocytic 6, anaplastic ependymoma 3.
  * SEL-7 drops a group "whose label may already be known". For these rows the label is the new grade, which was set
    on this specimen, so it was not known before the array.
  * The critic grants this fact ("the grade was not known before").
  * Keeping them therefore needs no exception. It is the rule's own reach, not a departure from it.
  * Treehouse sets no precedent here. Its later samples carry the first diagnosis (TARGET or TCGA barcodes, St. Jude
    `_R` and `_A`), so it had no class whose label is set at progression.
* **Cost of c.**
  * Same as a for the floor. The recurrences of the two small diagnoses are not progression forms, so diffuse
    leptomeningeal glioneuronal tumour falls to 6 and desmoplastic infantile astrocytoma/ganglioglioma to 7. Both then
    leave under the issue 9 floor of 8, as the critic proposes for a: 14 more rows.
  * Shipped: 2,782 − 66 − 14 = 2,702 rows, 72 diagnoses.
* **Metastases (20 rows).** I agree they are a separate reading. There is no shift (0.25 against 0.21 under random
  folds), and a brain metastasis whose primary is unknown is a real use. They should stay unless the curator reads
  SEL-7 to cover them.
* **Sibling.** Decide together with sarcoma's 78 recurrences, applying the same test (is the label set on the later
  specimen?).

**Point 3 (issues 6 and 11 contradict each other): I dispute the contradiction and concede the text**

* **The decisions rest on different grounds, not on the size of a gain.**
  * Issue 11 dropped the columns because their gain came only through their blanks (298 age, 56 sex, 429 location).
    Those blanks follow the sending source, a recording artefact (LEAK-13). The values themselves add nothing.
  * `material` has no blanks. It is a property of the sample that the lab holds and the authors' classifier reads.
    LEAK-39, as amended, names tissue material and keeps it when the route test finds no shortcut.
  * Equal gains (−0.0053 for each on the shipped split) do not make the cases alike. Under both rules the question is
    how the gain arises, not how large it is.
  * Precedents: sarcoma kept its array type (issue 3 a) and dropped `manifestation` because it was blank for every
    control (issue 8 b), on the same distinction.
* **What I concede.** The texts as written read as a contradiction. The Material note cites numbers measured on the
  old target and split, and the clinical note cites a blank effect that came from the starved rows. Both notes need
  rewriting with today's numbers, which is the text fix the critic asks for.
* **Option c.** Under c both gains are close to nil: material −0.0011 (SE 0.0003), blanks +0.0002 (SE 0.0005). The
  apparent tension then disappears.

**Points 2, 4, 5, 6 and 7: conceded or agreed**

* **Point 2 (split).** Agreed: option c with `MIN_TRAIN_PER_DX = 5`.
  * I also concede the record's matched-removal control (0.75 against 0.37). The same removal is impossible for the
    starved diagnoses, so it cannot answer the starvation objection.
  * Grouping by source still stands on the k=5 numbers (0.579 against 0.389).
* **Point 4 (1:1 molecular diagnoses).** Agreed: write the class-notes fact into Label origin and state that the assay
  is unknown.
  * One correction: 1p/19q concerns the oligodendrogliomas, which are not among the five 1:1 diagnoses. That question
    belongs with the grade pairs.
* **Point 5 (grade).** Agreed: option a, a line in `fit_reason`.
  * I accept the critic's caveat. The within-pair AUCs come from random folds, so the centre can still confound them.
    That does not weaken option a.
* **Point 6 (text fixes).** Conceded, all five items.
* **Point 7 (leaf text).** Agreed: amend the leaf wording in a cross item; nothing changes in this dataset.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Opening brief**

Verdict: **ship after changes.** Nothing here calls for exclusion. One Must (SEL-7) was never applied. The split
(issue 12) measures training starvation as well as source shift, and the reasons for issues 6 and 11 rest on that
starvation. Several sentences in the definition are false or unsupported.

**1. SEL-7 was never applied: 87 rows the source names as recurrences stay (P2/P3 validity; SEL-7, Must)**

* **Problem.** The case list's `Disease Stage` names 87 kept rows `recurrence` and 20 `metastasis` (12 of the 20 are
  melanoma). No issue, CC line or panel report before this round mentions the column (`da_meta.out`). SEL-7, as
  amended on 2026-11-29: when the features are dated per row and the source names a group whose label may already be
  known ("patients who come back with a recurrence"), that group is dropped. Both conditions hold here. The array date
  is per row, and the source names the group.
* **Precedent.** On 2026-12-04 the same curator dropped treehouse's 228 later samples under this rule (issue 9 d). That
  included glioma recurrences whose relation was unchanged: log loss 0.091 for the later samples against 0.131 at
  diagnosis. So "no shift" is not a reason the rule accepts for keeping such rows. The devil's advocate found no shift
  here either (+0.062, SE 0.104, random folds), and by that precedent it does not save the rows. Sarcoma keeps its 78
  `Recurrence` rows, also without citing SEL-7 (cross_dataset_notes).
* **Effect.** For a recurrence, the earlier diagnosis of the same tumour is on file when the new specimen is profiled.
  The task then rewards confirming a known label, which nobody needs predicted.
* **The other side.** 21 of the 87 are higher-grade forms that often arise at progression (GBM IDH-mutant 7, anaplastic
  astrocytoma 5, anaplastic pilocytic 6, anaplastic ependymoma 3). For these the WHO 2016 diagnosis was set on the
  recurrence specimen, and the grade was not known before. `Disease Stage` is `not available` for 1,897 rows (68%;
  Heidelberg records it for 61% of its rows, most centres for under 10%). So the drop reaches only the recurrences
  the source names, and 39 of the 87 come from Heidelberg. Treehouse accepted the same partial reach ("the rule does
  not reach" groups whose timing is unstated).
* **Remedy, decided together with sarcoma's 78:**
  * (a) drop the 87, and with them the two diagnoses that then fall below the floor of 8 (diffuse leptomeningeal
    glioneuronal tumour 8→6, desmoplastic infantile astrocytoma/ganglioglioma 8→7, `da_meta.out`). This follows
    treehouse.
  * (c) drop the 66 recurrences whose diagnosis is not a progression form. This only stands if the curator holds that
    a new grade is a new label.
  * (b) keep all 87. This needs a written exception, and SEL-7 is a Must: a departure needs a higher-ranked Must, and
    I see none.

  I ask for (a), or for (c) with the exception written. The 20 metastases are a narrower question, as a brain
  metastasis with an unknown primary is a real use. Include them only if the curator reads SEL-7 to cover them.

**2. The split scores one-shot learning on 12% of the tested rows, which carry 46% of the loss (P4; SPLIT-35/36, TP-5/TP-8, EV-1)**

* **Problem.** The sets were searched for at least one training sample per tested diagnosis. In 29 (diagnosis, set)
  pairs that leaves 1 to 4 training samples, and the 342 rows of those pairs carry 1,039 of the 2,234 loss units.
  Examples: choroid plexus carcinoma, 1 training sample for 27 tested rows; adamantinomatous craniopharyngioma, 1 for
  24. Under random folds the same rows score 0.50 (1 sample) and 0.72 (2-3 samples), against 3.49 and 2.54 on the
  shipped sets (split auditor, `model_compare.out`; the claim auditor found the same independently, 43%).
* **Effect.**
  * A deployed model trains on the whole cohort. These rows measure starvation, not a new centre.
  * About 57% of the gap the splits comment quotes ("0.81 against 0.37") is starvation: on the k=5 sets the gap is
    0.579 against 0.389.
  * The ranking is compressed. RF/LR is 1.16 on the starved rows against 2.02 on the rest (devil's advocate).
* **The record's control does not answer this.** "With a source's training samples removed, 0.75 against 0.37 when as
  many samples per diagnosis leave from other sources." The matched removal is impossible for exactly the starved
  diagnoses, where other sources hold only 1-3 samples. The record does not say how they were handled, and the claim
  auditor marks the control untested.
* **Remedy:** the split auditor's option c. Re-run the set search with at least 5 training samples per tested
  diagnosis. This tests 2,389 rows (796/796/797), the most any assignment can test at k=5, keeps all 64 testable
  diagnoses, and asserts `MIN_TRAIN_PER_DX = 5`. It extends the reasoning already accepted for the 128 single-source
  rows. The accepted `splits_rows_never_tested` count becomes 393. The cost: 18 near-single-source diagnoses are
  tested on 1-4 rows. That is the limit of the data.

**3. The stated reasons for issues 11 and 6 come from the starved rows (P4; LEAK-13, LEAK-39; EV-1)**

* **Issue 11** (age, sex and location dropped). The reason given is that "the blanks' gain carries across held-out
  sources". Measured again (devil's advocate, `da_clinical.out`), the blanks gain −0.0167 on the 342 starved rows,
  −0.0008 on the rest and +0.0002 (SE 0.0005) on the k=5 sets. The reason falls. The outcome stands on another fact:
  the values add nothing (−0.0008, SE 0.0007).
* **Issue 6** (material kept). The note says the material "added little", but that was measured on the methylation
  classes under random folds. On the diagnosis and the shipped split the material pays −0.0053 (SE 0.0005), about the
  gain for which issue 11 dropped three columns. 82% of that gain sits on the starved rows; on the rest it is −0.0011
  (SE 0.0003).
* **Effect.** As written, the two decisions contradict each other: one column is kept with a gain that three columns
  were dropped for. Under option c both gains are near nil, and they agree.
* **Remedy:** a text fix, with no data change. Rewrite the Clinical-fields note ("add nothing beside the betas" with
  the k=5 numbers) and the Material note (today's numbers on the diagnosis and the chosen split). This is the
  precedent checker's Note A (b), now already measured.

**4. The written reason for keeping the 1:1 molecular diagnoses would also have kept sarcoma's BCOR/CIC (SEL-4, Must; consistency)**

* **Problem.** Five diagnoses equal one methylation class in both directions (H3 K27M 78/78, ETMR C19MC 43/43, RELA
  70/70, WNT 39/39, SHH class-to-diagnosis 1.00): 366 rows, 13% (precedent checker). Label origin says "either way the
  label is a fact about the tumour". On the same day, the same curator dropped sarcoma's BCOR/CIC diagnoses because
  "their diagnosis may follow the class". The written reason covers both cases.
* **The fact that separates them is real but unwritten.** This source's class notes give the alteration for every case
  (`ETMR` "all cases of reference cohort", `DMG, K27` "harbor mutations of codon 27"). Sarcoma's say "frequently".
* **Open question.** Was the marker called from the same array? A RELA fusion via chr11 copy-number shattering, or
  1p/19q from the 450k copy-number profile (81 oligodendroglioma rows), would make the label follow the profile. No
  source sentence says either way (devil's advocate O5), and the case list has no assay column.
* **Remedy:** write the class-notes fact into Label origin as the difference from sarcoma, and state that the assay
  is unknown (precedent checker a). The rule amendment (d) waits for the next methylation set.

**5. A third of the rows differ only by a grade that the slide sets (USE-5, Weigh): at least a note**

* **Problem.** Seven grade ladders (805 rows, 29%) hold 68% of H(diagnosis | methylation class) (domain practitioner).
  They carry 27% of the shipped loss (devil's advocate). Collapsing the five b1 pairs after the fact lowers LR loss
  from 0.842 to 0.691 on the shipped sets.
* **The practitioner's premise does not hold fully.** Within-pair AUC is 0.72-0.99 against 0.41-0.65 permuted, so the
  array carries grade in part. CPP against atypical CPP (0.719) and ependymoma II/III (0.783) are weak. These AUCs come
  from random 5-fold, so centre confounding is not excluded.
* **Effect.** Part of every model's score is slide-only noise. That is no validity failure, but the README does not
  say it.
* **Remedy:** the mildest is option a. Add to `fit_reason` that the grade within a type comes from histology and the
  array predicts it only in part. The b1 merge (69 diagnoses; WHO 2021 cut there too) is a weighing call for the
  curator, not something I press as required.

**6. False or unsupported sentences in the definition (P5 faithful text; writing)**

* **Chip sentence (splits comment):** "the array chip sits inside the source for most chips, so the split holds out
  chip-mates too". This is false. 240 of 541 multi-sample chips span sources, 27-39% of held-out rows have their chip
  in training, and 2-9% have a same-diagnosis chip-mate there (log loss 0.78 against 1.04). The route test shows no
  pull, so this is not a leak. Use the column auditor's replacement sentence.
* **"0.81 / 77% against 0.37 / 88%" read as source shift:** state the starvation share (point 2), or restate it from
  the k=5 numbers if option c ships.
* **"(the README's probe gives the scores on the diagnosis)":** there is no such section (claim auditor). Quote the
  scores or drop the pointer.
* **"70% tumour content or more" (fit note, `fit_reason`):** the source selected *areas* of at least 70% by histology.
  The case list's estimated purity has median 0.657, and 75.8% of rows are below 0.70. Reword in both places.
* **Material note:** "2,797 agree". Add the 4 rows that disagree (column auditor; keep GEO's value).

**7. The leaf text the split cites contradicts what this split does (SPLIT-36; cross item, rule text)**

`L-PLACE.sets` says that single-place rows "train in every split". Here the 128 rows sit out the split that holds out
their source, as sarcoma's 156 do. The split is right, and training them there would leak the held-out source's
fingerprint. Remedy: amend the leaf ("train in every split that trains their place"). This is a cross item with
sarcoma and treehouse, and it changes nothing in this dataset.

**Not raised**

* The normal-tissue classes, the tumours in the control classes, and the reference cohort's selection (already marked
  `Selection Bias`).
* The 19 left-out samples, which are documented.
* Width and the float32 storage, which are no reason (EV-4).
* The processing-date batch, which passes the route test (LEAK-39, column auditor).
* The many-class LightGBM divergence from the cesnet notes: not measured here, so no point.
* The task gamer's findings have not arrived. If they arrive, I will take them up in the rebuttal.

**Rebuttal (to the advocate's opening brief)**

The advocate concedes:
* option c (at least 5 training samples per tested diagnosis);
* the rewritten reasons for issues 6, 11 and 12;
* the SEL-4 class-notes fact;
* the text fixes;
* that SEL-7 reaches the recurrences.

What is left in dispute is SEL-7's remedy.

**1. Target, grade and the 1:1 molecular diagnoses: conceded.** The within-pair AUCs (0.72-0.99) do refute the premise
that the slide alone sets the grade. A `fit_reason` note (option a) is enough, and I do not press b1. One condition on
the 1:1 fact: Label origin should also say that the source does not state how the marker was tested (a RELA fusion via
chr11, 1p/19q via copy number from the same array). Otherwise the sentence claims more than the source does.

**2. Split: conceded, and it was never my point that sources should not be held out.** After the starved rows go,
held-out sources still score 0.579 against 0.389 at random on the same rows, so the shift is real and the grouped split
stays. One reservation stands. The matched-removal control ("0.75 against 0.37, 41 of 43 pairs") cannot be matched for
the starved diagnoses, where other sources hold 1-3 samples. It should therefore not be quoted as clean evidence of
shift. Under option c the splits comment should quote the k=5 numbers (0.579 / 0.389) instead of the control. That is
a text fix.

**3. Issue 11: conceded.** The outcome rests on the values adding nothing (−0.0008, SE 0.0007), and the rewritten
reason says so.

**4. Issue 6: conceded.** Today's gain is −0.0011 (SE 0.0003) on rows that are not starved, and `material` has no
blanks. That separates it from the clinical columns, so I withdraw the parity objection, with the notes rewritten as
both sides now agree.

**5. SEL-7: I dispute option b. I accept c as the narrowest option that complies with the rule, and a stays my
preference.**

* **The advocate's ground applies to every row, not to recurrences.** Re-review under WHO 2016 after the arrays ran
  is true of all 2,782 rows, so it does not mark recurrences out. The question SEL-7 asks is whether the label may
  already be known when the features are recorded. For the 66 recurrences that are not progression forms, the same
  entity was diagnosed at the first operation. A WHO 2016 rename does not make it unknown: a recurrent ependymoma
  was an ependymoma before the array.
* **A Must is only overridden by a higher Must.** A Must "decides on its own" and is "only overridden by a
  higher-ranked Must" (principles, Strengths). The advocate cites the Exceptions section but names no higher rule,
  and I see none. Option b is therefore not open as a written exception the way it would be for a Should.
* **"No shift" was already rejected as a reason.** The relation test (+0.062, SE 0.104) is the ground treehouse
  rejected for its glioma and solid-tumour recurrences (0.091 against 0.131; 0.051 against 0.061).
* **I concede the 21 progression forms.** GBM IDH-mutant, anaplastic astrocytoma, anaplastic pilocytic astrocytoma and
  anaplastic ependymoma had their label set on this specimen, so for them the label was not known before the
  features. That makes c compliant with the rule, not an exception to it. Its cost is the same as a's: the same two
  diagnoses fall below 8.
* **The choice between a and c is a weighing call for the curator.** c keeps 21 rows. a matches treehouse, which did
  not split its recurrences by grade.
* **Decide with sarcoma's 78 recurrences.** Whichever option the curator picks, sarcoma's recurrences should get the
  same reading.

**6. The trailing space: conceded, and already handled.** `da_meta.out` reports `{}` for "diagnoses that fall below 8"
because the case list writes `'recurrence '` with a trailing space. My brief used the corrected line at the end of the
same file (diffuse leptomeningeal glioneuronal tumour 6, desmoplastic infantile astrocytoma/ganglioglioma 7).

* **A count correction to the advocate's brief.** Those two diagnoses then hold 6 + 7 = 13 rows, not 14. Their 3
  recurrences are not progression forms, so the count is the same under a and c.
* **Other figures in the devil's advocate's `da_meta.py` carry the same bug.** The recurrence-by-diagnosis crosstab
  shows metastases only, so do not quote figures from that crosstab.

**7. Undisputed decisions and the clean columns: conceded.** These are issues 2, 4, 7, 9 and 10, the metric, and the
column and route tests. The text fixes are the same list in both briefs.

**What remains for the mediator:**
* SEL-7's remedy: a against c. Option b is out on rule strength.
* Wording: the splits comment should quote the k=5 numbers rather than the matched-removal control.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict**
No claim is refuted on the numbers. One implicit claim is weakened (the source-set split's score is dominated by
diagnoses with 1 to 3 training samples), and two text claims are unsupported or imprecise.

**Ranked findings (refuted / weakened / unsupported first)**

1. **Weakened (implicit claim: the split measures a new centre's sample; SPLIT, use case).** "Every tested diagnosis
   keeps training samples from other sources" holds literally, but in 25 diagnosis x set pairs the training side has
   only 1 to 3 samples (set 0: 8 diagnoses, 118 tested rows; set 1: 11, 119; set 2: 6, 69). 186 tested rows have
   **one** training sample of their diagnosis (e.g. adamantinomatous craniopharyngioma 1 train / 24 test, choroid plexus
   carcinoma 1 / 27, schwannoma 1 / 22, retinoblastoma 1 / 21). Under the shipped splits (LR, 10,000 random probes,
   C=0.01) these 316 rows (12% of tested rows) carry 969 of 2,250 log-loss units (43%); the 186 one-shot rows alone
   carry 28% (mean loss 3.43 vs 0.28 for diagnoses with >30 training samples). A real new centre would be scored by a
   model trained on the whole cohort, not one starved to a single sample, so part of the 0.85 vs 0.42 gap is training
   starvation rather than source shift. The splits comment's control (0.75 vs 0.37 when as many samples per diagnosis
   leave from other sources) speaks to this but was not reproduced here. Mildest remedy: state the 1-3-sample pairs and
   their loss share in the splits comment; stronger: add a minimum of training samples per tested diagnosis (e.g. 5)
   to the set search, leaving the rest untested as the 128 already are.
2. **Unsupported (curation note "Note: on the methylation classes ... (the README's probe gives the scores on the
   diagnosis)").** The README has no probe section (headings: In brief ... Data checks, Build); no diagnosis scores are
   there. Remedy: quote the scores (record claim 47: log loss linear 0.452 / LightGBM 0.644 / RF 0.921 / dummy 3.708,
   or the source-set numbers) or drop the pointer.
3. **Imprecise (fit note / task_summary.fit_reason: "selected samples of 70% tumour content or more").** The paper says
   "Areas with highest tumour cell content (≥70%) were selected for DNA extraction" (a histological estimate of the
   area). The case list's own estimated purity (TCGA/Ceccarelli) has median 0.657, and 75.8% of the 2,801 samples are
   below 0.70 (range 0.35-0.87). Remedy: "DNA from areas of ≥70% tumour cell content by histology" in both places.
4. **Untested on the current target:** the material claims (log loss 4.04 vs 4.19, RF 0.728/0.731, rarer-material
   0.64/0.65) and the chip notes were measured on the methylation classes before the re-target, as the text says. The
   material statement "37 of the 74 diagnoses are FFPE only, 634 samples" holds on the diagnosis; whether material is a
   class cue on the diagnosis target under the source-set split was not re-measured (neither by the record nor here).

**Claim table**

| claim | source | test | result | evidence | rule |
|---|---|---|---|---|---|
| 2,782 rows, 74 diagnoses, 8 to 391, GBM IDH-wt largest | task_summary, notes | recompute from case list + series matrix | holds | 2,782 / 74 / 8 / 391 | — |
| 19 diagnoses <=10 samples, 166 rows | notes 17, task_summary | count | holds | 19 / 166 | TP-5 |
| 7 normal tissues, 72 samples | task_summary | count | holds | 7 / 72 | USE-8 |
| merges MB G3 77 + G4 138, low-content GBM 24, tanycytic 1, fetal pituitary 1 | notes 15 | diff written vs shipped | holds | exact | SEL-4 |
| 10 diagnoses < 8 cases, 19 samples left out | notes 15 | count | holds | list matches (5,3,3,2,6x1) | — |
| review: central 2,492 (HD 2,022, Bonn 223, Ddf 145, Ms 102), local 290, none 19 | notes 15 | value_counts | holds | exact | — |
| material agrees with GEO for 2,797 | curation intro | crosstab | holds | 1,877 + 920 | — |
| 37 diagnoses FFPE only (634), 0 frozen only | material note | crosstab | holds | 37 / 634 | LEAK |
| 30 of 74 diagnoses span 2+ classes; GBM IDH-wt 15 | label origin | groupby | holds | 30 / 15 | SEL-4 |
| H3 K27M 78, RELA 70, WNT 39, C19MC 43 one class each | label origin | groupby | holds | each one class | SEL-4 |
| GG / PA / PXA in reactive-tissue class | label origin | crosstab | holds | 8 / 6 / 2 (+3 GBM) in CONTR, REACT; 24 GBM in CONTR, INFLAM | — |
| 52 sources, Heidelberg 776, 10 single-source dx (128), 25 dx >=80% one source | centre note | count | holds | exact | — |
| source alone predicts dx at 30% vs 14% shares | splits comment | majority dx per source | holds (approx.) | 32.5% in-sample, 14.1% shares | — |
| sets test 885/884/885, train 1,869/1,798/1,897, dx 55/64/54, Heidelberg 685 tested in set 2, 128 never tested | splits comment | recompute from CENTRE_SETS | holds | exact | SPLIT-14 |
| every tested dx keeps training samples outside the set | splits comment | train count per tested dx | holds literally; weakened in substance | min 1; 25 pairs with 1-3 | finding 1 |
| LR log loss 0.81 / 77% held-out sets vs 0.37 / 88% random | splits comment | LR C=0.01, 10,000 random probes, same 2,654 tested rows | holds | 0.848 / 75.2% vs 0.423 / 87.4% | SPLIT |
| no missing value, no constant probe, no duplicate probe | features note | full matrix, hash per probe | holds | 0 / 0 / 0; range 3e-6..0.9997 | — |
| 428,799 probes, all cg | features note, Methods | assert + paper quote | holds | "In total, 428,799 probes targeting CpG sites were kept" | — |
| no two profiles equal, closest pair 0.951, two normal cerebellum | rows note | 20,000 random probes, centred corr | holds | 0.951, both normal cerebellum, same centre; 2 pairs > 0.95 | LEAK (dup) |
| 35 GSMs shared with sarcoma set (SCHW 10, MELAN 8, SFT 7, CHORDM 7, EWS 3) | note | membership in kept rows | holds | exact | PROV-7 |
| processing dates 2011-06-10 to 2015-12-18, 170 dates | collection_period | parse case list | holds | exact | — |
| blanks age 298, sex 56, location 429 ("not available") | clinical note | value_counts on kept rows | holds | exact | — |
| prospective: 127/1,104 no class, 838 concordant, 139 discordant, 129 revised | fit note, Assessment 12-03 | paper | holds | quotes found in PMC text | — |
| five external centres, 6% to 25% | time_basis | paper | holds | "varied between 6% and 25%" | — |
| families: error 4.28% classes vs 1.14% families, "without clinical impact" | notes 14 | paper | holds | quotes found | — |
| 82 classes, 29 category 1, 29 category 2 | label origin | paper | holds | quotes found | SEL-4 |
| minimum of eight cases per group | MIN_CASES | paper | holds | "(minimum of eight cases per group)" | TP-5 |
| ">=70% tumour content" cohort | fit note | paper + case-list purity | imprecise | area selection by histology; estimated purity median 0.657 | finding 3 |
| "README's probe gives the scores on the diagnosis" | note | read README | unsupported | no probe section | finding 2 |
| material/chip numbers | notes | — | untested (measured on old target) | — | finding 4 |
| within-dx source AUC 0.90 vs 0.48; removal control 0.75 vs 0.37; blanks -0.0069 | splits comment, clinical note | — | untested (time) | — | — |
| metric: fallback log_loss; source names misclassification, multiclass AUC, Brier, none as criterion; code reports AUC, misclassification, Brier, log loss side by side | dataset.py metric | paper Methods + CVresults.Rmd | holds | Methods quote verbatim; Rmd table columns "auc","misclassification","brier score","logloss", no primary named | MET-1, MET-5 |
| metric computable on every fold | MET-2 | every tested class has training rows | holds | 0 untrained tested classes per set; no scoring columns needed | MET-2 |
| metric meaning: the source's metrics scored the methylation class, not the diagnosis | metric reason | — | holds (as stated) | — | MET-3 |
| `centre` not a feature | grouping | README feature count | holds | 428,800 features = 428,799 betas + material; centre is group_on | — |
| features known at prediction point (betas, material) | prediction point | reasoning | holds | material is a lab fact; WHO grade, purity, age/sex/location not shipped | LEAK |

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Files of the release**

GEO GSE90496 has the beta file, `GSE90496_RAW.tar` (IDATs), the class description xlsx and the series matrix. The
paper adds Supplementary Table 2. Every file is either read or left out with a reason: the IDATs because the beta file
is their per-sample processing, and the validation set GSE109379 because its classes are classifier calls. Finding:
none.

**Column table**

| column (family) | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| 428,799 `cg` probes | beta value at one CpG (minfi `preprocessIllumina`, per sample) | yes, it is the measurement | float64, 0 missing, range [3e-6, 0.9997], none constant or duplicated (claim-auditor `audit_betas.out`). The dtype probe flags 0 of a 10,000-probe sample | fine | CLEAN-1, CLEAN-5 |
| sex-chromosome probes | X/Y CpGs | n/a | **0 shipped.** The manifest v1.1 has 11,551 cg probes on X/Y; all are on the authors' `xy_11551` list and none is in the beta file | fine | – |
| `ch.` / `rs` probes | non-CpG and SNP-genotyping probes | n/a | **0 shipped.** All 428,799 IDs start with `cg` | fine | – |
| authors' exclusion lists | amb 3,965, EPIC-missing 32,260, SNP 7,998, XY 11,551 | n/a | **0 of each in the beta file** (checked against `sarcoma_methylation_classification/filter/`) | fine | – |
| Chen et al. 2013 cross-reactive (≥47 bp off-target) | probes that also bind elsewhere, including X/Y | yes | **22,270 of 29,233 are shipped.** The authors removed only their 3,965 ambiguous probes. 12 of the 15 autosomal probes that tell sex at AUC > 0.9 are in this list; the best is cg02987832 at 0.984 | fine (patient sex is held by the pathologist; it is a value, not the blank that issue 11 removed) | – |
| SNP-affected cg (manifest `Probe_SNPs`, `Probe_SNPs_10`) | probes with a dbSNP130 variant in the probe body (52,848) or within 10 bp of the CpG (28,719) | yes (germline) | shipped. As the source did, only the authors' 7,998 were removed. None reaches material or Heidelberg AUC > 0.9 | fine | – |
| material-route probes | probes that read FFPE vs frozen | – | **no single probe above AUC 0.707** (cg13600149). Material is readable only jointly (the definition's 0.976 from logistic regression) | fine | LEAK-39 |
| source-route probes | probes that read Heidelberg vs the rest | – | no single probe above AUC 0.677 | fine | – |
| all-missing probes | – | – | none (0 missing values) | fine | CLEAN-5 |
| detection p-value (not shipped) | GEO's per-probe signal p | – | **0 for every probe and sample** (`detp.out`: no value > 0.01 in 428,799 × 2,801; the raw file's first lines are all `0`). Dropping it loses nothing, and no failed-probe masking is needed | fine | – |
| `material` | FFPE or frozen (GEO characteristic) | yes, the lab holds it | categorical, 2 levels (FFPE 1,862, frozen 920). **No value nearly equals a class:** the largest class share within FFPE is 11% and within frozen 20% (both glioblastoma IDH-wt). It is worth 0.171 nats of 3.707. 37 diagnoses (634 samples) are FFPE only and none is frozen only. 4 rows disagree with the case list's `Material type` (3 GEO frozen / list FFPE, 1 the reverse) | fine (already a `Potential leak, kept on purpose` with the `Class-dependent Recording` marker) | LEAK-39 |
| `diagnosis` (target) | case list "Pathological Diagnosis (WHO 2016)", spaces normalised, `MERGED`, ≥ 8 cases | n/a | string, 74 classes, 8 to 391 samples | fine | CLEAN-17 |
| `centre` (group) | case list "Tissue source" | n/a, the group | categorical. `task.json` `group_columns`, and `score.py features()` drops it | fine | LEAK-33 |

Case-list columns the frame correctly does not ship: `Reference Group` (the methylation class, about equal to the
source's own label), `WHO Grade` (part of the diagnosis), `Pan Glioma ... Class` and `Estimated tumour purity`
(TCGA-derived from the same profiles), `Mode of Histological Review`, age, sex and location (dropped by issue 11), and
`Array processing date / batch`.

**Pure-separator scan (all 428,799 probes × 74 classes, one-vs-rest AUC from ranks; `per_class_separators.csv`)**

26 diagnoses have at least one probe with AUC ≥ 0.999:

* DLBCL: 3,204 probes
* plasmacytoma: 823 (single source, never tested)
* cerebellar liponeurocytoma: 425
* adamantinomatous craniopharyngioma: 85
* ETMR C19MC: 76
* retinoblastoma: 25
* esthesioneuroblastoma: 19
* normal corpus callosum: 14 (single source)

These are lineage signals: B-cell and plasma-cell methylation for the two haematological tumours, white matter, and
the C19MC locus. They are not a recording column. No class is separated by a probe that also reads material or
Heidelberg (no such probe exceeds 0.71 / 0.68). The 7 normal tissues come from Heidelberg, Frankfurt, BioChain and
Erlangen. Material for them is all FFPE except cortex and cerebellum (mostly frozen), so it does not single them out
either.

**Hidden batch: array processing date and chip (case list, not shipped)**

The processing date (170 dates) is worth 2.20 nats on the diagnosis, and 18 diagnoses have ≥ 50% of their samples on
one date. 135 of the 170 dates span several sources, so the source hold-out does not hold dates out. Across the shipped
sets, 83-86% of tested samples share a date with training samples. 15-26% have a same-diagnosis training mate on their
date, against 11-15% with the diagnosis permuted (`batch_meta.out`).

* **Within the diagnosis:** tested samples with a same-date, same-diagnosis training mate score a log loss of 0.667
  against 1.091 without one. This covers 33 classes, mean difference −0.42 (95% CI −0.64 to −0.24). The model is
  logistic regression on 10,000 random probes over the shipped sets, overall 0.627 / 1.012 / 0.886
  (`batch_model.out`).
* **Route test (LEAK-39):** for wrong classes, a training sample of class c on the tested sample's date does **not**
  raise p(c). Over 1,846 (true, c) pairs, the mean is 0.0101 against 0.0093, higher in only 41% of pairs, with a mean
  log ratio of −0.44 (CI −0.51 to −0.37) (`batch_route.out`).

So the date carries sub-cohorts (cases of one series profiled together, which are alike), not an artefact that pulls
predictions. Under LEAK-39 that is "no measured shortcut": keep, nothing to drop.

Chips: 240 of the 541 chips with ≥ 2 samples (1,143 samples) hold samples from two or more sources. 27% / 41% / 34%
of tested samples have their chip in training, and 2-9% have a same-diagnosis chip-mate there. Those 170 samples score
0.775 against 1.044 within their diagnosis (19 classes, CI −0.48 to −0.01).

**Problems, ranked**

1. **Text claim wrong (splits comment, last sentence; curation note on chips):** "The array chip sits inside the source
   for most chips, so the split holds out chip-mates too." Evidence:
   * 44% of multi-sample chips span sources.
   * 27-41% of tested samples share a chip with training samples, and 2-9% with a same-diagnosis chip-mate.
   * The route test shows no pull, so this is not a leak. The sentence still overstates what the split removes.

   Mildest remedy: rewrite it as "the source hold-out keeps about two thirds of tested samples off their training
   chips; 2-9% have a same-diagnosis chip-mate in training (log loss 0.78 against 1.04 within the diagnosis); the
   processing date shows no route pull". Curator: a text fix, no data change.
2. **Question for the curator (small): material disagrees in 4 rows** between GEO's characteristic and the case list's
   `Material type`. The frame uses GEO. Options:
   * (a) keep GEO, as published (recommended: GEO is the series' own field, and 4 rows cannot move a 0.17-nat feature);
   * (b) use the case list.

   Either way, state the count in the Material note, which already says 2,797 agree.
3. **Note only, no action: cross-reactive and SNP-affected probes stay** (22,270 Chen probes, 28,719 with a SNP within
   10 bp). The authors' own filter is applied exactly. Sex is readable from about 15 autosomal probes (AUC up to 0.984),
   but sex is patient information the pathologist holds, and its blanks, the reason issue 11 dropped the column, cannot
   come through the probes. Stricter masking (Zhou 2017) would be a departure from the source's preprocessing (CLEAN-1,
   minimal preprocessing). No remedy proposed.

Nothing else found. In particular, the non-probe feature `material` does not equal or nearly equal any class, and
`centre` is not a feature.

**Files**

`reports/column-auditor/`:

* scripts: `meta.py`, `meta2.py`, `families.py`, `probes_audit.py`, `detp.py`, `batch_meta.py`, `batch_model.py`,
  `batch_route.py`
* outputs: matching `.out` files, `per_class_separators.csv`, `probe_stats.parquet`, `probe_families.parquet`,
  `batch_*.parquet`, `chips.out`
* downloads: `dl/`, with the 450k manifest v1.1 from GEO GPL13534 and Chen et al.'s non-specific list from
  github.com/sirselim/illumina450k_filtering

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict**

**Right with notes.** The leaf and the grouping are right, and holding out sources is still worth it once the
starved rows go. As shipped, though, the score mostly measures something else: the 342 tested rows whose diagnosis has
only 1 to 4 training samples in their split carry 1,039 of 2,234 log-loss units (46%). Those rows are one-shot
learning, which no deployed model faces. A minimum per tested diagnosis is feasible. With k=5 a new search of three
sets reaches the most rows any assignment can test (2,389 = 85.9%, 796/796/797), keeps all 64 testable diagnoses
tested, and lowers the shipped log loss from 0.842 to 0.579. The gap to a random split falls from 0.44 to 0.19.

**Tree walk (SPLIT-36)**

Collection type `Experimental Results`, `Samples: No Time Dimension`. EXP.meets: the source runs the classifier as
an online tool for other centres (five external centres, 6-25% reclassified) → "another laboratory, site" → Place
step. PLACE.several: 52 tissue sources, but 10 diagnoses (128 rows) come from one source alone, so holding out every
source leaves those diagnoses out of training → no. PLACE.sets: the remaining sources fill three sets of 884-885
tested rows → yes → **L-PLACE.sets**. That is the leaf the definition names (`split_leaf = "L-PLACE.sets"`,
`UnseenGroup`), and it matches the split it ships.

One wording mismatch, kept minor: the leaf text says the rows of single-place classes "train in every split". In the
definition they train in two splits and sit out the third, because their source is held out there. Keeping them in
training would put that source on both sides, and the source shows in the profile. The sarcoma sibling does the same
as this definition. So the definition is right and the leaf's wording is loose. Options: (a) leave as is; (b) reword
the leaf in `split_tree.md` to "train in every split that does not hold out their place". Recommendation: (b), a
one-line rule-text fix outside this dataset.

**Findings, ranked**

**1. The shipped score is dominated by diagnoses with 1-4 training samples (P4 honest evaluation; TP-8; SPLIT-23)**

What a prediction is in use: a new centre's sample, scored by a model trained on the whole reference cohort. In the
shipped sets, though, a diagnosis that one source sent almost alone is tested on that source's samples while
training holds only the few samples from elsewhere. Examples: choroid plexus carcinoma, 27 tested on 1 training
sample (25 of its 28 come from one source); adamantinomatous craniopharyngioma, 24 on 1; schwannoma, 22 on 1;
retinoblastoma, 21 on 1. In total 29 (diagnosis, set) pairs have 1-4 training samples (`set_search.out` lists all 29).

Per-row log loss under the shipped sets, by how many training samples the row's diagnosis has in its split (LR,
`model_compare.out`):

| training samples of the diagnosis | rows | log loss, shipped sets | log loss, random 3-fold, same rows | loss units (shipped) |
|---|---|---|---|---|
| 1 | 186 | 3.49 | 0.50 | 648 |
| 2-3 | 130 | 2.54 | 0.72 | 330 |
| 4 | 26 | 2.32 | 1.40 | 60 |
| 5-10 | 221 | 1.16 | 0.97 | 257 |
| 11-30 | 642 | 0.84 | 0.49 | 539 |
| >30 | 1,449 | 0.28 | 0.22 | 401 |

Under a random split the same rows score 0.50 and 0.72, so they are not hard tumours. They are hard only because
their training side is starved. This confirms the claim auditor's 316 rows and 43% of the loss (here 978 of 2,234
units, 44%, for 1-3 samples). It also holds for accuracy: 75.8% on all tested rows against 83.8% on the rows with 5
or more training samples. A method that spreads probability onto rare classes, or that learns from one example, wins
the benchmark on 12% of the rows, which is not what the use case asks for.

**Is a minimum feasible? Yes.** `set_search.py`, same search design as the definition's (100,000 random assignments,
the best 30 hill-climbed by moving one source at a time; ranked by tested rows under the rule, then by the spread
between sets; no set under half the mean or under 33):

| variant | sets | tested rows | per set | diagnoses ever tested | rows with 1-4 training | LR log loss | random 3-fold, same rows | gap | accuracy (random) |
|---|---|---|---|---|---|---|---|---|---|
| A. shipped (k=1) | 3 | 2,654 (95.4%) | 885 / 884 / 885 | 64 | 342 | **0.842** | 0.401 | 0.44 | 75.8% (87.6%) |
| B. shipped sets, rows with ≥5 training kept | 3 | 2,312 (83.1%) | 767 / 744 / 801 | 64 | 0 | 0.518 | 0.364 | 0.15 | 83.8% (88.3%) |
| C. searched, k=5 | 3 | 2,389 (85.9%) | 796 / 796 / 797 | 64 | 0 | **0.579** | 0.389 | 0.19 | 82.3% (87.6%) |
| D. searched, k=5 | 5 | 2,389 (85.9%) | 586 / 451 / 450 / 452 / 450 | 64 | 0 | 0.545 | 0.389 | 0.16 | 83.7% (87.6%) |
| E. searched, k=8 (the source's per-class minimum) | 3 | 2,281 (82.0%) | 659 / 964 / 658 | 54 | 0 | 0.529 | 0.342 | 0.19 | 84.3% (88.9%) |
| E'. searched, k=8 | 4 | 2,292 (82.4%) | 574 / 574 / 572 / 572 | 56 | 0 | not fitted | | | |

Upper bound on the rows a rule can test (a source alone held out, every other source training): k=1 2,654, k=2
2,502, k=3 2,459, k=5 2,389, k=8 2,297. With 3, 4 and 5 sets the k=5 search reaches the bound (2,389), so nothing
better exists at k=5.

What the k=5 rule changes:
- 265 more rows sit out (393 untested in all, against 128). They are the dominant source's rows of 18
  near-single-source diagnoses, which go from 8-28 tested rows to 1-4. Choroid plexus carcinoma: 28 → 3 tested.
  Adamantinomatous craniopharyngioma, schwannoma, retinoblastoma, atypical meningioma, solitary fibrous tumour,
  DLBCL, melanoma, normal cortex, normal pineal and normal cerebellum: each → 1. Pituitary adenomas (4 subtypes):
  → 2-4 each. The rows still tested for these diagnoses are the faithful ones, because they come from another
  source while the dominant source trains. The cost is that for these diagnoses the test now holds 1-3 rows, so a
  new centre's sample of them is barely measured. That is the data's limit (for such a diagnosis only 1-3 samples
  exist outside its main source), not the split's.
- The rule extends the logic the curator already accepted for the 10 single-source diagnoses
  (`splits_rows_never_tested`): a diagnosis that other sources hold fewer than 5 times is treated like a
  single-source one. The accepted warning's count changes from 128 to 393.
- In C the sets change: only 24 of 52 sources keep their set (best relabelling). Heidelberg sits in a set of 7
  sources. `CENTRE_SETS` would be replaced, and the asserts and splits-comment numbers would be updated with them.
- Source shift is still measured. On the same rows, held-out sources score 0.58 against 0.39 at random (82% vs 88%
  accuracy), so grouping by source still earns its place. About 57% of the shipped gap (0.44 → 0.19) was training
  starvation, not source shift. The splits comment's "0.81 / 77% held out against 0.37 / 88% random" therefore
  overstates the source effect. The claim auditor reproduced it as 0.848 / 75.2%; I get 0.842 / 75.8%.

Options for the curator:

| option | change | tested rows | log loss (LR) | cost |
|---|---|---|---|---|
| a | keep the split; state the 1-4-sample pairs (342 rows, 46% of the loss) and the starved/shift split of the gap in the splits comment | 2,654 | 0.842 | the score keeps rewarding one-shot learning |
| b | keep `CENTRE_SETS`; in `_make_splits` test only rows whose diagnosis has ≥5 training samples in the split | 2,312 | 0.518 | sets unbalanced (744-801); 77 rows fewer than c |
| **c (recommended)** | re-run the set search with "≥5 training samples per tested diagnosis" as the first criterion; new `CENTRE_SETS`; `MIN_TRAIN_PER_DX = 5` asserted | 2,389 (bound) | 0.579 | sources reshuffled; 265 more rows sit out; 18 diagnoses tested on 1-4 rows |
| d | as c with 5 sets (training sides of 2,006-2,332, closer to the whole-cohort model; still one repeat) | 2,389 | 0.545 | 5 smaller test sets (450-586); off SPLIT-33's 3 folds by a further step |
| e | as c with k=8, tied to `MIN_CASES` (a training side below the source's own class minimum is a class the source would not define) | 2,281-2,292 | 0.529 | 10 more diagnoses never tested (54-56 of 64); with 3 sets the tested rows are unbalanced (658-964), with 4 sets balanced |

Recommendation: **c**. It is the mildest change that removes the starved rows, it reaches the most rows a 5-sample
minimum allows, it keeps three balanced sets and every testable diagnosis, and it follows the same reasoning the
curator applied to the single-source diagnoses. Why 5 and not 8: k=5 mirrors the few-minority threshold of the task
probe (TP-5/TP-8, a class with fewer than 5 rows per test fold), and k=8 costs 10 diagnoses for a further 0.05 of
log loss. If the curator prefers the source's own minimum, e with 4 sets (E') keeps the sets balanced.

**2. Leaf wording on single-place rows (see Tree walk): rule text, not this dataset**

**Checks that found nothing**

- Time: the case list's array dates (2011-06 to 2015-12, not shipped) spread across all three shipped sets (set
  medians 2013-06, 2013-12, 2013-12; every set has arrays from each year 2011-2015). No set is a period, and the
  diagnosis is fixed once made, so `UnseenGroup` with no temporal component holds.
- Group id: `centre` is the case list's `Tissue source`, a real sending centre, trial or registry (SPLIT-24), not a
  cluster. It is never a feature (README: 428,800 features = betas + material). One row per patient (the closest
  profile pair correlates 0.951, two normal cerebellum samples, the claim auditor's job). Chips sit mostly inside a
  source (the definition's note), so they are held out with it.
- Regime: a new centre's sample, scored alone (`prediction_unit="row"`, `context="none"`), matches the use case of
  an online classifier that other centres send profiles to.
- Floors: every set has far more than 33 tested rows in every variant above. One repeat of fixed sets is the
  accepted `splits_dimensions_off_protocol`.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

**Verdict**

Fit **approximate** (agree with the declared fit): the inputs and the held-out centre are what I meet, but the target
is the WHO 2016 integrated diagnosis, and about a third of its rows differ only by a histological grade I take from the
slide, never from the array. Ship; one change worth deciding (finding 1). Metric: **yes**, `log_loss`.

**Findings, ranked by how much they change the task**

1. **The target asks the array for the histological grade (new issue, with options).** WHO 2016 grades diffuse
   gliomas, ependymomas, meningiomas, PXA and plexus tumours by mitoses, necrosis and vascular proliferation on the
   slide. The case list's methylation class (`Reference Group abbreviation`, the array's own call) does not separate
   these grades: oligodendroglioma 30 and anaplastic oligodendroglioma 50 sit in `O_IDH` (1 in `A_IDH_HG`); ependymoma
   and anaplastic ependymoma share `EPN_PF_A` (34/57), `EPN_PF_B` (30/21), `EPN_YAP` (4/7); atypical meningioma 18 and
   meningioma 66 are all `MNG`; PXA 23 and anaplastic PXA 10 all `PXA`; diffuse 41 and anaplastic astrocytoma
   IDH-mutant 33 share `A_IDH`. Measured on the case list (script below, 2,782 kept rows, MERGED and MIN_CASES
   applied): H(diagnosis | methylation class) = 0.274 nats per row against H(diagnosis) = 3.707; the seven grade
   ladders (805 rows, 29%) hold 68% of it (ependymoma II/III alone 21%, astrocytoma IDH-mut 14%). This is an
   in-sample bound with the class as proxy for the profile (the profile may carry some grade, e.g. `A_IDH_HG`), not a
   model score. What I act on from the array is the type; the grade comes from the slide, which the data does not
   hold (USE-5, "at the resolution they act on it"). WHO 2021 (CNS5) made exactly this cut: grade is now an attribute
   within a type ("Astrocytoma, IDH-mutant, CNS WHO grade 2/3/4"), so the change also eases the `Outdated` gap.
   Options:
   * (a) keep the 74 diagnoses and add to `fit_reason` that the grade within a type comes from histology the data
     lacks (labels are true; the grade part is near-irreducible noise every model pays alike).
   * (b1) **recommended**: merge the grade-only pairs within one WHO 2016 entity: anaplastic into diffuse astrocytoma
     IDH-mutant, anaplastic into oligodendroglioma, anaplastic ependymoma into ependymoma (RELA stays apart), atypical
     into meningioma, anaplastic into PXA. 69 diagnoses, smallest still 8, H(dx | class) 0.274 -> 0.173. Keep apart
     choroid plexus carcinoma (its own type, its own class `PLEX_PED_B` mostly) and anaplastic pilocytic astrocytoma
     (14 of 18 in `ANA_PA`, a methylation-defined type in WHO 2021).
   * (b2) as b1 plus glioblastoma IDH-mutant into the astrocytoma (WHO 2021's grade 4 astrocytoma): 68 diagnoses,
     0.156. Departs further from WHO 2016, the target's stated standard.
   Cost of b: a task change (rows unchanged, classes merged), README/notes rewrite. Precedent inside the record: the
   medulloblastoma group 3/4 merge into the WHO entity uses the same reasoning in the other direction (no label the
   actor would not use).
2. **Clinical inputs I always have are missing (no change proposed).** Age and, above all, tumour location are part of
   every methylation report I sign (posterior fossa vs spinal vs supratentorial ependymoma, midline vs cerebellar
   pilocytic). They were dropped because their blanks follow the source and the diagnosis; their values added
   +0.0011 (SE 0.0011) beside the betas (curation notes). The Heidelberg classifier also reads only the betas, so the
   model mirrors the tool, not the full sign-out. Gap named, no action.
3. **Reference cohort, not routine cases (already marked `Selection Bias`, in `fit_reason`).** High-purity (70%+),
   re-reviewed, frozen-rich samples; routine input is FFPE biopsies, often small and low purity, and today on
   EPIC/EPICv2, not 450k. The probe filter already keeps only EPIC probes, so a model transfers in principle. The
   classifier's real output includes "no match" (score < 0.9 for 127 of 1,104 prospective cases), which the task
   cannot show. No change.
4. **Some labels are bins or disagree with the profile (facts, covered by `Outdated`).** "CNS embryonal tumour, NOS"
   (71) is four molecular entities (`CNS_NB_FOXR2` 38, `HGNET_BCOR` 13, `EFT_CIC` 11, `HGNET_MN1` 8), all named
   types in WHO 2021; 19 "Ependymoma" cases sit in subependymoma classes. A model can learn the NOS bin (its members
   are distinct clusters), and the label is what was signed. No change.
5. **Molecular entities' labels may come from the same array (no finding).** WNT/SHH medulloblastoma, RELA, H3 K27M
   and C19MC were in 2011-2015 often called at DKFZ from methylation; but they are biological facts with independent
   tests (beta-catenin/YAP1/GAB1 IHC, fusion PCR, H3 K27M IHC), not clusters. I agree with the notes.

**The five questions**

1. Inputs at the moment: betas and material, yes. Missing but always held: slide (histology, grade), age, location,
   the CNV profile (needs intensities from the IDATs; not shipped). Nothing shipped that I would not have.
2. Target: the WHO 2016 integrated diagnosis is what I sign, but from the array I act on the type; the grade is a
   proxy-free histological fact the array does not carry (finding 1). I want class probabilities with a reject
   option (the source's 0.9 calibrated cut).
3. One row = one sample = one sign-out; test = a centre the tool never saw, as the online classifier meets. Matches.
4. I would use it as the Heidelberg tool is used: second opinion beside the slide. Trust: calibrated scores, the
   held-out-centre evaluation; distrust: grades predicted from methylation, scores on a curated high-purity cohort.
5. Metric: yes. `log_loss` is a strictly proper rule (MET-8), the authors' code reports it beside AUC, Brier and the
   error (MET-5: no single criterion), and the clinical use thresholds calibrated probabilities, so calibration is
   the decision (a confident wrong call is the harm log loss punishes). The 0.9 cut is a reject threshold, not a
   class decision or cost matrix, so MET-6/MET-7 do not apply. Alternative I would accept: multiclass Brier (the
   source's reported proper score, bounded, less driven by single confident misses in 8-sample classes); not a
   reason to change.

**Sources**

* Capper et al., Nature 555:469 (2018), as quoted in the definition; Supplementary Table 2 (case list, read here).
* Louis et al., WHO CNS5 summary, Neuro-Oncology 23:1231 (2021): grading within types, new embryonal types
  (CNS NB-FOXR2, CIC sarcoma, HGNET-BCOR/MN1 reclassified), high-grade astrocytoma with piloid features (domain
  knowledge; not re-fetched).
* Script: `domain_practitioner_label_entropy.py` (reads only the case list).
  Output: H(dx|class) 0.274 overall; ladders 805 rows, 68% of it; b1 69 diagnoses 0.173; b2 68 diagnoses 0.156.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**What the task is**

- **Rows and features:** 2,782 samples. The features are 428,799 Illumina 450k CpG beta values plus `material` (FFPE/Frozen) and `centre` (52 contributing institutions or cohorts).
  - The beta values are float64, with no NaN, a range of 3e-6 to 0.9997, and no constant probes.
- **Target:** `diagnosis`, the WHO-2016 histological diagnosis, with 74 classes of 8 to 391 rows each.
- **Use case:** a neuropathologist sends a new tumour's methylation profile to a reference classifier to support or revise the diagnosis. This is the Heidelberg classifier, now in routine use.
- **Probe count:** it matches the paper exactly (428,799 after removing sex-chromosome, SNP, non-unique and non-EPIC probes). That filter uses only the array annotation, not the labels, so it does not leak.

**Baselines**

Random forest, 500 trees, on the 10,000 probes with the highest standard deviation. That probe selection used all rows but no labels.

| Split | Fold accuracy | Mean accuracy | Balanced accuracy | Test rows whose class is absent from training |
|---|---|---|---|---|
| Grouped by `centre`, 3 folds (my own folds) | 0.588 / 0.817 / 0.754 | 0.720 | 0.52 / 0.67 / 0.65 | 134 / 0 / 28 |
| Same, scoring only classes seen in training | 0.688 / 0.817 / 0.778 | about 0.76 | | |
| Stratified random, 3 folds | 0.867 / 0.866 / 0.885 | 0.873 | 0.77 / 0.80 / 0.80 | 0 |

| What the 10,000 probes can predict | 5-fold accuracy | Majority-class rate |
|---|---|---|
| `centre` | 0.61 | 0.28 |
| `material` | 0.98 | 0.67 |

- **Signal:** strong. About 87% accuracy with random folds, so the task is not trivial and better methods have room to gain.
- **Copies:** none. The highest correlation between two rows on the top probes is 0.986; no pair exceeds 0.99.

**Concerns, most serious first**

1. **Grouping by centre leaves whole classes out of training.**
   - 10 classes (128 rows) come from a single centre. Examples: Haemangioblastoma 25 of 25, Paraganglioma 19 of 19, Chordoma and four normal-brain control regions all from Heidelberg; Pituitary adenoma TSH and sparsely granulated GH from Erlangen.
   - Another 13 classes have 88% to 96% of their rows from one centre.
   - Heidelberg alone holds 776 rows (28%). Whichever fold tests Heidelberg loses those classes from training.
   - In my folds, 134 of 928 test rows (14%) in that fold were unpredictable, and its accuracy fell to 0.59. Any 3-fold split by centre has this problem, so the score partly measures which classes happen to be missing.
   - I would keep the grouped design: a new hospital is the honest deployment test, and centre-linked batch is real (centre predicted at 0.61 vs 0.28 majority). But I would do one of these:
     - drop or merge the classes that come from only one or two centres;
     - assign groups so every class keeps training rows in every fold;
     - always keep Heidelberg in training.

     Otherwise, document that test rows of unseen classes cannot be won.
2. **The target is the histological label, not the source's curated classes.**
   - GEO gives each sample a `methylation class` (91 classes). The table instead uses the histology diagnosis (74 classes).
   - The paper's prospective set revised the histology in 12% of cases.
   - Several classes are grade splits that methylation hardly separates: Ependymoma vs Anaplastic ependymoma, Meningioma vs Atypical meningioma, Pilocytic vs Anaplastic pilocytic astrocytoma, Diffuse vs Anaplastic astrocytoma IDH-mutant.
   - There is also a catch-all: "CNS embryonal tumour, NOS" (71 rows from 20 centres).
   - The histology target is still legitimate. The methylation class would be partly circular, because those classes were defined by clustering these same profiles.
   - I would state in the task description that the label is histology and that label noise sets the ceiling. Merging the grade pairs is an option if a cleaner target is wanted.
3. **19 samples are missing without explanation.** GEO has 2,801 samples (1,878 FFPE, 923 frozen); the table has 2,782 (1,862 FFPE, 920 frozen). The reason should be documented.
4. **`material` is tied to centre and to the controls.**
   - The probes predict material at 0.98. Material is known at prediction time, so it is a fair input.
   - Some centres are 100% frozen: ICGC, Cambridge, SickKids, INFORM and BioChain.
   - The normal-brain controls come from a commercial vendor (BioChain, frozen) and from Heidelberg, so a model can spot controls by batch rather than biology.
   - The GEO beta values are not corrected for FFPE vs frozen, although the paper applied such a correction. Acceptable as raw input, but worth stating.
5. **Practical size.**
   - 428,799 float64 columns, 11.6 GB, for 2,782 rows. The benchmark will mostly measure each method's dimensionality reduction.
   - Storing float32 would halve the size with no loss of precision.
   - A reduced version could be offered as well, for example the top 10,000 to 32,000 probes by standard deviation, which needs no labels.
6. **`centre` is in the table.** It is the group column and must be kept out of the features. Under a random split it would leak how samples were collected (Erlangen almost always means pituitary).

No training-weight column is specified.

**What I could not check**

- The task's actual fold assignment; my folds were made with scikit-learn's grouped 3-fold splitter.
- The paper's supplementary table 2, where `diagnosis` and `centre` come from. I verified neither label against it, and I don't know why the 19 rows were dropped.
- The licence and terms of use of GSE90496.
- Whether histology and methylation class disagree on specific rows; I did not join the table to the GEO sample titles.

Sources: GEO GSE90496 series and sample records (text view); Capper et al., Nature 2018, PMC6093218 (methods).

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

**Verdict**

Ten of the twelve decisions follow their precedents. Two findings: one pair of similar cases decided the other way
(the molecularly defined diagnoses, against sarcoma's BCOR/CIC drop), with a stated reason that would cover both
cases equally. And one cross-dataset text mismatch between the `L-PLACE.sets` leaf and how this dataset and its
sarcoma sibling handle single-source diagnoses. One consistent decision rests on evidence measured under the old
target and split: the material route test.

**Per decision**

| # | Decision (CC date) | Rule | Outcome | Closest precedents |
|---|---|---|---|---|
| 1 | Target = WHO 2016 diagnosis, not the methylation class (12-03, issue 1 e) | SEL-4 | consistent | sarcoma_methylation_classification issue 1 e (12-03); SEL-4 Cases (brca, glioblastoma, ov 2026-10-12) |
| 1b | Molecularly defined diagnoses (H3 K27M, RELA, WNT, SHH, C19MC) kept, though each is 1:1 with one methylation class | SEL-4 | **departs: reason stated, but the same reason covers sarcoma's dropped BCOR/CIC diagnoses** | sarcoma issue 1 e (12-03): BCOR/CIC dropped because "their diagnosis may follow the class" |
| 2 | Stratification warning on the diagnoses accepted (12-03, issue 3) | SPLIT checks | consistent, now moot: the shipped splits do not stratify (`task_stratify_high_cardinality` says so) | sarcoma issue 5 A (12-09) |
| 3 | `Selection Bias` (12-03, issue 4) | SEL marker | consistent | sarcoma issue 7 b (12-07), treehouse issue 6 b (12-04), tcga issue 5 b (12-02) |
| 4 | Material stays a feature, `Class-dependent Recording` (12-03, issue 6) | LEAK-39 (as amended: tissue material named), LEAK-13 | consistent with the rule, on evidence measured before the re-target and on random splits (see Note A) | sarcoma issue 3 a (12-09, array type kept), tcga issues 9 a / 10 a (12-09, kept routes); tcga issue 1 B / 7 c (routes models used: dropped) |
| 5 | Age, sex, location added (12-03, issue 8 b), then dropped (12-09, issue 11 e) | LEAK-13 | consistent; a re-decision on new evidence (blanks -0.0069 on held-out sources, values +0.0011, SE 0.0011), not drift | treehouse issue 2 B (12-03, age/sex dropped: missingness follows the study); sarcoma issue 8 b (12-07, `manifestation` dropped: blank for every control). Sarcoma keeps `site` (87 blanks), measured gain nil: a measured fact sets it apart |
| 6 | `Outdated` as a note, task stays (12-04, issue 10) | SEL-18 | consistent | protein_model_quality_rf_pcp (Lennart, 2026-11-05). No sibling needs it: sarcoma's diagnoses follow WHO 2020 |
| 7 | Split: random forced (12-03, issue 5 b), then three fixed sets of tissue sources (12-07, issue 12 b) | SPLIT-35/36, leaf L-PLACE.sets | consistent; the reversal follows new evidence (log loss 0.37 random vs 0.81 held-out sources) and aligns with all three siblings | sarcoma issue 2 d (12-04, five centre sets), treehouse issue 1 D (12-03), tcga issue 3 B (12-03) |
| 7b | The 128 samples of 10 single-source diagnoses sit out the split that holds their source out | leaf L-PLACE.sets | **text mismatch: the leaf says such rows "train in every split"** (finding 2) | sarcoma does the same (156 tumours "train in four splits and sit out the fifth"); treehouse matches the leaf text (its single-place classes sit in the always-training research studies) |
| 7c | One repeat of three fixed splits instead of SPLIT-33's 10 x 3 | SPLIT-33 | consistent | sarcoma, treehouse (same accepted warning, same reason) |
| 8 | MB groups 3 and 4 merged, low-content GBM into GBM IDH-wt, diagnoses under 8 cases dropped (12-09, issue 9 a) | SEL-4, TP-5/TP-8 | consistent | sarcoma: chondrosarcoma subgroups merged (SEL-4 Cases), floor 7 = its source's own minimum; CNS floor 8 = its source's own minimum; treehouse floor 10 measured, as its source has none |
| 9 | No family column or score (12-09, issue 2 a) | MET-5 | consistent | treehouse issue 3 A (12-02, hierarchy kept as a note, 27 labels scored flat); no dataset ships a hierarchy score |
| 10 | Protocol line on rebalancing test-fold probabilities dropped (12-09, issue 7 b) | LEAK-9 | consistent | LEAK-9 as amended 2026-11-29: the benchmark's protocol reads only the train side and each test row's own features, so a per-dataset line is redundant; no sibling carries one |
| 11 | The 35 arrays shared with sarcoma_methylation_classification stay in both | PROV-7 | consistent (no CC line names this decision; the definition and the 11-08 assessment do) | qsar_aquatic_toxicity / qsar_fish_toxicity (Andrej, 2026-11-11: keep both, note the overlap) |
| 12 | Metric fallback log loss | MET-5 | consistent | sarcoma (same source family, same fallback) |

Register flags: LEAK-13 (12 keep / 4 exclude, 48 pairs) and LEAK-15 (6 / 5, 30 pairs) list this record's material
keep and clinical-field decisions among many others. Read against the closest cases above. Each pair this record
takes part in has a measured fact that sets it apart: a route test with no shortcut, or blanks that pay across
held-out sources. They are not real departures.

**Finding 1: molecular diagnoses 1:1 with a methylation class: kept here, dropped in sarcoma**

**Consistency check (AI, 2026-12-12):** this dataset keeps the diagnoses named by a molecular alteration that match
one methylation class one to one. Sarcoma_methylation_classification, decided by the same curator on the same day,
drops such diagnoses (BCOR, CIC) because "their diagnosis may follow the class". What sets this dataset apart?

**Problem:**
- On the kept rows, five molecularly defined diagnoses equal their methylation class in both directions. Diffuse
  midline glioma H3 K27M-mutant 78/78 in `DMG, K27` (class to diagnosis 1.00). ETMR C19MC-altered 43/43. Ependymoma
  RELA fusion-positive 70/70. Medulloblastoma WNT 39/39. Medulloblastoma SHH 136 in two classes, class to diagnosis
  1.00. Together that is 366 rows (`molecular_dx_vs_class.py`).
- Sarcoma's dropped case has the same pattern: "the 19 diagnosed with a BCOR or CIC alteration, all 19 of the two BCOR
  and CIC methylation classes" (sarcoma `curation_comments`, Rows; issue 1 e, 2026-12-03).
- This dataset's stated reason is "the case list does not say whether their marker was tested apart from the array,
  but either way the label is a fact about the tumour" (Label origin). That reason would have kept sarcoma's BCOR/CIC
  tumours too.
- A fact that does set the two apart is in the source's class descriptions
  (`GSE90496_methylationclassdescription.xlsx`). This dataset's classes carry their alteration in every case: `DMG,
  K27` "harbor mutations of codon 27", `ETMR` C19MC amplification "(all cases of reference cohort)", `EPN, RELA`
  "harbor an oncogenic fusion". Sarcoma's class notes give the alteration as present "most commonly" and
  "frequently". There, a diagnosis naming the alteration for every class member suggests it was copied from the
  class. Here, the alteration defines the WHO 2016 entity. This fact is not written in the definition.

| Option | Pro | Con |
|---|---|---|
| (a) Keep; write the class-notes fact into Label origin as what sets this case apart from sarcoma's BCOR/CIC drop | the two calls rest on a stated, checkable difference; no rows change | the case list still does not say how the marker was tested; the fact rests on the source's wording |
| (b) Treat this dataset like sarcoma: drop the 366 rows of the five 1:1 molecular diagnoses | one rule for both datasets | drops 13% of the rows and five WHO 2016 entities whose definition is the alteration; the remaining task loses its most clinically used molecular calls |
| (c) Reopen sarcoma issue 1 to keep its BCOR/CIC tumours | one rule for both datasets | sarcoma's own class notes say the alteration is not universal, so the label there may well follow the class |
| (d) Amend SEL-4: a diagnosis named by an alteration that matches one clustering class one to one stays when the source gives the alteration in every case of the class, and leaves when it is only frequent | settles the next case of the kind (a third methylation set is already screened: `cns_tumor_methylation_*_epic*`) | a rule change, for the curator to make on purpose |

Recommendation: (a), with (d) when the next methylation set reaches review.

[^1]: SEL-4 (Must), SEL-3; precedent sarcoma_methylation_classification issue 1 e (Andrej, 2026-12-03).

**Finding 2: the `L-PLACE.sets` leaf says single-place classes always train; two of its three examples sit them out**

A cross item: it concerns this dataset and sarcoma_methylation_classification.

**Consistency check (AI, 2026-12-12):** the leaf this dataset cites says the rows of classes one place holds alone
"train in every split and are never tested". Here, and in sarcoma, those rows sit out the split that holds their
place out. Is the leaf text or the splits to change?

**Problem:**
- split_tree.md, `L-PLACE.sets`: "the rows of classes one place holds alone train in every split and are never
  tested"; its check: "the places, or the rows, of classes held by one place alone always train".
- This dataset: the 128 samples of the 10 single-source diagnoses "train in two splits and sit out the third"
  (`accepted_check_warnings`, splits_comment). Sarcoma: 156 tumours "train in four splits and sit out the fifth".
- Treehouse matches the text: its single-place classes belong to the research studies, which always train.
- Training them in every split would put a held-out source's own samples in its training side. The splits comment
  measures that effect at a log loss of 0.75 against 0.37. So the splits are right and the text is loose.

| Option | Pro | Con |
|---|---|---|
| (a) Amend the leaf text: such rows "train in every split that trains their place, and are never tested" | text matches all three examples; no data change | none |
| (b) Train the single-source rows in every split | matches the current text | leaks a held-out source's fingerprint into its training side, which the split exists to prevent |

Recommendation: (a).

[^2]: split_tree.md `L-PLACE.sets`; SPLIT-35, SPLIT-36.

**Note A (consistent, evidence from an earlier state): the material route test**

The keep of `material` follows LEAK-39 as it reads today. A source batch that follows the classes, "tissue material"
named, is judged by a route test, and with no measured shortcut it is kept with the marker. Sarcoma's array type
(12-09) and tcga's single-end and plate routes (12-09) were kept on the same test; tcga's BCGSC types and glioblastomas
were dropped because models used the route. All the numbers in the definition, though, were measured on the
methylation classes under random splits before the re-target (log loss 0.728 vs 0.731 with and without the column;
rarer-material samples 0.64 vs 0.65). The same curator dropped the clinical fields on 12-09 using a test run on the
held-out source sets. There, the blanks' gain carried across sources. The fact that sets material apart is written
down: it is a property of the sample that the lab holds and the authors' classifier reads, not a recording convention.
Options: (a) keep as decided and add a line that the route test predates the re-target; (b) rerun the route test on
the diagnosis and the three source sets (one cluster run) before shipping. Neither changes the decision unless (b)
finds a shortcut. Also, the LEAK-39 Cases row for tumour-profile routes lists only tcga. This dataset's material and
sarcoma's array type are kept cases of the same kind and could join it.

**Aside (another record, no decision here)**

sarcoma_methylation_classification's front matter still says `required_split: Random (IID)` though it ships held-out
centre sets; this record's `Grouped (NON-IID)` matches its split.

</details>
