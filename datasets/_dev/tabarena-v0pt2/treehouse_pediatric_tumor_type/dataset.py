"""Curated dataset definition for `treehouse_pediatric_tumor_type` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Grouping,
    Metric,
    Source,
    SplitPlan,
    TaskSummary,
    TimeBasis,
    anonymize_ids,
)

CLINICAL_FILE = "GSE294351_clinical_Treehouse-Tumor-Compendium-25.01-PolyA_20250131v1.tsv.gz"
"""The compendium's clinical table: one row per RNA-seq dataset (13,359), keyed by `th_dataset_id`."""

EXPRESSION_FILE = "GSE294351_Tumor-25.01-Polya_hugo_log2tpm_58581genes_2025-02-27.tsv.gz"
"""The expression matrix: 58,581 HUGO genes (rows) x 13,359 datasets (columns), log2(TPM + 1)."""

PEDAYA_FILE = "pedaya_log2tpm.parquet"
"""The paediatric, adolescent and young-adult datasets of the matrix (`pedaya` yes), one row per dataset."""

MIN_DONORS = 10
"""A diagnosis ships as a class when at least this many donors hold it; on the hospital split the rarer diagnoses
would carry far more of a model's log loss than their share of the tested rows (TP-8, TP-7)."""

PARTNER_SETS = (
    ("TH40",),
    ("TH27",),
    ("TH03",),
    ("TH02", "TH34"),
    ("TH06", "TH38", "TH16", "TH04", "TH44", "TH46"),
)
"""The test sides of the split: Treehouse's 11 clinical partner hospitals (`TH*` studies), one set per split.

A set holds at least 33 shipped datasets (SPLIT-14): TH40, TH27 and TH03 stand alone; the other eight hospitals hold
93 datasets, enough for two sets and not three. TH02 holds only glioma and is paired with TH34. The research studies
(TARGET, St. Jude, TCGA and the `THR*` studies) are never tested.
"""

MIN_TEST_DATASETS = 33
"""The least number of datasets a test set holds (SPLIT-14)."""

NOT_GENES = ("age_at_diagnosis", "donor", "diagnosis")

SAME_TUMOUR = {
    "THR49_4750_S01": "THR30_0854_S01",
    "THR49_4752_S01": "THR30_0855_S01",
    "THR49_4754_S01": "THR30_0856_S01",
    "THR49_4765_S01": "THR30_0861_S01",
    "THR49_4774_S01": "THR30_0863_S01",
    "THR49_4775_S01": "THR30_0864_S01",
}
"""Datasets of two NCI sarcoma deposits (THR49, SRA SRP083915; THR30, dbGaP phs000768) that are one tumour.

Each pair is joined into one donor, and the THR49 copy is dropped from the rows (`shipped_cut`).

Without a shared id: each pair agrees in sex and age (within a year) and correlates at 0.9958 to 0.9973 over the
expressed genes, while no other pair of datasets of different donors in the cut passes 0.9913 (decision table).
"""


def read_clinical(raw_dir: Path) -> pd.DataFrame:
    """The clinical table as text, with the source's `unknown` and `unavailable` kept as written."""
    return pd.read_csv(raw_dir / CLINICAL_FILE, sep="\t", dtype=str, keep_default_na=False)


def patient_ids(row: pd.Series) -> list[str]:
    """Every id of the patient a dataset names; the first is always present.

    TARGET and TCGA datasets carry their barcode: the patient is TARGET's USI (`PAKSWW` of `TARGET-20-PAKSWW-03A-01R`,
    the same patient under another TARGET project code) or TCGA's `TCGA-XX-XXXX`; a Treehouse dataset id is
    `<site>_<donor>_S<sample>`, so its donor is the id without the sample. St. Jude's patient id (`SJBALL021807` of
    `SJBALL021807_D1`) and the study's own donor id link datasets of one patient across studies.
    """
    dataset = row["th_dataset_id"]
    if dataset.startswith("TARGET-"):
        ids = ["TARGET-" + dataset.split("-")[2]]
    elif dataset.startswith("TCGA-"):
        ids = [dataset[:12]]
    else:
        ids = [re.sub(r"_S\d+$", "", dataset)]
        if row["study_donor_id"] != "unavailable":
            ids.append(row["study_id"] + "|" + row["study_donor_id"])
    for text in (row["study_dataset_id"], row["study_donor_id"]):
        if match := re.match(r"SJ[A-Z]+\d+", text):
            ids.append(match.group(0))
    if dataset in SAME_TUMOUR:
        ids.append(re.sub(r"_S\d+$", "", SAME_TUMOUR[dataset]))
    return ids


def donor_key(clinical: pd.DataFrame) -> pd.Series:
    """The donor of each dataset: the datasets linked by any patient id (`patient_ids`), named by the smallest id."""
    parent: dict[str, str] = {}

    def root(key: str) -> str:
        while parent.setdefault(key, key) != key:
            key = parent[key]
        return key

    ids = [patient_ids(row) for _, row in clinical.iterrows()]
    for first, *others in ids:
        for other in others:
            a, b = root(first), root(other)
            if a != b:
                parent[max(a, b)] = min(a, b)
    return pd.Series([root(first) for first, *_ in ids], index=clinical.index)


def on_tpm_grid(values: np.ndarray) -> np.ndarray:
    """log2(TPM + 1) with the TPM rounded to RSEM's two decimals, recomputed for every value.

    RSEM writes TPM with two decimals, and every dataset of the compendium is on that grid except TCGA's and TARGET's
    (about 40% of their positive values on it; 0.0101, 0.0201, 0.0301 where the others have 0.01, 0.02, 0.03), so the low
    values alone would name the source. Rounding moves a value by at most 0.0071 (log2 units). Every value is
    recomputed, also those already on the grid (they move by less than 1e-9): recomputing only the off-grid ones
    left them with more written decimals than the rest, a new mark of the source (LEAK-13).
    """
    return np.log2(np.round(np.exp2(values) - 1, 2) + 1)


def paediatric_cut(clinical: pd.DataFrame) -> pd.DataFrame:
    """The datasets flagged `pedaya` yes, each with its donor and whether the source gives that donor two diagnoses."""
    cut = clinical[clinical["pedaya"] == "yes"].copy()
    cut["donor"] = donor_key(cut)
    cut["two_diagnoses"] = cut.groupby("donor")["disease"].transform("nunique") > 1
    return cut


# Sample types of a later sample, taken after the diagnosis the row is labelled with (SEL-7): TARGET's recurrent
# (02, 04, 40), post-treatment (41) and other later marrow (42) codes, TCGA's recurrent tumour (02), and St. Jude's
# relapse (`R`) and autopsy (`A`) suffixes. TCGA's metastatic (06) and new primary (05) samples, St. Jude's `D` and
# `M`, and the unexplained `S` and `F` stay, as their timing is unstated.
TARGET_LATER = {"02", "04", "40", "41", "42"}
TCGA_LATER = {"02"}
ST_JUDE_LATER = {"R", "A"}


def later_sample(cut: pd.DataFrame) -> pd.Series:
    """Whether each dataset is a sample the source names as taken after the diagnosis (relapse, post-treatment,
    autopsy): TARGET's sample type (the barcode's fourth field, first two characters), TCGA's (characters 14-15), and
    for the other studies the suffix of St. Jude's sample id (`SJBALL021807_R1`).
    """
    dataset = cut["th_dataset_id"]
    target = dataset.str.startswith("TARGET-") & dataset.str.split("-").str[3].str[:2].isin(TARGET_LATER)
    tcga = dataset.str.startswith("TCGA-") & dataset.str[13:15].isin(TCGA_LATER)
    suffix = cut["study_dataset_id"].str.extract(r"^SJ[A-Z]+\d+_([A-Z])", expand=False)
    st_jude = ~dataset.str.startswith(("TARGET-", "TCGA-")) & suffix.isin(ST_JUDE_LATER)
    return target | tcga | st_jude


def shipped_cut(cut: pd.DataFrame) -> pd.DataFrame:
    """The cut without the donors of two diagnoses, the THR49 copies of `SAME_TUMOUR` (SPLIT-24) and the later
    samples (`later_sample`, SEL-7).
    """
    return cut[~cut["two_diagnoses"] & ~cut["th_dataset_id"].isin(SAME_TUMOUR) & ~later_sample(cut)]


def donor_studies(raw_dir: Path) -> pd.Series:
    """The studies of each shipped donor, keyed by the hashed donor of the frame (`anonymize_ids`)."""
    cut = shipped_cut(paediatric_cut(read_clinical(raw_dir)))
    donors = cut.groupby("disease")["donor"].nunique()
    cut = cut[cut["disease"].isin(donors.index[donors >= MIN_DONORS])]
    return cut.assign(donor=anonymize_ids(cut["donor"]).to_numpy()).groupby("donor")["study_id"].agg(frozenset)


def diagnosis_counts(cut: pd.DataFrame) -> pd.DataFrame:
    """Datasets, donors, studies and the largest study's share per diagnosis."""
    by = cut.groupby("disease")
    table = pd.DataFrame(
        {
            "datasets": by.size(),
            "donors": by["donor"].nunique(),
            "studies": by["study_id"].nunique(),
            "largest study": by["study_id"].agg(lambda s: s.value_counts().index[0]),
            "largest study's share": by["study_id"].agg(lambda s: s.value_counts(normalize=True).iloc[0]).round(2),
        }
    )
    return table.sort_values(["donors", "datasets"], ascending=False, kind="stable")


class TreehousePediatricTumorType(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Which diagnosis does a childhood or young-adult tumour have, judged from its RNA-seq expression?",
        use_case=(
            "A molecular tumour board or pathologist confirms or revises the diagnosis of a child's or young adult's "
            "tumour from its RNA-seq profile, the tumour sent by a hospital whose tumours the model has not seen, as "
            "Treehouse's clinical partners send theirs and the compendia are used 'to infer molecular diagnosis' "
            "(Beale et al. 2025)."
        ),
        row=(
            "One RNA-seq dataset of one tumour sample of a patient aged 0 to 32 (3,028 datasets of 2,935 patients from "
            "37 studies: TARGET, TCGA, St. Jude and Treehouse's clinical partners, processed by one pipeline)."
        ),
        predicted=(
            "The tumour's harmonised diagnosis, one of the 27 held by 10 or more donors: acute lymphoblastic leukaemia "
            "(27%), acute myeloid leukaemia (13%), glioma (10%), osteosarcoma, neuroblastoma, Wilms tumour and 21 more."
        ),
        known=(
            "The expression of 54,564 genes as log2(TPM + 1) and the patient's age at diagnosis in whole years "
            "(missing for 13% of the datasets); not the sex, the tumour site or a provisional diagnosis."
        ),
        split=(
            "Whole hospitals are held out: the research programmes (TARGET, St. Jude, TCGA and Treehouse's research "
            "studies) always train, and Treehouse's 11 clinical partner hospitals are tested in five sets, so the test "
            "data stands for a new hospital's tumours; 300 of the 3,028 datasets are scored."
        ),
        changes=(
            "We take the paediatric and young-adult cut only, drop the 84 diagnoses with fewer than 10 patients (210 "
            "datasets), 2 patients given two diagnoses, 5 tumours' second deposit and 228 samples taken after the "
            "diagnosis (relapse, post-treatment, autopsy), join a patient's datasets across "
            "studies, round the age down to whole years and every TPM to two decimals, removing marks of the source "
            "study, and drop the sex, which the expression carries."
        ),
        fit="approximate",
        fit_reason=(
            "Tumours of settled diagnosis stand in for the uncertain case a tumour board brings, and the model "
            "answers one of 27 common classes: the class floor drops 28% of the partner hospitals' tumours, rare and "
            "unspecified ones, and the partners' tumours are largely relapsed, refractory or rare cases. The five test "
            "sets hold 36 to 79 datasets and 23 of the 27 classes, so each split's score is noisy; 84 of the 300 "
            "scored datasets come from 34 patients with 2 to 6 of them. The model gets no provisional diagnosis, "
            "which a board would have."
        ),
    )

    # Dataset
    unique_name = "treehouse_pediatric_tumor_type"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            # UCSC Treehouse Childhood Cancer Initiative, deposited on NCBI GEO with a data descriptor (Scientific Data)
            platform="Other",
            url="https://doi.org/10.1038/s41597-025-05376-z",
            license=(
                "Not stated for the data: released on NCBI GEO (GSE294351) 'without access restrictions' (Beale et al. "
                "2025); the descriptor is CC BY 4.0"
            ),
            year="2025",
            bibtex="""
                @article{beale2025treehouse,
                  title={Consistently processed RNA sequencing data from 50 sources enriched for pediatric data},
                  author={Beale, Holly C. and Learned, Katrina and Kephart, Ellen T. and Lyle, A. Geoffrey and van den Bout, Anouk and McCabe, Molly and Echandia-Monroe, Kathryn and Khare, Mansi J. and Huang, Elise Y. and Jariwala, Sneha and Antilla, Reyna and Cheney, Allison and Lee, Alex G. and Sayles, Leanne C. and Leung, Stanley G. and Vasquez, Yvonne A. and Sanders, Lauren and Haussler, David and Salama, Sofie R. and Sweet-Cordero, E. Alejandro and Vaske, Olena M.},
                  journal={Scientific Data},
                  volume={12},
                  pages={1134},
                  year={2025},
                  doi={10.1038/s41597-025-05376-z}
                }
            """,
        ),
    )
    split_leaf = "L-PLACE.sets"
    time_basis = TimeBasis(
        "UnseenGroup",
        """
        the use case is a tumour sent by a hospital the model has not seen, as Treehouse's clinical partners send
        theirs, so the split holds out each partner hospital (in five sets) and trains on the research programmes and
        the other partners; when a tumour was sequenced plays no role, as its diagnosis does not change. It cannot
        test a hospital of a kind the data does not hold, nor the four classes no partner sends.
        """,
    )
    download_description = """
        The Treehouse Tumor Compendium v25.01 PolyA on NCBI GEO, series GSE294351 (public 2025-04-18): the clinical
        table (169 KB) and the expression matrix in log2(TPM + 1) over 58,581 HUGO genes (1.3 GB). The matrix of RSEM
        expected counts over 60,498 Ensembl genes in the same series is not needed.

        mkdir -p local-data-warehouse/treehouse_pediatric_tumor_type && cd local-data-warehouse/treehouse_pediatric_tumor_type
        wget https://ftp.ncbi.nlm.nih.gov/geo/series/GSE294nnn/GSE294351/suppl/GSE294351_clinical_Treehouse-Tumor-Compendium-25.01-PolyA_20250131v1.tsv.gz
        wget https://ftp.ncbi.nlm.nih.gov/geo/series/GSE294nnn/GSE294351/suppl/GSE294351_Tumor-25.01-Polya_hugo_log2tpm_58581genes_2025-02-27.tsv.gz
        # md5 8a51d75febec6ab5569bab31382428fa (clinical), 0f4adda964964f4c78e725743ce39b7d (matrix)
    """
    curation_comments = """
        We start with the Treehouse Tumor Compendium v25.01 PolyA on GEO (GSE294351): the clinical table and the matrix of log2(TPM + 1) over 58,581 HUGO genes, 13,359 datasets from 42 studies, all processed by the TOIL pipeline (STAR, RSEM 1.2.25, GRCh38, GENCODE 23).

        - Prediction point: a tumour of a child, adolescent or young adult has been sequenced (RNA-seq), and its diagnosis is to be confirmed or revised from the expression; the descriptor lists "Provide diagnostic classification for individuals" among the compendium's uses (Table 5), and its abstract says the compendia are used "to infer molecular diagnosis". The patient's age at diagnosis is known then too.
        - Rows: the datasets the source flags `pedaya` yes ("pediatric, adolescent and young adult (pedaya, age <= 30)", Fig. 1; the flagged ages run from 0 to 32), 3,477 of 13,359. One dataset is "data generated from one sample"; the source merged technical replicates or kept one of them, and kept samples of one tumour "that might have different biology". The adult datasets (9,621, most of them TCGA) are left out: a tumour-type task over them is the task of `tcga_pancancer_tumor_type` (PROV-6), and only the paediatric cut is a task of its own (PROV-7). The cut still holds 366 TCGA datasets of patients aged up to 30 (331 after the class floor and the later-sample drop) and 1,337 TARGET datasets; TARGET is also the source of `target_pediatric_relapse_transcriptome`, whose target is another one.
        - Group: the donor (patient). TARGET gives no donor id for 529 of its paediatric datasets and names one patient under each project that sequenced it (`TARGET-20-PARBTV` and `TARGET-21-PARBTV`), so the donor is built from the ids: TARGET's patient code (USI), TCGA's patient barcode, the Treehouse donor id (the dataset id without its sample suffix), the study's donor id, and St. Jude's patient id where a dataset carries one; datasets that share any of these are one donor, hashed. This joins the datasets of 15 TARGET patients without a donor id (one of them, PARBTV, sequenced by two TARGET projects) and of 2 St. Jude patients in two deposits each. Six tumours deposited twice by NCI sarcoma studies (THR49 and THR30) carry no shared id; each pair has the same sex, an age within a year and a correlation of 0.9958 to 0.9973 over the expressed genes, while no other pair of datasets of different donors in the cut passes 0.9913, so the six pairs are listed in `SAME_TUMOUR` and joined (LEAK-17; decision table). They are the same tumour by similarity, not by a shared id, so the THR49 copy of each is dropped (SPLIT-24; 5 datasets, the sixth pair's donor is dropped below for its two diagnoses), as for other copies found without an id. The 4 other pairs of datasets of different donors above 0.99 (the highest 0.9914, two TCGA cervical carcinomas of women aged 24) were checked by their ids only: their TCGA patient barcodes differ, so they stay two donors (LEAK-19). After the drops below, 2,935 donors remain; 65 have 2 to 8 datasets.
        - Two donors the source gives two diagnoses are dropped (5 datasets): St. Jude's SJLGG065, a dysembryoplastic neuroepithelial tumour in THR11 and a glioma in THR24, and one NCI tumour, Ewing sarcoma in THR30 and CIC-rearranged sarcoma in THR49 (the class of the later study, below the floor).
        - Later samples dropped (SEL-7; review issue 9, d): 228 datasets the source names as taken after the diagnosis the row is labelled with, whose label was known before the expression was recorded: TARGET's recurrent and post-treatment samples (sample types 02, 04, 40, 41, 42; 150), TCGA's recurrent tumours (02; 5) and St. Jude's relapse (`_R`, 45 flagged, 43 of them in kept classes) and autopsy (`_A`, 30) samples by the suffix of `study_dataset_id` (THR24, THR08); one more falls in a class below the floor. TCGA's metastatic (06) and new-primary (05) samples and St. Jude's `_S` and `_F`, whose timing is unstated, stay, as do the partner hospitals' datasets, which carry no sample type. A model trained on diagnosis samples reads TARGET's later leukaemia marrows with a log loss of 0.118 against 0.036 for matched diagnosis samples, so these rows follow a shifted relation; none of them was scored under the hospital split, and keeping them in training changed the partner hospitals' log loss by -0.004 (SE 0.006). 3,028 datasets of 2,935 patients remain; no class falls below the floor.
        - Target: the source's harmonised diagnosis (`disease`). The descriptor says only that "the diseases are harmonized" by Treehouse researchers, who set the harmonised value where a source gives none; it does not say where each sample's diagnosis comes from, and describes no diagnosis set or changed from the expression. The work-up that usually sets these diagnoses reads many of the same genes on the same tumour (surface markers by flow cytometry for the leukaemias, lineage markers by staining, fusions often by RNA-seq), so the task scores agreement with that work-up, as a classifier in clinical use does. The label is kept for the 27 diagnoses held by 10 or more donors (3,028 datasets). The 84 others (210 datasets; 72 have fewer than 5 datasets) are dropped, 116 of them from the partner hospitals (28% of their 416) and 94 from the research studies (3% of theirs), a selection marked `Selection Bias` in the record. The floor keeps the diagnoses held by 10 or more donors because, on the hospital split, the rarer diagnoses would carry 22% to 62% of a linear model's log loss on 4% to 19% of the tested rows and raise the common classes' log loss (TP-8, TP-7; review issue 10, A); Treehouse publishes no floor of its own. Merging them into an "other" class has no convention behind it (TP-7). The smallest classes kept are breast invasive carcinoma (10 donors), synovial sarcoma (11), dysembryoplastic neuroepithelial tumour (12) and hepatoblastoma (12).
        - Note: the source's labels are kept as written, also where one is a subtype of another or a catch-all: acute megakaryoblastic leukaemia (84 donors, 99% from St. Jude, THR24) is a type of acute myeloid leukaemia in the WHO classification and a class of its own here; `glioma` holds low- and high-grade gliomas; `lymphoma` and `supratentorial embryonal tumor NOS` are not specified further (decided 2026-12-12, Andrej): all 22 `lymphoma` datasets carry ICD-O 9590/3, "Malignant lymphoma, NOS", and no source column names a type, while all 19 embryonal ones carry ICD-O 9473/3, "CNS embryonal tumor, NOS", a diagnosis the WHO 2016 classification lists. They stay, unlike the "not otherwise specified" diagnoses `sarcoma_methylation_classification` drops: there "Sarcoma NOS" was the residual of that task's own classes and overlapped all of them, while here `lymphoma` is the only lymphoma class, a lineage beside the leukaemias, brain tumours and sarcomas that overlaps no other class, and the embryonal tumour is a diagnosis of its own. The task's other catch-alls (`sarcoma`, `undifferentiated sarcoma NOS`, `acute leukemia`, `leukemia`) fall below the class floor. 1 `lymphoma` and 2 embryonal datasets are scored. Under a split by patient the two myeloid classes separate (4 of 452 acute myeloid leukaemia datasets predicted as the megakaryoblastic type, 7 of 93 the other way; logistic regression on 100 principal components), but holding out TARGET, which has no megakaryoblastic leukaemia, leaves 35% of its AML recognised.
        - Dropped: `icd_disease`, the ICD-O code of the diagnosis (an encoding of the target); the ids (`th_dataset_id`, `study_accession`, `study_dataset_id`, `study_donor_id`); the study (`study_id`, `source_name`), which is no property of the tumour and would let a model name the batch; `organism` and `pedaya`, constant on these rows; the patient's sex (below).
        - Features: the genes as published, log2(TPM + 1) computed per dataset (each dataset's TPM sums to 1e6 within 0.002% before the copied genes are dropped, so no scaling over datasets: LEAK-30 holds), minus the 3,664 genes with no expression in any kept dataset and the 353 whose values copy an earlier gene's: 54,564 genes. Beside them the age (below). Width is no reason to drop genes (CLEAN-22).
        - Every TPM is put on RSEM's grid of two decimals (`on_tpm_grid`, LEAK-13): the datasets of every study are on it except TCGA's and TARGET's, where about 40% of the positive values are (TPM 0.0101, 0.0201, 0.0301 where the rest have 0.01, 0.02, 0.03), so an exact low value names the source, and the source the diagnosis for several classes. Rounding moves a value by at most 0.0071 in log2 units and leaves the other studies' values as published. Every value is recomputed this way, also those already on the grid (they move by less than 1e-9): recomputing only the off-grid values had left TCGA's and TARGET's values with about 16 written decimals against 12 for the other studies, a new mark of the source (it lowered a linear model's log loss by 0.002 on top of the expression); now 98% of the positive values of both groups are written with 15 or more. The leak probe's number-format check, which counts at most 8 decimals, still scores macro ROC AUC 0.975 (0.978 before): it reads which genes are zero, which is expression, not the mark. It removes the mark, not the study's trace in the expression: on 1,500 low-expressed genes, LightGBM separates TARGET from the other studies within acute lymphoblastic leukaemia at ROC AUC 0.997 before and 0.998 after, within neuroblastoma 0.96 and 0.94.
        - Age at diagnosis (`age_at_diagnosis`, restored by the curator's decision of 2026-12-12 after the drop of 2026-12-03): `unknown` (394 datasets) is missing, and every age is rounded down to whole years. TARGET writes the age with two decimals from the days at diagnosis, TCGA as whole years with `.00`, most Treehouse sites as whole years and St. Jude both ways, so a fractional age would point at the study and through it at the diagnosis (LEAK-13: one precision for every row). A tumour board knows the age. On the hospital split it lowers a linear model's log loss of the 292 scored datasets that have an age by 0.0072 (SE 0.0041; logistic regression, C = 0.05, on the 500 most variable genes of the training side, SE clustered by patient); with the age and its blanks the 300 scored datasets score 0.446 against 0.455 for the genes alone.
        - Dropped: the sex. The expression carries it for every dataset (XIST, RPS4Y1), and the recorded sex disagrees with the expressed one on 109 datasets; its `unknown` follows the study (THR24 gives no sex for 181 of its 626 datasets, THR08 and THR37 none at all).
        - Potential leak, kept on purpose: the blank age follows the study, and through it two classes. The age is missing by study, not by patient: St. Jude's THR24 gives no age for 269 of its 626 datasets, THR15, THR31 and THR37 never give it (394 datasets in all). 88% of the acute megakaryoblastic leukaemia and 96% of the choroid plexus carcinoma datasets, two classes St. Jude holds almost alone, lack the age, against 16% to 18% for the next classes, so the blank alone points at them. It was dropped on 2026-12-03 on a measurement under a split by patient, which scored St. Jude's datasets: there the missing flags of age and sex gave 3% of a linear model's log loss and 28% of the megakaryoblastic leukaemia's, and the model trained with them lost when every age and sex was given at test (0.162 against 0.152 without age and sex). On the hospital split that ships, the blanks reach the score only through the 8 of the 300 scored datasets without an age (5 acute lymphoblastic leukaemias from TH16 and TH27, 3 gliomas from TH34 and TH46): beyond the age the missing flag changes the log loss of the 292 others by +0.0012 (SE 0.0022) and moves the 8 towards their true class (0.805 to 0.661, SE 0.132), though one TH16 dataset's probability on the megakaryoblastic leukaemia rises from 0.095 to 0.156. Kept: the age is an input every board has, its blanks fall on training rows, and on the scored rows the blank route is measured neutral to helpful. Unlike `cns_tumor_methylation_classification`, which dropped age, sex and location, here the blanks barely reach the scored rows (8 of 300 there against 298 of 2,654 tested rows) and the values, not the blanks, carry the gain.
        - Potential leak, kept on purpose: the diagnosis is entangled with the study. Of the 16 diagnoses with 30 or more donors, Wilms tumour (0.91), thyroid carcinoma (0.94), rhabdoid tumour (0.96), testicular germ cell tumour (0.98) and acute megakaryoblastic leukaemia (0.99) come 90% or more from one study, and so do six of the smaller classes, four of them from one study alone (11 of the 27 classes, 537 datasets; decision table). The expression carries the study: within a diagnosis, one study against the others separates at a median ROC AUC of 0.97 (29 pairs, 0.75 to 1.00; logistic regression on 100 principal components, out of fold by donor). Whether models use it: where a held-out study leaves 30 or more training datasets of its class, accuracy falls from 0.984 under the donor split to 0.85 with the study held out (2,345 datasets), 0.945 without TARGET's acute myeloid leukaemia; the classes held by one study cannot be scored that way. Kept: the study is no feature, the split holds out the partner hospitals while the research studies that hold those 11 classes always train (splits comment), and much of the signal carries across studies: with its largest study held out, glioma keeps an accuracy of 0.91 (0.98 under the donor split), medulloblastoma 1.00 (1.00), neuroblastoma 0.99 (1.00), osteosarcoma 0.99 (0.99), embryonal rhabdomyosarcoma 1.00 (1.00) and alveolar rhabdomyosarcoma 0.81 (0.85). Whether a study's rows lean towards the classes it holds (the `Class-dependent Recording` marker, curator decision of 2026-12-03): with the expression alone (logistic regression on the 500 most variable genes, out of fold over a 10 x 3 split by patient), a study's datasets of the classes it shares with other studies put about as much probability on the classes it holds alone or at 90% or more as the other studies' datasets of the same classes do: St. Jude 0.009 against 0.004, TCGA 0.017 against 0.011 for its six 90% classes and 0.009 against 0.018 for its three single-study classes, TARGET 0.001 against 0.002. The one large lean is THR11's 12 gliomas towards the dysembryoplastic neuroepithelial tumour, the class THR11 alone holds (0.11 against 0.014), which may be biology, as that tumour is a low-grade glioneuronal one. On the 300 partner datasets a linear model scores the same with its hospital held out as under a split by patient (log loss 0.442 against 0.443), so the partners' trace in the expression gives it nothing. One pair of classes is a study pair: acute megakaryoblastic leukaemia comes 99% from St. Jude, its parent class acute myeloid leukaemia mostly from TARGET; held out, TARGET's acute myeloid leukaemia is still recognised at 0.931 with 500 genes but at 0.35 with 100 principal components, and 1 scored dataset is a megakaryoblastic leukaemia. Revisit when a cross-study variant over the classes several studies hold is wanted.
        - Potential leak, kept on purpose: a ribosomal-RNA-depletion library profile on 460 training datasets. The compendium is the poly(A) edition, and the descriptor says datasets found to come from a ribo-depletion library "are removed" (Beale et al. 2025), but 460 datasets put more than 10% of their TPM on small RNAs that carry no poly(A) tail (RN7SK, RN7SL, SNORD, RNU and the like), with histone mRNA about ten times higher; in 357 of them the mitochondrial rRNA (MT-RNR1 + MT-RNR2) is also below 0.3% of the TPM, the marks of a ribo-depletion library. They are mostly TARGET's acute lymphoblastic leukaemias (312) and the medulloblastomas of THR33 (40) and THR20 (21), with THR37's ependymomas (13) and a looser kind in St. Jude's THR24, whose histone and mitochondrial rRNA levels stay normal. Models use the profile: in a route test (logistic regression on the 500 most variable genes, out of fold over 2 x 5 folds grouped by donor), the profile's datasets of the other classes put more probability on acute lymphoblastic leukaemia and medulloblastoma than the other datasets of the same classes do, by 0.051 (the 460) and 0.155 (the 357), p < 0.0005 for both. Kept, as the shortcut cannot reach the score (the rule on routes, for a shortcut on rows the split never scores): the profile's datasets are research datasets, which always train; 1 of the 300 scored partner datasets has the looser profile (a TH40 synovial sarcoma) and none the strict one; and the score does not improve without them (log loss of the scored datasets +0.0085, SE 0.0059, training without the 460; +0.0016, SE 0.0025, with the small-RNA genes dropped and the TPM renormalised). Dropping them would cost 282 to 325 of the 804 acute lymphoblastic leukaemias and 62 to 66 of the 118 medulloblastomas. A model trained here learns part of those two classes from the library; a ribo-depletion sample sent for typing would be read with that lean.
    """
    splits_comment = """
        Partner hospitals held out (curator decision of 2026-12-03): one repeat of five splits. The research programmes (TARGET, St. Jude, TCGA and the 24 Treehouse research studies `THR*`, 2,728 datasets) always train; the test side of each split is a set of Treehouse's clinical partner hospitals (`PARTNER_SETS`): TH40 (79 datasets), TH27 (74), TH03 (54), TH02 with TH34 (57) and TH06, TH38, TH16, TH04, TH44 and TH46 (36). Every set holds at least 33 datasets (SPLIT-14); the eight smaller hospitals hold 93, enough for two sets and not three, so five is the most. A test patient has no dataset outside its hospital, so the donor groups stay whole; the other partners train.

        Why: the use is a tumour sent by a hospital the model has not seen. The research programmes hold the classes that one study holds almost alone (11 of the 27 come 90% or more from one study), so holding out every study (a split by study) would take those classes out of training; holding out only the partners keeps every class in training in every split. A partner's tumours are harder than the research programmes' (a linear model's log loss 0.443 against 0.116 under a split by patient), so the research datasets are never tested (accepted `splits_rows_never_tested`).

        Measured (with age and sex, before they were dropped; logistic regression, C = 0.05, on the 500 most variable genes; on the same 300 partner datasets): a split by patient (10 x 3) scores log loss 0.443 and these five splits 0.442, so the linear model loses nothing by the hospital held out; a regularised LightGBM stays within 0.04 of it on the hospital split (0.08 on the split by patient). With the genes alone the linear model scores 0.454 pooled, per set 0.71, 0.33, 0.33, 0.28 and 0.61; with the age restored (whole years, blanks missing) 0.446.

        Partner repeats: the partners' tumours are largely relapsed, refractory or rare cases (Vaske et al. 2019), and 84 of the 300 scored datasets come from 34 patients with 2 to 6 of them. The partners give no sample type, so the drop of the samples taken after the diagnosis cannot reach them; they are kept and scored per dataset, as a sample is diagnosed alone (log loss 0.455 per dataset, 0.438 averaged per patient; the later samples of these patients 0.564, the first 0.642).

        Not tested: cervical and breast carcinoma, melanoma and the dysembryoplastic neuroepithelial tumour (no partner holds them; they train in every split). One repeat of five fixed splits instead of SPLIT-33's 10 x 3: the sets are fixed, so a repeat would copy them (accepted `splits_dimensions_off_protocol`).
    """

    # Task
    target = "diagnosis"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "The source is a data descriptor (Beale et al. 2025, Scientific Data) that releases the compendium and "
            "trains no classifier; its uses (Table 5) name diagnostic classification without a metric. Comitani "
            "et al. (2023, Nature Medicine), who classify childhood cancers from RNA-seq on an earlier version of "
            "this compendium (v9), with St. Jude and GTEx data, report "
            "accuracy, precision, recall, the area under the precision-recall curve and a hierarchical similarity, "
            "tune on micro-F1 and select models on macro-F1 (full text, PMC10033451): several metrics, none chosen as "
            "the one, so the multiclass fallback."
        ),
    )
    grouping = Grouping(
        on="donor",
        labels="per_group",
        prediction_unit="row",
        context="none",
        definition="""
            One group is one donor (patient): the datasets linked by any of the patient's ids (TARGET's patient code, TCGA's patient barcode, the Treehouse donor id, the study's donor id, St. Jude's patient id) or listed in `SAME_TUMOUR`. A donor's datasets are samples of one tumour (several sites), all with one diagnosis, and the descriptor keeps "samples from the same tumor that might have different biology" (Beale et al. 2025). The split holds out whole partner hospitals, and with them whole donors (no test donor has a dataset elsewhere); each dataset is scored, as a sample is diagnosed alone.
        """,
    )

    accepted_check_warnings = {
        "splits_rows_never_tested": (
            "The 2,728 datasets of the research programmes (TARGET, St. Jude, TCGA and the THR studies) train in every "
            "split on purpose: the test sides are the clinical partner hospitals, the case of a new hospital's tumour, "
            "and the research programmes hold the classes no partner sends (Andrej, 2026-12-03)."
        ),
        "splits_class_missing": (
            "Each test set is one hospital or a few, with that hospital's case mix: the five sets hold 19, 13, 15, 9 "
            "and 12 of the 27 classes, 23 in all; every class trains in every split. Log loss, the declared metric, "
            "scores every test dataset (Andrej, 2026-12-03)."
        ),
        "splits_dimensions_off_protocol": (
            "One repeat of five fixed hospital sets instead of 10 x 3: the sets are fixed, so a repeat would copy "
            "them, and five is the most sets of 33 datasets the partner hospitals fill (Andrej, 2026-12-03)."
        ),
    }

    prepared_raw_files = (PEDAYA_FILE,)

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        import pyarrow as pa
        import pyarrow.csv as pacsv

        clinical = read_clinical(raw_dir)
        datasets = clinical.loc[clinical["pedaya"] == "yes", "th_dataset_id"].tolist()
        matrix = pacsv.read_csv(
            raw_dir / EXPRESSION_FILE,
            read_options=pacsv.ReadOptions(block_size=1 << 26),
            parse_options=pacsv.ParseOptions(delimiter="\t"),
            convert_options=pacsv.ConvertOptions(
                include_columns=["Gene", *datasets], column_types={d: pa.float64() for d in datasets}
            ),
        )
        genes = matrix.column("Gene").to_pylist()
        assert len(set(genes)) == len(genes), "gene names repeat"
        values = np.column_stack([matrix.column(d).to_numpy() for d in datasets]).T  # datasets x genes
        del matrix
        frame = pd.DataFrame(values, index=pd.Index(datasets, name="th_dataset_id"), columns=genes)
        frame.to_parquet(raw_dir / PEDAYA_FILE)

    def _load_raw(self, raw_dir: Path) -> dict[str, pd.DataFrame]:
        return {"clinical": read_clinical(raw_dir), "expression": pd.read_parquet(raw_dir / PEDAYA_FILE)}

    def _clean(self, raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
        # 1. The paediatric, adolescent and young-adult datasets and their donor (patient ids linked across studies).
        cut = paediatric_cut(raw["clinical"])
        # 2. Drop the donors the source gives two diagnoses (one tumour labelled differently by two studies), the
        #    THR49 copies of the tumours deposited twice and the samples taken after the diagnosis.
        cut = shipped_cut(cut)
        # 3. The diagnoses held by MIN_DONORS donors or more; the rarer ones are dropped.
        donors = cut.groupby("disease")["donor"].nunique()
        cut = cut[cut["disease"].isin(donors.index[donors >= MIN_DONORS])]
        # 4. Age at diagnosis in completed years (one precision for every study; `unknown` is missing), the donor and
        #    the target. Sex is dropped: the expression carries it, and the recorded sex disagrees with it on 109 rows.
        age = pd.to_numeric(cut["age_at_dx"].replace("unknown", np.nan))
        meta = pd.DataFrame(
            {
                "age_at_diagnosis": np.floor(age).to_numpy(),
                "donor": anonymize_ids(cut["donor"]).to_numpy(),
                self.target: cut["disease"].to_numpy(),
            },
            index=cut["th_dataset_id"].to_numpy(),
        )
        # 5. The genes as published (log2(TPM + 1) per dataset), every TPM on RSEM's grid of 0.01 (TCGA and TARGET
        #    datasets are off it, a mark of their source), without the genes all zero on these rows or that copy an
        #    earlier gene.
        expression = raw["expression"].loc[meta.index]
        assert not set(expression.columns) & set(NOT_GENES), "a gene name clashes with a column of ours"
        expression = pd.DataFrame(
            on_tpm_grid(expression.to_numpy()), index=expression.index, columns=expression.columns
        )
        expression = expression.loc[:, expression.to_numpy().max(axis=0) > 0]
        expression = expression.loc[:, ~expression.T.duplicated(keep="first").to_numpy()]
        return pd.concat([expression, meta], axis=1).reset_index(drop=True)

    def _make_splits(self, df: pd.DataFrame) -> SplitPlan:
        # The studies of each donor, from the clinical table (the frame carries only the hashed donor).
        studies = df["donor"].astype(str).map(donor_studies(self.raw_dir))
        assert studies.notna().all(), "a donor of the frame is missing from the clinical table"
        partners = {s for hospitals in PARTNER_SETS for s in hospitals}
        assert {s for ss in studies for s in ss if s.startswith("TH") and not s.startswith("THR")} == partners
        folds = {}
        for k, hospitals in enumerate(PARTNER_SETS):
            touches = studies.map(lambda ss, h=frozenset(hospitals): bool(ss & h)).to_numpy()
            inside = studies.map(lambda ss, h=frozenset(hospitals): ss <= h).to_numpy()
            # A test patient's datasets all come from the held-out hospitals, so the donor groups stay whole.
            assert (touches == inside).all(), f"a patient of {hospitals} has datasets elsewhere"
            test = np.flatnonzero(inside)
            assert len(test) >= MIN_TEST_DATASETS, f"{hospitals}: {len(test)} datasets"
            folds[k] = (np.flatnonzero(~inside).tolist(), test.tolist())
        return SplitPlan(splits={0: folds})

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["donor"])

    def _decisions(self, raw: dict[str, pd.DataFrame], df: pd.DataFrame) -> list[Decision]:
        cut = paediatric_cut(raw["clinical"])
        table = diagnosis_counts(shipped_cut(cut))
        kept = table[table["donors"] >= MIN_DONORS]
        dropped = table[table["donors"] < MIN_DONORS]
        rest = pd.DataFrame(
            {"datasets": [dropped["datasets"].sum()], "donors": [dropped["donors"].sum()]},
            index=[f"{len(dropped)} diagnoses with fewer than {MIN_DONORS} donors (dropped)"],
        )
        # Donors of several datasets that a single id of the source would have split: by the way they were joined.
        is_target = cut["th_dataset_id"].str.startswith("TARGET-")
        by_donor = cut.groupby("donor").agg(
            datasets=("th_dataset_id", "size"),
            studies=("study_id", "nunique"),
            target_without_id=("study_donor_id", lambda s: int((is_target[s.index] & (s == "unavailable")).sum())),
            twice_deposited=("th_dataset_id", lambda s: int(s.isin(SAME_TUMOUR).any())),
            diagnoses=("disease", "nunique"),
        )
        joined = by_donor[by_donor["datasets"] > 1]
        how = np.select(
            [joined["twice_deposited"] == 1, joined["studies"] > 1, joined["target_without_id"] > 0],
            [
                "one NCI tumour deposited twice (SAME_TUMOUR)",
                "one St. Jude patient in two deposits (St. Jude patient id)",
                "one TARGET patient's datasets without a donor id (TARGET patient code)",
            ],
            default="",
        )
        joined = joined.assign(how=how)[how != ""]
        link_table = (
            joined.assign(shipped=np.where(joined["diagnoses"] > 1, "dropped: two diagnoses", "kept as one donor"))
            .groupby(["how", "shipped"])
            .agg(donors=("datasets", "size"), datasets=("datasets", "sum"))
            .reset_index()
        )
        expression = raw["expression"]
        expressed = expression.to_numpy().max(axis=0) > 0  # the genes expressed in any dataset of the cut
        pairs = []
        for copy, original in SAME_TUMOUR.items():
            a, b = expression.loc[copy].to_numpy()[expressed], expression.loc[original].to_numpy()[expressed]
            info = cut.set_index("th_dataset_id").loc[[copy, original]]
            pairs.append(
                {
                    "THR49 dataset": copy,
                    "THR30 dataset": original,
                    "correlation": round(float(np.corrcoef(a, b)[0, 1]), 4),
                    "age": " / ".join(info["age_at_dx"]),
                    "sex": " / ".join(info["sex"]),
                    "diagnoses": " / ".join(info["disease"]),
                }
            )
        return [
            Decision(
                title=f"Diagnoses held by {MIN_DONORS} or more donors ship as classes",
                why=(
                    f"The floor keeps the diagnoses held by {MIN_DONORS} or more donors because, on the hospital "
                    "split, the rarer diagnoses would carry 22% to 62% of a linear model's log loss on 4% to 19% of "
                    "the tested rows and raise the common classes' log loss (TP-8, TP-7); Treehouse publishes no "
                    "floor of its own. The table gives each diagnosis's datasets, donors and studies in the "
                    "paediatric cut, and how much of it the largest study holds: the study a model could recognise."
                ),
                evidence=pd.concat([kept, rest]),
            ),
            Decision(
                title="The donor joins a patient's datasets across studies and TARGET projects",
                why=(
                    "TARGET gives no donor id for 529 of its paediatric datasets, and its barcode names one patient "
                    "(the USI) under the code of each project that sequenced it; St. Jude's patient ids recur in "
                    "other deposits. The donor is every dataset linked by such an id. The table counts the donors "
                    "the source's donor id alone would have split; the two the source gives two diagnoses are "
                    "dropped."
                ),
                evidence=link_table,
            ),
            Decision(
                title="Six tumours deposited twice by NCI sarcoma studies: one donor each, the THR49 copy dropped",
                why=(
                    "No id links the two deposits. Each pair has the same sex and an age within a year, and "
                    "correlates over the genes expressed in the cut far above any other pair of datasets of different "
                    "donors (at most 0.9913). One pair is Ewing sarcoma in THR30 and CIC-rearranged sarcoma in "
                    "THR49, so that donor has two diagnoses and is dropped; of the other five pairs the THR49 copy is dropped (SPLIT-24), "
                    "the THR30 dataset ships."
                ),
                evidence=pd.DataFrame(pairs),
            ),
        ]
