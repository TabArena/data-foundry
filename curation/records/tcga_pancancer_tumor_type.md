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
required_split:
- Grouped (NON-IID)
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.1016/j.cell.2018.03.022
- https://gdc.cancer.gov/about-data/publications/pancanatlas
- https://portal.gdc.cancer.gov/
- https://docs.gdc.cancer.gov/Data/Bioinformatics_Pipelines/Expression_mRNA_Pipeline/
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

**Assessment (AI, 2026-12-02):** `Selection Bias` added (review issue 5): the rows are untreated primary tumours of high tumour content (TCGA's biospecimen criteria) whose type the source's pathology review confirmed, while the use case types a metastasis of unknown primary. The GDC sample-type filter drops the 394 metastatic files (368 of them melanomas), and the working groups' pathology exclusions drop 221 more files (39 lung tumours without a clear histology among them). A tissue-of-origin classifier trained on 18,217 TCGA and ICGC primaries reaches 98.5% top-1 accuracy in 10-fold cross-validation and 96.7% on 394 TCGA metastatic samples (not held-out primaries), but 87.0% and 72.5% on 23 (JAX) and 69 (Melbourne) clinical FFPE samples ([CUP-AI-Dx, Zhao et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7553237)); the gap is the laboratory and the specimen as much as the selection, named in `fit_reason` (figures corrected 2026-12-12; the marker stays on the row selection).

CC (2026-12-12, Andrej): the site folds stay and their basis is rewritten: a tissue source site is one institution's submissions to one TCGA study (618 codes, 191 institutions), so held out are site-and-study batches, and the institution trains for about 80% of test tumours, so a new hospital stays partly untested; the ground against `sarcoma` (random patients, its issue 8 B, a reference centre typing its own patients, its site cost mostly class mix with Memorial Sloan Kettering holding 40 of its 50 dedifferentiated liposarcomas) is the use case, a cancer of unknown primary from any hospital, with the single-class codes as the mechanism (review issue 11, change, B: "Option B: Keep the site folds, rewrite the basis.").
CC (2026-12-12, Andrej): site OR, which holds 71 of the 78 adrenocortical carcinomas, trains in every split, and the grouped folds are drawn over the other 617 sites: the class trains on 73 to 77 tumours and is tested on 1 to 5 (review issue 12, change, B: "Option B: Site OR always trains.").
CC (2026-12-12, Andrej): the declared split (whole tissue source sites of `site_group` held out, 20 repeats x 3 folds over the 617 sites other than site OR, which always trains) is checked: it holds out site-and-study batches for a cancer of unknown primary from any hospital, the institution in training for about 80% of test tumours (review issues 11 and 12).
CC (2026-12-12, Andrej): the source's quality flags apply per tumour sample (barcode characters 1-15, gene expression rows of the annotations only), so the 6 flagged tumours that shipped through a second aliquot leave: 7,840 rows (review issue 13, change, B: "Option B: Flags per tumour sample.").
CC (2026-12-12, Andrej): no protocol line and no potential-leak note for the test fold's class mix: the gain needs other test rows (a statistic over the test fold), which only a transductive method reads, and the benchmark forbids that, so it is no leak (review issue 14, ok, A: "This would only make a difference with transductive learning and shouldn't appear here, you made a mistake.").
CC (2026-12-12, Andrej): TCGA-05-4245, the one lung adenocarcinoma of the 2024 total-RNA re-sequencing, is kept with its TPM scale noted (misc_RNA 52% of its TPM, protein-coding genes about 2.6 times lower than in its class) (review issue 15, change, B: "Option B: Keep, scale noted.").

CC (2026-12-15, Andrej): the read-layout bullet of the curation notes loses its `Potential leak, kept on purpose:` heading and opens as `Read layout:`, matching the plate bullet that describes the same kind of route. Nothing else changes: every number, the keep and the decisions of 2026-12-09 stand. The heading contradicted the same decision's own filing, which put the route under the `Class-dependent Recording` marker; the route is a recording that follows the classes, not test information reaching training.
CC (2026-12-16, Andrej): review issues 16 and 17 decided. 16 (ok as implemented, option a): all seven rows on the non-poly-A TPM scale stay, and the read-layout bullet names the six the earlier decision did not, with their shares and the fact that no field marks them. 17 (change, b): the splits comment states what the 34-tumour bile-duct class carries of a fold's loss, with the random-patient control beside it, and site W5 is held out like any other site. Text only; no row, fold, split or metric change.

**Assessment (AI, 2026-12-12):** second-round marks applied and rebuilt: 7,840 rows x 58,314 genes, 27 classes, 618 sites (6 flagged tumours out; 407 flagged files, 182 `Do_not_use` and 225 pathology). Splits: 20 x 3 over the 617 sites other than site OR, 2,109 to 3,188 test tumours and 205 or 206 test sites a fold, every class on both sides, adrenocortical trains on 73 to 77 and is tested on 1 to 5, bile duct trains on as few as 7. Log loss on repeats 0-2 (9 splits, mean and range), random patients against site folds: linear 0.091 (0.073-0.106) against 0.109 (0.098-0.121), LightGBM 0.135 (0.106-0.168) against 0.171 (0.135-0.218). Task probe (5 of 60 splits, 10,000 random genes): LightGBM 0.188 (SE of skill 0.003; 0.229 and 0.014 before site OR trained), linear 0.260, random forest 0.480, dummy 3.053; flags solved and few_minority (adrenocortical 1 and bile duct 3 rows in a test fold). Leak probe (10,000 genes): all features 0.996, shallow tree 0.628 / 0.676; its single-feature fits did not finish within 90 minutes, as before. `dataset check`: 0 errors, 0 warnings (`splits_rows_never_tested` for site OR accepted).

**Assessment (AI, 2026-12-15):** third-round review panel (full, eleven documents): ship after changes. No agent found a leak: 0 exact copies in 155,380 test rows, 0 duplicate rows and 0 duplicate columns over all 457,197,440 cells, and the 60 splits reproduce from the definition to the row. No row, feature, fold or metric changes. Applied without a decision: the one code line behind the generated decision table (`_decisions` counted the group column as a feature, so the page printed 2,345 dropped and 58,315 kept against the 58,314 features the same page declares); the missing `required_split`, which both methylation siblings carry; the link to the GDC mRNA analysis pipeline that produced the shipped values, since both links the record and the definition offered for them pointed at the PanCanAtlas page, which publishes the batch-adjusted 20,531-gene EB++ matrix we deliberately do not use; and the page facts measured before the second round's drops. Those were: the site-against-random cost sentence, whose two numbers read in the reverse order of its own subject; the route's localisation, taken from the glioblastomas dropped on 2026-12-07, where on the rows that ship the route is in every gene family (ROC AUC 1.00 from the non-polyadenylated small RNAs, 1.00 from the 51,569 columns outside them) so no gene-set cut removes it; "pathology-confirmed", where the source ships an exclusion file and a kept row means the review did not reject it; the centre-and-library clause, false for the one total-RNA re-sequenced lung adenocarcinoma, a test row in 20 of the 60 splits; the colon-and-rectum cost, which is the pre-merge task's (merged, those rows carry 0.0 to 1.8% of a fold's loss); the group key, which for 16 institution-and-type pairs on two site codes (738 rows) is not one institution's submissions to one study, four of them inside one study, so 7.0% of test instances train under their own label; the plate pair, now the weaker of the two batches (0.70 against the site batch's 0.77) and worth about 0.05 log loss and 1.2 accuracy points against a matched control rather than the 0.016 measured without one; the inverted kidney proportions; what a TCGA project is; and nine stale counts. The 70-word cap on a task-summary field kept two of the panel's longer sentences out of `fit_reason` and `split`: both fields carry the corrected claim and the measurements sit in the curation notes, where the check's own hint places evidence. For the curator: issues 16 and 17 (the six shipped rows beside TCGA-05-4245 on the same non-poly-A TPM scale, and the bile-duct class's share of the fold loss). Priority 3 unchanged: gap +, use case 0, source +, shape +, risk -.

**Assessment (AI, 2026-12-15):** the +0.016 that issue 10's resolution of 2026-12-09 rests on was measured without a control for simply having fewer training rows. Against a matched control that removes as many random same-class rows instead, a test row's plate-mates are worth about 0.05 log loss and 1.2 accuracy points, outside the control's spread in two of three folds. The keep itself stands: no split can hold the plates out, since plate and site together leave one connected component of 8,191 rows and purging the test plates leaves 201 to 542 training rows with 6 to 10 of the 27 classes empty. The curator's comment line of 2026-12-09 is left as written.

**Assessment (AI, 2026-12-15):** a per-row transform cannot align the two sequencing protocols, because the route is in which gene types the library captures, not in a per-sample scale: a total-RNA library puts 65% to 84% of a row's TPM on non-polyadenylated small RNAs against a median of 2.0%, so no rescaling of a row's values recovers the poly-A composition.

## Review

**Outcome:** added. The cancer type of a TCGA primary tumour (27 classes: we merged the colon and rectum projects into one colorectal class, issue 2, dropped the four types sequenced only at BCGSC, issue 1, and the glioblastomas, issue 7; the clear-cell and papillary kidney tumours of the 2011 50 bp runs are dropped too, issue 8) from its RNA-seq
expression: 7,840 patients x 58,314 genes, raw TPM from the GDC's per-sample STAR-Counts files (Data Release 46.0),
the task of Hoadley et al. (2018, Cell), folds that hold out whole tissue source sites, which are site-and-study batches whose institution trains for about 80% of test tumours, with the site of 71 of the 78 adrenocortical carcinomas always training (issues 3, 11 and 12), fallback log loss. The AI recommends shipping it. No
copy or shortcut was found; the scores are optimistic for a new laboratory, because plates and read layouts
follow the cancer type (issues 9 and 10, kept with a note and the `Class-dependent Recording` marker). Value: ROC AUC is near 1 for every model, but log loss still separates them (on the rebuilt site folds, repeats 0-2: linear 0.10 to 0.12, LightGBM 0.14 to 0.22; earlier, random forest 0.35 against 3.24 for the class frequencies). Quality: the source's quality flags drop the flagged tumour samples (407 files, issue 13), the 2,346 all-zero genes are dropped, and raw TPM ships. Three probe runs on all 58,383 genes did not finish (the hidden-group probe, the task
probe and the full leak probe); 2,000-gene stand-ins and the builder's own site, route and copy tests answer their
questions. Second round (2026-12-12): issues 11 to 15 decided by Andrej (11 B, 12 B, 13 B, 14 A, 15 B). Third round (2026-12-15): issues 16 and 17 open.

**Main points:** Keep the four classes sequenced only at BCGSC under a written exception, or ship the other 28 types (decide
with `sarcoma_methylation_classification` issue 2); confirm the colon and rectum merge, the patient split with its
stated optimism (decide with `treehouse_pediatric_tumor_type` issue 1; on `cns_tumor_methylation_classification` the panel made the same call, with no curator issue), and dropping both quality flags of the source. Recheck (2026-12-01, for Andrej): issues 5, 6 (`Selection Bias` for confirmed primaries standing in for metastases of unknown primary, the split's declared basis). Andrej's marks of 2026-12-02: issues 2, 4, 5 and 6 decided; issues 1 and 3 answered with measurements (the BCGSC route is recognised across tissues; a site split costs about 20% in log loss), both now recommended B. Andrej's marks of 2026-12-03: issue 3 decided (B, whole sites held out); issue 1 answered under the site split (the route's error pattern stays), then decided in conversation (B, the four BCGSC-only types dropped, 28 classes ship). From the check of the 28 types for class-dependent recording (2026-12-03), decided in chat on 2026-12-07: issue 7 c (the glioblastomas, on sequencing routes of their own that models use, dropped) and issue 8 c (the 453 clear-cell and 13 papillary kidney tumours of the 2011 50 bp runs dropped): 27 classes, 7,846 rows. Andrej's decisions of 2026-12-09 (chat): issue 8 c confirmed as built; issue 9 a (the single-end endometrial and colorectal tumours kept with a note) and issue 10 a (the plates and the lung squamous and breast 50 bp batches kept with a note), so the `Class-dependent Recording` marker stays for these recording marks. All first-round issues settled. Andrej's marks of 2026-12-12: issue 11 B (the site folds kept, their basis rewritten as site-and-study batches with the institution in training for about 80% of test tumours; the ground against `sarcoma` is the use case), issue 12 B (site OR always trains; rebuilt), issue 13 B (the flags per tumour sample, 7,840 rows), issue 14 A (no protocol line: the class-mix gain needs other test rows, which only a transductive method reads, and the benchmark forbids it), issue 15 B (TCGA-05-4245 kept, its scale noted). Third round (2026-12-15): two weighing calls, issue 16 (six further shipped rows sit on the same non-poly-A TPM scale as TCGA-05-4245, under UNC's ordinary centre code, so no field marks them: does issue 15's keep cover them) and issue 17 (the bile-duct class is 0.44% of the test rows and carries 6.0% to 11.6% of a fold's log loss, 33.4% in the worst fold, because one site holds half the class: state the share, or give that site the treatment site OR has).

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

11. **Does the site split stand against `sarcoma`'s random patients, and on which ground?**

    * **Problem:**
      - The split holds out tissue source site codes and the definition calls them hospitals the model has not seen, but a code is one institution's submissions to one TCGA study: the 618 shipped codes come from 191 institutions, and for 79 to 80% of a fold's test tumours the institution is in training, under another type.
      - `sarcoma`, cut from the same GDC collection, keeps random patients after measuring a site cost of about the same relative size (log loss +26% there for a random forest; +15% linear and +25% LightGBM here, with issue 12's option B), and neither record names the other.
      - What sets this record apart is the use case, a cancer of unknown primary from any hospital, while here each code holds one class because the classes are separate TCGA studies, so random patients would put a test tumour's submission batch into training with its label.
    * **Reopens:** issue 3, settled by Andrej on 2026-12-03 as option B (whole sites held out), and issue 6, settled by Andrej on 2026-12-02 as option b (the basis "a tumour from another hospital and laboratory"); the basis of issue 6 falls, the folds of issue 3 are the question.
    * **Background:**
      - The TCGA barcode's characters 6-7 (the tissue source site) name a submitting institution within one study; the GDC code table maps them to institutions, and 100 of the 191 institutions sent more than one type (6,487 of the 7,846 rows): Pittsburgh has 19 codes over 18 types, the International Genomics Consortium 22 codes over 21 types (devil's advocate).
      - "Each site sent one type" therefore holds by construction of the code, not as a fact about hospitals; in `sarcoma` (one study, TCGA-SARC) a code mixes subtypes, one site holding 101 of 201 rows.
      - The site is readable from the expression profile: among a test tumour's 5 nearest training tumours, 32% share its site against 1.7% by chance (task gamer).
    * **Effect on the task:** under the shipped folds a test tumour's submission batch is unseen, but its hospital usually is not, so the use case's "new hospital" stays partly untested; under random patients, the batch would train with its one label[^s11a].
    * **Experiments:** log loss (lower is better), the claim auditor's baselines (linear: log1p, 5,000 genes, PCA 200, logistic regression; LightGBM: 2,000 genes, 300 trees, untuned) on the shipped 7,846 rows; the second round's means over 9 splits (repeats 0-2), with the range:

      | Reading | Recorded | Second round | Source |
      |---|---|---|---|
      | linear, random patients | 0.193 (28 types) | 0.097 (0.083-0.120) | splits comment; mediator |
      | linear, site folds | 0.244 (28 types) | 0.112 (0.080-0.151), site OR always training | splits comment; mediator |
      | LightGBM, random patients | 0.143 (28 types) | 0.138 (0.104-0.184) | splits comment; mediator |
      | LightGBM, site folds | 0.299 (28 types) | 0.172 (0.086-0.275), site OR always training | splits comment; mediator |
      | site folds as built, linear (15 splits) / LightGBM (3 splits) | - | 0.112 (0.080-0.153) / 0.248 (0.128-0.437) | mediator |
      | institution folds, linear / LightGBM (classes absent from a training side left out) | - | 0.116, 0.106 / 0.169, 0.197; 0.39 to 0.61 with them counted in | devil's advocate |
      | colon against rectum, pair ROC AUC: random / code held out / institution held out (linear) | 0.58 (code held out, issue 2) | 0.856 / 0.453 / 0.709 | devil's advocate |
      | test tumours whose institution is in training | - | 79-80% of a fold | devil's advocate |
      | `sarcoma`, random forest: random patients / sites held out | 0.46 / 0.58 | - | `sarcoma`'s record (precedent checker) |

      The recorded 0.19 to 0.24 and 0.14 to 0.30 are on 28 types, and most of the LightGBM gap there is the adrenocortical folds of issue 12; the code held out at 0.453, below chance, shows the institution training under the other label, not an unseen batch.
    * **Consistency:** `cns_tumor_methylation_classification`, `sarcoma_methylation_classification` and `treehouse_pediatric_tumor_type` hold their sources out; `sarcoma`, on the same collection and with the same curator, keeps random patients[^s11b].
    * **Panel:** the devil's advocate found the code table and recommends B; the advocate concedes the basis but holds that the single-class codes, not the use case alone, set this record apart from `sarcoma`; the critic answers that after issue 12's option B a held-out code costs little (+0.015 linear, +0.034 LightGBM, ranges overlapping) and that the departure must rest on the use case; the mediator rules for the use case as the ground and the single-class codes as the mechanism.
    * **Reflection:** a question nobody asked: every round read the barcode field's name ("tissue source site") as a hospital, and nobody opened the GDC code table; the precedent check's distinguishing fact against `sarcoma` (one type per site) was the same artefact.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | A | Site folds, basis "unseen hospital" (implemented) | the folds and the text as now | no change | the basis is false for about 80% of test tumours; the departure from `sarcoma` is unnamed |
      | B | Keep the site folds, rewrite the basis | the `split` text, time basis, grouping and splits comment say: site-and-study batches are held out, the institution trains for about 80% of test tumours, so a new hospital stays partly untested; the ground is the use case, the mechanism the single-class codes; the issue-12 numbers quoted; a CC line naming `sarcoma` | true text; no rebuild beyond issue 12 | `sarcoma` stays random on a like-sized site cost |
      | C | B, and reopen `sarcoma`'s split in its own review | as B; a new issue in `sarcoma`'s record | one stance for the TCGA tumour-type tasks | `sarcoma` decided twice; its 201 rows over 32 sites, one at half the rows, may not fill site folds |
      | D | Random patients, as `sarcoma` | stratified folds over patients | matches the older precedent; every class trains in volume | each test tumour's submission batch trains with its one label; the use case's new hospital is not tested at all |
      | E | Hold out institutions | folds over the 191 institutions | tests the use case's new hospital | uveal melanoma, chromophobe kidney and adrenocortical leave a training side (log loss 0.39 to 0.61 counted in) |

      Effort: E needs fixed sets of institutions for the classes it empties and a rebuild[^s11c].

    * **Recommendation:** B: the use case (a cancer of unknown primary from any hospital) is what sets this record apart from `sarcoma`, and the single-class codes are why random patients would be optimistic here; C only if you read `sarcoma`'s use case as "any hospital" too. The site-fold numbers above assume issue 12's B. **Decision:** A, B, C, D or E?

    **Notes for the AI:**
    - B: rewrite `task_summary.split`, the `UnseenGroup` time basis text, `grouping`, `GROUP_COLUMN`'s docstring, the splits comment's title and the split decision table ("The split holds out whole hospital sites") as "a tissue source site is one institution's submissions to one TCGA study; held out are site-and-study batches; the institution is in training for about 80% of test tumours, so a new hospital stays partly untested"; drop "each site sent one type" as a fact about hospitals; quote the post-option-B numbers of the table (0.097 / 0.138 against 0.112 / 0.172, 9 splits, ranges overlapping) in place of the 28-type ones; name `sarcoma` and the ground (the use case) in the splits comment; a CC line; `dataset check`.
    - C: as B, plus a new issue in `sarcoma`'s `## Review` (sites held out, as here and in the methylation sets), with its own measurements.
    - D: `split_leaf` back to the random leaf with a `GroupBasis` naming the code and the institution, `site_group` dropped as group, folds 3 x 3 stratified by type; rewrite the split texts; rebuild, `dataset check`, the leak and task probes.
    - E: a group column from the GDC code table's institution; fixed sets for uveal melanoma, chromophobe kidney and adrenocortical; rebuild and probes.

    [^s11a]: **SPLIT-1** (Must): the split is the one that most closely mirrors the real-world application. **SPLIT-36** (Should): the split is decided by the tree walked from the collection type; for banked specimens profiled by a laboratory its first question is what the model meets in use, a new item of the kinds held or another site.
    [^s11b]: **Consistent judgement** (principles.md): a decision that departs from a precedent names the fact that sets the case apart. `sarcoma`: random by patient, the site holdout measured (+0.12 log loss) and declined (Lennart, 2026-10-22; Andrej, 2026-11-12, its issue 5 A, and 2026-11-18, its issue 7 A).
    [^s11c]: **L-PLACE.sets** (split tree, place step), for E: fixed sets of whole places, a fixed reference trains, for a class one place holds. **SPLIT-35** (Should), for D: when the use case holds out a group the split cannot hold out, the split is random with a group basis that names the group and the overlap left.

    **Note (AI, 2026-12-12):** `sarcoma` was reviewed in this round (its issue 8), which bears on this issue's comparison and on option C.
    * On institution folds (31 TSS codes merged to 29 institutions), 10 seeds, `sarcoma`'s site cost against random folds of the same size is +0.148 log loss (logistic regression) and +0.089 (random forest), but only +0.061 and +0.029 beyond random folds with the same class mix: most of its cost is Memorial Sloan Kettering holding 40 of its 50 dedifferentiated liposarcomas, not the site read from the features.
    * So the two costs are of similar size but not one mechanism: here each code holds one type, so a site fold removes types from training; in `sarcoma` the cost is mostly class mix. The "+26%, like-sized" comparison in this issue does not carry over as written.
    * Option C (reopen `sarcoma`'s split in its own review) is taken up: `sarcoma` issue 8 asks whether to keep random patients (recommended, with the use case narrowed to a reference centre) or hold out institutions. The two can be decided independently.

   **Andrej (2026-12-12, change):** Option B: Keep the site folds, rewrite the basis.

   **Resolved (2026-12-12, Andrej):** B, text only on the folds of issue 12's B. `task_summary.split`, the `UnseenGroup` time basis, `grouping`, `GROUP`'s docstring, the splits comment and the split decision table ("The split holds out whole tissue source sites (site-and-study batches)") now say: a tissue source site is one institution's submissions to one TCGA study (618 codes, 191 institutions), held out are site-and-study batches, and the institution trains for about 80% of test tumours, so a new hospital stays partly untested; "each site sent one type" is stated as following from the studies, not as a fact about hospitals. The splits comment names `sarcoma`: it keeps random patients (its issue 8 B, use case a reference centre typing its own patients) and its site cost is mostly class mix (Memorial Sloan Kettering holds 40 of its 50 dedifferentiated liposarcomas), while here the ground is the use case (a cancer of unknown primary from any hospital), with the single-class codes as the mechanism. Numbers measured again on the rebuilt 7,840 rows and the rebuilt site folds (repeats 0-2, 9 splits; log loss, mean and range), random patients against site folds: linear 0.091 (0.073-0.106) against 0.109 (0.098-0.121), LightGBM 0.135 (0.106-0.168) against 0.171 (0.135-0.218), ranges overlapping; they replace the 28-type 0.193 / 0.244 and 0.143 / 0.299. `fit_reason` corrected too (CUP-AI-Dx figures; stomach, oesophagus and ovary missing). `dataset check` 0 errors.

12. **Should site OR, which holds 71 of the 78 adrenocortical carcinomas, always train?**

    * **Problem:**
      - In the 20 of 60 splits that test site OR the adrenocortical class trains on 3 to 7 tumours, while a deployed model trains on all 78.
      - In those splits the adrenocortical rows carry 8 to 17% of the linear model's fold log loss and 17 to 59% of LightGBM's, and LightGBM's adrenocortical recall falls to 0.35 to 0.42, with liver and chromophobe kidney tumours called adrenocortical at full confidence.
      - The effect differs by model family, so these folds move the gap between families, not only the level.
    * **Reopens:** issue 3, settled by Andrej on 2026-12-03 as option B (whole sites held out); its Resolved line counts the 3 to 7 training tumours but does not weigh them.
    * **Background:** the other adrenocortical carcinomas come from 4 sites (PK 4, P6, OU and PA 1 each); no other class trains on fewer than 9 tumours in any split (bile duct 9 to 10), and chromophobe kidney trains on as few as 2 sites but at least 23 tumours (split auditor).
    * **Effect on the task:** a third of the splits partly score how a model calibrates one class from a handful of tumours, not how it transfers to a new hospital; untuned LightGBM pays for it far more than the linear model.
    * **Experiments:** the claim auditor's baselines; the share of the adrenocortical rows in a fold's log loss over the 20 splits that test site OR (split auditor):

      | Model | Training tumours of the class | Splits | Fold log loss | Without the adrenocortical rows | Their share of the loss | Their recall |
      |---|---|---|---|---|---|---|
      | linear | 3 | 5 | 0.124 | 0.108 | 15.0% (12.5-17.5) | 0.88 |
      | linear | 6-7 | 15 | 0.117 | 0.111 | 8.5% | 0.95 |
      | LightGBM | 3 | 5 | 0.411 | 0.274 | 34.8% (27-41) | 0.35 |
      | LightGBM | 6-7 | 15 | 0.283 | 0.196 | 33% (17-59) | 0.42 |

      The same splits with site OR's tumours moved to training (option B), log loss (mediator):

      | Split | Linear: as built / B | LightGBM: as built / B |
      |---|---|---|
      | repeat 0, fold 0 (6 training tumours as built) | 0.131 / 0.123 | 0.437 / 0.172 |
      | repeat 1, fold 1 (6) | 0.153 / 0.151 | not run |
      | repeat 2, fold 0 (3) | 0.116 / 0.102 | not run |

      Under B the class trains on 73 to 77 tumours and is tested on 1 to 5 per split (mediator, 9 splits).
    * **Consistency:** a class that one place holds is kept in training as a fixed reference in `cns_tumor_methylation_classification`, `sarcoma_methylation_classification` and `treehouse_pediatric_tumor_type`[^a12].
    * **Panel:** the split auditor found it and recommends B; the devil's advocate, the advocate, the critic and the mediator agree on B; the split auditor calls A acceptable if adrenocortical test volume weighs more, and C (site OR split by patient) brings the site batch back for one class.
    * **Reflection:** a weighing the numbers now tip: the check at issue 3 was "every class in every training side", not "enough tumours"; the count was written but not weighed.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | A | Site OR held out like any site (implemented) | folds as now; the splits comment adds the loss share per model family | adrenocortical tested on 71 to 75 tumours in a third of the splits | a third of the splits score few-shot calibration of one class; LightGBM's share 17 to 59% |
      | B | Site OR always trains | the fold draw keeps OR in training; adrenocortical tested on its 7 tumours from 4 other sites | every split trains the class as deployment would; follows the precedents | adrenocortical test rows fall to 1 to 5 per split |
      | C | Split site OR by patient | OR's tumours spread over the folds by patient | adrenocortical tested in volume | brings back the site batch for one class, the leak the site split removes |

    * **Recommendation:** B: every split then trains the class as a deployed model would, as the precedents do for a class one place holds; A if you weigh adrenocortical test volume higher. Under issue 11's D (random patients) or E (institutions) this issue falls away. **Decision:** A, B or C?

    **Notes for the AI:**
    - A: add the table's loss shares to the splits comment; no rebuild.
    - B: in the split, put site OR's rows into every training side (a fixed reference set) and draw the stratified group folds over the other sites; check at build that every split keeps adrenocortical on both sides (4 other sites, 7 tumours); update `split_leaf` if the leaf becomes the place-sets leaf, the splits comment and decision table; rebuild, `dataset check`, the leak and task probes; quote the new numbers in issue 11's rewrite.
    - C: give site OR's patients each a group of their own (as the leukaemia's site had); rewrite the splits comment; rebuild and probes.

    [^a12]: **TP-8** (Must): a short class in a multiclass task is a question about that class; `Too Small` applies when the short classes carry a large share of the score. **L-PLACE.sets** (split tree, place step): fixed sets of whole places, where a fixed reference trains, for a class one place holds.

   **Andrej (2026-12-12, change):** Option B: Site OR always trains.

   **Resolved (2026-12-12, Andrej):** B, implemented and rebuilt. `_make_splits` draws the protocol's grouped folds (one label per site, stratified on the type, 20 repeats x 3 folds, the repeats set by the 618 sites) over the 617 sites other than site OR and adds OR's 71 adrenocortical carcinomas to every training side (`REFERENCE_SITE`); at build it asserts that OR holds only that type, that no site is on both sides and that adrenocortical is on both sides of every split. On the 60 splits adrenocortical trains on 73 to 77 tumours and is tested on 1 to 5 (its 7 tumours from 4 other sites); 205 or 206 test sites and 2,109 to 3,188 test tumours a fold, every class on both sides; the bile-duct cancers train on as few as 7, the clear-cell kidney tumours on 28 to 53. `split_leaf` stays L-PLACE.groups: the data holds many sites and the folds are still drawn over them, with one site as a fixed reference, not fixed place sets. The check's `splits_rows_never_tested` warning (OR's 71 rows) is accepted in `accepted_check_warnings` with this decision. Splits comment, grouping, time basis and the decision table updated; `dataset check` 0 errors, 0 warnings beyond the accepted one; the task probe and the unfinished leak probe are in the Assessment of 2026-12-12.

13. **Apply the source's quality flags per tumour sample, so that the 6 flagged tumours that ship through a second aliquot leave?**

    * **Problem:**
      - The definition drops the flagged RNA aliquots and then takes another file of the patient, so 6 tumours whose sample the source flagged ship through a second, unflagged aliquot of the same tumour sample: 4 `Do_not_use` (a DCIS that is not invasive, a non-muscle-invasive bladder cancer, two prior malignancies) and 2 lung tumours the working group's pathology review could not call adenocarcinoma, which ship labelled so.
      - Issue 4 decided that both flags drop their tumours, so the shipped rows do not do what that decision says.
      - The change removes 6 rows (7,846 to 7,840) and moves no score measurably.
    * **Background:**
      - The six (column auditor): TCGA-A7-A0DC (breast, DCIS, ships as its FFPE pilot 01B), TCGA-BL-A0C8 (bladder, pT1), TCGA-44-6147 and TCGA-21-1070 (lung, prior malignancy; 21-1070 ships as its 2024 total-RNA re-sequencing), TCGA-44-2668 (NSCLC not otherwise specified) and TCGA-44-3918 (favouring large-cell neuroendocrine), the last two labelled lung adenocarcinoma.
      - The panel's proposal to also drop TCGA-GI-A2C8 (breast) does not hold as stated: its tumour aliquot is not flagged (`Do_not_use` False); the one `Do_not_use` of the patient is on its normal tissue aliquot ("not normal breast epithelial tissue"), and its patient-level note "Neoadjuvant therapy" is shared by 38 of the shipped patients, none flagged by the source (counted on the annotations file against the shipped rows, 2026-12-12).
    * **Effect on the task:** two lung tumours of unclear histology stay labelled adenocarcinoma in the hardest pair of the task (lung adenocarcinoma against squamous), and four tumours outside the studies' protocols ship; the effect on the scores is negligible (column auditor).
    * **Experiments:** counts on the shipped rows and the source's annotations:

      | Rows | Count | Rows after | Source |
      |---|---|---|---|
      | shipped now (flags per aliquot) | 7,846 | - | definition |
      | flagged tumour samples shipping through another aliquot | 6 | 7,840 | column auditor; devil's advocate |
      | shipped patients with a "Neoadjuvant therapy" patient note (none flagged by the source) | 38 | 7,802 with the 6 | annotations file, this issue |

    * **Consistency:** follows issue 4's decision (Andrej, 2026-12-02, A: the source's own list of bad rows)[^q13].
    * **Panel:** the column auditor found it; the devil's advocate added TCGA-GI-A2C8 for its patient-level note; the advocate and the critic call it a repair of issue 4; the mediator lists it as a change needing no decision, raised here because it changes the rows.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | A | Flags per aliquot (implemented) | as now | no rebuild | 6 tumours the source excluded ship, 2 of them under a label the source's review rejected |
      | B | Flags per tumour sample | a file leaves when its first 15 barcode characters match a flagged aliquot: 6 rows, 7,846 to 7,840 | does what issue 4 decided; labels the source trusted | 6 fewer rows |
      | C | B, and drop TCGA-GI-A2C8 | 7 rows, to 7,839 | the panel's proposal | its tumour carries no flag; the same patient note stays on 37 other shipped patients |
      | D | B, and drop every patient with a "Neoadjuvant therapy" note | 44 rows, to 7,802 | follows TCGA's criterion of untreated primaries, consistently | goes beyond the source's flags; 38 patients the source kept |

      Effort: B, C and D rebuild the table and move the counts in `task_summary`, the notes and the decision table.

    * **Recommendation:** B: it applies issue 4's decision as decided, on the source's own flags; C picks one of 38 alike patients on a flag that belongs to its normal tissue, and D goes past the source's list. **Decision:** A, B, C or D?

    **Notes for the AI:**
    - B: in `flagged_aliquots` (or where it is applied), key the flags by tumour sample (barcode characters 1-15) for every flagged RNA-seq aliquot of a tumour sample, before `one_file_per_patient` picks a file; update the counts in `task_summary.row`, the rows bullet of the curation notes and the decision table (404 flagged files, now 6 more rows); a CC line; rebuild, `dataset check`, the task probe.
    - C: as B, plus TCGA-GI-A2C8 by patient, with the reason in the notes.
    - D: as B, plus every patient whose `patient_annotation` starts with "Notification:Neoadjuvant therapy", counted in the notes.

    [^q13]: **CLEAN-1** (Should): clean to the state an expert would ship, adopting the data owners' published list of bad rows. Issue 4 (Andrej, 2026-12-02, A): both quality flags of the source stay dropped.

   **Andrej (2026-12-12, change):** Option B: Flags per tumour sample.

   **Resolved (2026-12-12, Andrej):** B, implemented. In `dataset.py` a flag on one RNA-seq aliquot now drops every primary-tumour file of the same tumour sample (barcode characters 1-15, `flag_of_sample`) before one file per patient is picked; only the gene expression rows of the annotations count (`RNASeqV2`), since keyed by sample the miRNA-seq rows' own flags (library duplicates, miRNA QC) would have dropped 37 more shipped tumours (43 in all). Exactly the six leave: TCGA-A7-A0DC, TCGA-BL-A0C8, TCGA-44-6147, TCGA-21-1070, TCGA-44-2668 and TCGA-44-3918; 7,846 to 7,840 rows, 618 sites, 27 classes (breast 1,083, lung adenocarcinoma 459, lung squamous 486, bladder 395). The decision table moves to 182 `Do_not_use` and 225 pathology files (407; 404 before), 9,725 patients after one file per patient: the 7 ovarian files that a miRNA-seq QC flag on the same aliquot barcode had dropped are back among the BCGSC rows, which do not ship (1,135 BCGSC tumours dropped, ovarian 423). `task_summary.row`, the rows bullets and the running counts of the curation notes updated; `dataset check` 0 errors.

14. **Add the protocol line for a model that reads the class mix of the test fold?**

    * **Problem:**
      - Each held-out site holds one type, so a test fold's class mix differs strongly from training, and a participant who re-estimates that mix from the test rows' own predictions and reweights them lowers log loss from 0.102 to 0.092 (better on 11 of 12 splits).
      - A deployed test types one tumour at a time and has no other test rows to read, so the gain does not exist in use.
      - The definition carries no `Potential leak, kept on purpose:` note or protocol line for it, while the rule asks for one when a model can read other test rows[^l14].
    * **Background:** the participant's method is the EM re-estimate of class priors of Saerens et al.: it recovers the test fold's class mix (L1 distance 0.022 from the true mix, against 0.49 for the training mix), and reweighting with the true mix gives 0.091 (task gamer).
    * **Effect on the task:** none on the honest score; a method that reads the whole test fold would score about 9% better than it would in use.
    * **Experiments:** the task gamer's honest model (logistic regression on log1p TPM, the 5,000 genes of highest training variance, standardised, C=0.01), repeats 0-3 (12 of the 60 splits):

      | Model | Log loss, mean (lower is better) | Source |
      |---|---|---|
      | honest | 0.1018 | task gamer |
      | with the test fold's class mix re-estimated | 0.0923 (gain 0.0095 per split, -0.0005 to 0.0265) | task gamer |
      | with the true test class mix | 0.0906 | task gamer |

    * **Consistency:** `medical_facility_operational_data` and `spanish_motor_insurance_coverage_level_2022_2024` carry the line for a model that reads other test rows, and `alfa_bank_credit_history_default` gained it (2026-12-04, its issue 9 B); on `cns_tumor_methylation_classification` the same class-mix gain (0.117 to 0.108) was found on its earlier class-stratified folds, and its line was dropped (its issue 7 b, Andrej, 2026-12-09) because on its held-out centre sets neither rescaling to the training shares nor an EM re-estimate of the test mix pays (log loss 0.632 to 1.773 and 2.182); here the site folds keep the gain[^l14].
    * **Panel:** the task gamer found it; the advocate and, in rebuttal, the critic propose the protocol line with the data unchanged; the mediator agrees.
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | A | No line (implemented) | as now | nothing to write | a measured gain from reading the test fold stays unnamed |
      | B | The protocol line | a `Potential leak, kept on purpose:` bullet in the curation notes and a `Protocol:` sentence in the splits comment: each test row is predicted from the training rows and its own features only; no statistic over other test rows (the class mix included) | as the precedents; text only; names the measured 9% | none beyond the sentence |

    * **Recommendation:** B: the gain is measured, does not exist in use, and the precedents name it with the same line. **Decision:** A or B?

    **Notes for the AI:** on B, add to `curation_comments` "Potential leak, kept on purpose (an evaluation leak): every held-out site holds one type, so a test fold's class mix differs from training; re-estimating it from the test rows' predictions (EM, Saerens et al.) and reweighting lowers a linear model's log loss from 0.102 to 0.092 (12 of 60 splits). Each test row is predicted from the training rows and its own features only; no feature or model step may use other test rows, and a method that does is called out and not benchmarked.", and a `Protocol:` sentence with the same rule at the end of `splits_comment`; a CC line; `dataset check`. On A, nothing changes.

    [^l14]: **LEAK-9** (Should; amended 2026-11-05): an evaluation-level leak, where a model can read other test rows, is fixed by a protocol line the benchmark checks, not in the data; a method that learns from the test block is called out and not benchmarked. Its cases: `medical_facility_operational_data` (queue fields), `spanish_motor_insurance_coverage_level_2022_2024` (a policy's other years), `loan_default_prediction_imperial_college`.

   **Andrej (2026-12-12, ok):** This would only make a difference with transductive learning and shouldn't appear here, you made a mistake.

   **Resolved (2026-12-12, Andrej):** A, no change: no line, no note, nothing in `dataset.py`. The class-mix gain needs other test rows (a statistic over the test fold), which only a transductive method reads, and the benchmark forbids that, so it is no leak and should not have been raised as an issue.

15. **Drop TCGA-05-4245, the one lung adenocarcinoma from a total-RNA library, or keep it with its scale noted?**

    * **Problem:**
      - TCGA-05-4245 was sequenced only in the 2024 total-RNA re-sequencing (a Ribo-Zero library), so small non-coding RNAs take half of its TPM and every protein-coding gene reads about 2.6 times lower than in the poly-A rows of its class.
      - Once issue 13's option B removes TCGA-21-1070, it is the only shipped row of that route; the glioblastomas left the task for the same route, but as a whole class that models recognised.
      - The column auditor and the critic recommend dropping it, the advocate and the mediator keeping it with a note; the definition keeps it with no note on the scale.
    * **Effect on the task:** none on the scores (one row of 462 lung adenocarcinomas, column auditor); a model sees one lung tumour off its class's scale on every gene.
    * **Experiments:** share of the row's TPM by gene type (column auditor):

      | Rows | Small non-coding RNAs (misc_RNA) | Protein-coding genes |
      |---|---|---|
      | TCGA-05-4245 (total RNA) | 52% | 36% |
      | poly-A rows | 0.06% | 93% |

    * **Consistency:** the glioblastomas were dropped for their route (issue 7, a whole class models used); single rows of a route were not judged before[^r15].
    * **Panel:** for a drop, the row is off its class's scale and the route made a class leave before (column auditor, critic); for a keep, one row cannot carry a class, its measurement is correct for its protocol, and ribosomal-depletion libraries are common in clinical FFPE work, so it is nearer the use case (advocate, mediator).
    * **Options:**

      | | Option | What it does | Pro | Con |
      |---|---|---|---|---|
      | A | Keep, no note (implemented) | as now | no rebuild | the off-scale row is unexplained |
      | B | Keep, scale noted | a sentence in the curation notes (misc_RNA 52% of TPM, protein-coding about 2.6 times low) | true text; keeps a clinical-style library | one row off its class's scale |
      | C | Drop the row | 7,840 to 7,839 with issue 13 B | every shipped row on poly-A libraries | one correct row lost |

      Effort: C rebuilds the table and moves the row counts.

    * **Recommendation:** B: one row cannot give a class away and its label is not in doubt; C if you want every row on one library type. **Decision:** A, B or C?

    **Notes for the AI:** B: add the sentence to the route bullet of `curation_comments` (the "2 lung tumours of the 2024 total-RNA re-sequencing" clause), a CC line, `dataset check`. C: drop TCGA-05-4245 by barcode in the row filter with the reason in the notes; update the counts in `task_summary.row`, the notes and the decision table; rebuild, `dataset check`.

    [^r15]: **LEAK-39** (Must): rows of a separate recording route are dropped when models recognise them; a route that follows the classes is judged by the shortcut models take from it, and a small shortcut is the curator's call. **CLEAN-1** (Should): clean to the state an expert would ship.

   **Andrej (2026-12-12, change):** Option B: Keep, scale noted.

   **Resolved (2026-12-12, Andrej):** B, text only. The route bullet of the curation notes now names TCGA-05-4245 as the one shipped row of the 2024 total-RNA re-sequencing (TCGA-21-1070 left with issue 13) and its scale: misc_RNA 52% of its TPM (0.06% in the poly-A rows), protein-coding genes 36% (93%), so about 2.6 times lower than in its class; kept, one row of 459 lung adenocarcinomas. No row change; `dataset check` 0 errors.


16. **Does issue 15's keep cover the six other shipped rows on a non-poly-A TPM scale?**

   * **Problem:**
     - Seven shipped rows carry 65% to 84% of their TPM on non-polyadenylated small RNAs against a median of 2.0% over the 7,840 rows, and the route bullet and issue 15 name one of them.
     - Six of the seven carry UNC's ordinary centre code 07, not the 2024 re-sequencing code, so no field in the pipeline marks them and only the values show the scale.
     - TCGA-05-4245, the row the decision was taken on, is the fifth of the seven by that share.
   * **Reopens:** issue 15, settled on 2026-12-12 as option B (keep TCGA-05-4245, its scale noted).
   * **Background:** the seven are five breast carcinomas among 1,083 and two lung adenocarcinomas among 459, on six plates and five sites. The figures issue 15 was given (misc_RNA 52%, protein-coding 36%, about 2.6 times lower than its class) are the mean of TCGA-05-4245 and TCGA-21-1070, the second total-RNA row, which issue 13 dropped in the same round; TCGA-05-4245 alone is misc_RNA 68.4% and protein-coding about a quarter, about 3.5 times lower than its class.
   * **Effect on the task:** none measured. The rows sit in two classes of 1,083 and 459 on six plates and five sites, so they cannot carry a class; what they do is make the shipped sentence untrue.
   * **Experiments:** share of each row's TPM by gene family, measured over every shipped row.

     | Row | Class | Centre | Non-polyA small RNAs | misc_RNA | Protein-coding |
     |---|---|---|---|---|---|
     | TCGA-AC-A3OD | breast | 07 | 83.9% | 46.9% | 13.8% |
     | TCGA-A7-A13G | breast | 07 | 78.0% | 44.3% | 19.3% |
     | TCGA-AC-A2QH | breast | 07 | 77.3% | 46.9% | 20.1% |
     | TCGA-A7-A26F | breast | 07 | 76.5% | 52.6% | 20.3% |
     | TCGA-05-4245 | lung adenocarcinoma | 41 | 72.2% | 68.4% | about 25% |
     | TCGA-A7-A26I | breast | 07 | 71.6% | 40.4% | 25.7% |
     | TCGA-44-3917 | lung adenocarcinoma | 07 | 65.3% | 55.1% | 26.6% |
     | all 7,840 shipped rows | | | 2.0% (median) | | |

   * **Consistency:** `treehouse_pediatric_tumor_type` keeps 460 ribo-depletion-like rows with the shortcut's size written into its notes (its issue 11, b, 2026-12-12), which is the same remedy on a far larger set of rows[^i16-prec].
   * **Panel:** the column auditor measured the seven and recommends extending the keep; the advocate and the critic both recommend extending it, and no agent asks for a drop.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep all seven rows (implemented) | no row changes; the route bullet is extended to name the seven rows, their share of TPM and that no field marks six of them | the precedent is exact; seven rows across classes of 1,083 and 459 cannot carry a class; the labels are not in doubt; no score effect was measured | the shipped table holds seven rows on the scale its own text calls the exception |
     | b | Drop all seven | 7,840 to 7,833 rows and a rebuild | every shipped row on a poly-A library | seven correct rows and their patients lost for no measured gain; overturns issue 15 eleven days after it was taken; the six were never shown to be a route |

     Effort: b rebuilds the table and moves every row count in the definition, the README and the record.

   * **Recommendation:** a, the reading that follows issue 15 on rows of the same kind. **Decision:** a or b?

   **Notes for the AI:** on a, extend the route bullet of `curation_comments`, after the sentence that gives TCGA-05-4245's own figures (corrected 2026-12-15, no decision), to name the six others: five breast carcinomas and one more lung adenocarcinoma, all under UNC's ordinary centre code 07, the seven carrying 65% to 84% of their TPM on non-polyadenylated small RNAs against a median of 2.0% over the shipped rows and sitting on six plates and five sites; close with all seven kept, as seven rows across classes of 1,083 and 459 cannot carry a class and their labels are not in doubt (curator's decisions, 2026-12-12 and 2026-12-15). Then run `dataset check`. On b, drop the seven barcodes in the row filter with the reason in the notes, update `task_summary.row`, the route bullet, the decision tables and every row count, rebuild and run `dataset check`; issue 15 then carries a dated turn saying its decision was overtaken.

   [^i16-prec]: **LEAK-39** (Must): rows of a separate recording route are dropped when models recognise them; a route that follows the classes is judged by the shortcut models take from it, and a small shortcut is the curator's call per dataset (amended 2026-12-09). **CLEAN-1** (Should): clean to the state an expert would ship.

   **Andrej (2026-12-16, ok):** as implemented, option a.

   **Resolved (2026-12-16, Andrej):** a: all seven rows stay, and the read-layout bullet now names the six that issue 15 did not — five breast carcinomas (TCGA-AC-A3OD, TCGA-A7-A13G, TCGA-AC-A2QH, TCGA-A7-A26F, TCGA-A7-A26I) and one more lung adenocarcinoma (TCGA-44-3917) — with the fact that no field marks them, since they carry UNC's ordinary centre code 07 rather than the 2024 re-sequencing code; the seven hold 65% to 84% of their TPM on non-polyadenylated small RNAs against a median of 2.0% over the 7,840 shipped rows and sit on six plates and five sites. Seven rows in classes of 1,083 and 459 cannot carry a class and their labels are not in doubt. No row, column, split or metric change.

17. **State the bile-duct class's share of the fold loss, or give its largest site the treatment site OR has?**

   * **Problem:**
     - Cholangiocarcinoma is 0.44% of the test rows and carries 6.0% of a linear model's fold log loss, 11.6% of LightGBM's and 33.4% of LightGBM's in the worst fold.
     - Site W5 holds 17 of the class's 34 tumours, so the folds that hold W5 out leave 10 training rows against 24 test rows and LightGBM's accuracy on them falls to 0.33-0.38.
     - The shipped text counts the class ("the bile-duct cancers train on as few as 7") and states no share, while issue 12 weighed exactly this quantity for the adrenocortical class and acted on it.
   * **Background:** the nine smallest classes together are 6.9% of the test rows and carry 21.3% of a linear model's fold loss (25.9% in the worst fold) and 34.6% of LightGBM's (61.1% in the worst fold); flooring the predicted probabilities at 1e-4, as a submission would, moves those shares by about half a point, so they are not an artefact of the unfloored metric.
   * **Effect on the task:** the mean a leaderboard reports is barely touched (the worst fold is 2 of 9 linear and 2 of 6 LightGBM folds, and the shipped score is the mean over 60 splits), but a tenth to a third of a fold's loss can rest on 24 tumours of one class.
   * **Experiments:** cholangiocarcinoma's share of a fold's log loss by design, from per-row losses (linear: 9 shipped splits, random patients 3 seeds, institutions 2 seeds; LightGBM: 6 shipped splits, random patients 2 seeds).

     | Design | Mean share of the fold loss | Worst fold | Class accuracy |
     |---|---|---|---|
     | linear, random patients | 6.1 to 6.3% | 8.6 to 9.5% | 0.71 to 0.79 |
     | linear, shipped site folds | 6.0% | 14.9% | 0.637 |
     | linear, institutions held out | 5.2 to 6.9% | 8.4 to 15.0% | 0.71 to 0.74 |
     | LightGBM, random patients | 7.7 to 9.3% | 9.2 to 10.8% | 0.53 to 0.59 |
     | LightGBM, shipped site folds | 11.6% | 33.4% | 0.412 |

     and the class against its training volume on the shipped folds (LightGBM, 15 scored folds):

     | Training rows | Test rows | Class log loss | Class accuracy | Share of the fold loss |
     |---|---|---|---|---|
     | 30 to 31 | 3 to 4 | 1.5 to 1.8 | 0.50 to 0.67 | 1.0 to 2.0% |
     | 27 to 28 | 6 to 7 | 3.4 to 4.3 | 0.33 to 0.71 | 5.2 to 6.0% |
     | 10 | 24 | 4.9 to 6.0 | 0.33 to 0.38 | 22.1 to 33.4% |

   * **Consistency:** the kept cases of the short-class rule run from 4.8% to 25% of a tree's loss (forensic_glass, ljubljana_primary_tumor, sarcoma, mic, micro_mass), the one retirement had 8 rows in the whole dataset and 2 test rows over all its windows, and this class has more rows and more test units a fold than every kept case[^i17-tp8]; issue 12 took option B for adrenocortical, whose site held 91% of the class against W5's 50%.
   * **Panel:** the split auditor found the share and asks for it in the splits comment as issue 12 did; the advocate's random-patient control shows the level is the class, not the split, and the critic, which had asked for the W5 device, withdrew it on that control. Both argue against `Too Small`.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep the folds and the splits comment as they are (implemented) | nothing | nothing to write | the share of the score that one 34-row class carries is not stated anywhere |
     | b | State the shares with the random-patient control in the splits comment | text only; no row, fold or metric changes | the reader sees what the class costs and that the split adds dispersion, not level; the same remedy issue 12 used for adrenocortical | the class still carries up to a third of the worst fold's loss |
     | c | Site W5 always trains, as site OR does | one line in the split code and a rebuild; the class trains on 17 and is tested on its other 17 | the class trains as a deployed model would; the worst fold's share falls | halves the class's scored rows, 34 to 17 (680 to 340 scored instances over the 60 splits); widens the accepted never-tested warning from 71 to 88 rows; stretches issue 12's device from a site holding 91% of a class to one holding 50% |
     | d | Retire the dataset as `Too Small` | the dataset leaves | none found | the class has more rows and more test units a fold than every kept precedent; it is present on both sides of all 60 splits; it would overturn four kept cases at once |

     Effort: c needs a rebuild of the splits and a re-run of the probes.

   * **Recommendation:** b. The cost is measured, the control shows the split is not its cause, and the text is the mildest remedy that puts the number in front of a reader. **Decision:** a, b, c or d?

   **Notes for the AI:** on b, add to `splits_comment`, after the sentence that names the bile-duct training rows: the 34 bile-duct cancers are 0.44% of the test rows and carry 6.0% of a linear model's fold log loss and 11.6% of LightGBM's, 33.4% in the worst fold, which is one of the two folds in six that hold out site W5 (17 of the 34, leaving 10 training rows against 24 test rows); under random patients the same class carries 6.1 to 6.3% (linear) and 7.7 to 9.3% (LightGBM), so the site folds concentrate the cost into those folds rather than creating it; and the nine smallest classes together are 6.9% of the test rows and carry 21.3% of a linear model's fold loss and 34.6% of LightGBM's. Then a CC line and `dataset check`. On c, add site W5 to the fixed-reference set beside `REFERENCE_SITE` in `_make_splits`, rebuild, re-run `dataset check` (the `splits_rows_never_tested` acceptance text then names 88 rows), re-run the task probe, and restate every bile-duct count in `splits_comment`, the grouping text and the decision tables. On d, the record's verdict changes and the folder is removed; nothing in the definition is edited first.

   [^i17-tp8]: **TP-8** (Must; narrows TP-5): a short class in a multiclass task is a question about that class, not about the task; `Too Small` applies when the short classes carry a large share of the score (a benchmark case at 51-54% of a window's log loss) or a test fold holds only a handful of units in all; a rare class of the source's own labels whose rows carry about their share of the loss stays (a kept case at 0.7% of the test rows and 4.8% of a random forest's log loss). **SPLIT-1** (Must): the split mirrors the application.

   **Andrej (2026-12-16, change):** Option b: State the shares with the random-patient control in the splits comment.

   **Resolved (2026-12-16, Andrej):** change, b, text only: the splits comment now says what the bile-duct class costs — 0.44% of the test rows carrying 6.0% of a linear model's fold log loss and 11.6% of LightGBM's, up to 14.9% and 33.4% in the folds that hold out site W5 (17 of the 34 tumours, leaving 10 training rows against 24 test rows, class accuracy 0.33 to 0.38 there against 0.50 to 0.71 where the class trains on 27 to 31) — with the random-patient control (6.1 to 6.3% linear, 7.7 to 9.3% LightGBM, worst fold 8.6 to 10.8%), which shows the site split concentrates the cost rather than creating it, and the nine smallest classes' 6.9% of the test rows carrying 21.3% and 34.6% of a fold's loss, moved by about half a point when the probabilities are floored at 1e-4. W5 is held out like any other site, unlike site OR. No row, fold or metric change.

**Review panel:** ship after changes (third-round mediator, 2026-12-15). Third round: no agent found a leak and no agent proposes a different split; one code line, one record field, one data source and the page facts measured before the second round's drops are corrected, and two weighing calls go to the curator (issues 16 and 17). The task gamer's two largest gains read other test rows: the membership signatures of the 60 splits rebuild all 618 sites exactly, every site holds one class, 98.08% of test rows have a same-site sibling in their own test fold, and pooling an honest model's probabilities inside the recovered sites takes the log loss from 0.1416 to 0.0086, while caching each row's label across the 60 splits scores 0.0000; the benchmark's protocol reads only a split's training rows and each test row's own features, so both are outside it, and the ruling of 2026-12-12 on the same kind of channel (no line, no note, nothing in the definition) is recorded here against the larger measurement rather than raised again. ship after changes (second-round mediator, 2026-12-12). Second round: decisions 1, 2, 4, 5 and 7 to 10 stand (issue 2 on the source and the use case, not on the site AUC; issue 5's marker on the row selection, its CUP-AI-Dx figure misquoted); issue 6's basis "a tumour from another hospital and laboratory" falls, since the 618 site codes come from 191 institutions (issue 11, with the ground against `sarcoma`); the adrenocortical folds of issue 3 reopened (issue 12); the quality flags reach 6 tumours only per aliquot (issue 13); the task gamer's one gain, the test fold's class mix, has no protocol line (issue 14); the 45 bp clear-cell and 49 bp lung adenocarcinoma rows tested, and models do not use their read length; TCGA-05-4245, the one total-RNA row, kept by the mediator against the column auditor and the critic (issue 15); text fixes otherwise. ship after changes (mediator). Full panel; the rebuttal round was skipped because the advocate's and the critic's briefs converged. Claim audit: no validity claim refuted; the plate batch measured (as strong as the site batch) and two counts corrected. Column audit: no column leak; the route lives in the non-polyadenylated gene types (noted). Split audit: right with notes (patient split, optimism stated). Task gamer: no exploit beats noise. Blind review: would benchmark; asks for fewer genes and a log, kept raw by the lossless rule. Applied with no decision: the plate sentence, GDC Data Release 46.0 and Hoadley et al. 2018 cited, the primary-only filter, 284 glioblastomas, the route note, the top-1/top-3 note, raw TPM kept; the colon and rectum merge (issue 2) implemented. Not finished: the hidden-group, task and full-width leak probes. Disputed and handed over: the four BCGSC classes (issue 1). The builder's draft, which the advocate, critic, split audit, column audit and precedent check answer, numbered the issues differently: its issue 2 (site split) is issue 3 here, and its issue 3 (colon and rectum) is issue 2 here. The mediator's 'about 1,400 rows' for the BCGSC classes is 1,123 (173 + 388 + 411 + 151, dataset.py).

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

<details><summary>Second round 2026-12-12: Mediator</summary>

**Judgment record**

```text
Verdict: ship after changes.
Validity: LEAK-39 holds (BCGSC types, glioblastomas, kidney 50 bp out; 45/49 bp rows tested, no model use shown);
  SPLIT-1 holds with the site-study batch as the unit, but the declared basis "unseen hospital" falls (text);
  TP-8/L-PLACE.sets: adrenocortical trains on 3-7 rows in 20 of 60 splits (issue 12); LEAK-9 protocol line missing.
Value: real task; log loss spreads models 0.10-0.25 while macro AUC is 0.997-0.999.
Quality: CLEAN-1 flags applied per aliquot, 6 flagged tumours ship (repair); PROV-16 CUP-AI-Dx figure misquoted (text).
Weighed: size +, source +, use-case fit - (selected primaries, common CUP origins missing; Selection Bias stays).
For the curator: issue 11 (ground of the site split against `sarcoma`), issue 12 (site OR always trains).
```

**Disputed facts, settled**

**(1) What the departure from `sarcoma` rests on, and which numbers to quote**

Measured, 9 splits each (repeats 0-2), same rows and models:

| Folds | Linear log loss, mean (range) | LightGBM log loss, mean (range) |
|---|---|---|
| random patients (stratified 3-fold, seeds 0-2) | 0.097 (0.083-0.120) | 0.138 (0.104-0.184) |
| shipped site folds, option B (site OR's test rows moved to training) | 0.112 (0.080-0.151) | 0.172 (0.086-0.275) |
| shipped site folds as built (linear: repeats 0-4, 15 splits) | 0.112 (0.080-0.153) | 0.248 (0.128-0.437; 3 splits, r0f0 with OR in test 0.437) |

Recorded in the splits comment (28-type table): linear 0.193 -> 0.244, LightGBM 0.143 -> 0.299. Critic's figure
"LightGBM 0.130-0.217 after B" is from 6 OR-in-test splits only (split auditor).

Ruling:

- The critic is right on the size: once adrenocortical starvation is removed (B), holding out the code costs about
  +0.015 (linear, +15%) and +0.034 (LightGBM, +25%), with ranges that overlap the random folds. The 0.13 -> 0.24
  figure is mostly the adrenocortical folds and must not be quoted as the batch the grouping removes.
- The advocate is right on the structure: every code is single-class here because the classes are separate TCGA
  studies, so under random patients a test tumour's submission batch trains with its one label; in `sarcoma` (one
  study) a code mixes subtypes. The site is readable from expression (task gamer: nearest-5 same-site share 32% vs
  1.7% chance).
- But the measured cost of that proxy is not of another kind than `sarcoma`'s own (+0.12 log loss for a random forest,
  0.46 -> 0.58, about +26%). The structural fact explains why a gap exists; it does not by itself set the cases
  apart. What does is the use case: a CUP biopsy from any hospital here, against "a lab types the tumours of new
  patients" in `sarcoma`. So the departure rests primarily on the use case, with the single-class codes as the
  mechanism that makes random patients optimistic. Whether that is enough against `sarcoma` is issue 11.
- Quote: random 0.097 / 0.138 against site folds with OR training 0.112 / 0.172 (means of 9 splits, ranges overlap).
  Colon/rectum: 0.856 random, 0.709 institution held out, 0.453 code held out (the institution trains under the other
  label; evidence that the code does not hold out the hospital, not that the batch is unseen).

**(2) TCGA-05-4245 (total-RNA lung adenocarcinoma, protein-coding genes about 2.6 times low)**

Keep, with the scale in the notes. Text fix, not an issue.

- LEAK-39 removes a route when models use it to carry a class; one row of 462 cannot, and the glioblastoma precedent
  was a whole class on the route.
- CLEAN-1 fixes recording errors; this is a correct measurement under another library protocol, label not in doubt.
- Ribosomal-depletion libraries are common in clinical (FFPE) RNA-seq, so a row on that scale is nearer the use case,
  not farther.
- Score effect: none (column auditor). The second curator could drop it, but nothing turns on it; below the bar.

**(3) 45 bp clear-cell (7) and 49 bp lung adenocarcinoma (12) rows**

Cheap test first (per-row predictions; repeat-0 cross-check from the claim auditor's predictions):

| Rows | Folds, model | Route rows wrong | Rest of the class wrong | p_true mean route / rest |
|---|---|---|---|---|
| KIRC 45 bp (7) | shipped, linear, repeats 0-4 | 0 / 35 | 34 / 275 (12.4%) | 0.969 / 0.865 |
| KIRC 45 bp | shipped, LightGBM, repeat 0 | 0 / 7 | 14 / 55 (25.5%) | 0.951 / 0.740 |
| KIRC 45 bp | random, linear / LightGBM | 0 / 21, 2 / 21 | 11.5%, 18.8% | 0.975 / 0.862, 0.871 / 0.814 |
| LUAD 49 bp (12) | shipped, linear, repeats 0-4 | 3 / 60 (5.0%) | 119 / 2,250 (5.3%) | 0.930 / 0.930 |
| LUAD 49 bp | shipped, LightGBM, repeat 0 | 0 / 12 | 15 / 450 (3.3%) | 0.998 / 0.965 |

Route signature within the class (5-fold CV AUC, route rows against the rest, PCA 50 of 5,000 genes; placebo = 50 random
row sets of the same size):

| Rows | AUC | Placebo median / max | Placebos as far |
|---|---|---|---|
| KIRC 45 bp (all plate 1420, sites A3/B0/B8/BP) | 0.79 | 0.46 / 0.80 | 1 of 50 |
| LUAD 49 bp (plates 0946/1206/1858, 6 sites) | 0.71 | 0.46 / 0.65 | 0 of 50 |

Ruling: not an issue. The issue-8 harm was cross-class (a route shared with papillary pulled rows to the wrong class).
Here each read length sits in one class only, so the only possible effect is that its own rows are easier. The 49 bp
rows err at their class's rate. The 45 bp rows err less (0 of 7 rows ever wrong), but with 7 rows on one plate this is
within chance (0.876^7 = 0.40 per-row) and the signature is not beyond its placebo. Issue 8 already kept the 7 rows
knowingly (its options table: "62 stay, at 48 bp and 45 bp"). Add one sentence each next to the 50 bp paragraph with
these numbers.

**Per decision**

| # | Decision | Ruling | One line |
|---|---|---|---|
| 1 | Drop the 4 BCGSC-only types | stands | DA re-ran the centre test: AUC 1.000 in 4 designs, placebo max 0.91. |
| 2 | Merge colon + rectum | stands | Ground is USE-5 and the source's COADREAD; the "0.58 site" evidence was misread (text). |
| 3 | Group by tissue source site | reopen | Issue 12 (adrenocortical folds) and issue 11 (ground against `sarcoma`). |
| 4 | Drop both QC flags | stands | Implementation keyed by aliquot lets 6 tumours through; repair now. |
| 5 | `Selection Bias` | stands | Rests on the row selection; the CUP-AI-Dx figure falls (text). |
| 6 | Basis "tumour from another hospital and laboratory" | falls | 191 institutions behind 618 codes; the institution trains for 79-80% of test rows. In issue 11. |
| 7 | Drop the glioblastomas | stands | Not re-run; recorded design has placebo and model use. |
| 8 | Drop kidney 50 bp runs | stands | 45/49 bp test above finds no model use. |
| 9 | Keep single-end endometrial/colorectal | stands | Single-end rows err 0-1.6% vs 2.5-5.4% (claim auditor). |
| 10 | Keep plates, other 50 bp batches | stands | Not re-run; +0.016 recorded. |
| - | `log_loss`, raw TPM | stand | Spread 0.10-0.25 against macro AUC 0.997-0.999. |

**Changes to make now (no decision)**

1. Apply `flagged_aliquots` per tumour sample (barcode 1-15) and per patient for patient-level reasons: 6 tumours out
   (TCGA-A7-A0DC, -BL-A0C8, -44-6147, -21-1070, -44-2668, -44-3918), plus TCGA-GI-A2C8 if its patient-level note
   counts; counts in `task_summary`, notes and decision table follow (CLEAN-1; issue 4's own decision).
2. `fit_reason` and the 2026-12-02 Assessment: CUP-AI-Dx is ~99% CV and 96.7% on 394 TCGA metastases, 87.0% / 72.5% on
   23 / 69 clinical FFPE samples; the gap is laboratory and specimen as much as selection (PROV-16).
3. `fit_reason`: name the missing common CUP origins (stomach, oesophagus, ovary, with the BCGSC drop) (USE-8).
4. LEAK-9 protocol line in the notes and `splits_comment`: each test row is predicted from the training rows and its
   own features only; no statistics over other test rows (task gamer: EM label-shift 0.102 -> 0.092; precedents
   `medical_facility_operational_data`, `spanish_motor_insurance_coverage_level_2022_2024`).
5. Text fixes: issue 2's reason (source + use case, not "only the site"); TCGA-05-4245's TPM scale; the 45/49 bp
   sentences; mesothelioma is on 2 plates; "no ... sex" in `known` is true of fields only (XIST/Y genes); cite the GDC
   STAR TPM files (GENCODE v36) as the data, PanCanAtlas as the source of task and flags; refresh the stale 28-type
   numbers in the splits comment (with issue 11's wording).

**Issues for the curator**

**Issue 11. Does the site split stand against `sarcoma`'s random patients, and on which ground?**

- **Problem:** the split holds out tissue source site codes, declared as "hospitals the model has not seen"; a code is
  one institution's submissions to one TCGA study, and the institution is in training for 79-80% of test rows. The
  same curator kept random patients for `sarcoma` (same GDC collection), and neither record names the other.
- **Evidence, both sides:** advocate: codes are single-class because the classes are studies, so random patients put
  the label's batch in training (site readable: 32% vs 1.7% same-site neighbours). Critic: after option B the code
  costs little (table above: +0.015 linear, +0.034 LightGBM, ranges overlapping), and "one type per site" holds by
  construction. `sarcoma`'s own site cost: +0.12 (0.46 -> 0.58, random forest).
- **Numbers, recorded vs second round:** linear 0.193 -> 0.244 and LightGBM 0.143 -> 0.299 (28 types) vs 0.097 ->
  0.112 and 0.138 -> 0.172 (27 types, option B, 9 splits each).
- **Rule:** SPLIT-1, SPLIT-35/36 (use case), "Consistent judgement" (principles.md).
- **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | (implemented) | Site folds, basis "unseen hospital" | none left | basis false for ~80% of test rows |
  | a | Keep the site folds; rewrite `split`, time basis, grouping, splits comment: "site-and-study batches held out; the institution trains for ~80% of test tumours, so a new hospital stays partly untested"; ground = the CUP use case, mechanism = single-class codes; quote the post-B numbers; CC line naming `sarcoma` | true, no rebuild beyond issue 12 | `sarcoma` stays random on a like-sized site cost |
  | b | a, and reopen `sarcoma`'s split in its own review | one stance for TCGA tumour-type tasks | `sarcoma` decided twice; 32 sites, one at half the rows |
  | c | Random patients, as `sarcoma` | matches the older precedent | each test tumour's batch trains with its one label; drops the use case's place step |
  | d | Hold out institutions | tests the use case | uveal melanoma, chromophobe, adrenocortical leave a training side (0.39-0.61 counted in) |

- **Recommendation:** a. The use case (any hospital) is what sets this record apart; the single-class codes are why
  random patients would be optimistic here. b only if the curator reads `sarcoma`'s use case as "any hospital" too.
- **Reflection (decision 6):** a question nobody asked: the barcode field's name was read as "hospital" and the GDC
  code table was never opened.

**Issue 12. Should site OR, which holds 71 of 78 adrenocortical carcinomas, always train?**

- **Problem:** in 20 of 60 splits the class trains on 3-7 rows; those rows carry 8-17% (linear) and 17-59% (LightGBM)
  of the fold's log loss, and LightGBM's recall falls to 0.35-0.42 with confident false positives on liver and
  chromophobe tumours (split auditor). It moves the gap between model families.
- **Numbers:** r0f0 (OR in test) LightGBM 0.437 as built vs 0.172 with OR training; linear 0.131 vs 0.123.
- **Rule:** TP-8, the L-PLACE.sets handling of a class one place holds (precedents `cns_tumor_methylation_classification`,
  `sarcoma_methylation_classification`, `treehouse_pediatric_tumor_type`).
- **Options:** (implemented) OR held out like any site, 3-7 count in the splits comment; A keep with the loss share
  written; B OR always trains, adrenocortical tested on its 7 tumours from 4 other sites (check at build that every
  split keeps it on both sides); C split OR by patient (reintroduces the site leak for one class).
- **Recommendation:** B (both sides agree). A if the curator weighs adrenocortical test volume higher.
- **Reflection (decision 3):** the check was "every class in every training side", not "enough rows"; the count was
  written but not weighed.

**Task gamer, mapped**

| Exploit | Rule | Known? | Measured | Action |
|---|---|---|---|---|
| EM label-shift on the test prior | LEAK-9 (statistics over other test rows) | new (no `Potential leak, kept on purpose:` note covers it) | 0.102 -> 0.092 | protocol line (change 4) |
| Site recovery, copies, row order, format | LEAK-13 / LEAK-15 | known (site, plates noted) | all hurt or nothing | none |

**Agreed facts**

BCGSC route AUC 1.000 (placebo max 0.91); 618 codes over 191 institutions; colon/rectum 0.856 / 0.709 / 0.453; 6 flagged
tumours ship via a second aliquot; CUP-AI-Dx figures as in change 2; adrenocortical 3-7 training rows in 20 of 60
splits; single-end rows err 0-1.6%; no near-copies across folds (max r 0.985); label-shift gain 0.0095 per split.

**Consistency with precedent**

- Site split vs `sarcoma`: issue 11.
- Option B follows the L-PLACE.sets handling in cns, sarcoma-methylation and treehouse.
- Keeping TCGA-05-4245 and the 45/49 bp rows follows the LEAK-39 "models use it" threshold applied to the single-end
  rows (kept) and the 50 bp runs (dropped on shown use).
- LEAK-9 protocol line follows `medical_facility_operational_data` and `spanish_motor_insurance_coverage_level_2022_2024`.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

The models are the claim auditor's pipeline:
- linear: log1p, the 5,000 most variable genes, PCA 200, logistic regression with C=0.05;
- LightGBM: 2,000 genes, 400 trees.

**Overlooked problems, ranked**

1. **A "site" is not a hospital: the TCGA TSS code is one institution's submissions to one study. "Each site sent one type" holds by construction, and the test tumour's hospital is usually in training.**
   - Evidence: the GDC code table maps the 618 shipped TSS codes to 191 institutions. 100 of those institutions sent more than one type (6,487 of the 7,846 rows), for example Pittsburgh with 19 codes and 18 types, and International Genomics Consortium with 22 codes and 21 types. Under the shipped folds, 79 to 80% of a fold's test rows come from an institution that is in training under another type. The `split` text ("test tumours come from hospitals the model has not seen"), the time basis and the grouping text are therefore false as written.
   - The hospital signal crosses codes, and it can be anti-informative. Colon against rectum (COAD and READ are separate TCGA studies, so separate codes) on the colorectal rows, linear model:

     | Folds | Pair ROC AUC |
     |---|---|
     | random patients | 0.856 |
     | TSS held out | 0.453 (below chance: the held-out code's hospital trains under the other label) |
     | institution held out | 0.709 |

   - Effect on the 27-class score is small for the linear model:

     | Folds | Linear log loss | LightGBM log loss |
     |---|---|---|
     | random | 0.098 / 0.100 | 0.134 / 0.149 |
     | TSS, shipped (repeats 0 and 1) | 0.111 / 0.119 | 0.248 / 0.233 |
     | institution | 0.116 / 0.106 | 0.169 / 0.197 |

     The institution log losses leave out the one or two classes that the institution folds drop from a training side (uveal melanoma or chromophobe kidney, plus adrenocortical for LightGBM). Counted in, they are 0.39 to 0.61.
   - Institution folds are therefore not feasible without exceptions. Uveal melanoma, chromophobe kidney and adrenocortical sit on 4 to 6 institutions, one of which holds most of the class.
   - Options:
     - (a) Keep the TSS folds and rewrite `split`, the time basis and the grouping: "a tissue source site is one institution's submissions to one TCGA study. Held out are the site-and-type batches; the hospital itself is in training for about 80% of test tumours." Pro: true; no rebuild. Con: the use case's "new hospital" stays untested.
     - (b) Group by institution with an exception for the classes it empties. Pro: tests the use case. Con: classes are absent from a fold; it needs a new leaf or sets.
     - (c) Leave as is. Con: the declared basis is false.
   - Recommend (a). Also: the precedent checker's distinguishing fact against `sarcoma` ("each site sends one type") is a coding artefact. TSS codes are per study, so in a one-study record they cannot separate types. That argument should not be written as the reason.
   - Reflection: a question nobody asked. Every round read the barcode field's name ("tissue source site") as "hospital", and no one opened the code table.

2. **Source QC exclusions that still ship through another aliquot (column auditor; confirmed).** The flags are applied per aliquot. At least 6 primary tumours that the source flagged at the sample or patient level ship through a second aliquot of the same tumour:
   - TCGA-44-2668 (NSCLC NOS) and TCGA-44-3918 (favour LCNEC), both pathology exclusions in the LUAD class;
   - TCGA-21-1070 and TCGA-44-6147: prior malignancy with treatment, Do_not_use;
   - TCGA-A7-A0DC: DCIS, not invasive, outside protocol; it ships as 01B;
   - TCGA-BL-A0C8: non-muscle-invasive, outside protocol.

   In addition, TCGA-GI-A2C8 has a patient-level "neoadjuvant therapy" note; the flag sits on its normal aliquot only. TCGA-21-1070 is also one of the two 2024 total-RNA lung rows that the column auditor found on another TPM scale.
   - Fix: apply `flagged_aliquots` by tumour sample (barcode 1-15), or by patient for the patient-level reasons, and drop the two centre-41 rows. Rows go from 7,846 to about 7,839. Effect on scores: negligible. Effect on labels: two lung tumours of unclear histology stay labelled LUAD.
   - Reflection: evidence missing. The issue-4 decision was right, but nobody checked how the flag key matches the shipped aliquot.

3. **Adrenocortical under the site folds (split auditor; confirmed).** With site OR held out, adrenocortical trains on 3 to 7 rows. On repeats 0 and 1, LightGBM's adrenocortical class log loss is 3.8 to 4.0 (recall 0.35 to 0.54), against 0.19 to 0.22 on random folds. That is about 0.04 of LightGBM's total of 0.23 to 0.25, so one class carries about 40% of the gap between LightGBM and the linear model (0.27 to 0.36 for adrenocortical). The ranking of the model families then rests partly on one site. Recommend the split auditor's B (site OR always in training), or C (split OR by patient). Reflection: a weighing call that the numbers now tip. "Every class in every training side" was checked, but not "enough rows".

4. **Read lengths unique to one class among the shipped rows (a question, not tested).** 45 bp reads occur only in clear-cell kidney (7 of 62 rows), and 49 bp reads only in lung adenocarcinoma (12 of 462), from the GDC read groups. These are the same kind of mark as issue 8, but small. Model use was not tested.

5. **The CUP-AI-Dx figure is refuted (claim auditor; I re-read PMC7553237).**
   - 96.70% is on 394 TCGA metastatic samples, not held-out primaries.
   - Training was on 18,217 TCGA and ICGC primaries; 98.54% is from 10-fold CV.
   - The clinical series are 86.96% on 23 FFPE samples (JAX) and 72.46% on 69 (Melbourne).
   - `fit_reason` and the 2026-12-02 Assessment should say this. The paper's own gap is laboratory and FFPE more than primary against metastasis.

6. **Common CUP origins are missing (domain practitioner).** Stomach, oesophagus and ovary left with issue 1. This is a wording gap in `fit_reason`. I agree, and it does not change rows.

Looked at and sound:
- Near-copies across folds (claim auditor: max r 0.985, different patients).
- Sex genes are present, but sex is known at the prediction point.
- FFPE: 4 shipped rows (3 breast, 1 cervical), spread across classes, not a class route.
- The metric is computable on every fold and does not saturate: log loss 0.10 to 0.25 across models, against macro AUC 0.997 to 0.999.

**Decisions on trial**

| # | Decision (Andrej) | Case against | My test | Recorded | Mine | Verdict |
|---|---|---|---|---|---|---|
| 1 | Drop the 4 BCGSC-only types (12-03) | The use case loses common CUP origins and the hardest gastrointestinal and squamous pairs | Centre classifier, raw TPM, 10k genes, held-out BCGSC class against held-out UNC neighbours; placebo of 20 draws with random UNC classes as the centre | AUC 1.000 in all designs; placebo median 0.48, 0 of 20 at 0.99 or above | AUC 1.000 in all 4 designs (stomach, oesophageal, ovarian, the strict pair); 60 to 100% of held-out BCGSC rows called BCGSC; placebo median 0.49, 0 of 20 at 0.99 or above (max 0.91) | **stands** (LEAK-39). The cost belongs in `fit_reason` (problem 6) |
| 2 | Merge colon and rectum (12-02) | They are distinct clinically | Pair AUC, linear, random / TSS / institution folds | 0.78 / 0.58 (site) | 0.86 / 0.45 / 0.71 | **stands**; the evidence is misread. The 0.58 "site" figure mixes the hospital's signal with the label. With hospitals held out, biology still separates them at 0.71. The merge rests on USE-5 and the source, not on "only the site" |
| 3 | Group by site (12-03) | Random patients (the `sarcoma` precedent); "site" is not a hospital | Random, TSS and institution folds; per class | Linear 0.193→0.244, LightGBM 0.143→0.299 (28 types) | 27 types: linear 0.099→0.111-0.119, LightGBM 0.134-0.149→0.233-0.248 (adrenocortical about 0.04 of it); 79-80% of test rows' institution in training | **weakened**: keep the grouping, but the "unseen hospital" basis is false (problem 1), and site OR makes adrenocortical a near-empty class (problem 3) |
| 4 | Drop both source quality flags (12-02) | n/a | Flags re-keyed by sample and patient | 404 files | 6 flagged tumours plus 1 treated patient still ship | **stands**; the implementation is incomplete (problem 2) |
| 5 | `Selection Bias` (12-02) | The evidence is wrong | Re-read the paper | 97% on primaries | 96.7% on TCGA metastases | **stands** (the rows are selected primaries: 394 metastatic files dropped); the evidence falls, so fix the text (problem 5) |
| 6 | Basis "a tumour from another hospital and laboratory" (12-02) | The hospital is seen | Code table | n/a | 191 institutions behind 618 codes | **weakened** (problem 1) |
| 7 | Drop the glioblastomas (12-07) | Loses the grade call | Not re-run (cost); the recorded design has a placebo and a model-use test | 150 of 155 called LGG, against 9 and 24 | not re-run | stands on the record |
| 8 | Drop the kidney 50 bp runs (12-07) | n/a | Read-length crosstab | 453 + 13 | holds; 7 clear-cell rows at 45 bp remain, unique to the class | stands (problem 4 is a question) |
| 9 | Keep the single-end endometrial and colorectal tumours (12-09) | The route is readable from every gene family (column auditor) | Claim auditor's cross-check on the shipped folds | Recall −0.01 to −0.04 | Single-end error rate 0-1.6% against 2.5-5.4% elsewhere; 1 of 5 errors goes to the other single-end class | stands: the route is recognisable, but models make little use of it |
| 10 | Keep the plates (12-09) | n/a | Not re-run | +0.016 log loss | n/a | stands on the record |
| Unargued | Metric `log_loss`; raw TPM | n/a | Baselines | n/a | Spread 0.10 to 0.25 | stands |

**Reflections**

- Decisions 3 and 6: a question nobody asked. The rule text (PLACE, "hospital site") was applied to a barcode field without checking what the code means. This could go in the source guide as a known fact: "TCGA TSS = institution × study".
- Decision 2: evidence misread. A held-out-code AUC below or near chance can mean the signal is anti-informative, not that it is absent.
- Decision 4: an implementation that was never audited against the flag's level (aliquot, sample or patient).

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

Position: **ship, after four small changes** (problems 2, 3 and 5 below, plus text). None of the ten past decisions
falls. Two are weakened in their wording or execution, and each has a fix that keeps the dataset.

**Opening brief, strongest first**

1. **Dropping the four BCGSC-only types (issue 1) stands, and it is the decision the rest of the task depends on.**
   - Evidence: the devil's advocate re-ran the centre test on raw TPM. A centre classifier separates a
     held-out BCGSC class from held-out UNC neighbours at AUC 1.000 in all four designs (stomach, oesophageal, ovarian,
     the strict pair). The placebo, which uses random UNC classes as the "centre", has median 0.49, and 0 of 20 draws
     reach 0.99 (max 0.91). The recorded numbers reproduce exactly.
   - Rule: LEAK-39, "a sequencing route or batch that follows the classes": drop the route when models use it or when no
     test can separate route from tumour. Here no other type went through BCGSC, so no test can. The source's EB++
     correction is fitted over all samples (LEAK-30), so it is no remedy.
   - The objection is the cost: common CUP origins (stomach, oesophagus, ovary) leave, and so do the hardest GI pairs.
     It outranks nothing, because it is a statement of scope and not a defect of the rows. The fix is a sentence in
     `fit_reason` naming the missing origins (domain practitioner; devil's advocate problem 6). I concede that sentence.

2. **Grouping by tissue source site (issues 3 and 6) stands as a split. Only its stated basis is wrong, and the fix is
   text.**
   - I concede the fact. A TSS code is one institution's submissions to one TCGA study. The 618 codes map to 191
     institutions, and 79 to 80% of a fold's test rows come from an institution that is in training under another type
     (devil's advocate, `tss.tsv`). "Test tumours come from hospitals the model has not seen" is false as written.
   - The grouping still does the job it was chosen for:
     - It removes the batch of a submission. LightGBM goes from 0.134-0.149 on random folds to 0.233-0.248 on the
       shipped folds.
     - Colon against rectum drops from 0.856 to 0.453, so a held-out code is not a seen batch.
     - The task gamer's literature check (arXiv 2611.00477) finds that published TCGA classifiers used random splits
       confounded with site, and that "this split avoids it".
   - The stronger alternative is not feasible. Institution folds leave uveal melanoma, chromophobe kidney and
     adrenocortical out of a training side. Counted in, log loss is 0.39-0.61, against 0.11-0.12 for the shipped folds.
   - Rule: the split tree's place step (L-PLACE.groups, `UnseenGroup`), with a recorded group id; SPLIT-1 (group by
     the unit the use case meets).
   - Remedy: the devil's advocate's option (a), with no rebuild. Rewrite `split`, the time basis and the grouping as
     "a TSS is one institution's submissions to one study; the institution itself is in training for about 80% of
     test tumours". Also drop "each site sends one type" as the distinguishing fact against `sarcoma`, since it holds
     by construction.

3. **The quality-flag decision (issue 4) stands. Its implementation missed six tumours, and the fix is one line.**
   - Evidence: the column auditor's `flag_escape.py` and the devil's advocate both find 6 tumours that the source
     flagged at sample or patient level. Each ships through a second aliquot:
     - 2 lung tumours the pathology review would not call LUAD (NSCLC NOS; favour LCNEC);
     - 1 DCIS;
     - 1 non-muscle-invasive bladder cancer;
     - 2 prior malignancies.
   - Rule: CLEAN-1 (fix what is wrong in the recording) and the decision itself, which is to drop what the source's
     review excludes.
   - This is not a case against the decision. It confirms it, because the decision was right and only the join key was
     wrong.
   - Remedy: key `flagged_aliquots` by tumour sample (barcode characters 1-15), and by patient for the patient-level
     reasons. That drops 6 to 7 rows, takes the table from 7,846 to about 7,839, and leaves the score unchanged.
   - I also accept the column auditor's (a): drop TCGA-05-4245. It is the one remaining 2024 total-RNA row, with
     protein-coding genes about 2.6 times off the scale of its class. The same route rule (LEAK-39) made the
     glioblastomas leave.

4. **The adrenocortical folds are a real weakness. The mildest fix is the tree's own handling, not a change of task.**
   - Evidence: in 20 of 60 splits, holding out site OR leaves adrenocortical with 3-7 training rows (split auditor,
     `train_counts.csv`, `accshare.csv`). Those rows carry 8-17% of the linear model's fold loss and 17-59% of
     LightGBM's. LightGBM's adrenocortical recall falls to 0.35-0.42.
   - The earlier decision stated the 3-7 count but did not weigh it. I concede the weighing now tips.
   - Rule: L-PLACE.sets ("a fixed reference trains", for a class that one place holds), with the precedents cns,
     sarcoma and treehouse.
   - Remedy: the split auditor's B. Site OR always trains. ACC is then tested on its 7 tumours from other sites, and on
     6 splits linear scores 0.097-0.128 and LightGBM 0.130-0.217. This keeps the site grouping intact.
   - C (split OR by patient) would reintroduce the site leak and should be refused. A (note only) is the fallback if
     the curator values ACC test volume more.

5. **Merging colon and rectum (issue 2) stands on the source and the use case, not on the site AUC.**
   - The devil's advocate is right that the recorded 0.58 "site" AUC was misread. With institutions held out, the pair
     separates at 0.71, against 0.86 on random folds.
   - So about half of the apparent separation is the hospital's, and what remains is modest.
   - The merge rests on two things:
     - TCGA's own colorectal analysis and PanCanAtlas treat COAD+READ as one disease (COADREAD).
     - For a cancer of unknown primary, the actionable call is "colorectal". The colon/rectum boundary is anatomical,
       and the classes were assigned by the submitting study.
   - Rule: USE-5 (the label must be the decision the use case makes). The devil's advocate also rates this "stands".
   - The fix is the text: cite the source and the use case as the reason, not "only the site".

6. **`Selection Bias` (issue 5) stands. Its cited evidence was wrong, and the fix is `fit_reason`.**
   - The marker rests on the row selection, which the claim auditor confirmed: 394 metastatic files dropped, 368 of
     them SKCM, so only confirmed primaries remain while the use case types metastases.
   - I concede that the CUP-AI-Dx figures are misquoted (PMC7553237). The 96.7% is on TCGA metastases. The real drop
     is to 87% and 72% on small clinical FFPE series (23 and 69 samples), which is a laboratory and specimen shift
     more than primary against metastasis.
   - Remedy: the claim auditor's rewrite of `fit_reason` and the 2026-12-02 Assessment. The marker stays.

7. **The route, plate and metric decisions (issues 7-10, and the unargued `log_loss`) stand. The participant could
   not game the task.**
   - The task gamer found no format, row-order, copy or batch exploit:
     - format and depth features alone score 2.91, against 3.11 for the class prior;
     - recovering the site only hurts (0.127-0.176, against an honest 0.102).
   - Single-end endometrial and colorectal rows err at 0-1.6%, against 2.5-5.4% for other rows (claim auditor). The
     route is visible, but models use it little, so issue 9's keep holds.
   - The 45 bp clear-cell rows (7 of 62) are an untested question (devil's advocate problem 4). They are the same kind
     of mark as issue 8, but small. A model-use test can decide them, and they should not be dropped without one
     (LEAK-39, "remove when models use it").
   - The task gamer's one gain is test-time label-shift adaptation: 0.102 to 0.092, using statistics of the other test
     rows. A deployed model has no such statistics. The remedy is the protocol line the LEAK-9 precedents use (each
     test row predicted from the training rows and its own features only), with the data unchanged.
   - `log_loss` answers the blind reviewer's "near ceiling". It spreads models from 0.10 to 0.25 while macro AUC sits
     at 0.997-0.999, so the task discriminates.

**Text fixes I accept (no decision needed)**

- Refresh the stale 28-type numbers in the splits comment with the shipped-table baseline (about 0.11 linear).
- Mesothelioma is on two plates, not one.
- Cite the GDC STAR TPM files (GENCODE v36) as the data actually used. The PanCanAtlas paper is not the matrix
  (blind reviewer).

**Rebuttal to the critic**

We agree on the verdict (ship after changes) and on the status of every decision. What remains open is how to word
the `sarcoma` departure, one row, and one test that has not been run.

| Critic point | Answer |
|---|---|
| 1 Group is not a hospital | **Concede the fact and the text fix.** Dispute that the departure from `sarcoma` rests on the use case alone (below). |
| 2 Adrenocortical folds | **Concede.** Option B, as in my point 4. |
| 3 Six flagged tumours via second aliquot | **Concede.** Key the flags by sample and patient, as in my point 3. |
| 4 TCGA-05-4245 TPM scale | **Withdraw my concession; dispute a drop.** This is the curator's call with no score effect. I lean to keep, with the scale noted (below). |
| 5 CUP-AI-Dx figure | **Concede.** Fix the text; the marker stays. |
| 6 Missing CUP origins in `fit_reason` | **Concede.** One clause. |
| 7 45/49 bp read lengths | **Agree it is a question.** Test before acting; no drop on the crosstab alone (below). |

**Does "each site one type" set this record apart from `sarcoma`, or only the use case?**

I concede that the sentence as written is wrong. "Each site sent one type" read as a fact about hospitals holds only
because of how the code is built: a TSS code is one institution's submissions to one TCGA study (191 institutions
behind 618 codes, devil's advocate `tss.tsv`).

It does not follow that the departure rests on the use case alone. The fact behind that sentence is real, and it is
the reason the two records differ:

- **Here, a class is a TCGA study.** Every code therefore maps to one label. Under random patients, a test tumour's
  submission batch (institution × study: one collection protocol and one shipping and handling run) is in training
  with its label, so a model that recognises the batch gets the label for free. The measured cost of closing that
  channel is LightGBM 0.134-0.149 on random folds against 0.233-0.248 on site folds. Colon against rectum is the
  clearest case: 0.856 on random folds against 0.453 with codes held out, so the code channel decides the pair.
- **In `sarcoma`, the classes are subtypes within one study (TCGA-SARC).** A code there mixes classes: one site holds
  101 of 201 rows and 40 of the 50 dedifferentiated liposarcomas. Within a type, the site signal is weak (ROC AUC
  0.69-0.73 against a placebo of 0.65; precedent checker). Holding the code out removes a batch, not a label proxy.

So the distinguishing fact is "class = study, so the submission batch is a label proxy". It is not "a site is a
hospital that sends one type". The construction of the code is exactly why the proxy exists, so it is no reason to
discard the fact.

Rules: SPLIT-1 (Must): hold out the unit whose seen copy would hand the answer over. Under "Consistent judgement"
(principles.md), a departure needs a distinguishing fact, and this one is in the data.

Remedy: the precedent checker's option (a), worded this way in the splits comment and a CC line. It should also say,
per the critic's point 1, that the institution is in training for about 80% of test tumours, so "a new hospital" is
only partly tested. The use case is the second reason, not the only one.

**TCGA-05-4245 (the remaining total-RNA lung row)**

On re-reading, I withdraw the concession in my point 3 and dispute the drop. Three reasons:

- **LEAK-39 does not apply to one row.** The rule removes a route "when models use it", that is, when the route
  carries part of a class. The glioblastomas went because 128 total-RNA plus 155 Broad tumours were the whole class
  and models called 150 of 155 LGG (decision 7). One row among 462 lung adenocarcinomas cannot be a class shortcut,
  and nothing tests whether a model uses a single row.
- **CLEAN-1 does not apply.** CLEAN-1 fixes errors in the recording. This row is a correct measurement under another
  library protocol, and its label is not in doubt (unlike the six flagged tumours of point 3).
- **The minimal-preprocessing line points the same way.** Rows are fixed when they separate classes for reasons other
  than the target, and one row separates nothing.

Weight: one row, no effect on the score (column auditor). Recommendation: keep it, and add one sentence to the notes
on the scale (misc_RNA 52% of TPM, protein-coding genes about 2.6 times lower). If the curator prefers a table with
only poly-A libraries, dropping it is equally defensible. Either way this is a weighing call. Neither side has a
violated rule.

**45 bp and 49 bp reads**

I agree with the critic that this is untested, and that it stays a question until the issue-8 design (route
signature, then model use against a placebo) runs on the 7 + 12 rows.

I dispute two things:

- **Acting on the crosstab.** Decision 8 dropped the kidney 50 bp runs only after model use was shown: 73 of 88 calls
  went to papillary, against 29 of 62 in the placebo. These rows are much smaller in number: 7 of 62 clear-cell
  (11%) and 12 of 462 lung adenocarcinomas (2.6%). Decision 9 kept single-end rows on a recall shift of 0.01-0.04,
  and the claim auditor finds models make little use of that route.
- **A full design for 19 rows.** The placebo on so few rows will be noisy. A cheaper first test is the error rate of
  these rows under the shipped folds against their class's rate, as the claim auditor did for the single-end rows. If
  that shows nothing, add a sentence to the notes next to the 50 bp paragraph and stop. If they err in the direction
  of the route, run the issue-8 design and drop when it confirms (LEAK-39).

This is not an open item that blocks shipping.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Position**

**Ship after changes.** The task is real, and no point below argues for exclusion. Two decisions are weaker than
recorded: the split's basis (issues 3 and 6) and the quality-flag implementation (issue 4). The evidence for one marker
falls (issue 5), though the marker stands. Colon and rectum (issue 2) stays merged, but its recorded reason is
misread.

| Issue | Decision | My view |
|---|---|---|
| 1 BCGSC types dropped | stands (DA: AUC 1.000 in 4 designs, placebo max 0.91) | cost belongs in `fit_reason` (point 6) |
| 2 colon + rectum merged | stands on USE-5 | "only the site separates them" is misread (point 1) |
| 3 grouped by site | weakened | points 1 and 2 |
| 4 drop both QC flags | stands, implementation incomplete | point 3 |
| 5 `Selection Bias` | marker stands, evidence falls | point 5 |
| 6 basis "another hospital" | weakened | point 1 |
| 7, 8, 9, 10 | stand on the record | point 7 is a new question next to 8 |

**Opening brief**

**1. The split's group is not a hospital. "Test tumours come from hospitals the model has not seen" is false for about 80% of test rows (SPLIT-1 Must, SPLIT-36 Should, USE-8 Must)**

- **Problem.** A TCGA tissue source site code stands for one institution's submissions to one TCGA study. It is not a hospital.
  - The GDC code table maps the 618 shipped codes to 191 institutions.
  - 100 of those institutions sent more than one type, and they hold 6,487 of the 7,846 rows. For example, Pittsburgh has 19 codes covering 18 types, and International Genomics Consortium has 22 codes covering 21 types.
  - In the shipped folds, 79 to 80% of a fold's test rows come from an institution that is also in training under another code (devil's advocate, `splits_inst.py`).
  - "Each site sent one type" (dataset.py lines 96, 249, 300, 345, 369; the split decision table, "The split holds out whole hospital sites") therefore holds by construction of the code, not as a fact about hospitals.
- **Effect on the real task.** The use case is a CUP from any hospital (issue 6 b). The split does not test that for most test rows. The hospital's signal also crosses codes and can mislead. On colon against rectum (linear model, pair ROC AUC):

  | Folds | Pair ROC AUC |
  |---|---|
  | random patients | 0.856 |
  | TSS held out | 0.453 (below chance) |
  | institution held out | 0.709 |

  The recorded issue-2 figure of 0.58 under site folds ("told apart mostly by the hospital site") mixed the hospital's signal with the label. Biology still separates the pair at 0.71. On the 27-class score the effect is small for the linear model: random 0.098/0.100, TSS 0.111/0.119, institution 0.116/0.106.
- **Why it was missed.** Every round read the barcode field's name as "hospital", and nobody opened the code table (devil's advocate, reflection).
- **Remedy (mildest).** The devil's advocate's option (a): keep the TSS folds and rewrite the `split` text, `GROUP_COLUMN`'s docstring, the time basis, the grouping and the splits-comment title. Suggested wording: "a tissue source site is one institution's submissions to one TCGA study; held out are site-and-type batches; the institution itself is in training for about 80% of test tumours, so a new hospital stays partly untested". The issue-2 evidence should read "merged on USE-5 and the source", not "only the site separates them". Holding out whole institutions is the stronger test, but uveal melanoma, chromophobe kidney and adrenocortical sit on 4 to 6 institutions. That would need L-PLACE.sets handling and a rebuild, so I offer it as the curator's alternative and do not ask for it.
- **Precedent.** The checker's distinguishing fact against `sarcoma` (sites of one type here, several there) is the same artefact: in a one-study record the codes cannot separate types. The departure from `sarcoma` must rest on the use case alone, and the text should say that.

**2. Adrenocortical trains on 3 to 7 tumours in a third of the splits, and that class decides much of the gap between model families (TP-8 Must, SPLIT-1 Must; the L-PLACE.sets handling of a class one place holds)**

- **Problem.** Site OR holds 71 of the 78 adrenocortical carcinomas. In the 20 of 60 splits where OR is tested, the class trains on 3 rows (5 splits) or on 6 to 7 rows (15 splits). No other class drops below 9 (split auditor, `train_counts.csv`).
- **Effect.**
  - In those splits the adrenocortical rows carry 8 to 17% of the linear model's fold log loss and 17 to 59% of LightGBM's (about 35% on average). LightGBM's adrenocortical recall is 0.35 to 0.42, against 0.88 to 0.95 for the linear model (split auditor, `accshare.csv`).
  - Under LightGBM the starved class also pulls in confident false positives. In r2f0, 23 liver and chromophobe tumours sit at the 1e-15 floor, and the non-adrenocortical loss rises from 0.130 to 0.412.
  - The devil's advocate puts adrenocortical at about 0.04 of LightGBM's 0.23 to 0.25, which is about 40% of the gap between LightGBM and the linear model.
  - A deployed model trains on all 78 tumours. These folds measure few-shot calibration of one class, not transfer to a new hospital.
  - TP-8 treats a short class as a question about that class when it carries a large share of the score. Here it does, for one model family.
- **Why it was missed.** The decision checked "every class in every training side" but not "enough rows" (devil's advocate, reflection). The splits comment states the 3 to 7 count but not its weight.
- **Remedy.** Split auditor's option B: site OR always trains, and adrenocortical is tested on its 7 tumours from other sites. With OR moved to training: linear 0.097 to 0.128, LightGBM 0.130 to 0.217. This is how the tree treats a class one place holds (precedents: `cns_tumor_methylation_classification`, `sarcoma_methylation_classification`, `treehouse_pediatric_tumor_type`). At build time, check that every split keeps adrenocortical on both sides. Option C (split OR by patient) reintroduces the site leak and is worse than A (keep, with the loss share in the splits comment).

**3. Six tumours the source excluded still ship through a second aliquot (the issue-4 decision; CLEAN-1 Should)**

- **Problem.** `flagged_aliquots` drops the flagged RNA aliquot, and `one_file_per_patient` then picks another aliquot of the same tumour sample, which carries no flag (column auditor, `flag_escape.py`):
  - TCGA-A7-A0DC: DCIS, not invasive;
  - TCGA-BL-A0C8: non-muscle-invasive bladder cancer;
  - TCGA-44-6147 and TCGA-21-1070: prior malignancy, `Do_not_use`;
  - TCGA-44-2668: NSCLC NOS;
  - TCGA-44-3918: favour LCNEC.

  The last two are labelled lung adenocarcinoma, although the source's working group could not call them that. TCGA-GI-A2C8 carries a patient-level neoadjuvant-therapy note, but the flag sits only on its normal aliquot (devil's advocate).
- **Effect.** Labels in doubt by the source's own review, in the classes with the hardest pair (LUAD and LUSC, 31 errors at the blind reviewer). The score effect is negligible, but the decision "the shipped labels are the ones the source trusted" is not what the data does.
- **Remedy.** Apply the flags by tumour sample (barcode characters 1-15), and by patient for patient-level reasons. That drops 6 or 7 rows and moves the counts in `task_summary`, the curation notes and the decision table. This is a repair of an implemented decision, not a new decision.

**4. The remaining 2024 total-RNA lung tumour is on another TPM scale (LEAK-39 as applied to the glioblastomas; CLEAN-1 Should)**

- **Problem.** TCGA-05-4245 (lung adenocarcinoma) comes from a Ribo-Zero library. misc_RNA (7SK, Y_RNA) holds 52% of its TPM and protein-coding genes hold 36%, against 0.06% and 93% in poly-A rows, so every protein-coding gene reads about 2.6 times lower (column auditor, problem 2). The other total-RNA row, TCGA-21-1070, leaves under point 3.
- **Effect.** After point 3 this is the only row of its route, and it is off its class's scale on every gene. The glioblastomas left for the same route (issue 7).
- **Remedy.** Drop the one row and name it in the notes. If the curator prefers to keep it, the notes should name the scale, not only the route.

**5. The CUP-AI-Dx figure behind `Selection Bias` and `fit_reason` is refuted (PROV-16 Must, USE-8 Must)**

- **Problem.** `fit_reason` (dataset.py line 263) and the 2026-12-02 Assessment say that TCGA-trained classifiers "reach about 97% top-1 accuracy on [TCGA primaries]". Zhao et al. 2020 (PMC7553237) report the following (claim auditor, re-read by the devil's advocate):
  - 96.70% is on 394 TCGA metastatic samples (Results 4.2; Methods 2.1.1), not on held-out primaries;
  - training was on 18,217 TCGA and ICGC primaries, with 98.54% from 10-fold CV;
  - 86.96% and 72.46% come from 23 and 69 FFPE clinical samples.

  The domain practitioner repeated the wrong figure from the record, so it is already spreading.
- **Effect.** The marker stands on the row selection (394 metastatic files dropped). But the paper puts the gap at laboratory and FFPE more than at primary against metastasis, which changes what a reader learns from `fit_reason`.
- **Remedy.** Use the claim auditor's wording: "about 99% in cross-validation and 97% on TCGA metastases, but 87% and 72% on two small clinical FFPE series (23 and 69 samples)", with the PROV-16 section reference. Attribute the gap to the laboratory and specimen as much as to the selection. Correct the Assessment line as well.

**6. `fit_reason` does not name the missing common CUP origins (USE-8 Must)**

- **Problem.** Stomach, oesophagus and ovary left with issue 1, while autopsy and prospective series put gastrointestinal, ovarian and biliary origins among the commonest CUP primaries (domain practitioner, gap 2). `fit_reason` names only the glioblastomas and clear-cell kidney. A closed-set model forces a gastric or ovarian CUP into another class. `changes` lists the drops, but `fit_reason` is where a reader judges the fit.
- **Remedy.** Add one clause to `fit_reason`. The rows do not change.

**7. A question, untested: two read lengths are unique to one class (LEAK-39)**

- **Problem.** 45 bp reads occur only in clear-cell kidney (7 of 62 rows), and 49 bp reads only in lung adenocarcinoma (12 of 462), from the GDC read groups (devil's advocate, problem 4). This is the same kind of mark as issue 8, but small. Whether models use it was not tested, so it is a question, not a finding.
- **Remedy.** Run the issue-8 design (route signature, then model use against a placebo) on these 19 rows. If models use the mark, drop the rows as in issue 8. If not, add a sentence to the notes next to the 50 bp paragraph.

**Not argued**

- Task gamer's label-shift exploit (0.102 to 0.092 log loss). It is a protocol matter: one prediction per row and no statistics over test rows. It arises because each code holds one type, which point 1 already explains. Nothing in the definition changes.
- Text fixes only:
  - the 28-type model numbers in the splits comment (0.193 to 0.244, 0.143 to 0.299; the shipped linear baseline is about 0.11);
  - "mesothelioma" among the one-plate classes (it is on 2 plates);
  - "no … sex" in `known`, which is true of fields only (sex is readable from XIST and the Y genes).

**Rebuttal (to the advocate's opening brief)**

We agree on everything except one framing. The advocate concedes my points 1 (basis text), 2 (site OR, option B),
3 (per-sample flags), 4 (TCGA-05-4245), 5 (CUP-AI-Dx) and 6 (`fit_reason` clause). No decision falls on either side.
The open point is what the rewritten split text may claim.

| Advocate point | Verdict | Why |
|---|---|---|
| 1. BCGSC drop stands | concede | The re-run reproduces it (AUC 1.000, placebo max 0.91). We agree on the `fit_reason` sentence. |
| 2. Site grouping stands, only its basis is wrong | concede the split and remedy (a); dispute two of the reasons | See below. |
| 3. Flags by sample; drop TCGA-05-4245 | concede | Same remedy as my points 3 and 4. |
| 4. Site OR always trains (B) | concede | Same as my point 2. |
| 5. Colon and rectum merged on USE-5 | concede | Same as my point 1; the text should cite the source and the use case, not "only the site". |
| 6. `Selection Bias` stays, `fit_reason` rewritten | concede | Same as my point 5. |
| 7. Issues 7-10 stand; LEAK-9 protocol line | concede, one addition | See below. |

**Point 2, disputed in part.** Remedy (a) and "institution folds are not feasible without exceptions" stand. I
dispute two of the advocate's reasons that the grouping "removes the batch":

- **The LightGBM gap is not a clean measure of a submission batch.**
  - About 0.04 of LightGBM's 0.23-0.25 on the shipped folds is adrenocortical starvation, according to the devil's
    advocate. That is the problem both of us now fix with option B.
  - On the folds with OR in training, LightGBM scores 0.130-0.217 (split auditor, 6 splits). That overlaps the random
    0.134-0.149.
  - The linear model moves only from 0.099 to 0.111-0.119.
  - So after B the measured batch effect of a held-out code is small. The text should not quote 0.13 → 0.24 as the
    batch the grouping removes.
- **Colon against rectum at 0.453 is not evidence that the batch is unseen.** It is below chance because the held-out
  code's institution trains under the other label, so the hospital signal is seen and misleads.
  - With institutions held out, the pair scores 0.709.
  - The figure shows that a code does not hold out the hospital. It is the reason for point 1, not support for the
    grouping.
- **The task gamer's literature line** ("this split avoids it") was written from a kit that called the sites hospitals.
  It carries no weight on whether the hospital is held out.
- **Remedy, unchanged:** option (a). The rewritten text says "held out are site-and-study submission batches; the
  institution is in training for about 80% of test tumours". It quotes only the post-B numbers.
- **On the institution log losses of 0.39-0.61:** those numbers include classes with no training rows, so they measure
  infeasibility, not a harder honest score. I do not ask for institution folds.

**Point 7, conceded with one addition.**

- **Label-shift exploit.** I conceded too little in "Not argued". LEAK-9 has precedents of exactly this kind, where a
  model reads other test rows: `medical_facility_operational_data` and `spanish_motor_insurance_coverage_level_2022_2024`.
  The protocol line in the notes and `splits_comment` (each test row predicted from the training rows and its own
  features only) is the right remedy, with the data unchanged.
- **Read-length test.** Agreed: test before dropping. The test should cover both marks, not only the 45 bp
  clear-cell rows: the 49 bp reads are unique to lung adenocarcinoma (12 of 462).

**Text fixes.** I add the advocate's citation fix: name the GDC STAR TPM files (GENCODE v36) as the data used, and the
PanCanAtlas paper as the source of the task and the flags. This is a text fix, not a PROV-10 decision.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict**

Almost every count holds when recomputed from the raw files. The shipped table matches its description. The folds hold whole sites with every class on both sides. The metric is computable and does not saturate. No near-copy turned up.

One claim is refuted: the CUP-AI-Dx figures behind `fit_reason` and the `Selection Bias` assessment. Two text points are stale or loose.

**Refuted and unsupported, ranked**

1. **Refuted: the CUP-AI-Dx numbers (`fit_reason`, record Assessment 2026-12-02).** The text says "classifiers trained on TCGA primaries reach about 97% top-1 accuracy on them [the primaries]" and "96.7% on held-out TCGA primaries … the gap is the selection".
   - Zhao et al. 2020 (PMC7553237) report 96.70% on **394 TCGA metastatic samples** of 11 types (Results 4.2; Methods 2.1.1), not on held-out primaries. The training set was TCGA **and ICGC** primaries (18,217 samples), not TCGA alone. The 86.96% and 72.46% come from 23 (JAX) and 69 (Melbourne) FFPE clinical samples.
   - So by that paper, metastases of known origin from TCGA's own pipeline score about as well as primaries. The drop is between TCGA and the clinical FFPE series from other laboratories. That points at the laboratory and specimen shift, which `fit_reason` and the split already name ("the laboratory is not [held out]"), more than at primary-versus-metastasis selection.
   - What changes: the evidence for `Selection Bias` and the wording of `fit_reason`. The marker itself still rests on the row selection, which holds: 394 metastatic files dropped, 368 of them SKCM.
   - Mildest remedy: rewrite as "about 99% in cross-validation and 97% on TCGA metastases, but 87% and 72% on two small clinical FFPE series (23 and 69 samples)". Then attribute the gap to the clinical laboratory and specimen as much as to the selection.
2. **Stale numbers, measured before the shipped table existed.** The splits comment gives "0.193 → 0.244 linear, 0.143 → 0.299 LightGBM". The plate figures (+0.016 log loss, p 0.31/0.27) are measured on 28 types and 8,596 rows. The text labels them that way, so they are not wrong.
   - On the shipped 27 types and 7,846 rows, my linear baseline scores log loss 0.111 on repeat 0 (accuracy 97.2%, top-3 99.6%; PCA-200 of the 5,000 most variable log1p genes, LR C=0.05).
   - The shipped task is easier than the quoted numbers suggest.
   - Remedy: one line saying the shipped table's baseline is about 0.11 linear, or leave the numbers as they are.
3. **Loose wording, plate paragraph.** "For the classes held on one plate a signature … ranks … 0.92 (mesothelioma)". Mesothelioma sits on two plates (A40A 49, A34F 34). The same paragraph lists only adrenocortical, bile duct, carcinosarcoma and uveal melanoma as one-plate classes (each confirmed on one plate). Remedy: "held on one or two plates", or drop mesothelioma from that clause.
4. **Untested: the model-use numbers of the route, glioblastoma, kidney and BCGSC tests** (signature AUCs, recall shifts). I did not re-run them: each is a separate experiment, and the devil's advocate owns the decisions.
   - One independent cross-check is consistent with "models use it little": on the shipped repeat-0 folds, single-end endometrial and colorectal rows err at 0-1.6% against 2.5-5.4% for the other rows.
   - Of the 5 single-end errors across 6 fits, only 1 goes to the other single-end class.

**Claim table**

| # | Claim | Source | Test | Result | Evidence |
|---|---|---|---|---|---|
| 1 | 27 classes, 7,846 rows, 618 sites, 58,314 genes | task_summary, notes | shipped table | holds | audit.py: (7846, 58316), 27 classes, 618 sites |
| 2 | Class sizes 1,084 breast … 34 bile duct; 48 / 57 / 62 / 65 | target note | recount | holds | meta.out |
| 3 | 28 TCGA projects in the rows | task_summary.row | 33 − 4 BCGSC − GBM | holds | COAD+READ merged gives 27 classes |
| 4 | 11,505 files; 10,308 primary of 10,122 patients; 394 metastatic, 368 SKCM; SKCM 103 primaries | notes, assessments | GDC listing | holds | meta.out |
| 5 | 183 Do_not_use, 221 pathology, 398 patients leave; 73 prostate RNA degradation, 39 NSCLC NOS | notes | annotations | holds | meta.out, meta2.out (LUAD also 14 LCNEC; PRAD 88 pathology in all) |
| 6 | 145 patients with 2-3 files; 9,724 after one per patient | notes | recount | holds | meta.out |
| 7 | BCGSC-only: 1,128 = ESCA 173, STAD 388, OV 416, LAML 151; all but 5 OV at BCGSC; no other type at BCGSC | notes, decision | centre codes | holds | 5 OV at centre 41; 0 other types at 13/31 |
| 8 | GBM 284 = Broad 155, total-RNA 128, other 1; LGG 512/514 at 48 bp | notes | centre, read groups | holds | meta.out |
| 9 | Kidney 50 bp: KIRC 453/515, KIRP 13/279, KICH 0/65; 62 KIRC remain (54/7/1 at 48/45/76 bp) | notes | read groups | holds | meta.out |
| 10 | 76 bp single-end only in endometrial (355/528) and colorectal (248/597), 603 rows | notes | is_paired_end | holds | meta.out (other 76 bp rows are paired-end) |
| 11 | 50 bp: 1,010 of 1,065 rows in breast (797) and lung squamous (213); 4 LUAD | notes | read groups | holds | meta.out |
| 12 | Every shipped tumour from UNC poly-A except 2 lung total-RNA | notes | centre codes | holds | centre 07: 7,844; 41: 2 (LUAD 1, LUSC 1) |
| 13 | Every site of one type; sites hold 1-162 patients; fewest sites: KICH 4, ACC 5 (71 at one), UVM 6 | notes, grouping, decision | recount | holds | meta.out |
| 14 | 198 plates, 111 of one type (3,336 rows); ACC, CHOL, UCS, UVM each on one plate | notes | barcodes | holds | meta.out |
| 15 | Mesothelioma among the "classes held on one plate" | notes | recount | wording loose | MESO on 2 plates (see 3 above) |
| 16 | 92-100% of a fold's test rows share a plate with training | splits comment | 60 splits, aligned rows | holds | align.py: 92.4%-99.96% |
| 17 | 206 test sites a fold, 2,041-3,135 test rows, no site overlap, every class on both sides | splits comment | 60 splits | holds | audit.py folds.csv |
| 18 | ACC trains on 3-7 in its fold; bile duct ≥9; KIRC 27-53 | splits comment | 60 splits | holds | min 3 / 9 / 27, max KIRC 53 |
| 19 | TPM sums to 10^6 per row | features note | row sums | holds | 999,999.97 to 1,000,000.03 |
| 20 | 46% of cells zero; no constant column | features note | count | holds | 45.7%, 0 constant |
| 21 | 90% / 9% / 0.9% of non-zero values with 4 / 3 / 2 decimals | features note | 200k sample | holds | 0.900 / 0.090 / 0.009 |
| 22 | No gene copies another | features note | by construction (`exact_copy_columns` in `_clean`) | holds | the bundle check skipped duplicates for the cell budget |
| 23 | No row is a copy across the split | implied | max Pearson r, log1p 5,000 genes, all rows | holds | max r 0.985 (LGG pairs, different patients); 4 pairs >0.98, all LGG |
| 24 | Nothing clinical enters | task_summary.known | columns | holds; note | XIST, RPS4Y1 and DDX3Y ship, so sex is readable from expression. That is known at the prediction point and not a leak, but "no … sex" is true of fields, not of information |
| 25 | Source names CUP as a clinical use (Discussion) | notes, use_case | Hoadley 2018 PMC5957518 | holds | Discussion: subclassification "might further improve the management of the 1%–3% … cancer of unknown primary (CUP)" |
| 26 | Source trains no classifier; metric fallback `log_loss` | metric | paper | holds | unsupervised clustering only; no accuracy reported |
| 27 | EB++ fitted over all samples, centres and platforms | notes | STAR Methods | holds | adjusts platform (GAII/HiSeq), centre (mRNA) and PRAD plate; UNC GA samples (UCEC, COAD, READ) adjusted, which matches the single-end route |
| 28 | Macro ROC AUC saturates (0.998-0.999 linear); log loss spreads models | metric note | repeat-0 baselines | holds | linear macro AUC 0.997-0.999; log loss 0.09-0.13 linear vs 0.13-0.45 for an untuned LightGBM |
| 29 | Metric computable on every fold | MET-2 | dummy prior with kit scorer, 60 splits | holds | 3.80-3.91 on every split; no scoring columns needed |
| 30 | Shipped rows are pathology-reviewed PanCanAtlas aliquots | fit_reason, selection note | annotation join | holds (near) | 9 of 7,846 shipped aliquots are not in the PanCanAtlas RNA annotations (LUAD 5, BRCA 2, LUSC 1, BLCA 1) |
| 31 | CUP-AI-Dx: about 97% on TCGA primaries, 73-87% clinical; gap = selection | fit_reason, Assessment 2026-12-02 | Zhao 2020 PMC7553237 | **refuted** | 96.7% is on 394 TCGA metastases; trained on TCGA+ICGC; clinical series of 23 and 69 FFPE samples |
| 32 | Model-based numbers of the route, plate and site tests (28-type era) | notes, splits comment | not re-run | untested | labelled with their measurement basis; shipped baseline is lower (0.111 linear) |
| 33 | License: GDC open access, NIH GDS terms | sources | not re-read | untested | the record lists "the text of the GDC data-use terms" as not checked |
| 34 | Data Release 46.0 dated 2026-08-10 | download_description | not checked | untested | |

**Implied claims**

- **Features known at the prediction point:** yes. The features are expression only.
- **Split fits the use case:** the site split holds out hospitals. The centre is not held out, and the text says so.
- **Target is the real-world target:** the TCGA project, pathology-confirmed. Merging COAD and READ is a choice the text explains.
- **No cross-split copies:** confirmed (row 23).

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Verdict**

One cleaning error, no leak. The source's quality flags are applied per RNA aliquot, so 6 shipped tumours whose
flagged aliquot was dropped come back through a second, unannotated aliquot of the same tumour sample (an FFPE pilot
library, a re-sequencing plate or the 2024 total-RNA run): 4 `Do_not_use` (a DCIS that is not invasive, a
non-muscle-invasive bladder cancer, two prior malignancies) and 2 lung tumours the working group's pathology review
excluded (NSCLC NOS; favour LCNEC). Every gene family is fine as a feature; none needs dropping. The two lung tumours of
the 2024 total-RNA re-sequencing are on another TPM scale (a question). The sequencing-route signal of the kept
single-end tumours sits in every gene family, so no family-level drop would remove it.

**Files of the release**

| file | read by `_load_raw` | reason given if left out |
|---|---|---|
| GDC STAR-Counts files (open, TCGA) | yes (primary tumours only) | normals, metastases, recurrences, new primaries: not the task's sample (curation notes) |
| GDC listing JSON, RNA-seq read groups JSON | yes | - |
| `merged_sample_quality_annotations.tsv` | yes | - |
| `EBPlusPlusAdjustPANCAN_IlluminaHiSeq_RNASeqV2.geneExp.tsv` | no | batch-corrected over all samples (LEAK-30) |
| TCGA-CDR clinical table, `clinical_PANCAN_patient_with_followup.tsv` | no | prediction point: expression only, no clinical field |
| the other columns of each STAR file (counts, stranded counts, FPKM, FPKM-UQ) | no | `tpm_unstranded` chosen (a per-sample scale; UNC's libraries are unstranded) |

No file left out without a reason.

**Column table**

| column / family | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| `cancer_type` (target) | TCGA project, colon + rectum merged, 27 classes | - | categorical, words; 6 rows carry a label the source's own review put in doubt (problem 1) | cleaning problem | the record's quality-flag decision; CLEAN-1 |
| `site_group` (group) | tissue source site, barcode characters 6-7, 618 levels | not a feature (task.json `group_columns`) | categorical, "site XX" | fine | - |
| 58,314 gene columns, all | `tpm_unstranded` per GENCODE v36 gene, `<name>_<Ensembl id>` | yes: measured on the sample | float64, no NaN, no negative, every row sums to exactly 1,000,000 TPM; 45.7% zero; dtype probe 0 of 10,000 sampled flagged; no exact duplicate rows; no row pair above Pearson r 0.985 (5,000 most variable genes; the top 4 pairs are lower-grade gliomas of different patients) | fine | - |
| chrY, not PAR (494 genes) | Y-chromosome genes | yes (patient sex is known; the use case's biopsy carries it too) | the 44 `_PAR_Y` copies are all-zero and dropped (0 ship) | fine | - |
| XIST / TSIX / JPX (3) and the 7 Y markers (RPS4Y1, DDX3Y, KDM5D, UTY, EIF1AY, USP9Y, ZFY) | sex | yes | sex profile agrees with every sex-specific class: 0 of 405 prostate and 0 of 149 testicular tumours female, 0 of 528 endometrial, 57 carcinosarcoma and 300 cervical tumours male; 13 breast tumours male (male breast cancers exist in TCGA BRCA). The 8 genes alone: log loss 2.546 against a prior 2.977 (accuracy 0.26) | fine; the curation notes' "no clinical field (sex ...)" is exact for the inputs, but sex is readable from them | - |
| chrX (2,327) | X genes | yes | - | fine | - |
| chrM (37: 13 protein coding, 22 Mt_tRNA, 2 Mt_rRNA) | mitochondrial transcripts | yes | median 18% of a row's TPM (chromophobe kidney 55%, oncocytic); the 37 alone: log loss 1.84 against 0.57 for 37 random protein-coding genes | fine (biology: mitochondrial content tracks tissue) | - |
| ribosomal proteins RPL/RPS (82) | | yes | 5.4% of TPM; alone 0.51 against 0.30 random | fine | - |
| rRNA + rRNA pseudogenes (514) | poorly captured by poly-A | yes | 0.007% of TPM; alone 1.04 against 0.15 random | fine | - |
| snRNA (1,823), snoRNA + scaRNA (770), miRNA (1,472), misc_RNA (1,988: 7SK, Y_RNA ...) | non-polyadenylated small RNAs; in poly-A libraries their reads come mostly from host and overlapping transcripts | yes | each well under 0.1% of TPM in the poly-A rows; alone 0.37-0.62 log loss against 0.12-0.14 random: they carry class signal, less than as many protein-coding genes | fine | - |
| replication histones (69) | non-polyadenylated mRNAs | yes | alone 0.90 against 0.35 random | fine | - |
| IG / TR genes (644) | immune infiltrate | yes | alone 1.23 against 0.14 random | fine (biology) | - |
| TEC (1,011), lncRNA (16,320), pseudogenes (14,892), protein coding (19,563) | | yes | TEC alone 0.22 (as informative as random protein-coding) | fine | - |
| rare genes (264 non-zero in at most 5 rows; 2,772 in at most 1%) | | yes | alone 3.33 and 3.81 log loss (worse than the prior); of 709 genes non-zero in 2-20 rows, 0 sit on one plate, 1 at one site, 8 in one class (1, 0, 3 with rows permuted): no plate or site fingerprints | fine | - |
| genes all-zero in a training side, non-zero in its test side | | - | 25, 44, 33 in the three folds of repeat 0 | fine (no effect) | - |
| all-zero genes (2,346, dropped) | | - | dropped by counts over the shipped rows (CLEAN-5; choosing columns by counts over the table is ordinary, CLEAN-8) | fine | CLEAN-5, CLEAN-8 |

No time dimension, so the by-period missingness check (step 4) does not apply. No sample weight.

**Route signal by family (information for issues on the kept single-end route)**

Within the colorectal and endometrial tumours (the two classes with both layouts; 5 folds grouped by site),
single-end against paired-end from one family alone: Mt_tRNA 1.000, ribosomal proteins 1.000, misc_RNA 0.999, snRNA
0.999, chrM protein coding 0.992, replication histones 0.984 (ROC AUC). The route is written into the abundant
protein-coding families as much as into the small non-polyadenylated RNAs, so dropping a gene family is no remedy for
it; the remedies stay the rows (drop or keep with the note), as the curation notes weigh them.

**Problems, ranked**

**1. Cleaning error: 6 tumours the source's quality review excluded ship through a second aliquot**

`flagged_aliquots` drops the flagged RNA aliquot, and `one_file_per_patient` then takes the patient's other file. For 6
shipped rows the other file is another aliquot of the same tumour sample (barcode characters 1-15), absent from the
PanCanAtlas annotations, so no flag reaches it. The reasons are about the tumour or the patient, not the aliquot:

| row | shipped aliquot | flagged aliquot of the same sample | flag | reason |
|---|---|---|---|---|
| 16 | TCGA-A7-A0DC-01B-04R-A22O-07 (FFPE pilot) | -01A-11R-A00Z-07 | Do_not_use | DCIS, not invasive (outside the BRCA protocol) |
| 2174 | TCGA-44-6147-01A-11R-A278-07 | -01A-11R-1755-07 | Do_not_use | prior malignancy |
| 3547 | TCGA-44-2668-01A-01R-A278-07 | -01A-01R-0946-07 | AWG pathology | NSCLC, NOS (neither LUAD nor LUSC) |
| 3770 | TCGA-44-3918-01A-01R-A278-07 | -01A-01R-1107-07 | AWG pathology | NSCLC, favour LCNEC |
| 3823 | TCGA-BL-A0C8-01A-11R-A277-07 | -01A-11R-A10U-07 | Do_not_use | non-muscle-invasive pT1 bladder cancer |
| 6935 | TCGA-21-1070-01A-01R-A96U-41 (2024 total RNA) | -01A-01R-0692-07 | Do_not_use | prior malignancy treated with chemo and radiation |

Rule: the record's decision that both flags stay dropped (their label or RNA is in doubt by the source's review); two
of the six are labelled lung adenocarcinoma though the working group could not call them one. Mildest remedy: apply
the flags by tumour sample (drop every file whose first 15 barcode characters match a flagged RNA-seq aliquot), 6 rows,
7,846 to 7,840; the counts in `task_summary.row`, the curation notes and the decision table move with it. (9 shipped
rows are not in the annotations at all; these 6 are the ones with a flagged sibling.)

**2. Question: the two 2024 total-RNA lung tumours are on another TPM scale**

Rows 5070 (TCGA-05-4245, lung adenocarcinoma, its only primary file) and 6935 (TCGA-21-1070, lung squamous; problem
1 drops it). In these Ribo-Zero libraries misc_RNA (7SK, Y_RNA) holds 52% of the row's TPM and protein-coding genes
36%, against 0.06% and 93% in the poly-A rows, so every protein-coding gene reads about 2.6 times lower (TPM sums to a
million per file). The curation notes name these two rows but not the scale. Options: (a) drop TCGA-05-4245 (one row;
the same route made the glioblastomas leave, and no poly-A file of it exists); (b) keep with a sentence in the notes
on the scale. Recommendation: (a), since after problem 1 it is the single row of that route and its every gene sits off
the scale of its class; a model sees it as an outlier, not as a lung tumour. Weight: one row, no effect on the score.

**3. Note: 4 FFPE rows**

4 shipped rows are FFPE samples on the GDC (3 breast, 1 cervical); one is row 16 of problem 1, the other 3 are their
patient's only primary file. Another preservation route in 3 rows of 2 classes that also hold frozen tumours; nothing
to change, worth one clause in the notes if the curator wants the routes complete.

**Checked and fine**

Target and group columns, dtypes, TPM scale and sums, sex genes against sex-specific classes, mitochondrial, ribosomal,
small-RNA, histone, immune and rare-gene families, the all-zero drop and the PAR_Y copies, exact and near duplicate
rows, genes unseen in a training side, the release's files.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict**

**Right with notes.** The leaf, the group id and the regime fit the use case. One problem the splits comment names
but does not weigh: in a third of the splits the adrenocortical class trains on 3 to 7 tumours, and those folds
carry a large, model-family-specific share of the log loss.

**Tree walk**

- Collection type: the record's tag `Experimental Results` (a closed set of banked specimens measured under one
  protocol). [EXP.meets]: the use case types a cancer of unknown primary from any hospital, so the model meets
  another site → Place step.
- [PLACE.several]: 618 tissue source sites; the enough-groups check holds literally (every one of the 60 splits has
  all 27 classes on both sides, recomputed) → **L-PLACE.groups**, `UnseenGroup`.
- The definition names `split_leaf = "L-PLACE.groups"` and ships `UnseenGroup` grouped on `site_group`: same leaf.
- Group id: TCGA barcode characters 6-7, a true recorded id (not a cluster or hash); labels per group (each site one
  type), one prediction per row, context none. One row per patient (147 multi-file patients collapsed), so no
  patient spans the split. Time: none recorded, banked specimens; no time probe needed for the question the split
  answers (plates as the time-like batch are treated below).
- Borderline: the adrenocortical class is in substance a one-place class (71 of 78 at site OR; the others at PK 4,
  P6, OU, PA 1 each). The tree's answer for classes one place holds alone is L-PLACE.sets (those rows always train,
  as for cns, sarcoma and treehouse); here the class passes the enough-groups check on 7 rows. See finding 1.

**Findings, ranked**

**1. The adrenocortical folds: 3-7 training rows, 8-17% (linear) and 17-59% (LightGBM) of a fold's log loss (P4, SPLIT-1 / TP-5; L-PLACE.sets analogue)**

Training rows of a tested class in its split (60 splits, `train_counts.csv`):

| training rows of the tested class | splits | class | tested rows of it per split | share of the split's test rows |
|---|---|---|---|---|
| 1-3 | 5 / 60 (r2f0, r5f1, r11f0, r13f0, r14f0) | adrenocortical only, 3 rows from 3 sites | 75 | 2.4-3.1% |
| 4-7 | 15 / 60 | adrenocortical (6 or 7 rows) | 71-72 | 2.3-3.2% |
| 8-10 | 3 / 60 | cholangiocarcinoma (9-10) | 24-25 | ~1% |
| 11-20 | 10 more | cholangiocarcinoma, melanoma (16) | | |

No class other than the adrenocortical one ever drops below 9 training rows. Every time site OR is in a test fold
(20 of 60, by the stratified group draw) the class trains on the 3-7 tumours of the other four sites.

Loss share of the adrenocortical rows in those 20 splits (`accshare.csv`):

| model | ACC training rows | splits | fold log loss | without the ACC rows | ACC row loss | ACC share of loss | ACC recall |
|---|---|---|---|---|---|---|---|
| linear | 3 | 5 | 0.124 | 0.108 | 0.66 | **15.0%** (12.5-17.5) | 0.88 |
| linear | 6-7 | 15 | 0.117 | 0.111 | 0.36 | 8.5% | 0.95 |
| LightGBM | 3 | 5 | 0.411 | 0.274 | 5.18 | **34.8%** (27-41) | 0.35 |
| LightGBM | 6-7 | 15 | 0.283 | 0.196 | 3.4 | 33% (17-59) | 0.42 |

For reference, the repeat-0 folds without site OR in test score linear 0.090 / 0.114 and LightGBM 0.127 / 0.180
(claim auditor's `baselines.csv`).

The starved class also hurts the other rows under LightGBM: in r2f0 23 non-ACC tumours (mostly liver and chromophobe
kidney) are called adrenocortical with p_true at the 1e-15 floor (loss ~34 each); their excess loss over the same
rows with site OR training is 751 units over 2,666 rows. So the fold's non-ACC loss rises from 0.130 to 0.412.

Alternative tested (option B below), same folds with site OR's rows moved to training (never tested): linear
0.097-0.128, LightGBM 0.130-0.217 (6 splits), the 1-4 remaining ACC test rows scored at recall 1.0.

Why it matters: a deployed model trains on all 78 adrenocortical tumours. The 20 folds score it on 3-7, so a third
of the splits partly measure few-shot calibration of one class, not transfer to a new hospital. The effect is
model-family-specific (linear keeps recall 0.93, untuned LightGBM falls to 0.41 and emits confident false
positives), so it moves the gap between families, not only the level. The splits comment states the 3-7 count but
not its weight. Per row share it is smaller than cns (2.4-3.1% of rows here against 12%) but the LightGBM share
(~35%) is close to cns's 43%.

Options:
- **A. Keep, with the numbers in the splits comment** (rows, splits, loss share per family). No change to the task.
- **B. Site OR always trains (L-PLACE.sets handling of a class one place holds)**: the fold draw keeps OR in
  training; ACC is tested only on its 7 tumours from other sites (each fold still holds ACC on both sides if the draw
  is stratified over the 4 other sites; to check at build). Removes the 3-7-row folds; ACC test rows fall from
  71-75 in a third of splits to 1-4 per split.
- **C. Split site OR by patient** (as the leukaemia's single site was before it left): keeps ACC tested in volume
  but tests those 71 at a known site, the leak the site split exists to remove.

Recommendation: **B**, since the test rows of a new hospital then train on the class as deployment would, and it is
the tree's handling of a class one place holds (L-PLACE.sets precedents: cns, sarcoma, treehouse). A is acceptable
if the curator weighs ACC's test coverage higher; C is not, it reintroduces the site leak for one class.

**2. Kidney chromophobe trains on 2 sites in some splits (note only)**

Minimum training sites per class over the 60 splits: chromophobe 2, adrenocortical 3, uveal melanoma 4, lymphoma 5.
Training rows stay at 23 or more for every class except ACC and bile duct, so no loss test was run. Mention in the
splits comment alongside finding 1 if it is rewritten.

**3. Not held out, already stated: sequencing centre and plates**

The centre (every test tumour's centre in training) and the plates (92-100% of test rows share a plate with training;
claim auditor recomputed 92.4-99.96%) are named in the time basis, task summary and splits comment with the
measurements against holding them out (plate + site one component of 8,191 rows; plate folds empty 4-6 classes).
Nothing new found; the plate numbers are from the 28-type table (labelled so). No re-run.

**4. Stale model numbers in the splits comment (minor, shared with the claim auditor)**

"0.193 → 0.244 linear, 0.143 → 0.299 LightGBM" for site vs random are from the 28-type table (labelled). On the
shipped 27 types the linear baseline is 0.111 on repeat 0. A re-measure of the random-vs-site gap on the shipped
table would refresh it; not a split error.

**Checked, nothing found**

- Leaf matches the walk; group id is recorded, not derived; labels per group; no site in both sides (60 splits).
- Every class on both sides of every split; 206 test sites a fold; test rows 2,041-3,135 (claim auditor, folds.csv).
- No patient repeats (one file per patient); no near copies across the split (claim auditor: max r 0.985, LGG pairs
  of different patients).
- Regime: new hospital, banked specimens, no time; `UnseenGroup` fits the use case.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

**Verdict**

**Fit: approximate (agree with the definition).** The task is the closed-set classifier inside a real clinical test
(the 92-gene CancerTYPE ID, the Tissue of Origin test, whole-transcriptome RNA panels), but it is trained and tested on
resected, untreated, high-purity primaries instead of metastatic biopsies, and its 27 classes leave out three of the
common true origins of CUP. Ship as is; one wording gap (ranked 2 below) is worth adding to `fit_reason`.

**Metric: partly scores my decision; keep `log_loss`.** I act on a ranked list with a confidence (top-1, top-3), and
log loss scores that list's probabilities by a strictly proper rule (MET-8); no source fixes a threshold, a k or a
cost (MET-6, MET-7), so top-k accuracy would be a habit of the field, not a fixed decision.

**The five questions, as the pathologist**

1. **Inputs at the moment.** I have the RNA profile (the test's input) and, always, the patient's sex and age, the
   biopsy site, the histology and the IHC panel. The task gives expression only (`known`: nothing clinical). Correct
   for this data: in TCGA the biopsy site *is* the primary organ, so it would be the label (USE-3); sex and age are
   legitimate (USE-6) but sex is read from XIST/Y-genes anyway, so dropping them costs nothing. The one input I would
   have and the task cannot give is the host tissue: a liver, lymph-node or bone biopsy carries the host organ's
   expression, which a primary resection never does.
2. **Target.** The TCGA project is a pathology diagnosis made by a separate work-up of the primary, so it is ground
   truth for me (USE-1, the lung_adenocarcinoma_metastasis amendment: the expression test as second opinion), not a
   cross-check. Its resolution is close to what I act on: site-specific treatment follows organ plus histology
   (lung adeno vs squamous, three kidney types), and colon+rectum as one colorectal class is how a CUP with a
   colorectal profile is treated (USE-5). I want a probability per class, which is what the clinical reports give.
3. **Row and test data.** One tumour per patient is one test order: matches. Held-out hospital sites mirror a tumour
   from a hospital the vendor never saw, which is real. What I actually face differs more: a metastasis, often FFPE
   and small, and another laboratory; the definition names the laboratory gap (`split`, `fit_reason`).
4. **Would I use it?** As a second opinion only, and only after a validation on metastatic CUP-like specimens
   (published TCGA-trained classifiers fall from about 97% top-1 on held-out primaries to 73-87% in clinical series,
   the record's 2026-12-02 assessment; the 92-gene assay reports 87% blinded, similar in metastatic and limited
   samples). I would distrust any confident call where the true origin may be outside the 27 classes (below).
5. **Metric.** See Verdict. A per-row mean weighs classes by TCGA's enrolment (breast 13.8% of rows, 1,084 of 7,846;
   cholangiocarcinoma 34), not by how often each origin presents as CUP, but no source fixes a CUP prevalence and I
   would not invent weights (MET-7). Macro ROC AUC saturates (0.998-0.999, curation notes), so it is no alternative.

**Gaps between the dataset and the real decision, ranked by how much they change the task**

1. **Specimen: resected primaries for metastatic biopsies** (named: `Selection Bias`, `fit_reason`). The largest gap
   and the reason the fit is approximate (USE-8, the selection-bias paragraph: the setting does not share it). No
   change: nothing in this source fixes it. Considered and rejected: adding TCGA's 394 metastatic files as rows; 368 of
   them are melanomas, so "host lymph-node/skin signal" would become a melanoma shortcut.
2. **The label set misses common CUP origins; the commonest are the smallest classes.** Pooled autopsy series find the
   CUP primary in lung 27%, pancreas 24%, hepatobiliary 8%, kidney 8%, then bowel, genital tract and stomach
   (Pentheroudakis 2007); the 92-gene prospective trial predicted biliary 18%, urothelium 11%, colorectal 10%, NSCLC 7%
   (Hainsworth 2013). Here stomach, oesophagus and ovary are gone (BCGSC-only), clear-cell kidney keeps 62 tumours, and
   pancreas (151) and bile duct (34) are among the smallest classes, while classes that almost never present as CUP
   are among the largest: lower-grade glioma 514 (does not spread outside the CNS), thyroid 500 and prostate 405
   (settled by thyroglobulin/PSA stains), plus thymoma, PCPG, germ-cell and uveal melanoma. A closed-set model forces a
   gastric or ovarian CUP into another class. `changes` lists the drops; `fit_reason` names only the glioblastomas and
   clear-cell kidney. This is a wording gap, not a reason to change the rows (the drops follow LEAK-39).
   Options: (a) add to `fit_reason` that the stomach, oesophageal and ovarian tumours (common CUP origins) are not
   among the classes, so the set is closed without them; (b) leave as is, since `changes` already lists them.
   **Recommend (a)**: the gap concerns the use case's fit, and `fit_reason` is where a reader judges it.
3. **Laboratory and preservation not held out** (named in `split` and `fit_reason`). No change possible on this data.
4. **Clinical context absent** (sex, age, biopsy site, IHC). Correct for this data (gap 1 explains why), no change.

**Side finding (not in the definition)**

The participant kit's `task.md` states the prediction point as "a pathologist holds the RNA-sequencing expression
profile of a newly resected tumour and has to name its cancer type, before any further work-up". That contradicts the
definition's use case: for a resected primary the organ is known from the operation, which would make the task a
cross-check of a known label (USE-1, lung_cancer's retired histology). The wording is not in `dataset.py` or
`README.md` (grep found it in neither), so it comes from the kit's preparation; whoever reads the kit (the task gamer)
gets a weaker framing than the record. Options: (a) fix the kit generator's text for this dataset to the definition's
use case; (b) ignore, the kit is internal. Recommend (a) if the kit text is reused anywhere outside this round.

**What an expert in the domain would change**

Only the `fit_reason` sentence of gap 2. The rest (expression-only inputs, site holdout, colorectal merge, log loss)
is what I would choose for a benchmark built from primaries.

**Sources**

- Definition and data: the definition; class counts from the shipped `cancer_type` column (7,846 rows, 27 classes).
- Pentheroudakis et al. 2007, Eur J Cancer, pooled autopsy series of CUP: https://pubmed.ncbi.nlm.nih.gov/17698346
- Hainsworth et al. 2013, J Clin Oncol 31:217, 92-gene assay-directed therapy:
  https://ascopost.com/issues/january-15-2013/gene-profiling-directs-site-specific-therapy-for-carcinoma-of-unknown-primary-site/
- 92-gene assay in cytology and limited tissue (87% blinded accuracy; metastatic 90% vs primary 93%):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC5053644 ; https://www.hologic.com/hologic-products/tests/cancertype-id
- CUP-AI-Dx (Zhao et al. 2020), TCGA-trained: 98.5% CV, 96.7% held-out TCGA, 87.0% and 72.5% clinical:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7553237 (quoted from the record's assessment, not re-read)
- Rules: USE-1, USE-3, USE-5, USE-6, USE-8; MET-1, MET-6, MET-7, MET-8, MET-10.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: include with changes.** Real, correctly labelled data; no leaking column; honest grouped split. But near ceiling, the cohort is an undocumented TCGA subset, and the table doesn't match the linked source.

Checked: 7,846 rows, 58,314 float gene columns (`SYMBOL_ENSG…`), target `cancer_type` (27 classes), `site_group` (618). No missing, negative, constant columns or exact duplicate rows; rows sum to 1e6 (±25): TPM.

Baseline: log1p, top 2,000 genes by variance, standardised, multinomial LR (C=0.1), 3-fold.

| Split | Accuracy per fold | Balanced accuracy per fold |
|---|---|---|
| Grouped by site_group, seed 0 | 0.974 / 0.978 / 0.973 | 0.964 / 0.971 / 0.955 |
| Grouped by site_group, seed 1 | 0.981 / 0.974 / 0.973 | 0.973 / 0.959 / 0.952 |
| Stratified random | 0.980 / 0.976 / 0.984 | 0.959 / 0.964 / 0.972 |

**Concerns, most serious first**
1. **Near ceiling.** Untuned linear 97.7% accuracy (macro-F1 0.96) on held-out sites; PRAD, THCA, BRCA, colorectal, LGG F1 ≥ 0.996. Remaining errors are close pairs:

| True → predicted | Errors |
|---|---|
| LUAD ↔ LUSC | 13 + 18 |
| HNSC → LUSC | 9 |
| UCS → UCEC | 11 of 57 |
| CHOL ↔ LIHC | 4 + 5 |
| KIRC → KIRP | 7 |
| CESC → UCEC | 9 |

   Score with log loss or macro-F1, or label it easy and very wide; a metastatic / unknown-primary version would be harder and closer to use.
2. **Undocumented TCGA subset.** 27 classes, 7,846 rows vs 33 projects, ~10.5k primaries. GBM, OV, STAD, ESCA, LAML missing; KIRC 62 rows vs ~530; SKCM 103 (primaries only). Missing projects remove the hardest confusions. Document the inclusion rule; restore rows if a download artefact.
3. **Data don't match the linked source.** ENSG ids to ENSG00000288xxx, TPM over 58k genes = GDC harmonised STAR (GENCODE v36); the linked PanCanAtlas paper uses batch-corrected RSEM, ~20.5k genes. Cite the GDC files/release, or rebuild from the PanCanAtlas matrix.
4. **Width and preparation.** 1.7 GB, 58k columns; 2,772 non-zero in <1% of rows (lncRNA, rRNA, snoRNA); raw skewed TPM. Results would mostly reflect feature screening. Suggest log2(TPM+1) and dropping near-empty genes, or protein-coding only (~19k).
5. **Grouped split sound but thin for some classes.** Each site_group maps to one class. KICH 4 sites, ACC 5 (91% from one site: ~7 ACC left for training when it is tested), UVM 6. Site effect weak after log: site within BRCA 0.25 vs 0.16 majority; grouped vs random differ < 1 point.
6. **No copies.** Closest pair r 0.984 (3 LGG samples, same site, one group).

Use case: tissue of origin is a real research use (CUP), but every sample is a primary of known organ: pattern recognition rather than a real decision.

**Not checked**
GDC/PanCanAtlas files not downloaded (pipeline, release, inclusion inferred); no patient ids (one per patient unconfirmed); no GBDT or all-58k model.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict:** hard to game. Only gain: test-time label-shift adaptation (class mix estimated from the test rows), log loss 0.102 → 0.092 (~9%). No format, order, copy or batch artefact beats the honest model.

**Baselines**

| Model | log_loss mean (sd, range) | Accuracy |
|---|---|---|
| Class prior | 3.109 (0.088) | - |
| Format/depth features only (LightGBM) | 2.910 (0.169) | 0.21 |
| LightGBM untuned, top-2000 genes (6 splits) | median 0.27; mean 3.23 (r1f2 diverged to 17.9) | 0.88 |
| Same + random column | r0f0 0.275 vs 0.294; r1f0 0.1275 vs 0.1280 | - |
| **LR on log1p TPM, top-5000 train-variance genes, standardised, C=0.01 (honest)** | **0.102 (0.020, 0.068-0.143)** | 0.975 |
| Same, C=1 / C=0.001 | 0.140 / 0.149 | 0.973 / 0.969 |

**Exploits**

| # | Exploit | Honest | Exploited | Gain (per split) | Deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | EM label-shift adaptation (Saerens et al.) of the test prior, reweight probabilities (exploit2.py) | 0.1018 | 0.0923 | 0.0095 mean (-0.0005 to 0.0265), better on 11 of 12 | No, one sample at a time; only a lab with many samples could estimate its case mix | protocol rule: one prediction per row, no statistics of other test rows (or runner predicts one at a time / shuffled mini-batches); data unchanged |

Mechanism: every site holds one cancer type (618 sites, purity 1.00) and folds hold out whole sites, so test prior differs strongly from train prior (L1 0.49); EM recovers the test prior (L1 0.022); oracle with the true test prior 0.0906.

**Flaws hurting an honest model**
None: every class has training rows on all 60 splits; no exact duplicates.

**Found nothing**
- Formats: TPM sums to 1e6, 4 decimals, no NaN; depth/format alone 2.91 vs prior 3.11; adds nothing over expression.
- Row order: next-row same label 6.22% vs 6.23% chance.
- Copies: median max test-train correlation 0.74; 26-114 test rows per split > 0.95 (97% LGG), already predicted right (0.0008); blending nearest-train label hurts (0.103 at w 0.1, 0.111 at w 0.3).
- Recovering the held-out site: site-pooling oracle 0.054; nearest-5 same-site share 32% (expression), 28% (residuals), 6% (depth) vs 1.7% chance; smoothing hurts (0.127-0.176; residual a=0.2 0.139).
- Temperature: T 0.7 → 0.106, T 1.3 → 0.126 vs 0.102 (well calibrated).

**Not checked**
48 of 60 splits; train-vs-test classifier; row selection (27 types; KIRC 62 vs >500; GBM, OV, STAD, ESCA absent; reason not in kit); lookup in GDC TPM files (any public dataset). Web: arXiv 2611.00477 (published TCGA classifiers used random splits with site confounded; this split avoids it).

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

**Verdict**

One departure: the site split departs from `sarcoma` (the same TCGA collection, same curator, random by patient kept
2026-11-12 and 2026-11-18). A reason is stated (the use case), and the data has facts that set the case apart, but
neither record names them against the other. Everything else is consistent with the rules and the siblings.

**Per decision**

| # | Decision (CC date) | Rule(s) | Finding | Closest precedents |
|---|---|---|---|---|
| 1 | Four BCGSC-only types dropped (12-03) | LEAK-39, LEAK-15, LEAK-30 | consistent | LEAK-39's text: "the class when the route carries all of it" is removed when models use it; route recognised at ROC AUC 1.000 in unseen tissues, errors stay on the centre's side. The LEAK-39 Cases row for a sequencing route in a pooled tumour collection is this dataset. Contrast cases kept with no measured shortcut: `treehouse_pediatric_tumor_type` (12-03, study lean 0.009 vs 0.004 etc.), `cns_tumor_methylation_classification` material (12-03, log loss 0.64 vs 0.65). Shortcut sizes differ by orders of magnitude, so not opposite outcomes on like facts. |
| 2 | Glioblastomas dropped (12-07) | LEAK-39 | consistent | Same rule and reasoning as #1; shortcut large (150 of 155 Broad GBMs called LGG vs 9 and 24 in the placebo). |
| 3 | Kidney 50 bp runs dropped on both sides (12-07, confirmed 12-09) | LEAK-39 | consistent | "the route's rows dropped" when models use it: 73/88 calls to papillary vs 29/62 placebo. |
| 4 | Single-end endometrial/colorectal kept with marker (12-09) | LEAK-39 (small shortcut, curator's call), LEAK-13 | consistent | Recall drop 0.01 to 0.04, recorded as the rule asks. Same band as `sarcoma_methylation_classification` array route (12-09, kept, within-diagnosis gap 0.099, SE 0.038). Large shortcuts go and small ones stay with the marker, across all four tumour collections. |
| 5 | Plates kept with note (12-09) | LEAK-13, SPLIT-29 | consistent | Log loss +0.016 when plate-sharing training rows are removed; errors do not follow plates (p 0.31/0.27). Same handling as `sarcoma` (plate recoverable only from the GDC, noted). |
| 6 | Colon and rectum merged (12-02) | TP-7, USE-5 | consistent | `sarcoma` MFS + UPS merged (Lennart 10-22), `cns_tumor_methylation_classification` medulloblastoma groups merged (12-09): classes the source or the site tells apart rather than the tumour are merged. |
| 7 | Source quality flags dropped (12-02) | CLEAN-1, CLEAN-11 | consistent | The source's own exclusion flags followed in `lung_epithelial` (QC arrays dropped) and `treehouse` (post-diagnosis samples dropped, SEL-7). |
| 8 | `Selection Bias` marker (12-02) | TP-11, USE-1 | consistent | Same marker for confirmed reference tumours against a use case of hard or unknown cases: `treehouse` (12-04), `cns_tumor_methylation_classification` (12-03), `sarcoma_methylation_classification` (12-07), `sarcoma`, `gcm_multiclass_cancer`. |
| 9 | Split: whole tissue source sites held out, `L-PLACE.groups`, `UnseenGroup` (12-02, then 12-03) | SPLIT-34/35/36, SPLIT-29/30 | **departs from `sarcoma`, reason stated (the use case) but no distinguishing fact written against it** | Follows `cns_tumor_methylation_classification` (12-07, sources held out "as the source is readable from the profile and models gain from it"), `sarcoma_methylation_classification` (12-04), `treehouse` (12-03), all `UnseenGroup`. Departs from `sarcoma` (TCGA-SARC, same GDC collection): random by patient, `L-EXP.random`, site holdout measured (+0.12 log loss) and declined (Lennart 10-22; Andrej 11-12 issue 5 A, 11-18 issue 7 A). |
| 10 | Sequencing centre not held out, optimism stated (12-02/12-03) | SPLIT-29/30 | consistent | Same pattern as `treehouse` and `sarcoma_methylation_classification` (array route not held out, written). |
| 11 | Metric `log_loss` fallback | metric fallback rule | consistent | Every sibling tumour-type definition uses `Metric.fallback`. |

The leaf `L-PLACE.groups` is reached through the Experimental results node "another laboratory, site or instrument ->
Place step", so the `Experimental Results` tag and the place leaf agree. The table "Definitions that ship another
split" is empty and this definition ships its own leaf.

**Register flags read**

* opposite_outcomes LEAK-39 (4 keep / 2 exclude) and LEAK-15 (6 / 5): the register parses this record's issue 1 as
  `keep` from its question ("Keep the four cancer types...?"), but the CC line drops them; the other members (heloc,
  hepatitis_c_prediction, mic, polish_companies_bankruptcy, phishing records) are other mechanisms (filled values,
  source batches in tabular records), not like facts. No real pair.
* opposite_outcomes LEAK-13: no member has a sequencing route; no real pair.
* No third exception of one kind: no exception was recorded on this record.

**Drift**

The same curator decided the site question for TCGA-type banked tumours two ways: random by patient for `sarcoma`
(2026-11-12, 2026-11-18), whole sites or sources held out for this record (2026-12-03) and for
`cns_tumor_methylation_classification` (random on 12-03, held out on 12-07). From 12-03 on the tumour-type datasets
are consistent among themselves; `sarcoma` is the outlier.

**Reflection prompt (decision 9)**

**Is the site split consistent with `sarcoma`, which keeps random patients on the same TCGA collection?**

* **Problem:**
  - Both are TCGA primary tumours typed from their profile, banked by tissue source sites, tagged `Experimental
    Results` with `Samples: No Time Dimension`, and in both the site shows in the profile and holding it out costs
    score: here LightGBM 0.143 to 0.299 and a linear model 0.193 to 0.244 log loss; in `sarcoma` a random forest 0.46
    to 0.58.
  - This record holds out whole sites (`L-PLACE.groups`, 2026-12-03); `sarcoma` keeps random patients
    (`L-EXP.random`, decided 2026-11-12 and confirmed 2026-11-18).
  - The stated difference is the use case: a cancer of unknown primary "from any hospital" here, "a lab types the
    tumours of new patients" in `sarcoma`. Neither record names the other.
  - Facts that may set them apart, from the data: here each of the 618 sites sent one type only (a site is a label
    proxy under random patients); in `sarcoma` sites hold several types (one site 101 of 201 rows, 40 of the 50
    dedifferentiated liposarcomas) and the within-type site signal is weak (ROC AUC 0.69 to 0.73 vs 0.65 placebo);
    `sarcoma` has 201 rows over 32 sites.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Record the distinguishing fact in this definition's splits comment and a CC line: each site sends one type, so random patients test a label proxy the model trained on; `sarcoma`'s sites mix types and its site signal is weak. Folds unchanged. | Names why like-looking TCGA cases differ; no rebuild. | The use-case wording of the two stays different for tumours that reach a lab the same way. |
  | b | Reopen `sarcoma`'s split in its own review (sites held out, as here and in the methylation sets). | One stance for all TCGA tumour-type tasks. | `sarcoma` was decided twice; 201 rows over 32 sites with one site at half the rows may not fill site folds. |
  | c | Treat this record like `sarcoma`: random patients, site optimism stated. | Matches the older precedent. | Under random patients each test tumour's site was seen in training with its one label; the site effect doubles LightGBM's log loss. |
  | d | Amend the split rules: banked tumour collections with a site column whose sites carry one class go to the Place step. | Settles the class of cases. | One more rule clause for two datasets. |

* **Recommendation:** a, because the one-type-per-site fact is in the data and is what makes the random split here a
  site test; b only if the curator reads `sarcoma`'s use case as "any hospital" too.

[^s]: SPLIT-34 (Should, collection type), SPLIT-35/36 (use case and the walk), SPLIT-29/30 (the untested transfer
stated); principles.md "Consistent judgement", case 2 and 3.

**Observation, no issue**

The LEAK-39 Cases table records only this dataset's drops for "a sequencing route or batch that follows the classes in
a pooled collection of tumour profiles". The keeps that define the other end of "a small shortcut is the curator's call"
(this record's single-end tumours, recall -0.01 to -0.04; `sarcoma_methylation_classification` array route, gap 0.099;
`treehouse` study, no lean) are not in that row. Adding them would show the threshold the curator has applied; no
decision here depends on it.

</details>
