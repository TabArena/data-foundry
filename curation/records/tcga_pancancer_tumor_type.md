---
unique_name: tcga_pancancer_tumor_type
name: 'TCGA PanCancer Atlas: Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer'
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
decision_markers:
- Class-dependent Recording
- Selection Bias
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
original_source: GOV Website
year: '2018'
collection_period: Unknown
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1016/j.cell.2018.03.022
- https://gdc.cancer.gov/about-data/publications/pancanatlas
- https://portal.gdc.cancer.gov/
v2_path: datasets/_dev/tabarena-v0pt2/tcga_pancancer_tumor_type/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: the TCGA PanCanAtlas, about 10,000 primary tumours of 33 cancer types with RNA-seq, for the tissue-of-origin task of `ova_breast` and `expo_tumor_tissue_of_origin` from another source; the published pan-cancer matrix is batch-adjusted over all samples, so build from the GDC's per-sample files.
- Source: Hoadley et al., "Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer", Cell 173:291 (2018, 10.1016/j.cell.2018.03.022), the PanCanAtlas flagship; files on the GDC PanCanAtlas page (RNA: EBPlusPlusAdjustPANCAN_IlluminaHiSeq_RNASeqV2.geneExp.tsv; clinical: TCGA-CDR-SupplementalTableS1.xlsx, clinical_PANCAN_patient_with_followup.tsv; merged_sample_quality_annotations.tsv). The harmonised GDC files today (API, 2026-10-31): 11,505 open STAR-Counts files over the 33 TCGA projects, 10,157 primary tumours (plus 151 LAML blood samples), 740 normals, 394 metastatic (most melanomas are metastatic: 103 primary SKCM files). The cancer type is the TCGA project, assigned by pathology at the tissue source site, not a cluster, so SEL-4 does not apply to it.
- Use case: as `expo_tumor_tissue_of_origin`: an oncologist or pathologist identifies the tissue of origin of a cancer of unknown primary from its expression profile to choose a site-specific treatment; the source names no such use (its question is the molecular classification itself); fit approximate, since primary tumours of known origin stand in for metastases of unknown origin. Regime IID (one primary tumour per patient), with the tissue source site checked as a batch.
- Siblings and duplicates: `ova_breast` (`TBD -> Yes`; GEMLeR's one-vs-rest cut of expO) is the record it was found for; `expo_tumor_tissue_of_origin` (`TBD -> Yes`, priority 2) is the same task on expO arrays, another source (PROV-4 does not apply); `gcm_multiclass_cancer` (`TBD -> 2nd Tier`). TCGA cuts of the same tumours for other targets: `tcga_lung_histology`, `tcga_brca_tumor_vs_normal_rnaseq`, `tcga_coad_molecular_subtype`, `tcga_kidney_cancers` (distinct tasks, PROV-7). `treehouse_pediatric_tumor_type` re-processes 9,806 TCGA samples (73% of its compendium), so the two overlap if both ship a tumour-type task over all samples. External collections: none checked.
- Better data: found as better data for `ova_breast`.
- Papers and pages: Hoadley et al. 2018 (PubMed 29625048); https://gdc.cancer.gov/about-data/publications/pancanatlas.
- Metric: none found (the paper clusters with consensus clustering and iCluster and trains no classifier, per its abstract), so the fallback `log_loss`; inputs none.
- Risks for /add-dataset: the EB++ matrix is adjusted over all samples (LEAK-30; build from per-sample GDC files as `tcga_coad_molecular_subtype` does); tissue source site and plate nearly coincide with the cancer type (a batch shortcut to check); the smallest types near the floor (GDC primary tumour files: CHOL 35, DLBC 48, UCS 57; TP-5, TP-8); sex separates the sex-specific types (known at prediction time, to note); expected high accuracy (a TP-4 check); about 60,000 genes.
- Priority: gap + (multiclass is thin), use case 0 (the curation's, as for expO), source + (TCGA, the Cell paper and the GDC), shape + (10,157 primary tumours, 33 classes, clinical fields to join), risk - (adjusted matrix, site batch).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through better data for `ova_breast`.
- as published: about 10,000 tumour specimens of 33 cancer types (Cell abstract); RNA-seq of about 20,500 genes per sample (PanCanAtlas file EBPlusPlusAdjustPANCAN_IlluminaHiSeq_RNASeqV2.geneExp.tsv; sample count ...; target: cancer type / tissue of origin (33 classes); access: open (gene expression is open-access tier at GDC).
- Why: Same task as ova_breast (tissue of origin of a tumour from its gene-expression profile); RNA-seq measures the same quantity as the U133 arrays
- Adds: About 5x the samples (vs 1,545), 33 cancer types instead of 9, a newer platform, curated clinical data. Caveats: the tcga_coad_molecular_subtype record warns that the PanCanAtlas batch-corrected matrix uses statistics over all tumours (a leak), so build from GDC per-sample files; tissue source sites may confound the ...

**Assessment (AI, 2026-11-08):** size check for the large-datasets review: 10,308 primary-tumour RNA-seq files of 10,122 patients x 60,660 genes (GDC STAR-Counts, per sample), 33 cancer types; the call stands at priority 3. Treehouse holds 9,806 of the same TCGA samples.
- As published: (1) The PanCanAtlas matrix `EBPlusPlusAdjustPANCAN_IlluminaHiSeq_RNASeqV2.geneExp.tsv` (https://api.gdc.cancer.gov/data/3586c0da-64d0-4b74-a449-5ff4d9136611; 1,882,540,959 bytes by a range request). Its header has 11,069 sample columns from 10,274 patients: sample type 01 (primary solid) 9,706, 03 (primary blood) 173, 06 (metastatic) 395, 11 (normal) 737, 02 46, 05 11, 07 1. The 9,879 primary columns come from 9,875 patients. The gene rows were not counted. The matrix is batch-adjusted over all samples (LEAK-30). (2) The GDC harmonised STAR-Counts (API, 2026-11-08): 11,505 open files over the 33 TCGA projects, 48.74 GB in total. Sample types: Primary Tumor 10,157, Primary Blood Derived Cancer - Peripheral Blood 151 (LAML), Solid Tissue Normal 740, Metastatic 394, Recurrent Tumor 51, Additional - New Primary 11, Additional Metastatic 1. One file (TCGA-CHOL, 4.2 MB) holds 60,660 genes of GENCODE v36 (19,962 protein coding, 16,901 lncRNA) with unstranded and stranded counts, TPM, FPKM and FPKM-UQ per gene, all computed per sample. The clinical table is TCGA-CDR (PanCanAtlas page). The target is the TCGA project.
- The task's table: 10,308 primary files (10,157 solid + 151 blood) of 10,122 patients (computed from the API listing). 147 patients have more than one primary file (several portions or aliquots), so there is one row per patient or a group by patient. Inputs: 60,660 genes (stated in the file; 19,962 protein-coding). Classes: 33 projects; the smallest by patients are CHOL 35, DLBC 48, UCS 57, KICH 66, ACC 79 and UVM 80, the largest BRCA 1,095. SKCM has only 103 primary files, because most TCGA melanomas are metastatic.
- Access: the GDC open-access tier, no login (GDC Data Portal or API). About 44 GB for the primary files (computed from about 4.2 MB per file); the EB++ matrix is 1.9 GB but adjusted over all samples.
- Changes the call: (1) Overlap with `treehouse_pediatric_tumor_type`: Treehouse's compendium holds 9,806 TCGA datasets from 9,733 TCGA patients (TCGA sample codes 01 9,185, 06 392, 03 173, 02 44, 05 11, 07 1; counted in its GEO clinical table), re-quantified with TOIL/RSEM. A pan-cancer type task built on Treehouse would be a version of this one (PROV-6). Treehouse's paediatric cut shares 366 TCGA tumours with this one, under another label (PROV-7). (2) The other TCGA records (`sarcoma`, `tcga_lung_histology`, `tcga_kidney_cancers` and others) are the same tumours with other targets (PROV-7), as the screening said. The priority stays 3.
- Not checked: the EB++ gene count (1.9 GB, only the header was read); the TCGA-CDR join; tissue source site and plate per class (the batch check); the text of the GDC data-use terms.

CC (2026-11-08, Lennart): accepted for adding (`Yes`) in the screening review of the large candidates (most rows, most features).
CC (2026-12-02, Andrej): colon and rectum adenocarcinoma stay merged into one colorectal class, 32 classes (review issue 2, ok, B).
CC (2026-12-02, Andrej): both quality flags of the source stay dropped, `Do_not_use` and the working groups' pathology exclusions (review issue 4, ok, A).
CC (2026-12-02, Andrej): marked `Selection Bias`: the rows are confirmed, untreated primaries of high tumour content while the use case types metastases of unknown primary; the gap is named in `fit_reason` (review issue 5, change, b).
CC (2026-12-02, Andrej): the split's declared basis is a tumour from another hospital and laboratory: the forced random leaf with a group basis on the tissue source site and the sequencing centre, the folds unchanged (review issue 6, change, b).
CC (2026-12-03, Andrej): whole hospital sites are held out, the leukaemia's single site split by patient; the definition moves from the forced random leaf to the place leaf with whole groups held out (`UnseenGroup`), and the sequencing laboratory stays untested (review issue 3, change, B).
CC (2026-12-03, Andrej): the oesophageal, stomach, ovarian and leukaemia tumours, the four types sequenced only at BCGSC, are dropped: 28 classes and 8,596 rows ship, and every remaining site is a group of its own (review issue 1, change, B).
CC (2026-12-07, Andrej): the glioblastomas are dropped as the four BCGSC-only types were: none went through the lower-grade gliomas' sequencing route, and models use the route on that pair; 27 classes ship (review issue 7, chat, c).
CC (2026-12-07, Andrej): the clear-cell and papillary kidney tumours of the 2011 runs with 50 bp reads (453 and 13) are dropped, since models use that run batch on the clear-cell against papillary call; 7,846 rows and 618 sites ship (review issue 8, chat, c).
CC (2026-12-09, Andrej): option c of issue 8 is confirmed as built: the clear-cell and the papillary kidney tumours of the 2011 50 bp runs both stay dropped (review issue 8, chat, c).
CC (2026-12-09, Andrej): the endometrial and colorectal tumours sequenced single-end are kept, the route's numbers in the curation notes and the `Class-dependent Recording` marker on the record (review issue 9, chat, a).
CC (2026-12-09, Andrej): the plates and the 50 bp batches of the lung squamous and breast tumours are kept, their numbers in the curation notes and the splits comment, under the `Class-dependent Recording` marker (review issue 10, chat, a).

**Assessment (AI, 2026-11-08):** distinct from treehouse_pediatric_tumor_type, whose paediatric cut holds 366 TCGA tumours: 33 adult TCGA projects against 111 paediatric diagnoses (PROV-7). A tumour-type task over the whole Treehouse compendium would be a version of this one (PROV-6), so only Treehouse's paediatric cut ships.

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (colon and rectum merged into one colorectal class, the plate batch, the route and the provenance written; no leak, copy or shortcut found; the hidden-group, task and full-width leak probes did not finish, 2,000-gene stand-ins used); disputed: LEAK-13/15/39 (the four BCGSC-only classes); for the curator: issues 1-4. Priority 3: gap + (multiclass thin), use case 0 (the source names cancers of unknown primary only as a potential use; fit approximate), source + (TCGA, GDC, Cell 2018), shape + (9,724 patients x 58,383 genes), risk - (site, plate and sequencing-route batches follow the class).

**Assessment (AI, 2026-12-02):** `Selection Bias` added (review issue 5): the rows are untreated primary tumours of high tumour content (TCGA's biospecimen criteria) whose type the source's pathology review confirmed, while the use case types a metastasis of unknown primary. The GDC sample-type filter drops the 394 metastatic files (368 of them melanomas), and the working groups' pathology exclusions drop 221 more files (39 lung tumours without a clear histology among them). Tissue-of-origin classifiers trained on TCGA primaries reach 98.5% top-1 accuracy in cross-validation and 96.7% on held-out TCGA primaries, but 87.0% and 72.5% on two independent clinical series ([CUP-AI-Dx, Zhao et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7553237)); the gap is the selection, named in `fit_reason`.

## Review

**Outcome:** added. The cancer type of a TCGA primary tumour (27 classes: we merged the colon and rectum projects into one colorectal class, issue 2, dropped the four types sequenced only at BCGSC, issue 1, and the glioblastomas, issue 7; the clear-cell and papillary kidney tumours of the 2011 50 bp runs are dropped too, issue 8) from its RNA-seq
expression: 7,846 patients x 58,314 genes, raw TPM from the GDC's per-sample STAR-Counts files (Data Release 46.0),
the task of Hoadley et al. (2018, Cell), folds that hold out whole hospital sites (issue 3), fallback log loss. The AI recommends shipping it. No
copy or shortcut was found; the scores are optimistic for a new laboratory, because plates and read layouts
follow the cancer type (issues 9 and 10, kept with a note and the `Class-dependent Recording` marker). Value: ROC AUC is near 1 for every model, but log loss still separates them (linear 0.11 to 0.17, LightGBM 0.17 to 0.24, random forest 0.35, against 3.24 for the class frequencies). Quality: the source's quality flags drop 404 files, the 2,346 all-zero genes are dropped, and raw TPM ships. Three probe runs on all 58,383 genes did not finish (the hidden-group probe, the task
probe and the full leak probe); 2,000-gene stand-ins and the builder's own site, route and copy tests answer their
questions.

**Main points:** Keep the four classes sequenced only at BCGSC under a written exception, or ship the other 28 types (decide
with `sarcoma_methylation_classification` issue 2); confirm the colon and rectum merge, the patient split with its
stated optimism (decide with `treehouse_pediatric_tumor_type` issue 1; on `cns_tumor_methylation_classification` the panel made the same call, with no curator issue), and dropping both quality flags of the source. Recheck (2026-12-01, for Andrej): issues 5, 6 (`Selection Bias` for confirmed primaries standing in for metastases of unknown primary, the split's declared basis). Andrej's marks of 2026-12-02: issues 2, 4, 5 and 6 decided; issues 1 and 3 answered with measurements (the BCGSC route is recognised across tissues; a site split costs about 20% in log loss), both now recommended B. Andrej's marks of 2026-12-03: issue 3 decided (B, whole sites held out); issue 1 answered under the site split (the route's error pattern stays), then decided in conversation (B, the four BCGSC-only types dropped, 28 classes ship). From the check of the 28 types for class-dependent recording (2026-12-03), decided in chat on 2026-12-07: issue 7 c (the glioblastomas, on sequencing routes of their own that models use, dropped) and issue 8 c (the 453 clear-cell and 13 papillary kidney tumours of the 2011 50 bp runs dropped): 27 classes, 7,846 rows. Andrej's decisions of 2026-12-09 (chat): issue 8 c confirmed as built; issue 9 a (the single-end endometrial and colorectal tumours kept with a note) and issue 10 a (the plates and the lung squamous and breast 50 bp batches kept with a note), so the `Class-dependent Recording` marker stays for these recording marks. Nothing open.

**Record judgment:** valid. TCGA's open GDC files with the PanCanAtlas flagship paper; the batch-corrected PanCanAtlas
matrix is avoided. Fit approximate: primary tumours of known type stand in for the metastases of unknown primary the
decision is about. Priority 3: gap +, use case 0, source +, shape +, risk -.

**Issues for Lennart:**

1. **Keep the four cancer types sequenced only at BCGSC?**

   * **Problem:**
     - Every oesophageal, stomach, ovarian and leukaemia tumour (about 1,130 rows) was sequenced at BCGSC, and no tumour of another type was.
     - The sequencing route shows in the profile: the two glioblastoma routes separate at ROC AUC 0.999 (0.994 on the small non-polyadenylated RNAs alone).
     - No test can tell route from tumour for these four, since no other type went through BCGSC, and the source's own fix, a batch correction (EB++) fitted on all samples at once, would let test rows shape the training data, so it is not used[^r1].
   * **Effect on the task:** the score may partly reward recognising the route on the hardest neighbours (stomach against colorectal, ovarian against endometrial, oesophageal against head-and-neck and lung squamous); the size is unmeasured[^r1].
   * **Experiments:** for the glioblastomas, where both routes exist, the test passes as shipped: none of the 7 total-RNA tumours of other types is called glioblastoma (probability at most 0.024). The 28 types sequenced only at UNC (counted before the colon and rectum merge) already reach macro ROC AUC 0.999 among themselves.
   * **Unknown:** what would settle it is tumours of these four types sequenced on another route, for example at UNC or re-sequenced by the GDC; none exist in this source.
   * **Consistency:** `prostate_cancer_detection` was retired for a recording artefact that could not be undone[^p1]; keeping the four classes departs from it unless the exception names the fact that sets this case apart (the classes differ by tissue biology, the route marks the whole class). `sarcoma_methylation_classification` issue 2 (array type, 31 of 63 classes on one array) is the same kind of call: decide the two alike; a third such exception should prompt a rule amendment.
   * **Panel:** the advocate keeps the classes (the route cannot be what makes them easy; removing 4 real classes for an unmeasured effect is a loss); the critic and the precedent checker say "untestable" is no distinguishing fact; the domain practitioner trusts this gap least; the mediator hands it over as a weighing call, both options ship.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with a written exception | the route note in the curation comments; the `Class-dependent Recording` marker on the record; the exception, naming tissue biology as the fact that sets the case apart, is written into the record when A is confirmed (not written yet) | keeps 4 real, clinically important classes; the 28-type result shows the task is easy without the route | a departure from the retire precedent; the 2026-12-02 tests show models recognise the route in tissues they never saw from BCGSC, and the errors stay on the centre's side |
     | B | Ship 28 types (implemented) | drop the oesophageal, stomach, ovarian and leukaemia tumours | no class tied to its own sequencing centre | about 1,130 rows and 4 classes lost; stomach and ovarian cancers of unknown primary are common |

   * **Recommendation:** B (changed 2026-12-02; unchanged under the site split, 2026-12-03, answers below): the route is recognised in tissues the model never saw from BCGSC, which is the case the rule on separately recorded classes drops; decide `sarcoma_methylation_classification` issue 2 after the same cross-class test. **Decision:** A or B?

   **Notes for the AI:** on A, write the exception into the record's comments (the fact: the four classes are separated from their neighbours by tissue biology, the route marks whole classes and cannot be measured; revisit when the GDC releases the same tumours from another centre). On B, filter `files["project"]` to drop ESCA, STAD, OV and LAML in `selected_files`, update `task_summary` (28 classes), the route bullet and decision 3, re-run `dataset check` and the task probe; remove the marker. The centre table (the third decision table of the definition) lists the classes too, so update it.

   **Andrej (2026-12-02, discuss):** This sounds like a serious leak. Why aren't you more careful with leaks?
   **Answer (AI, 2026-12-02):** Yes, it is a real and exploitable leak: a centre classifier that never saw an oesophageal or stomach tumour from BCGSC (trained on BCGSC ovarian and leukaemia rows against UNC rows) separates the held-out oesophageal and stomach tumours from six held-out UNC neighbours (colorectal, pancreatic, bile duct, liver, head-and-neck, lung squamous) at ROC AUC 1.000, while the same design with four random UNC classes posing as a centre gives a median of 0.48.
     - What earlier work missed: the panel called the route's effect "unmeasured" because no other type went through BCGSC, and stopped there. That was too lenient. The route can be tested across classes: hold out a BCGSC class with its biological neighbours and ask whether a centre model trained on the other classes still finds it. The glioblastoma test covered only the Broad and total-RNA routes, not BCGSC, and the 28-type result says nothing about the four classes.
     - Centre classifier (logistic regression on the 10,000 most variable genes of the training rows, glioblastoma left out; held out: the BCGSC class(es) and the UNC neighbours named, none of them in training; placebo: four random UNC classes posing as the centre, 20 draws, the same design):

       | Held out | Gene set | ROC AUC, held-out BCGSC vs held-out UNC | Held-out BCGSC rows called BCGSC | Held-out UNC rows called UNC |
       |---|---|---|---|---|
       | stomach + colorectal, pancreatic | all 58,383 | 1.000 | 99.5% | 100% |
       | oesophageal + head-and-neck, lung squamous | all | 1.000 | 100% | 100% |
       | ovarian + endometrial, carcinosarcoma | all | 1.000 | 99.5% | 100% |
       | leukaemia + lymphoma, thymoma | all | 1.000 | 90.7% | 100% |
       | oesophageal and stomach + 6 GI and squamous types (strict) | all | 1.000 | 59.2% | 100% |
       | the same (strict) | protein-coding, histones out (19,507) | 1.000 | 10.2% | 100% |
       | the same (strict) | small non-polyadenylated RNAs and histones (7,722) | 0.997 | 83.1% | 100% |
       | placebo, 20 draws | all / protein-coding / small RNAs | median 0.48 / 0.48 / 0.54 (0, 1 and 0 of 20 reach 0.99) | median 0.2% / 0.4% / 0.9% | n/a |

     - The route is in the protein-coding genes too (strict AUC 1.000 with them alone), so no gene subset removes it, and a batch correction needs the class-free overlap this source lacks (EB++ is fitted on all rows, LEAK-30).
     - How much of the score is route cannot be split off exactly, since no BCGSC class has rows from another centre; three measurements bound it. The type model's errors stay on the centre's side of the line, and the expected biological confusions across it are missing:

       | Measure (linear model, 5 random folds, all genes) | Value |
       |---|---|
       | errors of BCGSC rows that land in another BCGSC class | 62 of 65 |
       | errors of UNC rows that land in a BCGSC class (11.6% of rows) | 4 of 282 |
       | oesophageal errors to head-and-neck, lung squamous or cervical squamous (about half of TCGA's oesophageal tumours are squamous) | 0 of 32 (all 32 go to stomach) |
       | errors among the UNC squamous types (head-and-neck, lung squamous, cervical, bladder) | 52 |
       | stomach errors to colorectal | 0 |
       | the 5 ovarian tumours sequenced only at UNC (total RNA) called ovarian | 4 of 5 (the fifth lung adenocarcinoma) |

     - Gene sets do not move the four classes: their recall is the same on all genes, on protein-coding genes and on the small RNAs alone (the gene set that carries the route and little tissue biology), while the median recall of the UNC classes falls on the small RNAs:

       | Model | Gene set | Log loss | Recall oesophageal / stomach / ovarian / leukaemia | Median recall, UNC classes |
       |---|---|---|---|---|
       | linear | all | 0.199 | 0.82 / 0.93 / 0.99 / 1.00 | 0.974 |
       | linear | protein-coding, histones out | 0.220 | 0.78 / 0.90 / 0.98 / 1.00 | 0.973 |
       | linear | small RNAs and histones | 0.272 | 0.78 / 0.91 / 1.00 / 1.00 | 0.951 |
       | LightGBM | all | 0.146 | 0.79 / 0.97 / 0.99 / 1.00 | 0.974 |
       | LightGBM | protein-coding, histones out | 0.175 | 0.75 / 0.97 / 0.99 / 1.00 | 0.968 |
       | LightGBM | small RNAs and histones | 0.204 | 0.77 / 0.96 / 1.00 / 0.99 | 0.948 |

     - Reading: the ovarian tissue signal is real (4 of 5 off-route ovarian tumours recognised), so the classes are not route alone; but for the hardest differentials (oesophageal squamous against the other squamous cancers, stomach against colorectal) the scores agree with the route and not with the biology, and a model is rewarded for recognising the laboratory. The rule on classes recorded through a separate route drops them when models recognise the route and it cannot be aligned; both hold here, so B is the option the rules give. B also removes the leukaemia, the one class tied to a single site (issue 3).
     - Cost of B: 1,128 rows and 4 classes (28 classes, 8,596 rows); the task stays the largest many-class expression task in the set. Not re-run on B: `dataset check` and the task probe (the Notes for the AI list them).
     - For `sarcoma_methylation_classification` issue 2 (31 of 63 classes on one array type) the same cross-class test applies: hold out an array-only class with its neighbours and ask whether an array classifier trained on the other classes finds it; until it is run, the two should not be decided alike by default.

   **Andrej (2026-12-03):** Does the issue remain if we group by site?
   **Answer (AI, 2026-12-03):** Yes: sites sit inside the sequencing centres (each site sent one type, each of the four types was sequenced only at BCGSC), so a site split leaves the route as it was, and under site-grouped folds the type model's errors still stay on the centre's side of the line (linear, all genes: 84 of 95 errors of BCGSC rows land in another BCGSC class, 8 of 344 errors of UNC rows land in a BCGSC class, 2 of the 49 oesophageal errors go to a squamous type, 46 to stomach).
     - Why grouping cannot reach it: holding out a site leaves the other sites of its type, all at the same centre, in training. The centre classifier of 2026-12-02 already held out whole classes with all their sites (no test site was in training) and still told the held-out oesophageal and stomach tumours from their UNC neighbours at ROC AUC 1.000; a site split changes nothing in that design.
     - Type model under the site-grouped folds (whole sites held out, the leukaemia by patient; the definition's first repeat, 3 folds over the 845 groups stratified on the type) against random patient folds (stratified 3-fold, the design shipped before), linear model (PCA of the 5,000 most variable genes) and LightGBM (2,000 genes), on all genes and the two gene subsets of 2026-12-02:

       | Model | Gene set | Split | Log loss | Recall oesophageal / stomach / ovarian / leukaemia | Median recall, UNC classes | BCGSC errors into another BCGSC class | UNC errors into a BCGSC class | Oesophageal errors: to a squamous type / to stomach |
       |---|---|---|---|---|---|---|---|---|
       | linear | all | patient | 0.194 | 0.77 / 0.91 / 0.99 / 1.00 | 0.971 | 67 of 76 | 3 of 300 | 4 / 35 of 39 |
       | linear | all | site | 0.241 | 0.72 / 0.89 / 0.99 / 1.00 | 0.952 | 84 of 95 | 8 of 344 | 2 / 46 of 49 |
       | linear | protein-coding, histones out | patient | 0.227 | 0.80 / 0.89 / 1.00 / 1.00 | 0.964 | 68 of 77 | 8 of 326 | 3 / 30 of 34 |
       | linear | protein-coding, histones out | site | 0.273 | 0.69 / 0.90 / 0.98 / 1.00 | 0.951 | 85 of 102 | 12 of 367 | 3 / 49 of 54 |
       | linear | small RNAs and histones | patient | 0.272 | 0.82 / 0.92 / 1.00 / 0.99 | 0.940 | 61 of 66 | 8 of 447 | 0 / 30 of 31 |
       | linear | small RNAs and histones | site | 0.332 | 0.68 / 0.85 / 1.00 / 0.99 | 0.935 | 110 of 116 | 7 of 526 | 2 / 52 of 55 |
       | LightGBM | all | patient | 0.150 | 0.78 / 0.97 / 0.99 / 1.00 | 0.974 | 47 of 54 | 0 of 218 | 1 / 34 of 38 |
       | LightGBM | all | site | 0.290 | 0.72 / 0.94 / 0.99 / 1.00 | 0.952 | 68 of 75 | 2 of 332 | 0 / 47 of 49 |
       | LightGBM | protein-coding, histones out | patient | 0.178 | 0.72 / 0.97 / 0.98 / 1.00 | 0.969 | 46 of 68 | 13 of 258 | 7 / 39 of 49 |
       | LightGBM | protein-coding, histones out | site | 0.370 | 0.68 / 0.94 / 0.98 / 1.00 | 0.953 | 63 of 89 | 21 of 381 | 5 / 46 of 56 |
       | LightGBM | small RNAs and histones | patient | 0.211 | 0.76 / 0.96 / 1.00 / 0.99 | 0.946 | 56 of 59 | 0 of 410 | 0 / 42 of 42 |
       | LightGBM | small RNAs and histones | site | 0.339 | 0.67 / 0.86 / 1.00 / 0.99 | 0.907 | 105 of 112 | 1 of 579 | 2 / 55 of 57 |

     - Reading: the BCGSC rows are 11.6% of the rows, yet under the site split 83% to 95% of their errors land in another BCGSC class (71% for LightGBM on protein-coding genes), against 0.2% to 6% of the UNC rows' errors going the other way; the oesophageal tumours, about half of them squamous, are called stomach and almost never head-and-neck or lung squamous (0 to 5 of about 50 errors). On the small non-polyadenylated RNAs, the gene set that carries the route and little tissue biology, the ovarian and leukaemia recall stays at 0.99 to 1.00 under the site split while the median UNC recall falls to 0.91 to 0.94. The pattern is loosest for the protein-coding genes without histones, the set with the least route in it, as on 2026-12-02; it is not removed by the split.
     - What the site split does: it answers issue 3 (a hospital the model has not seen) and costs every class log loss; it does not answer issue 1, which is about the laboratory. No split of this source holds the centre out with the four classes present, so the rule on classes recorded through a separate route still drops them.
     - With B the leukaemia leaves, and with it the one class the site split has to split by patient.

   * **Recommendation:** B (unchanged): the site split leaves the route and its error pattern in place. **Decision:** A or B?

   **Andrej (2026-12-03, change):** B, ship 28 types (decided in conversation).

   **Resolved (2026-12-03, Andrej):** change, option B (ship 28 types). dataset.py: the oesophageal, stomach, ovarian and leukaemia projects (`BCGSC_ONLY`) leave after the one-file-per-patient step (1,128 tumours: 173, 388, 416 and 151); 28 classes and 8,596 rows ship, 58,345 genes (38 more genes are zero in every remaining tumour). With the leukaemia gone, every remaining group is a whole tissue source site: 634 sites, no per-patient exception. The task summary (question, row, split, changes, `fit_reason`), the time basis, the grouping text, the curation notes (a new bullet for the drop, the route bullet now on the glioblastomas only, the site and plate counts), the splits comment and the decision tables (the drop as a row of the first table, the centre table with a shipped column) are rewritten. The `Class-dependent Recording` marker stays for the glioblastomas, sequenced at the Broad Institute and in a 2024 total-RNA re-sequencing, a route no other shipped type took; whether that route and the other recording marks of the remaining classes (run batches, read layout, plates) are class-dependent recording is checked in issues 7 to 10.
     - The folds (20 repeats x 3 folds over the 634 sites, stratified on the type; before: 10 x 3 over 845 groups):

       | Measure | Value |
       |---|---|
       | test sites / test tumours a fold | 211 or 212 / 2,284 to 3,248 |
       | training tumours a fold | 5,348 to 6,312 |
       | test sites also in training | 0 |
       | classes in every training side | 28 of 28 |
       | fewest training tumours of a class | 3 (adrenocortical, the fold that holds its large site out); bile duct 7 |
       | test tumours sharing a plate with training | 93% to 100% |

     - Site split against random patients on the first repeat, all genes:

       | Model | Patient folds, log loss | Site folds, log loss | Site folds, accuracy |
       |---|---|---|---|
       | linear (PCA of 5,000 genes) | 0.193 | 0.244 | 95.4% |
       | LightGBM (2,000 genes) | 0.143 | 0.299 | 96.1% |

     - `dataset check`: 0 errors, 0 warnings. Task probe (10,000 random genes, 5 of the 60 splits): log loss linear 0.258, LightGBM 0.277, random forest 0.506, dummy 3.177; the linear model beats the dummy on every split (SE of its skill 0.006). Flags: few-minority (a test fold can hold 2 adrenocortical carcinomas and 3 bile-duct cancers), which follows from holding the sites out, and solved: the linear model's macro ROC AUC is 0.996, at the flag's 0.995 line (with the 32 classes it was 0.995, but LightGBM was the best family then). Macro ROC AUC saturates on this task, which is why log loss is the metric; the leak probe below finds no mechanism behind it. Leak probe (10,000 random genes, 3 splits): no test row has an exact copy in training (60 splits), the best single gene reaches macro ROC AUC 0.79, a depth-3 tree 0.64, the 1-NN label agreement is 0.83 against 0.06 by chance; the number format alone scores 0.994, the zero / non-zero pattern of the genes, as noted in the curation notes.

   [^p1]: Precedent: `prostate_cancer_detection`, retired under the rule on recording artefacts that cannot be undone.
   [^r1]: **LEAK-13** (Must): class-specific recording conventions are harmonised; first measure how much the fix removes. **LEAK-15** (Must): a recording artefact that runs through several features that matter in practice, and that cannot be undone, retires the dataset. **LEAK-39** (Must): rows of one class recorded through a separate route are dropped when models recognise them and the route cannot be aligned. **LEAK-30** (Must): no step fitted on all rows, test rows included, shapes the features.

2. **Merge colon and rectum adenocarcinoma into one colorectal class?**

   * **Problem:**
     - Colon and rectum are told apart mostly by the hospital site: pair ROC AUC 0.78 with random patients, 0.58 with sites held out.
     - The 6% of rows of these two classes carried 23 to 30% of a linear model's log loss.
     - TCGA studied them as one colorectal cancer, the source groups them as COAD/READ, and a cancer of unknown primary with a colorectal profile is treated as colorectal.
   * **Effect on the task:** merged, a linear model's log loss falls from 0.144 to 0.112; the task loses a distinction that rests on site rather than tumour.
   * **Experiments:** linear model on 100 principal components of 2,000 genes, 3 folds, with random and site-held-out folds; the merged figure (0.112) is from the same model with colon and rectum as one class.
   * **Consistency:** follows the `sarcoma_methylation_classification` merge of myxofibrosarcoma and undifferentiated pleomorphic sarcoma (Lennart, 2026-10-22)[^c1]; `treehouse_pediatric_tumor_type` issue 3 (AMKL) is not bound by it, since the source does not group that pair.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | 33 TCGA projects | colon and rectum as two classes | the project as enrolled | a site distinction scored as a tumour one |
     | B | Merge into colorectal (implemented) | 32 classes, "Colorectal Adenocarcinoma" | the convention of TCGA and the source; the class the clinician acts on | none found |

   * **Recommendation:** B. **Decision:** A or B?

   **Notes for the AI:** on A, map the target with `PROJECT_NAMES` instead of `CANCER_TYPES` and restore the 33-class texts.

   **Resolved (2026-12-02, Andrej):** the ok mark: as implemented (B, merge into colorectal). Nothing changed: the definition already ships the 32 classes.

   [^c1]: **TP-7** (Must): when the definition builds the target itself, use an established convention and test each candidate. **USE-5** (Must): predict what the actor would act on, at the resolution they act on it.

3. **Split by patient, with the optimism stated?**

   * **Problem:**
     - Each of the 695 tissue source sites sent one cancer type, and the site shows in the profile (two sites of one type apart at median ROC AUC 0.73).
     - Holding out whole sites raises a linear model's log loss from 0.144 to 0.195 and from 0.137 to 0.233 (two seeds).
     - A split by site is unworkable: one site holds the whole leukaemia class and 71 of the 78 adrenocortical carcinomas.
   * **Effect on the task:** models are ranked on new patients of known sites; the scores are optimistic for a lab whose samples come from hospitals not in the training data, as the splits comment states.
   * **Consistency:** as `sarcoma_methylation_classification` (2026-10-22); the same call is open as `treehouse_pediatric_tumor_type` issue 1, and the panel made the same call on `cns_tumor_methylation_classification` without a curator issue: decide them alike[^s1].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | IID by patient | 3 x 3 folds stratified on the type; the site and plate costs in the splits comment | every class trained and tested; matches the sarcoma call | optimistic for a new hospital |
     | B | Grouped by site (implemented) | hold out whole sites, the leukaemia split by patient | stands for a new hospital | the leukaemia (one site) still has to be split by patient; a fold trains on 7 of the 78 adrenocortical carcinomas |

   * **Recommendation:** B (changed 2026-12-02, answer below), with the leukaemia split by patient unless issue 1 B removes it. **Decision:** A or B?

   **Notes for the AI:** on B, a site group column from the aliquot barcode (characters 6-7), kept as the group and never as a feature; re-run the group and task probes.

   **Andrej (2026-12-02, discuss):** This looks like another hint at the data being not ideal. Would the use case predict new sites?
   **Answer (AI, 2026-12-02):** Yes: the use case, a cancer of unknown primary typed from its expression, meets tumours from hospitals and laboratories the data does not hold, which issue 6 b now declares; a site-grouped split is workable here, costing a linear model 20% in log loss (0.197 to 0.237) and leaving every class in every training fold.
     - The earlier "unworkable" was too strong: only the leukaemia (one site) cannot be grouped, and it is split by patient as option B says; the adrenocortical carcinomas (71 of 78 at one site) train on 7 in the one fold that holds that site out. Every other class spans at least 4 sites (chromophobe kidney 4, uveal melanoma 6, lymphoma 8, bile duct 9); 695 sites in all, 159 of them with one patient.
     - Site-grouped folds (stratified group 3-fold, the site from aliquot barcode characters 6-7, the leukaemia grouped by patient) against the shipped patient folds, the same models, two seeds:

       | Model | Split | Log loss (seed 0 / 1) | Accuracy (seed 0 / 1) | Macro ROC AUC | Classes absent from a training fold | Fewest training rows of a class tested |
       |---|---|---|---|---|---|---|
       | linear (PCA of 5,000 genes) | patient | 0.200 / 0.195 | 96.2% / 96.3% | 0.999 | 0 | 22 (bile duct) |
       | linear | site | 0.237 / 0.237 | 95.7% / 95.5% | 0.998 | 0 | 7 (adrenocortical, one fold) |
       | LightGBM (2,000 genes) | patient | 0.150 / 0.149 | 97.1% / 97.0% | 0.998 | 0 | 22 |
       | LightGBM | site | 0.219 / 0.203 | 96.2% / 96.4% | 0.996 | 0 | 7 |

     - Under the site split the oesophageal recall falls from 0.82 to 0.75 and the stomach recall from 0.92 to 0.86 (linear), the largest drops of any class; the ranking of the two model families is unchanged.
     - What it still leaves: the sequencing centre cannot be held out (issue 1), so a site split is the closest split, not a new laboratory.
     - Dependency on issue 6: 6 b declared the forced random leaf with a group basis because the sites failed the enough-groups check. This measurement says they pass it once the leukaemia is split by patient or dropped: every test fold holds whole sites with every class present. B therefore moves the definition from the forced random leaf to the place leaf with whole groups held out (`UnseenGroup`), and the group basis of 6 b gives way to a site group column; the folds of A stay valid under 6 b until B is decided.
     - If issue 1 goes to B, the leukaemia leaves and the site split needs no exception at all.

   **Andrej (2026-12-03, change):** Option B: Grouped by site.

   **Resolved (2026-12-03, Andrej):** change, option B (grouped by site). dataset.py: a group column `site_group` (the tissue source site from aliquot barcode characters 6-7; the leukaemia's 151 patients, all from one site, each a group of their own; never a feature) with `Grouping` (one label per group), `split_leaf = "L-PLACE.groups"` with an `UnseenGroup` time basis that names the sequencing laboratory as untested, and issue 6's `GroupBasis` removed; the split text of the task summary, `fit_reason`, the site and plate bullet of the curation notes, the splits comment and a new decision table of sites per class are rewritten. The folds: 10 repeats x 3 folds over 845 groups (before: 3 x 3 over patients); no test site but the leukaemia's is in training, every class is in every training side, the adrenocortical carcinomas train on 3 to 7 tumours in the fold that holds their large site out (the bile-duct cancers on as few as 7), and 89 to 100% of a fold's test tumours still share a plate with training. On the first repeat log loss rises from 0.194 to 0.241 (linear) and from 0.150 to 0.290 (LightGBM). `dataset check`: 0 errors, 0 warnings. Task probe (10,000 random genes, 5 of the 30 splits): log loss LightGBM 0.277, linear 0.306, random forest 0.521, dummy 3.339; LightGBM beats the dummy on every split, 0.073 ahead of the random forest (paired SE 0.018). Its few-minority flag comes from the site split itself: a test fold can hold 1 adrenocortical carcinoma (the other 77, the large site among them, train) and 4 bile-duct cancers; it follows from holding the sites out and is proposed for acceptance with this decision. Leak probe (10,000 random genes, 3 splits): no test row has an exact copy in training, the best single gene reaches macro ROC AUC 0.79, the 1-NN label agreement is 0.85 against 0.05 by chance; the number format alone scores 0.993, which is the zero / non-zero pattern of the genes (an indicator of 2,000 random genes alone 0.998), since every file writes the TPM with four decimals alike at every centre (noted in the curation notes). Group probe (2,000 random genes, first repeat, no permutation test): LightGBM macro ROC AUC 0.998 on random folds against 0.997 on the site folds, every family 0.94 to 1.00 across sites; ROC AUC saturates here, and the site split's cost shows in log loss (above), as the site's mark in the profile does (two sites of one type apart at a median ROC AUC of 0.73).

   [^s1]: **SPLIT-29** (Must): an IID split is wrong when many rows share an entity that new data would not have and the entity carries the label. **SPLIT-30** (Must): re-split only when the context says the rows share an entity new data would not have, or the evidence is very strong.

4. **Drop the samples both quality flags of the source exclude?**

   * **Problem:**
     - The PanCanAtlas marks 183 primary files `Do_not_use` and its working groups' pathology review excluded 221 more (73 prostate samples with degraded RNA, 39 lung tumours without a clear histology, sarcomas of another type).
     - Their label or their RNA is in doubt by the source's own review.
   * **Effect on the task:** 398 patients leave; the shipped labels are the ones the source trusted.
   * **Consistency:** follows using a source's own list of bad rows[^q1].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Drop both flags (implemented) | 404 files out | labels and RNA the source trusts | 398 fewer patients |
     | B | Drop only `Do_not_use` | keeps the 221 pathology exclusions | more rows | labels in doubt by the source's review |

   * **Recommendation:** A. **Decision:** A or B?

   **Resolved (2026-12-02, Andrej):** the ok mark: as implemented (A, drop both quality flags). Nothing changed: the definition already drops the 404 flagged files.

   [^q1]: **CLEAN-1** (Should): clean to the state an expert would ship, adopting the data owners' published list of bad rows. **CLEAN-11** (Should): a row leaves only when it is no task row or a copy.

5. **Mark the record `Selection Bias`, as its rows are confirmed primary tumours while the use case types metastases of unknown primary?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules (the use-case rule amended on 2026-11-11, the field check of a score), decided alike with the same issue opened today for `sarcoma_methylation_classification`; nobody raised it before.
   * **Problem:**
     - Every row is an untreated primary tumour taken from the organ that names its class, and the rows the source's pathology review found unclear are dropped (issue 4), while the use case is a metastasis whose origin no one could find.
     - `fit_reason` names the stand-in, but the record carries no `Selection Bias`, which the selection rule gives for "only typical or confirmed cases" and which `sarcoma` and `lung_adenocarcinoma_metastasis` carry for the same gap[^sb5].
     - Under the amended use-case rule a primary's organ is settled before its profile is taken, the ground on which `lung_cancer` was retired, so the stand-in deserves an explicit call[^use5].
   * **Background:** the GDC sample-type filter drops the 394 metastatic files, 368 of them melanomas (SKCM keeps 103 primaries); 221 more files leave on the working groups' pathology exclusions, 39 of them lung tumours without a clear histology. TCGA also accepted a tumour only with a high tumour content (its biospecimen criteria), so the shipped profiles are cleaner than a biopsy of a metastasis.
   * **Effect on the task:** none on the data; the scores hold for typical primaries of known sites, and the gap to a metastasis of unknown primary is the selection.
   * **Experiments:** today's task probe (10,000 of the 58,383 genes, 5 of 9 splits) against what the field reports for TCGA-trained tissue-of-origin classifiers ([CUP-AI-Dx, Zhao et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7553237)):

     | Measure | Value | Source |
     |---|---|---|
     | Log loss, LightGBM / linear / random forest / class shares | 0.167 / 0.252 / 0.442 / 3.204 | task probe |
     | Macro ROC AUC, LightGBM | 0.998 (`solved` flag) | task probe |
     | Top-1 accuracy on TCGA primaries, cross-validation / held-out test | 98.5% / 96.7% | CUP-AI-Dx |
     | Top-1 accuracy on two independent clinical series | 87.0% / 72.5% | CUP-AI-Dx |

   * **Unknown:** our top-1 accuracy was not computed (the probe reports log loss and ROC AUC), so the match with the field's figure on primaries is read from the macro ROC AUC only.
   * **Consistency:** `lung_adenocarcinoma_metastasis` was kept (2026-11-11) because its actor's tool is an expression tissue-of-origin test, the tool this task stands for, and tools of that kind are trained on primaries of known origin; `lung_cancer` (retired 2026-11-10) had no such use, its histology being read from the slide that settles it. `ljubljana_primary_tumor` (kept, approximate) is the other tissue-of-origin task.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Approximate fit, no marker (implemented until 2026-12-02) | `fit_reason` names the stand-in; no marker | no change | misses a concern `sarcoma` and `lung_adenocarcinoma_metastasis` mark; the field's numbers are in no note |
     | b | Add `Selection Bias` (implemented) | the marker, an Assessment line with the field's figures and the filter's counts, a clause in `fit_reason` on confirmed, high-content primaries | follows both precedents; names the gap the field measures (97% on primaries, 73-87% clinically) | none found |
     | c | Retire like `lung_cancer` | `No (Retired)`, `No Good Target / Scientific Discovery` | no task scored on labels the organ already settles | tissue-of-origin tests are built this way and the curation keeps one (`lung_adenocarcinoma_metastasis`); loses the largest many-class expression task |
     | d | Add the metastases as rows | the 394 metastatic files join, one profile per patient | rows nearer the use case | 368 of the 394 are melanomas, so the specimen (lymph node, skin) would mark one class |

   * **Recommendation:** b; the selection is a concern flag that leaves the verdict, option c would treat the tool the use case names like a cross-check of the slide, and option d would add a class-specific route. **Decision:** a, b, c or d (decide alike with `sarcoma_methylation_classification`)?

   **Notes for the AI:** on b, add `Selection Bias` to `decision_markers`, an Assessment line (394 metastatic files dropped, 368 melanomas; 221 pathology exclusions; the CUP-AI-Dx figures with the link), a clause in `fit_reason` ("the rows are untreated primaries of high tumour content whose type the source's pathology review confirmed; tissue-of-origin classifiers trained on them reach about 97% on TCGA primaries and 73-87% in clinical series"), a CC line and `Andrej` in `checked_by`; re-run `dataset check`. On c, `No (Retired)` with the marker and a CC line, `v2_path` cleared, the folder removed. On d, widen `PRIMARY_SAMPLE_TYPES` to the metastatic types, keep one file per patient (primary first), re-run `dataset check` and the leak and task probes, and add the specimen route to the `Class-dependent Recording` notes.

   **Resolved (2026-12-02, Andrej):** change, option b (add `Selection Bias`). Record: `Selection Bias` in `decision_markers`, an Assessment line with the filter's counts and the field's figures, a CC line. dataset.py: a clause in `fit_reason` on confirmed, high-content primaries and the field's 97% against 73-87%, and a sentence in the rows bullet of the curation notes.

   [^sb5]: **Selection bias** (selection.md, Patterns): rows not drawn from the population the use case predicts for,
     such as only typical or confirmed cases (`sarcoma`), are marked `Selection Bias`; the verdict is usually still
     `Yes`, the gap is named in `fit_reason`, and a selection alone never makes the fit None.
   [^use5]: **USE-1** (Must; amended 2026-11-11): a label read from the same specimen the features measure and settled
     before them leaves only a cross-check; a label found by a separate work-up is ground truth, also for a retrospective
     series of resolved cases; `lung_adenocarcinoma_metastasis` kept with an expression tissue-of-origin test as the
     actor's tool. **TP-11** (Must): check the score against what the field reports; a gap from selected rows is
     explained by the selection, and a score in line with the field needs nothing more.

6. **Declare the split's basis as a new patient at the TCGA sites, or as a tumour from a hospital and laboratory the data does not hold?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's split decision tree; the port onto main declared the first answer with no curator words, and `sarcoma_methylation_classification` has the same question open from its port.
   * **Problem:**
     - The definition declares the random leaf for a new item of the kinds the data holds, while its own time-basis text and splits comment say the use case (a biopsy of any hospital, sequenced in a clinical laboratory) meets hospitals and laboratories the data does not hold[^leaf6].
     - On that reading the tree takes the place step, where the sites fail the enough-groups check (the leukaemia comes from one site, 71 of 78 adrenocortical carcinomas from another) and each patient has one row, so it ends at a random split forced from a group, with a group basis naming site and sequencing centre[^place6].
   * **Effect on the task:** none on the rows or the folds; the README and the data tags say either that the type is fixed and other places are untested, or that the split is random although the use case holds out a place (`ForcedIIDFromGrouped`).
   * **Consistency:** `sarcoma` and `lung_adenocarcinoma_metastasis` declare the first; `pheochromocytoma_paraganglioma_metastasis` and `deafness_gene_carrier_hearing_loss` reach the forced place leaf. Issue 3's option B (sites held out, the leukaemia by patient) would be a departure from either leaf.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | A new patient's tumour (implemented until 2026-12-02) | `Timeless` on the random leaf; other hospitals and laboratories named as untested | same as `sarcoma`; matches issue 3's "a lab types the tumours of new patients" | the declared basis is not the use case the definition writes |
     | b | A tumour from another hospital and laboratory (implemented) | `Timeless` plus a group basis on the tissue source site and the sequencing centre, the forced place leaf | the tag tells a reader the use case asks for more than the split tests, as the splits comment already says | departs from `sarcoma` unless it moves too |

   * **Recommendation:** b, decided with issue 3 and with `sarcoma_methylation_classification` issue 6: here the use case names a cancer of unknown primary, which by its nature comes from outside the 695 sites and the two sequencing centres. **Decision:** a or b?

   **Notes for the AI:** on b, set `split_leaf = "L-PLACE.random"`, keep the `Timeless` time basis and add `group_basis = GroupBasis(...)` (imported from `data_foundry.definition`) naming the tissue source site (695 sites, one type each) and the sequencing centre, why they cannot be held out (the leukaemia's one site, 71 of 78 adrenocortical carcinomas at one site, four classes at one centre) and the overlap left (every test patient's site and centre are in training); re-run `dataset check` and the split tests.

   **Resolved (2026-12-02, Andrej):** change, option b (a tumour from another hospital and laboratory). dataset.py: `split_leaf = "L-PLACE.random"`, the `Timeless` time basis kept, a `GroupBasis` on the tissue source site and the sequencing centre (why neither can be held out with every class present, and the overlap left), the `split` text of the task summary and the splits comment rewritten; the folds are unchanged. This basis names sites as the group the use case holds out, which is what issue 3's option B tests; issue 3 stays open.

   **Note (AI, 2026-12-03):** issue 3's option B holds the sites out, so the definition now reaches the place leaf with whole groups held out (`UnseenGroup`) instead of the forced random leaf of b; the declared basis of b, a tumour from another hospital and laboratory, stands, the `GroupBasis` is removed, and the time basis names the laboratory as the part the split leaves untested.

   [^leaf6]: **SPLIT-36** (the split decision tree, walked from the collection type) and **SPLIT-34** (banked tumour
     specimens profiled by a laboratory are experimental results); the tree's first question for them is what the
     model meets in use: a new item of the kinds held, or another laboratory, site or instrument.
   [^place6]: **SPLIT-35**: when the use case holds out a group the split cannot hold out, the split is random with
     `ForcedIIDFromGrouped` and a group basis that names the group and the overlap left; the enough-groups check counts
     places as one when a test fold cannot hold whole groups with every class present.

7. **Drop the glioblastomas, since none of them went through the sequencing route of the lower-grade gliomas?**

   * **Raised (AI, 2026-12-03):** in the check of the 28 shipped types for class-dependent recording that Andrej asked for after issue 1 B.
   * **Problem:**
     - A logistic-regression signature for "not the standard route", learned on the other 26 types with neither glioma in training, tells the Broad glioblastomas from the lower-grade gliomas at ROC AUC 0.9998 and the total-RNA glioblastomas at 0.996, while none of 10 random site halves posing as the route reaches that far.
     - No glioblastoma went through UNC's poly-A route (Broad 76 bp paired-end 155, UNC's 2024 total-RNA re-sequencing 128, 1 other), while 512 of the 514 lower-grade gliomas did, at 48 bp paired-end.
     - Models use the route: trained without the Broad glioblastomas, both models call 150 of the 155 lower-grade glioma, against 9 (linear) and 24 (LightGBM) when the same number of random glioblastomas leave training.
   * **Effect on the task:** the glioblastoma against lower-grade glioma call, the hard neighbour pair of both classes, is scored partly on the route. The earlier test in issue 1 (no total-RNA tumour of another type called glioblastoma) only asked whether the route pulls other types towards glioblastoma; it did not ask whether the glioblastomas are recognised by their route, so it was too lenient.
   * **Experiments:** cross-class test: the route signature learned in the other types, applied to one glioblastoma route against the lower-grade gliomas; placebo: random halves of the sites posing as the route, 10 draws. Model-use test, on the 28-type site folds: training without one route's glioblastomas (A) against removing the same number of random glioblastomas (B), the same test rows; linear model on PCA of the 5,000 most variable genes, LightGBM on 2,000 genes (baseline log loss 0.244 / 0.297).

     | Test | Measure | Value |
     |---|---|---|
     | cross-class, Broad glioblastomas vs lower-grade gliomas | ROC AUC (placebo median, placebos as extreme) | 0.9998 (0.49, 0 of 10) |
     | cross-class, total-RNA glioblastomas vs lower-grade gliomas | ROC AUC (placebo median, placebos as extreme) | 0.996 (0.58, 0 of 10) |
     | model use, Broad glioblastomas (155) | recall A / B, linear and LightGBM | 0.006 / 0.93 and 0.000 / 0.81 |
     | model use, Broad glioblastomas | called lower-grade glioma A / B, linear and LightGBM | 150 / 9 and 150 / 24 |
     | model use, Broad glioblastomas | class log loss A / B, linear and LightGBM | 8.17 / 0.27 and 13.8 / 0.69 |
     | model use, total-RNA glioblastomas (128) | recall A / B, linear and LightGBM | 0.70 / 0.98 and 0.32 / 0.98 |
     | model use, total-RNA glioblastomas | called lower-grade glioma A / B, linear and LightGBM | 33 / 1 and 83 / 1 |

   * **Consistency:** issue 1 B dropped four types whose every tumour came by a route no other type took, once models were shown to recognise it across classes; the glioblastomas meet the same two facts[^g7].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep with a note | the route bullet of the curation notes and the `Class-dependent Recording` marker stay | keeps 284 rows and the glioblastoma class | the route is recognised across classes and the models use it for the glioma pair |
     | b | Drop only the Broad glioblastomas | 155 rows out, 129 glioblastomas stay | keeps the class | does not fix it: the total-RNA glioblastomas are off the lower-grade gliomas' route too (ROC AUC 0.996; recall 0.70 / 0.32 without them in training) |
     | c | Drop the glioblastomas (implemented) | 27 types, 8,312 rows | no shipped type has a route of its own; the same call as issue 1 B | loses the class and the glioma grade call, which changes treatment |
     | d | Merge the two gliomas into one glioma class | 27 classes, 8,596 rows | keeps every row; the route no longer separates two classes | the grade distinction is lost; the route still marks a part of the merged class against every other type |

   * **Recommendation:** c, the call issue 1 B made for the same facts; d if a glioma class is wanted. **Decision:** a, b, c or d?

   **Notes for the AI:** on b, drop the glioblastoma files from the Broad Institute (analysis centre code 01 of the aliquot barcode) in `selected_files`, and rewrite the route bullet and the centre table. On c, add `GBM` to the projects dropped in `selected_files` (a second tuple next to `BCGSC_ONLY`, with its reason), update `task_summary` (27 classes, 8,312 rows), the route bullet (now: no shipped type has a route of its own), the target bullet (one glioma type), the drop bullet, the first decision table and the centre table, the splits comment and the site count; recount the all-zero genes; re-run `dataset check` and the task probe; remove the `Class-dependent Recording` marker unless issue 8 or 10 keeps a recording note under it. On d, map `GBM` and `LGG` to one "Glioma" class in `CANCER_TYPES`, update the class count and the texts as for c, keep the route bullet, re-run `dataset check` and the task probe. On a, nothing in the code; the route bullet gains the cross-class and model-use numbers.

   **Andrej (2026-12-07, chat):** drop the glioblastomas, as 1 B did.

   **Resolved (2026-12-07, Andrej):** change in chat, option c (drop the glioblastomas). dataset.py: `GBM` in a second tuple `OWN_ROUTE` next to `BCGSC_ONLY`, with its reason, dropped in `selected_files` after the one-file-per-patient step (284 tumours: Broad 155, total-RNA 128, other 1); with issue 8 c, 27 classes and 7,846 rows ship over 618 sites, 58,314 genes (31 more genes are zero in every remaining tumour). The task summary (question, row, changes, `fit_reason`), the time basis, the grouping text, the curation notes (a drop bullet; the route bullet rewritten: no shipped type has a sequencing route of its own, the read layouts that still differ by class named with issues 9 and 10; the target bullet: one glioma type; the gene, site and plate counts), the splits comment and the decision tables (a drop row in the first table, the glioblastoma row of the centre table now "no (dropped)") are rewritten. The `Class-dependent Recording` marker stays for now: issues 9 and 10, still open, are about recording marks that remain in shipped classes (the single-end endometrial and colorectal runs, the breast and lung squamous 50 bp runs, the plates); whether it stays is decided with them. (2026-12-09: issues 9 and 10 decided a, kept with a note, so the marker stays.)
     - Classes whose count changed (issues 7 and 8 together); every other class is unchanged:

       | Class | Before | After |
       |---|---|---|
       | Glioblastoma Multiforme | 284 | 0 (class dropped) |
       | Kidney Renal Clear Cell Carcinoma | 515 | 62 |
       | Kidney Renal Papillary Cell Carcinoma | 279 | 266 |

     - The folds (the same protocol: 20 repeats x 3 folds over the sites, stratified on the type, now 618 sites):

       | Measure | Value |
       |---|---|
       | test sites / test tumours a fold | 206 / 2,041 to 3,135 |
       | training tumours a fold | 4,711 to 5,805 |
       | test sites also in training | 0 |
       | classes in every training and every test side | 27 of 27 |
       | fewest training tumours of a class | 3 (adrenocortical, the fold that holds its large site out); bile duct 9; clear-cell kidney 27 to 53 |
       | fewest test tumours of a class | 1 (adrenocortical) |
       | test tumours sharing a plate with training | 92% to 100% |

     - `dataset check`: 0 errors, 0 warnings. Task probe (10,000 random genes, 5 of the 60 splits) and leak probe (10,000 random genes, 3 splits):

       | Probe | Measure | 28 types (2026-12-03) | 27 types |
       |---|---|---|---|
       | task | log loss LightGBM / linear / random forest / dummy | 0.277 / 0.258 / 0.506 / 3.177 | 0.229 / 0.264 / 0.516 / 3.114 |
       | task | best family; beats the dummy on | linear; 5 of 5 splits | LightGBM; 5 of 5 splits |
       | task | best family ahead of the random forest (paired SE) | 0.078 (0.007) | 0.093 (0.006) |
       | task | flags | solved, few_minority | solved, few_minority (a test fold can hold 1 adrenocortical, 3 bile-duct, 3 uveal melanoma tumours) |
       | leak | test rows with an exact copy in training | 0% | 0% |
       | leak | all genes / best single gene, macro ROC AUC | 0.996 / 0.79 | 0.989 / 0.80 |
       | leak | number format alone (the zero / non-zero pattern) | 0.994 | 0.991 |
       | leak | 1-NN label agreement (chance) | 0.83 (0.06) | 0.84 (0.06) |

       The few-minority flag follows from holding the sites out, as accepted with issue 3; the solved flag is the saturated ROC AUC, while log loss still spreads the families.


   [^g7]: **LEAK-39** (Must): rows of one class recorded through a separate route are dropped when models recognise them and the route cannot be aligned. **LEAK-13** (Must): class-specific recording conventions are harmonised; first measure how much the fix removes.

8. **Drop the clear-cell kidney tumours of the 2011 50 bp runs?**

   * **Raised (AI, 2026-12-03):** in the same check (issue 7).
   * **Problem:**
     - A signature for the 50 bp runs learned outside the kidney separates the clear-cell kidney tumours from the papillary and chromophobe ones at ROC AUC 0.94 (10 random site halves: median 0.40, none as far), since 453 of the 515 clear-cell tumours came from those runs against 13 of the 279 papillary and none of the 65 chromophobe tumours.
     - Models use it: trained without the 453 clear-cell tumours of those runs, the models call them papillary 73 (linear) and 88 (LightGBM) times, against 29 and 62 when the same number of random clear-cell tumours leave training.
     - In the shipped folds the 13 papillary tumours of those runs are misclassified at 31% (linear, 4 called clear-cell), against 7% of the papillary tumours at 48 bp.
   * **Effect on the task:** the clear-cell against papillary call is scored partly on the run batch; a papillary tumour sequenced like most clear-cell tumours is pulled towards clear-cell.
   * **Experiments:** the designs of issue 7 (cross-class signature with 10 placebo draws; training without the 50 bp clear-cell tumours (A) against removing the same number of random clear-cell tumours (B), the same test rows; the 28-type site folds).

     | Test | Measure | Value |
     |---|---|---|
     | within the clear-cell tumours, 50 bp against 48 bp, sites grouped | ROC AUC | 0.95 |
     | cross-class, 50 bp signature learned in breast, lung, head-and-neck and liver tumours: clear-cell vs papillary and chromophobe | ROC AUC (placebo median, placebos as extreme) | 0.94 (0.40, 0 of 10) |
     | cross-class, the same with a signature of the early portion era | ROC AUC (placebo median, placebos as extreme) | 0.89 (0.28, 0 of 10) |
     | model use, 50 bp clear-cell tumours (453) | recall A / B, linear and LightGBM | 0.79 / 0.90 and 0.76 / 0.81 |
     | model use | called papillary A / B, linear and LightGBM | 73 / 29 and 88 / 62 |
     | model use | class log loss A / B, linear and LightGBM | 1.18 / 0.64 and 1.31 / 1.10 |
     | shipped folds, papillary tumours at 50 bp (13) / at 48 bp (266) | error rate, linear and LightGBM | 31% / 7% and 8% / 4% |

   * **Consistency:** the mechanism is shown (recognised across classes and used by models), so it is the case of issue 7 and issue 1 B, but on part of a class rather than a whole one; the remedy that removes it keeps the class[^k8].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep with a note | a run-batch sentence in the curation notes | keeps 453 rows | a shown and used recording mark on a hard neighbour pair |
     | b | Drop the 453 clear-cell tumours of the 50 bp runs | 62 clear-cell tumours stay | the clear-cell class no longer comes mostly from one run batch | 88% of the class leaves; the 13 papillary tumours of those runs stay, still pulled towards clear-cell |
     | c | b plus the 13 papillary tumours of the 50 bp runs (implemented) | 466 rows out; the three kidney types share one run era | removes the mechanism from the kidney pair in both directions | 88% of the clear-cell class leaves (62 stay, at 48 bp and 45 bp) |

   * **Recommendation:** c: the mechanism is shown and used, and c is the option that removes it from both sides of the pair; its cost is the 453 clear-cell tumours. **Decision:** c.

   **Notes for the AI:** the read length is not in the barcode: it comes from the GDC read-group metadata of each file, which `_load_raw` does not fetch yet. On b or c, fetch the read groups (or fix the dropped aliquots as a list in the definition, with their source), drop the clear-cell files with 50 bp reads (on c also the papillary ones) in `selected_files`, add a drop bullet and a row of the first decision table, update the row counts, the class counts and `task_summary`, re-run `dataset check` and the task probe, and re-run the within-kidney test of this issue on the result. On a, a sentence in the route bullet with this issue's numbers.

   **Andrej (2026-12-07, chat):** drop the 2011 clear-cell kidney tumours (the leak is shown).

   **Resolved (2026-12-07, Andrej):** change in chat, option c (b plus the 13 papillary tumours of the 50 bp runs). Option c is read from his words, which quote the summary of the recommendation (c: the clear-cell tumours of the 50 bp runs together with the 13 papillary tumours of those runs); if he meant the clear-cell tumours only (b), the 13 papillary tumours come back by removing `KIRP` from `RUN_50BP_TYPES`. dataset.py: the read length is fetched from the source, not fixed as a list: a fourth download step lists the read groups of the 11,505 TCGA RNA-seq alignments on the GDC API (open metadata, listed on 2026-12-07), `_load_raw` reads one length per aliquot from it (`read_lengths`), and `kidney_50bp` drops the clear-cell and papillary tumours with 50 bp reads in `selected_files`, after the one-file-per-patient step. The fetch keeps the step reproducible and checkable at the source; a list would only freeze the result. The dropped set is the measured one: the same 466 aliquots (453 clear-cell, 13 papillary, all from 2011 runs) as the read groups this issue's tests used. Also a drop bullet in the curation notes, a row of the first decision table, a new decision table of the kidney types by read length, and the counts (issue 7's turn). 62 clear-cell tumours ship (54 at 48 bp, 7 at 45 bp, 1 at 76 bp).
     - This issue's tests re-run on the 27 types (the first repeat of the new site folds; the 28-type column is the first repeat of the old folds restricted to the same kidney rows; the within-class 50 bp test has no 50 bp kidney rows left to run on):

       | Test | Measure | 28 types | 27 types |
       |---|---|---|---|
       | cross-class, 50 bp signature learned in breast, lung, head-and-neck and liver tumours: clear-cell vs papillary and chromophobe | ROC AUC (placebo median, placebos as extreme, of 10) | 0.94 (0.40, 0) | 0.58 (0.43, 8) |
       | papillary tumours (266) called clear-cell | count, linear / LightGBM | 13 / 8 | 7 / 3 |
       | chromophobe tumours (65) called clear-cell | count, linear / LightGBM | 12 / 8 | 0 / 0 |
       | papillary / chromophobe recall | linear; LightGBM | 0.93 / 0.77; 0.96 / 0.83 | 0.95 / 0.91; 0.97 / 0.92 |
       | the 62 clear-cell tumours kept: recall | linear / LightGBM | 0.89 / 0.90 | 0.89 / 0.74 |
       | the 62 clear-cell tumours kept: called papillary | count, linear / LightGBM | 6 / 5 | 6 / 14 |
       | log loss over the 7,846 shipped rows | linear / LightGBM | 0.243 / 0.302 | 0.210 / 0.238 |

     - Reading: the 50 bp signature no longer tells the kidney types apart (0.58, inside the placebo spread), and the papillary and chromophobe tumours are no longer pulled towards clear-cell. The cost is the clear-cell class itself: 62 tumours, 27 to 53 in a training side, and LightGBM calls 14 of them papillary (class log loss 1.37 against 0.73 before), a small-class effect of option c's 88% cut, not a recording mark. The lower log loss over all rows also reflects the glioma pair leaving (issue 7).

   **Andrej (2026-12-09, chat):** all as suggested (c, confirmed).
     - The reading of c in the Resolved line of 2026-12-07 (the clear-cell and the papillary tumours of the 50 bp runs, not b) is confirmed; nothing changes.

   [^k8]: **LEAK-13** (Must): class-specific recording conventions are harmonised; first measure how much the fix removes. **LEAK-39** (Must): rows of one class recorded through a separate route are dropped when models recognise them and the route cannot be aligned.

9. **Keep the endometrial and colorectal tumours sequenced single-end?**

   * **Raised (AI, 2026-12-03):** in the same check (issue 7).
   * **Problem:**
     - 355 of the 528 endometrial and 248 of the 597 colorectal tumours were sequenced 76 bp single-end, and no tumour of another type was.
     - The route is recognised across classes: within either class single-end and paired-end separate at ROC AUC 1.00, and a signature learned in the colorectal tumours separates the endometrial tumours from the carcinosarcomas at 0.92 and from the cervical tumours at 0.86 (0 of 10 placebos as far).
     - Models use it only a little: without the single-end tumours of one class in training, that class's recall falls by 0.01 to 0.04, and the colorectal tumours then lost go to the endometrial class, the other single-end type.
   * **Effect on the task:** the two single-end classes are not neighbours by tissue, so the route moves errors between them (and not among their real neighbours) when a model is short of a class's single-end rows; the size of that shift is the model-use row below.
   * **Experiments:** the designs of issue 7.

     | Test | Measure | Value |
     |---|---|---|
     | within endometrial / colorectal, single-end against paired-end, sites grouped | ROC AUC | 1.00 / 1.00 |
     | cross-class, colorectal-learned signature: endometrial vs carcinosarcoma / vs cervical | ROC AUC (placebos as extreme) | 0.92 / 0.86 (0 of 10 each) |
     | model use, single-end endometrial (355) | recall A / B, linear and LightGBM | 0.96 / 0.98 and 0.955 / 0.966 |
     | model use, single-end colorectal (248) | recall A / B, linear and LightGBM | 0.952 / 0.996 and 0.980 / 0.992 |
     | model use, single-end colorectal | called endometrial A / B, linear and LightGBM | 10 / 0 and 5 / 1 |

   * **Consistency:** recognised across classes like issues 7 and 8, but the route is shared by two classes that are not each other's neighbours, and the model use is small[^e9].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep with a note (implemented) | a sentence in the curation notes: errors follow the route to the other single-end class | keeps 603 rows; the route touches no neighbour pair | a recognised recording mark stays in two classes |
     | b | Drop the 603 single-end tumours | 173 endometrial and 349 colorectal tumours stay | no route shared by only two classes | 67% of the endometrial and 42% of the colorectal tumours leave for a mark models barely use |

   * **Recommendation:** a: the route is recognised, but it sits in two classes that are no tissue neighbours, and removing it from training costs 0.01 to 0.04 of recall. **Decision:** a.

   **Notes for the AI:** on a, add the sentence and this issue's numbers to the route bullet of the curation notes. On b, the read layout comes from the GDC read-group metadata (as issue 8); drop the single-end files in `selected_files`, add a drop bullet and a decision-table row, update the counts and `task_summary`, re-run `dataset check` and the task probe.

   **Note (AI, 2026-12-09):** under the route rule set on 2026-12-09 (kept with the marker when no shortcut is measured, removed when models use it, a small shortcut the curator's call per dataset), the single-end route is a small shortcut: the route is recognised across classes, and without one class's single-end rows in training its recall falls by 0.01 to 0.04, the lost colorectal tumours going to the endometrial class. It is a call for this dataset. **Recommendation:** a (keep with the note): the two classes are no tissue neighbours, and dropping the route takes 67% of the endometrial and 42% of the colorectal tumours. **Decision:** a.

   **Andrej (2026-12-09, chat):** all as suggested (a).

   **Resolved (2026-12-09, Andrej):** a (keep the single-end endometrial and colorectal tumours, with a note). dataset.py: no code change; the route bullet of the curation notes gains the sentence with this issue's numbers (355 of 528 endometrial and 248 of 597 colorectal tumours single-end, no other type; recognised across classes, ROC AUC 0.92 / 0.86; recall falls by 0.01 to 0.04 without a class's single-end rows in training, the lost colorectal tumours going to the endometrial class) and the reason. Reason: the route is TCGA-wide (central sequencing), so the site split cannot catch it; models use it little and not between neighbouring classes; it is kept like the 50 bp lung squamous and breast batches (issue 10), with the marker; dropping it costs 603 rows (67% of the endometrial, 42% of the colorectal tumours). Record: the `Class-dependent Recording` marker stays, a CC line.

   [^e9]: **LEAK-13** (Must): class-specific recording conventions are harmonised; first measure how much the fix removes.

10. **Keep the plates and the other 50 bp batches (lung squamous, breast) with a note?**

    * **Raised (AI, 2026-12-03):** in the same check (issue 7).
    * **Problem:**
      - Plates show in the profile and 120 of the 209 plates hold one type, but the type model's errors do not follow plates: 9.4% (linear) and 8.7% (LightGBM) of errors go to a class that trains on the test row's plate, against 8.6% and 7.5% with plates permuted (p 0.31 and 0.27).
      - Removing the training rows that share a test row's plate (matched rows, classes kept) raises log loss only from 0.233 to 0.249 (linear) and from 0.170 to 0.187 (LightGBM).
      - The 50 bp batches of the lung squamous and breast tumours are recognisable within the class (ROC AUC 0.98 and 0.99), but training without them moves their recall by at most 0.03, in either direction.
    * **Effect on the task:** the plates and these two batches are recording marks the models can see, but no measurement shows the type call using them; the scores carry a small plate share (about 0.016 of log loss).
    * **Experiments:** plate pairs within one type and site (logistic regression, 3-fold); cross-type transfer of a plate signature; for the classes held on one plate, a signature learned from the plate's other types ranks the class against its neighbours (20 placebo draws); the model-use design of issue 7.

      | Test | Measure | Value |
      |---|---|---|
      | plate pairs within one type and site (153) | ROC AUC median (middle half); placebo median | 0.81 (0.69 to 0.91); 0.55 |
      | plate signature carried to another type (80 pairs) | ROC AUC median | 0.70 |
      | classes held on one plate: mesothelioma / uveal melanoma / carcinosarcoma / bile duct | ROC AUC (placebos as extreme, of 20) | 0.92 (0) / 0.85 (3) / 0.72 (3) / 0.63 (11, null) |
      | classes held on one plate with no other type on it | testable | adrenocortical, chromophobe kidney, thymoma, pheochromocytoma: no |
      | training rows of the test row's plate removed, 7,751 matched rows | log loss with / without them, linear; LightGBM | 0.233 / 0.249; 0.170 / 0.187 |
      | errors into a class training on the row's plate | share, linear / LightGBM (permutation median, p) | 9.4% (8.6%, 0.31) / 8.7% (7.5%, 0.27) |
      | lung squamous 50 bp (213) | within-class ROC AUC; recall A / B, linear and LightGBM | 0.98; 0.87 / 0.90 and 0.88 / 0.87 |
      | breast 50 bp (797) | within-class ROC AUC; recall A / B, linear and LightGBM | 0.99; 0.986 / 0.990 and 0.994 / 0.996 |

    * **Splits measured against plates:**

      | Split | Result |
      |---|---|
      | plate and site together | infeasible: one connected component of 8,191 of the 8,596 rows |
      | grouped by plate | 4 to 6 classes absent from a fold's training or test side; log loss 1.45 (linear) / 1.38 (LightGBM) |
      | site folds with the test plates purged from training | 441 to 687 training rows; log loss 15.5 / 15.6 |

    * **Consistency:** the rule on recording marks asks to measure what a fix removes first; here every fix that holds plates out empties classes, and the model-use measurements find no plate effect beyond 0.016 of log loss[^p10].
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | a | Keep with a note (implemented) | the plate bullet of the curation notes and the splits comment name this issue's numbers | all classes and rows stay; the measured plate share is stated | the plates stay in the profile, and the classes held on one plate (mesothelioma 0.92) carry their plate's mark |
      | b | Drop the classes held on one plate | the four the curation notes name (adrenocortical, bile duct, carcinosarcoma, uveal melanoma), up to 8 with the chromophobe kidney, thymoma, pheochromocytoma and mesothelioma tumours whose largest plate the test used | no class tied to one plate | 4 to 8 classes lost for a mark the type model is not shown to use |
      | c | Group by plate | folds over plates | holds plates out | infeasible with the site split; alone it loses 4 to 6 classes a fold, log loss 1.45 / 1.38 |

    * **Recommendation:** a: the plates are visible, but the models' errors do not follow them and the only splits that hold them out empty classes. **Decision:** a.

    **Notes for the AI:** vial, analyte and the number of read groups per file were checked too and are tied to no class (no note needed). On a, add the numbers of this issue to the plate bullet of the curation notes and to the splits comment (no code change). On b, drop the projects held on one plate in `selected_files` (counted on the shipped rows), update the class count, `task_summary`, the decision tables and the splits comment, re-run `dataset check` and the task probe. On c, a plate group column instead of `site_group`, which the site split rules out; it would need issue 3 reopened.

    **Note (AI, 2026-12-07):** after issues 7 c and 8 c, 7,846 rows ship (the counts above are on 8,596): 111 of the 198 plates hold one type (3,336 rows, 43%), and 92 to 100% of a test fold's tumours share a plate with training.

    **Note (AI, 2026-12-09):** under the route rule set on 2026-12-09 (kept with the marker when no shortcut is measured, removed when models use it, a small shortcut the curator's call per dataset), the two parts fall differently. The 50 bp batches of the lung squamous and breast tumours show no shortcut (training without them moves their recall by at most 0.03, in either direction), so the rule keeps them with the marker. The plates are a small shortcut: the type call's errors do not follow plates (p 0.31 and 0.27 against permuted plates), but removing the training rows that share a test row's plate raises log loss by about 0.016; that part is a call for this dataset. **Recommendation:** a (keep with the note). **Decision:** a.

    **Andrej (2026-12-09, chat):** all as suggested (a).

    **Resolved (2026-12-09, Andrej):** a (keep the plates and the lung squamous and breast 50 bp batches, with a note). dataset.py: no code change; the plate bullet of the curation notes gains this issue's plate numbers (errors into a class training on the row's plate 9.4% / 8.7% against 8.6% / 7.5% permuted; log loss 0.233 to 0.249 and 0.170 to 0.187 without the plate's training rows; measured on the 8,596 rows of the 28 types), the route bullet the numbers of the two 50 bp batches, and the splits comment the shipped counts of the 2026-12-07 recount (7,846 rows; 111 of 198 plates hold one type, 3,336 rows) and the splits that hold plates out and empty classes. Not run: for the lung pair (213 squamous tumours at 50 bp against 4 adenocarcinomas) only the model-use test (recall 0.87 / 0.90 linear, 0.88 / 0.87 LightGBM), not the cross-class signature test that decided issue 8. Record: the `Class-dependent Recording` marker stays, a CC line.

    [^p10]: **LEAK-13** (Must): class-specific recording conventions are harmonised; first measure how much the fix removes. **SPLIT-29** (Must): an IID split is wrong when many rows share an entity that new data would not have and the entity carries the label.

**Review panel:** ship after changes (mediator). Full panel; the rebuttal round was skipped because the advocate's and the critic's briefs converged. Claim audit: no validity claim refuted; the plate batch measured (as strong as the site batch) and two counts corrected. Column audit: no column leak; the route lives in the non-polyadenylated gene types (noted). Split audit: right with notes (patient split, optimism stated). Task gamer: no exploit beats noise. Blind review: would benchmark; asks for fewer genes and a log, kept raw by the lossless rule. Applied with no decision: the plate sentence, GDC Data Release 46.0 and Hoadley et al. 2018 cited, the primary-only filter, 284 glioblastomas, the route note, the top-1/top-3 note, raw TPM kept; the colon and rectum merge (issue 2) implemented. Not finished: the hidden-group, task and full-width leak probes. Disputed and handed over: the four BCGSC classes (issue 1). The builder's draft, which the advocate, critic, split audit, column audit and precedent check answer, numbered the issues differently: its issue 2 (site split) is issue 3 here, and its issue 3 (colon and rectum) is issue 2 here. The mediator's 'about 1,400 rows' for the BCGSC classes is 1,123 (173 + 388 + 411 + 151, dataset.py).

<details><summary>Mediator: tcga_pancancer_tumor_type</summary>

```text
Mediator report for tcga_pancancer_tumor_type (2026-11-09)


SUMMARY (15 lines max)
1. Ship after changes. Advocate and critic agree on everything except one point, which goes to the curator.
2. No leak, copy or shortcut was found. One row per patient (9,724), 0 exact copies, best single gene AUC 0.67-0.69, the gamer's gain is within noise.
3. Changes needing no decision: the plate sentence, saying the probes never finished, citing GDC DR 46.0 STAR TPM with Hoadley 2018 as the task's reference, the primary-only filter, GBM 284, 695 sites, a top-1/top-3 note, and the column auditor's route note.
4. Issues the panel agrees on, which the curator confirms: merge COAD/READ (B), keep IID by patient (A), drop both pathology flags (A), keep raw TPM (CLEAN-22).
5. Open: the four BCGSC classes (ESCA, STAD, OV, LAML). Either (a) keep them with a written exception and the marker, or (b) ship the other 29 types. Decide together with sarcoma_methylation_classification issue 2.
6. Precedent: COAD/READ, IID and the flags follow precedent. The BCGSC classes depart from LEAK-15 (prostate_cancer_detection) unless the exception names its distinguishing fact.

JUDGMENT RECORD
Verdict: ship after changes. The open BCGSC-route issue does not block shipping, because both options ship.
Validity: SEL-1/2 hold. USE-1 holds with an approximate fit (primaries stand in for metastases, USE-8, as in ljubljana_primary_tumor). LEAK-16..21 and LEAK-27..31 hold (per-sample TPM rather than the EB++ matrix; PROV-13). LEAK-17 holds. LEAK-39 holds for GBM. LEAK-13/15 triggered for the BCGSC classes, which is the open issue. SPLIT-29/30 triggered, and IID is kept with its cost stated (sarcoma precedent). USE-5/TP-7 triggered: merging COAD/READ fixes it.
Value: macro AUC is saturated (0.999), but log loss spreads models: linear 0.11-0.17, LightGBM 0.17-0.24, RF 0.35, against a prior of 3.24 (TP-1..8, MET-11). Smallest class is 34, about 11 per test fold (MET-2).
Quality: CLEAN-1/11 (both source flags dropped), CLEAN-5 (2,277 all-zero genes dropped), CLEAN-22 (raw TPM, all genes kept).
Weighed: gap + (wide multiclass), source + (TCGA/GDC, Cell 2018), shape + (9.7k x 58k), risk - (site, plate and route batches).
For the curator: issue 1, a weighing call. Keep the 4 BCGSC classes under a written exception, or ship 29 types. Decide jointly with sarcoma_methylation issue 2.

CHANGES TO MAKE NOW (no decision needed)
1. Add the plate batch sentence to the site bullet and splits_comment: 247 plates, 145 single-type, holding 4,795 rows (49%). ACC, CHOL, UCS and UVM each sit on one plate. Plates of one type at one site are separable at median AUC 0.77 (LAML 0.996). No split change. Rule: LEAK-13, SPLIT-29 (state the cost).
2. Tell the curator, in REVIEW.md or the notes, that hidden_groups.py, task_probes.py and the full-width leak_probes.py never finished. The evidence is the builder's 2,000-gene stand-ins (site-held-out runs, task_quick, leak_quick). Rule: EV-3.
3. Provenance: cite GDC Data Release 46.0, STAR-Counts tpm_unstranded (GENCODE v36), as the data source, and Hoadley et al. 2018 as the source of the 33-type task. Rule: PROV-8/9/10 (PROV-10 is a Must).
4. Document the primary-only sample filter, and say it explains SKCM's 103 rows. Rule: PROV-10, writing.
5. GBM has 284 rows: 155 Broad, 128 total-RNA, 1 from centre 53. Fix "283". Fix claims.md T3 to 695 sites (it says 703). Rule: writing.
6. Add to the route note that the route lives in the non-polyA gene types. Small RNAs alone tell the two GBM routes apart at AUC 0.994, and histones alone at 0.998. Rule: LEAK-13/39.
7. Metric note: the field reports top-1/top-3 accuracy, and log loss stays the metric. Rule: MET-8.
8. Keep raw TPM with all genes. The blind reviewer's request to drop near-zero genes and apply log1p is a P7 preference against the lossless rule, so no change. Rule: CLEAN-22, dtypes-from-context.

ISSUES FOR THE CURATOR (ranked)
1. [Validity, P4, Must] BCGSC sequencing route holds four whole classes (ESCA, STAD, OV, LAML, about 1,400 rows).
   - Problem: every row of these classes was sequenced at BCGSC, and no other class was. The route is visible in the profile: the two GBM routes separate at AUC 0.994-0.999, and LAML plates at 0.996. LEAK-39's test cannot run without rows of another class on the same route. The source's own fix (EB++ over all samples) is barred by LEAK-30.
   - Effect: the score may reward route memory on the hardest differentials, STAD vs COAD/READ and OV vs UCEC. The size of this effect is unmeasured.
   - Advocate: the 28 UNC-only types already reach macro AUC 0.999. The confusers differ by tissue biology, so the route cannot be what makes these classes easy. Removing 4 real classes for an unmeasured effect is a loss.
   - Critic and precedent checker: "untestable" is not a fact that sets the case apart. prostate_cancer_detection was retired under LEAK-15. The domain practitioner trusts this gap least.
   - Not a conflict between rules: LEAK-13/15 each have to hold on their own. Remedy ladder: (a) state the exception with its fact, plus the Class-dependent Recording marker and the non-polyA note; then (b) remove the affected classes. (c) Retire is not needed, because (b) already removes the artefact.
   - Rule: LEAK-13, LEAK-15, LEAK-39 (Must).
   - Decision: (a) or (b). Decide together with sarcoma_methylation_classification issue 2 (array type, AUC 1.00, 31 of 63 classes on one array). Taking (a) in both datasets makes two exceptions of one kind. A third should prompt an amendment to LEAK-15 or LEAK-39.
   - What would settle it: a test of route against type, for example STAD/ESCA rows sequenced at UNC or GDC re-sequenced rows of these classes on another route. None exists in this source.

2. [Validity, P3/P4, USE-5/TP-7, Must] Merge COAD and READ into one colorectal class (option B). All agents agree. The curator confirms.
   - Evidence: pair AUC 0.78 IID, 0.58 with sites held out. 6.1% of rows carry 22.6-30.1% of the log loss. Merged log loss drops from 0.144 to 0.112. TCGA and Hoadley group COAD/READ, and clinicians act on "colorectal".
   - Precedent: sarcoma MFS/UPS merge (Lennart, 2026-10-22).

3. [Validity, P4, SPLIT-29/30/31, Must] Keep IID by patient (option A). All agree. The curator confirms, together with treehouse issue 1 and cns issue 2.
   - Evidence: 695 sites, none with two types. Holding sites out raises log loss by 35-70%, and this cost is stated in splits_comment.
   - A site split is unworkable: LAML comes 100% from one site and ACC 71 of 78 from one.
   - Precedent: sarcoma (2026-10-22).

4. [Quality, P7, CLEAN-1/11] Drop both source quality flags (option A, 183 Do_not_use + 221 pathology). All agree. The curator confirms.

TASK GAMER EXPLOITS, mapped
- Per-sample format features (smallest non-zero TPM, count of zero genes) improve LightGBM log loss by 0.004 and LR by 0.0005. A random column gains 0.003, so this is noise. It maps to LEAK-13 (recording mark) but is not one: a deployed model has these values from the profile too. It is a new finding with no gain. Not an issue, no note needed.
- The gamer could not test site, plate or route because the kit carries no barcodes. Those are covered by issue 1, the existing site bullet and change 1. The definition's `Potential leak, kept on purpose` note covers the route. The other auditors' measured gains match the stated note: GBM test passed, BCGSC unmeasured.

AGREED FACTS
- Source: 10,308 primary files from GDC DR 46.0, STAR TPM. After the flags and one row per patient: 9,724 rows x 58,383 genes, 33 classes (BRCA 1,084 down to CHOL 34). 0 exact copies; nearest-neighbour correlation at most 0.985.
- Sites: 695 sites, each with exactly one type. LAML comes from 1 site, and ACC 71 of 78 from one. 247 plates, 145 single-type, holding 49% of the rows.
- Route: ESCA, STAD, OV and LAML only at BCGSC. GBM: Broad 155, total-RNA 128, other 1. 7 total-RNA rows of other types, and none is called GBM (max P 0.024).
- Scores: linear macro AUC 0.998-0.999. Log loss: linear 0.11-0.17, LightGBM 0.17-0.24, RF 0.35, prior 3.24. Best single gene AUC 0.67-0.69, depth-3 tree 0.65.
- Site-held-out costs: log loss 0.144 to 0.195 and 0.137 to 0.233 (two seeds). COAD/READ pair AUC 0.78 to 0.58.
- Probes not finished: hidden_groups.py and the full-width task and leak probes.

CONSISTENCY WITH PRECEDENT
- Consistent: COAD/READ merge (sarcoma MFS/UPS), IID with stated cost (sarcoma; aligned with treehouse issue 1 and cns issue 2), GBM route (LEAK-39, gallstone_disease), flags dropped, EB++ avoided (PROV-13), primaries for CUP (ljubljana_primary_tumor), fallback log loss.
- The treehouse AMKL decision is not bound by the COAD/READ merge: AMKL is a WHO entity, not a pair the source groups.
- Departure: keeping the BCGSC classes departs from prostate_cancer_detection (LEAK-15). It needs the distinguishing fact written, the tissue-biology argument, accepted by the curator. Otherwise it becomes option B. Hence issue 1.
```

</details>

<details><summary>Claim audit: tcga_pancancer_tumor_type</summary>

```text
Claim auditor report: tcga_pancancer_tumor_type (2026-11-09)
Data: builder's cached diag_frame.parquet / diag_meta.parquet (9,724 shipped rows), primary_meta.parquet. No container built.
Scratch: the run folder

Verdict: no validity claim refuted; one untested batch claim (plate, R7) now measured and as strong as the site batch;
two small factual slips in the notes/claims list.

Table (claim | source | test | result | evidence | rule)
T3/C23 703 sites | claims.md T3 | count TSS on shipped rows | REFUTED in claims.md, holds in dataset.py | 695 sites in the shipped rows (703 among the 10,308 primary files); task_summary and splits_comment say 695, correct | writing
T6/C23 one type per site | task_summary, splits_comment | groupby site nunique(project) | holds | 0 of 695 sites with >1 type | SPLIT-29
LAML one site, ACC 71/78 in one site | splits_comment | value_counts | holds | LAML: AB 151; ACC: OR 71, PK 4, OU 1 | SPLIT-30
C18 route counts | curation_comments | crosstab project x centre code | holds, one omission | ESCA 31:173; STAD 13:198+31:190=388; OV 402+9=411 BCGSC +5 code-41; LAML 13:151; GBM 01:155, 41:128, and 1 GBM row centre 53 ("other") not mentioned (283 vs 284 GBM) | LEAK-13
C21 7 total-RNA rows of other types | curation_comments | crosstab | holds | code 41: OV 5, LUAD 1, LUSC 1 | LEAK-39
S1/LEAK-17 one row per patient | splits_comment | patient.is_unique | holds | 9,724 unique patients | LEAK-17
C16 class counts | curation_comments | value_counts | holds | CHOL 34, DLBC 48, UCS 57, KICH 65, ACC 78, UVM 80 | TP-8
R7 plate nearly coincides with type | record | plates per type; within one site AND one type, tell two plates (>=20 rows each) apart, logistic regression on PCA(20) of 2,000 most variable log1p genes, 3-fold AUC | was untested -> CONFIRMED as a second batch | 247 plates, 145 single-type, holding 4,795 rows (49%); ACC, CHOL, UCS, UVM each on 1 plate; within-site-and-type plate AUC 0.65-1.00, median 0.77 over 8 pairs (LAML AB 0734 vs 0736: 0.996; GBM 06 1849 vs A96S 1.000 is the route; COAD AA 0.83, KIRC BP 0.78, OV 13 0.76) | LEAK-13, SPLIT-29
M1 fallback log_loss | metric reason | re-read of record + builder's paper reading; no further source search done | holds (not re-fetched) | Hoadley 2018 is a clustering paper; no classifier metric | MET-1, MET-5
M2/MET-2 computable | metric | 33 classes, smallest 34 -> ~11 per test fold of 3 | holds | every class in every stratified test fold | MET-2
R8 sex | record | not tested (no clinical column; expression sex is legitimately known) | untested, not a leak | - | USE-3

Ranked refuted / untested
1. (Should, LEAK-13/SPLIT-29) Plate batch not stated: plates are within-site-and-type separable (median AUC 0.77, LAML 0.996) and half the rows sit on single-type plates, four small classes on one plate. It is nested in the site batch the notes already declare and the IID split keeps plates across train/test like sites. Mildest remedy: add one sentence to the site bullet / splits_comment ("plates, like sites, are single-type for 49% of rows and visible in the profile"); no split change (a plate split inherits the site split's LAML/ACC problem).
2. (Could, writing) GBM has 284 rows: 155 Broad + 128 total-RNA + 1 other-centre (code 53). Remedy: say "155 Broad, 128 re-sequenced, 1 other" or note it in the route bullet; the decision table already shows it.
3. (Could, claims list only) claims.md T3 says 703 sites; the shipped count is 695 (the definition is right). Fix the claims list.
Not refuted: one type per site, LAML/ACC site concentration, route counts, one row per patient, class counts, fallback metric, foldwise computability.
```

</details>

<details><summary>Column audit: tcga_pancancer_tumor_type</summary>

```text
Column auditor: tcga_pancancer_tumor_type (2026-11-09)
Verdict: no column leak and no cleaning problem; one note to add to issue 1 (route), one question for the curator.

Prediction point (first curation bullet): a tumour sample has been RNA-sequenced; expression only, no clinical field.

Column table (58,383 features, grouped by GENCODE v36 gene_type; every column has the same provenance)
column | meaning | known at prediction? | dtype and cleaning | verdict | rule
protein_coding genes (19,962 in source) | TPM (tpm_unstranded) of the gene in the sample | yes, measured on the sample | float64, not logged, sums to 1e6 per row (per-sample scale) | fine | LEAK-30 n/a, CLEAN-8
lncRNA, pseudogenes, TEC, IG/TR genes | same | yes | float64; IG/TR genes carry immune infiltration (biology) | fine | -
Y-chromosome / XIST genes | sex of patient through expression | yes (sex is known at prediction; drives PRAD/OV/UCEC/UCS/CESC/TGCT) | float64; 44 PAR_Y copies were all-zero and dropped | fine (biology, not a recording mark) | USE-3, LEAK-10
small non-polyA RNAs (snRNA, snoRNA, misc_RNA, miRNA, scaRNA, Mt_tRNA, rRNA..., 6,143 shipped) and replication histones (130) | TPM of short or non-polyadenylated RNAs that poly-A libraries capture badly | yes | float64; measured mostly as library-protocol noise | fine, but the route's carrier (see 1) | LEAK-13/39
2,277 all-zero genes | - | - | dropped (constant over shipped rows; a train-only fit would also see zero) | fine | CLEAN-5
cancer_type (target) | TCGA project, GDC name, 33 classes | label | string/category, no missing | fine | -
Dropped/not shipped: file_id, aliquot barcode, site, plate, centre, sex, age: none shipped, correct (the barcode would encode site and centre).
dtype probe: 0 of 58,383 flagged; no ordinal, no codes, no proxy missing (TPM 0 is a real zero), no impossible values (finite, >= 0, asserted).

Problems ranked (principles.md)
1. P4, LEAK-13/39, strength: medium, evidence (own, work_column_auditor, 3-fold logistic on log1p):
   within GBM the 2024 total-RNA route vs Broad is told apart at ROC AUC 0.994 from the 6,143 small-RNA genes alone and
   0.998 from the 130 histone genes alone; these RNAs are not polyadenylated, so their level is a library mark more than
   biology. Small RNAs alone also give macro AUC 0.997 for the 33 classes (host-gene read-through carries type signal
   too), so dropping them would not remove the route and would not cost much signal either.
   Mildest remedy: none in the code; add to the issue-1 note that the route lives in the non-polyA gene types (a
   reviewer testing option B or a future fix knows where to look). Option to offer the curator: drop the small RNA
   gene types as unreliably measured under poly-A capture (CLEAN by meaning), not required.
2. Question for the curator (P7, CLEAN-22): ship 58,383 TPM columns raw (current) vs the source's habit of log2(x+1).
   Raw is lossless and consistent with "as published"; keep, no change.
No other finding: no post-outcome column, no id, no missingness caused by the outcome, no column copying the label.
Builder's issues 1-4: agree with A for 1, 2, 4; colon/rectum (3) is a target question, outside the column audit.
```

</details>

<details><summary>Split audit: tcga_pancancer_tumor_type</summary>

```text
Split auditor: tcga_pancancer_tumor_type (2026-11-09)

VERDICT: right with notes.

Regime. The use case is a lab typing a new patient's tumour (CUP). Patients do not recur (one row per patient,
checked: 9,724 unique patients in diag_meta.parquet), there is no time axis and no label delay (the label is the
enrolment project, fixed), so temporal checks do not apply. The declared IID over patients, stratified on the type,
3 x 3 (train 6,482-6,483 / test 3,241-3,242), matches the patient as the unit of one prediction.

Hidden groups (numbers re-checked on diag_meta.parquet, 9,724 rows):
- Tissue source site: 695 sites, 0 of them with more than one type; median 5 rows per site, 159 single-row sites.
  LAML 100% one site, ACC 91% one site, TGCT 53%, CHOL 50%, SARC 49%, READ 46%.
- Plate: 247 plates, 102 mix types; 4,795 rows sit on single-type plates (a second, weaker batch mark).
- probes/hidden/ does not exist: hidden_groups.py never finished, so no official hidden-group reading. The builder's
  own site-held-out runs stand in (probes/diag_sites.json).

Alternative split (builder's run, read and accepted, not re-fit: the numbers are consistent and the frame is the
shipped 9,724 rows). Linear PCA(100) log loss IID 0.144 -> site-held-out 0.195 (seed 0), 0.137 -> 0.233 (seed 1);
accuracy drop under 2.2 points; READ per-class log loss 1.16 -> 2.95, UVM 0.008 -> 0.376, TGCT 0.03 -> 0.11;
colon vs rectum pair AUC 0.78 -> 0.58; 1-NN shares the site in 22.6% of same-class pairs vs 14.1% at random.

Findings, ranked (principles.md):
1. P4, SPLIT-29/30 (concern, kept): a new lab's samples come from a hospital not in training, which the IID
   split does not mirror; the score is optimistic by 35-70% in log loss and the ordering of models may change on
   site-sensitive pairs (COAD/READ). The cost is stated in splits_comment with numbers, and a site split is
   infeasible for LAML (1 site) and ACC (71/78 in one site). Mildest remedy: none to the split; keep IID as in the
   sarcoma precedent. If the curator wants a grouped variant: StratifiedGroupKFold on site with LAML (and ACC's big
   site) split by patient, as the builder's diagnostic did. Issue 3 (merge COAD+READ) removes most of the
   site-driven loss and is the cheaper fix for the gap (merged linear log loss 0.144 -> 0.112).
2. P4, LEAK-39 interaction with the split (note): the sequencing route (BCGSC for ESCA/STAD/OV/LAML) is a class-
   level batch, not a group a split can hold out; no split remedy exists, it stays a builder issue 1 matter.
3. Process (note): the hidden_groups probe output is missing; the panel relies on the builder's own site probe.
   Remedy: let the curator know the official probe did not finish, or re-run on the 2,000-gene frame.

Builder's draft issues weighed: issue 2 (site split) -> agree with A (IID with the stated cost); issue 3 -> support B
from the split side (it shrinks the IID-vs-site gap).
```

</details>

<details><summary>Domain practitioner: tcga_pancancer_tumor_type</summary>

```text
Domain practitioner report: tcga_pancancer_tumor_type
Actor: a molecular pathologist / oncologist with a cancer of unknown primary (CUP), ordering a tissue-of-origin
expression test (as CancerTYPE ID, Tempus/Caris-style RNA classifiers, OncoNPC, TOAD-style tools).

VERDICT: fit APPROXIMATE (as declared). Reason: the inputs are what I have (one RNA profile of the biopsy), but the
rows are well-sampled primary tumours of known type at their organ of origin, while my sample is a metastasis in
liver, lymph node, lung or peritoneum, diluted by host tissue. Metric: PARTLY scores my decision.

1. Inputs at the moment of prediction (USE-3)
- Have: the biopsy's RNA-seq expression. Yes.
- Would also always have, and missing: sex (narrows to/away from OV, UCEC, CESC, PRAD, TGCT, BRCA largely), age,
  and the BIOPSY SITE (the organ the metastasis was sampled from). Every clinical CUP classifier conditions on the
  biopsy site, since host-tissue signal otherwise dominates. Excluding them is defensible here (expression carries
  sex; biopsy site is meaningless for primaries), but it means the task is "organ of origin of a primary", not CUP.
- Would not have: nothing in the features is post hoc. No leak in availability terms.

2. Target (USE-5)
- I act on the treatment-relevant tumour type. TCGA projects are close but a proxy: COAD vs READ is one decision
  (colorectal regimen), so the 33-class target splits a class I do not distinguish; the builder's issue 3 (merge
  to colorectal) matches practice -- I support option B. LUAD/LUSC, KIRC/KIRP/KICH and LGG/GBM are distinctions I
  do care about (different therapy), keep them. ESCA mixing adeno and squamous is a coarser-than-useful class but
  shipped as the source defines it; acceptable.
- I want a probability over types (reports give a ranked list with scores, top-1 plus differential). A class alone
  is not enough.

3. Row vs decision, test data
- One row = one tumour = one decision: matches (one per patient, good).
- Test data is NOT what I face, ranked by impact:
  (a) Primaries vs metastases: the biggest gap; published classifiers lose ~5-15 points of top-1 accuracy going
      from primaries to metastases (e.g. TCGA-trained models on MET500 / CUP cohorts). Not fixable in this source
      (metastases are 394 files, mostly SKCM).
  (b) Site / centre batch: my lab and hospital are new. The IID split rewards site and sequencing-route marks;
      builder measured log loss +35-70% with sites held out. I accept IID only because a site split would empty
      LAML/ACC (issue 2, option A acceptable with the stated cost). An expert would prefer site-grouped folds.
  (c) Sequencing route by class (BCGSC for ESCA/STAD/OV/LAML, two GBM routes): a real lab never has route
      correlated with label. Issue 1: option A is acceptable only with the marker; this is the gap I trust least,
      because STAD vs COAD/READ and OV vs UCEC are exactly my hardest clinical differentials.
  (d) Class mix: TCGA frequencies (BRCA 11%) do not match CUP's true primaries (pancreas, lung, biliary, upper GI
      dominate); CHOL with 34 rows is a common true CUP origin. Prior shift; matters for log loss calibration.
- Issue 4 (pathology exclusions, option A): agree; uncertain labels and degraded RNA are not what a validated
  reference set contains.

4. Would I use it?
- As a research benchmark of organ-of-origin classifiers, yes; as a model to deploy, only after validation on
  metastases from my own lab. I would trust it if top-3 accuracy held on site-held-out and metastatic data; I
  distrust near-perfect IID scores (macro AUC 0.999) as partly batch and site memory.

5. Metric (MET-1, MET-6 to MET-9, MET-11)
- log_loss (fallback) is a proper rule over the full probability vector, at the right unit (a tumour). It ranks
  models by calibrated probabilities, which matters since I read the score next to histology/IHC. So it is
  defensible, and much better than macro AUC (saturated).
- But my decision is "which 1-3 types do I work up / treat as": the field reports top-1 and top-3 accuracy
  (commercial tests and TOAD/OncoNPC papers). Log loss is dominated by the hardest pairs (COAD/READ carry 23-30% of
  it with a distinction I do not act on: MET-8, scoring a decision not taken). I would pick a model by log loss
  only after the colorectal merge; otherwise I would add top-3 accuracy as the reported secondary. Verdict: PARTLY.

What an expert would change (ranked): merge COAD+READ; prefer site-grouped evaluation where classes allow, or at
least report it; flag the BCGSC/GBM route issue prominently; note that the real deployment population is
metastases with host-tissue admixture; report top-k accuracy alongside log loss.

Sources: dataset.py task_summary, curation_comments, splits_comment; README; builder_report.md issues 1-4 and
probes (diag_sites, diag_coadread); record. Domain knowledge: Hoadley et al. 2018 Cell (Discussion, CUP use);
CUP classifier literature (Lu et al. 2021 Nature TOAD; Moon et al. 2023 Nat Med OncoNPC; Zhao et al. 2020 JAMA
Netw Open TCGA-trained RNA classifier on metastases; bioTheranostics CancerTYPE ID 92-gene assay reporting top
type and differential). Web not re-queried in this run.
```

</details>

<details><summary>Blind review: tcga_pancancer_tumor_type</summary>

```text
VERDICT: Include with changes. It is real, honest data, but at 58,383 columns and ~95% accuracy from a 500-gene linear model it mostly tests whether a method can handle a very wide table, not whether it predicts well.

TASK: Predict which of 33 TCGA cancer types a tumor is, from its bulk RNA-seq expression (9,724 tumors x 58,383 genes; values are TPM, every row sums to 1e6). This has real uses, such as finding the tissue of origin for cancers of unknown primary or checking sample identity, but in practice those tools are trained across cohorts, not on a random split of a single study.

CONCERNS (most to least serious):
1. Near-saturated, so methods are hard to tell apart. A logistic regression on the 500 highest-variance log1p genes (3-fold CV) scored 0.946/0.956/0.952 accuracy. A 1-nearest-neighbour on correlation got the label right for 92%. Published pan-cancer classifiers report about 95-97%. The remaining errors are mostly biologically ambiguous pairs (READ vs COAD, ESCA vs STAD, LUAD vs LUSC, LGG vs GBM), where the label is partly convention. Change: score with log-loss or balanced accuracy, or merge the indistinguishable pairs, so that differences are not noise.
2. Width is extreme. There are 58,383 float columns, including many lncRNA/pseudogene features with median 0 (e.g. AP001541.1 has 75th percentile 0). Many tabular methods (TabPFN-style, GBDT with tuning, kNN) will fail or be dominated by runtime. Change: drop near-zero-expression genes and keep about 5-20k protein-coding genes (or the top-variance ones), and store log1p(TPM).
3. Preparation and provenance do not match the source. Ensembl IDs up to ENSG000002886xx and TPM normalization point to the current GDC harmonized STAR pipeline (GENCODE v36), not the PanCanAtlas EBPlusPlus matrix in the cited Cell 2018 paper. The cited source should name the actual GDC release and file type.
4. Possible repeated patients and the filters used are unknown. There are no sample or patient IDs. I found no exact duplicate rows and no pair of rows with correlation above 0.99 (max nearest-neighbour r is about 0.98), so copies are unlikely. But I cannot confirm one primary tumor per patient. SKCM has only 103 rows (TCGA has about 470, mostly metastatic), which suggests a primary-only filter that is not documented. Change: document the sample-type filter and keep one aliquot per patient; consider grouping or site-aware splits (tissue source site batch effects are known in TCGA).
5. Class imbalance: classes range from 1,084 (BRCA) down to 34 (CHOL). With 3 folds that leaves about 11 CHOL tumors per test fold. This is acceptable with stratified folds.
6. Types are fine: 58,383 float64 columns and a categorical target, no missing values, no all-zero columns.

COULD NOT CHECK: patient/aliquot identity, the exact GDC release, the sample-type filter, and batch or site structure (there are no metadata columns). I did not run GBDT on the full width because of the runtime.
```

</details>

<details><summary>Task gamer: tcga_pancancer_tumor_type</summary>

```text
TCGA pan-cancer tumour type: task gamer report
Verdict: no exploit beats noise; the task is close to ungameable (plain GDC TPM for 58,383 genes, random row order, no duplicate samples, no columns other than genes).

Models use log1p of the 2,000 highest-variance genes (not all 58k, for run time).
The gene selection used variance over all rows (test values, not labels): negligible.
Scripts: work/prep.py, work/explore.py, work/base.py; outputs: work/out_*.txt.

Honest baseline (log loss, mean of the 9 shipped splits; class-prior entropy 3.240):
- LightGBM (300 trees, 15 leaves, colsample 0.3): 0.1885 (range 0.169-0.210)
- Logistic regression (C=0.05, standardised): 0.1137 (range 0.106-0.123), the stronger honest model

Exploits ranked by gain:
1. Per-sample format features: smallest non-zero TPM (depth/batch proxy) and count of zero genes.
   LGB 0.1885 -> 0.1841 (gain 0.004, per split +0.002 to -0.012); LR 0.1137 -> 0.1132 (gain 0.0005).
   Alone: 3.08 against the 3.24 prior. Noise check: a random column gives LGB 0.1856 (gain 0.003).
   Within noise, and a deployed model has these from the profile itself. Fix: none needed.

Flaws that hurt an honest model: none (IID split, no time or group structure).

Attacks that found nothing:
- Formats: every value has exactly 4 decimals; 44% of cells are zero; rows sum to 1e6 within 0.04; no missing values.
- Order/ids: RangeIndex; next-row label agreement 0.0458 against 0.0468 by chance.
- Copies: highest nearest-neighbour correlation 0.985 (median 0.899) on the top 5,000 log genes; no pair above 0.99.
  The nearest neighbour shares the label for 92.6% of rows (real tissue similarity, not copies).
- Columns from after the prediction point: none; every column is a gene.
- Transforms over all rows: none; values are raw TPM.
- Train-vs-test classifier: not run; uninformative under a random IID split.

Not checked:
- Tissue source site / plate batch: no barcodes in the kit; only the depth proxies above.
- Looking rows up in the GDC source: would work for any public data; not tried.
```

</details>

<details><summary>Precedent check: tcga_pancancer_tumor_type</summary>

```text
Precedent check: tcga_pancancer_tumor_type (2026-11-09)
Verdict: issues 2, 3 and 4 and the other definition calls follow precedent. Issue 1 follows LEAK-39 for GBM but departs
for the four BCGSC classes (ESCA, STAD, OV, LAML). The reason given is "untestable", which explains why the check could
not run but does not set the case apart. A reflection prompt is below. The register flags nothing specific to this dataset.

Issue 1, sequencing route by class (LEAK-13/15/39, Must)
  GBM (Broad and 2024 total-RNA): CONSISTENT with LEAK-39 (gallstone_disease, Andrej, 2026-10-26). The rule's own test
  ran: the other types' total-RNA rows are not called GBM (max P 0.024), and both GBM routes are in training. Gallstone's
  route rows were dropped because the route pulled the other class. That did not happen here.
  BCGSC (4 whole classes, about 1,4k rows): DEPARTS. No reason is written that sets the case apart. LEAK-39's test needs
  rows of another class on the same route, and none exist. Whole classes on one route are the LEAK-13/15 case, a
  recording by class. Retire precedent: prostate_cancer_detection (LEAK-15). Kept-with-note precedent: gallstone
  (format harmonised). Sibling in this batch, not decided yet: sarcoma_methylation_classification issue 2 (array type
  separable at AUC 1.00, 31 of 63 classes on one array, kept with a note). Decide both alike.
  Reflection prompt:
    Keep the four classes sequenced only at BCGSC, with the Class-dependent Recording marker, although no test can tell route from tumour type?
    **Problem:**
    - LEAK-15 (Must) retires a recording artefact that cannot be undone. LEAK-39's test cannot run when a route holds only whole classes.
    - The source removed the route with EB++ over all samples, and that correction is barred here (LEAK-30). So no fix keeps the rows.
    | Option | Pro | Con |
    | (a) keep with the marker. An exception, because the route is confined to classes whose nearest confusers (STAD vs COAD/READ, ESCA vs HNSC/LUSC, OV vs UCEC) differ by tissue biology far beyond the 0.999 macro AUC the UNC-only types already reach | keeps 4 real classes; no measured harm | first kept case where the leak test could not run; needs the fact in the definition and the record |
    | (b) ship the 28 UNC types (plus GBM) | no recording by class left; no exception | loses 4 classes and about 14% of the rows on an unmeasured effect |
    | (c) retire (LEAK-15) | strictest reading | drops a sound dataset; b already removes the artefact |
    Recommendation: (a) if the curator accepts the tissue-biology fact as the reason, written as an exception under LEAK-15 and LEAK-39. Otherwise (b). Decide together with sarcoma_methylation's array-type issue.
    [^1]: LEAK-13, LEAK-15, LEAK-30, LEAK-39

Issue 2, IID vs split by tissue source site (SPLIT-29/30/31): CONSISTENT.
  Precedent: sarcoma (Lennart, 2026-10-22, splits.md Cases SPLIT-29/31). There IID by patient was kept over a site split
  with the site visible (AUC 0.70-0.75) and log loss rising when sites were held out (0.46 to 0.58), because a lab types
  new patients. Here the cost is larger (linear 0.14 to 0.20-0.23, LightGBM 0.27 to 0.50). But the fact that sets this
  case apart points the same way: a site split leaves LAML (1 site) and most of ACC out of training. The optimism has to
  be stated in splits_comment, as for sarcoma; the builder has done that.
  Joint decision: this is the same call as treehouse issue 1 (donor, not study) and cns issue 2 (chip). All three keep
  IID by patient or donor against a batch-like group. tcga lines up with both.

Issue 3, merge COAD and READ (TP-7, USE-5): CONSISTENT with the recommended merge (b).
  Precedent: sarcoma MFS and UPS merged (Lennart, 2026-10-22). The source study treats them as one spectrum. Here
  TCGA's colorectal study and Hoadley et al. report "COAD/READ" as one group. That is the same kind of fact: the
  source's own grouping, and the pair separates mostly by site (AUC 0.58 with sites held out).
  Joint decision with treehouse AMKL/AML: the facts differ. AMKL is a WHO entity that follows one study, not a pair the
  source groups. So merging COAD/READ does not force an AMKL merge, and keeping AMKL does not argue against this merge.
  Shipping 33 classes (option a) would depart from sarcoma without a stated fact.
  Within the batch: sarcoma_methylation merges four chondrosarcoma subgroups into the source's families. That is the
  same pattern (the source's own grouping), so it is consistent.

Issue 4, both source quality flags dropped (CLEAN-1, CLEAN-11): CONSISTENT. Source quality flags drive the drop, with
  counts written. Recommendation (a) holds.

Other calls: one row per patient (LEAK-17), the EB++ matrix avoided (LEAK-30; sarcoma kept all-patient preprocessing
  only because no per-sample origin existed, while tcga rebuilt from the origin files, PROV-13), fallback log loss
  (MET-11), smallest class 34 (TP-8 cases kept at 3-5 per fold, about 11 here), approximate fit with primaries for CUP
  (USE-8, ljubljana_primary_tumor): all CONSISTENT.
No drift found. No third exception of one kind. If the BCGSC exception is taken and sarcoma_methylation's array type is
kept too, that makes two exceptions of one kind (a recording route that holds whole classes). A third should prompt an
amendment to LEAK-39 or LEAK-15.
```

</details>

<details><summary>Advocate: tcga_pancancer_tumor_type</summary>

```text
Advocate opening brief: tcga_pancancer_tumor_type (2026-11-09)
Position: ship, with COAD/READ merged (issue 3 B), pathology flags dropped (issue 4 A), IID kept (issue 2 A), route kept
with the Class-dependent Recording marker (issue 1 A), plus no-decision text fixes. Strongest first.

1. No leak, no copy, no shortcut was found by four independent agents (LEAK-16..21, LEAK-27..31, Must).
   Evidence: 0 exact profile copies over 58,383 genes, one row per patient (9,724 unique, split and claim auditors);
   best single gene AUC 0.67-0.69, depth-3 tree 0.65; task gamer: no exploit beats noise (format features gain 0.004 vs
   a random column's 0.003); column auditor: no post-outcome column, no id. Per-sample TPM rebuilt from origin files
   instead of the EB++ all-sample correction (LEAK-30 avoided, PROV-13). Every P4 Must the panel could test, held.

2. Use case is real and declared approximate honestly (USE-1, USE-8). The source names CUP as its clinical use; the
   practitioner confirms the inputs are what a lab has and nothing is post hoc; primaries for metastases follows the
   ljubljana_primary_tumor precedent. The practitioner would use it as a research benchmark. The metastasis gap is a
   fit limit stated in the notes, not a validity failure.

3. IID split is the precedent-consistent call (SPLIT-29/30/31; sarcoma, Lennart 2026-10-22; treehouse, cns alike).
   Site split is infeasible: LAML is 100% one site, ACC 71/78 one site, so a fold would train on no leukaemia. Cost is
   measured (log loss +35-70%) and written in splits_comment. Remedy ladder: state the cost (done) beats changing the
   regime that empties classes. Plate batch (claim auditor, median within-site AUC 0.77) is nested in site and kept by
   the same IID reasoning: one sentence in the site bullet / splits_comment, no decision needed.

4. Issue 1 (route by class) answers with the mildest remedy, not retirement (LEAK-13/15/39, Must). GBM: LEAK-39's test
   ran and passed (other types' total-RNA rows max P 0.024 for GBM; both GBM routes in training), consistent with
   gallstone. BCGSC (ESCA/STAD/OV/LAML): I concede no test can separate route from type and this is a departure from
   the prostate retirement. Keep with the marker as a written exception: the confusers (STAD vs COAD/READ, ESCA vs
   HNSC/LUSC, OV vs UCEC) differ by tissue biology, and the 28 UNC-only types already reach macro AUC 0.999, so the
   route cannot be what makes these classes easy. Fallback if the curator rejects the exception: option B (28 UNC types
   + GBM), still shipping, never C. Add the column auditor's note (route lives in small non-polyA RNAs, AUC 0.994/0.998).
   Decide jointly with sarcoma_methylation issue 2 (precedent checker).

5. Worth benchmarking despite saturated AUC (TP-1..8, MET-11). Macro AUC saturates, which is why log loss is the
   fallback; log loss spreads models: linear 0.11-0.14, LightGBM 0.17-0.24, RF 0.35-0.37 vs prior 3.24. Smallest class
   34 (about 11 per test fold, every class in every fold, MET-2). The blind reviewer's "near-saturated" is about
   accuracy (0.95), not the shipped metric. The COAD/READ merge (issue 3 B, sarcoma UPS/MFS precedent, the source's own
   COAD/READ grouping) removes the pair that carries 23-30% of the log loss on a distinction no clinician acts on
   (MET-8), and narrows the site gap (0.144 -> 0.112). Top-3 accuracy can be a note, not the metric.

6. Width is the dataset's value, not a defect (CLEAN-22, dtypes-from-context, lossless). 58,383 raw TPM columns are
   "as published"; dropping near-zero genes or log1p is a model's preprocessing choice; the column auditor recommends
   keeping raw. Width is exactly the large-features gap this batch was accepted for (record, 2026-11-08). The blind
   reviewer's change outranks nothing: a P7 preference against the lossless rule.

7. Remaining findings are text fixes that keep the dataset (writing, PROV-8/9/10): cite GDC Data Release 46.0 STAR
   TPM (GENCODE v36) as the data source with Hoadley 2018 as the task's reference (blind reviewer concern 3); state
   the primary-only filter explains SKCM 103 rows; GBM 284 = 155 Broad + 128 total-RNA + 1 other; claims.md 695 sites.
   Process: hidden_groups probe never finished; the builder's site probe covers the known hidden group; tell the
   curator, no block. Independent failures are not conflicts: each has its own mild fix.
```

</details>

<details><summary>Critic: tcga_pancancer_tumor_type</summary>

```text
Critic, opening brief: tcga_pancancer_tumor_type (2026-11-09)
Position: ship only after changes 1 and 2; points 3 to 6 are notes and fixes, none a reason to exclude.

1. BCGSC route holds four whole classes (validity, P4; LEAK-13/LEAK-15 Must, LEAK-39 Must).
   Problem: ESCA, STAD, OV, LAML (about 1,400 rows) were sequenced only at BCGSC, every other type at UNC/Broad. Builder
   kept them as "untestable". Untestable is not a reason (precedent checker: departs LEAK-15, prostate_cancer_detection
   retired). The route is visible in the profile: within GBM the two routes separate at AUC 0.994 from small RNAs alone,
   0.998 from histones (column auditor); LAML plates separate at 0.996 (claim auditor). The pairs it can bias,
   STAD vs COAD/READ and OV vs UCEC, are the domain practitioner's hardest clinical differentials and the gap "trusted least".
   Effect: the score can reward route memory on exactly the confusable classes.
   Remedy (mildest): either write the exception into the definition and record with the fact that sets it apart
   (tissue biology separates these classes from their confusers beyond what the route adds), marker
   `Class-dependent Recording`, and the note that the route lives in the non-polyA gene types; or, if the curator does
   not accept that fact, option B (ship the 29 non-BCGSC types). Decide jointly with sarcoma_methylation issue 2; that
   would be the second exception of this kind.

2. Colon vs rectum is a site label, not a decision (validity of the target; USE-5 Must, TP-7 Must).
   Pair AUC 0.78 IID, 0.58 with sites held out; 6.1% of rows carry 22.6-30.1% of the linear log loss; READ per-class
   log loss 1.16 -> 2.95 site-held-out (split auditor). The practitioner acts on "colorectal"; TCGA and Hoadley group
   COAD/READ. Remedy: merge to one colorectal class (builder's option B; sarcoma UPS/MFS precedent). Shipping 33 departs
   precedent without a stated fact.

3. Site and plate batch under IID, and the official hidden-group probe never finished (P4; SPLIT-29/30 Must, EV-3).
   695 sites, 0 with two types; 4,795 rows (49%) on single-type plates; plate AUC median 0.77 within site and type;
   site-held-out log loss +35-70%. IID is defensible (sarcoma precedent; LAML one site). I do not ask for a re-split.
   Remedy: add the plate sentence to the site bullet and splits_comment, and tell the curator that hidden_groups.py
   (and the full-width task and leak probes) did not finish, so the evidence is the builder's 2,000-gene stand-ins.

4. Provenance must name what ships (P5; PROV-10 Must).
   The data are GDC DR 46.0 STAR-Counts TPM (GENCODE v36), not the PanCanAtlas EB++ matrix of Hoadley 2018; a blind
   reader took them for the latter (blind reviewer 3). Remedy: cite the GDC release and file type as the data source,
   Hoadley 2018 as the source of the 33-type task; state the primary-only filter where SKCM's 103 rows make it visible.

5. Metric reads a decision partly not taken (P6; MET-8 Should).
   Log loss is right (macro AUC 0.999 saturates), but with COAD/READ split it is dominated by a distinction nobody acts
   on. Remedy: point 2 fixes most of it; add a note that the field reports top-1/top-3 accuracy.

6. Small factual slips (Could, writing). GBM is 284 rows (155 Broad, 128 total-RNA, 1 centre 53), not 283;
   claims.md T3 says 703 sites, shipped is 695. Remedy: fix the text.

Not argued: width (58,383 columns, 6,143 small-RNA genes) is a quality matter (CLEAN-22 keeps all genes); not a reason
to exclude. Value holds on log loss (linear 0.11-0.17, LightGBM 0.17-0.24, RF 0.35 vs prior 3.24; gamer found no exploit).
```

</details>
