"""Curated dataset definition for `aegis_bronchial_airway_lung_cancer` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import gzip
import re
import sqlite3
import tarfile
import tempfile
from pathlib import Path

import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    FeatureTypes,
    Metric,
    Source,
    TaskSummary,
    Temporal,
    TemporalSplits,
    decode,
    drop_columns,
)

SERIES_MATRIX = "GSE66499_series_matrix.txt.gz"
# The CEL files (raw scanner intensities, one per array): their headers carry each array's scan date.
CEL_ARCHIVE = "GSE66499_RAW.tar"
# fRMA values of every array, built from the CEL files one array at a time (the R recipe in download_description).
FRMA = "GSE66499_frma_core.tsv.gz"
# The Bioconductor annotation of the array; its featureSet table types every transcript cluster.
ANNOTATION = "pd.hugene.1.0.st.v1_3.14.1.tar.gz"
ANNOTATION_DB = "pd.hugene.1.0.st.v1/inst/extdata/pd.hugene.1.0.st.v1.sqlite"
# Cluster types that measure the lab's reagents and the background, not the patient: control->affx (spike-ins) and
# control->bgp->antigenomic (background probes).
CONTROL_TYPES = ("control->affx", "control->bgp->antigenomic")
# Sample fields of the series matrix kept next to the expression values (the others are the same on every array).
SAMPLE_FIELDS = {
    "!Sample_title": "title",
    "!Sample_geo_accession": "gsm",
}
N_PATIENTS = 639  # "298 patients from AEGIS 1 and 341 from AEGIS 2" (the series summary)


class AegisBronchialAirwayLungCancer(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Does a current or former smoker with a suspicious lung lesion have lung cancer, judging from gene "
            "activity in cells brushed from the airway during bronchoscopy?"
        ),
        use_case=(
            "When bronchoscopy for a suspicious lesion does not give a diagnosis, the pulmonologist uses an airway "
            "gene-expression classifier to choose between further invasive tests, such as a surgical biopsy, and a "
            "more conservative diagnostic approach (Silvestri et al. 2015)."
        ),
        row=(
            "One patient of the AEGIS-1 and AEGIS-2 trials (639 current or former smokers who had a bronchoscopy for "
            "suspected lung cancer at 28 centres), with one microarray of the cells brushed from the mainstem bronchus."
        ),
        predicted=(
            "Whether the patient was diagnosed with lung cancer (76% were), from the bronchoscopy or within 12 months "
            "of follow-up."
        ),
        known=(
            "The patient's sex and the activity of about 33,000 transcript clusters (gene-level microarray values, "
            "each array normalised on its own) in the brushed cells; not the age, smoking history or lesion size the "
            "clinician also has."
        ),
        split=(
            "Forward in the order the arrays were scanned: the AEGIS-2 patients of five windows of scan days are "
            "tested, each window trained on every patient scanned before it. The two trials enrolled over "
            "overlapping years, so the windows test the later-scanned trial on a later array batch, not "
            "later-enrolled patients."
        ),
        changes=(
            "We rebuild the values from the raw scanner files with frozen RMA (fRMA), one array at a time, instead "
            "of the source's RMA over each trial's arrays; keep each patient's last array; drop 102 control "
            "clusters (spike-ins, background) and 554 clusters that repeat another's probes; and order the patients "
            "by their array's scan date, for the split only."
        ),
        fit="approximate",
        fit_reason=(
            "The cells are brushed before the bronchoscopy's result, but the rows are all bronchoscopy patients, "
            "while the test is used when the bronchoscopy gives no diagnosis; that subgroup cannot be cut (its result "
            "is not released), so the score is on a broader, likely more cancer-heavy population. Age, which the "
            "source's classifier used, is not in the release."
        ),
    )

    # Dataset
    unique_name = "aegis_bronchial_airway_lung_cancer"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="GOV Website",
            url="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE66499",
            license="Public Domain",
            year="2015",
            bibtex="""
                @article{silvestri2015bronchial,
                  title={A Bronchial Genomic Classifier for the Diagnostic Evaluation of Lung Cancer},
                  author={Silvestri, Gerard A. and Vachani, Anil and Whitney, Duncan and Elashoff, Michael and Porta Smith, Kate and Ferguson, J. Scott and Parsons, Ed and Mitra, Nandita and Brody, Jerome and Lenburg, Marc E. and Spira, Avrum and {AEGIS Study Team}},
                  journal={New England Journal of Medicine},
                  volume={373},
                  number={3},
                  pages={243--251},
                  year={2015},
                  doi={10.1056/NEJMoa1504601}
                }
            """,
        ),
    )
    download_description = """
        The series matrix of GEO GSE66499 (the sample characteristics; its RMA values are not used):

        mkdir -p local-data-warehouse/aegis_bronchial_airway_lung_cancer && wget -P local-data-warehouse/aegis_bronchial_airway_lung_cancer https://ftp.ncbi.nlm.nih.gov/geo/series/GSE66nnn/GSE66499/matrix/GSE66499_series_matrix.txt.gz

        The CEL files (2.8 GB; their headers give each array's scan date, and they are the input of the fRMA values):

        wget -P local-data-warehouse/aegis_bronchial_airway_lung_cancer https://ftp.ncbi.nlm.nih.gov/geo/series/GSE66nnn/GSE66499/suppl/GSE66499_RAW.tar

        The array annotation pd.hugene.1.0.st.v1 3.14.1 (Bioconductor), for the type of each transcript cluster:

        wget -P local-data-warehouse/aegis_bronchial_airway_lung_cancer https://bioconductor.org/packages/release/data/annotation/src/contrib/pd.hugene.1.0.st.v1_3.14.1.tar.gz

        The fRMA values, `GSE66499_frma_core.tsv.gz`, are built from the CEL files with R 4.5 and Bioconductor (frma 1.62.0, oligo 1.74.0, pd.hugene.1.0.st.v1 3.14.1, hugene.1.0.st.v1frmavecs 1.1.0, data.table), for example from bioconda: `micromamba create -p renv -c conda-forge -c bioconda r-base=4.5 bioconductor-frma bioconductor-hugene.1.0.st.v1frmavecs bioconductor-oligo bioconductor-pd.hugene.1.0.st.v1 r-data.table`. Where the threaded build of preprocessCore 1.72.0 fails (`pthread_create() is 22` in the background step), reinstall it from its Bioconductor 3.22 source with `R CMD INSTALL --configure-args="--disable-threading"`; threads change the speed, not the values. Save the script below as frma_gse66499.R and run `renv/bin/Rscript frma_gse66499.R local-data-warehouse/aegis_bronchial_airway_lung_cancer <an empty scratch folder with 6 GB free>` (about an hour on one core). Each array is normalised alone, against the vectors frozen in hugene.1.0.st.v1frmavecs, so no array's values depend on any other array.

        ```r
        args <- commandArgs(trailingOnly = TRUE)
        raw_dir <- args[1]; scratch <- args[2]
        suppressMessages({library(data.table); library(oligo); library(frma); library(hugene.1.0.st.v1frmavecs)})
        cel_dir <- file.path(scratch, "cel"); dir.create(cel_dir, showWarnings = FALSE, recursive = TRUE)
        untar(file.path(raw_dir, "GSE66499_RAW.tar"), exdir = cel_dir)
        files <- sort(list.files(cel_dir, pattern = "[.]CEL[.]gz$", full.names = TRUE))
        stopifnot(length(files) == 680)
        data(hugene.1.0.st.v1frmavecs)
        one <- function(f) {
          raw <- read.celfiles(f, pkgname = "pd.hugene.1.0.st.v1", verbose = FALSE)
          e <- exprs(frma(raw, target = "core", input.vecs = hugene.1.0.st.v1frmavecs, verbose = FALSE))
          colnames(e) <- sub("_.*", "", basename(f))
          e
        }
        vals <- signif(do.call(cbind, lapply(files, one)), 7)
        fwrite(data.table(ID_REF = rownames(vals), vals), file.path(raw_dir, "GSE66499_frma_core.tsv.gz"), sep = "\\t")
        ```
    """
    curation_comments = """
        We start with GEO GSE66499 (Veracyte, public 2015-05-17): 680 arrays (Affymetrix Human Gene 1.0 ST, GPL6244) of 639 patients. The series matrix gives the sample characteristics tissue, gender and cancer_yes_no and the source's "RMA normalization" values of 33,297 transcript clusters; the raw scanner files (CEL files) give each array's scan date and the raw intensities, from which we build the values ourselves (below).

        - The prediction point is the bronchoscopy: the airway cells are brushed from the mainstem bronchus during the procedure, before its result and before the final diagnosis, which came from the bronchoscopy or from up to 12 months of follow-up (Whitney et al. 2015). Every feature (the expression values and the sex) exists then.
        - Patients and arrays: the titles (A1_0001_2 is AEGIS-1, patient 0001, second array) give 639 patients, AEGIS-1 298 (220 cancer, 78 benign) and AEGIS-2 341 (267, 74), as the series summary states. 23 patients have 2 to 4 arrays (41 extra arrays), 22 of them benign and all in AEGIS-1; their label and sex agree across arrays. The series describes "680 CEL files from 639 BEC specimens", and the CEL headers date them: in every such patient the scan date rises with the array number, the first arrays scanned from 2010-11-23 to 2011-06-21, the later ones from 2011-02-24 to 2011-08-19, beside other patients' first arrays: later hybridisations of the same specimen. They correlate 0.984 to 0.996 with each other (any two arrays of different patients: 0.953 to 0.990, 1st to 99th percentile). We keep each patient's last array (LEAK-17, USE-11; decided 2026-12-12, Andrej): the test is run once per specimen, and all 680 rows would have given 22 benign patients two to four training rows each. Both arrays are one test of one specimen, so the use case picks neither, and quality picks neither (correlation to the cohort median 0.989 for the first arrays, 0.987 for the later ones, 0.989 for the patients with one array). The first arrays would put 15 of the 23 patients on one pilot scan day (2010-12-06, 17 of its 26 kept arrays benign), so that the benign share moved with the scan day (chi-square p 3e-5) and the scan period (p 4.5e-8) and every training side held a day that reads as benign; with the last arrays, scanned from 2011-02-24 to 2011-08-19 on days that hold many other arrays, the share is flat (p 0.089 by day, 0.42 by period). The choice changes training rows only: every test row is AEGIS-2, and no AEGIS-2 patient has a second array.
        - The target is `cancer_yes_no` (Y or N) as words, `lung_cancer` Yes (487, 76.2%) or No (152). The diagnosis comes from the bronchoscopy or from follow-up until a final diagnosis or for 12 months (Whitney et al. 2015); the 639 patients are those who "met the criteria for inclusion" (Silvestri et al. 2015, abstract).
        - Inputs: the 33,297 core-level transcript clusters of GPL6244 (named by their IDs), with our fRMA values and `sex` (the `gender` characteristic, Male or Female). The recorded sex agrees with the level of the ten most variable chromosome-Y clusters on all 680 arrays (male minimum 7.5, female maximum 6.0, log2), a check that the arrays and the records belong together. `tissue` (BEC specimen on every array) is dropped. The trial (AEGIS-1 or AEGIS-2) is not kept: a new patient belongs to neither, and the two trials ran over overlapping years (ClinicalTrials.gov: AEGIS-1, NCT01309087, January 2009 to May 2013; AEGIS-2, NCT00746759, February 2010 to February 2015).
        - 102 control clusters leave by their type in pd.hugene.1.0.st.v1 (3.14.1): the 57 `control->affx` clusters (bacterial, poly-A and ERCC spike-ins, reagents added in the lab) and the 45 `control->bgp->antigenomic` background clusters. They measure the processing run, not the patient: the spike-ins alone score ROC AUC 0.621 (L2 logistic regression, 3 repeats of 3-fold CV), as much as the scan day alone (0.62), the background clusters 0.487. The normgene clusters (exon and intron controls, among them 2,904 `normgene->intron` clusters) stay: their probes lie in the patient's own genes and measure the sample's RNA, where the background probes match no human sequence and measure the array's background.
        - 227 clusters have no type in pd.hugene.1.0.st.v1 (no featureSet entry with a type): their meaning is unknown; they stay.
        - 557 transcript clusters measure exactly the probes of another cluster (974 clusters in 417 sets of identical probes, 129 of the dropped copies on chromosome 6, 46 on chromosome Y; from the probe lists of pd.hugene.1.0.st.v1): the first of each set by ID is kept, the others leave by the annotation. The source's RMA gave the copies identical values; fRMA, whose frozen probe weights belong to each cluster, gives 451 of the 557 copies their twin's values and the other 106 slightly different ones (correlation with the twin: median 0.93). 3 of the 557 copies are copies of control clusters, which leave anyway, so these 3 stay; 554 leave here and 32,641 clusters ship.
        - Not in the release: age, smoking history (pack-years, current or former), lesion size and the bronchoscopy's own result. The source's classifier combines age with gene-expression estimates of sex, smoking status and pack-years (Whitney et al. 2015), so a model here works without the one clinical input it used.
        - The values (decided 2026-12-02, Andrej): fRMA (frozen RMA, McCall et al. 2010) of each CEL file on its own, with R's frma 1.62.0 and the vectors frozen for this array in hugene.1.0.st.v1frmavecs 1.1.0, at the transcript-cluster (core) level; the recipe is in the download notes. fRMA does RMA's background step per array, normalises each array's quantiles to a reference distribution frozen from other studies' arrays, and summarises the probes with probe effects and weights frozen the same way, so no array's values depend on another array of this release, and a new patient's array would be processed the same way. Run on several arrays together, frma's robust summary pools the arrays (four arrays processed together and one at a time differ by up to 0.52 log2), so every array was processed alone. The values sit on the frozen reference's scale, 0.57 log2 below the source's (array medians 6.45 to 6.65 against 6.98 to 7.38), and correlate with the source's RMA at 0.953 or more within an array (median 0.969). They are rounded to five decimals: the file writes seven significant digits, so a value of 10 or more would show one decimal fewer, a number format that follows the value.
        - Why not the source's values: the series matrix holds RMA values, quantile-normalised and summarised over many arrays at once (LEAK-30). A numpy re-implementation of oligo's RMA reproduces them per cohort (mean absolute difference 0.036 log2 for AEGIS-2, 0.090 for AEGIS-1) far better than over all 680 arrays (0.143 for both), and worse when AEGIS-1 is split by its processing years (0.112 and 0.146): RMA ran once per cohort, so each test array helped set the values of the training arrays of its cohort. Every forward window below tests AEGIS-2 patients, whose arrays the source normalised together with the AEGIS-2 arrays that train it. The source's values scored a little higher on the forward windows (mean ROC AUC over the four AEGIS-2 windows of the split as first decided, all at the 50% training floor, with each patient's first array: L2 logistic regression 0.820 against 0.803 with fRMA, LightGBM 0.732 against 0.690) and a little lower on random patient folds (5 repeats of 3 folds: 0.742 against 0.764, and 0.659 against 0.686); a normalisation per cohort also removes the cohorts' offset (median 7.29 against 7.07 log2), so the measurement cannot separate a leak from a batch correction, which is why the values are rebuilt rather than measured as harmless.
        - Class-dependent recording, the scan batches and the re-hybridisation (the `Class-dependent Recording` marker; Andrej, 2026-12-02, its note rewritten 2026-12-12): the arrays were scanned on 19 days (CEL headers), all AEGIS-1 arrays (2010-11-23 to 2013-01-23) before all AEGIS-2 arrays (2013-11-20 to 2013-12-10). What was recorded differently: the re-hybridisation follows the class, as 22 benign and 1 cancer specimen were hybridised 2 to 4 times (22 of the 23 replicate patients benign, against 130 of the 616 others; Fisher p 1e-13), and the lab's spike-in clusters (57 `control->affx`) and the expression follow the scan batch: within one class, logistic regression on the fRMA values tells a scan day from the other days at ROC AUC 0.84 to 1.00 (every class of a day with 10 or more of its arrays; measured with each patient's first array). With each patient's first array the re-hybridisation made most of the link between class and scan day (benign share 5.6% to 65.4% by scan day, days of 10 or more arrays, p 3e-5; 57.5% in 2010-11/12 to 11.2% in 2011-02/08 by scan period, p 4.5e-8; the scan day alone, target-encoded on the training side, ROC AUC 0.624 on random patient folds); with the last arrays, which ship, the share runs from 3.6% (2011-02-24) to 36.6% (2013-01-17) by scan day (p 0.089) and 20.0%, 24.4%, 28.5% and 21.7% over the four scan periods (p 0.42), the scan day alone scores 0.546 to 0.558, and the kept re-hybridised arrays are not recognisable within their class (the 22 benign ones against the 8 other benign arrays of their scan days, centred per day: ROC AUC 0.517). How much reaches the score: every test window holds whole scan days that no training patient shares, and the scan date alone scores 0.47 to 0.57 on them; leaving out the 500 or 2,000 clusters that most separate scan days within class changed the mean ROC AUC by +0.005 and -0.004 (logistic regression; LightGBM -0.001 and -0.011), and the stationary-relation test, which trains on half of each test day's own patients, scored no higher than training on the days before (the newest three scan days, five seeds: pooled gap +0.012, SD 0.027, for LightGBM, -0.006, SD 0.025, for TabPFN v3.5; these three measured on the four AEGIS-2 windows of the split as first decided, with first arrays). The array choice for the replicate patients does reach the score through the training side: last arrays against first arrays move the mean ROC AUC over the five windows by +0.013 (L2 logistic regression, C = 1; bootstrap SD 0.015) to +0.024 (C = 0.01; SD 0.014), single windows by -0.057 to +0.064, and the first arrays scored outside the range of ten random array choices on 4 of the 5 windows. On the shipped rows L2 logistic regression on standardised inputs scores ROC AUC 0.848, 0.846, 0.813, 0.832 and 0.693 on the five windows, newest first (mean 0.806; 0.813 at C = 0.01). What was done: the 102 control clusters are dropped, each replicate patient keeps the last array, the rest stays, as it measures the patients' cells too, and the split keeps each scan day on one side.
        - The split (decided 2026-12-02, Andrej; five windows decided 2026-12-03, Andrej): forward in the scan order, five windows of whole scan days of AEGIS-2 patients, one of them on less than half of the patients (splits comment). Two windows of the last AEGIS-1 scan days (2013-01-22 and 01-23 on 37.4% of the patients, 2013-01-17 on 31.0%) were tried and are left out on the 50% training floor (SPLIT-14; Andrej, 2026-12-03, the ground restated 2026-12-12): the floor's one exception is the window of 2013-11-20 (46.6%). As facts, not as the ground: every model scored those two windows near chance (L2 logistic regression 0.492 and 0.577 with first arrays, 0.497 and 0.597 with last arrays, 0.504 merged into one window of 100 patients); random folds inside the 2013-01 AEGIS-1 arrays score 0.569 too, while a model trained on all AEGIS-2 patients reads the same patients at 0.705 and 0.772 and a model trained on that batch reads AEGIS-2 at 0.714, so the batch is low in signal on its own and the cause is not pinned down. The source's two cohorts are not a training and a test set: the source trained its classifier on 299 other AEGIS-1 patients not in this deposit (Whitney et al. 2015) and validated it on both cohorts. Trained on AEGIS-1 and tested on AEGIS-2 with the source's values, L2 logistic regression scored ROC AUC 0.769 (0.799 on the AEGIS-2 patients of random folds), the other way 0.723 (0.691 on AEGIS-1's); LightGBM 0.638 and 0.652 (0.737 and 0.590).
        - Metric: ROC AUC is the criterion the source's classifier was built by: Whitney et al. 2015 assess accuracy by the AUC, estimate it by cross-validation in training and keep the gene clusters that give "the best AUC" (Statistical methods, Results); Silvestri et al. 2015 report it for the locked classifier in each cohort (0.78 in AEGIS-1, 0.74 in AEGIS-2), beside sensitivity, specificity and negative predictive value at the classifier's own cut-off (the abstract; the NEJM full text was not read).
        - No missing values, no duplicate rows. GEO places no restrictions on the use of its data (NCBI's disclaimer); the licence is written as Public Domain, as for `lung_cancer_epithelial_genexp`.
        - The patients come from 28 centres, a plausible hidden group, but the release has no centre id, so a split by centre cannot be tested; its nearest proxies (scan day, scan month, cohort) showed no drop in score on the source's values (random 0.728, by scan day 0.734, by scan month 0.705, L2 logistic regression).
        - Sibling: `lung_cancer_epithelial_genexp` (GSE4115, Spira et al. 2007) is the same task of the same research line on 187 other patients and another array (PROV-4: another cohort, its own dataset).
    """

    # Task
    target = "lung_cancer"
    problem_type = "binary_classification"
    metric = Metric.source(
        "roc_auc",
        original="ROC curve AUC",
        reference="https://pmc.ncbi.nlm.nih.gov/articles/PMC4434538/ (Whitney et al. 2015, Statistical methods)",
        definition="ROC AUC of the predicted probability of a lung cancer diagnosis, over all patients of a test fold",
    )
    splits_comment = """
        Leaf (SPLIT-36): Clinical Study -> later patients examined the same way -> an order rebuilt from the data (the
        scan date in each array's CEL header; the series matrix dates nothing) -> windows of the use case's size ->
        Temporal, rebuilt order. The scan date dates the lab's processing, not the bronchoscopy: it is a processing
        order, an arrival order only at the step from one cohort to the other, and a batch order within AEGIS-2 (the
        patient number against the scan time: Spearman 0.06, p 0.28, within AEGIS-2; 0.36 within AEGIS-1); it is no
        model input (`time_of="label"`), as a lab date the clinician does not hold. The two trials enrolled over overlapping years (AEGIS-1 January 2009 to May 2013, AEGIS-2
        February 2010 to February 2015), but all AEGIS-1 arrays were scanned before all AEGIS-2 arrays (AEGIS-1 from
        2010-11-23 to 2013-01-23, AEGIS-2 from 2013-11-20 to 2013-12-10): the windows test the later-scanned trial
        on a later array batch, not later-enrolled patients. Each window tests AEGIS-2 patients, trained on AEGIS-1
        (the oldest window on AEGIS-1 alone) and the AEGIS-2 patients scanned before it.
        Each window holds whole scan days: arrays of one scan day share a scan signature (within one class a model
        tells a day from the others at ROC AUC 0.84 to 1.00) and the benign share differs by day, so a cut inside a
        day would let a model read the day's share from its training half (SPLIT-29; the curation notes). The newest
        half (from 320 patients on) starts inside 2013-11-20 (training share 46.6% at its start); whole days of at
        least 33 patients give five windows down to that day, one of them under half, the curator's exception to
        SPLIT-14 (Andrej, 2026-12-03): 2013-12-10 (70 patients, 14 benign, trained on 89.0%), 2013-12-04 and
        2013-12-06 (44, 11, 82.2%), 2013-11-27 (109, 18, 65.1%), 2013-11-26 (38, 10, 59.2%), 2013-11-20 and
        2013-11-21 (80, 21, 46.6%). Two older windows of AEGIS-1 days (2013-01-22 and 01-23 on 37.4%, 2013-01-17
        on 31.0%) fit the 30% limit but are left out on the 50% floor, which keeps one exception (Andrej, 2026-12-03
        and 2026-12-12); every model scored them near chance, a fact, not the ground (the curation notes). Target: 60
        windows (SPLIT-33's 20-repeat tier for two thirds of 639 patients); 5 are reached. What stops more: whole scan
        days of at least 33 patients, AEGIS-2's five, and the 50% floor; nine windows of 35 patients in the newest
        half would cut scan days in eight places.
        Horizon: one scan day, the length of the newest window. No gap: the order is the processing order of two
        completed trials (all AEGIS-2 arrays were scanned within 20 days), not the time a patient was seen, so no
        window's start is a moment a model would be refit. The diagnosis's delay of up to 12 months runs from the
        bronchoscopy and cannot be set on this order; the labels are those of cohorts whose follow-up had closed, as a
        model built on such a cohort would have them (SPLIT-10; review issue 8).
    """

    split_leaf = "L-ORDER.windows"
    accepted_check_warnings = {
        "splits_dimensions_off_protocol": (
            "5 of the 60 windows an IID split of this size would get: windows of whole scan days with at least 33 "
            "AEGIS-2 patients fit five times; the two AEGIS-1 windows above the 30% limit train under the 50% "
            "floor and are left out, the floor keeping one exception; cutting scan days would put one scan batch on "
            "both sides (Andrej, 2026-12-02, 2026-12-03 and 2026-12-12)."
        ),
        "splits_train_under_half": (
            "Signed off (Andrej, 2026-12-03, its ground restated 2026-12-12): the window of 2013-11-20 and "
            "2013-11-21 trains on 46.6% of the patients (all of AEGIS-1), beside four on 59.2% to 89.0%; kept as "
            "the one exception to SPLIT-14's half-data floor, for a fifth window of whole scan days. The two AEGIS-1 "
            "windows on 37.4% and 31.0% are left out on the floor."
        ),
    }
    temporal = Temporal(
        on="scan_date",
        time_of="label",
        splits=TemporalSplits(
            window=None,
            unit="days",
            cutoffs=("2013-12-10", "2013-12-04", "2013-11-27", "2013-11-26", "2013-11-20"),
        ),
        horizon=1,
        horizon_unit="days",
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        # The sample fields of the series matrix (lines starting with "!Sample_"); its RMA table is not read.
        fields: dict[str, list[str]] = {}
        with gzip.open(raw_dir / SERIES_MATRIX, "rt") as f:
            for line in f:
                if line.startswith("!series_matrix_table_begin"):
                    break
                if not line.startswith("!Sample_"):
                    continue
                key, *values = line.rstrip("\n").split("\t")
                values = [v.strip('"') for v in values]
                if key == "!Sample_characteristics_ch1":
                    # "tissue: ...", "gender: ...", "cancer_yes_no: ..." on three lines of the same key
                    name = values[0].split(": ", 1)[0]
                    assert all(v.startswith(name + ": ") for v in values), name
                    fields[name] = [v.split(": ", 1)[1] for v in values]
                elif key in SAMPLE_FIELDS:
                    fields[SAMPLE_FIELDS[key]] = values
        meta = pd.DataFrame(fields)
        # The scan date of every array, from its CEL header.
        scans = _scan_dates(raw_dir / CEL_ARCHIVE)
        assert set(scans) == set(meta["gsm"]), "CEL files and series matrix differ"
        meta["scan_date"] = meta["gsm"].map(scans)
        # The fRMA values: one column per array (GSM), one row per transcript cluster.
        expr = pd.read_csv(raw_dir / FRMA, sep="\t", index_col=0, dtype={"ID_REF": str})
        expr.index = expr.index.astype(str)
        assert set(expr.columns) == set(meta["gsm"]), "fRMA arrays and series matrix differ"
        # Five decimals, far below the arrays' noise: the file writes seven significant digits, so values of 10 or
        # more would show one decimal fewer, a format that follows the value.
        expr = expr[list(meta["gsm"])].round(5)
        # The control clusters (CONTROL_TYPES) leave here, by their type in the array annotation, and so do the
        # clusters that measure exactly the probes of a cluster with a lower ID (the first of each set stays).
        control, copies = _annotated_drops(raw_dir)
        expr = expr.drop(index=sorted((set(control) | set(copies)) & set(expr.index)))
        values = expr.T.reset_index(drop=True)
        values.columns.name = None
        return pd.concat([meta, values], axis=1)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw
        # 1. The cohort, the patient and the array from the title: A1_0001_2 is AEGIS-1, patient 0001, second array;
        #    a title without a suffix is a patient's only array.
        parts = df["title"].str.extract(r"^(A[12])_(\d{4})(?:_(\d))?$")
        assert parts[[0, 1]].notna().all().all(), "unparsed title"
        df["patient"] = parts[0] + "_" + parts[1]
        df["array"] = parts[2].fillna("1").astype(int)
        assert (df.groupby("patient")[["cancer_yes_no", "gender"]].nunique() == 1).all().all()

        # 2. One array per patient, the last: 23 patients (22 benign, all in AEGIS-1) have 2 to 4 arrays, the later
        #    ones hybridised on later dates; the use case makes one prediction per specimen (LEAK-17, USE-11). The
        #    first arrays would put 15 of the 23 on one pilot scan day, which then reads as benign (curation notes).
        df = df[df["array"] == df.groupby("patient")["array"].transform("max")]
        assert df["patient"].is_unique
        assert len(df) == N_PATIENTS

        # 3. The target in words (CLEAN-25): "Yes" is a lung cancer diagnosis.
        df = decode(df, {"cancer_yes_no": {"Y": "Yes", "N": "No"}})
        df = df.rename(columns={"cancer_yes_no": self.target, "gender": "sex"})

        # 4. Identifiers and the constant tissue leave; the trial (AEGIS-1 or AEGIS-2, in the title) is not kept. The
        #    scan date stays as the split's order (`temporal`), no model input.
        df = drop_columns(df, ["title", "gsm", "patient", "array", "tissue"])

        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["sex"])


def _scan_dates(archive: Path) -> dict[str, pd.Timestamp]:
    """The scan day of each CEL file in ``archive`` by its GSM: the `affymetrix-scan-date` of its Command Console
    header (stored as UTF-16, so read with the zero bytes removed).
    """
    dates: dict[str, pd.Timestamp] = {}
    with tarfile.open(archive, "r|") as tar:
        for member in tar:
            if not member.isfile() or not member.name.endswith(".CEL.gz"):
                continue
            with gzip.open(tar.extractfile(member)) as f:
                head = f.read(200_000).replace(b"\x00", b"")
            at = head.find(b"affymetrix-scan-date")
            found = re.search(rb"(\d{4}-\d{2}-\d{2})T\d{2}:\d{2}:\d{2}", head[at : at + 400]) if at >= 0 else None
            assert found, member.name
            dates[Path(member.name).name.split("_", 1)[0]] = pd.Timestamp(found.group(1).decode())
    assert len(dates) == 680, len(dates)
    return dates


def _annotated_drops(raw_dir: Path) -> tuple[list[str], list[str]]:
    """From the array annotation: the IDs of the transcript clusters whose type is one of CONTROL_TYPES, and of the
    other clusters whose probes are exactly the probes of another such cluster with a lower ID (copies).
    """
    with tempfile.TemporaryDirectory() as tmp:
        with tarfile.open(raw_dir / ANNOTATION) as tar:
            member = tar.getmember(ANNOTATION_DB)
            member.name = "annotation.sqlite"
            tar.extract(member, tmp, filter="data")
        con = sqlite3.connect(Path(tmp) / "annotation.sqlite")
        try:
            rows = con.execute(
                "SELECT DISTINCT f.transcript_cluster_id FROM featureSet f JOIN type_dict t ON f.type = t.type "
                "WHERE t.type_id IN (?, ?)",
                CONTROL_TYPES,
            ).fetchall()
            members = con.execute(
                "SELECT c.meta_fsetid, p.fid FROM core_mps c JOIN pmfeature p ON p.fsetid = c.fsetid"
            ).fetchall()
        finally:
            con.close()
    control = sorted(str(r[0]) for r in rows)
    assert len(control) == 102, len(control)  # 57 control->affx, 45 control->bgp->antigenomic
    probes: dict[int, set[int]] = {}
    for cluster, fid in members:
        probes.setdefault(cluster, set()).add(fid)
    seen: set[frozenset[int]] = set()
    copies = []
    for cluster in sorted(probes):
        if str(cluster) in control:  # leaves anyway; a copy of it stays as the first of its set
            continue
        key = frozenset(probes[cluster])
        if key in seen:
            copies.append(str(cluster))
        seen.add(key)
    assert len(copies) == 554, len(copies)
    return control, copies
