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

CC (2026-12-12, Andrej): the 460 training datasets with a ribo-depletion-like library profile stay, with their shortcut's size in the notes: they sit only on the research side, which always trains, and the score does not improve without them (review issue 11, b, under the rule on routes as amended for shortcuts on rows the split never scores).

**Assessment (AI, 2026-11-08):** distinct from tcga_pancancer_tumor_type (PROV-7): only the paediatric cut ships (3,477 datasets, 366 of them TCGA tumours); the whole compendium would be a version of the TCGA task (PROV-6).

**Assessment (AI, 2026-12-03):** `Class-dependent Recording` added (review issue 8, b). Fixed: the TPM written precision of TCGA and TARGET (every TPM on RSEM's grid) and the age's precision by study, and age and sex, whose missingness marked St. Jude's two classes, are dropped (issue 2). Kept with a note: the study's trace in the expression (within a diagnosis the study separates at median ROC AUC 0.97) and 11 of the 27 classes taken 90% or more from one study; on the expression alone a study's rows of shared classes lean towards its own classes by at most 0.006 (St. Jude), apart from THR11's 12 gliomas (0.11 against 0.014 towards the dysembryoplastic neuroepithelial tumour).

**Assessment (AI, 2026-12-04):** `Selection Bias` added (review issue 6, b). The class floor drops 116 of the 416 partner-hospital datasets (28%, 58 diagnoses, open ones such as `sarcoma` and `acute leukemia` among them) against 95 of the 3,061 research datasets (3%); 2,368 of the 3,256 shipped datasets come from TARGET, St. Jude and TCGA; every label is settled. A linear model's log loss is 0.116 on the research tumours and 0.443 on the partners' under a split by patient; the shipped split scores the partners only (task probe 0.492 to 0.808).

**Assessment (AI, 2026-12-12):** correction to the `Class-dependent Recording` evidence of 2026-12-03 (review issue 11, b). Issue 8's background said every dataset is poly(A) RNA-seq, so no library-protocol route exists. That is wrong: 460 research datasets carry a ribo-depletion-like profile (more than 10% of the TPM on small non-poly(A) RNAs; 357 also with mitochondrial rRNA below 0.3%), mostly TARGET's acute lymphoblastic leukaemias (312) and THR33's and THR20's medulloblastomas (61). Models use it (route test pull 0.051 and 0.155, p < 0.0005), but it reaches 1 of the 300 scored datasets and training without it is no better (+0.0085, SE 0.0059), so it is kept with a note under the rule on routes. Issue 8's keep of the study routes is unchanged.

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (every TPM rounded alike, LEAK-13; the five THR49 second deposits dropped, SPLIT-24; both applied); disputed: SPLIT-1/SPLIT-23/LEAK-39 (patient vs study split), LEAK-15/USE-6 (age and sex missing by study), USE-5/TP-7 (AMKL beside AML), TP-3/CLEAN-22 (width); for the curator: issues 1-4. Priority 3: gap +, use case 0, source +, shape +, risk - (multiclass is thin; a tumour board's diagnosis, fit approximate; a Scientific Data descriptor with a GEO deposit; 3,256 rows x 54,573 features, grouped; diagnosis entangled with the study).

CC (2026-12-12, Andrej): the patient's age at diagnosis is restored as an input, in whole years with the blanks left missing; the sex stays out, as the expression carries it (review issue 12, change, A′: "Restore age in whole years, blanks as missing, sex left out."). The drop of 2026-12-03 rested on a measurement under the split by patient; on the hospital split that ships, the age lowers the linear log loss of the scored rows with an age by 0.0072 (SE 0.0041) and the St. Jude blank route reaches only 8 of the 300 scored rows, moving them towards their true class; it is kept as a potential leak with a note.

CC (2026-12-12, Andrej): `lymphoma` (ICD-O 9590/3 on all 22 datasets) and `supratentorial embryonal tumor NOS` (9473/3 on all 19) stay as classes: unlike the "not otherwise specified" diagnoses `sarcoma_methylation_classification` drops, which were the residual of that task's own classes, `lymphoma` is a lineage no other class covers and the embryonal tumour a diagnosis the WHO 2016 classification lists (review issue 13, ok, a).

**Assessment (AI, 2026-12-12):** second round applied (issues 12 A′ and 13 a) with the panel's text fixes. Shipped frame: 3,028 datasets of 2,935 patients, 54,564 genes and `age_at_diagnosis` (0 to 32 years, missing for 394; 88% of the acute megakaryoblastic leukaemia and 96% of the choroid plexus carcinoma datasets, 8 of the 300 scored ones), 27 classes. Counts corrected in the definition: 3,664 all-zero and 353 copied genes; 210 datasets (116 partner, 94 research) below the class floor; 537 datasets in the 11 classes 90% or more from one study; acute megakaryoblastic leukaemia 84 donors; 331 TCGA datasets; 45 St. Jude `_R` samples flagged; 65 patients with more than one dataset (these correct the 3,256 datasets, 3,010 patients and "212 with 2 to 8 datasets" of the 2026-11-09 Assessment and the Outcome); about 40% of TCGA's and TARGET's positive TPM values on RSEM's grid (not 0.2%); the TPM sums to 1e6 before the copied genes are dropped. The notes now say that the partners' tumours are largely relapsed, refractory or rare, and that 84 of the 300 scored datasets come from 34 patients with 2 to 6 of them (log loss 0.455 per dataset, 0.438 per patient). They also name acute megakaryoblastic and acute myeloid leukaemia as a study pair, and the splits comment no longer claims that the model families separate more. The metric reason places Comitani et al. 2023 on an earlier version of this compendium (v9). The leaf is `L-PLACE.sets` (issue 7's Resolved line says `L-PLACE.units`). The phrase "without access restrictions" of the 2026-11-08 Assessment is the descriptor's abstract, not the GEO page. `dataset check`: 0 errors, 0 warnings (3 accepted). Task probe on the hospital split (10,000 features drawn at random): linear best, log loss 0.481 against 3.009 for the prior (macro ROC AUC 0.989), LightGBM 0.607, random forest 0.904; the flag few_minority, as before the age was restored (class floor, review issue 10).

## Review

**Outcome:** added. The paediatric and young-adult cut of the Treehouse Tumor Compendium v25.01 PolyA (Beale et al.
2025, GEO GSE294351): the diagnosis of a childhood or young-adult tumour (27 classes) from its RNA-seq expression
(54,564 genes) and the patient's age, 3,028 datasets of 2,935 patients; Treehouse's 11 clinical partner hospitals are held out in five test sets (300 datasets), the research studies always train. The AI recommends shipping it. On the held-out hospitals the task probe (10,000 genes drawn at random) gives log loss 0.492 for the best family (a linear model on selected genes, macro ROC AUC 0.982), 0.640 for LightGBM and 0.808 for a random forest, against 3.029 for the prior, so it ranks models (issue 4; measured before the age was restored and the later samples dropped). Every gene is kept.
The panel's two fixes are applied. Every expression value is now rounded the same way. Our first fix had rounded only TCGA's and TARGET's values, which left them with more written decimals than the other studies, a mark of the source study that a model could read. And the five second deposits (THR49) of NCI sarcoma tumours, linked to their first deposit by similarity only, are dropped: 5 of 3,261 datasets, 3,256 remain. The scores
are no longer optimistic for a new hospital: the partner hospitals are held out (issue 1, D). Second round (2026-12-12): issue 11 resolved (the ribo-depletion-like rows kept with a note, under the rule on routes), issues 12 and 13 decided and applied (the age restored in whole years, sex left out; both catch-all classes kept); the shipped frame has 3,028 samples of 2,935 patients, 54,564 genes and the age.

**Main points:** Nothing open. Settled: the age restored in whole years, blanks missing, sex left out (issue 12, A′, 2026-12-12); `lymphoma` and `supratentorial embryonal tumor NOS` kept as classes (issue 13, a, 2026-12-12); the 460 ribo-depletion-like training rows kept with their shortcut's size recorded, under the rule on routes for a shortcut on rows the split never scores (issue 11, b, 2026-12-12); partner hospitals held out (issue 1, D, 2026-12-03); age and sex dropped (issue 2, B, 2026-12-03; the age restored by issue 12); acute megakaryoblastic leukaemia kept as a class beside acute myeloid leukaemia (issue 3, A, 2026-12-02); every gene kept (issue 4, A, 2026-12-03); typed as experimental results (issue 5, a, 2026-12-03); `Selection Bias` (issue 6, b, 2026-12-04); declared as `UnseenGroup`, a tumour sent by a hospital the data does not hold (issue 7, c, 2026-12-03); the `Class-dependent Recording` marker with all 27 classes (issue 8, b, 2026-12-03; its "no library-protocol route" background reopened by issue 11); the 228 later samples whose diagnosis was already known dropped (issue 9, d, 2026-12-04); the class floor of 10 donors, its reason measured on the hospital split (issue 10, A, 2026-12-09). Second round (2026-12-12, Andrej): issues 11, 12 and 13 decided and applied.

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

11. **Keep the 460 training rows with a ribo-depletion-like library profile, although models take a shortcut from them?**

    * **Problem:**
      - Issue 8's background says every dataset is poly(A) RNA-seq and that no library-protocol route exists, but 460 research rows put more than 10% of their TPM on small RNAs that carry no poly(A) tail, with histone mRNA about ten times higher and mitochondrial rRNA nearly absent, the marks of a ribosomal-RNA-depletion library (TARGET's acute lymphoblastic leukaemias 312, THR33 40, THR20 21, THR37 13, and a looser kind in St Jude's study THR24).
      - The route test the rules ask for, never run before, shows that models use the route: this profile's rows of other classes are pulled towards acute lymphoblastic leukaemia and medulloblastoma, the two classes it mostly carries, by a weighted difference of 0.051 (loose profile) and 0.155 (strict profile), p < 0.0005 for both.
      - The route stays on the training side: 1 of the 300 scored rows has the loose profile and none the strict one, and training without the 460 rows changes the scored log loss by +0.0085 (SE 0.0059), no better.
    * **Reopens:** issue 8, settled by Andrej on 2026-12-03 as option b (the `Class-dependent Recording` marker, all 27 classes kept); the decision on the study routes stands, its background sentence "no library-protocol route exists" falls.
    * **Trade-off:** keeping the 460 rows keeps 15% of the rows, 312 of TARGET's 460 acute lymphoblastic leukaemias and 66 of the 118 medulloblastomas, along with a measured shortcut that reaches 1 scored row; dropping them removes the shortcut, and no score gain was measured from doing so.
    * **Background:**
      - The descriptor keeps poly(A) and ribo-depleted libraries in separate compendia: some datasets "were ultimately determined to have been generated via a ribosomal RNA depletion library preparation", and "Datasets determined to be in the wrong compendium are removed" (Beale et al. 2025). These rows were not removed.
      - Loose profile: more than 10% of the TPM on the small non-poly(A) RNA genes (RN7SK, RN7SL, SNORD, RNU and the like): 460 rows, 1 scored (a TH40 synovial sarcoma). Strict profile: the loose one with the mitochondrial rRNA (MT-RNR1 and MT-RNR2) below 0.3% of the TPM: 357 rows, none scored. St. Jude's high rows (small-RNA share 0.11 to 0.20) keep their histone and mitochondrial rRNA levels, so they do not fit the ribo-depletion pattern and the strict profile leaves them out.
      - The marks inside one study and class (devil's advocate; shares of the TPM, medians):

        | Rows | Small-RNA share | Histone share | Mitochondrial rRNA share |
        |---|---|---|---|
        | TARGET acute lymphoblastic leukaemia, high rows (312) | 0.71 | 0.0099 | 0.0007 |
        | TARGET acute lymphoblastic leukaemia, low rows (148) | 0.007 | 0.0009 | 0.0115 |
        | THR20 medulloblastoma, high rows (21) | 0.80 | 0.0023 | 0.0002 |
        | THR20 medulloblastoma, low rows (18) | 0.03 | 0.0004 | 0.0101 |

      - The rows of each profile by class and study (mediator):

        | Class | Loose (460) | Strict (357) |
        |---|---|---|
        | acute lymphoblastic leukaemia | 325 (TARGET 312, St. Jude 8, THR08 5) | 282 (TARGET) |
        | medulloblastoma | 66 (THR33 40, THR20 21, THR18 2, THR32 2, St. Jude 1) | 62 (THR33 39, THR20 21, THR32 2) |
        | ependymoma | 18 (THR37 13, St. Jude 5) | 8 (THR37) |
        | glioma | 16 | 2 |
        | choroid plexus carcinoma, megakaryoblastic leukaemia, embryonal rhabdomyosarcoma (St. Jude) | 22 | 2 |
        | 7 other classes (osteosarcoma 4, acute myeloid leukaemia 3, thyroid 2, 4 with one row) | 13 | 1 (osteosarcoma) |

      - The task gamer, without our notes, found the same rows from their TPM sums: 379 training rows (310 acute lymphoblastic leukaemia, 69 medulloblastoma) sum to 0.866e6 to 0.995e6 instead of 1e6, as the definition drops copied genes, many of them small-RNA paralogues; every scored row sums to 1e6.
    * **Effect on the task:** a model learns part of acute lymphoblastic leukaemia and medulloblastoma from the library rather than the tumour, and the route's rows of the other classes are read worse for it; on the scored partner tumours this buys nothing measurable, as only one of them carries the profile.
    * **Experiments:**
      - Route test (mediator): logistic regression on the 500 most variable genes of the training side, out of fold over 2 x 5 folds grouped by donor on all 3,028 rows. "Pull" is the probability a row puts on acute lymphoblastic leukaemia and medulloblastoma; the difference compares the route's rows of the other classes with the other rows of the same classes, weighted by the route's rows per class; p is one-sided, from permuting the route label within each class (2,000 draws).

        | Profile | Rows (scored) | Route rows of other classes | Pull, route rows, e.g. | Pull, other rows, same class | Weighted difference | p |
        |---|---|---|---|---|---|---|
        | loose | 460 (1) | 69 (ependymoma 18, glioma 16, choroid plexus carcinoma 10, ...) | glioma 0.091, acute myeloid leukaemia 0.147 | 0.005, 0.019 | 0.051 | < 0.0005 |
        | strict | 357 (0) | 13 (ependymoma 8, glioma 2, ...) | glioma 0.705, ependymoma 0.061 | 0.005, 0.015 | 0.155 | < 0.0005 |

      - Within the two carried classes, the route's rows are far easier (same run, log loss, lower is better):

        | Class | Loose-route rows | Other rows |
        |---|---|---|
        | acute lymphoblastic leukaemia | 0.003 (325) | 0.052 (479) |
        | medulloblastoma | 0.026 (66) | 0.291 (52) |

      - Recorded against second round; the score-side tests are logistic regression on the five shipped splits, log loss of the 300 scored rows, SE clustered by patient:

        | Quantity | Recorded (issue 8, 2026-12-03) | Second round | Source |
        |---|---|---|---|
        | Library route | "no library-protocol route exists" | 460 rows (loose), 357 (strict) | devil's advocate, mediator |
        | Route test | not run | 0.051 (loose), 0.155 (strict), p < 0.0005 | mediator |
        | Scored rows on the route | not counted | 1 of 300 (loose), 0 (strict) | column auditor, mediator |
        | Small-RNA genes dropped, TPM renormalised | not run | +0.0016 (0.0025) | devil's advocate |
        | The 460 rows not trained | not run | +0.0085 (0.0059) | devil's advocate |
        | The task gamer's 379 low-TPM rows not trained | not run | 0.387 against 0.381 (no gain) | task gamer |

      - The column auditor first measured a gain of 0.02 from dropping the small-RNA genes; it comes from selecting the 500 most variable genes, which the small RNAs then fill: 0.004 to 0.008 with 2,000 genes, none on a fixed gene set (devil's advocate).
    * **Consistency:** `sarcoma_methylation_classification` kept a smaller lean of its arrays (0.044 against 0.024, a difference of 0.020); `tcga_pancancer_tumor_type` dropped the classes whose route models recognised (its issues 1 B and 7 c), but there the route reached tested rows; issue 8 kept the study routes on a pull of 0.003 or less, below `sarcoma`'s kept lean, and THR11's 0.117 as possibly biology; this route pulls 0.051 (loose) or 0.155 (strict) and comes from the library preparation, so keeping it rests on the scored side alone: 1 of the 300 scored rows has the loose profile, none the strict one[^l39_11][^prec_11].
    * **Panel:** the devil's advocate found the route and recommends keeping the rows with a note; the advocate agrees, as dropping them follows a source rule the source did not apply and costs a large part of TARGET's acute lymphoblastic leukaemias for no gain; the critic concedes the keep but asked for the route test to be run or its absence stated (now run); the mediator recommends b.
    * **Reflection:** evidence missing: the background was inferred from the compendium's name, not tested, and the descriptor's "removed when found" was read as "none present".
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | a | No note, background as written (implemented) | 3,028 rows; the marker's evidence and the notes unchanged | no change | the record states a false fact; a measured shortcut goes unrecorded, where the rule asks for its size in the record |
      | b | Keep the rows with the measured size and the scored-side fact | 3,028 rows; the marker's evidence and the potential-leak note give the route by study and class, the route test, the 1 scored row and the two score-side tests, with the fact that the route never reaches the score | no data change; the shortcut cannot pay on the scored rows; training without the rows is no better | a known shortcut stays in the training data a participant sees |
      | c | Drop the 357 strict-profile rows | 2,671 rows (TARGET acute lymphoblastic leukaemia 282, THR33 39, THR20 21, THR37 8, 7 others); 27 classes | removes the clearest route; applies the source's own rule ("removed") | 282 of TARGET's 460 acute lymphoblastic leukaemias leave (61%; 282 of the class's 804, 35%); 62 of 118 medulloblastomas leave, THR33's 39 of 40; no score gain measured |
      | d | Drop the 460 loose-profile rows | 2,568 rows; 27 classes | removes every route row | takes St. Jude rows whose profile is not ribo-depletion; the largest loss; no score gain measured |

    * **Recommendation:** b: the shortcut is real but sits on rows the split does not score (1 of 300 scored rows has the loose profile, none the strict one), and the score-side tests show no gain from removing it. b treats the shortcut as small, which the rule leaves to the curator for each dataset[^l39_11], with its size recorded (0.051 loose, 0.155 strict; 1 of 300 scored rows). Issue 8's keep is no precedent for it: there the study routes pulled 0.003 or less and THR11's 0.117 was read as possibly biology. c is the option that follows the rule's "removed" (and the source's own removal rule). **Decision:** a, b, c or d?

    **Notes for the AI:**
    - b: record: an Assessment line correcting the library-route background of the `Class-dependent Recording` marker (the two profiles, rows by study and class, the route test, 1 of 300 scored rows, +0.0016 and +0.0085), a CC line. dataset.py: the marker's evidence bullet and a `Potential leak, kept on purpose:` note (the ribo-depletion-like rows, the descriptor's "removed" sentence, the exception's fact: no scored row on the strict profile, 1 on the loose). No row changes; re-run `dataset check`.
    - c: in `shipped_cut`, after the later-sample drop and before the class floor, compute from the raw TPM each row's share on the small non-poly(A) genes (symbols matching `^(SNOR|SCARNA|RNU|RN7S|Y_RNA|RNY|Metazoa_SRP|RNA5|RNA18|RNA28|RNA45|7SK)`) and on MT-RNR1 + MT-RNR2; drop the rows with a small-RNA share above 0.10 and a mitochondrial rRNA share below 0.003; assert 357 dropped and no class below the floor; update the counts, `changes`, the class shares, the marker evidence and the splits comment; re-run `dataset check`, the task, leak and group probes and the split tests.
    - d: as c with the small-RNA share alone (assert 460 dropped).

    **Andrej (2026-12-12, chat):** "Something like this shouldn't be an issue at all." Then: "add the sentence and apply treehouse 11" (the sentence for shortcuts on rows the split never scores, in the rule on routes).

    **Resolved (2026-12-12, Andrej):** b, by the rule on routes as amended the same day: a shortcut that sits only on
    rows the split never scores, and whose removal does not improve the score, is kept with its measured size in the
    record and needs no call. Both conditions hold: 1 of the 300 scored rows has the loose profile and none the strict
    one, and training without the 460 rows changes the scored log loss by +0.0085 (SE 0.0059). dataset.py: a
    `Potential leak, kept on purpose:` bullet in the curation notes gives the two profiles, the rows by study and class,
    the descriptor's "removed" sentence, the route test (0.051 and 0.155), the scored-side facts and the two score-side
    tests. No rows, classes or splits change. Record: an Assessment line correcting issue 8's background (a
    library-protocol route does exist), a CC line, and this line.

    [^l39_11]: **LEAK-39** (Must): "A route that is a batch of the source (a sequencing centre, run or read length,
      array type, tissue material) and follows the classes is judged by the shortcut models take from it, measured with
      a route test (the route's rows of the other classes scored out of fold: are they pulled towards the class the
      route mostly carries?): with no measured shortcut it is kept with the marker; a shortcut models use is removed
      (the route's rows dropped, or the class when the route carries all of it); a small shortcut is the curator's call
      for each dataset, with its measured size in the record."
    [^prec_11]: Precedents: `sarcoma_methylation_classification` issue 3 (lean kept); `tcga_pancancer_tumor_type` issues
      1 B and 7 c (routes dropped, Andrej, 2026-12-03 and 2026-12-07); this record's issue 8 b (Andrej, 2026-12-03).

12. **Restore the patient's age (whole years, blanks kept as missing, sex left out), now that only the partner hospitals are scored?**

    * **Problem:**
      - Age and sex were dropped on a measurement under the patient split, where the missing-value flags gave 3% of the linear log loss and 28% of the megakaryoblastic leukaemia's, and the hospital split that replaced that split the same day was never measured.
      - On the shipped split, age as a value lowers the linear log loss of the 292 scored rows that have an age by 0.0072 (SE 0.0041), and the missing-age flag adds nothing there (+0.0012, SE 0.0022), so the recorded failure does not reproduce.
      - Sex is carried by the expression for every row (XIST, RPS4Y1) and the recorded sex disagrees with the expressed one on 109 rows, so only age is at stake.
    * **Reopens:** issue 2, settled by Andrej on 2026-12-03 as option B (age and sex dropped, expression the only input).
    * **Trade-off:** restoring age gives the input every tumour board holds (−0.0072, SE 0.0041, on the scored rows with an age); keeping the drop removes St. Jude's blank route, which reaches 8 scored rows and moved them towards their true class in this run.
    * **Background:**
      - 394 of the 3,028 rows have no age; St. Jude leaves it blank for 88% of the megakaryoblastic leukaemias and 96% of the choroid plexus carcinomas, the two classes it holds almost alone. 8 of the 300 scored rows have no age (5 acute lymphoblastic leukaemia from TH16 and TH27, 3 glioma from TH34 and TH46).
      - A′ restores the age as the definition had it before issue 2: whole years (which removes the study's decimals), a blank left missing, so a model can still read the blank.
      - The blanks reach the score only through those 8 rows; there the flag moves them towards their true class, not towards St. Jude's classes, though one TH16 row's probability on the megakaryoblastic leukaemia rises from 0.095 to 0.156.
    * **Effect on the task:** under the drop a model lacks an input every tumour board has; restored, the St. Jude blank route stays in the training rows and reaches 8 scored rows, which it moves towards their true class on this run.
    * **Experiments:**
      - Recorded against second round (linear model: logistic regression, C = 0.05, on the 500 most variable genes of the training side; log loss, lower is better; second round on the five shipped splits, SE clustered by patient):

        | Measure | Split | Recorded (issue 2) | Second round | Source |
        |---|---|---|---|---|
        | Share of the linear log loss from the missing flags | patient, 10 x 3 | 3% (28% for the megakaryoblastic leukaemia) | not re-run | issue 2 answer |
        | Megakaryoblastic leukaemia log loss, every flag set to present at test | patient, 10 x 3 | 0.267 to 0.669 | not re-run (1 scored row on the hospital split) | issue 2 answer |
        | Genes only (shipped), 300 scored rows | hospital | not run | 0.4555 | mediator |
        | Age added, blanks imputed at random (no missingness signal) | hospital | not run | 0.4485, −0.0069 (0.0040) | mediator; devil's advocate −0.0069 |
        | Age and missing flag (A′) | hospital | not run | 0.4459, −0.0096 (0.0052) | mediator |
        | Age added, the 292 rows with an age | hospital | not run | −0.0072 (0.0041) | mediator |
        | Flag beyond age, the 292 rows with an age | hospital | not run | +0.0012 (0.0022) | mediator |
        | Flag beyond age, the 8 rows without one | hospital | not run | 0.805 to 0.661, −0.144 (0.132) | mediator |
        | LightGBM (the split auditor's untuned configuration, genes only 0.957), age added | hospital | not run | −0.065 (0.057) | devil's advocate |

      - The 8 scored rows without an age, log loss per row (genes only / age imputed / age and flag) and the probability on the megakaryoblastic leukaemia (genes only, then age and flag); one TH16 row carries most of the gain:

        | Hospital | Class | Log loss | Megakaryoblastic leukaemia probability |
        |---|---|---|---|
        | TH16 | acute lymphoblastic leukaemia | 5.681 / 5.716 / 4.663 | 0.002 to 0.013 |
        | TH16 | acute lymphoblastic leukaemia | 0.627 / 0.635 / 0.573 | 0.095 to 0.156 |
        | TH16 | acute lymphoblastic leukaemia | 0.014 / 0.014 / 0.010 | 0.000 |
        | TH27 | acute lymphoblastic leukaemia (2 rows) | 0.025 / 0.024 / 0.014 and 0.015 / 0.014 / 0.008 | 0.001 |
        | TH34 | glioma (2 rows) | 0.025 / 0.023 / 0.013 and 0.014 / 0.013 / 0.008 | 0.000 |
        | TH46 | glioma | 0.002 / 0.002 / 0.001 | 0.000 |

    * **Consistency:** `cns_tumor_methylation_classification` dropped age, sex and location (its issue 11 e) on the reverse facts: its scored rows carry the blanks (298 of 2,654 tested rows), the flags alone gained −0.0032 (SE 0.0009) on held-out sources and the values nothing (+0.0011, SE 0.0011); here the values carry the gain and the blanks a noise-sized one on 8 rows, so it is no precedent for keeping the drop[^cns_12].
    * **Panel:** the critic asks for A′, as age is known when the tumour is sequenced and the recorded reason was measured on a split that no longer ships; the advocate and the devil's advocate keep B with the reason rewritten, as the gain is under 2 SE and the blank route stays in training (the advocate feared the 8 scored blanks would be pushed towards the megakaryoblastic leukaemia, which the run does not show); the mediator recommends A′, weakly[^rules_12].
    * **Reflection:** a split changed since: the decision was right where it was measured (the patient split, which scored St. Jude's rows), and it was not re-measured when the split it rested on was replaced the same day.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | B | Keep the drop (implemented) | expression only; the dropped-columns note rewritten for the hospital split (a training-side route, the age's gain under 2 SE) | no route of any kind in the inputs | drops an input every board has, on a reason that no longer reproduces |
      | A′ | Restore age in whole years, blanks as missing, sex left out | one column back; a note on the St. Jude blank route and the 8 scored blanks | the input every board has; −0.0072 (SE 0.0041) on the rows with an age; the blank route measured harmless on the score | a known blank route in the training rows (88% and 96% blank in St. Jude's two classes); gain under 2 SE |
      | A″ | Restore age with the blanks imputed by us | one column back, no blank | no blank route | an imputation of ours on 394 rows; departs from the published values |

    * **Recommendation:** A′, weakly: the recorded reason does not hold on the hospital split, the measured effects on the score (the values help, the blanks are neutral to helpful on 8 rows) leave the drop no rule to stand on, and age is a legitimate input; B stays a reasonable call on the gain being under 2 SE, and either way the reason is rewritten for the hospital split. **Decision:** A′, A″ or B?

    **Notes for the AI:**
    - A′: in `_clean`, build `age_at_diagnosis` from `age_at_dx` floored to whole years, `unknown` as missing; sex stays out. Update `known`, `changes`, the prediction point, the features bullet and the dropped-columns note (sex only: carried by the expression, 109 rows disagree), and add a `Potential leak, kept on purpose:` note on the St. Jude blank route (88% and 96%, the 8 scored blanks, the tables above). Record: CC line. Re-run `dataset check`, the task probe and the leak probe (missing-indicator probe).
    - A″: as A′, with the blanks filled from the training side's ages (as the second-round test drew them at random from the rows with an age) inside the definition, the imputation named in `changes` and the note.
    - B: rewrite the dropped-columns note and the record's reason for the hospital split (a training-side route; the gain table above; cns set apart by its reverse facts); no data change.

    [^cns_12]: Precedent: `cns_tumor_methylation_classification` issue 11 e (Andrej, 2026-12-09): age, sex and location
      dropped because their blanks carried the diagnosis across held-out sources.
    [^rules_12]: **USE-6** (Must): anything known at the prediction point is a legitimate input. **LEAK-15** (Must): an
      artefact confined to features a practical model would not rely on is fixed or kept with a note; the drop (B) and
      the note (A′) both meet it, so the rules leave a weighing.

    **Andrej (2026-12-12, change):** Option A′: Restore age in whole years, blanks as missing, sex left out.

    **Resolved (2026-12-12, Andrej):** A′: `_clean` builds `age_at_diagnosis` from `age_at_dx`, rounded down to whole years, with `unknown` as missing (394 of 3,028 datasets, 8 of the 300 scored); the sex stays out. dataset.py: `known`, `changes`, the prediction point and the features bullet name the age; a sex bullet (carried by the expression, 109 datasets disagree) replaces the dropped-columns note; a `Potential leak, kept on purpose:` bullet gives the St. Jude blank route (88% and 96% blank in its two classes, the 8 scored blanks, the gain tables above). Record: a CC line. `dataset check`: 0 errors, 0 warnings.

13. **Keep `lymphoma` and `supratentorial embryonal tumor NOS` as classes, when `sarcoma_methylation_classification` dropped its "not otherwise specified" diagnoses?**

    * **Problem:**
      - No issue decided the two catch-all classes (issue 3 covered the megakaryoblastic leukaemia only), while `sarcoma_methylation_classification` dropped its 14 cases of three "not otherwise specified" diagnoses because they name no type.
      - All 22 `lymphoma` rows carry ICD-O 9590/3, "Malignant lymphoma, NOS", and no source column names a type, so the class cannot be re-targeted; it is the only lymphoma class among the 27, so it overlaps no other class.
      - All 19 `supratentorial embryonal tumor NOS` rows carry ICD-O 9473/3, "CNS embryonal tumor, NOS", a diagnosis the WHO 2016 classification lists; its code, like "Sarcoma NOS", is a not-otherwise-specified one, so the code alone does not set it apart from sarcoma's drop.
    * **Background:**
      - `lymphoma` comes from THR09 (14), THR22 (5), THR31 (2) and the partner TH03 (1); the embryonal class from THR32 and THR14. Scored rows: 1 `lymphoma`, 2 embryonal (of 300).
      - The task's other catch-alls (`sarcoma` 6 donors, `undifferentiated sarcoma NOS` 9, `acute leukemia` 5, `leukemia` 2) already leave with the floor of 10 donors; only these two clear it.
      - What sets `lymphoma` apart from sarcoma's drop: "Sarcoma NOS" was the residual of that task's own classes and overlapped all of them, while here `lymphoma` is a lineage beside the leukaemia types, brain tumours and sarcomas, with no sibling class.
    * **Effect on the task:** on the score, 3 of 300 rows; the blind reviewer, scoring research rows on a 5-fold donor split, saw `lymphoma` at recall 0.86 (confused with the two leukaemias) and the embryonal class at 0.53 (6 called glioma).
    * **Consistency:** departs from `sarcoma_methylation_classification` (`DROPPED_DIAGNOSES`, Andrej, 2026-12-03), with the fact above; nothing changes there[^nos_13].
    * **Panel:** the precedent checker raised it (keep the embryonal class with its fact; for `lymphoma`, first check whether a source column names a type); the advocate checked `icd_disease` and keeps both; the critic concedes the embryonal class and leans to dropping `lymphoma`, as a board does not treat lymphoma as one disease, calling either a reasonable call; the blind reviewer, without our notes, flags both buckets; the mediator recommends a.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | a | Keep both (implemented) | 3,028 rows, 27 classes; each class's ICD-O code and the fact that sets it apart from sarcoma written into the notes | no data change; the label is the source's finest; overlaps no class | `lymphoma` mixes types a board treats apart |
      | b | Keep the embryonal class, drop `lymphoma` | 3,006 rows (1 scored row fewer), 26 classes | follows sarcoma's drop of diagnoses that name no type | loses a lineage no other class covers; the board's first call (lymphoma or not) leaves the task |
      | c | Drop both | 2,987 rows (3 scored rows fewer), 25 classes | the strictest consistency with sarcoma | drops a diagnosis the WHO 2016 classification lists |

    * **Recommendation:** a, with the facts written down: "names no type" in sarcoma meant the task's own residual, while `lymphoma` here is a distinct lineage with no sibling class; b is a weighing the curator may take. **Decision:** a, b or c?

    **Notes for the AI:**
    - a: dataset.py: the target bullet of the curation notes names both classes with their ICD-O codes (9590/3 on all 22 `lymphoma` rows, 9473/3 on all 19 embryonal rows) and the fact that sets them apart from `sarcoma_methylation_classification`'s drop. Record: CC line. No data change.
    - b: in `_clean`, drop `lymphoma` after the class floor (a named list of dropped diagnoses with the reason); assert 3,006 rows and 26 classes; update `predicted`, the counts, the class shares, `fit_reason`, the Selection Bias numbers and the splits comment (one TH03 row leaves the scored side; check the set still holds 33 datasets); re-run `dataset check` and the task probe.
    - c: as b with `supratentorial embryonal tumor NOS` too; assert 2,987 rows and 25 classes.

    [^nos_13]: **USE-5** (Must): predict what the actor would act on, at the resolution they act on it. **TP-7** (Must):
      when the definition builds the target itself (merged or dropped classes), use an established convention.
      Precedent: `sarcoma_methylation_classification` issue 1 e (Andrej, 2026-12-03): "Sarcoma not otherwise specified"
      (11), "Malignant tumour NOS" (2) and "Undifferentiated epithelioid sarcoma NOS" (1) dropped as naming no type.

    **Andrej (2026-12-12, ok):** As implemented (a).

    **Resolved (2026-12-12, Andrej):** a: both classes stay (3,028 datasets, 27 classes), with no data change. dataset.py: the target note names their ICD-O codes (9590/3 on all 22 `lymphoma` datasets, 9473/3 on all 19 embryonal ones) and what sets them apart from the drop in `sarcoma_methylation_classification`. Record: a CC line.

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: issues 1 and 3 to 10 stand; the LightGBM reasons of issues 1 and 10 and the stale counts are text fixes; issue 8's "no library-protocol route" falls on 460 ribo-depletion-like training rows that models use (route test 0.051, p < 0.0005) but 1 scored row carries (issue 11); the age drop's reason does not reproduce on the hospital split (issue 12); the two catch-all classes were never decided against the sarcoma drop (issue 13). With no decision (not yet in `dataset.py`): the fit and the splits comment are to state that the partner tumours are largely relapsed, refractory or rare and that 84 of the 300 scored rows come from 34 patients with 2 to 6 scored samples (their timing unstated, so the later-sample drop does not reach them; scored per row as before); the potential-leak note is to name acute megakaryoblastic and acute myeloid leukaemia as a study pair; the split auditor's floor counted per split is not proposed. Blind review: include with changes (the overlapping and catch-all labels: the megakaryoblastic leukaemia, settled by issue 3, and the two catch-alls, issue 13; the cohort confound, answered by issue 8). Task gamer: barely gameable (best exploit 0.011, within noise). First round: ship after changes (mediator). Full panel; the rebuttal round was skipped because the advocate's and the critic's briefs converged. Claim audit: no claim refuted. Column audit: one cleaning fix, the precision mark left by the TPM rounding (applied). After the fix, 98% of the positive values of every study are written with 15 or more decimals (the direct count). The leak probe's format check still scores macro ROC AUC 0.975 (0.978 before), but it counts at most 8 decimals, so it reads which genes are zero, which is expression, not the mark. Split audit: right with notes (patient split, optimism stated). Task gamer: barely gameable (formats about 0.002 log loss). Blind review: include with changes (finds it near-trivial and too wide; issue 4). Applied with no decision: every TPM rounded alike, the five THR49 second deposits dropped, the near pairs checked by id noted, diagnosis from scratch named in the fit, the Comitani et al. metrics re-read (fallback kept). Disputed and handed over: the split (issue 1), age and sex missingness (issue 2), the AMKL class (issue 3), width (issue 4). The panel's reports below predate the drop (3,261 datasets; 3,256 after it).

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

<details><summary>Second round 2026-12-12: Mediator</summary>

**Judgment record**

```text
Verdict: ship after changes.
Validity: SPLIT-1/SPLIT-23 hold (partner hospitals held out; costs the linear model nothing, 0.454-0.456 against
  0.485-0.490). SEL-7 holds (228 later samples dropped; partner repeats kept with the gap stated). LEAK-39: the study
  routes stand on decision 8's fact (no scored row from a research study); a second route, a ribo-depletion-like
  library profile on 460 training rows, shows a measured shortcut (route test 0.051, p < 0.0005) and reaches 1
  scored row: issue A. LEAK-15/USE-6: the age drop's reason does not reproduce on the shipped split: issue B.
Value: TP-3, TP-8 hold (log loss 0.38-0.50 against a prior of 3.03; the floor of 10 stands on the linear shares
  22% to 62%).
Quality: CLEAN-22 holds (every gene kept). Text stale throughout (counts, a false LightGBM reason): text fixes.
Weighed: size +, source +, use-case fit approximate (partners largely relapsed/refractory, stated).
For the curator: issue A (keep the library route's rows, a LEAK-39 exception on the scored-side fact), issue B
  (age back as A′, or keep the drop), issue C (the two NOS classes against the sarcoma precedent).
```

**Per decision**

| # | Decision | Ruling | One line |
|---|---|---|---|
| 1 | Partner hospitals held out (D) | **stands** | use case and "costs the linear model nothing" reproduce (0.454/0.456 vs 0.485/0.490); the LightGBM "families separate more" reason **falls** (regularised LightGBM gap 0.040 under D, 0.079 under the patient split): text fix |
| 2 | Age and sex dropped (B) | **reopen** | issue B |
| 3 | AMKL beside AML | **stands** | 1 scored AMKL row; confusions 4/452 and 7/93; own entity (USE-5) |
| 4 | Every gene kept | **stands** | CLEAN-22; counts stale only |
| 5 | Experimental results | **stands** | undisputed |
| 6 | `Selection Bias` | **stands** | counts 210/94 |
| 7 | `UnseenGroup`, `L-PLACE.sets` | **stands** | leaf wording is a split-tree cross item |
| 8 | Marker, 27 classes kept | **stands** for the study routes; its background ("no library-protocol route exists") **falls** | issue A |
| 9 | 228 later samples dropped | **stands** | SEL-7 Must, pheochromocytoma case; partner repeats noted (below) |
| 10 | Floor of 10 donors | **stands** | linear shares hold; the LightGBM clause was configuration-bound: text fix; split auditor's option B dropped |

**Changes to make now, no decision needed**

1. Decision 1: delete "the two families separate more (0.44 against 0.18)" from the splits comment, the issue 1
   text it is quoted in and the CHANGELOG; refresh the splits-comment scores from today's genes-only frame (linear
   0.454 pooled; per set 0.71 / 0.33 / 0.33 / 0.28 / 0.61). EV-1.
2. Decision 10: replace the LightGBM clause with "an untuned LightGBM gives near-zero probabilities to thin classes;
   a regularised one does not"; add the split auditor's note A (hepatoblastoma and synovial sarcoma train on 9 rows
   when TH03 or TH40 is held out). The split auditor's option B is not proposed (14% of a regularised LightGBM's
   loss, 8% of the linear model's). TP-8, EV-1.
3. Partner repeats (SEL-7 "the gap stated in the approximate fit"; inherent to the chosen split, accepted with it):
   `fit_reason` and the splits comment say the partner tumours are largely relapsed, refractory or rare (Vaske 2019)
   and that 84 of the 300 scored rows come from 34 patients with 2 to 8 samples, kept because the source gives no
   sample type; per-row scoring stays (0.455 per row, 0.438 per patient; later samples 0.564, first 0.642).
4. Cohort pair in the `Potential leak, kept on purpose:` note: AMKL comes 99% from St. Jude; TARGET's AML held out
   is recognised at 0.931 with 500 genes (0.35 with 100 principal components; give both, or the former); 1 scored
   AMKL row. LEAK-39 marker evidence.
5. The text fixes below.

**Issues for the curator (ranked)**

**A. Keep the 460 training rows with a ribo-depletion-like library profile, although models take a shortcut from them? (LEAK-39 Must; decision 8)**

* **Problem:**
  - Decision 8's background says every dataset is poly(A) and "no library-protocol route exists". False: 460 rows
    put more than 10% of their TPM on small non-poly(A) RNAs, with histone share up tenfold and MT-RNR down
    (TARGET ALL 312, THR33 40, THR20 21, THR37 13, St. Jude 41 of a looser kind). The descriptor says such datasets
    "are removed" from the PolyA compendium; these were not. The task gamer found the same rows blind (379 training
    rows with TPM sums 0.866e6 to 0.995e6, 310 ALL, 69 medulloblastoma).
  - The route test LEAK-39 asks for was never run. Run now (`med_route.txt`; linear model on the 500 most variable
    genes, out of fold over 2 x 5 folds grouped by donor, all 3,028 rows; "pull" = probability on ALL +
    medulloblastoma, the classes the route carries; permutation of the route label within class, 2,000 draws):

    | Route | Rows (scored) | Route rows of other classes | Pull, route rows | Pull, other rows, same classes | Weighted difference | p |
    |---|---|---|---|---|---|---|
    | loose: small RNAs > 10% | 460 (1) | 69 (glioma 16, ependymoma 18, AMKL 7, CPC 10, ...) | e.g. glioma 0.091, AML 0.147 | 0.005, 0.019 | 0.051 | < 0.0005 |
    | strict: and MT-RNR < 0.3% | 357 (0) | 13 (ependymoma 8, glioma 2, ...) | e.g. glioma 0.705, ependymoma 0.061 | 0.005, 0.015 | 0.155 | < 0.0005 |

    Within the carried classes the route rows are far easier: ALL log loss 0.003 against 0.052, medulloblastoma
    0.026 against 0.291. So models do use the route, more than `sarcoma`'s kept lean (0.044 vs 0.024).
* **Effect on the score:** none measured. Only 1 scored row has the loose profile (a TH40 synovial sarcoma), none
  the strict one. On the shipped split: renormalising after dropping the small-RNA genes +0.0016 (SE 0.0025);
  training without the 460 rows +0.0085 (SE 0.0059), i.e. no better. The gamer: dropping its 379 rows 0.387
  against 0.381.
* **Rule:** LEAK-39 (Must): a source batch that follows the classes is judged by the shortcut; "a shortcut models use
  is removed (the route's rows dropped ...); a small shortcut is the curator's call ... with its measured size in the
  record". The measured shortcut lives only on training rows; keeping it is an exception on decision 8's own fact
  (no scored row comes from a research study), which tcga_pancancer could not claim.

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | No note, background as written (implemented) | none | the record states a false fact and omits a measured shortcut |
  | b | Keep the rows; correct the background; the marker evidence and the `Potential leak` note give the route by study and class, the route test above, the 1 scored row and the two score-side tests; the exception's fact: the route never reaches the score | no data change; the shortcut cannot pay on the test side; training without the rows is no better | a known shortcut stays in the training data a participant sees |
  | c | Drop the strict-profile rows (357: TARGET ALL 282, THR33 39, THR20 21, THR37 8, ...) | removes the clearest route; the source's own rule ("removed") | 35% of TARGET ALL, 62 of 118 medulloblastoma rows; THR33 leaves entirely; no score gain measured |
  | d | Drop the loose-profile rows (460) | removes every route row | adds St. Jude rows whose profile is not ribo-depletion (THR24's high rows do not fit the pattern); larger loss; no gain |

* **Recommendation:** b. The shortcut is real (0.051, p < 0.0005) but confined to rows the split never scores,
  and the score-side tests show no gain from removing it; this is the same fact decision 8 accepted for the study
  routes. **Decision:** a, b, c or d?
* **Numbers:** recorded "no library-protocol route"; second round 460 rows, route test 0.051 (loose) / 0.155
  (strict), 1 scored row, +0.0085 (SE 0.0059) without them.
* **Reflection:** evidence missing: the background was inferred from the compendium's name, not tested; the
  descriptor's own "removed when found" was read as "none present".

**B. Restore age (whole years, blanks as missing, sex left out), now that the split scores only partner hospitals? (USE-6 Must against LEAK-15 Must; decision 2, reopen)**

* **Problem:** age and sex were dropped on 12-03 on a measurement under the patient split (missingness 3% of the
  linear log loss, 28% for AMKL; AMKL 0.267 → 0.669 when every flag is set present at test). Split D replaced that
  split the same day and the test was not re-run. Sex is carried by the expression for every row (XIST, RPS4Y1) and
  disagrees with the expressed sex on 109 rows, so only age is at stake.
* **Facts (both sides' disputed fact settled, `med_age.txt`; linear model, 500 genes, the five shipped splits,
  patient-clustered SE):**

  | Variant | Log loss | vs genes only |
  |---|---|---|
  | genes only (shipped) | 0.4555 | |
  | + age, blanks imputed at random (no missingness signal) | 0.4485 | −0.0069 (0.0040) |
  | + age + missing flag (A′) | 0.4459 | −0.0096 (0.0052) |
  | flag beyond age, 292 scored rows with an age | | +0.0012 (0.0022) |
  | flag beyond age, 8 scored rows without one (5 ALL, 3 glioma) | 0.805 → 0.661 | −0.144 (0.132) |

  - The age values carry the gain on the 292 rows with an age (−0.0072, SE 0.0041). The flag adds nothing there and
    does no harm: the recorded failure (rows with an age read worse by a model trained on St. Jude's blanks) does
    not reproduce on D.
  - The blanks do reach the score, on 8 rows, contrary to the critic's premise, but they move those rows towards
    their true class, not towards AMKL as the advocate feared: one TH16 ALL row carries −1.02 of the −1.15 summed
    gain; its AMKL probability rises 0.095 → 0.156 while its true class still gains. Noise-sized.
* **The cns precedent (asked):** its scored rows do carry the blanks (the three source sets test 2,654 of 2,782
  rows; age blank for 298, e.g. every BioChain sample), and there the facts were the reverse: the flags alone gained
  −0.0032 (SE 0.0009) on held-out sources while the values added nothing (+0.0011, SE 0.0011). cns dropped columns
  that helped only through their blanks. Here the values carry the gain and the blanks a noise-sized one on 8 rows.
  So cns is no precedent for B; that fact sets the cases apart.
* **Rules:** USE-6 (Must): age is known at the prediction point, a legitimate input. LEAK-15 (Must): an artefact
  confined to one feature is "fixed ... or kept with a note"; both B (the fix) and A′ (kept with a note) satisfy it.
  So the rules leave it a weighing.

  | | Option | Pro | Con |
  |---|---|---|---|
  | A′ | Restore age in whole years, blanks as missing, sex out; note the St. Jude blank route and the 8 scored blanks | the input every board has; −0.0072 (SE 0.0041) on the rows with an age; the blank route measured harmless on the score | a known blank route in the training rows (AMKL 88%, CPC 96% blank); gain under 2 SE |
  | A″ | Restore age with blanks imputed by us | no blank route | an imputation of ours on 394 rows; departs from the published values |
  | B | Keep the drop (implemented); rewrite the reason for D: a training-side route, age's gain within 2 SE | no route of any kind in the inputs | drops a legitimate input on a reason that no longer reproduces |

* **Recommendation:** A′, weakly. The recorded reason does not hold on D, and the measured effects on the score
  (values help, blanks neutral to helpful on 8 rows) give B no Must to stand on; USE-6 is the Must left. The
  curator's 12-02 concern ("a huge leak") was right under the patient split; on D it measures as none. B remains a
  reasonable call on the gain being under 2 SE. **Decision:** A′, A″ or B (either way the reason is rewritten for D).
* **Numbers:** recorded 3% of linear log loss from missingness, AMKL 0.267 → 0.669 (patient split); second round
  age −0.0069 (SE 0.0040), flag beyond age +0.0012 on 292 rows, −0.144 on 8 rows (D).
* **Reflection:** a split changed since: the decision was right where it was measured; it was not re-measured when
  the split it rested on was replaced the same day.

**C. Keep `lymphoma` and `supratentorial embryonal tumor NOS` as classes, when `sarcoma_methylation_classification` dropped its "not otherwise specified" diagnoses? (USE-5 Must, TP-7; precedent departure)**

* **Problem:** no issue decided the catch-alls; issue 3 covered AMKL only. Sarcoma (12-03, inside its re-target,
  issue 1 e) dropped 14 NOS diagnoses as "names no type".
* **Facts (advocate's check of the clinical table):**
  - all 22 `lymphoma` rows are ICD-O 9590/3 "Malignant lymphoma, NOS" (THR09 14, THR22 5, THR31 2, TH03 1): no source
    column names a type, so re-targeting is impossible. 1 scored row.
  - all 19 `supratentorial embryonal tumor NOS` rows are ICD-O 9473/3, a coded WHO entity. 2 scored rows.
  - The fact that sets `lymphoma` apart from sarcoma's NOS: it is the only lymphoma class among the 27, so it
    overlaps no other class; sarcoma's "Sarcoma NOS" was the residual of its own task's classes and overlapped all of
    them. Against: a board does not treat lymphoma as one disease (USE-5), and the blind reviewer saw it confused
    with ALL and AML (research rows scored).
* **Sides:** both keep the embryonal NOS class with its fact. `lymphoma`: advocate keep (a), critic leans drop (b).

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Keep both (implemented); write each class's ICD-O code and the fact that sets it apart from sarcoma | no data change; the label is the source's finest; overlaps no class | `lymphoma` mixes types a board treats apart |
  | b | Keep the embryonal NOS class; drop `lymphoma` (22 rows, 1 scored; 26 classes) | one reading of "names no type" with sarcoma | loses a lineage no other class covers; the board's first call (lymphoma or not) leaves the task |
  | c | Drop both (41 rows, 3 scored; 25 classes) | strictest consistency | drops a WHO entity |

* **Recommendation:** a, with the facts written down. "Names no type" in sarcoma meant the task's own residual;
  `lymphoma` here is a distinct lineage with no sibling class. A weighing the curator may take otherwise (b).
  **Decision:** a, b or c?

**Task gamer's exploits, mapped**

| Exploit | Rule | In the definition's notes? | Ruling |
|---|---|---|---|
| Upweight training rows that are test rows in other folds (the pool separates at AUC 0.998); mean gain 0.011, per fold −0.044 to +0.076, within the ±0.01 noise | SPLIT-1, SPLIT-23; the accepted `splits_rows_never_tested` (issue 1 D) | known: the partner pool is its own domain by design (a new hospital); no size stated | not an issue; inherent to D, no measured gain beyond noise |
| Weight training rows by a train-vs-test classifier (needs the test batch) | test-batch use, EV protocol | no protocol line | not an issue (−0.030 to +0.026, noise) |
| 379 low-TPM training rows (ALL, medulloblastoma) | LEAK-39 | **new**: the library route of issue A; not in the `Potential leak` notes | folded into issue A; the gamer measures no gain from dropping them (0.387 vs 0.381) |
| Copies, row order, formats, donor id, test-prior re-estimation, batch centring, self-training | LEAK-1/13, SPLIT-24 | known (copies and formats checked in round 1) | nothing found |

**Agreed facts**

* D costs the linear model nothing on the same 300 partner rows (0.454 / 0.456 against 0.485 / 0.490); research
  rows score far easier (0.126) and are never tested; no partner row has a near copy in training (max 0.917-0.936).
* The LightGBM reasons of decisions 1 and 10 came from one untuned configuration and do not hold.
* The library route exists (460 rows; 1 of 300 scored); dropping or renormalising buys nothing on the score.
* Partner repeats: 84 scored rows from 34 patients, no measured shift (later 0.564, first 0.642).
* `lymphoma` = ICD-O 9590/3 for all 22 rows; embryonal NOS = 9473/3, a WHO entity.
* Sex is carried by the expression; only age is at stake in decision 2.

**Consistency with precedent**

* Decision 2 vs cns issue 11 e: set apart by a fact (cns: blanks carry the gain, values none; here the reverse).
* Issue A vs tcga_pancancer issue 1 B / 7 c (routes dropped): set apart by the scored-side fact decision 8 accepted;
  `sarcoma` kept a smaller lean (0.020 difference) than this route's 0.051.
* Issue C vs sarcoma's NOS drop: departure, fact given; the curator's call.
* Decision 9 follows SEL-7 and the pheochromocytoma case; the siblings' kept recurrences are their departure (cross
  item B, raised in the cns and sarcoma debates).
* `L-PLACE.sets` leaf text does not cover a reference of whole research studies (precedent checker C): cross item,
  rule-text amendment, nothing changes here.

**Text fixes (no decision)**

* Genes 54,571 → 54,564; all-zero genes 3,657 → 3,664 (`known`, Features bullet, issue 4 title); copied genes count
  re-checked after the 228-sample drop.
* Record Outcome and the 11-09 Assessment: 3,256 datasets / 3,010 patients → 3,028 / 2,935; "212 with 2 to 8
  datasets" → 65.
* Issue 1 Resolved line and CHANGELOG: 2,956 research datasets → 2,728. Issue 7 Resolved line: `L-PLACE.units` →
  `L-PLACE.sets`.
* Post-drop counts: 211 → 210 dropped datasets; 95 → 94 research datasets (decision 6); 552 → 537; AMKL 88 → 84
  donors; TCGA 336 → 331; St. Jude `_R` 43 → 45.
* TPM grid: "0.2%" of TCGA/TARGET values → about 40%. "Each dataset's TPM sums to 1e6" → "before the copied genes
  are dropped" (minimum after: 865,897).
* Comitani: "on other data" → "on an earlier version of this compendium (v9), with St. Jude and GTEx".
* Splits comment: the "families separate" sentence and the age/sex-frame scores (change 1 above).
* Cross item (split tree, not this dataset): `L-PLACE.sets` wording.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Verdict:** ship. No decision falls on the data, and nothing I found changes a row, class or split. Two reasons the
record gives do fall, and the text needs fixing:

- **The LightGBM reason.** "The hospital split separates the model families more" depends on how LightGBM is
  configured. A regularised LightGBM is within 0.04 of the linear model, and the gap is smaller under the hospital
  split than under a patient split.
- **"No library route exists"** (issue 8 background). About 460 research rows look like ribo-depleted libraries
  filed in the PolyA compendium.

Decision 2 (age and sex dropped) is weakened: under the shipped split the "leak" cannot reach the score.

**Part 1: overlooked problems, confirmed**

**1. The record's LightGBM numbers depend on its configuration, and one of issue 1's reasons rests on them (P6, EV-1; text only)**

**What the record says.** Three places rest on LightGBM numbers:

- Issue 1's answer, the splits comment and the recommendation for D: the hospital split "separates the model
  families more" (linear minus LightGBM: 0.44 under D, 0.18 under the patient split; LightGBM 0.884 against 0.619).
- Issue 10: LightGBM "log loss up to 34.5 per row", "+0.54 (C′) to 21 (B)".
- The split auditor's finding 1: 12 hepatoblastoma and synovial sarcoma rows carry 29% of LightGBM's loss.

**The test.** I ran three LightGBM configurations on 1,000 training-side genes. The linear model is logistic
regression (C = 0.05) on 500 genes. The patient split is 3 folds grouped by donor. All scores are on the same 300
partner rows.

| LightGBM configuration | Hospital split | Patient split | LightGBM minus linear, hospital | LightGBM minus linear, patient | Share of the loss on the 12 rows with 9 training rows or fewer |
|---|---|---|---|---|---|
| library defaults | 0.842 | 0.867 | +0.387 | +0.377 | 12.5% |
| the split auditor's (300 trees, 15 leaves, 5 rows per leaf) | 0.957 | 0.813 | +0.502 | +0.323 | 28.7% |
| regularised (800 trees, learning rate 0.03, 7 leaves, 3 rows per leaf, 20% of genes per tree, bagging, λ = 5) | **0.496** | 0.569 | **+0.040** | +0.079 | 14.2% |

The linear model scores 0.4555 on the hospital split and 0.4901 on the patient split.

- The largest single-row log losses reach 29 under the defaults and 17.7 under the auditor's settings. Probabilities
  near zero on a true class are the divergence the cesnet note describes for many classes.
- Under the regularised configuration, the hospital split does not separate the families more. The gap is smaller
  there than under the patient split.
- The 29% on the 12 thin rows also comes from configuration: 14% when regularised, 8% for the linear model.

**Effect on the task.** None on the data. The split's own reason still stands: the hospital split costs the linear
model nothing (0.456 against 0.490 here; the claim auditor got 0.454 against 0.485). Only the "separates families"
reason falls.

**Options.**

| | Option | Pro | Con |
|---|---|---|---|
| A | Remove the "families separate more" sentence from issue 1's resolution text, the splits comment and the CHANGELOG. Rewrite issue 10's LightGBM sentence as "an untuned LightGBM gives near-zero probabilities to thin classes; a regularised one does not". Note that LightGBM defaults diverge on these classes. | the text says only what holds | none |
| B | Leave as written | – | a reason the data does not support |

**Recommendation:** A. It also answers the split auditor's option B (a floor counted on training donors per split):
the thin classes are not a problem once LightGBM is regularised. The auditor's own note option A stands.

**Reflection:** evidence missing. Every LightGBM number in the review came from one untuned configuration with one
seed (the issue 1 answer says so). The reason was then read as a property of the split.

**2. About 460 research rows look like ribo-depleted libraries inside the PolyA compendium (P4, LEAK-39 / `Class-dependent Recording`; falsifies issue 8's background)**

**What the record says.** Issue 8's background: "all 3,256 datasets are poly(A) RNA-seq through one pipeline … so no
library-protocol route exists".

**The source.** The descriptor says ribo-depleted and poly(A) data "are in separate compendia". Some datasets "were
ultimately determined to have been generated via a ribosomal RNA depletion library preparation", and "Datasets
determined to be in the wrong compendium are removed."

**The test** (`da_route.txt`). The rows with more than 10% of their TPM on small non-poly(A) RNAs (the column
auditor's 457 rows; 460 in my count) carry two marks of a ribo-depletion library. Histone mRNAs, which are not
polyadenylated, run about 10 times higher. Mitochondrial rRNA (MT-RNR1/2), which Ribo-Zero removes, is nearly
absent.

| Rows | Small-RNA share | Histone share | Mitochondrial rRNA share |
|---|---|---|---|
| TARGET ALL, high rows (312) | 0.71 | 0.0099 | 0.0007 |
| TARGET ALL, low rows (148) | 0.007 | 0.0009 | 0.0115 |
| THR20 medulloblastoma, high rows (21) | 0.80 | 0.0023 | 0.0002 |
| THR20 medulloblastoma, low rows (18) | 0.03 | 0.0004 | 0.0101 |

- THR33 (40 rows) and THR37 (13 rows) are entirely high.
- THR24's high rows (small-RNA share 0.11 to 0.20) keep their histone and mitochondrial rRNA levels, so they are
  not this route.
- The column auditor read histone shares as uniform because it took medians by source group. Inside TARGET ALL the
  difference is tenfold.
- Partner rows with this profile: 1 of 300.

**Effect on the score.** None measurable.

| Change, same 2,000 non-small genes | Change in log loss (SE) |
|---|---|
| renormalise after dropping the small-RNA genes | +0.0016 (0.0025) |
| leave the high rows out of training | +0.0085 (0.0059) |

The column auditor measured a 0.02 gain, and it is an artefact of the probe:

| Linear model | Gain from dropping the small-RNA genes (SE) |
|---|---|
| 500 most variable genes | 0.020 (0.007) |
| 2,000 most variable genes | 0.004 to 0.008 (0.003 to 0.005) |
| fixed gene set | none |

With only 500 slots, the "most variable" selection spends them on the small RNAs.

**Options.**

| | Option | Pro | Con |
|---|---|---|---|
| A | Keep the rows; name the route in `curation_comments` and in the marker's evidence: probable ribo-depleted libraries, about 460 research rows, mostly TARGET ALL 312, THR33 40, THR20 21, THR37 13; never scored; no measured effect. Correct issue 8's background. | true text; the column auditor's option A | the source's own rule ("removed") is not applied |
| B | Drop them, following the descriptor's rule | follows the source | loses about 460 training rows, 39% of TARGET ALL and most of medulloblastoma's research rows; no gain measured (+0.0085 when not trained) |
| C | Drop the small-RNA genes and renormalise (the column auditor's B and C) | – | no gain on a fixed gene set; departs from the published values |

**Recommendation:** A.

**Reflection:** a question nobody asked. The background asserted the library route from the compendium's name, not
from the data. The column auditor found the small-RNA excess but did not test which library it marks.

**3. Rows whose TPM sums to 0.87e6 come from the copied-gene drop, not the data (the blind reviewer's point 6; text)**

`da_donor.txt` traces the low sums:

| Step | Smallest row sum of TPM |
|---|---|
| raw | 999,982 |
| after `on_tpm_grid` | 999,982 |
| after dropping the 353 copied genes | 865,897 |

The lowest rows are TARGET ALL and THR20/THR33 medulloblastomas, the small-RNA rows of problem 2. The copied genes
are mostly identical small-RNA paralogues (for example RNU1-2 and RNU1-27P).

- Harmless: each copy is dropped as a duplicate column, and the gene it copies stays.
- The Features bullet says "each dataset's TPM sums to 1e6". That holds before the copied genes are dropped.
- **Recommendation:** add "before the copied genes are dropped".

**Looked at and found sound**

- **Is `donor` an input?** `_feature_types` lists `donor` as categorical, but the participant kit's `task.json`
  makes it the group column, and `task.md` says "the group column is not a feature". Sound.
- **Partner later samples (SEL-7 against the scored rows).** For the 34 repeat patients, the first sample scores
  LR 0.642 and the later samples 0.564. Single-sample patients score 0.401. The repeat patients are harder cases,
  but their later samples show no shift. So the 28% repeat rows (practitioner, split auditor) need a note, not a
  drop, and decision 9 is not inconsistent in effect.
- **Low within-donor correlations (blind reviewer: 0.38).** The lowest pairs are partner patients' S01/S02 samples:
  TH34_1380 (embryonal rhabdomyosarcoma) 0.38, TH40 neuroblastoma 0.56, TH40 Wilms 0.59. These are different sites
  or metastases of one Treehouse donor id, not joins by our linking. 11 of 158 pairs fall below 0.7. Sound.
- **Hidden same patients between partner and research studies** (for example a CBTN or St. Jude child also sent by a
  partner). The largest correlation of any test row to any training row is 0.917 to 0.924, against 0.958 within
  donors. Sound.
- **Partner sources.** All TH* studies have source and accession `unavailable`. No research study is named as the
  same institution in the clinical table. I cannot identify the hospitals; the descriptor does not name them.
- **The blind reviewer's AMKL and NOS concerns** are decisions 3 and the precedent checker's item A (below).
- **Width** (the blind reviewer's 12,001 genes with SD below 0.1). This is decision 4 (CLEAN-22). Nothing new.

**Part 2: the decisions on trial**

| # | Decision (who, when) | Case against | My test | Recorded number | Mine | Verdict | Rule |
|---|---|---|---|---|---|---|---|
| 1 | Partner hospitals held out, D (Andrej, 12-03) | a study or patient split; "families separate more" | linear and 3 LightGBM configurations, hospital vs patient split | linear 0.442 vs 0.443; LightGBM gap 0.44 vs 0.18 | linear 0.456 vs 0.490; regularised LightGBM gap 0.04 vs 0.08 | **stands**; the family-separation reason **falls** (problem 1) | SPLIT-1, SPLIT-23, EV-1 |
| 2 | Age and sex dropped, B (12-03) | under D the scored partners have age (292 of 300) and sex (283), so missingness cannot reach the score; age is a legitimate input | add age (whole years) on D | missingness 3% of log loss (patient split) | LR +age: −0.0069 (SE 0.0040); +flag: −0.0100 (0.0053); LightGBM +age −0.065 to −0.075 (SE 0.057) | **weakened** | USE-6 vs LEAK-15 |
| 3 | AMKL kept beside AML, A (12-02) | WHO subtype (blind reviewer, critic) | counts on scored rows | 4/452, 7/93 confused | partners hold 1 AMKL of 300; the blind reviewer saw 3 and 2 confusions | **stands** | USE-5, TP-7 |
| 4 | Every gene kept, A (12-03) | width, near-saturation | none new | log loss spreads families | regularised LightGBM vs LR still 0.04 apart; prior 3.03 | **stands** | CLEAN-22, TP-3 |
| 5 | Experimental results, a (12-03) | catalogue | – | – | – | **stands** | SPLIT-34 |
| 6 | `Selection Bias`, b (12-04) | – | counts | 116/416 partner, 95/3,061 research | 116 / 94 research (claim auditor; stale) | **stands** (count to update) | selection pattern |
| 7 | `UnseenGroup`, c; leaf `L-PLACE.sets` (12-03 / 12-09) | the leaf text names a smaller reference | – | – | research studies held out score 0.13 to 0.21, easier than partners (split auditor) | **stands**; leaf text to amend (precedent C) | SPLIT-36 |
| 8 | `Class-dependent Recording`, all 27 classes, b (12-03) | a route the record denies | library markers | "no library-protocol route exists" | about 460 probable ribo-depleted rows; no score effect | **stands**; background **falls** (problem 2) | LEAK-39 |
| 9 | 228 later samples dropped, d (12-04) | the scored partners keep their later samples | partner first vs later samples | research marrows 0.118 vs 0.036 | partner later 0.564 vs first 0.642 | **stands** | SEL-7 |
| 10 | Floor of 10 donors, A (12-09) | lower floors add the rare partner tumours; the LightGBM figures | regularised LightGBM | LightGBM "+0.54 to 21" | the LightGBM sentence is a configuration artefact | **stands** on the linear measurement; LightGBM sentence **falls** | TP-8, TP-7 |
| – | NOS classes kept (no issue) | sarcoma dropped its NOS classes | counts | – | `lymphoma` 1 partner row, `supratentorial embryonal tumor NOS` 2 | **stands as a weighing call**; precedent checker A: write the fact | TP-7 |
| – | Per-row scoring with repeats (no issue) | weight per patient | split auditor | – | 0.455 per row vs 0.438 per patient; no shift in later samples | **stands**, note | SPLIT-33 |
| – | Metric fallback (no issue) | Comitani trained on Treehouse v9 | claim auditor | "on other data" | wrong phrase; fallback holds | **stands**, text fix | MET-1 |

**Decision 2 (weakened): age and sex dropped**

**The case against.**

- The decision rests on a measurement under the patient split: missing flags inflated the St. Jude classes.
- It was taken on 12-03, the same day D replaced that split. Under D only partner rows are scored, and they have age
  for 292 of 300 rows and sex for 283 (`clin.txt`).
- A model that learns "missing age means AMKL" can no longer gain on the score. With the flag, the linear model's
  log loss on D falls by a further 0.003 only (0.4485 → 0.4455).
- Age is known at the prediction point (USE-6, Must), and a board always has it.
- Sex is carried by the expression anyway (column auditor), so only age matters.

**The evidence.** Age as a value, with missing values imputed at random so that missingness carries no signal:

| Model | Change in log loss (SE) |
|---|---|
| linear | −0.0069 (0.0040), 1.5% |
| LightGBM | −0.065 (0.057), noisy |
| linear, hepatoblastoma rows | 0.872 → 0.811 |
| linear, Wilms rows | 1.248 → 1.199 |

**Options.**

| | Option | Pro | Con |
|---|---|---|---|
| B | Keep the drop; rewrite its reason for D (the missingness is a training-side route) | no route in training | loses a real input (1.5%, within 2 SE) |
| A′ | Restore age in whole years, missing kept as missing; leave sex out | a legitimate input; the missingness cannot reach the scored rows | the training rows still carry the St. Jude route; a reviewer sees a known route kept |
| A″ | Restore age with the 394 missing values imputed (an imputation of ours) | – | departs from the published values |

**Recommendation:** B, with the reason rewritten. The gain is within 2 SE, and the current text argues from the patient
split, which no longer ships. A′ is a reasonable call if the curator weighs USE-6 higher.

**Reflection:** a weighing the evidence now tips. The decision was right under the split it was measured on. When
the split changed the same day, nobody re-ran it.

**Decision 1: the family-separation reason (falls)**

See Part 1, problem 1.

- **Options:** keep D and delete the reason (recommended), or keep the text (not supported).
- **Reflection:** evidence missing; one untuned configuration.

**Decision 8: the background claim (falls)**

See Part 1, problem 2.

- **Options:** a note naming the route (recommended), drop the rows, or drop the genes.
- **Reflection:** a question nobody asked; the claim was read from the compendium's name.

**Decision 10: the LightGBM sentence (falls; the decision stands)**

- The floor rests on the linear model's loss shares (22% to 62%), which I did not shake.
- The LightGBM clause should go or be qualified (problem 1).
- **Reflection:** the same cause as decision 1's reason.

**Text fixes (with the claim auditor's)**

- 54,571 → 54,564 genes; 3,657 → 3,664 all-zero genes.
- Dropped below the floor: 211 → 210; research datasets 95 → 94.
- Classes 90% or more from one study: 552 → 537 datasets.
- AMKL 88 → 84 donors; TCGA 336 → 331.
- "3,010 donors; 212 with 2 to 8 datasets" → 2,935 donors, 65 with more than one.
- St. Jude `_R` 43 → 45 flagged.
- TPM grid "0.2%" → about 40%.
- Comitani: "on an earlier version of this compendium (v9) with St. Jude and GTEx".
- Splits-comment scores → genes only, today's frame: linear pooled 0.454, per set 0.71 / 0.33 / 0.33 / 0.28 / 0.61.
- LightGBM sentences per problem 1.
- Library route per problem 2.
- TPM sum "before the copied genes are dropped".
- Partner repeats and the Vaske 2019 relapsed/refractory note in `fit_reason` (practitioner; split auditor A).

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Position:** ship as defined. Every decision keeps its outcome. I concede three reasons that do not hold: the
LightGBM "families separate more" reason (decision 1) with the LightGBM clause of decision 10, the "no
library-protocol route" background of decision 8, and decision 2's reason, which was measured under the patient
split. The fix for each is text, the mildest step on the remedy ladder (principles, "How to decide" 5). No row,
class or split changes.

**1. The partner-hospital split (decisions 1 and 7) stands. It also answers the blind reviewer's "class confounded with source cohort"**

- **Claim.** D tests the use case's own case: a new tumour from a hospital the model has not seen. It costs the
  linear model nothing against a patient split on the same 300 tumours. The research cohorts, which carry the
  class-by-cohort confounding, never reach the score.
- **Evidence.**
  - Today's frame, genes only, on the same 300 partner rows:
    - claim auditor: hospital split 0.454 against patient split 0.485;
    - devil's advocate: 0.456 against 0.490;
    - recorded on the old frame: 0.442 against 0.443.
  - Research rows score 0.126 under a patient split, partner rows 0.485 (claim auditor). Holding out research studies
    instead scores easier still: TARGET 0.214, TCGA 0.129, THR24 0.165 (split auditor). They are not the use case's
    sender, and scoring them would make the task look easier than the use.
  - No partner row has a near copy in training: the largest test-to-train correlation is 0.917 to 0.924, against
    0.958 within a donor.
  - The split auditor walks the tree to `L-PLACE.sets`, the shipped leaf.
- **Rules.** SPLIT-1 (Must): the split mirrors the application. SPLIT-23 (Must): the use case decides what is known
  about a new group. EV-1 (Must): the patient-vs-hospital comparison is a measurement, not an argument.
- **Concession.** "The model families separate more under D" rests on one untuned LightGBM. With a regularised
  LightGBM the gap is 0.040 under D and 0.079 under the patient split (devil's advocate). Remove the sentence from
  the issue 1 resolution, the splits comment and the CHANGELOG. D never needed it: it was the third reason, after
  the use case and "costs the linear model nothing".
- **Why it outranks the objection.** The blind reviewer worked on a 5-fold donor split. It could not see that only
  partner rows are scored. Under that split, the confounding it fears (AMKL, carcinomas and CBTN brain classes each
  from one cohort) is inside the score. Under D it is not. The precedent checker's leaf-text item C is a rule-text
  fix (split auditor option A). The dataset does not change.

**2. `Class-dependent Recording`, all 27 classes kept (decision 8): keep it, and add a note for the ribo-depleted rows**

- **Claim.** The class-tied recording routes are real but confined to training rows, so a model gains nothing on
  the score from them. The about 460 probable ribo-depleted rows are one more such route. They need a note, not a
  drop.
- **Evidence.**
  - No scored row comes from TARGET, St. Jude, TCGA or a `THR*` study. Of the 300 partner rows, 1 carries the
    small-RNA profile (column auditor; devil's advocate).
  - Effect on the score:
    - renormalising after dropping the small-RNA genes: +0.0016 (SE 0.0025);
    - leaving the high rows out of training: +0.0085 (SE 0.0059), so dropping them is, if anything, worse.
  - The column auditor's 0.02 gain is an artefact of choosing 500 "most variable" genes. It falls to 0.004 to 0.008
    at 2,000 genes and to nothing on a fixed gene set.
  - The route test's leans are 0.0055 or less for TCGA, St. Jude and TARGET. `sarcoma` measured a lean of
    0.044 vs 0.024 and was kept.
- **Rules.**
  - LEAK-39 (Must): drop when models recognise the route. Here they gain nothing where it is scored.
  - LEAK-14 (Must): drop a class from a separate assay "once the paper confirms it". The descriptor confirms no
    row here. The ribo-depletion reading comes from our markers (histone up, MT-RNR down). It does not hold for
    THR24's high rows.
  - LEAK-15: the artefact is fixed or kept with a note, never undone by a subset.
- **Concession and remedy.** The background sentence ("no library-protocol route exists") is false. Take the devil's
  advocate's option A:
  - name the route in `curation_comments` and in the marker's evidence: about 460 rows (TARGET ALL 312, THR33 40,
    THR20 21, THR37 13), never scored, no measured effect;
  - correct issue 8's background.
- **Why it outranks dropping (option B).** Option B follows a source rule ("wrong compendium … removed") that the
  source itself did not apply to these rows. It would cost 39% of TARGET ALL and most of the research
  medulloblastoma rows, for no gain. The ladder takes the note.

**3. Later samples dropped and `Selection Bias` (decisions 9 and 6) stand on a Must**

- **Claim.** SEL-7 (Must) drops a group the source names as taken after the diagnosis. The measured shift shows
  why.
- **Evidence.**
  - TARGET's relapse and post-treatment marrows score 0.118 against 0.036 for matched diagnosis samples (95% CI
    0.017 to 0.065).
  - The partners' repeat samples cannot be dropped the same way, because no sample type exists for them. They show
    no shift: first sample 0.642, later samples 0.564 (devil's advocate). The practitioner and the split auditor
    agree a note is enough.
  - The precedent checker finds decision 9 consistent with SEL-7's case (pheochromocytoma). The departure is the
    siblings' (cns 89, sarcoma 78 recurrences). That is a cross item, not a change here.
  - Decision 6: all three sibling tumour datasets carry `Selection Bias` for settled reference cases. The counts
    need updating (94 research, not 95).
- **Remedy.** Add to `fit_reason` and the splits comment that the partner tumours are largely relapsed, refractory
  or rare (Vaske 2019) and that 28% are second or later samples. Per-row scoring stays. It costs 0.455 against 0.438
  weighted by patient, with the model order unchanged. This is an inherent warning of the chosen split and is
  accepted with it.

**4. The floor of 10 donors (decision 10) stands on its linear measurement; the LightGBM clause goes**

- **Claim.** The floor's reason is the linear model's loss shares, and nobody shook them. Only the LightGBM sentence
  was configuration-bound.
- **Evidence.**
  - At the lower floors, the added classes carry 21.7% (C′), 46.0% (C) and 61.6% (B) of the linear log loss on 4.2%
    to 18.5% of the tested rows. They also raise the common rows' loss by +0.017 (SE 0.004) to +0.089 (SE 0.014).
  - Inside the kept classes, the thin hepatoblastoma and synovial sarcoma rows (9 training rows) carry 8.2% of the
    linear loss and 14% of a regularised LightGBM's. That is about the share mic kept, not the share alvin dropped.
    The 29% came from the split auditor's untuned configuration.
- **Rules.** TP-8 (Must): `Too Small` applies when the short classes carry a large share of the score. TP-7 (Must):
  a class drop is tested. Precedent: ljubljana_primary_tumor kept a floor of our own.
- **Remedy.** Rewrite issue 10's LightGBM sentence to: "an untuned LightGBM gives near-zero probabilities to thin
  classes; a regularised one does not". Add the split auditor's note A (hepatoblastoma and synovial sarcoma train on
  9 rows when TH03 or TH40 is held out). The split auditor's option B (a per-split training floor) is not needed.

**5. Age and sex stay dropped (decision 2); the reason gets rewritten for the hospital split**

- **Claim.** The decision stands. Its reason should move from "inflates the score" to "a study route in the training
  rows that buys at most a within-noise gain".
- **Evidence.**
  - Sex is carried by the expression for all 3,028 rows (XIST, RPS4Y1 and others; column auditor). Dropping the
    recorded sex loses nothing, and the recorded sex disagrees with the expressed sex in 109 rows.
  - Age as a value on D:
    - linear: −0.0069 (SE 0.0040), under 2 SE;
    - LightGBM: −0.065 (SE 0.057), noise.
  - Restoring age keeps the St. Jude missingness in training: AMKL 88% and choroid plexus carcinoma 96% missing. A
    partner row without an age (8 of 300) would be pushed towards those classes, which is the recorded failure
    (AMKL log loss 0.267 → 0.669 when flags do not match use).
  - Precedent: cns moved to the same drop on 12-09 for the same reason (precedent checker: drift resolved in this
    direction).
- **Rules.** LEAK-15 (Must) is met by a fix: drop the side columns whose missingness follows the study. USE-6 (Must)
  makes age legitimate, but it does not require shipping an input whose only measurable contribution here is within
  noise and whose recording is a study route.
- **Concession.** The text argues from the patient split ("3% of the log loss"), which no longer ships. Rewrite it
  as the devil's advocate's option B. A′ (age in whole years, sex left out) is the reasonable other call if the
  curator weighs USE-6 higher. I do not think 1.5% within 2 SE tips it.

**6. The source's labels stay: AMKL beside AML, and the two catch-alls, with the fact written (decision 3, precedent item A)**

- **Claim.** Keeping the harmonised labels builds no target, so TP-7 does not bite (precedent checker). The
  blind reviewer's overlap concern barely touches the score.
- **Evidence.**
  - Partner (scored) rows: AMKL 1, `lymphoma` 1, `supratentorial embryonal tumor NOS` 2, out of 300 (devil's
    advocate). The overlap is a training-side matter.
  - AML/AMKL confusions are few: 4 of 452 and 7 of 93 recorded; the blind reviewer saw 3 and 2.
  - USE-5: AMKL has its own risk group and management (first-round practitioner).
  - My check (clinical table, pedaya cut, before the floor and the later-sample drop):
    - every `lymphoma` row carries ICD-O `9590/3 Malignant lymphoma, NOS` (THR09 14, THR22 5, THR31 2, TH03 1), so no
      source column names a type;
    - every `supratentorial embryonal tumor NOS` row carries ICD-O `9473/3 CNS embryonal tumor, NOS`, a coded WHO
      entity.
- **Remedy.** Take the precedent checker's option a: write the fact that sets this case apart from sarcoma's
  dropped NOS diagnoses. In a pan-paediatric task whose classes are lineages (leukaemia types, glioma), `lymphoma` is
  a lineage among lineages. CNS embryonal tumour NOS is ICD-O 9473/3. In a sarcoma-typing task, "sarcoma NOS" names
  nothing. That turns an unwritten departure into a recorded exception (principles, Should departures need the
  fact). Dropping the two classes would lose 41 datasets and 3 partner rows for no measured problem.
- **Why it outranks the objection.** USE-5 asks for the resolution the actor acts on. The source's harmonised
  labels are that resolution here. Merging AMKL departs from the source and from clinical practice. The objection
  names a hierarchy, not a measured harm.

**7. Every gene kept and the experimental-results type (decisions 4 and 5) stand; the rest is text**

- **Evidence.**
  - CLEAN-22 (Must): columns leave for what they are (a leak, an id, a copy), not for width. The 3,664 all-zero and
    353 copied genes already left.
  - The task is not near-trivial on the score: log loss 0.45 to 0.50 on D against a prior of 3.03 (TP-3).
  - All three siblings keep every probe or gene.
  - Banked specimens without dates are experimental results (SPLIT-34). No report disputes it.
- **Text fixes**, from the claim auditor and the devil's advocate. None changes a decision:
  - 54,571 → 54,564 genes; 3,657 → 3,664 all-zero genes;
  - 211/95 → 210/94; 552 → 537; AMKL 88 → 84 donors; TCGA 336 → 331;
  - 2,935 donors, 65 with more than one dataset;
  - `_R` 45;
  - TPM grid about 40%, not 0.2%;
  - Comitani "on an earlier version of this compendium (v9) with St. Jude and GTEx";
  - splits-comment scores from today's frame (0.454; per set 0.71 / 0.33 / 0.33 / 0.28 / 0.61);
  - "each dataset's TPM sums to 1e6 before the copied genes are dropped" (the 0.87e6 rows the blind reviewer saw);
  - issue 1's 2,956 → 2,728; issue 7's `L-PLACE.units` → `.sets`.

**Summary for the mediator**

| Decision | My position | What changes |
|---|---|---|
| 1 partner hospitals held out | stands | drop the "families separate" reason |
| 2 age and sex dropped | stands | reason rewritten for D (A′ is the reasonable alternative) |
| 3 AMKL kept | stands | none |
| 4 every gene | stands | counts |
| 5 experimental results | stands | none |
| 6 `Selection Bias` | stands | counts |
| 7 `UnseenGroup`, `L-PLACE.sets` | stands | leaf text (cross item) |
| 8 marker, 27 classes | stands | background corrected; ribo-depleted route noted |
| 9 later samples dropped | stands | partner-repeat note |
| 10 floor of 10 | stands | LightGBM clause rewritten; thin-class note |
| NOS classes (no issue) | keep | write the exception's fact |

**Rebuttal**

The critic and I agree on the verdict (ship, no row, class or split changes now) and on points 4, 5 and 7 entirely.
`task-gamer.md` had still not arrived. New fact used below: the devil's advocate's `clin.txt` per-hospital blanks.

**Critic 1 (age, decision 2): partly disputed.**
- The premise "under D the missingness cannot reach the score" is not quite right. 8 scored partner rows have no age
  (TH16 3, TH27 2, TH34 2, TH46 1) and 17 no sex (TH03 14), per `clin.txt`. Under A′ a model trained with St. Jude's
  blanks (AMKL 88%, choroid plexus 96% missing) reads those 8 rows through the route. That is the recorded failure
  (AMKL 0.267 → 0.669 when blanks do not follow use), small in rows but on the score. So LEAK-15 still applies to the
  scored side, not only to training.
- The critic's reading of LEAK-15 ("retires an artefact only when it carries the score") is not the rule's text. It
  fixes or notes an artefact; dropping the side column is a fix.
- The gain from age is −0.0069 (SE 0.0040): under 2 SE. USE-6 makes age legitimate; it does not make dropping a
  within-noise input a violation when the input carries a route.
- Conceded: this is a weighing call the second curator could take otherwise. I accept "reopen" with B as the
  implemented row, A′ as the alternative, and the reason rewritten for D either way. Conceded: I cited cns without
  checking that its scored rows carry the blanks; the mediator should check before citing it.

**Critic 2 (library route, decision 8): conceded, with the lighter of its two remedies.** State in the marker's
evidence that the scored side carries the route on 1 of 300 rows, with the rows by study and class. A route test on
the training side cannot move a score that 1 row carries (LEAK-39 asks whether models gain from the route where it
is scored). Keep the rows. Dropping them stays the curator's alternative, at 39% of TARGET ALL and no measured gain.

**Critic 3 (catch-all classes): conceded that it needs an issue. My check settles the lymphoma question.** All 22
`lymphoma` rows carry ICD-O `9590/3 Malignant lymphoma, NOS` (THR09 14, THR22 5, THR31 2, TH03 1), so `icd_disease`
names no type and re-targeting is impossible. The 19 NOS embryonal rows carry `9473/3 CNS embryonal tumor, NOS`.
Recommend (a) for both, with these facts written as the exception to the sarcoma drop (TP-7 builds no target here;
USE-5 resolution: lineage-level classes). Disputed: the blind reviewer's recall 0.53 was measured with research rows
scored; on D the two classes are 3 of the 300 scored rows.

**Critic 4 (LightGBM reasons): agreed.** Delete the "families separate" reason; qualify issue 10's clause; split
auditor note A, not option B.

**Critic 5 (scored repeats): agreed.** One `fit_reason` and splits-comment line (Vaske 2019; 84 rows of 34 patients;
per-row scoring kept), proposed with the split as an inherent warning, not a new item.

**Critic 6 (cohort confound in the text): conceded as a note.** Add AML/AMKL as a cohort pair and the library route
to the marker's evidence, with the 1 scored AMKL row. One correction: TARGET's AML at 0.35 when held out came from
100 principal components; with 500 genes it is 0.931 (record, issue 1 answer), so the note should give both or the
latter.

**Critic 7 (text): agreed**, same list as my point 7, plus the Outcome line (3,028 of 2,935) and the 11-09
Assessment.

**Now conceded in total:** the LightGBM reasons (decisions 1, 10); issue 8's background; decision 2's reason, and
that decision 2 is a reopen-grade weighing call; an issue for the two catch-all classes; the notes for the cohort
pair, the library route and the scored repeats. **Still disputed:** that the age route cannot reach the score
(8 scored rows lack age), and that A′ should be recommended.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Position: ship after changes.** The task is real and the hospital split stands. But two reasons the record gives have
fallen (the LightGBM reason for the split, and "no library-protocol route"). One Must input was dropped on a
measurement from a split that no longer ships. Two catch-all classes were never decided. The text is stale throughout.
None of these points is a reason to exclude the dataset.

**1. Age was dropped on a reason that no longer applies (USE-6 Must against LEAK-15 Must; decision 2)**

- **Problem.** Issue 2 dropped age and sex because missing values "mark the two classes St. Jude holds almost alone".
  That was measured under the patient split. Missingness made up 3% of the linear log loss and 28% of AMKL's. On
  12-03, the same day, split D replaced the patient split and nobody re-ran the test.
- **Effect.** Under D only partner rows are scored. 292 of the 300 have an age and 283 have a sex (devil's advocate,
  `clin.txt`). A model that learns "missing age means AMKL" cannot gain on the score from it: adding the missing flag
  lowers the linear log loss by only 0.003 (0.4485 to 0.4455). Meanwhile a real input is lost. Age as a value lowers
  the linear log loss by 0.0069 (SE 0.0040, 1.5%), and by 0.872 to 0.811 on the hepatoblastoma rows. A board always has
  the age (practitioner, gap 5).
- **Rule.** USE-6 (Must) says anything known at the prediction point is a legitimate input. LEAK-15 (Must) retires an
  artefact only when it carries the score, and under D this one cannot reach the score.
- **Remedy (mildest).** Reopen issue 2 with A′: restore age in whole years, keep missing values as missing, leave sex out.
  The column auditor shows sex is carried by the Y and XIST genes for all 3,028 rows, and the recorded sex disagrees with
  the expressed sex on 109 rows. If the curator keeps B, rewrite the reason for D: "a training-side route, gain within
  2 SE". The cns precedent (12-09, age and sex dropped) is only a precedent if its scored rows also carry the blanks. The
  mediator should check that before citing it.

**2. "No library-protocol route exists" is false: about 460 ribo-depleted rows, tied to two classes (LEAK-39 Must; decision 8 background)**

- **Evidence.** The descriptor says datasets later found to be ribo-depleted "are removed" from the PolyA compendium.
  Some were not:
  - 460 research rows put more than 10% of their TPM on small non-poly(A) RNAs.
  - They show the two marks of a ribo-depletion library: histone share about 10 times higher (0.0099 against 0.0009
    inside TARGET ALL) and mitochondrial rRNA almost absent (0.0007 against 0.0115).
  - By study: TARGET ALL 312, THR33 40 (all of it), THR20 21, THR37 13 (devil's advocate, `da_route.txt`).
  - By class: 324 of 804 ALL and 66 of 118 medulloblastoma (column auditor). THR20 and THR33 hold medulloblastoma only.
- **Effect.** This is a recording route that follows the classes, which is exactly what LEAK-39 governs. The route test
  LEAK-39 asks for was never run on it: are this route's rows of other classes (ependymoma 18, glioma 15) pulled towards
  ALL or medulloblastoma? On the score the effect is nil. Only 1 of the 300 partner rows has the profile. On a fixed
  gene set, renormalising after dropping the small RNAs changes log loss by +0.0016 (SE 0.0025). Leaving the rows out
  of training changes it by +0.0085 (SE 0.0059). The column auditor's 0.02 gain is an artefact of selecting the 500
  most variable genes.
- **Remedy.** Correct issue 8's background. Name the route in `curation_comments` and in the `Class-dependent
  Recording` evidence: rows by study and by class, the 1 scored row, the numbers above. Run the LEAK-39 route test for
  the record, or state that the scored side carries the route on 1 row. Keep the rows (devil's advocate option A).
  Dropping them (option B, the source's own rule) is a reasonable alternative for the curator. It would cost 39% of
  TARGET ALL with no measured gain.

**3. Two catch-all classes were never decided, and the class list was decided only for AMKL (USE-5 Must, TP-7; precedent sarcoma)**

- **Problem.**
  - Issue 3 covered AMKL against AML only. Its resolution was an `ok` mark with no curator words, and it says the
    definition "names … the catch-all classes in its notes".
  - No issue ever asked whether `lymphoma` (22 rows, 14 of them THR09) and `supratentorial embryonal tumor NOS` (19)
    should ship. `glioma` mixes grades.
  - The sarcoma dataset, under the same curator on 12-03, dropped its "not otherwise specified" diagnoses because they
    "name no type" (precedent checker, issue A). This one keeps them with no written reason.
  - The blind reviewer, without our notes, ranks this as its first concern. `lymphoma` is confused with AML and ALL, and
    `supratentorial embryonal tumor NOS` has recall 0.53, with 6 of its rows predicted as glioma.
- **SEL-4 is not engaged.** These are harmonised diagnoses, not clustering labels, so the rule that applies is USE-5's
  resolution question.
- **AMKL stands on the record's facts.** It is a distinct entity with its own management (practitioner). Only 1 of the
  300 scored rows is AMKL. Confusion is 3 and 2 rows in the blind review, and 4/452 and 7/93 in the record.
- **Effect on the score.** Small. Partners hold 1 `lymphoma` row and 2 `supratentorial embryonal tumor NOS` rows.
- **Remedy.** Open the precedent checker's issue A:
  - `supratentorial embryonal tumor NOS`: keep under (a) with its fact written down (a WHO 2016 entity at this task's
    level).
  - `lymphoma`: first check whether `icd_disease` names a type for its 22 rows (read only to decide, never shipped).
    If it does, re-target. If not, choose between (a) with the fact and (b) dropping it.

**4. The split's LightGBM reason and the split auditor's option B rest on one untuned configuration (EV-1 Must; decisions 1 and 10)**

- **Problem.** The record and the splits comment say D "separates the model families more" (0.44 against 0.18), based
  on LightGBM at 0.884. A regularised LightGBM scores 0.496 under D and 0.569 under the patient split. Its gap to the
  linear model is 0.040 under D and 0.079 under the patient split, so the claim is reversed. The issue 10 sentence
  ("log loss up to 34.5 per row", "+0.54 to 21") comes from the same configuration.
- **Effect.** Decision 1 still stands on its own reason. The split costs the linear model nothing (0.456 against 0.490;
  the claim auditor gets 0.454 against 0.485), and it tests the use case's sender. But one of its three stated reasons
  is false.
- **The split auditor's option B** (a floor counted on training donors per split, dropping hepatoblastoma and synovial
  sarcoma) rests on their 12 rows carrying 29% of the loss. That share falls to 14% with the regularised LightGBM and is
  8% for the linear model. So option B has no case, and the floor of 10 donors stands on the linear measurement (22%
  to 62%).
- **Remedy.** Delete "the families separate more" from issue 1's resolution text, the splits comment (line 301) and
  the CHANGELOG. Qualify the LightGBM clause in issue 10: "an untuned LightGBM gives near-zero probabilities to thin
  classes; a regularised one does not". Take the split auditor's note option A (state that hepatoblastoma and synovial
  sarcoma train on 9 rows when TH03 or TH40 is held out) and reject option B.

**5. The scored rows include the kind of samples SEL-7 removed elsewhere; the definition does not say so (SEL-7 Must with USE-8, SPLIT-33 scored unit)**

- **Evidence.**
  - 84 of the 300 scored partner rows come from 34 patients who each have 2 to 8 samples (66 rows have suffixes S02 to
    S08). Osteosarcoma accounts for 28 of them.
  - Vaske et al. 2019 describe the partner samples as relapsed, refractory or rare "difficult-to-treat" cases
    (practitioner).
  - The definition drops 228 research later samples under SEL-7 but keeps these because "they carry no sample type".
  - Repeat-patient rows make up 28% of the tested rows and carry 37% of the linear log loss.
  - The per-patient score is 0.438 against 0.455 per row. With TH03 held out, one patient is 11% of the test set.
- **Rule.** SEL-7: when the source leaves the label's timing unstated, the dataset ships with the gap stated in the
  approximate fit. Keeping the rows is therefore correct, but the definition must state the gap.
- **Effect.** No measured shift: later samples score 0.564 and first samples 0.642 (devil's advocate). The problem is
  the unstated gap, not a leak.
- **Remedy.** Add to `fit_reason` and the splits comment: the partner tumours are largely relapsed or refractory (Vaske
  2019), and 28% of scored rows are second or later samples of a patient, kept because the source gives no sample type.
  Keep scoring per row (split auditor A). This follows from the chosen split, so propose it with the decision rather
  than as a separate item.

**6. The source-cohort confound was answered for the score, not in the text the blind reviewer would read (LEAK-39 Must; decision 8)**

- **What was answered.** The blind reviewer's second concern (class confounded with source cohort) was answered by
  issue 8 (b, route test). Research cohorts are never scored under D, and the partners' log loss is unchanged by
  holding out the study (0.442 against 0.443). I concede the substance.
- **What remains.**
  - St. Jude's lean is 0.0055 (SE 0.0014, p 0.0005) and THR11's gliomas lean 0.094 towards DNT.
  - The AML/AMKL pair is itself a cohort split. AMKL comes 99% from St. Jude, and when TARGET is held out only 35% of
    its AML is recognised (definition line 289).
  - The `Class-dependent Recording` evidence names neither the library route (point 2) nor AML/AMKL as a cohort pair.
- **Remedy.** A note only. Add both to the marker's evidence, with the fact that the partner side holds 1 AMKL row.
  Nothing changes for rows, classes or the split.

**7. Stale and wrong text (no decision; the text-fix list)**

- **Gene counts.** 54,571 should be 54,564 genes, and 3,657 should be 3,664 all-zero genes (`known`, the Features
  bullet, issue 4's title). The README already prints 54,564.
- **Row and donor counts.**
  - Record Outcome and the 11-09 Assessment: 3,256 datasets of 3,010 patients should be 3,028 of 2,935.
  - "212 with 2 to 8 datasets" should be 65.
  - Issue 1's Resolved line and CC: 2,956 research datasets should be 2,728.
- **Leaf.** Issue 7's Resolved line names `L-PLACE.units`; it should be `L-PLACE.sets`, the leaf the 12-09 CC line
  gives.
- **Post-drop counts.** 211 should be 210 (dropped datasets). 95 should be 94 (research datasets). 552 should be 537.
  AMKL 88 donors should be 84. TCGA 336 should be 331. St. Jude `_R` 43 should be 45 flagged.
- **TPM grid.** "0.2%" of TCGA/TARGET values on the grid: measured about 40%.
- **TPM sums.** "Each dataset's TPM sums to 1e6" holds only before the 353 copied genes are dropped. After the drop the
  minimum is 865,897. Add "before the copied genes are dropped".
- **Comitani.** "On other data" should read: on an earlier version of this compendium (v9), with St. Jude and GTEx.
- **Splits-comment scores.** These are from the age/sex frame. Today's genes-only frame gives linear 0.454 pooled, and
  0.71 / 0.33 / 0.33 / 0.28 / 0.61 per set.
- **Leaf text in `split_tree.md`.** Cross item C: it should also cover a reference of whole research studies the use
  case never sends. This is for the split tree, not this dataset.

**Rebuttal (to the advocate's brief)**

`task-gamer.md` was still absent, so the evidence below comes from the same reports as before plus the advocate's ICD-O
check.

**Contested**

**A. Age (advocate point 5; my point 1). Reopen, not "stands".**
- The advocate rests on a harm that no measurement on split D shows. It says that with age restored, a partner row
  without an age (8 of 300) would be pushed towards AMKL, citing AMKL 0.267 → 0.669. That figure was measured under the
  patient split, where St. Jude rows were scored.
- On the shipped split, the devil's advocate's measurements point the other way:
  - age with its missing flag lowers log loss by 0.0100 (SE 0.0053);
  - age alone lowers it by 0.0069 (SE 0.0040).
  - The flag therefore adds a gain on the 300 scored rows, not a loss. The St. Jude route sits in the training rows but
    does not hurt the scored ones.
- "Within 2 SE" is not the test USE-6 (Must) sets. Age is known at the prediction point, so it is a legitimate input.
  Dropping it needs a reason, and LEAK-15 gives none once the artefact cannot carry the score. The advocate concedes
  that the recorded reason was measured on the wrong split. That leaves the drop with no measured reason, only a
  weighing.
- The cns precedent is a consistency point only if cns's scored rows also carry the blanks. Neither side has shown that.
- This is a curator's weighing call, so I ask for reopen, not falls. Options: A′ (restore age in whole years, missing
  kept as missing, sex left out) or B (keep the drop, reason rewritten). Recommendation: A′.

**B. `lymphoma` (advocate point 6; my point 3). Contested; `supratentorial embryonal tumor NOS` conceded.**
- The advocate's own check settles the fact against keeping `lymphoma` by AI default. Every one of its rows is ICD-O
  9590/3 "Malignant lymphoma, NOS". No source column names a type, which is exactly the "names no type" ground on which
  sarcoma dropped its NOS diagnoses (12-03).
- "A lineage among lineages" is a new reason, written by the panel, not by a curator:
  - The same task's other catch-alls at lineage level (`leukemia` 2, `acute leukemia` 5) left only because of the floor.
  - Its other blood classes are types, not lineages (ALL, AML, AMKL).
  - USE-5 (Must) asks for the resolution the actor acts on, and a board does not treat "lymphoma" as one disease.
- Under our house rule, a keep resting on a ground the rule does not name goes to the curator as an issue. It is not
  written in as a settled exception.
- Remedy: open precedent issue A for `lymphoma` only, with these options:
  - (a) keep, with the 9590/3 fact and the lineage reason;
  - (b) drop its 22 rows (1 of them scored).
  I lean to (b) for consistency with sarcoma, but either is a reasonable call.
- I concede `supratentorial embryonal tumor NOS`. ICD-O 9473/3 is a coded WHO 2016 entity, so it names a type. Write
  that fact and keep the class.

**C. The library route (advocate point 2; my point 2). The outcome is conceded; one framing point is disputed.**
- I concede the remedy: keep the rows with a note. The +0.0085 (SE 0.0059) from not training on them shows that
  dropping them buys nothing.
- I dispute the LEAK-14 framing that the ribo-depletion reading is "ours" alone:
  - The descriptor itself says ribo-depleted datasets were misfiled in this compendium and are removed when found.
  - Our markers show two independent signs inside the same study, tenfold apart: histone up and MT-RNR down.
  - The advocate is right that THR24's high rows do not fit the pattern, and the note should say so.
- LEAK-39 asks for the route test whenever a route follows the classes. This one follows ALL and medulloblastoma, and
  the test was not run. The note should say either that the test was run, or that it was not and why: 1 scored row
  carries the route, and the effect on the score is nil. A note without that line repeats the gap the old background
  had.

**Conceded**

- **Decision 1 and the cohort confound.** The split stands, and the cohort confound stays out of the score. The
  blind reviewer's concern is answered by D. Only the "families separate" sentence goes.
- **Decision 10.** The floor stands on the linear measurement (22% to 62%). The LightGBM clause is rewritten as the
  advocate words it. The split auditor's note A is taken and its option B dropped.
- **Decisions 9 and 6.** They stand, with the partner-repeat and Vaske 2019 note in `fit_reason` and the splits comment.
  Per-row scoring stays, as an inherent warning of the chosen split.
- **Decision 3.** AMKL beside AML stands: 1 scored row, own management.
- **Decisions 4, 5 and 7.** They stand. The leaf wording is a split-tree cross item.
- **Text fixes.** The advocate's list matches mine.

**Net position:** ship after the text fixes and the route note, with two curator issues: decision 2 reopened (A′
against B) and `lymphoma` (keep with its fact, or drop).

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict**

No validity claim is refuted. The split, the group, the rows, the classes and the metric hold on the data. The failures are
**stale numbers**: the 228 later samples were dropped on 12-04, but several counts in `known`, `curation_comments`, the
`Selection Bias`/`Class-dependent Recording` text and the splits comment were never recomputed. Two attribution and wording errors
also need fixing (Comitani "on other data", the TPM-grid share).

**Table**

| # | Claim (source) | Test | Result | Evidence |
|---|---|---|---|---|
| 5, 19 | 54,571 genes; 3,657 all-zero genes and 353 copies removed (task_summary.known, Features bullet) | rebuild the frame and count | **refuted (stale)** | 3,664 all-zero, 353 duplicates, **54,564 genes**. The README header (`n_features: 54564`) and the check (3,028 x 54,566) agree with 54,564, so the definition contradicts its own README |
| 3 | 3,028 datasets, 2,935 patients, 37 studies, ages 0-32 | clinical table + definition functions | holds | 3,028 / 2,935 / 37; ages 0-32 |
| 4 | 27 classes; ALL 27%, AML 13%, glioma 10% | value counts | holds | 26.6 / 12.6 / 10.2% |
| 6, 23 | 300 scored; sets 79/74/54/57/36; 2,728 research rows; 11 partners; 24 THR studies | rebuild the splits | holds | exact; patients per set 66/59/37/53/35 |
| 30 | test sets hold 19/13/15/9/12 classes, 23 in all; four never tested | same | holds | untested: breast, cervical, DNT, melanoma |
| 24 | no test donor has a dataset outside its hospital; no copy across the split | max correlation of each test row to any training row (5,000 most variable genes) | holds | max 0.917-0.924 per set; no pair of different donors above 0.99 anywhere (max 0.9807) |
| 7, 16 | 84 diagnoses dropped with 211 datasets; 116 partner (28% of 416), 95 research (3%) | floor on the shipped cut | **inconsistent (stale)** | on today's cut: 84 diagnoses, **210** datasets, 116 partner, **94** research. 211/95 are the pre-12-04 counts. The README's own decision table prints 210, so it contradicts the text |
| 15, 43 | 228 later samples: TARGET 150, TCGA 5, St. Jude `_R` 43, `_A` 30; one more below the floor | `later_sample` on the cut | total holds, **breakdown off** | the function flags 230: TARGET 150, TCGA 5, `_R` **45**, `_A` 30. 1 `_R` belongs to the two-diagnosis donor and 1 flagged row falls below the floor. 44 `_R` rows sit in kept classes, so one of the other three counts is not as written. The total 228 is right |
| 13 | "3,010 donors remain; 212 have 2 to 8 datasets" | donor counts per step | **stale** | true only before the later-sample drop (3,256 rows). Shipped: 2,935 donors, **65** with more than one dataset (max 8). The donor grouping now affects far fewer rows than the text implies |
| 11 | 366 TCGA in the cut (336 after the floor), 1,337 TARGET, TARGET without donor id 529 | counts | holds as written (pre-drop); shipped TCGA **331** | |
| 17, 36 | AMKL 88 donors, 99% St. Jude | counts | **stale** | 84 donors, 86 datasets, share 0.99 |
| 22, 45 | 11 of 27 classes 90%+ from one study, **552** datasets; of the 16 with 30+ donors, 5 | counts | classes hold, datasets **stale** | 11 classes, **537** datasets, 4 single-study, 5 of 16 |
| 21 | age/sex missing: THR24 282 of 695 / 200; 505 rows; AMKL 89%, CPC 96% | counts on shipped rows | **stale, moot** (both columns are dropped) | shipped: THR24 269 of 626 / 181; about 480 rows; AMKL 0.88, CPC 0.96; THR37 also never gives sex (13), not mentioned |
| 19 | each dataset's TPM sums to 1e6 within 0.002% (LEAK-30) | sum of 2^x - 1 | holds | max relative deviation 1.8e-5 |
| 20 | RSEM grid: 0.2% of TCGA/TARGET positive TPMs on the 0.01 grid, the other studies on it | share of TPM > 0.005 with TPM*100 an integer (tolerance 1e-6) on the raw values | **not reproduced** | TCGA/TARGET **39.8%**, others 99.7%. The direction holds (TCGA/TARGET are off the grid far more often), the 0.2% does not. Moot for the shipped data because `on_tpm_grid` rounds every value. Fix the number or state how it was counted |
| 25, 46 | partner tumours harder: log loss 0.443 vs 0.116 under a patient split | genes only, LR C=0.05 on 500 most variable, 3 x 3 StratifiedGroupKFold by donor | holds (direction and size) | partner **0.485**, research **0.126** |
| 26, 22 | hospital split: linear 0.442 pooled, per set 0.69/0.33/0.33/0.30/0.52; "loses nothing" against a patient split | same model on the shipped five splits, genes only (the shipped inputs) | holds in substance; **numbers are from the pre-drop frame with age/sex** (the comment says so) | pooled **0.454** (acc 0.910); per set 0.712 / 0.330 / 0.325 / 0.284 / **0.605**; prior 3.22/2.90/3.41/2.67/2.85. The hospital split is not worse than the patient split on the same 300 rows (0.454 vs 0.485 at 3x3) |
| 32 | metric fallback `log_loss`: descriptor trains no classifier; Comitani reports accuracy, precision, recall, AUPRC, hierarchical similarity, tunes on micro-F1, selects on macro-F1 | read PMC12222803 and PMC10033451 | metric holds; **one phrase refuted** | the descriptor reports no classifier metric (confirmed). Comitani's metrics, micro-F1 tuning and macro-F1 selection are confirmed. But Comitani do **not** work "on other data": OTTER is trained on the **Treehouse compendium v9** (TCGA, TARGET and contributors) plus St. Jude and GTEx, the same source in an earlier version. log_loss is computable on every fold, because every class trains in every split |
| 10, 34 | descriptor quotes: "to infer molecular diagnosis", Table 5 "Provide diagnostic classification for individuals", "pedaya, age <= 30", "diseases are harmonized", "without access restrictions", replicates / "same tumor that might have different biology" | PMC12222803 | holds | all found verbatim. "Without access restrictions" is in the descriptor's abstract, not on the GEO page (the record's 11-08 assessment attributes it to GEO; the definition attributes it correctly). No data licence is stated |
| 9 | 13,359 datasets, 42 studies | clinical table | holds | 13,359 rows, 42 `study_id`; pedaya 3,477 / 9,621 / 261 |
| 14 | two donors with two diagnoses (5 datasets) | `paediatric_cut` | holds | SJLGG065 (THR24 glioma / THR11 DNT); THR30_0863 / THR49_4774 (2 datasets) |
| 12 | TARGET donor joins: 15 patients, 2 St. Jude | README decision table | holds as computed by the definition | |
| 49 | Assessment 11-09 "3,256 x 54,573" | | stale (record history, dated) | |

Not tested: claims 27/28 (leaf, basis: rule-level, not data), 35-42 (decisions, not facts), the study-lean numbers of claim 22
(0.009 vs 0.004 etc.; would need the 10x3 out-of-fold replication), and the 2,668-dataset study-out tables of the review answers
(those were computed on the pre-drop frame with age/sex, so they are not today's frame anyway).

**Refuted or unsupported, ranked (validity first)**

1. **Comitani "on other data"** (metric reason, `Metric.fallback`): wrong. OTTER was trained on an earlier Treehouse compendium,
   so it is the source's own classification lineage. The fallback still holds, because no single metric is named. Mildest remedy:
   "on an earlier version of this compendium (v9) with St. Jude and GTEx". Optionally say that macro-F1 was their selection score.
2. **Gene count 54,571 / 3,657 all-zero** (`known`, Features bullet): 54,564 / 3,664 on today's frame. Remedy: update both numbers.
3. **Stale post-drop counts** (211→210 dropped datasets, 95→94 research, 552→537 datasets of the 90% classes, AMKL 88→84 donors,
   TCGA 336→331, "3,010 donors; 212 with 2-8 datasets" → 2,935 donors, 65 multi-dataset, age/sex missingness counts). Remedy:
   recompute from the shipped frame, or label each as "before the later samples were dropped".
4. **TPM grid "0.2%"**: not reproduced (39.8% of TCGA/TARGET positive TPMs on the grid by my count, 99.7% for the others). It
   changes nothing shipped. Remedy: restate how it was counted, or give the measured share.
5. **Later-sample breakdown** (`_R` 43): the definition flags 45 `_R`, 44 of them in kept classes. The total 228 holds. Remedy:
   recount the per-source split.
6. **Splits-comment scores** are from the age/sex frame (labelled as such). Genes-only today: pooled 0.454, set 5 0.605 (not 0.52).
   Remedy: replace with today's numbers. The conclusion ("hospital split costs the linear model nothing") holds.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Verdict**

No leak found. No column equals or nearly equals a class or a study: the frame's only non-gene columns are the
hashed donor (the group) and the target. The TPM-grid fix works: after `on_tpm_grid` every group's positive values are
100.000% on the 0.01 grid, with the same smallest value and the same written precision. One cleaning question for the
curator: the small non-polyadenylated RNA family (7SK, 7SL/SRP, snoRNA, RNU, 5.8S rRNA) takes 10% to 78% of the TPM
in 457 research rows, by library route and by class, which the record does not name. Two text counts are stale.

**Files of the release**

GEO GSE294351 holds three files (FTP listing, 2026-12-12): the clinical table and the log2(TPM+1) matrix, both read,
and the RSEM expected counts over 60,498 Ensembl genes, left out with a reason (`download_description`: "not needed";
the counts are the same quantification, not more rows or features). Fine.

**Column table (by family; 54,564 genes + 2 non-gene columns)**

| Column(s) | Meaning | Known at prediction? | dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| `diagnosis` | the source's harmonised `disease` | target | text classes, 27 | fine (target) | - |
| `donor` | hashed patient (union of TARGET USI, TCGA barcode, TH donor, study donor id, St. Jude id, `SAME_TUMOUR`) | group, not a feature | 12-hex blake2b; 2,935 donors, 1 class each, 2 span two studies; leading hex character carries no class (19 to 26 classes per character) | fine | CLEAN-4 |
| 54,564 genes | log2(TPM+1) per dataset, TOIL/RSEM, GENCODE 23 HUGO names | yes: measured on the sequenced tumour | float64; TPM recomputed on RSEM's 0.01 grid for every value | fine | LEAK-13, LEAK-30 |
| sex-chromosome genes (XIST, RPS4Y1, DDX3Y, KDM5D, UTY, EIF1AY, USP9Y, ZFY) | the patient's sex, read from the tumour | yes (a board knows the sex) | as published | fine: carries sex for all 3,028 rows, so dropping the recorded sex removed only its study-driven missingness, not the information. Breast and cervical carcinoma 0% expression-male, testicular germ cell 97%: biology | LEAK-15 |
| mitochondrial (37 `MT-`) | mitochondrial transcripts | yes | as published | fine: median share 0.10 to 0.17 by group (TH02 0.30, THR11 0.29); within a diagnosis it separates a study from the rest at median AUC 0.63 | - |
| ribosomal protein (704 `RPL`/`RPS` incl. pseudogenes) | ribosomal protein transcripts | yes | as published | fine: median within-diagnosis study AUC 0.70 | - |
| histone genes (110) | replication-dependent histones (non-polyA) | yes | as published | fine: share 0.1% to 0.25% in every group (no ribo-depleted study among them); median AUC 0.66 | - |
| small non-polyA RNAs (2,823: RN7SK, Metazoa_SRP, RN7SL*, SNORD/SNORA, RNU*, RNA5-8S*) | structural and small nuclear RNAs, not polyadenylated | yes | as published | **question**: library-route marker tied to classes, below | CLEAN-1, `Class-dependent Recording` |
| route-signature genes (31) | genes detected in >= 90% of one group's rows of a class and <= 10% of another's | yes | as published | fine: 31 of 54,564 (24 clone-named lncRNAs/pseudogenes, e.g. RP11-638I2.6 St. Jude vs others); the largest set is AML St. Jude vs TARGET, 12 genes | - |
| all-zero genes (3,664) | not expressed in any kept row | - | dropped | fine | CLEAN-5 |
| copied genes (353) | values equal to an earlier gene | - | dropped | fine | CLEAN-5 |
| dropped clinical columns: `icd_disease`, ids, `study_id`, `source_name`, `organism`, `pedaya`, `age_at_dx`, `sex` | as `curation_comments` gives them | - | dropped | fine: ICD-O encodes the target, the study names the batch, two constants, age/sex missing by study (and sex is in the genes anyway) | LEAK-15, CLEAN-3, CLEAN-5 |

No gene is a near copy of a class or a source group: the best single gene per class reaches one-vs-rest AUC 0.93 to
1.000, the top ones markers of the tissue (CHGA for pheochromocytoma 1.000, NKX2-1-AS1 thyroid 0.9998, STAR
adrenocortical 0.9996, PHOX2B neuroblastoma 0.995, DNTT ALL 0.981); the best gene per source group 0.82 (other THR) to
0.989 (TCGA, RP11-40C6.2, confounded with TCGA's adult-type classes). Within a class no gene separates a study
perfectly: TARGET vs rest within ALL best 0.991 (1 gene >= 0.99), St. Jude within ALL 0.992 (2), TARGET within AML
0.991 (2), TARGET within neuroblastoma 0.956, partners within glioma 0.918 (`families.txt`). The study's trace is spread
over many genes, as the record already states (within-diagnosis study separation at median ROC AUC 0.97).

dtypes: every gene is float64 (a measured quantity), the target is text, the donor a hashed id; there is no code,
count or ordinal column to check.

**Problems, ranked**

**1. Question (cleaning, CLEAN-1; a further instance of `Class-dependent Recording`): small non-polyA RNAs take up to 78% of the TPM in 457 research rows**

Evidence (`smallrna.txt`): in a compendium of poly(A) libraries, 457 rows put more than 10% of their TPM on the 2,823
small non-polyadenylated RNA genes (largest: RN7SK, Metazoa_SRP, RN7SL1, RNA5-8S5, SNORD3A), and 320 more than 50%.
They are 315 TARGET rows, 49 St. Jude, all 40 THR33 rows (share 0.59 to 0.76), 21 of 39 THR20 rows, 13 THR37; by class
324 acute lymphoblastic leukaemia (of 804) and 66 medulloblastoma (of 118; THR20 and THR33 hold medulloblastoma
only), then ependymoma 18, glioma 15. Among the 300 scored partner rows only 1 does. Because TPM sums to 1e6, every
other gene of these rows sits lower: in THR33 by a median of 1.93 log2 units against a TPM renormalised without the
family. So a preparation property of the research studies separates two classes in training and is absent from the
test hospitals: not a leak into the score (the scored rows lack it), but a recording difference by class that the
record's `Class-dependent Recording` note does not name (it names the TPM grid and age/sex).

Measured (claim auditor's linear model, logistic regression C = 0.05 on the 500 most variable training genes, the five
shipped hospital splits, 300 scored rows; one run each, no SE):

| variant | log loss | accuracy |
|---|---|---|
| as shipped | 0.454 | 0.910 |
| small-RNA genes removed, not renormalised | 0.434 | 0.913 |
| small-RNA genes removed, TPM renormalised to 1e6 | 0.435 | 0.917 |
| as shipped, the 457 rows not trained | 0.432 | 0.917 |

The 4 partner medulloblastomas score log loss 1.2 to 1.3 in every variant, so the gain does not come from them. A gain
of about 0.02 on 300 rows is within the noise of one run; LightGBM not tested.

Options:
* A. Keep as published and add a note to `curation_comments` (the family, the 457 rows by study and class, the 1 scored
  row, the numbers above), and to the `Class-dependent Recording` evidence.
* B. Drop the 2,823 small-RNA genes and renormalise each row's TPM to 1e6 before `on_tpm_grid` (a per-row step, no
  statistic over rows, LEAK-30 holds); the remaining genes then carry the same scale whatever the library route.
* C. Drop the family without renormalising (removes the direct marker, leaves the depressed scale).

Recommendation: A, with B as the alternative if the curator wants the scale fixed. The data's other genes are as
published, the measured gain is within one run's noise, and the scored partners barely carry the trait; B is a
departure from the published values that the evidence does not yet require. (Before choosing B, a LightGBM run and a
second linear configuration would show whether the 0.02 holds.)

**2. Text: stale counts in the definition**

* `task_summary.known` and the Features bullet say 54,571 genes after dropping 3,657 all-zero genes; the shipped frame
  has 54,564 genes after 3,664 all-zero ones (353 copies as stated). The leak probe's log also counts 54,564 feature
  columns. The counts predate the drop of the 228 later samples (the claim auditor's job finds the same).
* `on_tpm_grid` docstring and the Features bullet say 0.2% of TCGA's and TARGET's positive values were on the grid
  before rounding; measured on the shipped rows: TCGA 0.00%, TARGET 51%, the other studies 99.6% to 99.7%. The fix
  stands either way (after rounding all groups are at 100%).

Remedy: correct the numbers in the text; nothing in the data changes.

**3. Note, no action: recorded sex disagrees with the expressed sex in 109 rows**

Recorded `female` with a male Y-gene profile 21, recorded `male` without one 88 (60 of them other THR studies, 27
TARGET); a loss of Y in a tumour explains some. Sex is not shipped, so nothing follows for the frame; it only says the
recorded sex was the noisier of the two and that the drop lost nothing the genes do not carry.

**Not checked**

* Partial missingness by period (step 4 of the role): no time axis in this task.
* The dtypes and later-rows probes of the prep job had not run when this report was written; the dtype answer above is
  from the frame.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

Verdict: **right with notes.** The hospital-set split matches the leaf the tree reaches, holds whole donors, has no
near copy across the split, and tests every class with at least 9 training rows. Two notes for the curator. First,
hepatoblastoma and synovial sarcoma come mostly from partner hospitals, so holding out a hospital leaves them 9 to 12
training rows, and their 12 tested rows carry 29% of LightGBM's log loss. Second, the leaf's question names a smaller
fixed reference than the definition uses.

**Tree walk**

- Collection type `Experimental Results` (banked specimens, no dates).
- `[EXP.meets]`: the use case meets "a tumour sent by a hospital the model has not seen", which is another site, so
  the walk goes to the **Place step**.
- `[PLACE.several]`: the data holds 37 studies and 11 partner hospitals. The enough-groups check fails, because 11 of
  the 27 classes come 90% or more from one study and test folds cannot hold every class. The answer is **no**.
- `[PLACE.sets]`: the answer is **yes**. The partner hospitals fill five fixed sets of 36 to 79 datasets. Every tested
  class keeps training rows from other places in every split (measured: at least 9 rows from 7 donors).
- Leaf: **`L-PLACE.sets`**. This matches `split_leaf`, the `UnseenGroup` time basis and the shipped split.

There is no time column (`collection_period: Unknown`), so there is no time probe, no window, no gap and no floor to
check. SPLIT-14's 33-unit floor is met: the smallest set holds 36 rows.

**Findings, ranked**

**1. Two partner-borne classes train on 9 to 12 rows when their hospital is held out, and dominate a tree model's log loss (TP-8 / TP-7, the reasoning behind the class floor)**

You asked me to check, as found for cns, how many tested rows have a class with only 1-3 training rows.

- **None.** No tested row has 0 to 3 training rows of its class. The minimum is 9 rows (7 donors).
- 12 tested rows (4.0%) have 4 to 9 training rows:
  - hepatoblastoma in TH03: 8 rows, 9 training rows from 7 donors;
  - synovial sarcoma in TH40: 4 rows, 9 training rows from 8 donors.
- 19 more rows (6.3%) have 10 to 29 training rows.

| tested rows by training rows of their class | rows | LR mean ll | LR share of ll | LGBM mean ll | LGBM share of ll |
|---|---|---|---|---|---|
| 4-9 | 12 (4.0%) | 0.939 | 8.2% | 6.157 | 29.0% |
| 10-29 | 19 (6.3%) | 1.048 | 14.6% | 2.375 | 17.7% |
| 30+ | 269 (89.7%) | 0.392 | 77.2% | 0.506 | 53.3% |
| all 300 | 300 | 0.455 | 100% | 0.850 | 100% |

Why this happens: hepatoblastoma is the reverse of the case the fixed reference was built for. 11 of its 12 donors are
at partner hospitals (TH03 5, TH27 3, TH40 2, TH34 1) and only 1 is in a research study (THR31; clinical table).
Synovial sarcoma's research rows are TCGA's 5, beside 6 partner donors.

- The class floor counts 10 donors over the whole data, not training donors per split.
- On the declared metric, LightGBM puts 29% of its log loss on these 12 rows. That is the 22% to 62% on 4% to 19% of
  rows that the floor's own reason gives for dropping rarer classes.
- LR, the model the floor was measured with, puts only 8.2% on them.
- LGBM's set 2 (TH03) scores 1.252, against 0.328 for LR.

This is a real cold start of a rare class, not a leak. It is listed because it is the floor's own argument, appearing
inside the kept classes.

Options:

- **A. Keep, with a note (recommended).** State in `fit_reason` / `splits_comment` that hepatoblastoma and synovial
  sarcoma train on 9 rows when TH03 or TH40 is held out, and that a tree model's log loss is driven by them. The
  linear model shows the signal is there (mean ll 0.94).
- **B. Floor on training donors per split.** Ship a class only where it keeps 10 training donors in every split that
  tests it. This drops hepatoblastoma (12 donors) and probably synovial sarcoma (11): about 17 + 11 rows, and the
  12 + 3 + 4 rows tested in sets 0 to 3.
- **C. Score hepatoblastoma and synovial sarcoma in training only.** Rejected: it hides partner rows by class.

**2. Repeat samples of partner patients: the practitioner's count is confirmed, and the effect on the score is small (SPLIT-33's scored unit; inherent to the grouped split)**

- 84 of the 300 partner datasets come from 34 patients: 24 patients with 2 samples, 8 with 3, 2 with 6.
- Suffixes S02 to S08 cover 66 rows; 234 rows are S01, from 250 patients.
- Classes: osteosarcoma 28, embryonal rhabdomyosarcoma 13, Wilms tumour 9, hepatoblastoma 8, the rest 2 to 5 each.
- No patient crosses the split. The definition asserts it in `_make_splits`, and the job re-derives it.

| set | rows | patients | patients >1 row | their rows | largest patient |
|---|---|---|---|---|---|
| TH40 | 79 | 66 | 10 | 23 | 3 (3.8%) |
| TH27 | 74 | 59 | 8 | 23 | 6 (8.1%) |
| TH03 | 54 | 37 | 11 | 28 | 6 (11.1%) |
| TH02+TH34 | 57 | 53 | 4 | 8 | 2 |
| six hospitals | 36 | 35 | 1 | 2 | 2 |

| score on the 300 | LR | LGBM |
|---|---|---|
| per row (shipped) | 0.455 | 0.850 |
| each patient weighted once | 0.438 | 0.789 |
| first sample (S01) only | 0.434 | 0.815 |
| repeat-patient rows / single-sample rows | 0.596 / 0.401 | 1.202 / 0.713 |

- The repeat rows are 28% of the tested rows and carry 37% (LR) and 40% (LGBM) of the log loss.
- Their errors are mostly not shared within a patient. Of 34 repeat patients, 11 (LR) and 10 (LGBM) have a row with
  ll > ln 2, and only 3 and 4 of those patients have every row wrong.
- Weighting by patient moves the scores by 0.02 to 0.06 and does not change the order of the two models.
- With TH03 held out, a single patient is 11% of the test set.

Options:

- **A. Keep per-row scoring and state the repeats in the splits comment (recommended).** A sample is diagnosed alone,
  as the `grouping` says. This is a warning that follows from the chosen split.
- **B. Score S01 only.** The six-hospital set falls to 35 rows, still at least 33.
- **C. Weight each patient once.** That needs a scoring column.

**3. The leaf's question names a smaller fixed reference than the definition uses (split tree text)**

- The leaf's question `[PLACE.sets]` reads: "the places, or the rows, of classes held by one place alone always train;
  the other places are grouped into fixed sets".
- The definition keeps **every** research programme as the reference: TARGET, St. Jude, TCGA and the THR studies,
  2,728 of 3,028 rows (90%), never tested. That includes the shared-class rows of TARGET (997), TCGA (96) and THR24
  (458).
- The leaf title ("a fixed reference trains") and the definition's reason (the use case is a new **hospital's**
  tumour, and the research programmes are not senders) cover this. The question text does not.

Measured: holding out each research study on the classes others also hold gives LR log loss TARGET 0.214, TCGA 0.129
and THR24 0.165. All are below the partners' 0.455, so testing them would make the task easier and less like the use
case.

Options:

- **A. Leave the split; amend the leaf's question in `split_tree.md` (recommended).** Add "or a reference of places the
  use case does not meet (research programmes)", so the three place-set datasets read the same.
- **B. Add research-study test sets.** Rejected: they are not the use case's sender, and they score easier.

**Checks that found nothing**

- **Near copies across the split.** The claim auditor's `expr_checks.txt` gives a largest correlation of 0.917 to
  0.924 between a test row and any training row, over the 5,000 most variable genes. No pair of different donors
  exceeds 0.99 anywhere (largest 0.981). There is no hidden group across the split.
- **Donor groups stay whole.** The `touches == inside` assertion holds for all five sets.
- **Every class trains in every split.** 23 of the 27 classes are tested.
- **The hospital split scores like a patient split on the partners.** LR gives 0.455 against 0.485 (claim auditor,
  3 x 3 by patient). The partners' trace in the expression gives nothing, as the definition says.
- **SPLIT-33 (one repeat of five fixed sets instead of 10 x 3).** Already accepted
  (`splits_dimensions_off_protocol`). Per-set LR log loss runs from 0.29 to 0.71 and LGBM's from 0.25 to 1.25, so a
  single set's score is noisy, as `fit_reason` says.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

Role: a paediatric molecular pathologist on a tumour board who receives a child's tumour RNA-seq from a partner
hospital and checks whether the diagnosis on the requisition holds.

**Verdict**

Fit: approximate, as declared, and the stated reasons hold. Diagnosis from expression is a real second-opinion
use (USE-1: in the descriptor the compendium is used "to infer molecular diagnosis", and Comitani 2023 built such a
classifier). But on the partner side Treehouse acts on druggable outliers (CARE), not on the diagnosis, and its
partner tumours are mostly difficult-to-treat cases whose diagnosis is already settled. Metric: the declared
log loss is what I would choose (MET-8). Nothing I found breaks the task. Two facts are not written in the
definition and should be (gaps 1 and 2).

**Gaps, ranked by how much they change the task**

1. **The test tumours are mostly relapsed, refractory or rare cases with a settled diagnosis, and their later samples stay in.** Vaske et al.
   2019 (JAMA Netw Open) describe the partner sites' samples as coming from "difficult-to-treat" patients in
   precision-medicine studies (relapsed, refractory or rare), sent for comparative analysis to find treatment
   targets. In the shipped test side, 84 of the 300 partner datasets (28%) come from 34 patients with 2 to 8 samples
   (suffixes S02 to S08: 66 datasets). Osteosarcoma alone has 28 of them, mostly metastases or relapses, as I would
   expect. The definition drops 228 research samples it can identify as relapse, post-treatment or autopsy (SEL-7).
   It keeps the partners' samples because "they carry no sample type". So the scored rows are the kind that SEL-7
   removed elsewhere. On a measured count, keeping the research later samples changed the partner log loss by
   -0.004 (SE 0.006), so I do not expect a large effect. But `fit_reason` and the splits comment should say that the
   held-out hospitals send mostly treated or recurrent tumours of a known diagnosis. That is also the setting where
   the board would actually re-check a diagnosis (a relapse that looks different), so for the use case this is
   closer to direct than the research rows. Options: (a) write it into `fit_reason` and keep the rows (my
   recommendation); (b) score only each partner patient's first sample (S01, 234 rows of 250 patients, close to the
   33-per-set floor for the six-hospital set); (c) weight each partner patient once (gap 4).
2. **Who acts on this prediction.** At Treehouse's partner sites, the report acts on outlier genes for treatment. The
   diagnosis comes from histology, immunohistochemistry, flow cytometry and fusion panels, and it is on the
   requisition before the RNA-seq. An expression classifier is a second opinion. It changes a diagnosis only in
   the rare discordant case (USE-1's cross-check line). The labels here come from a separate work-up, not from these
   counts, so under USE-1's amendment they are ground truth, not a cross-check of the same specimen. I agree with
   approximate, not None. The use case would read truer if it named the actual moment: "an expression-based second
   opinion beside the pathology diagnosis, as methylation classifiers are used for CNS tumours and sarcomas".
3. **Class resolution (USE-5).** I would never need a model to tell acute lymphoblastic leukaemia from AML or a
   glioma from a thyroid carcinoma. Flow cytometry and the site settle that. RNA-seq classifiers for leukaemia work
   on subtypes (Ph-like, DUX4, KMT2A and so on), and `glioma` merges low and high grade, which a board treats
   differently. On the test side this matters less than in training. Leukaemias are 45% of the research rows but
   only 12% of the partner rows. The partners' rows are 20% osteosarcoma, 19% glioma, 12% neuroblastoma, 7%
   embryonal RMS, 6% Ewing and 5% hepatoblastoma, close to the sarcoma/embryonal-tumour mix where a second opinion
   helps. The score still contains many easy tissue-level calls, and it gives no credit for the grade or the
   molecular subtype a board acts on. No fix is possible from this table, which has no subtype column. Note it in
   `fit_reason` as a coarser label than the one acted on.
4. **The unit.** I diagnose a patient once, not each sample. The partner test side has 300 datasets of 250
   patients. Osteosarcoma patients with several samples weigh up to 8 times one sample. A per-patient weight on
   the metric (scoring only, as `dementia_prediction` and `pancreatic_cancer_mouse_detection` did, MET-17) would
   score my decision. The effect is likely small (1.2 datasets per patient on average). Option, not a demand.
5. **Inputs.** At the moment of prediction I always have the age, sex, tumour site and the provisional
   histology. The dataset gives none of them. Dropping age and sex is justified by their study-wise missingness
   (LEAK-15), and the definition states that a board always has them. The missing site (bone, brain, kidney, liver)
   is the bigger loss for me, as it would settle most of the coarse calls in gap 3. The source does not provide
   it, so it can only be named in `fit_reason`, as the provisional diagnosis already is. No input in the table is one
   I would lack at that moment: log2(TPM+1) per sample is what a sequencing core hands over.
6. **The closed set.** The 27-class floor drops 28% of the partner tumours, the rare and unspecified ones that a
   second opinion is mostly for. A practitioner's classifier abstains ("no match" below a calibrated score, as the
   DKFZ methylation classifier does at 0.9). This task cannot score that. This is already named in `fit_reason` and
   carried by `Selection Bias`. I have nothing to add except that it is the largest distance from practice after
   gap 2.

Checked and fine for the actor: the hospital hold-out is exactly my "new hospital's tumour" (USE-10, a cold start
of the site). Every test class trains in every split, and the thinnest are synovial sarcoma (4 test, 9 train, TH40)
and hepatoblastoma (8 test, 9 train, TH03; 16 of the 17 hepatoblastomas are partner datasets). The per-sample
log2(TPM+1) means a new sample needs no cohort rescaling, which is how I would receive it.

**Metric**

Scores the decision: **yes, partly**. As a second opinion I want a calibrated probability per diagnosis and act
when one dominates. Log loss, a strictly proper rule (MET-8), is what I would pick. No source fixes a threshold or a
cost (MET-6, MET-7): Comitani 2023 reports several metrics and picks none. The fallback is right (MET-1, MET-11).
"Partly" for two reasons. The unit is the sample, not the patient (gap 4). And no metric over a closed label set
scores the abstention that real use needs (gap 6). I would keep `log_loss`, optionally weighted 1 per partner patient.

**What an expert would change**

* State in `fit_reason` / splits comment that the held-out partner tumours are largely relapsed, refractory or rare
  (Vaske 2019) and 28% are second or later samples of a patient, kept because the source gives no sample type.
* Say in the use case that the model is a second opinion beside a settled pathology diagnosis, and name the missing
  tumour site with the missing provisional diagnosis.
* Optionally weight the metric per patient.

**Sources**

* Beale et al. 2025, Scientific Data 12:1134 (descriptor, as quoted in the definition).
* Vaske et al. 2019, JAMA Netw Open, doi 10.1001/jamanetworkopen.2019.13968 (https://pmc.ncbi.nlm.nih.gov/articles/PMC6822083):
  144 samples of 128 difficult-to-treat patients from 4 partner sites (BCCH, LPCH, CHOC, PNOC), analysed for outliers (CARE).
* Treehouse resources page: https://treehousegenomics.soe.ucsc.edu/p/vaske-2019-comparative-tumor-RNA
* Comitani et al. 2023, Nat Med 29:656 (as cited in the definition).
* Own counts: `reports/domain_practitioner_mix.py` / `.txt` (clinical table, shipped cut rebuilt with the definition's functions).

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict**

**Include with changes.** This is a real, well-processed tumour-type task from RNA-seq. The donor grouping is honest, it has clear signal and some room above the baselines. Before shipping, fix the overlapping and catch-all labels (AML vs acute megakaryoblastic leukemia, "supratentorial embryonal tumor NOS", "lymphoma"). Optionally, drop dead or near-constant genes to cut the width. 

**What the task is**

- **Rows:** 3,028 tumour samples from 2,935 donors in the UCSC Treehouse polyA tumour compendium (GSE294351, Sci Data 2025).
  - Most diseases are paediatric (TARGET, St. Jude, CBTN).
  - It also holds adult-type carcinomas: breast, cervix, thyroid, liver cancer (HCC) and melanoma. These most likely come from TCGA patients in the paper's under-30 group (pediatric, adolescent and young adult, "pedaya", age <= 30).
- **Features:** 54,564 gene columns in log2(TPM+1), processed with Toil/RSEM on GENCODE 23. A hashed `donor` column is used only for grouping.
- **Target:** `diagnosis`, one of 27 classes. The smallest class has 10 rows.
- **Split:** 5-fold cross-validation, grouped by donor.
- **Use case:** the paper names diagnostic classification and comparing one patient's tumour against the compendium. In practice the task confirms or revises a histological diagnosis.

**What I checked**

| Check | Result |
|---|---|
| Missing values / exact duplicate rows | 0 / 0 |
| Value range | 0 to 18.93 |
| Row sum of 2^x-1 (TPM) | median 999,877; minimum 865,897 |
| Genes with zero variance / with SD < 0.1 | 0 / 12,001 |
| Donors with more than one sample | 65 (52 with 2, 9 with 3, 4 with 6 to 8) |
| Donors with more than one diagnosis | 0 |
| Correlation between samples of the same donor (top 5,000 genes) | min 0.38, median 0.91, max 0.976 |
| Pairs of different donors with r > 0.99 / r > 0.98 | 0 / 1 (same diagnosis) |
| Correlation between different donors, 99.99th percentile | 0.952 |
| Grouped folds | about 600 test rows each; 3 of 5 folds miss one class; smallest class in a test fold has 1 row |

Baselines, 5-fold grouped by donor (StratifiedGroupKFold), with gene selection done inside each fold:

| Model | Accuracy | Balanced accuracy | Log loss |
|---|---|---|---|
| Class prior | 0.266 | 0.037 | 2.631 |
| 1-NN by correlation, leave-one-out, same donor excluded | 0.948 | – | – |
| Logistic regression on top 2,000 variance genes | 0.967 | 0.916 | 0.131 |
| PCA(100) + LightGBM | 0.943 | 0.836 | 0.339 |
| Logistic regression on top 10 ANOVA genes | 0.695 | 0.465 | 0.882 |
| Logistic regression on top 50 ANOVA genes | 0.898 | 0.806 | 0.341 |

Weakest classes under the 2,000-gene logistic regression:

| Class | Rows | Recall | Mostly predicted as |
|---|---|---|---|
| dysembryoplastic neuroepithelial tumor | 12 | 0.50 | glioma (6) |
| supratentorial embryonal tumor NOS | 19 | 0.53 | glioma (6) |
| hepatoblastoma | 17 | 0.71 | hepatocellular carcinoma (4) |
| hepatocellular carcinoma | 17 | 0.82 | hepatoblastoma (3) |
| lymphoma | 22 | 0.86 | AML / ALL |
| ependymoma | 89 | 0.87 | glioma (6), supratentorial embryonal NOS (4) |
| alveolar rhabdomyosarcoma | 68 | 0.91 | embryonal rhabdomyosarcoma (5) |

Six classes have recall 1.00: breast, cervical, thyroid, adrenocortical, pheochromocytoma/paraganglioma and synovial sarcoma.

**Concerns, ranked**

1. **Overlapping and catch-all labels.**
   - Acute megakaryoblastic leukemia (86 rows) is a subtype of AML (FAB M7), yet it is a sibling class of acute myeloid leukemia (381 rows). The model swaps them both ways: 3 AML rows are predicted as AMKL and 2 AMKL rows as AML.
   - "Supratentorial embryonal tumor NOS" (19) and "lymphoma" (22) are not-otherwise-specified buckets. "Glioma" (310) likely mixes low- and high-grade tumours.
   - **Change:** merge AMKL into AML, or document the hierarchy. Consider dropping or merging the NOS class.
2. **Classes are confounded with the source cohort.**
   - The carcinoma classes are almost certainly TCGA-only. AMKL most likely comes from one St. Jude/TARGET study, and the brain classes from CBTN.
   - The paper says "we assume some batch effects are present" and applies no correction.
   - For carcinomas the tissue signal dominates anyway. For AMKL vs AML and DNET/embryonal vs glioma, the lab that produced the sample may be helping the model.
   - **Change:** not blocking. If source metadata can be joined, check whether each class mixes across sources. Never use source as a feature.
3. **The table is very wide and partly dead.**
   - 54,564 columns make a 435 MB file. 12,001 genes have SD < 0.1, and hundreds are constant within training folds.
   - **Optional change:** drop genes expressed (TPM > 1) in fewer than about 1% of rows, or keep only protein-coding and lncRNA genes. That roughly halves the width; 50 marker genes already reach 0.90 accuracy.
4. **Small classes make fold scores noisy.**
   - Seven classes have 10 to 19 rows, and a test fold can hold just one row of a class, so balanced and macro metrics will swing between folds.
   - **Change:** prefer log loss or accuracy as the metric, or raise the class-size floor. Raising it would remove some of the most interesting hard pairs, so the metric is the better lever.
5. **The task is near the easy end.** Logistic regression reaches 96.7% accuracy and 1-NN 94.8%. There is still room in log loss (0.13) and balanced accuracy (0.92), concentrated in real biological hard pairs: DNET vs glioma, hepatoblastoma vs HCC, alveolar vs embryonal rhabdomyosarcoma.
6. **TPM does not always sum to 10^6.** The minimum row sum is 0.866e6, so some expression sits in genes that were not shipped or were collapsed. This is not a leak, but the preparation step should be documented.

**What looks fine**

- Grouping by donor is right: no donor has two diagnoses, and no two donors have near-identical profiles.
- No feature is measured after the outcome; all features come from the diagnostic specimen.
- Values are plausible: the sex genes XIST and RPS4Y1 behave as expected, and haemoglobin genes are high in the leukaemias.
- The data are open: released on GEO "without access restrictions", and the paper is CC BY 4.0.

**What I could not check**

- **The GEO page:** it was behind a captcha, so I could not read per-sample age, source study or primary/relapse status.
- **Patients present under two donor ids:** I could not confirm whether any TARGET and St. Jude patients appear twice. The paper only says highly correlated "nominally unrelated samples … are investigated as potential duplicates"; my scan found no cross-donor pair above r = 0.98.
- **Row selection:** I could not see how rows were chosen (age cutoff, class-size threshold).
- **A low same-donor correlation:** I could not tell why one donor's samples correlate at only 0.38 (relapse or a mislabel).
- **Source batch:** without source labels I could not measure how much of each class's accuracy comes from the source batch.

Sources: [Sci Data paper (PMC12222803)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12222803/), [GEO GSE294351](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE294351) (blocked), [Treehouse public data](https://treehousegenomics.soe.ucsc.edu/public-data).

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict:** I could not game this task meaningfully. The best exploit gains about 0.011 log loss on average, which is inside the noise of refitting (±0.01 on the mean, ±0.05 on a single fold). That exploit upweights training rows that are test rows in other folds, a fact read from `splits.parquet`. There are no copies across the split, no format or order signal, and every way of using the test fold as a batch made the score worse.

**Setup and baselines**

All scores are log loss on the shipped 5 splits, computed with `score.py`.

- **Data:** 3,028 rows, 54,564 log2(TPM+1) genes, 27 classes, 2,935 donors. No donor is on both sides of any fold (checked).
- **Test sides:** only 300 rows in total (79, 74, 54, 57, 36 per fold). The other 2,728 rows are never tested.
- **Gene selection:** every fitted model uses the 5,000 genes with the highest variance on that fold's training rows.

| Model (script) | f0 | f1 | f2 | f3 | f4 | mean |
|---|---|---|---|---|---|---|
| LightGBM, untuned (`baseline.py`) | 1.162 | 0.633 | 0.110 | 0.222 | 1.074 | 0.640 |
| LightGBM + random column (noise) | 1.160 | 0.595 | 0.110 | 0.240 | 1.114 | 0.644 |
| Logistic regression, standardised, C=0.01 (`baseline.py`) | 0.631 | 0.314 | 0.247 | 0.218 | 0.498 | **0.381** |
| LR, 90% subsample seed 1 (noise) | 0.629 | 0.312 | 0.300 | 0.228 | 0.485 | 0.391 |
| LR, 90% subsample seed 2 (noise) | 0.620 | 0.312 | 0.254 | 0.224 | 0.510 | 0.384 |
| LR on per-row gene ranks (`honest.py`; uses only the row itself) | 0.620 | 0.323 | 0.235 | 0.200 | 0.479 | 0.371 |
| Class prior only | 3.22 | 2.90 | 3.41 | 2.67 | 2.85 | 3.03 |

- **Noise:** about ±0.01 on the mean and up to ±0.05 on one fold for LR (two subsample seeds). For LightGBM it is up to ±0.04 on one fold (random column).
- **Honest reference:** the LR at 0.381. The per-row-rank LR (0.371) is a fair honest variant, but its gain is within noise.

**Exploits ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain per split (range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Upweight training rows that are test rows in other folds (weight 3 or 10) | `pool.py`, `honest.py` | 0.381 (LR); 0.371 (row-rank LR) | 0.369 (w3), 0.370 (w10); 0.360 (row-rank, w3) | mean +0.011 to +0.012; per fold −0.044 to +0.076 (f2 gains, f0 loses) | Partly. It would not know the benchmark's test pool, but could know which training sources are small clinical sites like the new hospital. | None needed: within noise. To remove it, hide which rows are ever tested (test every row, or draw test pools that look like the rest). |
| 2 | Weight training rows by a classifier fitted to tell this fold's training rows from its test rows | `exploit.py` | 0.381 | 0.370 | −0.030 to +0.026 | No: it needs the test batch | None (within noise) |

**1. Test-pool upweighting.**
- **The pool is its own domain.** The 300 ever-tested rows separate from the 2,728 never-tested rows with AUC 0.998. Within single classes (osteosarcoma, neuroblastoma, glioma, ALL) the AUC is still 0.98 to 1.0.
- **Each fold is mostly its own source.** Within the pool, the fold a row belongs to is predictable: 82% accuracy against 26% chance, and 71% against 42% within osteosarcoma alone. That matches the held-out-hospital design the task describes.
- **Training still holds pool rows.** Each fold's training side includes the other folds' pool rows (7.5–8.8% of training). A test row's nearest training neighbour is a pool row 12–46% of the time, against that 7.5–8.8% base rate.
- **The gain is unstable.** Giving those rows more weight helps a little on average, but not on every fold, and the gain sits within noise.

**2. Weighting by train-versus-test similarity.**
- It picks up the same signal as exploit 1, learned from the test rows themselves, and its gain is also noise-sized.
- Test folds separate almost perfectly from their training sides (AUC 0.963–0.999). That confirms the test sources are new to the model.

**Flaws that hurt an honest model**

I found none that a change to the task would fix.

- **Low-TPM training rows.** 379 training rows (310 ALL, 69 medulloblastoma, all never tested) have TPM sums of 0.866e6 to 0.995e6 instead of about 1e6. Some genes are missing from their quantification, a source artefact. Every test row sums to 1e6 (SD 343). Dropping these rows scores 0.387 vs 0.381, so there is no gain.
- **Classes thin in training.**
  - Hepatoblastoma has 17 rows and 16 of them are in test pools, so a fold trains on 9–16 of them. Synovial sarcoma has 8 of its 13 rows tested.
  - Hepatoblastoma adds 14.6 to the ~114 total LR loss summed over the 300 test rows, and 5 of its 16 test rows are called hepatocellular carcinoma. That is a hard, thin class, not a split error.
  - The largest single source of loss is neuroblastoma (21.9, though 92% are classified correctly): overconfident errors under the shift between sources.
- **Shift between sources.** It is real and intended by the prediction point. It explains why untuned LightGBM (0.640) is far worse than LR (0.381).

**Attacks that found nothing**

| Attack | Result |
|---|---|
| Copies across the split (correlation on the 8,000 highest-variance genes, `explore.py`) | Max train–test correlation 0.929–0.936 per fold; no pair above 0.98 across the split. The only near-copies (corr 0.98–0.985) are 3 cross-donor pairs with both rows in training (2 ALL pairs, 1 cervical pair). 1-NN label accuracy 0.83–0.92: biology, not copies. |
| Row order | Adjacent-row label agreement 0.111 vs 0.116 expected by chance. Test positions are spread over 19–3008. |
| Formats | No NaNs or negatives. The smallest nonzero value is the same in every row (0.014355). A format-only LightGBM on nonzero-gene count and TPM sum scores 4.8–5.5, worse than the class prior (3.0). |
| Donor id | Hashed, not a feature; no donor spans a split. |
| Test-set class prior re-estimated on the test fold (EM, `exploit.py`) | LR 0.381 → 0.662. It helps only on f3, a fold that is 40/57 glioma (0.218 → 0.119), and hurts every other fold. |
| Prior taken from the other folds' pool labels (`pool.py`) | 0.381 → 0.427 |
| Test-batch centring: shift the test genes to the training mean (`exploit.py`) | 0.381 → 0.565 |
| Self-training on confident test predictions (`exploit.py`) | 0.381 → 0.388 |
| Honest tuning (`honest.py`) | C=0.001: 0.457; C=0.1: 0.424; per-row centring: 0.376; correlation 10-NN: 0.450 |

**Web**

- **Source:** the Treehouse compendium paper, Sci Data 2025 (PMC12222803). Expression is Toil/RSEM log2(TPM+1) on GENCODE 23, and polyA and ribo-depleted libraries are kept in separate compendia. Sources include TCGA, St. Jude, TARGET, CBTN and clinical collaborators.
- **Row lookup:** the public compendium could be matched row by row to recover labels. Not ranked, as with any public data.
- **Leak threads:** none exist for this data.

**Not checked**

- **GEO GSE294351:** the page was behind a captcha.
- **Source per row:** not in the kit, so "each fold is one source" is inferred from the fold classifier, not verified.
- **Bigger models:** I did not run LightGBM on all 54k genes (only the top 5,000 by training variance) or any deeper models.
- **Same patient under two donor ids:** checked across the split only through the correlation scan above.

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

**Verdict**

Most decisions follow their precedents. Two departures have no written fact that sets them apart, and one leaf text
does not match how this dataset uses it:

1. **Catch-all labels:** `lymphoma` and `supratentorial embryonal tumor NOS` ship as classes. The sarcoma dataset
   dropped its "not otherwise specified" diagnoses as "no label" (same curator, 2026-12-03).
2. **Later samples (SEL-7):** this dataset drops 228 relapse, post-treatment and autopsy samples, which follows the
   rule and the pheochromocytoma precedent. The CNS and sarcoma siblings keep the rows their sources name as recurrences
   (89 and 78) and never weighed the rule. The departure is theirs. This is a cross item.
3. **Place-set leaf wording:** the leaf `L-PLACE.sets` says the rows of classes one place holds alone are never tested.
   Here every research study is never tested, including about 22 `THR*` studies that hold no class alone (about 570
   datasets). The reason is stated (the use case is the partner hospitals; accepted on 2026-12-03). The leaf text was
   written on 2026-12-09 with this dataset as one of its examples, so the text needs a fix, not the dataset.

**Decision by decision**

| Decision (date) | Rules | Closest precedents | Result |
|---|---|---|---|
| AMKL kept beside AML, source labels as written (12-02) | TP-7, USE-5 | tcga_pancancer colon+rectum kept merged (12-02, the source's convention); cns merges only clustering-defined groups and a sample-quality class (12-09, SEL-4) | consistent. Keeping labels as written builds no target, so TP-7 does not apply. The register's TP-7 drift flag pairs this with regensburg_pediatric_appendicitis (11-06), which was excluded for a rule-like label: a different mechanism, no real pair |
| Catch-all labels kept: `lymphoma` (22 datasets), `supratentorial embryonal tumor NOS` (19), `glioma` across grades (12-02 note) | TP-7, USE-5 | sarcoma_methylation_classification (12-03, Andrej): "Sarcoma not otherwise specified" (11), "Malignant tumour NOS" (2) and "Undifferentiated epithelioid sarcoma NOS" (1) dropped as "names no type" (`DROPPED_DIAGNOSES`) | **departs without a written reason**: issue A below |
| Age and sex dropped for study-driven missingness (12-03) | LEAK-15, USE-6 | cns (12-09, issue 11 e): age, sex and location dropped because their blanks carry the diagnosis across sources; sarcoma (12-07): `manifestation` dropped, blank for every control; tcga_pancancer ships no clinical field | consistent. The CNS dataset first kept them (12-03) and then moved to this call (12-09), so the drift has resolved in this direction |
| All 54,571 genes kept (12-03) | CLEAN-22, TP-3 | cns, sarcoma and tcga_pancancer keep every probe or gene | consistent. TP-3 opposite-outcomes flag: regensburg, obesity_estimation and early_stage_diabetes were excluded for rule-like or trivial labels; on this split the log loss runs 0.49 to 0.81 against a prior of 3.03, so it is no pair |
| Partner hospitals held out in 5 fixed sets, one repeat, research studies never tested (12-03); `UnseenGroup` (12-03); leaf `L-PLACE.sets` (12-09) | SPLIT-1, SPLIT-14, SPLIT-33, SPLIT-34/36 | sarcoma (12-04): centres in 5 fixed sets, one repeat, only the 156 tumours of single-centre diagnoses never tested; cns (12-07): 3 source sets, only the 128 samples of single-source diagnoses never tested; tcga_pancancer (12-03): whole hospital sites held out | same leaf, basis and repeat count as the siblings (consistent). The share never tested differs: here 2,728 of 3,028 datasets, in the siblings only the single-place classes. The reason is stated and was accepted. The leaf text does not cover it: issue C |
| `Class-dependent Recording` marker; all 27 classes kept, including 11 that one study holds at 90% or more (12-03) | LEAK-39, LEAK-13/14/15 | tcga_pancancer issue 1 B (12-03) and issue 7 c (12-07): classes whose every tumour came by one route were dropped once models recognised the route across classes, and issue 7 called the "route's rows pulled towards the class" test too lenient; the LEAK-39 Cases row for pooled tumour profiles | **departs with a stated fact**: no test row comes from TARGET, St. Jude, TCGA or a `THR*` study, so a model gains nothing on the score by recognising them. The routes that carry the single-study classes are therefore never scored, which tcga_pancancer's site split could not achieve (the route there was the sequencing centre, which tested rows shared). With its hospital held out, the partners' log loss stays at 0.442 against 0.443. A reasonable exception. Note only: the cross-class "recognised by its route" test of tcga issue 7 was not run here, and the THR11 gliomas' lean to DNET (0.11 against 0.014) is a measured small shortcut, recorded as LEAK-39 asks. The register's LEAK-39 pairs (mic, polish_companies_bankruptcy, both excluded) are other mechanisms: a blank history, a duplicate dataset |
| `Selection Bias` added (12-04) | TP-7, TP-11, USE-1 | cns (12-03), sarcoma (12-07), tcga_pancancer (12-02): all three carry it for settled reference cases | consistent |
| Typed as Experimental Results (12-03) | SPLIT-34/36/37 | all three siblings | consistent |
| 228 later samples dropped (12-04) | SEL-7 (Must) | pheochromocytoma_paraganglioma_metastasis (11-29, Lennart: recurrent presentations dropped); against: cns keeps 89 rows of `Disease Stage` = recurrence, sarcoma keeps 78 of `Manifestation` = Recurrence | consistent with the rule and its case. The siblings depart: issue B |
| Class floor of 10 donors, a measured reason, no source floor (12-09) | TP-7, TP-8, TP-5 | ljubljana_primary_tumor: our own floor of 10 rows, kept; cns 8 and sarcoma 7, the sources' own floors; TP-8 measures the loss share (alvin, mic) | consistent. A floor of our own has a precedent, and the reason is measured the TP-8 way |
| Metric: the multiclass fallback (log loss) | EV | all three siblings use `Metric.fallback` | consistent |
| TPM grid rounding (LEAK-13); THR49 second deposits dropped (SPLIT-24); paediatric cut only (PROV-6/7, 11-08, Lennart) | LEAK-13, SPLIT-24, PROV-7 | LEAK-39/15 Cases row lung_cancer (rounded to the shared grid); SPLIT-24 copies found without an id | consistent |

No third exception of one kind was found. Drift: only the age-and-sex call moved over time (cns 12-03 keep, then
12-09 drop), and it now matches this dataset.

**Issues for the curator**

**A. Keep `lymphoma` and `supratentorial embryonal tumor NOS` as classes, when the sarcoma dataset dropped its "not otherwise specified" diagnoses?**

**Consistency check (AI, 2026-12-12):** your call here (the source's labels kept as written, including two catch-alls)
differs from `sarcoma_methylation_classification` (2026-12-03: the 14 "not otherwise specified" diagnoses dropped
because they "name no type"). What sets this case apart?

* **Problem:**
  - `lymphoma` (22 datasets, 14 of them from THR09) names no lymphoma type. `supratentorial embryonal tumor NOS` (19
    datasets, from THR32 and THR14) names one only by site and lineage. Both ship as classes. The definition calls them
    "not specified further" and keeps them as written.
  - The sarcoma dataset dropped "Sarcoma not otherwise specified" (11), "Malignant tumour not otherwise specified" (2)
    and "Undifferentiated epithelioid sarcoma not otherwise specified" (1) as "no label".
  - Fewer than 10 donors already drop most of the catch-alls here (`sarcoma` 6, `undifferentiated sarcoma NOS` 9,
    `acute leukemia` 5, `leukemia` 2). Only these two clear the floor.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Exception with its fact: at this task's level (pan-paediatric, glioma, leukaemia types) `lymphoma` is a lineage among lineages, and CNS embryonal tumour NOS is a WHO 2016 entity, while "sarcoma NOS" in a sarcoma-typing task names nothing | no data change; the fact is checkable | `lymphoma` still mixes Hodgkin, Burkitt and others, which the task might otherwise separate |
  | b | Treat like sarcoma: drop the two classes (41 datasets, 25 classes) | one rule for catch-alls across the three tumour-typing datasets | loses two classes; the CNS embryonal NOS is a real WHO 2016 diagnosis |
  | c | Reopen sarcoma: keep its "Sarcoma NOS" (11) | keeps rows | a class that names no type in a typing task |
  | d | Amend TP-7 / USE-5: a catch-all ships when it is a type at the task's level and is dropped when it is the task's own "unknown" | settles the next case | a rule change for two datasets |

* **Recommendation:** a for `supratentorial embryonal tumor NOS`. For `lymphoma`, check first whether its 22 datasets
  name a type in another source column (study or `icd_disease`). If none does, take a with the fact written down.

[^a1]: TP-7, USE-5; precedent `sarcoma_methylation_classification` `DROPPED_DIAGNOSES` (2026-12-03, issue 1 e).

**B. (cross item, three datasets) Drop the recurrence samples in the CNS and sarcoma datasets as this one drops its later samples?**

**Consistency check (AI, 2026-12-12):** this dataset drops 228 samples the source names as taken after the diagnosis
(SEL-7, 2026-12-04). `cns_tumor_methylation_classification` and `sarcoma_methylation_classification`, decided in the same
week, keep the rows their sources name as recurrences, and neither record cites SEL-7. What sets them apart?

* **Problem:**
  - SEL-7 (Must): when the source names a group of rows whose label may already be known (patients who come back with a
    recurrence), that group is dropped. The cases are pheochromocytoma_paraganglioma_metastasis, with its recurrent
    presentations dropped, and this dataset.
  - cns: the case list's `Disease Stage` is recurrence for 89 of the 2,801 reference cases and metastasis for 20,
    counted before the class floor. The INFORM registry for relapsed malignancies is one tissue source (12 cases). The
    definition does not mention recurrences, so they ship.
  - sarcoma: `Manifestation` gives Recurrence for 78 and Metastasis for 67 of 1,077. The column was dropped as a feature
    (12-07), but the rows stay.
  - Here, a model trained on diagnosis samples reads TARGET's later marrows at log loss 0.118 against 0.036 for matched
    diagnosis samples: the relation shifts.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Exception for the siblings, with the fact that a recurrence is re-typed by central review (cns "Mode of Histological Review"), so its label is set again from the recurrence tissue | keeps 89 + 78 rows | the diagnosis was still known before the recurrence was profiled, which is what SEL-7 names |
  | b | Treat the siblings like this dataset: drop the named recurrences (metastases stay, their timing unstated, as here) | one reading of a Must across three tumour-typing datasets, as the pheochromocytoma case | rows lost; their class counts and floors need a re-check |
  | c | Reopen this dataset: keep its later samples | no rows lost | breaks SEL-7 and its case; the measured shift |
  | d | Amend SEL-7: tumour typing at recurrence is a use of its own | makes the siblings' rows legitimate | the use cases of all three are set at diagnosis |

* **Recommendation:** b. It belongs in the siblings' reviews. Nothing changes for this dataset.

[^b1]: SEL-7, USE-8; precedent pheochromocytoma_paraganglioma_metastasis (2026-11-29, Lennart).

**C. (cross item, split tree) Make the `L-PLACE.sets` leaf text cover a reference of whole studies that always trains?**

* **Problem:**
  - The leaf says: "the rows of classes one place holds alone train in every split and are never tested". The check
    reads "the places, or the rows, of classes held by one place alone always train; the other places are grouped into
    fixed sets".
  - Here 2,728 of 3,028 datasets are never tested. TARGET, St. Jude and TCGA each hold a class at 90% or more, so whole
    places fits them. About 22 `THR*` research studies hold no class at 90% or more (about 570 datasets, a rough
    count on the clinical table with a proxy floor). They are never tested either, by the use case's reasoning (the
    tumour comes from a partner hospital; partner tumours are harder, 0.443 against 0.116), accepted on 2026-12-03.
  - cns and sarcoma use the rows reading: only the single-place classes are never tested.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Record a written exception for this dataset: the research cohorts are a kind of place the use case does not send | no rule change | the leaf names this dataset as its example while departing from it |
  | b | Amend the leaf text: the fixed reference is either the places or rows of single-place classes, or a kind of place the use case never sends (research cohorts against clinical partners), named in the time basis | text and examples agree | widens the leaf |
  | c | Test the `THR*` studies with no single-study class too, as more sets | follows the siblings | changes the decided split; their tumours are of another kind than the use case's |

* **Recommendation:** b. The leaf was added for this design on 2026-12-09, so its text should say what it covers.

[^c1]: SPLIT-1, SPLIT-14, SPLIT-33; split tree `L-PLACE.sets`; precedents cns (12-07), sarcoma (12-04).

</details>
