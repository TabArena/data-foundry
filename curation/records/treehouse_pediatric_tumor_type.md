---
unique_name: treehouse_pediatric_tumor_type
name: 'Treehouse Tumor Compendium v25.01 PolyA: consistently processed RNA-seq from 13,359 tumours, GEO GSE294351'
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
original_source: Other
year: '2025'
collection_period: Unknown
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1038/s41597-025-05376-z
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE294351
- https://treehousegenomics.soe.ucsc.edu/public-data
v2_path: datasets/_dev/tabarena-v0pt2/treehouse_pediatric_tumor_type/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: UCSC Treehouse's PolyA tumour compendium v25.01 (13,359 RNA-seq datasets, 136 harmonised diagnoses, log2(TPM+1) per sample, GEO GSE294351), whose 3,477 paediatric and young-adult tumours give a diagnosis task for childhood cancers; 73% of the compendium is TCGA, which the TCGA records cover.
- Source: Beale et al. (UCSC Treehouse Childhood Cancer Initiative), "Consistently processed RNA sequencing data from 50 sources enriched for pediatric data", Scientific Data 12:1134 (2025, 10.1038/s41597-025-05376-z); GEO GSE294351 (expected counts, log2 TPM over 58,581 genes, a clinical table). The clinical table (read in full, 13,359 rows): `th_dataset_id`, `age_at_dx`, `disease` (136 values here, 192 across the five compendia), `icd_disease`, `pedaya`, `sex`, `study_id`, `study_donor_id`, `source_name`; TCGA 9,806 and TARGET 1,340 datasets, 42 studies, 13,224 donors (up to 7 datasets per donor). The descriptor de-duplicates technical replicates and gives expression "in units of log2(TPM + 1)".
- Use case: a molecular tumour board or pathologist confirms or revises a childhood tumour's diagnosis from its expression profile (the descriptor: the compendia have been used "to infer molecular diagnosis"; Comitani et al., Nat Med 29:656, 2023, built such a classifier); fit approximate, since tumours of settled diagnosis stand in for the uncertain case. Regime grouped: each diagnosis comes mostly from one or two studies (neuroblastoma 169 of 217 paediatric from TARGET, Ewing sarcoma 62 of 89 from one study), so the study is a batch to check and the donor a group (SPLIT-3).
- Siblings and duplicates: `srbct_prediction` (`No`, `Trivial` and `Too Small`; Khan 2001, 83 samples) is the record it was found for; its classes here: neuroblastoma 221, Ewing sarcoma 101, rhabdomyosarcoma 193 (embryonal 95, alveolar 73, others 25), and no Burkitt lymphoma, so the four-class task cannot be rebuilt as it was. The TCGA part re-processes the tumours of `tcga_pancancer_tumor_type` and `tcga_lung_histology` (PROV-6 if both ship the same task); the paediatric cut (`pedaya` yes: 3,477 tumours, 111 diagnoses, 16 with at least 30) is a distinct task (PROV-7). Related: `target_pediatric_relapse_transcriptome` (TARGET, another target), `cns_tumor_methylation_classification` (diagnosis from methylation). External collections: none found.
- Better data: found as better data for `srbct_prediction`.
- Papers and pages: Beale et al. 2025 (PMC12222803); https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE294351; treehousegenomics.soe.ucsc.edu/public-data; Comitani et al. 2023.
- Metric: none found (the descriptor releases data and trains no classifier), so the fallback `log_loss`; inputs: `study_id` and `study_donor_id` as groups, never features.
- Risks for /add-dataset: diagnosis confounded with study (a batch shortcut, and a split by study removes whole classes from training: the grouping is a curator call); rare diagnoses below the floor (merge or drop, TP-5, TP-8); labels harmonised over 42 studies (check the merged classes, USE-5); per-sample log2(TPM+1), so no cohort-wide scaling (LEAK-30 holds); about 58,600 genes; overlap with the TCGA records if the whole compendium ships.
- Priority: gap + (multiclass is thin), use case 0 (named for research, no actor and decision), source + (a data descriptor and a GEO deposit), shape + (3,477 paediatric tumours with age, sex and study ids, grouped), risk - (study confounding, overlap with the TCGA records).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through better data for `srbct_prediction`.
- as published: 13,359 tumour RNA-seq datasets from 42 studies (TARGET, TCGA, Treehouse clinical sites, others), 58,581 genes as log2(TPM+1); metadata per sample: harmonized disease (192 values), ICD-O code, age at ...; target: tumour diagnosis (disease); for the SRBCT task, the subset neuroblastoma / Ewing sarcoma / rhabdomyosarcoma (embryonal, alveolar) / Burkitt lymphoma, or all ...; access: open (GEO, no access restrictions).
- Why: same task as srbct_prediction (diagnostic category of a pediatric tumour from its gene-expression profile), same feature kind (per-gene expression per sample), uniformly processed and traceable to a data descriptor
- Adds: RNA-seq instead of a 2001 cDNA array, open GEO deposit instead of an OpenML copy without original deposition, and far more tumours (counts per SRBCT class not verified: they are in the 169 KB clinical TSV, not downloaded); risks: study and site batch effects (group by study_id), TPM per sample so no cohort-wide scaling

**Assessment (AI, 2026-11-08):** size check for the large-datasets review: the paediatric and young-adult cut, 3,477 RNA-seq datasets of 3,229 donors x 58,581 genes (log2 TPM+1) plus age and sex, with 111 diagnoses, 27 of them with 10 or more donors; the call stands at priority 3. 366 of the cut's datasets are TCGA tumours.
- As published: GEO GSE294351 (public 2025-04-18; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE294351): "13359 consistently processed gene expression datasets from 42 studies", quantified with TOIL (RSEM 1.2.25, STAR 2.4.2a, GRCh38, GENCODE 23; overall design). The files are `GSE294351_Tumor-25.01-Polya_hugo_log2tpm_58581genes_2025-02-27.tsv.gz` (1.3 GB; 58,581 HUGO genes, log2(TPM+1)), `GSE294351_Tumor-25.01-Polya_ensembl_counts_60498genes_2025-03-03.tsv.gz` (1.2 GB; 60,498 Ensembl genes, RSEM expected counts) and the clinical TSV (169 KB, read in full): 13,359 rows x 12 columns (`th_dataset_id`, `age_at_dx`, `disease`, `icd_disease`, `organism`, `pedaya`, `sex`, `study_accession`, `study_dataset_id`, `study_donor_id`, `study_id`, `source_name`). The sources are TCGA 9,806, TARGET 1,340, Sequence Read Archive 713, St. Jude Cloud 708, EGA 202 and unavailable 452. `pedaya` is yes for 3,477, no for 9,621 and unknown for 261. The join is the expression columns to `th_dataset_id`. No QC subset of genes is named.
- The task's table: the `pedaya` cut has 3,477 rows (datasets) from 3,229 donors. The donor is `study_id` + `study_donor_id`, or the TH prefix where the donor id is unavailable (computed). 220 donors have more than one dataset (up to 7), so group by donor. Inputs: 58,581 genes + `age_at_dx` + `sex` (sex unavailable for 326) = 58,583. Classes: 111 diagnoses. 16 have 30 or more donors (3,060 datasets) and 27 have 10 or more (3,264 datasets; the smallest of these are hepatocellular carcinoma 17, dysembryoplastic neuroepithelial tumour 13, hepatoblastoma 12, synovial sarcoma 11 and breast invasive carcinoma 10). 71 diagnoses have fewer than 5 datasets. The largest are acute lymphoblastic leukaemia 880, acute myeloid leukaemia 452, glioma 348, osteosarcoma 220 and neuroblastoma 217 (all computed from the clinical table).
- Access: open on GEO, no login. GEO says the authors "released the expression values and metadata without access restrictions"; no licence is named. 1.3 GB for the TPM matrix of all 13,359 datasets; the paediatric columns are cut after the download.
- Changes the call: (1) Overlap with TCGA: 9,806 of the 13,359 datasets are TCGA (9,733 patients), the same tumours as `tcga_pancancer_tumor_type`. The paediatric cut holds 366 TCGA datasets (among them glioma 88, thyroid carcinoma 67, testicular germ cell tumour 61, cervical 22, pheochromocytoma and paraganglioma 22, melanoma 21) and 1,337 TARGET datasets; TARGET is also the source of `target_pediatric_relapse_transcriptome`, another target. These are distinct tasks (PROV-7). A tumour-type task over the whole compendium would be a version of the TCGA one (PROV-6). (2) Study confounding: of the 16 diagnoses with 30 or more donors, 5 come 90% or more from one study (Wilms tumour 0.91, thyroid carcinoma 0.94, rhabdoid tumour 0.96, testicular germ cell tumour 0.98, acute megakaryoblastic leukaemia 0.99). A split by study would remove these classes from training. Grouping by donor is the minimum (SPLIT-3), and the study grouping is the curator's call, as the screening said. The priority stays 3.
- Not checked: the TPM matrix itself (1.3 GB, not downloaded; the gene count comes from its file name); whether the 9,806 TCGA datasets are de-duplicated against TCGA aliquots as the descriptor says; the harmonised disease merges (USE-5).

CC (2026-11-08, Lennart): accepted for adding (`Yes`) in the screening review of the large candidates (most rows, most features).

CC (2026-12-02, Andrej): acute megakaryoblastic leukaemia stays a class of its own beside acute myeloid leukaemia, the source's 27 labels kept with the note on the hierarchy (review issue 3, ok, A).

CC (2026-12-03, Andrej): the patient's age and sex are dropped, as their missingness follows the study and marks the two classes St. Jude holds almost alone; the expression is the only input (review issue 2, change, B).

CC (2026-12-03, Andrej): every gene is kept; the saturation comes from lineage biology, and the study trace and the missing age and sex are handled by the split and by issue 2 (review issue 4, ok, A).

CC (2026-12-03, Andrej): the split holds out hospitals: the research studies (TARGET, St. Jude, TCGA, `THR*`) always train and the 11 clinical partner hospitals are tested in five sets of at least 33 datasets, TH02 paired with TH34; one repeat of five splits instead of SPLIT-33's 10 x 3, and the 2,956 research datasets never tested, both accepted (review issue 1, D).

CC (2026-12-03, Andrej): the split's declared basis is a tumour from a hospital the model has not seen, tested by the held-out partner hospitals (`UnseenGroup`); the walk's leaf, units held out with the other place untested, is listed as a departure in the split tree (review issue 7, c).

CC (2026-12-09, Andrej): the split's leaf is the split tree's place-set leaf (`L-PLACE.sets`: fixed sets of places held out, a fixed reference always trains), added for this design and shared by the three methylation and expression tumour-type datasets with held-out place sets; it replaces the departure listed before.

CC (2026-12-04, Andrej): `Selection Bias` is added: the model answers one of 27 common classes, the class floor drops 28% of the partner hospitals' tumours, and every label is settled; the label's source is stated as the descriptor gives it (review issue 6, b).

CC (2026-12-04, Andrej): the use case names the tumour as sent by a hospital the model has not seen, as the split tests it (chat).

CC (2026-12-03, Andrej): the compendium is typed as experimental results, banked tumour specimens without dates (review issue 5, ok, a).

CC (2026-12-03, Andrej): the record carries `Class-dependent Recording`, and all 27 classes stay, also those one study holds alone or almost alone (review issue 8, change, b).

CC (2026-12-04, Andrej): the 228 samples the source names as taken after the diagnosis (TARGET recurrent and post-treatment 02/04/40/41/42, TCGA recurrent 02, St. Jude relapse `_R` and autopsy `_A`) are dropped, as their label was known before the expression was recorded (SEL-7); 3,028 datasets of 2,935 patients remain (review issue 9, change, d).

CC (2026-12-09, Andrej): the class floor of 10 donors stays, with its reason rewritten: on the hospital split the rarer diagnoses would carry 22% to 62% of a linear model's log loss on 4% to 19% of the tested rows and raise the common classes' log loss (review issue 10, A).

**Assessment (AI, 2026-11-08):** distinct from tcga_pancancer_tumor_type (PROV-7): only the paediatric cut ships (3,477 datasets, 366 of them TCGA tumours); the whole compendium would be a version of the TCGA task (PROV-6).

**Assessment (AI, 2026-12-03):** `Class-dependent Recording` added (review issue 8, b). Fixed: the TPM written precision of TCGA and TARGET (every TPM on RSEM's grid) and the age's precision by study, and age and sex, whose missingness marked St. Jude's two classes, are dropped (issue 2). Kept with a note: the study's trace in the expression (within a diagnosis the study separates at median ROC AUC 0.97) and 11 of the 27 classes taken 90% or more from one study; on the expression alone a study's rows of shared classes lean towards its own classes by at most 0.006 (St. Jude), apart from THR11's 12 gliomas (0.11 against 0.014 towards the dysembryoplastic neuroepithelial tumour).

**Assessment (AI, 2026-12-04):** `Selection Bias` added (review issue 6, b). The class floor drops 116 of the 416 partner-hospital datasets (28%, 58 diagnoses, open ones such as `sarcoma` and `acute leukemia` among them) against 95 of the 3,061 research datasets (3%); 2,368 of the 3,256 shipped datasets come from TARGET, St. Jude and TCGA; every label is settled. A linear model's log loss is 0.116 on the research tumours and 0.443 on the partners' under a split by patient; the shipped split scores the partners only (task probe 0.492 to 0.808).

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (every TPM rounded alike, LEAK-13; the five THR49 second deposits dropped, SPLIT-24; both applied); disputed: SPLIT-1/SPLIT-23/LEAK-39 (patient vs study split), LEAK-15/USE-6 (age and sex missing by study), USE-5/TP-7 (AMKL beside AML), TP-3/CLEAN-22 (width); for the curator: issues 1-4. Priority 3: gap +, use case 0, source +, shape +, risk - (multiclass is thin; a tumour board's diagnosis, fit approximate; a Scientific Data descriptor with a GEO deposit; 3,256 rows x 54,573 features, grouped; diagnosis entangled with the study).

## Review

**Outcome:** added. The paediatric and young-adult cut of the Treehouse Tumor Compendium v25.01 PolyA (Beale et al.
2025, GEO GSE294351): the diagnosis of a childhood or young-adult tumour (27 classes) from its RNA-seq expression
(54,571 genes), 3,256 datasets of 3,010 patients; Treehouse's 11 clinical partner hospitals are held out in five test sets (300 datasets), the research studies always train. The AI recommends shipping it. On the held-out hospitals the task probe (10,000 genes drawn at random) gives log loss 0.492 for the best family (a linear model on selected genes, macro ROC AUC 0.982), 0.640 for LightGBM and 0.808 for a random forest, against 3.029 for the prior, so it ranks models (issue 4). Every gene is kept.
The panel's two fixes are applied. Every expression value is now rounded the same way. Our first fix had rounded only TCGA's and TARGET's values, which left them with more written decimals than the other studies, a mark of the source study that a model could read. And the five second deposits (THR49) of NCI sarcoma tumours, linked to their first deposit by similarity only, are dropped: 5 of 3,261 datasets, 3,256 remain. The scores
are no longer optimistic for a new hospital: the partner hospitals are held out (issue 1, D).

**Main points:** (partner hospitals held out, declared as `UnseenGroup`, age and sex dropped and every gene kept, the `Class-dependent Recording` marker with all 27 classes, typed as experimental results, decided 2026-12-03; `Selection Bias` and the use case's sending hospital, decided 2026-12-04; acute megakaryoblastic leukaemia kept as a class beside acute myeloid leukaemia, decided 2026-12-02). The 228 later samples whose diagnosis was already known are dropped (issue 9, d, decided 2026-12-04). The class floor of 10 donors stays, its reason now measured on the hospital split: lower floors add classes that carry two to five times their share of the log loss (issue 10, A, decided 2026-12-09). Nothing is open.

**Record judgment:** valid. A data descriptor in Scientific Data with a public GEO deposit, consistently processed
RNA-seq from 37 studies; the paediatric cut is a task of its own beside `tcga_pancancer_tumor_type` (336 TCGA rows of
young adults overlap). Fit approximate: tumours of settled diagnosis, diagnosed from scratch, stand in for the case a
tumour board brings. Priority 3: gap +, use case 0, source +, shape +, risk -.

**Issues for Lennart:**

1. **Hold out patients, not studies, with the optimism stated?**

   * **Problem:**
     - Within a diagnosis, the expression tells one study from another at a median ROC AUC of 0.97.
     - Holding out the study instead of the patient lowers accuracy from 0.984 to 0.85 (TARGET's acute myeloid leukaemia falls from 0.98 to 0.35; without it, 0.945).
     - So the scores under the patient split are optimistic for a hospital whose sequencing the compendium does not hold.
   * **Effect on the task:** models are ranked on new patients of known studies; part of what they learn is the study[^s1].
   * **Experiments:** logistic regression on 100 principal components, out of fold by patient (29 study pairs, 0.75 to 1.00); leave one study out where a class keeps 30 or more training datasets (2,345 datasets). With its largest study held out glioma keeps 0.91 (0.98), neuroblastoma 0.99 (1.00), osteosarcoma 0.99 (0.99).
   * **Consistency:** `sarcoma_methylation_classification` (2026-10-22) kept the patient split against a site batch[^p1]. The same call is open as issue 3 of `tcga_pancancer_tumor_type` and is taken in `cns_tumor_methylation_classification` (patient split kept, optimism stated): decide the three alike.
   * **Panel:** the advocate, both auditors, the practitioner and the precedent checker are for the patient split; the critic accepts it if the numbers stay in the splits comment and the three are decided together. A cross-study variant is a second dataset, not a fix.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Patient split, optimism stated | 10 x 3-fold grouped by patient; the splits comment gives the 0.984 to 0.85 drop | every class trained and tested; matches the sarcoma call | scores optimistic for a new hospital |
     | B | Split by study | hold out whole studies | stands for a new hospital | 11 of 27 classes come 90% or more from one study and leave training when it is tested |
     | C | A as shipped plus a cross-study variant | a second dataset over the classes several studies hold | measures transfer across studies | a second dataset to curate; fewer classes |
     | D | Partner hospitals held out (implemented) | the research studies always train; the 11 Treehouse partner hospitals are tested in five held-out sets (TH40, TH27, TH03, TH02 + TH34, TH06 + TH38 + TH16 + TH04 + TH44 + TH46), each at least 33 datasets | tests a new hospital with a clinic's case mix; every class trains in every split | 300 of 3,256 datasets scored, 23 classes; 5 splits instead of 30; a split no definition has used yet |

   **Andrej (2026-12-02, discuss):** In general, this sounds too optimistic. Think about whether such a good performance even is realistic for this task

   **Answer (AI, 2026-12-02):** the score is in line with what the field reports for the common childhood tumour types: a published classifier trained on the same compendium (Treehouse, TARGET, St. Jude, TCGA) reaches a macro F1 of 0.997 in cross-validation, and the optimism that is ours lies in the study (accuracy 0.967 to 0.944, log loss 0.135 to 0.259 with the study held out) and in the 27 common, settled diagnoses, not in the level itself.
     - Published classifiers of childhood tumours from RNA-seq:

       | Classifier | Data | Validation | Score |
       |---|---|---|---|
       | OTTER (Comitani et al., Nat Med 29:656, 2023) | 13,313 samples, 455 classes; Treehouse, TCGA, TARGET, St. Jude, GTEx | 5 x 5-fold cross-validation on the reference | macro F1 0.997, median macro AUPRC 0.955 |
       | OTTER | same | held-out test set, major paediatric malignancies | mean AUPRC above 0.99 |
       | OTTER | prospective cohort of one hospital (163 tumours, any diagnosis) | against the pathologist | 65.6% concordant; 88.9% matched or refined |
       | M&M (Wallis et al., eBioMedicine 111:105506, 2025) | 52 tumour types, one centre's reference | internal / external (KidsFirst) | precision 99% / 98%, recall 76% / 77% (confident calls only) |
       | CanID (bioRxiv 2025.08.20.671349, preprint) | 3,203 samples, 51 subtypes | three independent cohorts | accuracy 99% (solid), 92-93% (haematological) |
       | This task, linear model | 3,256 datasets, 27 classes | patient split, 10 x 3 | accuracy 0.965, log loss 0.146, macro ROC AUC 0.9985 |

     - Why so high is plausible: the 27 classes are mostly different lineages (leukaemias, brain tumours, bone and soft-tissue sarcomas, kidney, liver, adult-type carcinomas), and 42 textbook lineage markers alone (PTPRC, MPO, GFAP, PHOX2B, MYOD1, WT1, TG and others) reach accuracy 0.929 and macro ROC AUC 0.994 (issue 4). The hard pairs are where the field's numbers drop too: glioma against the dysembryoplastic neuroepithelial tumour, the NOS embryonal class, hepatoblastoma against hepatocellular carcinoma, the two myeloid leukaemias.
     - Patient split against leave-one-study-out (option B with the study as group): logistic regression (C = 0.05) on the 500 most variable genes of the training side with age, sex and their flags. A study's datasets are scored when their class keeps 10 or more donors in the other studies: 2,668 of 3,256 datasets.

       | Class | Datasets (studies) | Accuracy, patient | Accuracy, study out | Log loss, patient | Log loss, study out | Study out, called as |
       |---|---|---|---|---|---|---|
       | acute lymphoblastic leukaemia | 880 (10) | 0.988 | 0.983 | 0.035 | 0.141 | acute myeloid leukaemia 14 |
       | acute myeloid leukaemia | 452 (9) | 0.989 | 0.931 | 0.049 | 0.221 | megakaryoblastic leukaemia 21 |
       | glioma | 347 (19) | 0.968 | 0.939 | 0.152 | 0.264 | dysembryoplastic tumour 7 |
       | osteosarcoma | 220 (13) | 0.986 | 0.977 | 0.074 | 0.121 | lymphoma 2 |
       | neuroblastoma | 217 (7) | 0.977 | 0.977 | 0.125 | 0.203 | pheochromocytoma 1 |
       | medulloblastoma | 118 (11) | 0.975 | 0.983 | 0.151 | 0.152 | |
       | ependymoma | 101 (9) | 0.891 | 0.772 | 0.334 | 0.806 | glioma 20 |
       | embryonal rhabdomyosarcoma | 93 (9) | 0.957 | 0.935 | 0.369 | 0.434 | alveolar 3 |
       | Ewing sarcoma | 83 (10) | 0.916 | 0.892 | 0.307 | 0.474 | osteosarcoma 4 |
       | alveolar rhabdomyosarcoma | 72 (8) | 0.889 | 0.875 | 0.370 | 0.543 | embryonal 7 |
       | adrenocortical carcinoma | 33 (6) | 1.000 | 0.970 | 0.160 | 0.266 | |
       | Wilms tumour | 13 of 143 | 0.615 | 0.538 | 1.231 | 1.189 | osteosarcoma 4 |
       | all scored datasets | 2,668 | 0.967 | 0.944 | 0.135 | 0.259 | |

     - The largest drops are single studies: TARGET's acute myeloid leukaemia 0.989 to 0.939 (called the megakaryoblastic type, which St. Jude alone holds), THR37's ependymomas 0.846 to 0.231, St. Jude's gliomas 0.992 to 0.908, THR08's acute myeloid leukaemias 0.889 to 0.333.
     - 588 datasets cannot be scored with their study held out: cervical, breast, melanoma and the dysembryoplastic tumour (one study each) and almost all of the megakaryoblastic leukaemia, choroid plexus carcinoma, thyroid, testicular, pheochromocytoma, rhabdoid and Wilms datasets. A study split leaves them without training data, so B cannot test them either.
     - The drop depends on the model: the earlier figure (0.984 to 0.85, TARGET's acute myeloid leukaemia 0.35) came from 100 principal components and a stricter class rule; with 500 genes the drop is 0.023 in accuracy, and log loss nearly doubles.

   **Andrej (2026-12-03, chat):** hold out hospitals: a fixed set of studies always trains and the hospitals are tested, with as many test splits as the minimum test size allows; only the partner hospitals on the test side, TH02 paired with TH34.

   **Answer (AI, 2026-12-03):** option D added. On the 300 partner datasets, holding out the hospital costs the linear model nothing (log loss 0.442 against 0.443 under the patient split), while LightGBM loses 0.27; the model families separate more than under A. The shipped scores are high because 91% of the scored rows come from the research programmes, which are three times easier than a partner hospital's tumours (log loss 0.116 against 0.443 under A), not because the patient split lets a hospital's trace through.
     - The hospitals: TARGET, St. Jude, TCGA and the 24 research studies (`THR*`) always train; the partner hospitals are the test side. A test set holds at least 33 scored datasets (SPLIT-14's minimum): TH40, TH27 and TH03 stand alone, and the other eight hospitals hold 93 datasets, enough for two sets and not three, so five sets is the most. TH02 holds only glioma and is paired with TH34. No test patient has a dataset outside the test hospital.

       | Set | Hospitals held out | Datasets | Patients | Classes | Linear: accuracy, log loss | LightGBM: accuracy, log loss | Prior log loss |
       |---|---|---|---|---|---|---|---|
       | 1 | TH40 | 79 | 66 | 19 | 0.848, 0.690 | 0.823, 1.052 | 3.254 |
       | 2 | TH27 | 74 | 59 | 13 | 0.932, 0.334 | 0.946, 0.483 | 2.939 |
       | 3 | TH03 | 54 | 37 | 15 | 0.926, 0.328 | 0.870, 1.768 | 3.458 |
       | 4 | TH02, TH34 | 57 | 53 | 9 | 0.982, 0.301 | 0.965, 0.264 | 2.636 |
       | 5 | TH06, TH38, TH16, TH04, TH44, TH46 | 36 | 35 | 12 | 0.889, 0.516 | 0.833, 0.997 | 2.858 |

     - The same 300 datasets under both splits (linear: logistic regression, C = 0.05, on the 500 most variable genes of the training side with age, sex and their flags, A over 10 x 3; LightGBM: 300 trees on the 1,000 most variable genes, A over 3 x 3; paired by dataset):

       | Split | Linear: accuracy, log loss | LightGBM: accuracy, log loss | Linear minus LightGBM, log loss (SE) |
       |---|---|---|---|
       | A, patient | 0.917, 0.443 | 0.890, 0.619 | -0.175 (0.077) |
       | D, partner hospitals held out | 0.913, 0.442 | 0.890, 0.884 | -0.442 (0.139) |
       | D minus A, log loss (SE) | -0.001 (0.009) | +0.266 (0.110) | |

     - Under A the research programmes' datasets score log loss 0.116 (accuracy 0.970, 2,956 datasets) and the partner hospitals' 0.443 (0.917): the clinic's tumours are the hard ones (Wilms tumour 0.50 accuracy, hepatoblastoma 0.75, the NOS embryonal class 0.00).
     - Per set the linear model beats LightGBM in four of five, by more than 1.5 SE in sets 1 and 3; set 4 goes the other way within its SE (0.037, 0.031). With 36 to 79 datasets per set the per-split scores are noisy, so the ranking rests on the pooled 300.
     - Not tested: cervical, melanoma, breast and the dysembryoplastic tumour (no partner holds them) and 10 classes with 3 or fewer partner datasets; they train in every split. LightGBM is untuned and ran with one seed.

   * **Recommendation:** D: it tests the case the use asks for (a partner hospital's new tumour, with a clinic's case mix), costs the linear model nothing against A on the same tumours, and separates the model families more; A's level comes from the research cohorts' easier case mix (issue 6), which D leaves out of the score. It is a departure from SPLIT-33's 10 x 3 (five fixed sets give nothing to repeat), for the curator's CC line, and a split no definition has used, for a reviewer. If D is not taken, A with the splits comment's numbers replaced by today's (accuracy 0.967 to 0.944 and log loss 0.135 to 0.259 with the study held out, 588 datasets not testable that way); C stays the way to score transfer across studies. **Decision:** A, B, C or D?

   **Notes for the AI:** on D, write `_make_splits` with the five sets above as the test sides (research studies always train; drop from training any dataset of a test patient), one repeat of five splits; accept `splits_rows_never_tested` for the 2,956 research datasets as `bacteria_id_raman` does for its reference isolates, with the reason in the splits comment; record the SPLIT-33 departure with a CC line; replace the splits comment's numbers with the tables above; take issue 7's option c; re-run `dataset check`, the task probe and the split tests. On B or C, the splits need a study column kept as the group (`study_id`), never as a feature; re-run the task and group probes. Apply the same choice to `tcga_pancancer_tumor_type` issue 3 and `cns_tumor_methylation_classification` (its chip-split change) unless the curator sets them apart.

   **Andrej (2026-12-03, chat):** take D and 7c, implement the split.

   **Resolved (2026-12-03, Andrej):** D. dataset.py: `_make_splits` returns one repeat of five splits whose test sides are the partner sets of `PARTNER_SETS` (TH40 79 datasets, TH27 74, TH03 54, TH02 + TH34 57, TH06 + TH38 + TH16 + TH04 + TH44 + TH46 36); every other dataset trains. The donor's studies are read from the clinical table, and the split asserts that no test patient has a dataset outside the held-out hospitals and that every set holds 33 datasets or more. `splits_rows_never_tested` (the 2,956 research datasets) and `splits_dimensions_off_protocol` (5 splits, not 10 x 3) are accepted with the reason, and so is `splits_class_missing` (the sets hold 19, 13, 15, 9 and 12 of the 27 classes, a hospital's case mix); the splits comment, the task summary's split and fit, the grouping definition and the notes on the class floor and the study are rewritten. `dataset check`: 0 errors. Task probe on the five splits (10,000 of the genes, drawn at random):

     | Family | Log loss | Macro ROC AUC |
     |---|---|---|
     | prior | 3.029 | 0.500 |
     | linear on selected genes | 0.492 | 0.982 |
     | linear | 0.507 | 0.984 |
     | LightGBM | 0.640 | 0.974 |
     | random forest | 0.808 | 0.975 |

     The best family against the random forest: +0.105 skill (paired SE 0.017). `tcga_pancancer_tumor_type` and `cns_tumor_methylation_classification` are not changed here.

   [^p1]: Precedent: `sarcoma_methylation_classification`, 2026-10-22, IID by patient kept against the site batch.
   [^s1]: **SPLIT-1** (Must): the split is the one that most closely mirrors the real-world application. **SPLIT-23** (Must): the source's use case decides what one prediction is and what is known about a new group. **LEAK-39** (Must): rows of one class recorded through a separate route, found by a recording fingerprint, are dropped when models recognise them and the route cannot be aligned.

2. **Keep age and sex although their missingness follows the study?**

   * **Problem:**
     - St Jude's deposit gives no age for 282 of its 695 datasets, and four other studies give no age or no sex at all.
     - So a missing age marks the two classes St Jude holds alone: acute megakaryoblastic leukaemia (89% missing) and choroid plexus carcinoma (96%), at ROC AUC 0.90 and 0.92 alone.
     - A tumour board always knows the patient's age and sex, so this missingness is not realistic.
   * **Effect on the task:** small: age and sex as values lower the log loss from 0.193 to 0.189, the missing indicators on top to 0.183 (3%); for acute megakaryoblastic leukaemia from 0.365 to 0.270.
   * **Experiments:** logistic regression on 100 principal components, first fold of 3 repeats; the task gamer measured about 0.006 for the same features, matching.
   * **Consistency:** no precedent; the curator left calls on values missing or filled by route open for the cross-dataset review, and the call is taken here per dataset[^a2].
   * **Panel:** the builder, the advocate and the task gamer ("defensible") keep both; the critic and the practitioner find the missingness unrealistic, and the critic asks for an explicit call[^a1].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep age and sex, with the note | both as inputs, missing as missing; the curation comments name the leak | real inputs a tumour board uses; gain from the missingness is 3% | a model can partly read the study from missingness |
     | B | Drop age and sex (implemented) | expression only | no missingness mark | loses their own signal (0.193 to 0.189) |
     | C | Drop the 505 datasets with a missing age or sex | age and sex kept, every row has both | no missingness mark; age and sex stay | removes 83 of 93 megakaryoblastic leukaemia and 25 of 26 choroid plexus carcinoma datasets, so both classes fall below the floor |

   **Andrej (2026-12-02, discuss):** This missingness might not be realistic, but to me it seems like this is a huge leak, which is a lot worse than less realism

   **Answer (AI, 2026-12-02):** it is a leak: a model trained with the missing flags gets worse than one without age and sex once every age is given, as in use (log loss 0.162 against 0.152; megakaryoblastic leukaemia 0.669 against 0.267), because it learnt the study's empty field as a sign of St. Jude's two classes.
     - Missing age and sex follow the study: St. Jude (THR24) leaves the age empty for 282 of 695 datasets and the sex for 200; THR15, THR31 and THR37 never give the age, THR08 never the sex; 505 datasets miss one or both. 89% of the megakaryoblastic leukaemia and 96% of the choroid plexus carcinoma datasets miss the age, against 15% to 17% of the next classes.
     - The two flags alone: log loss 2.466 against 2.582 for the class shares (accuracy 0.289 against 0.270), but ROC AUC 0.879 for the megakaryoblastic leukaemia and 0.920 for the choroid plexus carcinoma.
     - With and without age, sex and their missingness, on the shipped split (linear model on the 500 most variable genes, 10 x 3 folds; LightGBM on the 1,000 most variable, 3 x 3 folds):

       | Model | Log loss, all | Log loss, the 505 rows missing a value | Log loss, megakaryoblastic leukaemia | Accuracy, megakaryoblastic leukaemia |
       |---|---|---|---|---|
       | Linear, genes only | 0.1522 | 0.2140 | 0.267 | 0.914 |
       | Linear, age and sex as values (missing imputed) | 0.1504 | 0.2115 | 0.258 | 0.914 |
       | Linear, values and missing flags (as shipped) | 0.1457 | 0.1863 | 0.187 | 0.957 |
       | Linear as shipped, every flag set to present at test | 0.1616 | 0.2890 | 0.669 | 0.774 |
       | LightGBM, genes only | 0.2178 | 0.3321 | 0.539 | 0.849 |
       | LightGBM, age and sex imputed by the median | 0.2102 | 0.3361 | 0.533 | 0.860 |
       | LightGBM, age and sex with missing as missing | 0.1990 | 0.2748 | 0.243 | 0.903 |

     - The missingness gives 3% of the linear model's log loss and 5% of LightGBM's, 28% and 54% for the megakaryoblastic leukaemia: a gain no model has in use, where a tumour board always knows the age. The ages and sexes themselves add 1% (linear) and 3.5% (LightGBM).
     - Earlier work called the 3% small and kept it; measured per class and against the use, it is the one input whose signal comes from the recording, not the tumour.

   * **Recommendation:** B, drop age and sex: their own signal is 1% to 3.5% of the log loss, the missingness is a study marker that inflates two classes by 28% to 54%, and C would empty both classes. **Decision:** A, B or C?

   **Notes for the AI:** on B, drop `age_at_diagnosis` and `sex` in `_clean`, update `known`, the curation comments and the notes on age; re-run `dataset check` and the task probe.

   **Andrej (2026-12-03, change):** Option B: Drop age and sex.

   **Resolved (2026-12-03, Andrej):** change to B, drop age and sex. dataset.py: `_clean` no longer builds `age_at_diagnosis` and `sex`, so the expression's 54,571 genes are the only inputs (3,256 datasets, 27 classes as before); `known`, `changes`, the prediction point, the features bullet and the dropped columns are updated, and the age, sex and "age and sex are missing by study" notes are replaced by one dropped-columns note with the measurements of this issue. The age's rounding to whole years goes with it.
     - Dataset check: 0 errors, 0 warnings. Probes on the rebuilt table (10,000 of the 54,571 genes drawn at random, 30 shipped splits for the task probe):

       | Probe | Result |
       |---|---|
       | Leak: missing indicator alone | none left (no column has a missing value) |
       | Leak: all features, macro ROC AUC | 0.986 |
       | Task: log loss, dummy / linear / LightGBM / random forest | 2.582 / 0.155 / 0.259 / 0.431 |
       | Task: spread linear to random forest | 0.106 (paired SE 0.002) |
       | Task: flags | solved (macro ROC AUC 0.999), few minority (3 rows of the smallest class in a test fold) |

   [^a2]: Earlier call: the curator's decisions on the large datasets (Lennart, 2026-11-09) kept the rule question on late or missing values open for a cross-dataset review.
   [^a1]: **LEAK-15** (Must): a recording artefact that runs through several features that matter in practice and cannot be undone retires the dataset; a subset does not help when it also separates same-label rows. **USE-6** (Must): anything known at the prediction point is a legitimate input.

3. **Keep acute megakaryoblastic leukaemia as a class beside acute myeloid leukaemia?**

   * **Problem:**
     - Acute megakaryoblastic leukaemia (88 patients, 99% from St Jude) is a subtype of acute myeloid leukaemia in the WHO classification, yet a class of its own here.
     - Log loss charges a call of the parent type in full.
   * **Effect on the task:** the two myeloid classes separate well under the patient split (4 of 452 and 7 of 93 confused), so the class mostly costs on borderline cases.
   * **Consistency:** decide alike with `tcga_pancancer_tumor_type` issue 2 (colon and rectum adenocarcinoma) and `sarcoma_methylation_classification`, which merged myxofibrosarcoma and undifferentiated pleomorphic sarcoma[^c1].
   * **Panel:** the practitioner keeps it (it has its own management); the precedent checker points to the sarcoma merge; all agree to decide it alike with the siblings.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the source's labels, with a hierarchy note (implemented) | 27 classes as harmonised by the source; the note names the subtype and the catch-all classes | the source's labels; the subtype is treated differently | a subtype beside its parent |
     | B | Merge into acute myeloid leukaemia | 26 classes | no parent and child as rivals | loses a distinction clinicians make; departs from the source |

   * **Recommendation:** A. **Decision:** A or B?

   **Notes for the AI:** on B, map `acute megakaryoblastic leukemia` to `acute myeloid leukemia` in `_clean` before the class floor, cite the WHO hierarchy (TP-7), update the counts and re-run `dataset check` and the task probe.

   [^c1]: **USE-5** (Must): predict what the actor would act on, at the resolution they act on it. **TP-7** (Must): when the definition builds the target itself (merged or dropped classes), use an established convention.

   **Resolved (2026-12-02, Andrej):** the ok mark: as implemented (A), keep the source's labels with a hierarchy note. Nothing changed: the definition already keeps the 27 labels and names the subtype and the catch-all classes in its notes.

4. **Keep all 54,571 genes although the task is close to saturation?**

   * **Problem:**
     - Logistic regression reaches 0.965 accuracy and a macro ROC AUC of 0.999, and the blind reviewer proposes a filtered gene set.
     - Log loss still spreads the model families from 0.140 to 0.385 (paired standard error 0.004).
   * **Effect on the task:** none if kept; a filter would make a narrower, different dataset.
   * **Consistency:** the `coad_colon_adenocarcinoma` precedent[^p2] and the curator's acceptance of this record as a large-features candidate (2026-11-08)[^w1].
   * **Panel:** the blind reviewer for a filtered set; every other agent against.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep every gene (implemented) | 54,571 genes; only all-zero and copied genes dropped | the width is the point of a large-features dataset; families still spread | heavy for some models |
     | B | Filtered gene set | keep the most variable genes | lighter | width is no reason to drop columns; a different task |

   **Andrej (2026-12-02, discuss):** Before deciding this we need to find the cause of saturation. It is 100% a leak.

   **Answer (AI, 2026-12-02):** the saturation comes from lineage biology, not from a leak in the expression: 42 textbook lineage markers alone reach a macro ROC AUC of 0.994 (accuracy 0.929), no sample has a near-copy of another patient, and the study trace the expression carries costs 0.023 in accuracy when the study is held out; the one leak found is the missing age and sex (issue 2).
     - Feature sets, logistic regression, patient split (3 x 3 folds) and with the study held out (the 2,668 datasets of issue 1); "study" is the 9-way study label predicted from the same genes (balanced accuracy):

       | Genes | Accuracy, patient | Macro ROC AUC | Accuracy on the 2,668, patient | Same, study held out | Study, balanced accuracy | Within acute lymphoblastic leukaemia, TARGET vs the rest (ROC AUC) |
       |---|---|---|---|---|---|---|
       | 500 most variable | 0.960 | 0.998 | 0.967 | 0.944 | | 0.999 |
       | 42 lineage markers | 0.929 | 0.994 | 0.941 | 0.830 | | |
       | 14 housekeeping (ACTB, GAPDH, B2M, 11 of Eisenberg and Levanon) | 0.743 | 0.972 | 0.767 | 0.528 | 0.480 | 0.986 |
       | 36 mitochondrial | 0.575 | 0.915 | 0.623 | 0.290 | 0.368 | 0.985 |
       | 1,000 near-silent (mean log2 TPM below 0.05) | 0.885 | 0.982 | 0.901 | 0.765 | 0.625 | 0.964 |
       | 9 sex-chromosome (XIST, RPS4Y1, ...) | 0.423 | 0.847 | 0.475 | 0.301 | 0.233 | 0.935 |
       | 14 random, three draws | 0.62 to 0.69 | 0.939 to 0.955 | 0.67 to 0.74 | 0.37 to 0.51 | 0.26 to 0.42 | 0.75 to 0.98 |

     - Genes without a tissue role carry the study (TARGET's leukaemias told from the others at 0.96 to 0.99) and lose a third of their accuracy when it is held out, so a study shortcut exists; the full gene set loses 0.023, so most of its score transfers across studies.
     - Near-copies: correlation over the 5,000 most variable genes. No two datasets of different patients reach 0.99, one pair reaches 0.98, 10 reach 0.97. A patient's other datasets correlate at a median 0.905, the nearest other patient's at 0.911, so no hidden second sample of one patient sits across the split. The accuracy is the same without the 2 datasets with a training neighbour above 0.98 (0.9653). The nearest other patient has the same class for 95% of datasets, the same study for 84%.
     - Ids and sex: the inputs are the genes, the age and the sex; no id, study or file name is a feature. The sex genes name the classes of one sex (testicular 0.985, cervical 0.956, breast 0.874), which is biology.
     - Where saturation cannot be tested: the 588 datasets of classes one study holds (issue 1); their scores (thyroid, testicular, cervical, melanoma, breast all 1.000 under the patient split) are adult carcinomas of distinct organs, which the lineage markers also separate (0.80 to 0.99).

   * **Recommendation:** A: the cause is biology, and no gene filter would remove the study trace, which issue 1 (the split) and issue 2 (the missing age and sex) handle. **Decision:** A or B?

   [^p2]: Precedent: `coad_colon_adenocarcinoma`, 2026-10-15 (Lennart), ships 36,355 features; a model's input cap is never an argument.
   [^w1]: **TP-3** (Must): if tuned methods spread, keep the dataset. **CLEAN-22** (Must): columns leave for what they are, never for how many there are.

   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (A), keep every gene. Nothing changed for this issue: the 54,571 genes stay; the one leak the answer found, the missing age and sex, is removed under issue 2.

5. **Type the compendium as experimental results rather than as a growing catalogue?**

   * **Raised (AI, 2026-12-01):** in the port of the definition onto main's split decision tree and collection types; the record now carries `Experimental Results`, and the donor split ships unchanged as that type's leaf.
   * **Problem:**
     - Every record needs one collection type: the rows are banked tumour specimens of patients, without dates, which the rules type as experimental results, as for `tcga_pancancer_tumor_type` and `sarcoma`[^type].
     - Treehouse has released its tumour compendium in successive versions, which reads like a growing catalogue.
     - Typed as a catalogue, the tree would hold out a family key such as the study, the split issue 1 weighs as its option B, so the donor split that ships would become a departure for a reviewer[^cat].
   * **Effect on the task:** none on the data or the scores; the type decides under which leaf of the tree the split is declared, and issue 1 decides the split itself.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Experimental results (implemented) | the record's type; the donor split declared as whole patients held out, time basis `Timeless` | the rule for patient data without dates; matches the two TCGA siblings; the shipped split is the leaf | the compendium's later versions are not read as a growing source |
     | b | Expanding science catalogue | the record's type changes; the split follows the catalogue's family-key step | reads the compendium as the growing resource it is | the rows are a closed deposit of finished studies; the donor split becomes a departure unless issue 1 takes the study split |

   * **Recommendation:** a; issue 1 settles the split on its own. **Decision:** a or b?

   **Notes for the AI:** a keeps the record's `Experimental Results` tag and the split of issues 1 and 7 (partner hospitals held out, `UnseenGroup`, since 2026-12-03). On b: swap the record's tag for `Expanding Science Catalogue` through the store API; with issue 1 at B, group on the study with `split_leaf = "L-FAMILY.key"` and `TimeBasis("UnseenGroup", ...)`; with issue 1 at A, the donor split is a departure, for a reviewer to add to the split tree's departure table. Re-run the split and collection-type tests.

   **Resolved (2026-12-03, Andrej):** the ok mark: as implemented (a), experimental results. Nothing changed: the record keeps `Experimental Results`, and the split is the one issues 1 and 7 decided (partner hospitals held out, `UnseenGroup`).

   [^type]: **SPLIT-34**: patient data without dates is experimental results when the data has no time dimension (a tumour's type measured on banked specimens); a catalogue is the growing database or programme itself, not a one-off deposit or a closed programme.
   [^cat]: **SPLIT-36** and **SPLIT-37**: a catalogue whose use case stays with items like those it holds takes the family-key step, which holds out whole families such as a site or a survey.

6. **Mark the record `Selection Bias`, as its rows are settled diagnoses of research cohorts with the rare diagnoses left out?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules (the selection-bias pattern, the field check of a score and the use-case rule amended on 2026-11-11); decided alike with `sarcoma_methylation_classification` issue 7, `tcga_pancancer_tumor_type` issue 5 and `cns_tumor_methylation_classification` issue 4, opened today; nobody raised it before.
   * **Updated (AI, 2026-12-04):** rewritten for the split of issue 1 (D, partner hospitals held out), with the class floor counted by hospital type and the label's source checked against the descriptor's full text; the earlier text quoted the split by patient.
   * **Problem:**
     - The class floor removes the clinic's tumours, not the research cohorts': it drops 116 of the 416 partner-hospital datasets (28%, 58 diagnoses) against 95 of the 3,061 research datasets (3%). Among the partners' dropped datasets are the open diagnoses a tumour board meets: `sarcoma` (6), `undifferentiated sarcoma NOS` (5), `acute leukemia` (5), and rare entities such as desmoplastic small round cell tumour, malignant peripheral nerve sheath tumour and inflammatory myofibroblastic tumour (3 to 4 each).
     - So the five test sets score the partners' tumours of the 27 common classes only (300 datasets): the model always answers one of 27, so a tumour of any other diagnosis gets a wrong class with no way to say "none of these".
     - Training comes from research programmes: 2,368 of the 3,256 datasets are TARGET (1,337), St. Jude (695) and TCGA (336), whose protocols enrol tumours with a confirmed diagnosis.
     - Every row has a settled diagnosis, also at the partners; the uncertain moment the use case describes is not in the data.
     - The record carries no `Selection Bias`, which the selection-bias pattern gives for "only typical or confirmed cases"[^sb6]; `tcga_pancancer_tumor_type` (2026-12-02) and `cns_tumor_methylation_classification` (2026-12-03) took it.
   * **Background:**
     - The label's source: the descriptor says only that "the diseases are harmonized" by named Treehouse authors, and that harmonised values "are determined by Treehouse researchers when they are not provided" (Beale et al. 2025, Metadata processing). It does not say where each sample's diagnosis comes from, nor describe any diagnosis assigned or changed from the expression; its expression map is used to check metadata such as library preparation. One clinical case is told: Treehouse's comparative analysis placed a teratoma with gliomas, and histology then confirmed glial features (Technical Validation); whether the compendium's label changed is not said.
     - The work-up that usually sets these diagnoses reads many of the same genes on the same tumour: flow cytometry of surface markers for the leukaemias, staining for lineage markers in solid tumours, a fusion test (often RNA-seq) for alveolar rhabdomyosarcoma, Ewing and synovial sarcoma. 42 textbook lineage markers alone reach accuracy 0.929 against 0.965 with every gene (issue 4). The task therefore scores agreement with that work-up; a classifier in clinical use does the same[^use6].
     - An earlier version of this issue called the label a work-up "apart from the RNA-seq"; the descriptor does not support that, and the overlap above stands against it.
   * **Effect on the task:** the selected rows make the score easier by a measured factor; the split of issue 1 removes part of it.

     | Rows scored | Split | Datasets | Log loss, linear | Source |
     |---|---|---|---|---|
     | Research cohorts | by patient (10 x 3) | 2,956 | 0.116 | issue 1 answer, with age and sex |
     | Partner hospitals | by patient (10 x 3) | 300 | 0.443 | same run |
     | Partner hospitals | D (5 sets) | 300 | 0.442 | same run |
     | All rows | by patient, 30 splits | 3,256 | 0.161 (linear), 0.159 (selected linear) | task probe, 2026-12-03 |
     | Partner hospitals | D, shipped | 300 | 0.507 (linear), 0.492 (selected linear) | task probe, 2026-12-03, genes only |

     - Same tumours, either split: 0.443 and 0.442, so the gap between 0.16 and 0.49 is the case mix of the rows scored, not the split.
     - What D leaves: settled labels only, the 27 common classes only (28% of the partners' tumours dropped), and four classes no partner sends (cervical, breast, melanoma, dysembryoplastic neuroepithelial tumour), which train but are never tested.
   * **Unknown:** the field's figure for a clinic's series (Comitani et al. 2023 report 65.6% concordance with the pathologist on 163 prospective tumours of one hospital, any diagnosis; issue 1 answer) is on all diagnoses, so it is not comparable with a score on the 27 common ones.
   * **Consistency:** `sarcoma` and `lung_adenocarcinoma_metastasis` carry the marker with an approximate fit; `lung_cancer` was retired because the slide settles its label[^tp11_6].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Approximate fit, no marker | `fit_reason` names settled diagnoses and the dropped rare ones | no change | the 28% of the partners' tumours the floor drops goes unmarked; departs from the two siblings |
     | b | Add `Selection Bias` (implemented) | the marker; an Assessment line with the counts above; `fit_reason` names the closed set of 27 classes and the label's source as the descriptor gives it | same as `tcga_pancancer_tumor_type` and `cns_tumor_methylation_classification`; names the gap | the task stays closed-world |
     | c | Retire like `lung_cancer` | `No (Retired)`, `No Good Target / Scientific Discovery` | no task scored on settled, common cases only | expression diagnosis is in clinical use and scores agreement with the work-up as such a classifier would; departs from the siblings |
     | d | b, plus an "other diagnosis" class | b, and the diagnoses below the floor kept as one class (211 datasets, 116 of them the partners') | the test asks the open question a clinic has | a class of 84 unrelated diagnoses has no convention (TP-7) and no biology of its own; every sibling ships closed classes |

   * **Recommendation:** b; a concern flag that leaves the verdict, decided as the two siblings were; the corrected label source goes into `fit_reason` and the curation notes either way. **Decision:** a, b, c or d?

   **Notes for the AI:** on b, add `Selection Bias` to `decision_markers`, an Assessment line (the floor drops 116 of 416 partner datasets and 95 of 3,061 research ones; 2,368 of 3,256 from TARGET, St. Jude and TCGA; the log losses above), a clause in `fit_reason` (27 common classes, settled labels) and the label-source sentence in the curation notes, a CC line. On c, `No (Retired)` with the marker and a CC line, `v2_path` cleared, the folder removed. On d, b plus an `other diagnosis` class in `_clean` from the diagnoses below the floor; re-run `dataset check` and the task probe.

   **Andrej (2026-12-04, chat):** b.

   **Resolved (2026-12-04, Andrej):** b. Record: `Selection Bias` in `decision_markers`, an Assessment line with the counts and log losses, a CC line. dataset.py: `fit_reason` names the 27 common classes and the 28% of the partners' tumours the floor drops; the target bullet of the curation notes gives the label's source as the descriptor states it and the floor's drop by hospital type; the use case names the sending hospital (chat, same day). No rows, classes or splits change.

   [^sb6]: **Selection bias** (selection.md, Patterns; Andrej, 2026-10-20): rows not drawn from the population the use
     case predicts for, such as only typical or confirmed cases (`sarcoma`), are marked `Selection Bias`; the verdict is
     usually still `Yes`, and the gap is named in `fit_reason`.
   [^use6]: **USE-1** (Must; amended 2026-11-11): a label read from the specimen the features measure and settled before
     them leaves only a cross-check; a label found by a separate work-up is ground truth, also for a retrospective
     series of resolved cases.
   [^tp11_6]: **TP-11** (Must): check the score against what the field reports; a gap from selected rows is explained by
     the selection, and a score in line with the field needs nothing more.

7. **Declare the split's basis as a new patient of the compendium's studies, or as a tumour sent by a hospital the data does not hold?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's split decision tree; the port declared the first answer with no curator words; decided alike with `tcga_pancancer_tumor_type` issue 6, `cns_tumor_methylation_classification` issue 5 and `sarcoma_methylation_classification` issue 6, and with issue 1 here (the split itself) and issue 5 (the collection type).
   * **Problem:**
     - The definition declares whole patients held out for a new item of the kinds the data holds, while its own time basis and splits comment say the scores are optimistic for "a hospital or study whose sequencing the compendium does not hold", the case Treehouse's clinical partners bring[^leaf7].
     - On that reading the tree takes the place step: the 37 studies fail the enough-groups check (4 classes come from one study alone, 11 have only one study with 3 or more donors), so they count as one place, and as 212 patients have 2 to 8 datasets the walk ends at whole patients held out with the other place untested[^place7].
     - That leaf (`UnseenGroup`, units, the other place untested) no definition has reached yet, so it goes to a reviewer, unlike the siblings' forced random leaf, which they reach because each patient there has one row.
   * **Background:** the clinical table names each dataset's study (`study_id`, dropped as a feature) and repository; the places differ in kind: TARGET is a multi-centre programme, St. Jude and each of Treehouse's 11 partner studies (300 datasets) one institution, and TCGA's tissue source site is in its barcode. No hospital column was missed, unlike the CNS sibling.
   * **Effect on the task:** none on the rows or the folds; the README's time-basis line says either that the diagnosis is fixed and other hospitals are untested, or that the use case holds out a place the split cannot.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | A new patient of the compendium's studies | `Timeless` on the item leaf; other hospitals named as untested in the prose | no change; same as `sarcoma` | the declared basis is not the use the fit and splits comment describe |
     | b | A tumour from a hospital the data does not hold | `UnseenGroup` on the place step's units leaf, the study named as the place left untested | the tag says the use asks for more than the split tests; in step with the recommendation for `tcga_pancancer_tumor_type` and `cns_tumor_methylation_classification` | a leaf with no precedent, for a reviewer to add |
     | c | A tumour from a hospital the data does not hold, tested (with issue 1 D) (implemented) | `UnseenGroup` with the partner hospital as the place held out and tested; the research studies always train | the declared basis is the use, and the split tests it | only if issue 1 takes D; a leaf with no precedent, for a reviewer to add |

   * **Recommendation:** b, decided with the siblings: Treehouse's clinical use is a partner hospital sending a new child's tumour; issue 1's study split would be the place step's grouped leaf, which the enough-groups check rules out. If issue 1 takes D (added 2026-12-03), c. **Decision:** a, b or c?

   **Notes for the AI:** on b, set `split_leaf = "L-PLACE.units"` and `TimeBasis("UnseenGroup", ...)` naming the study as the place (37 studies, 4 classes from one alone, 11 with one study of 3 or more donors) and the transfer left untested (the 0.984 to 0.85 drop of the splits comment); the reviewer adds the leaf's first example to the split tree; re-run `dataset check` and the split tests. If issue 5 takes the catalogue type, its notes apply instead.

   **Andrej (2026-12-03, chat):** take D and 7c, implement the split.

   **Resolved (2026-12-03, Andrej):** c. dataset.py: `TimeBasis("UnseenGroup", ...)` names a new hospital's tumour as the use and the held-out partner hospitals as its test, and what stays untested (a hospital of a kind the data does not hold, the four classes no partner sends); `split_leaf = "L-PLACE.units"`, the leaf the walk reaches, with the definition listed in the split tree's table of definitions that ship another split (reviewer Andrej, 2026-12-03), as it holds out places rather than units.

   **Updated (AI, 2026-12-09):** `split_leaf = "L-PLACE.sets"`, the leaf the split tree now has for held-out place sets with a fixed reference (Andrej, 2026-12-09); the departure row is removed, nothing else changes.

   [^leaf7]: **SPLIT-36** (the split decision tree, walked from the collection type) and **SPLIT-34** (banked tumour
     specimens are experimental results): the tree's first question for them is what the model meets in use, a new
     item of the kinds held or another laboratory, site or instrument.
   [^place7]: Place step of the split tree: several places that fail the enough-groups check (every test fold holding
     whole groups with every class present) count as one; with one place, units of several rows met new give whole
     units held out with the other place untested; a leaf no definition reached goes to a human reviewer (**SPLIT-36**).

8. **Add the `Class-dependent Recording` marker, and keep the classes that one study holds?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules on class-dependent recording; the definition fixes two recording marks of the study and keeps two more with a note, but the record has no marker and no curator ruled on the keeps; decided alike with `tcga_pancancer_tumor_type` issue 1, `sarcoma_methylation_classification` issue 3 and `cns_tumor_methylation_classification` issue 6.
   * **Problem:**
     - The study is recorded with the class: 4 classes come from one study alone (65 datasets: cervical, breast and melanoma from TCGA, the dysembryoplastic neuroepithelial tumour from THR11) and 7 more take 90% or more from one, and the expression tells studies apart within a diagnosis at a median ROC AUC of 0.97.
     - The definition already fixed two marks of the study (TPM written precision, the age's decimals) and keeps the study trace in the expression and the missing age and sex with notes, and the marker rule asks for `Class-dependent Recording` whenever the artefact was fixed or kept, which all three siblings carry[^cdr8].
     - A class from a separate source is dropped once the source confirms it, and a fourth keep of a class-tied route calls for the written line the across-datasets item on route classes asks for[^l14_8].
   * **Background:** all 3,256 datasets are poly(A) RNA-seq through one pipeline (the compendium's PolyA edition), so no library-protocol route exists; the route is the study's sequencing. The format mark is gone: today, 99.8% of the positive values of TCGA/TARGET and of the other studies are written with 8 or more decimals and 96% with 15 or more (300 random genes), so the leak probe's number-format score (0.990 on 10,000 genes, against 0.988 for all features) reads which genes are zero.
   * **Effect on the task:** holding out the study lowers accuracy from 0.984 to 0.85 where a class keeps 30 or more training datasets (TARGET's acute myeloid leukaemia 0.98 to 0.35). The route itself (rows of one study pulled towards the classes only that study holds) is small for TCGA: its rows of the mixed classes put 0.006 of their probability on the TCGA-only classes against 0.005 for other studies' rows of the same classes (difference 0.0015, SE 0.0022), against `sarcoma`'s 0.044 vs 0.024 and `gallstone_disease`'s 0.77 vs 0.22. It is about 0.003 for St. Jude's and absent for TARGET's. The one large pull is THR11's 12 gliomas towards the dysembryoplastic neuroepithelial tumour, the class THR11 alone holds: 0.13 against 0.013 (below).
   * **Experiments:** counted today on the clinical table of the shipped cut:

     | Study | Classes it holds alone or at 90% or more | Datasets of these classes |
     |---|---|---|
     | TCGA | cervical, breast, melanoma (alone); testicular 0.98, thyroid 0.94, pheochromocytoma 0.92 | 210 |
     | St. Jude (THR24) | acute megakaryoblastic leukaemia 0.99, choroid plexus carcinoma 0.96 | 119 |
     | TARGET | rhabdoid tumour 0.96, Wilms tumour 0.91 | 211 |
     | THR11 | dysembryoplastic neuroepithelial tumour (alone) | 12 |

     Route test (2026-12-01). The task gamer's honest model: logistic regression (C = 0.05) on the 500 most variable genes of the training side plus age, sex and their missing flags. It is scored out of fold over the 30 shipped splits (log loss 0.150) and averaged over the 10 repeats per dataset. "Pull" is the probability a dataset of a class several studies share puts on the classes the study holds alone or at 90% or more. It compares the study's own datasets with the other studies' datasets of the same classes, as `sarcoma` did for its arrays. The difference is weighted by the study's datasets per class. SE: bootstrap over donors within each class and side (2,000 draws). p: one-sided, from permuting the study label among the donors of each class (2,000 draws).

     | Study | Classes it pulls towards | Its datasets of the shared classes | Pull, its datasets | Pull, other studies' (same classes) | Difference (SE) | p |
     |---|---|---|---|---|---|---|
     | TCGA | the 3 it holds alone | 133 (AML 13, adrenocortical 14, glioma 88, hepatocellular 13, synovial 5) | 0.0064 | 0.0050 | 0.0015 (0.0022) | 0.27 |
     | TCGA | the 6 at 90% or more | same 133 | 0.0182 | 0.0106 | 0.0076 (0.0047) | 0.04 |
     | St. Jude (THR24) | megakaryoblastic leukaemia, choroid plexus carcinoma | 578 (8 classes) | 0.0066 | 0.0036 | 0.0029 (0.0012) | 0.007 |
     | TARGET | rhabdoid tumour, Wilms tumour | 1,142 (ALL, AML, neuroblastoma, osteosarcoma) | 0.0011 | 0.0016 | -0.0005 (0.0004) | 0.97 |
     | THR11 | dysembryoplastic neuroepithelial tumour | 12 gliomas | 0.1295 | 0.0126 | 0.117 (0.048) | 0.0005 |

     Per class, TCGA's datasets pull 0.014 vs 0.009 (adrenocortical carcinoma), 0.029 vs 0.024 (hepatocellular carcinoma), 0.029 vs 0.007 (synovial sarcoma, 5 vs 8 datasets) and 0.0015 vs 0.0021 (glioma) towards its three classes. The THR11 pull may be biology rather than the study: a dysembryoplastic neuroepithelial tumour is a low-grade glioneuronal tumour, and THR11's gliomas may be low-grade ones. This test cannot tell the two apart.

     Route test re-run (2026-12-03) on the expression alone, as age and sex are dropped since issue 2: the same model without the side columns (log loss 0.152 over the 30 splits), the same weights, bootstrap and permutation. TCGA's single-study classes are now compared over all 8 classes it shares (283 datasets), its 90% classes over the 5 it shares as before.

     | Study | Classes it pulls towards | Its datasets of the shared classes | Pull, its datasets | Pull, other studies' (same classes) | Difference (SE) | p |
     |---|---|---|---|---|---|---|
     | TCGA | the 3 it holds alone | 283 (8 classes) | 0.0088 | 0.0182 | -0.0094 (0.0030) | 0.97 |
     | TCGA | the 6 at 90% or more | 133 (5 classes) | 0.0174 | 0.0107 | 0.0067 (0.0047) | 0.07 |
     | St. Jude (THR24) | megakaryoblastic leukaemia, choroid plexus carcinoma | 578 (8 classes) | 0.0092 | 0.0037 | 0.0055 (0.0014) | 0.0005 |
     | TARGET | rhabdoid tumour, Wilms tumour | 1,142 (4 classes) | 0.0011 | 0.0016 | -0.0005 (0.0004) | 0.96 |
     | THR11 | dysembryoplastic neuroepithelial tumour | 12 gliomas | 0.1079 | 0.0145 | 0.0935 (0.0409) | 0.0005 |

     Without age and sex St. Jude's lean grows from 0.0029 to 0.0055 (the missing age had carried part of St. Jude's mark before), still a tenth of `sarcoma`'s; the other studies' leans stay as small as before.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | No marker, all 27 classes (implemented) | the two fixes and the two kept notes stand; no marker | no change | the record misses the marker the rule asks for; the keeps carry no curator call |
     | b | Add the marker, keep all 27 classes | `Class-dependent Recording` (fixed and kept with notes); the route test run and noted | every class trains and tests; same as the three siblings so far | the classes one study holds stay |
     | c | Add the marker, drop the 4 classes one study holds alone | 23 classes, 3,191 datasets | no class that is a single study | the 7 classes at 90% or more stay; loses young-adult carcinomas TCGA alone holds |
     | d | Add the marker, drop the 11 classes at 90% or more | 16 classes, 2,704 datasets | no class a study nearly owns | loses 552 datasets and Wilms tumour, rhabdoid tumour and the megakaryoblastic leukaemia |

   * **Recommendation:** b, unchanged by the route test. The pull towards TCGA's, St. Jude's and TARGET's classes is 0.003 or less, below `sarcoma`'s measured keep (0.044 vs 0.024). The one large pull is the dysembryoplastic neuroepithelial tumour of THR11 (0.13 vs 0.013 on 12 gliomas), which may be biology. The line for keeps should be decided once for the four datasets. **Decision:** a, b, c or d?

   **Notes for the AI:** on b, add `Class-dependent Recording` to `decision_markers` with an Assessment line (fixed: TPM precision, age and sex dropped under issue 2; kept with a note: the study trace in the expression), run the route test on the cluster and add its numbers to the "diagnosis is entangled with the study" bullet, a CC line and `Andrej` in `checked_by`. On c or d, drop the classes in `_clean` after the floor (`largest study's share` of the decision table, 1.00 or 0.90 and above), update `predicted`, the counts and the notes, re-run `dataset check` and the task and leak probes.

   **Andrej (2026-12-03, change):** Option b: Add the marker, keep all 27 classes.

   **Resolved (2026-12-03, Andrej):** change, option b (add the marker, keep all 27 classes). Record: `Class-dependent Recording` in `decision_markers`, an Assessment line and a CC line. dataset.py: the route test, re-run on the expression alone (age and sex are dropped since issue 2), in the "diagnosis is entangled with the study" bullet of the curation notes; no class or row changes.

   [^cdr8]: **LEAK-13 to LEAK-15** and **LEAK-39** (Must): class-specific recording is harmonised or dropped after
     measuring what the fix removes; the marker `Class-dependent Recording` says, for any dataset where they apply,
     whether the artefact was fixed, kept with a note or is still open.
   [^l14_8]: **LEAK-14** (Must): a class that comes from a separate source or assay is dropped once the paper confirms
     it. `sarcoma_methylation_classification` issue 3: the second keep of a class-tied recording; a third calls for a
     written amendment (the across-datasets item on route classes).

9. **Drop the 155 relapse and post-treatment samples, whose diagnosis was known before they were sequenced?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: the rule on labels already known when the features are recorded was amended on 2026-11-29 to drop a group of rows the source names, such as recurrent presentations; nobody raised it before.
   * **Problem:**
     - The TARGET and TCGA barcodes name 155 datasets as recurrent or post-treatment samples (TARGET sample types 04, 40, 41, 42 and 02; TCGA 02), taken after the diagnosis the row is labelled with was made.
     - For them the label is already known when the expression is recorded, and the amended rule drops such a named group and keeps the rest[^sel7_9].
   * **Background:** 125 of the 155 patients also have a diagnosis sample in the data, in the same fold under the patient grouping; 30 enter only through a later sample. The other studies give no sample type, so their timing is unstated and the rule does not reach them; the grouping text names "diagnosis and relapse" samples.
   * **Effect on the task:** small; no class falls below the 10-donor floor.

     | Class | Later samples | Datasets before / after |
     |---|---|---|
     | acute myeloid leukaemia | 71 (43 recurrent marrow, 25 post-treatment marrow, 3 other) | 452 / 381 |
     | acute lymphoblastic leukaemia | 65 | 880 / 815 |
     | neuroblastoma | 9 | 217 / 208 |
     | Wilms tumour | 5 | 143 / 138 |
     | glioma | 5 (TCGA recurrent) | 347 / 342 |
     | all | 155 | 3,256 / 3,101 (patients 3,010 / 2,980) |

   * **Consistency:** `pheochromocytoma_paraganglioma_metastasis` dropped its recurrent presentations (2026-11-29); `stroke_prediction` and `cdc_diabetes_health_indicators` are the retirements for undatable known labels.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep them (implemented) | 3,256 datasets | a tumour board does re-profile relapses | rows whose label was known before the profile |
     | b | Drop the samples the barcodes name | 3,101 datasets of 2,980 patients | follows the amended rule and its precedent | 155 fewer datasets, 30 patients leave |
     | c | Keep them with a written exception | a note that a relapse re-profile can revise the diagnosis | keeps the rows | a departure without a fact that sets it apart: the label is the first diagnosis, not a revision |

     | d | Drop every later sample the source names (added 2026-12-03) | the 155 of b and St. Jude's 73 relapse (`_R`) and autopsy (`_A`) samples: 3,028 datasets of 2,935 patients | the rule applied to every group the source names, not only the barcoded one | 228 fewer datasets, 75 patients leave (glioma 26, mostly autopsies of brainstem gliomas); no class falls below the floor |

   * **Recommendation:** d since 2026-12-03 (b before; see the answer below). **Decision:** a, b, c or d?

   **Notes for the AI:** on d, as b, plus the datasets of studies other than TARGET and TCGA whose St. Jude sample id (`study_dataset_id`, `SJ<letters><digits>_<suffix>`) has the suffix `R` or `A` (73); keep `D`, `M` and the unexplained `S` and `F`; name both groups in `changes` and the curation notes. On b, drop in `shipped_cut` (before the class floor) the datasets whose TARGET sample type (fourth barcode field, first two characters) is 02, 04, 40, 41 or 42 and whose TCGA sample type (characters 14-15) is 02; keep TCGA 06 (metastatic) and 05 (new primary), whose timing is unstated; add the count to `changes` and a curation-notes bullet, remove "and relapse" from the grouping text, update the row and patient counts; re-run `dataset check` and the task probe.

   [^sel7_9]: **SEL-7** (Must; amended 2026-11-29, Lennart): a label already known when the features are recorded is
     predicted by nobody; when the source shows that for a group of rows it names the label may already be known
     (patients who come back with a recurrence), that group is dropped and the rest kept; when the timing is unstated,
     the rule does not apply.

   **Andrej (2026-12-03, discuss):** The labels might have been known before, but is the features-label relationship static such that it doesn't matter when each was recorded?

   **Answer (AI, 2026-12-03):** not for the leukaemias: a model trained on diagnosis samples reads TARGET's relapse and post-treatment marrows three times worse in log loss than diagnosis samples of the same classes (0.118 against 0.036, outside the 95% range of size-matched draws), and the profile tells a relapse from a diagnosis sample within a class at ROC AUC 0.94; for the solid tumours' recurrences and St. Jude's autopsies it is the same as at diagnosis. Under the shipped split none of these samples is scored, and keeping them in training changes the partner hospitals' log loss by -0.004 (SE 0.006).
   - Which samples: the 155 of the problem bullet, plus 73 that St. Jude's sample ids name (`SJ..._R` relapse 43, `_A` autopsy 30; THR24 69, THR08 4), which the Background missed ("the other studies give no sample type" holds only for the rest); 7 more St. Jude ids end in `_S` or `_F`, whose meaning the data does not give. 228 later samples in all, in 10 classes; their timing is stated, so the rule reaches them.
   - Test: logistic regression (C = 0.05) on the 500 most variable genes of the training side, expression only, out of fold over a 10 x 3 split by patient; the later samples are left out of training, so the model knows the diagnosis-time relationship only, and a test patient's other samples are never in training. A second family (LightGBM, 300 trees on 1,000 genes, one repeat) for the first table. "Diagnosis, matched" draws diagnosis samples (TARGET 01/03/09, TCGA 01, St. Jude `_D`) at the later samples' class counts, 2,000 times: mean and 95% range.

     | Later samples | n | Log loss, later | Log loss, diagnosis matched (95% range) | Accuracy, later | Accuracy, diagnosis matched | LightGBM log loss, later / matched |
     |---|---|---|---|---|---|---|
     | TARGET relapse / post-treatment marrow (04, 40, 41, 42) | 137 | 0.118 | 0.036 (0.017-0.065) | 0.964 | 0.993 | 0.270 / 0.023 |
     | recurrent solid tumour (TARGET, TCGA 02) | 18 | 0.051 | 0.061 (0.016-0.204) | 1.000 | 0.989 | 0.013 / 0.065 |
     | St. Jude relapse (`_R`) | 43 | 0.299 | 0.192 (0.076-0.355) | 0.884 | 0.947 | 0.457 / 0.297 |
     | St. Jude autopsy (`_A`) | 30 | 0.094 | 0.137 (0.055-0.276) | 1.000 | 0.977 | 0.034 / 0.095 |
     | all 228 | 228 | 0.144 | 0.081 (0.051-0.120) | 0.956 | 0.981 | 0.254 / 0.090 |

   - Per class (linear model; diagnosis samples of the class, unmatched): the shift sits in acute lymphoblastic leukaemia.

     | Class | Later n | Log loss later / diagnosis | Accuracy later / diagnosis | Later samples called |
     |---|---|---|---|---|
     | acute lymphoblastic leukaemia | 76 | 0.148 / 0.020 | 0.947 / 0.993 | AML 4 |
     | acute myeloid leukaemia | 71 | 0.073 / 0.051 | 0.986 / 0.992 | ALL 1 |
     | glioma | 37 | 0.091 / 0.131 | 1.000 / 0.979 | |
     | ependymoma | 12 | 0.362 / 0.252 | 0.917 / 0.919 | glioma 1 |
     | neuroblastoma | 9 | 0.029 / 0.030 | 1.000 / 0.994 | |
     | acute megakaryoblastic leukaemia | 7 | 0.163 / 0.217 | 0.857 / 0.929 | AML 1 |
     | Wilms tumour | 5 | 0.039 / 0.039 | 1.000 / 0.992 | |
     | alveolar / embryonal rhabdomyosarcoma, choroid plexus carcinoma | 4 / 4 / 3 | 0.913 / 0.246, 0.285 / 0.270, 0.732 / 0.469 | 2 of 4, 4 of 4, 2 of 3 | glioma 2, -, medulloblastoma 1 |

   - Other measurements:

     | Measure | Value |
     |---|---|
     | Within a class, later against diagnosis samples (logistic regression, 3 folds by patient, 5 seeds): ROC AUC | AML 0.941 (71 / 367), ALL 0.945 (76 / 749) |
     | 151 patients with both: probability on the true class at diagnosis / later | 0.951 / 0.922 (difference -0.029, SE 0.015; 23 patients lower by more than 0.05, 12 higher) |
     | Post-treatment marrow (TARGET 41, AML), log loss / accuracy | 0.041 / 25 of 25 |
     | Split by patient, later samples in training or not: log loss of the diagnosis samples | 0.0824 / 0.0855 (difference -0.0031, SE 0.0010) |
     | Shipped hospital split, later samples in training or not: log loss of the 300 partner datasets (none of them a named later sample) | 0.451 / 0.455 (difference -0.004, SE 0.006); accuracy 0.910 / 0.907 |

   - What it means: the diagnosis is still read from a later sample (96% correct), but the profile of a relapsed leukaemia differs from the one at diagnosis and the model is less sure of it, so the relationship is not static across the time a sample was taken. That is a reason the rule's concern holds beyond "the label was known": these rows carry a different feature-label relation than the diagnosis-time rows. Under the shipped split no named later sample is ever scored (all 228 are research-programme rows, which always train), so they act only as training data; there they give no measured change on the partner hospitals. The partner hospitals' samples carry no sample type, so whether some are relapses is unstated, and the rule does not reach them.
   - Earlier answer: the Background's "the other studies give no sample type" was wrong for St. Jude; option b drops only the barcoded 155, so it leaves 73 named later samples in.

   **Recommendation:** d: drop every later sample the source names (228), as the rule asks for the named group and the measurements show these rows follow a shifted relation for the leukaemias; keeping them gives the scored task nothing measurable (-0.004, SE 0.006). b if only the barcoded group is to be dropped. **Decision:** a, b, c or d?

   **Andrej (2026-12-04):** Agree.

   **Resolved (2026-12-04, Andrej):** change, d (his agreement with the answer's recommendation): every later sample
   the source names is dropped. `dataset.py`: `later_sample` marks TARGET's sample types 02, 04, 40, 41 and 42, TCGA's 02
   and, outside TARGET and TCGA, St. Jude sample ids ending `_R` or `_A`; `shipped_cut` drops them before the class
   floor (229, one of them in a class below the floor, so 228 leave the shipped frame). 3,028 datasets of 2,935 patients
   remain in 27 classes (none below the floor); the research programmes train with 2,728, the 300 scored partner
   datasets are unchanged. The row text, the changes, the class shares (ALL 27%, AML 13%, glioma 10%), the grouping
   text (no "relapse"), the splits comment, the accepted never-tested warning and a curation-notes bullet follow. The
   record has the CC line.

10. **Keep the floor of 10 donors per class, now that the partner hospitals are held out instead of patients?**

    * **Raised (AI, 2026-12-09):** in the alignment of the four tumour-type datasets; the floor's stated reason belongs
      to the split that issue 1 (D) replaced.
    * **Problem:**
      - The definition gives the floor as "with fewer than 10 donors a class has fewer than 3 donors in some test fold
        of a 3-fold split by patient". Under the hospital split the research programmes always train and only the
        partner hospitals are tested, so that reason no longer holds.
      - Without a floor, 48 partner datasets of 35 diagnoses would be tested with no training row of their class, which
        log loss cannot score; the split tree's place-set leaf already sends such rows to training (the rows of a class
        one place holds alone train and are never tested), so the floor is no longer what guards against it.
      - `sarcoma_methylation_classification` (7) and `cns_tumor_methylation_classification` (8) keep their sources'
        own floors; Treehouse publishes none, so 10 is ours, taken from sarcoma's MPNST.
    * **Effect on the task** (shipped cut, after the later samples of issue 9):

      | | Diagnoses | Datasets | Partner (tested) datasets |
      |---|---|---|---|
      | 10 donors or more (shipped) | 27 | 3,028 | 300 |
      | below the floor | 84 | 210 | 116 |
      | of these, research studies only (would only train) | 26 | 94 | 0 |
      | of these, tested with no training row of the class in that split | 35 | | 48 |
      | of these, tested with training rows elsewhere | | | 68 |

      By donors, 43 of the 84 diagnoses have one patient, 31 have 2 to 4 and 10 have 5 to 9. No shipped class is ever
      tested without training rows.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | A | Keep 10 donors (implemented) | 27 classes, 300 tested datasets; the decision text gets a new reason | no change to rows or classes; the measurement below gives the reason | 116 partner datasets (28%) leave |
      | B | No floor | 111 classes; rows that would be tested without a training row of their class train only (the leaf's rule); 368 tested | every diagnosis ships | 84 more classes, 43 of them from one patient |
      | C | A class ships with 3 or more training datasets in every split | 43 classes, 339 tested | the floor follows from the split; classes with 1 or 2 training examples stay out | 16 more classes, several with 3 to 5 training rows |
      | C′ | As C with 5 | 32 classes, 313 tested | fewer near-empty classes | only 5 more classes |

    * **Recommendation:** A since 2026-12-09 (C before, "the floor follows from the split like the leaf, and it keeps
      out classes that 1 or 2 training examples define"[^tp5_10]; the measurement below changed it). **Decision:** A.

    **Notes for the AI:** on B, C or C′, replace `MIN_DONORS` with the chosen rule in `_clean` (counted on the
    research rows plus the other partner sets for each split) and send the rows of a class with no training row in a
    split to its training side; update the decision table, the class count and shares, `fit_reason`, the Selection Bias
    Assessment numbers and the splits comment; re-run `dataset check` and the task probe. On A, rewrite the decision's
    reason only.

    [^tp5_10]: **TP-5** (Must): `Too Small` means a handful of units of a class, per test fold and in total, counted in
      the unit the split groups by.

    **Note (AI, 2026-12-09):** the floors tested as the rule on short classes in a multiclass task asks: the 5
    partner-hospital sets of the shipped split; for options B, C and C′ the rows of a class with no training row in a
    split train only; logistic regression (C = 0.05) on the 1,000 genes of highest variance on each training side;
    LightGBM likewise.

    | Option | Classes | Tested rows | Added classes' share of the tested rows | Their share of the linear model's log loss | Linear log loss of the 300 rows that every option tests, change against A (SE) |
    |---|---|---|---|---|---|
    | A: 10 donors | 27 | 300 | – | – | – |
    | C′: 5 training datasets in every split | 32 | 313 | 4.2% | 21.7% | +0.017 (0.004) |
    | C: 3 training datasets in every split | 43 | 339 | 11.5% | 46.0% | +0.034 (0.006) |
    | B: no floor | 111 | 368 | 18.5% | 61.6% | +0.089 (0.014) |

    - Linear log loss over all tested rows: A 0.413, C′ 0.526, C 0.733, B 1.066.
    - LightGBM gives most rows of the added classes a probability near zero (log loss up to 34.5 per row), and its log
      loss on the 300 common rows rises by 0.54 (C′) to 21 (B).
    - Reading: at every lower floor the added classes carry two to five times their share of the loss and make the
      common classes worse. That is the case the rule on short classes in a multiclass task (TP-8) names for leaving
      them out (as `alvin`, not as `mic`), and the test the rule on targets the definition builds (TP-7) asks for when
      classes are dropped. So the floor of 10 is now a measured choice, not one borrowed from sarcoma.
    - Recommendation: A, with the decision's reason rewritten to this measurement.

    **Andrej (2026-12-09, chat):** all as suggested (A).

    **Resolved (2026-12-09, Andrej):** A (the floor of 10 donors stays, with its reason now the measurement above).
    `dataset.py`: rows, classes and splits do not change; the reason of the class-floor decision, the `MIN_DONORS`
    docstring and the curation notes' Target bullet now give the measured reason (on the hospital split the rarer
    diagnoses would carry 22% to 62% of a linear model's log loss on 4% to 19% of the tested rows and raise the common
    classes' log loss; Treehouse publishes no floor of its own) instead of the patient split's fold count; the counts
    and the Selection Bias text stay. Record: the recommendation, this note and the CC line.

**Review panel:** ship after changes (mediator). Full panel; the rebuttal round was skipped because the advocate's and the critic's briefs converged. Claim audit: no claim refuted. Column audit: one cleaning fix, the precision mark left by the TPM rounding (applied). After the fix, 98% of the positive values of every study are written with 15 or more decimals (the direct count). The leak probe's format check still scores macro ROC AUC 0.975 (0.978 before), but it counts at most 8 decimals, so it reads which genes are zero, which is expression, not the mark. Split audit: right with notes (patient split, optimism stated). Task gamer: barely gameable (formats about 0.002 log loss). Blind review: include with changes (finds it near-trivial and too wide; issue 4). Applied with no decision: every TPM rounded alike, the five THR49 second deposits dropped, the near pairs checked by id noted, diagnosis from scratch named in the fit, the Comitani et al. metrics re-read (fallback kept). Disputed and handed over: the split (issue 1), age and sex missingness (issue 2), the AMKL class (issue 3), width (issue 4). The panel's reports below predate the drop (3,261 datasets; 3,256 after it).

<details><summary>Mediator: treehouse_pediatric_tumor_type</summary>

```text
Mediator report: treehouse_pediatric_tumor_type (2026-11-09)

SUMMARY
- Recommendation: ship after changes. Two changes need no decision:
  (1) on_tpm_grid returns the rounded value for every entry, the format probe is re-run and the curation comment is corrected (LEAK-13, Must);
  (2) the 5 THR49 SAME_TUMOUR copies are dropped (SPLIT-24, Must).
- The advocate and critic converged and there was no rebuttal round. No fact is in dispute, so I ran no new experiment.
- Four issues go to the curator, all weighing calls:
  1. donor split vs study split, decided together with tcga_pancancer issue 2 and cns_tumor_methylation issue 2;
  2. age/sex missing by study;
  3. the AMKL/AML hierarchy, decided together with tcga COAD/READ and sarcoma MFS/UPS;
  4. width and near-saturation (no action recommended).
- Precedent: consistent once change (2) is made.

JUDGMENT RECORD
Verdict: ship after changes.
Validity:
- SEL-1 holds.
- USE-1 holds, approximate fit (diagnosis from scratch: no provisional diagnosis input, 27 of 111 classes, test patients come from studies already in training).
- LEAK-1 / USE-3 hold.
- LEAK-13 triggered three times:
  - age precision: fixed;
  - TPM grid: fixed;
  - the new precision mark left by our own on_tpm_grid: fix now (change 1).
- LEAK-17 fixed by donor ids.
- SPLIT-24 triggered by the similarity links: fix now by dropping the copies (change 2).
- LEAK-15/39: study entanglement and missingness by study are kept with notes (curator issues 1 and 2).
- SPLIT-1/23 hold: grouped by donor.
- PROV-6/7: distinct from tcga_pancancer_tumor_type.
Value: TP-3 keep. Macro AUC is 0.999, but log loss still spreads model families 0.140-0.385 (paired SE 0.004). TP-4 is not triggered (best single gene skill 0.105). TP-8: at least 3 donors per class per test fold, as in sarcoma.
Quality: CLEAN-22, no gene filter (width is no reason to drop features).
Weighed: gap +, source +, shape +, study risk -, fit approximate.
For the curator: issues 1-4 below.

CHANGES TO MAKE NOW (no decision needed)
1. LEAK-13 (P4, Must). on_tpm_grid recomputes only the off-grid TCGA/TARGET values.
   - Effect: those rows now carry 15 written decimals against 12 for every other study. The gamer sees the same two groups (17 vs 12-13 repr digits). Format alone scores macro AUC 0.978. The format features lower LR log loss 0.1531 -> 0.1512, positive on all 30 splits and above the noise band (±0.001).
   - Fix: return np.log2(np.round(np.exp2(v)-1, 2)+1) for every value. On-grid values move by less than 1e-9, and the column auditor checked that both groups then read 15 decimals. The alternative is to round all output to 12 decimals.
   - Then re-run the format probe and expect format_alone well below 0.978.
   - Rewrite the curation_comments sentence "the genes' written decimals ... only say zero or not" (dataset.py line 201). The evidence contradicts it.
2. SPLIT-24 (P4, Must) with LEAK-19. The six THR49/THR30 links rest on Pearson >= 0.9958 plus sex and age, not on a source id.
   - Fix: drop the 5 THR49 copies (0.15% of rows), as in the emscad, audiology and qsar_tid_11 precedents.
   - This is not a conflict. Keeping rows is not a higher-ranked Must, so the builder's option (a) has no rule to stand on.
   - After the drop, the definition, the counts in the notes and decision 2 need updating.
3. LEAK-19 note. The 4 cross-donor pairs above 0.99 (top 0.9914, two TCGA cervical samples, both female, age 24) differ only by id. Write in the notes that they were checked by id only.
4. USE-8 (Should). Say in fit_reason that this is diagnosis from scratch, with no provisional diagnosis input.
5. MET-1. Comitani 2023's metrics were read from a search snippet only. Look once more. This does not change the log loss fallback, because the source names no single metric.

ISSUES FOR THE CURATOR (ranked)
1. Donor split vs study split (P4: SPLIT-1, SPLIT-23, SPLIT-29, SPLIT-31, LEAK-39; a weighing call).
   - Problem: the expression names the study within a diagnosis (median AUC 0.97). Holding out the study lowers accuracy 0.984 -> 0.85 (0.945 without TARGET's AML; TARGET AML falls 0.98 -> 0.35), so the scores are optimistic for a new hospital.
   - For the donor split (advocate, both auditors, practitioner, precedent checker): a study split leaves 11 of 27 classes untestable; the sarcoma precedent (2026-10-22) kept IID by patient against the site batch.
   - Critic: accepts the donor split, but the numbers must stay in splits_comment and the call must be made together with its siblings.
   - Decision needed: confirm (a), the donor split with the optimism stated, together with tcga_pancancer issue 2 and cns_tumor_methylation issue 2. Option (c), a cross-study variant, is a variant, not a fix.
2. Age and sex missing by study (P4: LEAK-15, USE-6; a weighing call). This is the known note, "Potential leak, kept on purpose: age and sex are missing by study".
   - Problem: missing age marks AMKL (82/93) and choroid plexus carcinoma (23/26), AUC 0.90/0.92. Log loss 0.189 -> 0.183 overall, and 0.365 -> 0.270 for AMKL.
   - For keeping (builder, advocate, gamer: "defensible"): age and sex are real inputs, and the gain is 3%.
   - Against (critic, practitioner): a tumour board always has age and sex, so this missingness is unrealistic. The critic asks for an explicit curator call.
   - Decision needed: keep with the note, or drop age and sex. The curator kept this kind of call (late-filled and missing values) open for the cross-dataset review.
3. AMKL as a class beside AML, and the broad labels (P3: USE-5, TP-7; Should, a weighing call).
   - Problem: AMKL is a WHO subtype of AML and 99% from St. Jude, so log loss charges an AMKL -> AML call in full. The NOS class carries 10x its row share of the log loss.
   - For keeping: these are the source's harmonised labels, and AMKL has its own management (practitioner).
   - For merging: the sarcoma MFS/UPS merge.
   - Decision needed: keep with a note on the hierarchy, or merge. Decide alike with tcga COAD/READ and sarcoma MFS/UPS.
4. Width and near-saturation (P6: TP-3, CLEAN-22). Recommend no action.
   - Blind reviewer: logreg reaches 0.965 accuracy; proposes a filtered gene set.
   - Against: CLEAN-22 and the coad precedent say width is no reason to drop features, and a model's input cap is never an argument. Log loss still separates the families. The curator accepted this record as a large-features candidate.
   - Decision needed: confirm "width is the point", with a note at most.
Kept as notes: the class floor of 10 (TP-8, sarcoma precedent; all agree) and the overlap of 336 rows with tcga_pancancer (PROV-6/7; all agree).

THE TASK GAMER'S EXPLOITS, MAPPED
- Decimal digits of the expression values: LEAK-13. This is new; no note covers it, and the comment denies it. Gain 0.0019 LR, 0.0074 LGB (inside the noise band). Resolved by change 1.
- Missing age and sex: LEAK-15, under the known note. The measured gain (about 0.006) matches the note's 0.189 -> 0.183, so it is no issue.
- Near copies, sentinels, age format: nothing found.
- Not checked: row order, and a classifier of training rows against test rows.

AGREED FACTS
- 3,261 rows, 3,010 donors, 27 classes, 54,571 genes plus age and sex.
- 0 shared donors across the 30 splits; at least 3 donors of every class in every test fold.
- 0.0% exact copies across the split.
- No column from after the prediction point.
- Log loss computable on every fold (dummy 2.584).
- Study within diagnosis AUC 0.97; study held out 0.984 -> 0.85; 11 of 27 classes come from one study.
- The precision mark (15 vs 12 decimals; format_alone 0.978) is caused by on_tpm_grid, and rounding every value removes it.
- The SAME_TUMOUR links are similarity-based (0.9958 against 0.9913 for the next pair).
- The age/sex missingness gain is 0.189 -> 0.183.
- Log loss spreads the families 0.140-0.385.

CONSISTENCY WITH PRECEDENT
The precedent checker found 4 of 5 calls consistent:
- donor split (sarcoma);
- labels kept (but AMKL must be decided alike with COAD/READ and MFS/UPS);
- class floor of 10 (sarcoma, TP-8 Cases);
- TCGA overlap (PROV-6/7).
The SAME_TUMOUR join departed from SPLIT-24 with no fact written down. Change 2 removes that departure, in line with emscad, audiology and qsar_tid_11. No drift, and no third exception of one kind.
```

</details>

<details><summary>Claim audit: treehouse_pediatric_tumor_type</summary>

```text
Claim auditor: treehouse_pediatric_tumor_type (2026-11-09)
Verdict: no claim refuted; ship after the curator's calls. (script in the run folder) (full container built from the definition).

claim | source | test | result | evidence | rule
Shape 3,261 rows, 27 classes, 3,010 donors, 54,571 genes + age + sex | claims 9-14, task_summary | built container | holds | 3261 x 54575 incl. donor/target; 27 classes; 3,010 donors; 54,573 features | -
Donor not a feature, target not a feature | implied | feature_columns(c) | holds | donor and diagnosis absent | LEAK-1
No donor on both sides of a split | splits_comment | train/test donor intersection on all 30 splits | holds | 0 shared donors | SPLIT-23, LEAK-17
>=3 donors of every class in every test fold | claim 15 | per fold count | holds | min 3; all 27 classes in every test fold | TP-5, TP-8
Metric computable on each fold (MET-2) | metric block | prior-proba dummy through scorer on 30 folds | holds | log loss 2.57-2.60 (claim 36 dummy 2.584) | MET-2
Metric fallback log loss, no source metric | claim 29 | spec read; descriptor trains no classifier (builder's reading, not re-fetched) | holds (Comitani's metrics from a snippet only: untested) | origin=fallback, reason names where looked | MET-1, MET-4
No near copy across donors beyond SAME_TUMOUR (max other-donor 0.9913, p99 0.9863) | claim 12, decision 2 | Pearson over all genes of the final frame, cross-donor max | holds | top pair 0.99136 (TCGA cervical, both 24 F), p99 0.9859, 4 rows >0.99 | LEAK-17, LEAK-19
Ages 0-32 | claim 5 | describe | holds | 0-32, 407 missing (2854 of 3261 present) | -
Sex missing 311 | claim 22 | value_counts | holds | 311 NaN | -

Weak points (untested, not refuted), ranked:
1. The near-copy gap is thin: the top cross-donor pairs (cervical 0.9914, same age 24, same sex; ALL 0.9902 one sex missing; ALL 0.9891 both male, age missing) sit 0.004 below the SAME_TUMOUR pairs and match on demographics. Whether these are other donors rests on the ids only (different TCGA barcodes / different study ids). Remedy: a note that the 4 rows >0.99 were checked by id, or look up the two cervical barcodes (LEAK-19). Effect on scores negligible (4 rows).
2. Comitani 2023 metrics read from a search snippet only (MET-1 asks for the look once more); does not change the fallback because no single metric is named.
3. Builder's issues 1 and 3 (study entanglement, missingness by study) are weighing items; I found nothing that contradicts their numbers.
```

</details>

<details><summary>Column audit: treehouse_pediatric_tumor_type</summary>

```text
Column auditor: treehouse_pediatric_tumor_type (2026-11-09)
Verdict: ship after one cleaning fix (precision mark left by on_tpm_grid); no new leak. Builder's issues 1-5 stand.

Prediction point (first curation_comments bullet): a child/AYA tumour has been sequenced; diagnosis confirmed from
expression plus age and sex.

COLUMN TABLE (column | meaning | known at prediction? | dtype and cleaning | verdict | rule)
- 54,571 gene columns (HUGO symbols) | log2(TPM+1) per dataset, TOIL/RSEM pipeline (Beale et al. 2025) | yes, measured
  on the sequenced sample | float64; all-zero genes and exact-copy genes dropped; per-dataset TPM (no cross-row
  scaling, LEAK-30 ok); TPM put on RSEM's 0.01 grid | CLEANING PROBLEM (see 1) | LEAK-13
- age_at_diagnosis | patient age at diagnosis, years (source age_at_dx) | yes | float, `unknown` -> NaN (407),
  floored to whole years to remove the study's precision mark | fine; missingness by study is kept on purpose
  (see 2) | LEAK-13, USE-6
- sex | patient sex | yes | categorical, `unknown` -> NaN (311) | fine; same missingness note | USE-6
- donor | anonymised patient key linked across ids (+ SAME_TUMOUR pairs) | n/a, group | categorical, group column,
  dropped by feature_columns | fine (group, not feature) | SPLIT-24 for the six similarity pairs (builder issue 2)
- diagnosis | source's harmonised `disease`, 27 classes with >=10 donors | target | categorical | fine; subtype/NOS
  labels as builder issue 3 | TP-7, USE-5
Dropped correctly: icd_disease (target encoding), th_dataset_id / study_accession / study_dataset_id /
study_donor_id (ids; TARGET/TCGA prefixes name the source), study_id / source_name (batch), organism / pedaya
(constant). Nothing awarded after diagnosis is present (no treatment, survival, relapse fields).
Dtype probe (probes/dtype): 0 flagged of 54,573; no codebook, the clinical columns checked by hand above. No ordinal.

PROBLEMS, RANKED
1. (P4, LEAK-13, cleaning) on_tpm_grid leaves a new precision fingerprint of TCGA/TARGET. It replaces only the
   off-grid values (TCGA/TARGET, ~99.8% of their positives) with recomputed full-precision floats and keeps the others
   as published (file precision). Measured on the first 1,000-2,000 genes of the pedaya matrix, median written decimals
   (%.15g) of a row's positive values: raw 12 for both groups; after on_tpm_grid TCGA/TARGET 15 (11-15), others 12
   (11-13). So the decimals of any gene now name the source, which is what the rounding meant to remove; the leak
   probe's format_alone = 0.978 (format features of the top 1,000 genes) is consistent with it, though the curation
   comment says the decimals "only say zero or not". Mildest remedy: in on_tpm_grid return `rounded` for every value
   (np.log2(np.round(np.exp2(v)-1,2)+1) everywhere; values already on the grid change by <1e-9): median decimals then
   15 for both groups (checked). Alternative: round the output to 12 decimals (11-12 for both). Re-run the format probe.
2. (P4, LEAK-15/USE-6, weighing) age/sex missing by study, marking AMKL and choroid plexus carcinoma (missing-age AUC
   0.90/0.92; leak probe missing-only 0.56). Kept on purpose, documented, gain 3% log loss. Agree with keep; the
   panel/curator may prefer it named a curator question (builder issue 3 iv).
3. (P4) Study entangled with diagnosis: no study column ships, but expression carries it (builder issue 1). Not a
   column problem; agree with donor split plus stated optimism.
No other leak found: single-gene probe top is GPX8 0.83 (biology), drop-one changes nothing, no exact copies.

```

</details>

<details><summary>Split audit: treehouse_pediatric_tumor_type</summary>

```text
Split auditor: treehouse_pediatric_tumor_type (2026-11-09)
Verdict: RIGHT WITH NOTES. No re-split. I ran no new model: the builder already measured the alternative split (leave one study out), and I read those numbers.

Regime. The use case is a tumour board diagnosing a new patient's tumour. That calls for a new-entity split, which the dataset declares: grouped by donor, labels per_group, each row predicted, no context. The definition has no time column, and none is implied: the compendium is cross-sectional, and relapse samples stay with their donor. This is correct under SPLIT-1 and SPLIT-23.

Group id. The donor is a real patient id, not a similarity cluster. It joins the datasets that share any of five source ids: TARGET USI, TCGA barcode, Treehouse donor id, study donor id and St. Jude id. It also adds six explicit SAME_TUMOUR pairs, NCI Ewing tumours deposited twice (THR49/THR30, r 0.9958-0.9973, same sex, age within a year). That gives 3,010 donors, 216 of them with 2-8 datasets. The hash is only for anonymity (anonymize_ids), and the id is built before hashing. LEAK-17 is fixed.

Hidden groups and near copies. probes/near_copies.json: the 1st percentile of within-donor correlation is 0.857 and the median 0.958. Across donors the 99.99th percentile is 0.979, 7 pairs pass 0.99 (the joined ones), and the largest unjoined pair is 0.9913. Exact copies across the split: 0.0% of 32,610 test rows. IID scores 0.996 and grouped scores 0.994 (gap 0.001, LightGBM, top 1,000 genes), so few twice-deposited patients can remain. Minor note: 343 cross-donor pairs pass 0.98. They are most likely tight classes such as ALL, but nobody has checked them against age and sex the way the 0.99 pairs were. Mildest remedy: none needed now. An optional spot check is to list the pairs above 0.985 with equal sex and age within one year.

Problems, ranked by principles.md:
1. (P4, SPLIT-29/31, LEAK-39; builder issue 1) The donor split stands for new patients from studies the training data already holds, not for a new hospital. Within a diagnosis, the study separates at median AUC 0.97. Holding out the study lowers accuracy from 0.984 to 0.85 on rows whose class keeps 30 or more training datasets (0.945 without TARGET's AML; TARGET AML falls from 0.98 to 0.35). The scores are therefore optimistic for an unseen sequencing site, and splits_comment says so with these numbers. A study split would take 11 of the 27 classes (552 datasets) out of training whenever their study is tested, so it cannot be the main split. Mildest remedy: keep the donor split and the disclosure. A cross-study variant over the classes several studies hold could follow later; the curator's call.
2. (P4, TP-8; builder issue 4) Minimum test donors per class per fold is 3 (breast invasive carcinoma, synovial sarcoma) and 4 (DNET, hepatoblastoma). That is what the 10-donor floor is designed to give with 3 folds, and stratification holds in every fold. These classes hold 5.4% of test rows and about 19% of a logistic model's log loss. With 10 repeats, the per-class estimates are noisy but usable. Remedy: none; 3 folds was the right choice over 5 for this reason.
3. (P4, LEAK-15; builder issue 3) Age and sex are missing by study. That marks AMKL and choroid plexus carcinoma, which only St. Jude holds, and it travels across the donor split because the test donors come from the same studies. Gain: log loss 0.189 to 0.183. This is a leakage note rather than a split defect; it comes from the same study entanglement as problem 1. No split remedy.

Checked and fine: train 2,151-2,186 rows and test 1,075-1,110 rows per fold; 10 repeats x 3 folds; donor-disjoint by construction (the grouped splitter on donor); no temporal fields to check (gap, label delay, season do not apply).
```

</details>

<details><summary>Domain practitioner: treehouse_pediatric_tumor_type</summary>

```text
Domain practitioner report: treehouse_pediatric_tumor_type
Actor played: a molecular pathologist on a paediatric molecular tumour board (the Treehouse "comparative analysis" and
Comitani et al. 2023 setting), with a new child's tumour RNA-seq in hand, deciding whether the histological diagnosis
is confirmed or should be revised / sent for further workup.

FIT: approximate (USE-1, USE-8). The actor, moment and decision are real and the source names "infer molecular
diagnosis" as a use, but every row is a tumour of settled, mostly textbook diagnosis from a study already in training,
while the board consults a classifier for the unclear, rare or off-centre case, often sequenced elsewhere.

1. Inputs at the prediction moment (USE-3, USE-6)
- Expression, age and sex: I have all three. Fine.
- I would ALWAYS have age and sex; here they are missing by study (St. Jude THR24/THR37 etc.), which marks AMKL and
  choroid plexus carcinoma (missing-age AUC 0.90/0.92; log loss 0.189 -> 0.183). This is not what I would face. Gain
  is small (about 3%), so I accept "keep with note", but my preference is to drop the missingness signal rather than
  the values (e.g. ship age/sex but note that a model should not lean on missingness), or accept it as small.
- What I would also have and is missing: the pathologist's provisional histological diagnosis and the tumour site /
  sample type (primary, relapse, metastasis; bone marrow vs solid). In the confirm/revise use, the provisional
  diagnosis is the main input; without it the task is "diagnose from scratch", a harder and different question. Not
  fixable from this source (it gives only the harmonised final label), so it is a named gap, not a defect.
- Tumour purity is not given; real cases with low purity are the hard ones. Not fixable.

2. Target (USE-5)
- The harmonised diagnosis is what I act on, at roughly the right resolution for most classes. Concerns, ranked:
  (a) AMKL as a class beside AML: clinically it is an AML subtype (WHO); a model calling an AMKL "AML" is not wrong for
  me. Under log loss it is penalised fully. Shipping as the source labels it is defensible (the source's harmonised
  labels, AMKL does have its own management), but the note should say a flat label set ignores the hierarchy.
  (b) "glioma" lumps low- and high-grade, which is the distinction I most need in CNS tumours; "supratentorial embryonal
  tumor NOS" and "lymphoma" are catch-alls. Keep as source labels (TP-7), noted already.
  (c) Dropping the 84 diagnoses with <10 donors removes exactly the rare entities where a classifier earns its keep;
  the shipped task is closed-set. Real classifiers (Comitani; the DKFZ methylation classifier) also restrict to
  trained classes and add a "no confident match" outcome. Acceptable, but it is a main reason the fit is approximate.
- I want a probability per class (to apply a confidence cut-off and abstain), not a hard class. The task gives that.

3. Rows and test data (USE-10)
- One row = one sequenced sample; I decide per tumour/patient. Most donors (2,794 of 3,010) have one dataset, so
  per-sample scoring is close to per-patient; scoring each sample alone is fine since I diagnose each sample.
- Test = new patients from studies in training. My real case is a new patient from my own hospital's sequencing,
  i.e. closer to a held-out study. The builder measured the gap: accuracy 0.984 -> 0.85 with the study held out
  (0.945 without TARGET's AML). The donor split is the only one that keeps the 11 single-study classes, so I agree with
  issue 1 option (a), with the optimism stated (already in splits_comment). A cross-study variant (option c) is what
  I would want for trust.

4. Would I use it?
- As decision support with calibrated probabilities and an abstain threshold, yes, alongside histology. I would trust
  it if: it is calibrated across sites, it abstains on low confidence, it is validated on samples from a sequencing
  centre outside the training set, and it handles rare/unseen diagnoses by abstaining rather than forcing one of 27.
  I would distrust a model that exploits study batch (median within-diagnosis study AUC 0.97) or missing age.

5. Metric (MET-1, MET-6, MET-8, MET-9, MET-11)
- Declared: log_loss, fallback (source has no single metric; Comitani reports several, a habit, MET-5). Verdict:
  PARTLY scores my decision. The decision is a confirm/revise call taken on the top class at a confidence threshold;
  log loss is a strictly proper rule on the probabilities I would threshold (MET-8), so it ranks models by the right
  thing (calibration matters for my abstain cut-off). Weakness: one confidently wrong sample dominates, and the NOS
  class takes 10x its row share; no threshold or cost is fixed by the source, so MET-6/MET-7 do not call for a
  threshold metric. What I would pick if free: still log loss (multiclass, proper) as primary; I would report top-1
  accuracy and accuracy at a calibrated confidence >= 0.9 with coverage (the methylation-classifier practice) as
  secondary. Not a reason to change the declared metric. AUPRC is not warranted (MET-9).

Gaps, ranked by how much they change the task
 1. Easy, settled-diagnosis cases vs the unclear cases a board consults on; no provisional diagnosis input (fit).
 2. Same-study test data (optimism 0.984 -> 0.85 cross-study), stated; cross-study variant would mirror a new hospital.
 3. Closed set of 27 classes; rare diagnoses (where the tool matters most) dropped.
 4. Flat labels where the clinic uses a hierarchy (AMKL in AML; glioma grades merged).
 5. Age/sex missing by study (unrealistic but small effect).

What an expert would change
- Keep the donor split (issue 1a) and the SAME_TUMOUR join (issue 2a: matching sex, age and r > 0.9958 for NCI's
  double deposits is convincing for a same-tumour call). Keep the 10-donor floor (issue 4). Keep the TCGA AYA rows
  (issue 5): young-adult carcinomas are a real differential in an AYA clinic.
- Note in the use case that it is diagnosis from scratch, not confirm-given-provisional; note hierarchy (AMKL < AML).
- Optional later: a cross-study variant over multi-study classes.

Sources: dataset.py and README.md of this folder; the record; the builder's report; Beale et al. 2025 Sci Data
12:1134; Comitani et al. 2023 Nat Med 29:656 (as cited in the definition); domain practice of the DKFZ methylation
classifier (Capper et al. 2018, Nature 555:469, calibrated score >= 0.9 cut-off) from my knowledge; no new web lookups.
Rules: USE-1, USE-3, USE-5, USE-6, USE-8, USE-10; MET-1, MET-5, MET-6, MET-7, MET-8, MET-9, MET-11; TP-7.
```

</details>

<details><summary>Blind review: treehouse_pediatric_tumor_type</summary>

```text
Verdict: include with changes. Real pediatric/AYA tumour-type classification from RNA-seq (Treehouse, Sci Data 2025, GSE294351); the grouped split is honest, but the task is close to trivial and far too wide as prepared.

Task: predict tumour diagnosis (27 classes) from bulk RNA-seq gene expression (54,571 genes, log2(TPM+1)-like values 0..18.9) plus age and sex. Real use: molecular confirmation of diagnosis or flagging likely misdiagnoses in precision-oncology review (Treehouse's own use). 3,261 samples, 3,010 donors, each donor has one diagnosis.

Concerns, most serious first:
1. Near-trivial. A single linear logistic regression on the top 2,000 variance genes, GroupKFold fold 1: accuracy 0.965, balanced accuracy 0.891. Tumour type is strongly encoded by tissue-of-origin expression, so the benchmark would separate methods mostly on the rare classes. Fix: keep it, but report balanced accuracy or log-loss, or merge or drop classes with fewer than about 20 samples.
2. Width. 54,571 float features against 3,261 rows. Most tabular learners (and in-context models) can't use this many features without preselection, so the benchmark tests feature handling more than learning. Fix: ship a filtered version (for example protein-coding genes, or the top 5-10k by variance chosen inside each training fold), or state that width is the point of the task.
3. Tiny classes. breast 10, DNET 12, synovial 13, hepatoblastoma/HCC 17, STE NOS 19. With 3 group folds, some test folds hold about 3 of these, so per-class scores are noisy. "supratentorial embryonal tumor NOS" is a vague label. Fix: set a minimum class size.
4. Age and sex are shortcuts for some classes (breast 10/10, cervical 21/22, testicular 51/62, pheo 18/24 are age >20; testicular and gynaecological classes also mark sex). These are legitimately known at prediction time, so this is a mild issue only. Missing values: age 407, sex 311, left as NaN, which is fine.
5. Cohort and batch. The samples mix several source cohorts (e.g. TARGET, TCGA AYA, and others), and the diagnosis is partly confounded with source cohort and processing batch. I did not have cohort or batch IDs to check this.

Leakage and copies: there are no duplicate expression rows, the donor groups hold out repeated samples (up to 8 per donor), and I found no post-diagnosis columns. The donor column must be excluded from the features (it's a hash).
Not checked: the source papers in detail; the gene quantification pipeline; whether the label harmonisation matches the source; the full 30-split CV; tree models (skipped because of the width).
```

</details>

<details><summary>Task gamer: treehouse_pediatric_tumor_type</summary>

```text
treehouse_pediatric_tumor_type: task gamer report

VERDICT: The task can barely be gamed. Formats left by the source cohorts predict the label on their own,
but on top of gene expression they lower log loss by only about 0.002, at or just above noise. No copies
across donors, no column from after the prediction point.

SETUP
- Features: the 500 most variable genes (log2 TPM), plus age, sex and a missingness flag for each.
  Subsampled for speed: genes were cut from 54,572 to the 3,000 most variable, and the models used the first 500 of those.
- Honest baselines:
  - Logistic regression (C=0.05), all 30 splits: log loss 0.1531 (range 0.1171-0.1759). This is the better honest model.
  - LightGBM (200 trees), first 6 splits only: log loss 0.2290 (range 0.182-0.259).
- Noise check, a random column added:
  - LR: 0.1530, per-split change -0.0011 to +0.0009.
  - LGB: 0.2253, per-split change -0.0051 to +0.0107.
- Scripts in the run folder.

EXPLOITS, RANKED BY GAIN
1. Format of the expression values and missing age/sex (work/fmt.py, work/run.py)
   - Features: number of decimal digits in the values, whether age is missing, count of nonzero genes, log of total TPM.
   - Exploited score: LR 0.1512 (gain +0.0019; per split +0.0008 to +0.0034, every split positive, above the noise band).
     LGB 0.2216 (gain +0.0074, per split -0.0055 to +0.0129, inside the noise band).
   - Formats alone, with age and sex but no expression values: LR 1.8006, LGB 1.9142.
     Expression gives 0.15, so formats alone are far from it, but they carry label information.
   - Precision as I measured it: median repr() digits of nonzero values per row is 12-13 for 2,180 rows and 17 for
     1,009 rows (about 70 rows at 14 or 18).
     - Coordinator's note: the column auditor found TCGA/TARGET rows at 15 decimals against 12 for the rest.
       My count uses Python repr digits, so its levels differ, but it shows the same two groups.
     - 17 digits: all breast, cervical and melanoma samples; 61/62 testicular; 67/71 thyroid; 126/143 Wilms; 162/217 neuroblastoma.
     - 12-13 digits: all Ewing, osteosarcoma, rhabdomyosarcoma, AMKL, choroid plexus, lymphoma and rhabdoid samples.
   - Missing age and sex:
     - Age missing for 82/93 AMKL, 23/26 choroid plexus carcinoma, 43/347 glioma.
     - Sex missing for 18/101 ependymoma, 53/880 acute lymphoblastic leukemia (ALL).
   - Would a deployed model have it?
     - Decimal digits: no. They record which file a sample was exported from, not biology.
     - Missing age: partly. It is a property of the source study; keeping it is defensible.
   - Fix: round every expression value to one fixed precision (e.g. 4 decimals) for all rows.

FLAWS THAT HURT AN HONEST MODEL: none found. Dropping training rows was not tested.

ATTACKS THAT FOUND NOTHING
- Near-copies across donors (work/nn.py): each sample's most correlated sample from another donor
  (Pearson, 3,000 genes) never reached r = 0.98. That nearest sample shares the label 95.2% of the time,
  which is biology, not a leak.
- Age format: all whole years (0-32), so no precision signal.
- Sentinel values: none. No missing expression values. Per-sample TPM totals are close to 1e6.
- No time column, so the temporal attacks do not apply. Age, sex and genes are all known when the tumour is
  sequenced, so no column from after the prediction point.

NOT CHECKED
- Row order against the label.
- A classifier of training rows against test rows.
- LightGBM on all 30 splits; models on all 54,572 genes.
- Forum searches; looking the rows up in the GEO file.
```

</details>

<details><summary>Precedent check: treehouse_pediatric_tumor_type</summary>

```text
Precedent check: treehouse_pediatric_tumor_type (2026-11-09)
Verdict: four of the five calls follow precedent. One departs from a Must without a reason written down: issue 2, the SAME_TUMOUR links under SPLIT-24. The register's only flag (LEAK-38 opposite outcomes) has nothing to do with this dataset.

Issue 1, split by donor rather than by study (SPLIT-29/31): CONSISTENT.
  Precedent: sarcoma (Lennart, 2026-10-22, splits.md Cases SPLIT-29/31): IID by patient kept over a split by tissue
  source site. The site was visible (AUC 0.70-0.75) and cost log loss when held out, but a lab types the tumours of new
  patients. The case here is the same in kind and stronger: study within diagnosis has AUC 0.97, and a study split
  cannot score 11 of 27 classes. Siblings in the same batch, not decided yet: tcga_pancancer_tumor_type issue 2 (IID
  kept against the site batch "as sarcoma") and cns_tumor_methylation issue 2 (IID kept against the chip batch). All
  three should be decided together. The optimism has to be stated in splits_comment, as for sarcoma.
  Option (c), a cross-study variant, follows SPLIT-31 ("a candidate for a variant, not a fix").

Issue 2, the six SAME_TUMOUR links: DEPARTS, with no reason written down.
  SPLIT-24 (Must) says never group on a similarity-threshold cluster. The links rest on Pearson >= 0.9958, backed by
  sex and age. No id in the source links them. The evidence.md rows for exact and near copies send copies of one
  entity to LEAK-17 (group) or LEAK-19/LEAK-21 (drop). Precedents for near copies all drop: emscad reposts (LEAK-21),
  qsar_tid_11 salt forms and audiology's 27 copies (LEAK-19). None groups on similarity. Possible distinguishing fact:
  these are six named pairs, not a cluster. The gap is 0.9958 against 0.9913 for any other pair. Both deposits are
  NCI's Ewing cohort (THR30/THR49), so the link has a provenance reason as well as the similarity.
  Reflection prompt:
    Join the six THR49/THR30 pairs into one donor, or drop the THR49 copies?
    **Problem:**
    - SPLIT-24 (Must) bars groups built from a similarity threshold, and these links are not in the source's ids.
    - Precedent for copies of one entity is to drop them (LEAK-19, LEAK-21: emscad, audiology_diagnosis, qsar_tid_11).
    | Option | Pro | Con |
    | (a) join, as shipped: an exception, because these are six named pairs from two deposits of one cohort, set apart
          by a gap and matching sex and age, not a cluster | keeps 5 datasets | first group key in the working copy
          taken from similarity; needs an exception note under SPLIT-24 |
    | (b) drop the THR49 copies (LEAK-19) | follows the rule and the precedents; no exception needed | loses 5 datasets of 3,261 |
    | (c) leave them apart | none | a test tumour can have its twin in training (LEAK-17, Must) |
    Recommendation: (b). It costs 0.15% of the rows and needs no exception. If (a), write the distinguishing fact into
    the definition and the record.
    [^1]: SPLIT-24, LEAK-17, LEAK-19, LEAK-21
  The builder recommends (a). Under the ranking that is a Must yielding to a Should (keeping rows), so it is not
  reasonable unless the curator reads the pairs as an exact key (cohort deposit plus demographics). Dropping the two
  donors with two diagnoses (5 datasets) is consistent with LEAK-20 (jm1).

Issue 3, labels and side inputs: CONSISTENT in keeping them.
  - AMKL kept apart from AML: cns_tumor_methylation keeps the WHO subclasses (draft, same batch). sarcoma merged MFS
    and UPS (2026-10-22) because the study treats them as one spectrum. tcga_pancancer issue 3 weighs merging
    COAD/READ, which is mostly site. AMKL is the same pattern: a subtype that follows one study (99% St. Jude). Merging
    it into AML would follow the sarcoma merge (TP-7), so this pair should be decided alike with tcga issue 3.
  - Age and sex missing by study: no direct precedent. LEAK-13 and LEAK-39 support keeping them with a note.
    Not flagged.

Issue 4, class floor at 10 donors: CONSISTENT. sarcoma dropped MPNST (5 patients) and kept SS at 10. TP-8 Cases
  (forensic_glass, ljubljana_primary_tumor, mic, sarcoma: 3-5 per test fold, kept 2026-10-12). Here 3 donors per
  fold matches.

Issue 5, overlap with tcga_pancancer (336 rows): CONSISTENT with PROV-6/7. Another target and population, unlike the
  heart_disease files, which were the same study and label and were merged. No precedent forces a drop.

Other definition calls:
  - Metric fallback (log loss): CONSISTENT with the MET fallback practice.
  - Age floored and TPM put on one grid (LEAK-13): CONSISTENT. Precision fixes like the earlier recording cases.
  - icd_disease and study_id dropped: CONSISTENT.
No drift found. No third exception of one kind.
```

</details>

<details><summary>Advocate: treehouse_pediatric_tumor_type</summary>

```text
Advocate opening brief: treehouse_pediatric_tumor_type (2026-11-09)
Position: ship, with two changes that need no new rule decision (point 2 and point 3). Strongest first.

1. The task is valid and clean on every check the panel ran. Evidence: claim auditor refuted no claim (0 shared donors on 30 splits, >=3 donors of every class in every test fold, metric computable on all folds); column auditor found no post-diagnosis column; the gamer's best exploit gains 0.0019 log loss over an honest LR (0.1531 -> 0.1512); 0.0% exact copies across the split; split auditor: "RIGHT WITH NOTES". Rules: SEL-1, USE-3/LEAK-1, LEAK-17, LEAK-27-31 (P4, Must) all hold. Outranks "too easy / too wide" objections because those are P6 value questions, below P4 validity, and validity is established.

2. The precision fingerprint left by on_tpm_grid is real; fix it, do not drop the dataset. Evidence: column auditor 15 vs 12 decimals (TCGA/TARGET vs rest), gamer 17 vs 12-13 repr digits, format_alone 0.978. Rule LEAK-13 (Must). Mildest remedy on the ladder: return the rounded value for every entry in on_tpm_grid (on-grid values move <1e-9; auditor checked both groups then read 15 decimals), re-run the format probe. A cleaning fix, no curator choice needed. I concede the curation comment "decimals only say zero or not" is wrong and must be rewritten.

3. SAME_TUMOUR join: concede to option (b), drop the 5 THR49 copies. Evidence: precedent checker shows SPLIT-24 (Must) bars similarity-built groups and every near-copy precedent drops (emscad, audiology, qsar_tid_11; LEAK-19). Cost 5 of 3,261 rows (0.15%). A Must outranks keeping rows (Should); dropping removes the twin-in-training risk (LEAK-17) without an exception. The 4 unjoined pairs >0.99 differ by id (claim auditor); add a one-line note (LEAK-19).

4. Not trivial on the declared metric. Blind reviewer's 0.965 accuracy is not the metric. On log loss the families spread 0.140 (linear) to 0.385 (RF), paired SE 0.004; best single gene skill 0.105; leak-probe shallow trees 0.72/0.79 macro AUC. Rule TP-3/TP-4: `solved` read as natural core of the task (tissue lineage), not a lookup; macro AUC saturating while log loss separates is the TP-3 keep case. Answers "near-trivial".

5. Donor split over study split. Evidence: study split would leave 11 of 27 classes untestable; optimism (0.984 -> 0.85 cross-study) already stated in splits_comment. Rules SPLIT-1/SPLIT-23, precedent sarcoma 2026-10-22 (SPLIT-29/31 Cases) in the same kind with a stronger reason; domain practitioner and split auditor agree. A cross-study variant is SPLIT-31's "variant, not a fix". Decide jointly with tcga_pancancer issue 2 and cns_tumor_methylation issue 2 for consistency.

6. Width (54,571 genes) is the shape gap the batch was accepted for, not a defect. A filtered gene set would be our own feature selection on the table (CLEAN-22: no filter beyond all-zero and exact copies, which are label-free); fold-internal selection belongs to the method, not the dataset. The curator accepted this record as a large-features candidate (2026-11-08 CC). Independent failure: models that cannot take the width fail independently of dataset validity.

7. Labels, floor, missing age/sex, TCGA overlap: keep with notes. Floor 10 donors = sarcoma precedent (TP-8 Cases, 3 per test fold); source's harmonised labels kept (TP-7, USE-5), AMKL/AML to be decided alike with tcga COAD/READ and sarcoma MFS/UPS; age/sex missingness gains only 0.189 -> 0.183 and is a source property kept under LEAK-13/LEAK-39 with a note (gamer: "keeping it is defensible"); 336-row TCGA overlap is a distinct target and population (PROV-6/7, precedent checker consistent). Add the domain note "diagnosis from scratch, no provisional diagnosis input" to fit_reason (USE-8).
```

</details>

<details><summary>Critic: treehouse_pediatric_tumor_type</summary>

```text
Critic opening brief: treehouse_pediatric_tumor_type (2026-11-09)
Position: ship only after changes 1 and 2; points 3-5 are notes or curator calls. No point argues exclusion.

1. Precision fingerprint left by our own fix (P4, LEAK-13 Must; repair).
   Problem: on_tpm_grid recomputes only the off-grid TCGA/TARGET values, so those rows now carry 15 written decimals
   against 12 for every other study (column auditor). The task gamer sees the same two groups (17 vs 12-13 repr
   digits: all breast/cervical/melanoma, 126/143 Wilms on one side; all Ewing/osteo/RMS/AMKL on the other). Format
   alone scores macro AUC 0.978 (leak probe); the gamer's format features lower LR log loss 0.1531 -> 0.1512, every
   one of 30 splits positive, above the noise band. The curation comment says the decimals "only say zero or not",
   which the evidence contradicts.
   Effect: a model can read the source study from a recording artifact a deployed model would never see.
   Remedy: return the rounded value for every entry (or round all output to 12 decimals), re-run the format probe,
   fix the comment.

2. SAME_TUMOUR join groups on a similarity threshold (P4, SPLIT-24 Must; fix the definition).
   Problem: six donor links rest on Pearson >= 0.9958 plus sex/age, not on a source id. SPLIT-24 bars such groups;
   every near-copy precedent drops (emscad LEAK-21, audiology and qsar_tid_11 LEAK-19) (precedent checker).
   The gap is thin: other-donor pairs reach 0.9914 with matching age and sex (claim auditor).
   Remedy: drop the THR49 copies (LEAK-19; 5 of 3,261 rows), no exception needed. Optional: note that the 4
   other-donor pairs > 0.99 were checked by id only.

3. Study confounding makes scores optimistic for a new site (P4, SPLIT-29/31, LEAK-15/39; note, curator call).
   Within-diagnosis study AUC median 0.97; leave-study-out accuracy 0.984 -> 0.85 (TARGET AML 0.98 -> 0.35);
   11 of 27 classes from one study. I accept the donor split (sarcoma precedent), but it must be decided together
   with tcga_pancancer issue 2 and cns_tumor_methylation issue 2, and splits_comment must keep the numbers.

4. Age/sex missing by study (P4, LEAK-15, USE-6 Should; curator call).
   Missing age marks AMKL (82/93) and choroid plexus (23/26), AUC 0.90/0.92; log loss 0.189 -> 0.183. The
   practitioner would always have age and sex. Small gain; keep with the note, but put it to the curator as an
   explicit question rather than settle it in the builder's favour.

5. Flat labels that follow a study (P3, USE-5, TP-7 Should; note or merge).
   AMKL is a WHO subtype of AML and 99% St. Jude; log loss charges an AMKL -> AML call fully. Decide alike with
   tcga COAD/READ and sarcoma MFS/UPS (merged). Remedy: at least a note on the hierarchy; merging is the curator's.

6. Use-case fit stated too favourably (P3, USE-1/USE-8 Should; note).
   No provisional diagnosis input, settled textbook cases, closed set of 27 of 111 diagnoses: this is diagnosis
   from scratch, not confirm/revise (practitioner). Remedy: say so in fit_reason.

7. Width and near-saturation (P6, TP-3/TP-4; quality, not a reason to exclude).
   54,571 genes over 3,261 rows; logreg reaches 0.965 accuracy, macro AUC 0.999 (blind reviewer, builder). Log loss
   still spreads families 0.140-0.385 (paired SE 0.004), so it stays a task. Remedy: none required; at most a note
   that width is part of the task. Metric source (Comitani) read from a snippet only: re-check once (MET-1).
```

</details>
