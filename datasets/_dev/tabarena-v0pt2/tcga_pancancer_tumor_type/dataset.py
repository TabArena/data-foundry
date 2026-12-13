"""Curated dataset definition for `tcga_pancancer_tumor_type` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv
import pyarrow.parquet as pq

from data_foundry.checks.protocol import recommended_dimensions
from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    Grouping,
    Metric,
    Source,
    SplitPlan,
    TaskSummary,
    TimeBasis,
)
from data_foundry.definition.splits import grouped_splits

PRIMARY_SAMPLE_TYPES = ("Primary Tumor", "Primary Blood Derived Cancer - Peripheral Blood")
"""The GDC sample types of a primary tumour: a solid primary (TCGA code 01) and the blood of the leukaemia (03)."""

PROJECT_NAMES = {
    "ACC": "Adrenocortical Carcinoma",
    "BLCA": "Bladder Urothelial Carcinoma",
    "BRCA": "Breast Invasive Carcinoma",
    "CESC": "Cervical Squamous Cell Carcinoma and Endocervical Adenocarcinoma",
    "CHOL": "Cholangiocarcinoma",
    "COAD": "Colon Adenocarcinoma",
    "DLBC": "Lymphoid Neoplasm Diffuse Large B-cell Lymphoma",
    "ESCA": "Esophageal Carcinoma",
    "GBM": "Glioblastoma Multiforme",
    "HNSC": "Head and Neck Squamous Cell Carcinoma",
    "KICH": "Kidney Chromophobe",
    "KIRC": "Kidney Renal Clear Cell Carcinoma",
    "KIRP": "Kidney Renal Papillary Cell Carcinoma",
    "LAML": "Acute Myeloid Leukemia",
    "LGG": "Brain Lower Grade Glioma",
    "LIHC": "Liver Hepatocellular Carcinoma",
    "LUAD": "Lung Adenocarcinoma",
    "LUSC": "Lung Squamous Cell Carcinoma",
    "MESO": "Mesothelioma",
    "OV": "Ovarian Serous Cystadenocarcinoma",
    "PAAD": "Pancreatic Adenocarcinoma",
    "PCPG": "Pheochromocytoma and Paraganglioma",
    "PRAD": "Prostate Adenocarcinoma",
    "READ": "Rectum Adenocarcinoma",
    "SARC": "Sarcoma",
    "SKCM": "Skin Cutaneous Melanoma",
    "STAD": "Stomach Adenocarcinoma",
    "TGCT": "Testicular Germ Cell Tumors",
    "THCA": "Thyroid Carcinoma",
    "THYM": "Thymoma",
    "UCEC": "Uterine Corpus Endometrial Carcinoma",
    "UCS": "Uterine Carcinosarcoma",
    "UVM": "Uveal Melanoma",
}
"""The 33 TCGA projects (study abbreviations) and their names on the GDC."""

BCGSC_ONLY = ("ESCA", "STAD", "OV", "LAML")
"""The four projects sequenced only at BCGSC (no other type went through that centre), dropped: models recognise the
route in tissues they never saw from BCGSC, and no tumour of these types was sequenced elsewhere to align it."""

OWN_ROUTE = ("GBM",)
"""The glioblastomas, dropped: none went through the lower-grade gliomas' route (the Broad Institute and a 2024
total-RNA re-sequencing at UNC, against UNC's poly-A libraries), and a signature of "not the standard route" learned in
the other types tells them from the lower-grade gliomas, which models use for that pair."""

RUN_50BP_TYPES = ("KIRC", "KIRP")
"""The clear-cell and papillary kidney tumours of UNC's 2011 runs with 50 bp reads (GDC read-group metadata), dropped:
453 of the 515 clear-cell tumours came from those runs against 13 papillary and no chromophobe ones, a signature of the
50 bp runs learned outside the kidney tells clear-cell from papillary and chromophobe tumours, and models use it."""

READ_LENGTH_50BP = 50
"""The read length of those runs (`read_length` of the aliquot's RNA-seq read groups on the GDC)."""

CANCER_TYPES = {**PROJECT_NAMES, "COAD": "Colorectal Adenocarcinoma", "READ": "Colorectal Adenocarcinoma"}
"""The TCGA project, with colon and rectum as one colorectal class (as TCGA and the source); 27 classes ship."""

SEQUENCING_CENTRES = {
    "01": "Broad Institute",
    "07": "UNC",
    "13": "BCGSC",
    "31": "BCGSC",
    "41": "UNC, 2024 total-RNA re-sequencing",
    "53": "other",
}
"""The analysis centre of an RNA aliquot (TCGA barcode characters 27-28; GDC centre codes), for the route table."""

GROUP = "site_group"
"""The split's group column: the tissue source site (`site 02`), one institution's submissions to one TCGA study."""

REFERENCE_SITE = "site OR"
"""The site that holds 71 of the 78 adrenocortical carcinomas (and no other type): it trains in every split, so the
class trains on at least 73 tumours, as a deployed model would, and is tested on its tumours from the 4 other sites."""

STAR_FILES = "star_counts"
"""The folder of the GDC STAR-Counts files, one sub-folder per file id (the layout `gdc-client` writes)."""


def file_table(listing: list[dict]) -> pd.DataFrame:
    """One row per STAR-Counts file of the GDC listing: project, patient, sample type and RNA aliquot."""
    rows = []
    for hit in listing:
        (case,) = hit["cases"]
        (sample,) = case["samples"]
        (aliquot,) = [
            aliquot["submitter_id"]
            for portion in sample["portions"]
            for analyte in portion["analytes"]
            for aliquot in analyte["aliquots"]
        ]
        rows.append(
            {
                "file_id": hit["file_id"],
                "file_name": hit["file_name"],
                "project": case["project"]["project_id"].removeprefix("TCGA-"),
                "patient": case["submitter_id"],
                "sample_type": sample["sample_type"],
                "aliquot": aliquot,
            }
        )
    files = pd.DataFrame(rows)
    # TCGA barcode TCGA-XX-XXXX-01A-11R-A250-07: site, vial, analyte, plate and analysis centre of the aliquot
    files["site"] = files["aliquot"].str[5:7]
    files["vial"] = files["aliquot"].str[15]
    files["analyte"] = files["aliquot"].str[19]
    files["plate"] = files["aliquot"].str[21:25]
    files["centre"] = files["aliquot"].str[26:28]
    return files


def read_lengths(listing: list[dict]) -> pd.Series:
    """The read length of each RNA-seq aliquot, from the read groups of its GDC alignment (one length per file)."""
    lengths = {}
    for hit in listing:
        (aliquot,) = [
            aliquot["submitter_id"]
            for case in hit["cases"]
            for sample in case["samples"]
            for portion in sample["portions"]
            for analyte in portion["analytes"]
            for aliquot in analyte["aliquots"]
        ]
        (length,) = {group["read_length"] for group in hit["analysis"]["metadata"]["read_groups"]}
        assert aliquot not in lengths, aliquot
        lengths[aliquot] = int(length)
    return pd.Series(lengths, name="read_length")


def flagged_aliquots(annotations: pd.DataFrame) -> pd.Series:
    """The RNA-seq aliquots of the PanCanAtlas sample quality annotations that do not ship, with the reason.

    Two flags of `merged_sample_quality_annotations.tsv`: `Do_not_use` (the PanCanAtlas's own exclusions: prior
    malignancies or treatment, samples outside the study protocol, failed expression QC) and
    `AWG_excluded_because_of_pathology` (the TCGA working group's pathology review rejected the sample: another type,
    no tumour, degraded RNA). The gene expression platforms only (`RNASeqV2`): the miRNA-seq rows flag their own
    libraries, duplicates among them. Indexed by the aliquot barcode.
    """
    rna = annotations[annotations["platform"].str.contains("RNASeqV2", na=False)]
    do_not_use = rna["Do_not_use"].astype(str) == "True"
    pathology = rna["AWG_excluded_because_of_pathology"].astype(str) == "1.0"
    reason = pd.Series(
        np.where(do_not_use, "PanCanAtlas Do_not_use", "excluded by the working group's pathology review"),
        index=rna["aliquot_barcode"].to_numpy(),
    )
    return reason[(do_not_use | pathology).to_numpy()].groupby(level=0).first()


def exact_copy_columns(features: pd.DataFrame) -> list[str]:
    """The columns whose values copy an earlier column exactly (compared by a digest of the values)."""
    seen: set[str] = set()
    copies = []
    for column in features.columns:
        digest = hashlib.blake2b(np.ascontiguousarray(features[column].to_numpy()).tobytes()).hexdigest()
        if digest in seen:
            copies.append(column)
        seen.add(digest)
    return copies


def pancan_rna_aliquots(annotations: pd.DataFrame) -> set[str]:
    """The RNA-seq aliquots the PanCanAtlas analysed (any flag)."""
    rna = annotations[annotations["platform"].str.contains("RNASeq", na=False)]
    return set(rna["aliquot_barcode"])


def one_file_per_patient(files: pd.DataFrame, pancan: set[str]) -> pd.DataFrame:
    """Keep one primary-tumour file per patient.

    The order: the aliquot the PanCanAtlas analysed first, then the original poly-A library before the 2024 total-RNA
    re-sequencing (centre code 41), then the first vial (A before B), then the RNA analyte (R) before total RNA (T),
    then the newest plate, then the file id (only to make the choice fixed).
    """
    ranked = files.assign(
        _not_pancan=~files["aliquot"].isin(pancan),
        _resequenced=files["centre"] == "41",
        _not_r=files["analyte"] != "R",
    ).sort_values(
        ["patient", "_not_pancan", "_resequenced", "vial", "_not_r", "plate", "file_id"],
        ascending=[True, True, True, True, True, False, True],
        kind="stable",
    )
    return ranked.drop_duplicates("patient", keep="first").drop(columns=["_not_pancan", "_resequenced", "_not_r"])


def flag_of_sample(aliquots: pd.Series, flagged: pd.Series) -> pd.Series:
    """The source's flag of each aliquot's tumour sample (barcode characters 1-15, `TCGA-XX-XXXX-01`), else missing.

    A flag on one RNA-seq aliquot covers every aliquot of the same tumour sample, so another vial, portion or
    re-sequencing of a flagged tumour does not ship in its place; `Do_not_use` gives the reason when an aliquot of the
    sample carries it.
    """
    flagged = flagged.sort_values(key=lambda reason: reason != "PanCanAtlas Do_not_use", kind="stable")
    by_sample = flagged.groupby(flagged.index.str[:15]).first()
    return aliquots.str[:15].map(by_sample)


def one_file_per_patient_all_types(raw: dict) -> pd.DataFrame:
    """The primary-tumour files of all 33 projects: the flagged tumour samples out (`flag_of_sample`), one file per
    patient.
    """
    files = raw["files"]
    files = files[files["sample_type"].isin(PRIMARY_SAMPLE_TYPES)]
    files = files[flag_of_sample(files["aliquot"], flagged_aliquots(raw["annotations"])).isna()]
    return one_file_per_patient(files, pancan_rna_aliquots(raw["annotations"]))


def kidney_50bp(files: pd.DataFrame, lengths: pd.Series) -> pd.Series:
    """Whether a file is a clear-cell or papillary kidney tumour of the 50 bp runs (`RUN_50BP_TYPES`)."""
    assert files.loc[files["project"].isin(RUN_50BP_TYPES), "aliquot"].isin(lengths.index).all()
    return files["project"].isin(RUN_50BP_TYPES) & (files["aliquot"].map(lengths) == READ_LENGTH_50BP)


def selected_files(raw: dict) -> pd.DataFrame:
    """The files that ship: one per patient (`one_file_per_patient_all_types`), then the four BCGSC-only types, the
    glioblastomas and the clear-cell and papillary kidney tumours of the 50 bp runs out.
    """
    files = one_file_per_patient_all_types(raw)
    files = files[~files["project"].isin(BCGSC_ONLY + OWN_ROUTE)]
    return files[~kidney_50bp(files, raw["read_lengths"])]


class TcgaPancancerTumorType(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Which of 27 cancer types is a tumour, judged from the gene expression of a tumour sample?",
        use_case=(
            "A pathologist or oncologist facing a cancer of unknown primary has the biopsy RNA-sequenced and uses the "
            "profile to name the most likely cancer type, which sets a site-specific treatment; the source names "
            "such cancers as a potential clinical use of its classification (Hoadley et al. 2018, Discussion)."
        ),
        row=(
            "The primary tumour of one patient of The Cancer Genome Atlas: 7,840 adult patients of 28 TCGA projects, "
            "submitted through 618 tissue source sites, one RNA-seq profile each (period not stated in the files)."
        ),
        predicted=(
            "The TCGA project the tumour was enrolled in: its cancer type as the contributing hospital's pathology "
            "diagnosed it (colon and rectum as one colorectal class), a mix of organ and histology, from 1,083 breast "
            "carcinomas down to 34 bile-duct cancers."
        ),
        known=(
            "The expression of 58,314 genes in the tumour sample (TPM from RNA sequencing), no clinical field; the "
            "patient's sex is readable from the sex-chromosome genes."
        ),
        split=(
            "Whole tissue source sites are held out. A site is one institution's submissions to one TCGA study, so a "
            "test tumour's submission batch is unseen, but its institution trains for about 80% of test tumours. The "
            "site holding 71 of the 78 adrenocortical carcinomas always trains. Every test tumour's sequencing centre "
            "and library type are in training, so the scores stay optimistic for another laboratory."
        ),
        changes=(
            "We read the GDC's per-sample files instead of the published pan-cancer matrix, batch-corrected over all "
            "samples, drop the tumour samples the source's quality review flagged, keep one profile per patient, and drop "
            "the tumours whose sequencing route or runs mark their class: the oesophageal, stomach, ovarian and "
            "leukaemia tumours (one centre alone), the glioblastomas, and the clear-cell and papillary kidney tumours "
            "of the 2011 50 bp runs."
        ),
        fit="approximate",
        fit_reason=(
            "Untreated, pathology-confirmed primaries stand in for metastases of unknown origin: a classifier of TCGA "
            "and ICGC primaries reached 98.5% accuracy in cross-validation and 96.7% on TCGA metastases, but 87.0% and "
            "72.5% on two clinical FFPE series, a gap of laboratory and specimen as much as selection. Stomach, "
            "oesophagus and ovary, common origins of such cancers, are no class here, so a model calls them another "
            "type."
        ),
    )

    # Dataset
    unique_name = "tcga_pancancer_tumor_type"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="GOV Website",
            url="https://gdc.cancer.gov/about-data/publications/pancanatlas",
            license=(
                "NCI Genomic Data Commons open-access tier (no login): under the NIH Genomic Data Sharing policy, users "
                "do not try to identify participants and acknowledge the GDC and the dataset in publications"
            ),
            year="2018",
            bibtex="""
                @article{hoadley2018cell,
                  title={Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer},
                  author={Hoadley, Katherine A and Yau, Christina and Hinoue, Toshinori and Wolf, Denise M and Lazar, Alexander J and Drill, Esther and Shen, Ronglai and Taylor, Alison M and Cherniack, Andrew D and Thorsson, V{\\'e}steinn and others},
                  journal={Cell},
                  volume={173},
                  number={2},
                  pages={291--304.e6},
                  year={2018},
                  doi={10.1016/j.cell.2018.03.022}
                }
            """,
        ),
    )
    split_leaf = "L-PLACE.groups"
    time_basis = TimeBasis(
        "UnseenGroup",
        """
        the use case is a cancer of unknown primary from any hospital, so whole tissue source sites are held out. A
        site is one institution's submissions to one TCGA study (618 sites of 191 institutions), and each holds one
        cancer type because the types are separate studies, so random patients would put a test tumour's submission
        batch into training with its label. The institution itself trains for about 80% of test tumours, under
        another type, so a new hospital stays partly untested. The cancer type does not change once the
        pathology is read and the profiles were measured on banked specimens, so time plays no role. Not tested:
        another sequencing laboratory, since every test tumour's centre is in training (the four types sequenced only
        at BCGSC and the glioblastomas, sequenced on a route of their own, are dropped).
        """,
        set_by="Andrej",
        on="2026-12-03",
        note="`ForcedIIDFromGrouped` before",
    )
    download_description = """
        The open-access STAR-Counts files of the GDC (Data Release 46.0, 2026-08-10; listed on 2026-11-08), the
        PanCanAtlas sample quality annotations (GDC PanCanAtlas publication page) and the read groups of the RNA-seq
        alignments (GDC API, listed on 2026-12-07).

        mkdir -p local-data-warehouse/tcga_pancancer_tumor_type && cd local-data-warehouse/tcga_pancancer_tumor_type
        # 1. The listing of the 11,505 open STAR-Counts files of the 33 TCGA projects, the API's `data.hits` of every
        #    page (size 1000, from 0 to 11000) concatenated into one JSON list:
        curl -X POST https://api.gdc.cancer.gov/files -H "Content-Type: application/json" -d '{"filters": {"op": "and", "content": [{"op": "in", "content": {"field": "cases.project.program.name", "value": ["TCGA"]}}, {"op": "in", "content": {"field": "data_type", "value": ["Gene Expression Quantification"]}}, {"op": "in", "content": {"field": "analysis.workflow_type", "value": ["STAR - Counts"]}}, {"op": "in", "content": {"field": "access", "value": ["open"]}}]}, "fields": "file_id,file_name,file_size,md5sum,cases.submitter_id,cases.case_id,cases.project.project_id,cases.samples.submitter_id,cases.samples.sample_type,cases.samples.portions.analytes.aliquots.submitter_id", "format": "JSON", "size": 1000, "from": 0, "sort": "file_id:asc"}'
        #    -> gdc_files_star_counts_tcga.json
        # 2. The 10,308 primary-tumour files (sample type "Primary Tumor" or "Primary Blood Derived Cancer -
        #    Peripheral Blood"; 43.7 GB), from a gdc-client manifest of their id, file name, md5 and size:
        gdc-client download -m gdc_manifest_primary.txt -d star_counts
        # 3. The PanCanAtlas sample quality annotations (md5 05ddd2270fb1fb24fbdc2fe9bf7384e5):
        wget -O merged_sample_quality_annotations.tsv https://api.gdc.cancer.gov/data/1a7d7be8-675d-4e60-a105-19d4121bdebf
        # 4. The read groups of the 11,505 RNA-seq alignments of the 33 TCGA projects (listed on 2026-12-07; their
        #    metadata is open, the BAM files are not), for the read length of each aliquot; the `data.hits` of every
        #    page (size 1000, from 0 to 11000) concatenated into one JSON list:
        curl -X POST https://api.gdc.cancer.gov/files -H "Content-Type: application/json" -d '{"filters": {"op": "and", "content": [{"op": "in", "content": {"field": "cases.project.program.name", "value": ["TCGA"]}}, {"op": "in", "content": {"field": "data_type", "value": ["Aligned Reads"]}}, {"op": "in", "content": {"field": "experimental_strategy", "value": ["RNA-Seq"]}}, {"op": "in", "content": {"field": "analysis.workflow_type", "value": ["STAR 2-Pass Genome"]}}]}, "fields": "file_id,cases.samples.portions.analytes.aliquots.submitter_id,analysis.metadata.read_groups.read_group_name,analysis.metadata.read_groups.read_length,analysis.metadata.read_groups.is_paired_end", "format": "JSON", "size": 1000, "from": 0, "sort": "file_id:asc"}'
        #    -> gdc_read_groups_tcga_rnaseq.json
    """
    curation_comments = """
        We start with the GDC's open-access STAR-Counts gene expression files of the 33 TCGA projects (one file per RNA aliquot, GENCODE v36, Data Release 46.0), with the PanCanAtlas sample quality annotations (`merged_sample_quality_annotations.tsv`).

        - Prediction point: a tumour sample has been RNA-sequenced, and the model names its cancer type from the expression profile alone; no clinical field (sex, age, site of the biopsy) enters, though the patient's sex, known at that point anyway, is readable from XIST and the Y-chromosome genes. The source names cancers of unknown primary as the clinical use of its classification (Hoadley et al. 2018, Discussion).
        - Source: the data are the GDC's per-sample STAR-Counts files of Data Release 46.0 (`tpm_unstranded`, GENCODE v36); the task, the 33 TCGA cancer types of one primary tumour each, and the sample quality flags are those of the PanCanAtlas (Hoadley et al. 2018, Cell). The PanCanAtlas published the 33-type collection as one resource (Hoadley et al. 2018), hence the year; its RNA matrix (`EBPlusPlusAdjustPANCAN_IlluminaHiSeq_RNASeqV2.geneExp.tsv`) was batch-corrected with EB++ over all samples, sequencing centres and platforms included (STAR Methods, "RNA Data Batch Correction"), a transductive transform. We read the GDC's per-sample re-quantification instead: STAR alignment and counts of every aliquot on its own, released by the GDC in 2022.
        - Rows: the GDC files of a primary tumour, TCGA sample type 01 (solid) or 03 (the leukaemia's blood): 10,308 files of 10,122 patients. Normals, metastases (most melanomas: SKCM keeps 103 primaries), recurrences and second primaries are not the task's sample, so the GDC's sample type filters the files (`PRIMARY_SAMPLE_TYPES`). This filter is why the melanoma class is small: most TCGA melanomas are metastases. The rows are a selection against the use case (`Selection Bias` on the record): untreated primaries of high tumour content (TCGA's biospecimen criteria) whose type the source's pathology review confirmed, while the use case types a metastasis whose origin no one could find; the 394 metastatic files the filter drops are 368 melanomas and 26 others.
        - Dropped, by the source's own quality flags in the PanCanAtlas annotations (decision table): 182 files marked `Do_not_use` (a prior malignancy or its treatment, a sample outside the study protocol such as pancreatic neuroendocrine tumours in PAAD, failed expression QC) and 225 more that the TCGA working groups' pathology review excluded (`AWG_excluded_because_of_pathology`: 73 prostate samples with degraded RNA, 39 lung tumours without a clear adenocarcinoma or squamous histology, sarcomas of another type, tumours that did not arise in the organ). Their label or their RNA is in doubt by the source's own review; 397 patients leave. A flag on one RNA-seq aliquot drops every aliquot of the same tumour sample (barcode characters 1-15; curator's decision, 2026-12-12), so another vial, portion or re-sequencing of a flagged tumour does not ship in its place: per aliquot, 6 flagged tumours shipped through a second aliquot (a DCIS, a non-muscle-invasive bladder cancer, two prior malignancies and two lung tumours the pathology review could not call adenocarcinoma). Only the gene expression rows of the annotations count (`RNASeqV2`); the miRNA-seq rows flag their own libraries.
        - One row per patient: 145 patients have two or three primary files (another vial, portion or sequencing run of the same tumour); copies of one tumour across the split would leak (LEAK-17), and the use case is one profile per tumour. We keep the aliquot the PanCanAtlas analysed, then the original poly-A library over the 2024 total-RNA re-sequencing, then vial A, analyte R, the newest plate (`one_file_per_patient`). 9,725 patients.
        - Dropped, the four cancer types sequenced only at BCGSC (`BCGSC_ONLY`, decision table; curator's decision, 2026-12-03): 1,135 tumours, oesophageal 173, stomach 388, ovarian 423 and the leukaemia's 151. BCGSC sequenced every tumour of these types (but 5 ovarian ones) and no tumour of another type, so their sequencing route marks whole classes. Models recognise that route in tissues they never saw from BCGSC: a centre classifier trained on the other classes told held-out oesophageal and stomach tumours from their held-out UNC neighbours at ROC AUC 1.000 (a placebo split of UNC classes: median 0.48), and the type model's errors stayed on the centre's side (most errors of these classes went to another BCGSC class, the oesophageal squamous carcinomas to stomach rather than to the other squamous cancers). No tumour of the four types was sequenced elsewhere to align the route, and the source's EB++ correction is fitted on all rows (LEAK-30), so the rule on classes recorded through a separate route drops them (LEAK-39). The leukaemia, the one type from a single site, leaves with them. 8,590 rows.
        - Dropped, the glioblastomas (`OWN_ROUTE`, decision table; curator's decision, 2026-12-07): 284 tumours. None went through UNC's poly-A route of the lower-grade gliomas, their neighbour (512 of 514 at 48 bp paired-end): 155 came from the Broad Institute (76 bp paired-end), 128 from a 2024 total-RNA re-sequencing at UNC (Ribo-Zero libraries on a NovaSeq) and 1 from another centre. A logistic-regression signature of "not the standard route", learned on the other 26 types with neither glioma in training, told the Broad glioblastomas from the lower-grade gliomas at ROC AUC 0.9998 and the total-RNA ones at 0.996 (10 random site halves posing as the route: medians 0.49 and 0.58, none as far), and models use it: trained without the Broad glioblastomas, a linear model and LightGBM called 150 of the 155 lower-grade glioma, against 9 and 24 when as many random glioblastomas left training. The route cannot be aligned (no per-sample correction; the source's EB++ is fitted on all rows, LEAK-30), so the rule on classes recorded through a separate route drops them (LEAK-39), as for the BCGSC types. The glioma grade call leaves with them. 8,306 rows.
        - Dropped, the clear-cell and papillary kidney tumours of UNC's 2011 runs with 50 bp reads (`RUN_50BP_TYPES`, decision table; curator's decision, 2026-12-07): 466 tumours, 453 clear-cell and 13 papillary. The read length is that of the read groups of each aliquot's RNA-seq alignment on the GDC (`gdc_read_groups_tcga_rnaseq.json`, one length per file); the step runs after one file per patient. 453 of the 515 clear-cell tumours came from those runs, against 13 of the 279 papillary and none of the 65 chromophobe tumours. A signature of the 50 bp runs learned in breast, lung, head-and-neck and liver tumours told clear-cell from papillary and chromophobe tumours at ROC AUC 0.94 (10 random site halves: median 0.40, none as far), and models use it: trained without the 453, they called them papillary 73 (linear) and 88 (LightGBM) times, against 29 and 62 when as many random clear-cell tumours left training, and 31% of the 13 papillary tumours of those runs were misclassified (linear) against 7% of the papillary tumours at 48 bp. Dropping both sides of the pair removes the run batch from the kidney pair; 62 clear-cell tumours stay (54 at 48 bp, 7 at 45 bp, 1 at 76 bp). 7,840 rows. Two read lengths are each held by one class, and models do not use them (measured on 7,846 rows, 2026-12-12): the 7 clear-cell tumours at 45 bp (all on plate 1420) were wrong in 0 of 35 predictions of a linear model under the site folds (repeats 0-4), against 12.4% for the rest of the class, and a signature within the class told them apart at ROC AUC 0.79 against a placebo maximum of 0.80 (50 random sets of 7), within chance for 7 rows of one plate; the 12 lung adenocarcinomas at 49 bp were wrong 5.0% of the time against 5.3%, signature 0.71 against a placebo maximum of 0.65. Both are kept.
        - Features: the TPM of every GENCODE v36 gene in the file (`tpm_unstranded`, which sums to one million in every file: a per-sample scale, LEAK-30 does not apply), named `<gene name>_<Ensembl id>`, as published, not logged or filtered (a log or a cut of near-zero genes is the model's choice, and the raw TPM loses nothing); STAR's four alignment counters are no genes. We drop the 2,346 genes that are zero in every shipped tumour (the 44 Y-chromosome copies of the pseudo-autosomal genes among them); no gene copies another, so 58,314 genes ship, 46% of the cells zero. Width is no reason to cut further (CLEAN-22). Every file writes the TPM with four decimals, alike at every sequencing centre (trailing zeros dropped: 90% of the non-zero values show 4 decimals, 9% 3, 0.9% 2, at each centre), so the leak probe's number-format score (macro ROC AUC 0.994) reads which genes are zero, not how a file was written: a zero / non-zero indicator of 2,000 random genes alone scored 0.998 under the site folds (measured with the four BCGSC types still in).
        - Target: the TCGA project as the GDC names it, with colon (COAD) and rectum (READ) adenocarcinomas merged into one colorectal class (`CANCER_TYPES`): 27 classes, from 1,083 breast carcinomas down to 34 cholangiocarcinomas (48 lymphomas, 57 carcinosarcomas, 62 clear-cell and 65 chromophobe kidney tumours). Colon and rectum are one class because TCGA studied them as one colorectal cancer and the source groups them as COAD/READ, and a cancer of unknown primary with a colorectal profile is treated as colorectal. The pair is also hard to tell apart (6% of the rows carried 23 to 30% of a linear model's log loss); its pair ROC AUC (0.856 with random patients, 0.709 with institutions held out, 0.453 with site codes held out, measured on 7,846 rows) shows the institution training under the other label, not that only the site separates them. The project is the cancer type the contributing hospital's pathology diagnosed at enrolment, so it mixes organ and histology: three kidney types, two lung types, one glioma type (the lower-grade gliomas), cervical squamous carcinomas with endocervical adenocarcinomas.
        - Potential leak, kept on purpose: the read layout of UNC's runs still differs by class. With the BCGSC types and the glioblastomas dropped (above), UNC sequenced every shipped tumour with poly-A libraries, but 1 lung adenocarcinoma of the 2024 total-RNA re-sequencing (TCGA-05-4245), so no shipped type has a sequencing route of its own. That row is on another TPM scale: its Ribo-Zero library puts 52% of its TPM on small non-coding RNAs (misc_RNA; 0.06% in the poly-A rows) and 36% on protein-coding genes (93%), so its protein-coding genes read about 2.6 times lower than in the rest of its class; kept, as one row of 459 cannot carry its class and its label is not in doubt (curator's decision, 2026-12-12). The runs differ in read length and layout: 76 bp single-end reads only in the endometrial and colorectal tumours (603 rows), 50 bp paired-end runs mostly in the breast and lung squamous tumours (1,010 of the 1,065 rows; the kidney ones of those runs are dropped, above); the source removed such effects with EB++ over all samples (STAR Methods), which we do not use (LEAK-30), and no per-sample correction exists. The route marks live in the gene types a poly-A library captures badly: the small non-polyadenylated RNAs alone (snRNA, snoRNA, miRNA, rRNA and the like) told the two glioblastoma routes apart at ROC AUC 0.994, the replication histones alone at 0.998. Kept with this note (curator's decision, 2026-12-09): 355 of the 528 endometrial and 248 of the 597 colorectal tumours were sequenced 76 bp single-end, and no tumour of another type was. The route is recognised across classes: within either class single-end and paired-end separate at ROC AUC 1.00, and a signature learned in the colorectal tumours separates the endometrial tumours from the carcinosarcomas at 0.92 and from the cervical tumours at 0.86 (0 of 10 placebos as far). Models use it little: trained without one class's single-end tumours, that class's recall falls by 0.01 to 0.04, and the colorectal tumours lost go to the endometrial class, the other single-end type, not to a tissue neighbour. We keep them because the route is TCGA-wide (UNC sequenced every shipped type centrally), so it crosses the sites and the site split cannot hold it out; models use it little and not between neighbouring classes; the 50 bp batches are kept the same way (below); and dropping the single-end tumours would cost 603 rows (67% of the endometrial, 42% of the colorectal tumours). The 50 bp batches of the lung squamous (213) and breast (797) tumours are recognisable within the class (ROC AUC 0.98 and 0.99), but training without them moves their recall by at most 0.03, in either direction (lung squamous 0.87 / 0.90 linear, 0.88 / 0.87 LightGBM, without / with them); for the lung pair (213 squamous tumours at 50 bp against 4 adenocarcinomas) only this model-use test was run, not the cross-class signature test that decided the kidney batch (above).
        - Tissue source site and plate: a tissue source site (barcode characters 6-7) is one institution's submissions to one TCGA study, not a hospital: the GDC's code table maps the 618 shipped codes to 191 institutions, 100 of which sent more than one type (6,487 of 7,846 rows, counted before the six flagged tumours left; Pittsburgh 19 codes over 18 types). So each site holds one type by construction, as the types are separate studies, and the site shows in the profile (two sites of one type told apart at a median ROC AUC of 0.73; among a test tumour's 5 nearest training tumours 32% share its site, against 1.7% by chance), so the split holds out whole sites (`site_group`, splits comment). The sequencing plates are a second such batch, which the site split does not hold out: 111 of the 198 plates hold one type (3,336 rows, 43%), the adrenocortical, bile-duct, carcinosarcoma and uveal melanoma tumours each sit on one plate, two plates of one type from one site are told apart at a median ROC AUC of 0.81 (0.55 with the plates shuffled; 153 pairs), and plates span sites, so 92 to 100% of a test fold's tumours share their plate with a training tumour. Kept with this note (curator's decision, 2026-12-09; measured on the 28 types, 8,596 rows, before the glioblastomas and the 50 bp kidney tumours left): the type call's errors do not follow plates, 9.4% (linear) and 8.7% (LightGBM) of errors go to a class that trains on the test row's plate, against 8.6% and 7.5% with plates permuted (p 0.31 and 0.27); removing the training rows that share a test row's plate (7,751 matched rows, classes kept) raises log loss only from 0.233 to 0.249 (linear) and from 0.170 to 0.187 (LightGBM), about 0.016. A plate signature carried to another type separates its plates at a median ROC AUC of 0.70, and for the classes held on one or two plates a signature learned from the plate's other types ranks the class against its neighbours at 0.92 (mesothelioma, on two plates), 0.85 (uveal melanoma), 0.72 (carcinosarcoma) and 0.63 (bile duct, inside the placebo spread). Every split that holds plates out empties classes (splits comment).
        - Metric: the multiclass fallback `log_loss`. Macro ROC AUC saturates (0.998 to 0.999 for a linear model), log loss still spreads model families; for a pathologist, top-1 and top-3 accuracy are the readings the tissue-of-origin field reports, and both follow from the predicted probabilities.
        - Note: `treehouse_pediatric_tumor_type` re-quantifies 9,806 TCGA datasets of the same tumours (TOIL/RSEM); only its paediatric cut ships, which shares 366 TCGA tumours with this task under other labels (record assessment of 2026-11-08), so the two are distinct tasks. The TCGA records with other targets on the same tumours (`tcga_lung_histology`, `tcga_kidney_cancers`, `tcga_coad_molecular_subtype`, `sarcoma`) are distinct tasks too.
    """
    splits_comment = """
        Grouped by tissue source site (`site_group`), the leaf L-PLACE.groups of the split tree (curator's decisions, 2026-12-03 and 2026-12-12, Andrej): the use case types a cancer of unknown primary from any hospital, and the data holds 618 sites ([PLACE.several]). A tissue source site is one institution's submissions to one TCGA study, so what the folds hold out are site-and-study batches: the 618 codes come from 191 institutions, and for 79 to 80% of a fold's test tumours the institution is in training under another type, so a new hospital stays partly untested. Each site holds one type because the types are separate studies, and the site shows in the profile (two sites of one type told apart at ROC AUC 0.54 to 0.96, median 0.73, over 20 types), so random patients would put a test tumour's submission batch into training with its label. The use case sets this task apart from `sarcoma`, cut from the same GDC collection, which keeps random patients: its use case is a reference centre typing its own patients, and its site cost is mostly class mix (Memorial Sloan Kettering holds 40 of its 50 dedifferentiated liposarcomas), not the site read from the profile; here the use case is a tumour from any hospital, and the single-class codes are why random patients would be optimistic. Every site is a group (the leukaemia, the one type from a single site, left with the other types sequenced only at BCGSC). Site OR, which holds 71 of the 78 adrenocortical carcinomas and no other type, trains in every split (curator's decision, 2026-12-12): held out like any site it left the class 3 to 7 training tumours in a third of the splits, where those rows carried 17 to 59% of LightGBM's fold log loss and 8 to 17% of a linear model's. The folds are drawn over the other 617 groups (one label each), stratified on the type: 205 or 206 test sites and 2,109 to 3,188 test tumours a fold, no test site in training, and every class in every training and test side; adrenocortical trains on 73 to 77 tumours and is tested on 1 to 5 (its 7 tumours from 4 other sites), the bile-duct cancers train on as few as 7 and the 62 clear-cell kidney tumours on 28 to 53. On the shipped 7,840 rows, repeats 0-2 (9 splits; log loss, mean and range), holding out sites instead of random patients (stratified 3-fold) costs little: a linear model (PCA of the 5,000 most variable genes) 0.091 (0.073 to 0.106) against 0.109 (0.098 to 0.121), LightGBM (2,000 genes) 0.135 (0.106 to 0.168) against 0.171 (0.135 to 0.218), ranges overlapping. Not held out: the sequencing centre, since every test tumour's centre is in training (curation notes), so the scores stay optimistic for another laboratory; and the plates, which span sites (92 to 100% of the test tumours share a plate with training; 111 of the 198 plates hold one type, 3,336 rows). Holding plates out empties classes (measured on the 28 types, 8,596 rows): plate and site together are infeasible (one connected component of 8,191 rows), folds grouped by plate leave 4 to 6 classes out of a fold's training or test side (log loss 1.45 linear, 1.38 LightGBM), and the site folds with the test plates purged from training keep 441 to 687 training rows (log loss 15.5 / 15.6). The type call does not lean on the plates: removing the training rows that share a test row's plate raised log loss by about 0.016, and its errors go to a class training on the row's plate no more often than with plates permuted (p 0.31 and 0.27), so the plates are kept with a note (curator's decision, 2026-12-09).
    """

    accepted_check_warnings = {
        "splits_rows_never_tested": (
            "The 71 adrenocortical carcinomas of site OR train in every split and are never tested: with that site "
            "held out the class trained on 3 to 7 tumours, while a deployed model trains on all 78; the class is "
            "tested on its 7 tumours from the 4 other sites, 1 to 5 per split (Andrej, 2026-12-12, review issue 12)."
        ),
    }

    # Task
    target = "cancer_type"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "Hoadley et al. (2018, Cell) cluster the tumours (consensus clustering of each platform, iCluster across "
            "platforms) and train no classifier of the cancer type, so the source scores no type prediction; the "
            "GDC and PanCanAtlas pages define no task. log_loss is the multiclass fallback."
        ),
    )
    grouping = Grouping(
        on=GROUP,
        labels="per_group",
        prediction_unit="row",
        context="none",
        definition="""
            One group is a tissue source site (TCGA barcode characters 6-7): one institution's submissions to one TCGA
            study, 618 sites of 1 to 162 patients from 191 institutions, each of one cancer type. The use case types a
            cancer of unknown primary from any hospital, so whole sites are held out, and the institution is in
            training for about 80% of test tumours, under another type; the site that holds 71 of the 78
            adrenocortical carcinomas trains in every split. Each tumour is one prediction.
        """,
    )

    prepared_raw_files = ("tpm_primary.parquet", "genes.parquet")

    def _make_splits(self, df: pd.DataFrame) -> SplitPlan:
        # The protocol's grouped folds (one label per site, stratified on the type) over every site but the reference
        # site, whose tumours join every training side; the repeats follow all 618 sites, as the default would.
        task = self.task_metadata
        reference = (df[GROUP] == REFERENCE_SITE).to_numpy()
        assert set(df.loc[reference, self.target]) == {"Adrenocortical Carcinoma"}, "the reference site holds one type"
        n_repeats, n_folds = recommended_dimensions(df, group_on=GROUP, group_labels=task.group_labels)
        others = np.flatnonzero(~reference)
        drawn = grouped_splits(
            df.iloc[others].reset_index(drop=True),
            n_repeats=n_repeats,
            n_folds=n_folds,
            group_on=GROUP,
            group_labels=task.group_labels,
            stratify_on=task.stratify_on,
            random_state=self.SPLIT_RANDOM_STATE,
        )
        always = np.flatnonzero(reference)
        splits = {
            repeat: {
                fold: (np.sort(np.concatenate([others[train], always])).tolist(), np.sort(others[test]).tolist())
                for fold, (train, test) in folds.items()
            }
            for repeat, folds in drawn.items()
        }
        adrenocortical = (df[self.target] == "Adrenocortical Carcinoma").to_numpy()
        for folds in splits.values():
            for train, test in folds.values():
                assert not set(df[GROUP].iloc[train]) & set(df[GROUP].iloc[test]), "a site on both sides"
                assert adrenocortical[train].any(), "adrenocortical missing from a training side"
                assert adrenocortical[test].any(), "adrenocortical missing from a test side"
        n_sites = df[GROUP].nunique()
        comment = (
            f"Repeated {n_folds}-fold cross-validation over the groups of `{GROUP}` (one label each) but "
            f"`{REFERENCE_SITE}`, stratified on `{task.stratify_on}`: {n_repeats} repeat(s) x {n_folds} folds, "
            f"{n_repeats * n_folds} splits, the repeats set by the {n_sites:,} groups (SPLIT-33); the "
            f"{int(reference.sum())} tumours of `{REFERENCE_SITE}` train in every split."
        )
        return SplitPlan(splits=splits, comment=comment)

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        # One wide table of the TPM column of every primary-tumour file (rows: file ids, columns: Ensembl gene ids).
        listing = json.loads((raw_dir / "gdc_files_star_counts_tcga.json").read_text())
        files = file_table(listing)
        files = files[files["sample_type"].isin(PRIMARY_SAMPLE_TYPES)].sort_values("file_id", kind="stable")
        genes, values = None, []
        for file_id, file_name in zip(files["file_id"], files["file_name"], strict=True):
            table = pacsv.read_csv(
                raw_dir / STAR_FILES / file_id / file_name,
                read_options=pacsv.ReadOptions(skip_rows=1),  # the `# gene-model: GENCODE v36` line
                parse_options=pacsv.ParseOptions(delimiter="\t"),
                convert_options=pacsv.ConvertOptions(
                    include_columns=["gene_id", "gene_name", "gene_type", "tpm_unstranded"],
                    column_types={"tpm_unstranded": pa.float64()},
                ),
            ).to_pandas()
            table = table[~table["gene_id"].str.startswith("N_")]  # STAR's four alignment counters, no genes
            if genes is None:
                genes = table[["gene_id", "gene_name", "gene_type"]].reset_index(drop=True)
            assert (table["gene_id"].to_numpy() == genes["gene_id"].to_numpy()).all(), file_id  # one gene order
            values.append(table["tpm_unstranded"].to_numpy())
        matrix = np.vstack(values)
        assert np.isfinite(matrix).all()
        columns = {gene: matrix[:, i] for i, gene in enumerate(genes["gene_id"])}
        tpm = pa.table({"file_id": files["file_id"].to_numpy(), **columns})
        pq.write_table(tpm, raw_dir / "tpm_primary.parquet")
        genes.to_parquet(raw_dir / "genes.parquet", index=False)

    def _load_raw(self, raw_dir: Path) -> dict:
        listing = json.loads((raw_dir / "gdc_files_star_counts_tcga.json").read_text())
        return {
            "files": file_table(listing),
            "annotations": pd.read_csv(raw_dir / "merged_sample_quality_annotations.tsv", sep="\t", dtype=str),
            "read_lengths": read_lengths(json.loads((raw_dir / "gdc_read_groups_tcga_rnaseq.json").read_text())),
            "genes": pd.read_parquet(raw_dir / "genes.parquet"),
            "tpm": pd.read_parquet(raw_dir / "tpm_primary.parquet").set_index("file_id"),
        }

    def _clean(self, raw: dict) -> pd.DataFrame:
        # 1. The primary tumours, without the flagged tumour samples (`flag_of_sample`), one file per patient, without
        #    the four types sequenced only at BCGSC (`BCGSC_ONLY`), the glioblastomas (`OWN_ROUTE`) and the clear-cell
        #    and papillary kidney tumours of the 50 bp runs (`RUN_50BP_TYPES`).
        files = selected_files(raw)
        # 2. The features: each gene's TPM in that file, named `<gene name>_<Ensembl id without version>`.
        genes = raw["genes"]
        names = genes["gene_name"] + "_" + genes["gene_id"].str.replace(r"\.\d+", "", regex=True)
        assert names.is_unique
        df = raw["tpm"].loc[files["file_id"].to_numpy()]
        df.columns = names.to_numpy()
        # 3. The target: the TCGA project, in its GDC name, colon and rectum as one colorectal class.
        df[self.target] = files["project"].map(CANCER_TYPES).to_numpy()
        assert df[self.target].notna().all()
        # 4. Drop the genes constant over the shipped rows (zero in every tumour), then exact copies of a column.
        features = df.drop(columns=[self.target])
        constant = features.columns[features.nunique() <= 1]
        features = features.drop(columns=constant)
        df = df.drop(columns=[*constant, *exact_copy_columns(features)])
        # 5. The group (never a feature): the tissue source site.
        df[GROUP] = pd.Categorical("site " + files["site"].to_numpy())
        return df

    def _decisions(self, raw: dict, df: pd.DataFrame) -> list[Decision]:
        files = raw["files"]
        primary = files[files["sample_type"].isin(PRIMARY_SAMPLE_TYPES)]
        reason = flag_of_sample(primary["aliquot"], flagged_aliquots(raw["annotations"]))
        kept = primary[reason.isna()]
        per_patient = one_file_per_patient_all_types(raw)
        bcgsc = per_patient["project"].isin(BCGSC_ONLY)
        glioblastoma = per_patient["project"].isin(OWN_ROUTE)
        run_50bp = kidney_50bp(per_patient, raw["read_lengths"])
        shipped = selected_files(raw)
        assert len(shipped) == len(per_patient) - int(bcgsc.sum()) - int(glioblastoma.sum()) - int(run_50bp.sum())
        rows = pd.DataFrame(
            {
                "files": [
                    len(primary),
                    int((reason == "PanCanAtlas Do_not_use").sum()),
                    len(kept),
                    len(per_patient),
                    int(bcgsc.sum()),
                    int(glioblastoma.sum()),
                    int(run_50bp.sum()),
                    len(shipped),
                ],
                "patients": [
                    primary["patient"].nunique(),
                    None,
                    kept["patient"].nunique(),
                    per_patient["patient"].nunique(),
                    int(bcgsc.sum()),
                    int(glioblastoma.sum()),
                    int(run_50bp.sum()),
                    shipped["patient"].nunique(),
                ],
            },
            index=pd.Index(
                [
                    "primary-tumour files on the GDC (sample type 01, and 03 for the leukaemia)",
                    "marked Do_not_use by the PanCanAtlas, dropped",
                    "after also dropping the working groups' pathology exclusions",
                    "one file per patient",
                    "oesophageal, stomach, ovarian and leukaemia tumours (sequenced only at BCGSC), dropped",
                    "glioblastomas (none on the lower-grade gliomas' sequencing route), dropped",
                    "clear-cell and papillary kidney tumours of the 2011 runs with 50 bp reads, dropped",
                    "shipped rows",
                ],
                name="step",
            ),
        ).astype("Int64")
        rows.loc["excluded by the working groups' pathology review, dropped", "files"] = int(
            (reason == "excluded by the working group's pathology review").sum()
        )
        rows = rows.iloc[[0, 1, 8, 2, 3, 4, 5, 6, 7]]
        by_class = (
            pd.crosstab(primary["project"].rename("cancer type"), reason.fillna("kept (before one per patient)"))
            .rename(index=PROJECT_NAMES)
            .loc[lambda t: t.drop(columns="kept (before one per patient)").sum(axis=1) > 0]
        )
        centre = pd.crosstab(
            per_patient["project"].map(CANCER_TYPES).rename("cancer type"),
            per_patient["centre"].map(SEQUENCING_CENTRES).fillna("other").rename("sequencing centre"),
        )
        centre = centre[centre.drop(columns="UNC", errors="ignore").sum(axis=1) > 0]
        dropped_types = {CANCER_TYPES[p] for p in BCGSC_ONLY + OWN_ROUTE}
        centre["shipped"] = np.where(centre.index.isin(dropped_types), "no (dropped)", "yes")
        kidney = per_patient[per_patient["project"].isin(["KICH", "KIRC", "KIRP"])]
        kidney_runs = pd.crosstab(
            kidney["project"].map(CANCER_TYPES).rename("cancer type"),
            kidney["aliquot"].map(raw["read_lengths"]).map(lambda n: f"{n} bp reads").rename("read length"),
        )
        kidney_runs["dropped"] = run_50bp[kidney.index].groupby(kidney["project"].map(CANCER_TYPES)).sum()
        sites = (
            shipped.assign(cancer_type=shipped["project"].map(CANCER_TYPES))
            .groupby("cancer_type")["site"]
            .agg(rows="size", sites="nunique", largest_site=lambda s: s.value_counts().iloc[0])
            .rename_axis("cancer type")
            .sort_values(["sites", "rows"], kind="stable")
        )
        n_genes = len(raw["genes"])
        n_kept = df.shape[1] - 1
        columns = pd.DataFrame(
            {"columns": [n_genes, n_genes - n_kept, n_kept]},
            index=pd.Index(
                ["genes in a GENCODE v36 file", "constant over the shipped rows or a copy, dropped", "features kept"],
                name="step",
            ),
        )
        return [
            Decision(
                title="Rows: primary tumours, the source's quality flags out, one profile per patient",
                why=(
                    "The task's sample is a primary tumour. The PanCanAtlas annotations mark aliquots not to use (a "
                    "prior malignancy or treatment, outside the study protocol, failed expression QC) and the "
                    "aliquots the TCGA working groups' pathology review excluded (another type, no tumour, degraded "
                    "RNA); both leave. A patient with several files keeps one: the aliquot the PanCanAtlas analysed, "
                    "then the original poly-A library over the 2024 total-RNA re-sequencing, then vial A, analyte R "
                    "and the newest plate."
                ),
                evidence=rows,
            ),
            Decision(
                title="The flagged primary-tumour files by cancer type",
                why="Most pathology exclusions are prostate samples with degraded RNA and lung tumours without a "
                "clear adenocarcinoma or squamous histology.",
                evidence=by_class,
            ),
            Decision(
                title="The four cancer types sequenced only at BCGSC and the glioblastomas are dropped",
                why=(
                    "UNC sequenced 28 of the 33 types. BCGSC sequenced every oesophageal, stomach and leukaemia "
                    "tumour and all but 5 ovarian tumours, and no tumour of another type; models recognise that route "
                    "in tissues they never saw from BCGSC and it cannot be aligned, so the four types leave "
                    "(curator's decision, 2026-12-03). No glioblastoma went through UNC's poly-A route of the "
                    "lower-grade gliomas (Broad Institute 155, a 2024 total-RNA re-sequencing at UNC 128, one other); "
                    "a route signature learned in the other types tells them from the lower-grade gliomas and models "
                    "use it, so they leave too (curator's decision, 2026-12-07)."
                ),
                evidence=centre,
            ),
            Decision(
                title="The clear-cell and papillary kidney tumours of the 2011 50 bp runs are dropped",
                why=(
                    "Most clear-cell kidney tumours were sequenced in UNC's 2011 runs with 50 bp reads, few papillary "
                    "and no chromophobe ones (read length from the GDC read groups of each aliquot's alignment). A "
                    "signature of the 50 bp runs learned outside the kidney tells clear-cell from papillary and "
                    "chromophobe tumours, and models use it on that pair, so the tumours of those runs leave on both "
                    "sides of the pair (curator's decision, 2026-12-07)."
                ),
                evidence=kidney_runs,
            ),
            Decision(
                title="The split holds out whole tissue source sites (site-and-study batches)",
                why=(
                    "A tissue source site is one institution's submissions to one TCGA study, so each holds one "
                    "cancer type, and the site shows in the profile: random patients would put a test tumour's "
                    "submission batch into training with its label. The institution itself trains for about 80% of "
                    "test tumours. Every class spans at least 4 sites. The fewest sites: chromophobe kidney 4, "
                    "adrenocortical 5 (71 of 78 at site OR, which trains in every split), uveal melanoma 6."
                ),
                evidence=sites,
            ),
            Decision(
                title="Genes constant over the shipped rows are dropped",
                why="A gene with zero TPM in every shipped tumour carries nothing; no gene copies another exactly.",
                evidence=columns,
            ),
        ]
