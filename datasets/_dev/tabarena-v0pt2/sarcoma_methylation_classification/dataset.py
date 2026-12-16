"""Curated dataset definition for `sarcoma_methylation_classification` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import gzip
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
)

MATRICES = {
    "450k": "GSE140686_GPL13534_matrix_processed.txt.gz",
    "EPIC": "GSE140686_GPL21145_matrix_processed.txt.gz",
}
"""GEO's processed matrices, one per array type: a probe x (beta, detection p) table per sample."""

PROBE_FILTERS = (
    "filter/xy_11551probes.vh20151030.txt",
    "filter/snp_7998probes.vh20151030.txt",
    "filter/amb_3965probes.vh20151030.txt",
    "filter/epicV1B2_32260probes.vh20160325.txt",
)
"""The probe lists of the Heidelberg classifier's training code (Capper et al. 2018, `mnp_training`), whose counts are
the paper's: probes on the X and Y chromosomes, probes with a common SNP at or near the CpG, probes that do not map
uniquely, and 450k probes missing from the EPIC array."""

CLASS_PREFIX = "methylation class "

DIAGNOSIS_SYNONYMS = {
    "Embryonal rhabdomyosarcoma": "Rhabdomyosarcoma (embryonal)",
    "Mesenchymal chondrosarcoma": "Chondrosarcoma (mesenchymal)",
    "Epithelioid sarcoma, classic": "Epithelioid sarcoma",
    "Atypical lipomatous tumour": "Well-differentiated liposarcoma",
    "Gastroinstestinal stromal tumour": "Gastrointestinal stromal tumour",
}
"""Supplementary Data 1's diagnoses written two ways (1, 1, 5 and 2 cases joined to the other spelling; atypical
lipomatous tumour is the WHO name of well-differentiated liposarcoma in the limbs), and one misspelling."""

DROPPED_DIAGNOSES = r"not otherwise specified|with (?:BCOR|CIC) alteration"
"""Diagnoses that are no label: "not otherwise specified" names no type (14 cases), and the 19 small blue round cell
tumours diagnosed "with BCOR alteration" or "with CIC alteration" were histologically undifferentiated round cell or
Ewing-like sarcomas (Supplementary Data 2), so their diagnosis may follow the methylation class."""

MIN_CASES = 7
"""The source's own floor for a class ("at least seven cases were required for defining a methylation class")."""

SD1_FILE = "41467_2020_20603_MOESM4_ESM.xlsx"
"""Supplementary Data 1: one row per reference case, with its diagnosis, methylation class and referring centre."""

MIN_TRAIN_PER_DX = 5
"""Training tumours a diagnosis needs in a split before its tumours are scored there (curator decision of
2026-12-13, review issue 9, following `cns_tumor_methylation_classification`): with fewer, a test tumour measures a
training side the split starved rather than a tumour from an unseen centre. The sets below were searched under it."""

CENTRE_SETS = (
    ("Jena Pathology", "PTT2.0", "Tübingen Neuropathology"),
    (
        "Barcelona IDIBELL",
        "Cologne Pathology",
        "Gera Pathology",
        "Göttingen Neuropathology",
        "Kiel Pathology",
        "Luxembourg National Center of Pathology",
    ),
    (
        "Bamberg Pathology",
        "Essen Dermatology",
        "Freiburg Neuropathology",
        "Heidelberg Neuropathology",
        "Heidelberg Radiation Oncology",
        "Würzburg Department of Developmental Biochemistry",
    ),
    (
        "Basel Pathology",
        "MNP2.0",
        "München LMU Pathology",
        "Münster Neuropathology",
        "Münster Pathology",
        "New York NYU Langone Pathology",
        "Nijmegen Pathology",
        "Rotterdam Pathology",
        "Singapore Pathology",
    ),
    (
        "Friedrichshafen Dermatopathology",
        "Hamburg Neurology",
        "Hannover Neuropathology",
        "Heidelberg Pathology",
        "INFORM",
    ),
)
"""The test sides of the split: the 29 referring centres and studies (`Supplier`) of the kept cases in five sets.

Searched (400,000 random assignments, the best 30 improved by moving one centre at a time) first for the tumours a
split can score under `MIN_TRAIN_PER_DX`, then for sets of the same size, with no set scoring fewer than 33 tumours:
711 tumours of 42 diagnoses are scored, 141 to 145 per set. The other 308 train in the four splits that do not hold
out their centre and are never tested: 156 of the 17 diagnoses one centre sent alone, and 152 whose diagnosis keeps
fewer than five training tumours while their centre is held out.
"""

SITE_TYPOS = {
    "Soft tisse": "Soft tissue",
    "abomen": "abdomen",
    "thracic wall": "thoracic wall",
    "pevic girdle": "pelvic girdle",
}
"""Misspelt parts of Supplementary Data 1's `Site` (2, 3, 2 and 1 cases), each the same place as its spelt form."""

SITE_SYNONYMS = {
    "Soft tissue, trunk, back, subcutaneous": "Soft tissue, trunk, back, subcutis",
    "Soft tissue, trunk, pelvis, genital site": "Soft tissue, trunk, pelvis, genital",
}
"""Two places written twice (6 and 1 cases), each joined to the spelling the other centres use (CLEAN-14)."""

IMPOSSIBLE_SITES = ("Bone, limbs, upper limbs, femur", "Soft tissue, limbs, upper limbs, thigh")
"""Places that cannot be: 4 femurs and 1 thigh listed under the upper limbs. The site is set to missing, not read as
a lower limb (CLEAN-11; curator decision of 2026-12-13, review issue 12): the sender's slip is not resolved for them,
and the level, which each comes from one centre, no longer marks that centre. `site_tissue` (bone, soft tissue) is
possible and stays."""

BLOOD_CONTROL = "Control (blood)"
"""The blood controls' diagnosis. `site` and `site_tissue` read `Blood` for those 10 cases and for no other, so the
columns name the class; both are set to missing for them, the reason the definition gives for dropping `DNA`
(LEAK-13; curator decision of 2026-12-13, review issue 11)."""


def clean_site(site: pd.Series) -> pd.Series:
    """`Site` with its parts stripped and joined by ", ", the typos fixed, "lower, limbs" read as "lower limbs" and
    the two places written twice joined (`SITE_SYNONYMS`).

    Trailing spaces and missing separators split one place into two levels; no two distinct places merge.
    """

    def one(value: str) -> str:
        parts = [part.strip() for part in value.split(",")]
        parts = [SITE_TYPOS.get(part, part) for part in parts if part]
        text = ", ".join(parts).replace("lower, limbs", "lower limbs")
        return SITE_SYNONYMS.get(text, text)

    return site.map(one, na_action="ignore")


def reference_labels(sd1: pd.DataFrame) -> pd.DataFrame:
    """Supplementary Data 1 indexed by GEO's sample name (`REFERENCE_SAMPLE n`), with the methylation class without
    its prefix, the diagnosis with its synonyms joined, and whether the case is kept (`kept`).
    """
    labels = sd1.set_index("ID")
    assert labels.index.is_unique
    assert labels["Methylation Class Name"].str.startswith(CLASS_PREFIX).all()
    # The source writes "Ewing's sarcoma" with an acute accent (U+00B4) for the apostrophe.
    labels["class"] = labels["Methylation Class Name"].str.removeprefix(CLASS_PREFIX).str.replace("\u00b4", "'")
    labels["diagnosis"] = labels["Diagnosis"].str.strip().str.replace("\u00b4", "'").replace(DIAGNOSIS_SYNONYMS)
    named = ~labels["diagnosis"].str.contains(DROPPED_DIAGNOSES)
    counts = labels.loc[named, "diagnosis"].value_counts()
    labels["kept"] = named & labels["diagnosis"].isin(counts[counts >= MIN_CASES].index)
    return labels


def sample_names(path: Path) -> list[str]:
    """The reference cases' names in the header of a processed matrix."""
    with gzip.open(path, "rt") as handle:
        header = [name.strip('"') for name in handle.readline().rstrip("\n").split("\t")]
    return [name for name in header if name.startswith("REFERENCE_SAMPLE ")]


class SarcomaMethylationClassification(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Which tumour type, as pathology and molecular tests diagnosed it, is a tumour sent for sarcoma typing "
            "— of bone or soft tissue, and also of skin, viscera, an intracranial site or a lymph node — judged "
            "from its DNA methylation profile and where it grew?"
        ),
        use_case=(
            "A pathologist at a centre the classifier was not built from uploads a sarcoma's methylation array "
            "at diagnosis, to confirm, refine or revise the histological diagnosis; the source runs it as a free "
            "upload service. In its validation 29 of the 59 cases where the two disagreed were revised in favour "
            "of the classifier, while 26 kept the histological diagnosis and 4 of the classifier's calls were "
            "judged misleading."
        ),
        row=(
            "One tumour of the source's reference set: 1,019 of its 1,077 cases, one per patient, the dated ones "
            "profiled from 2013 to 2019 on two array types and sent by 29 centres and studies; 28 rows are non-tumour "
            "controls (blood, muscle, reactive tissue)."
        ),
        predicted=(
            "Its diagnosis, one of 59: 56 tumour types (conventional chondrosarcoma the largest with 60 cases, nine "
            "of 7) and 3 kinds of control tissue."
        ),
        known=(
            "The methylation levels of 405,842 CpG sites in the tumour's DNA and the tumour's site (and its tissue: "
            "soft tissue, bone, viscera, skin, intracranial or lymph node)."
        ),
        split=(
            "Whole referring centres are held out, in five fixed sets, so the test data stands for an unseen centre; "
            "a tumour is scored only where its diagnosis keeps at least five training tumours once its centre is "
            "held out, which leaves 711 scored tumours of 42 diagnoses, while the other 308 only train."
        ),
        changes=(
            "The target is the source's diagnosis instead of its methylation class, which is a cluster of these same "
            "profiles; 58 cases whose diagnosis names no type, may follow the class, or has fewer than seven cases "
            "are dropped; the methylation class, the referring centre, the DNA material and the manifestation (blank for "
            "every control) are not inputs."
        ),
        fit="approximate",
        fit_reason=(
            "The inputs are what the classifier sees at diagnosis, but the reference cases are resolved, prototypical "
            "diagnoses chosen to define the classes, a 'no match' answer cannot be scored here, 308 of the 1,019 "
            "tumours are never tested on a new centre, and the array type follows the diagnosis (33 of 59 diagnoses "
            "on one type only)."
        ),
    )

    # Dataset
    unique_name = "sarcoma_methylation_classification"
    domain = "medical & healthcare"
    sources = (
        # GEO series GSE140686 (public 2020-03-01) and the paper's supplementary tables (Nature Communications, 2021)
        Source(
            role="publication",
            platform="Other",
            url="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE140686",
            license=(
                "No licence stated on GEO for GSE140686; the paper and its supplementary data are CC BY 4.0; the probe "
                "lists of mnp_training are MIT"
            ),
            year="2020",
            bibtex="""
                @article{koelsche2021sarcoma,
                  title={Sarcoma classification by {DNA} methylation profiling},
                  author={Koelsche, Christian and Schrimpf, Daniel and Stichel, Damian and Sill, Martin and Sahm, Felix and
                          Reuss, David E. and Blattner, Mirjam and Worst, Barbara and Heilig, Christoph E. and Beck, Katja
                          and others},
                  journal={Nature Communications},
                  volume={12},
                  number={1},
                  pages={498},
                  year={2021},
                  doi={10.1038/s41467-020-20603-4}
                }
            """,
        ),
    )
    split_leaf = "L-PLACE.sets"
    time_basis = TimeBasis(
        "UnseenGroup",
        """
        the use case is a tumour sent by a centre the classifier was not built from, as the source's upload service
        receives them, so the split holds out whole referring centres in five fixed sets and trains on the others; the
        diagnosis of a profiled tumour does not change once it is made, so when it was profiled (2013 to 2019, an
        array date the definition drops) plays no role. It cannot test the 17 diagnoses that one centre sent alone,
        nor the tumours whose diagnosis keeps fewer than five training tumours once their centre is held out, nor a
        tumour profiled on a later array.
        """,
    )
    download_description = """
        We download GEO's processed matrices of GSE140686 (minfi `preprocessIllumina` per sample, 2019-11-19; the
        450k matrix 1.6 GB, the EPIC matrix 3.3 GB), the paper's Supplementary Data 1 (the class of each reference
        case) and 2 (the class table), and the four probe lists the paper's filter counts come from (the training
        code of the Heidelberg brain tumour classifier, github.com/mwsill/mnp_training, pinned to commit ece7262).
        We also take GEO's two series matrices (65 KB together), which carry the per-sample material the clinical
        note compares with Supplementary Data 1's; the definition does not read them. We leave out the IDATs
        (`GSE140686_RAW.tar`, 18 GB) and the signal-intensity matrices (10 GB).

        mkdir -p local-data-warehouse/sarcoma_methylation_classification/filter
        cd local-data-warehouse/sarcoma_methylation_classification
        GEO=https://ftp.ncbi.nlm.nih.gov/geo/series/GSE140nnn/GSE140686/suppl
        wget $GEO/GSE140686_GPL13534_matrix_processed.txt.gz $GEO/GSE140686_GPL21145_matrix_processed.txt.gz
        MATRIX=https://ftp.ncbi.nlm.nih.gov/geo/series/GSE140nnn/GSE140686/matrix
        wget $MATRIX/GSE140686-GPL13534_series_matrix.txt.gz $MATRIX/GSE140686-GPL21145_series_matrix.txt.gz
        ESM=https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-20603-4/MediaObjects
        wget $ESM/41467_2020_20603_MOESM4_ESM.xlsx $ESM/41467_2020_20603_MOESM5_ESM.xlsx
        MNP=https://raw.githubusercontent.com/mwsill/mnp_training/ece7262015b896d31078d8125091c83c06158d59/filter
        for f in xy_11551probes.vh20151030.txt snp_7998probes.vh20151030.txt amb_3965probes.vh20151030.txt \\
            epicV1B2_32260probes.vh20160325.txt; do wget -P filter $MNP/$f; done
    """
    curation_comments = """
        We start with GEO's processed beta matrices of GSE140686 (450k and EPIC) and the paper's Supplementary Data 1 (Koelsche et al. 2021), which gives the diagnosis and the methylation class of each of the 1,077 reference cases.

        - Prediction point: a bone or soft-tissue tumour has been profiled on a methylation array at diagnosis, and the model assigns its diagnosis from the profile and the site. The methylation class is not an input.
        - Rows: 1,019 of the 1,077 reference cases (458 on 450k, 561 on EPIC), one per patient ("All samples of the reference and validation set are from individual/different patients", Methods); GEO's sample names are Supplementary Data 1's `ID` for all 1,077. Dropped: the 14 diagnosed "not otherwise specified", which name no type — all 14 intracranial tumours sent by neuropathology departments, 13 of them in one provisional class of the source's own, so they are also not the tumours the question describes; the 19 diagnosed with a BCOR or CIC alteration, all 19 of the two BCOR and CIC methylation classes: Supplementary Data 2 says both classes were built "based on tumours with the histological diagnosis of undifferentiated small blue round cell tumour, not otherwise specified, Ewing sarcoma and Ewing-like sarcoma" (6 of 8 and 2 of 8 for BCOR, 6 of 11 and 5 of 11 for CIC) and gives the fusion for the class rather than for the case ("most commonly", "frequently"), so for these 19 rows alone the diagnosis carries the class's wording and not the submitted diagnosis; and the 25 of the 8 diagnoses with fewer than seven cases, the source's own floor for a class. GEO's 428 validation cases are left out: their labels are institutional diagnoses and the classifier's own calls (Supplementary Data 3), on too few cases per diagnosis. Kept: the 72 tumours Supplementary Data 1 names as recurrences (66 of them scored). The specimen was taken when the disease came back, so a pathologist may have had the type on file, but no test information reaches training through them: every row is a different patient by the Methods line above, the closest pair of tumours holding a recurrence correlates 0.985 (20,000 random probes), the closest such pair across centre sets 0.978, against 0.992 to 0.996 for the control pairs, no recurrence has a partner at 0.99 or above in another centre set, and a centre is held out whole in any case; the source records no earlier diagnosis and no treatment, and the recurrences score like the primaries of their diagnosis (+0.057 log loss, SE 0.080, over the 18 diagnoses that hold both). Typing a relapse is a use the source makes of such specimens (curator's decision, 2026-12-14, with cns_tumor_methylation_classification).
        - Target: the diagnosis (Supplementary Data 1's `Diagnosis`), not the methylation class. Every methylation class is a cluster of these same profiles: "methylation data were analysed by unsupervised hierarchical clustering and t-Distributed Stochastic Neighbour Embedding (t-SNE) thereby identifying groups of tumours sharing methylation patterns (methylation classes)", on "the 20,000 most variably methylated CpG sites across the dataset", and "Unsupervised clustering, respecting the minimal number of seven cases per group, led to the designation of 62 tumour methylation classes" (Methods, Results; SEL-4). The diagnosis is that of the "comprehensively pre-characterized cases", from histology and, "whenever possible", tumour-specific molecular tests. For 62 of the 65 classes it gives the diagnosis names Supplementary Data 2 lists as the class's histology, with the counts differing by one case in three of them (malignant peripheral nerve sheath tumour, solitary fibrous tumour, mesenchymal chondrosarcoma); the 8 dedifferentiated chordomas are kept, as their diagnosis follows INI-1 loss shown for every case. The name is the source's: by a median age of 7 (range 1 to 17), a recurrent SMARCB1 deletion and INI-1 loss in every case these are the WHO poorly differentiated chordoma, a paediatric SMARCB1-deficient tumour, not the adult dedifferentiated chordoma the name suggests; 7 of the 8 were submitted with that histology. Dropping the BCOR and CIC round cell sarcomas takes Ewing sarcoma's closest mimics out of the task: the round cell differential, the commonest reason the array is ordered, is not tested here, and a model trained on these rows has no class to put a CIC- or BCOR-rearranged tumour in, so it will answer Ewing confidently — the same structural limit as the "no match" answer this task cannot score. Synonyms are joined (`Embryonal rhabdomyosarcoma` and `Rhabdomyosarcoma (embryonal)`, the two spellings of mesenchymal chondrosarcoma, `Epithelioid sarcoma, classic`, atypical lipomatous tumour into well-differentiated liposarcoma, the misspelt gastrointestinal stromal tumour) and the acute accent of Ewing's is an apostrophe. Against the methylation class, the diagnosis joins the four conventional-chondrosarcoma subgroups (60), malignant peripheral nerve sheath tumour and the MPNST-like sarcomas (33), and undifferentiated pleomorphic sarcoma from two classes (14); it splits the classes that combine entities where 7 or more remain (angioleiomyoma 9, myopericytoma 7, pleomorphic dermal sarcoma 9, myxofibrosarcoma 7). 59 diagnoses (56 tumour types, 3 controls); the nine of 7 cases are 6.2% of the rows, and the 23 of 9 cases or fewer 18%. On the centre sets the 13 such diagnoses that are scored hold 31 of the 711 scored tumours (4.4%) and carry 16.3% of the best model family's log loss, 9.2% of a linear model's and 6.5% of a random forest's; the minimum of five training tumours leaves only 31 of the 183 tumours of those 23 diagnoses scored anywhere. Training without them lowers the other diagnoses' log loss (best family 0.1109 to 0.0755 over the 680 scored tumours of the larger diagnoses). They stay all the same, with the floor the source sets for a class: a rare entity is what the use case sends to such a classifier, and getting it right is part of the task (curator decision of 2026-12-13, review issue 9). The keep is a recorded exception to TP-8, and the fact it rests on is not the share, which is inside the rule's kept band, but the use case it serves: the entities that reach such a classifier are rare ones, and a benchmark that dropped them would not ask the question the clinic asks. The shares above are the shipped ones; the figures of 2026-12-13 (40.4% on 11.9%) were measured on the 863-tumour sets retired in the same decision (Andrej, 2026-12-16, review issue 13).
        - Controls: the three classes of non-tumour tissue (blood 10, skeletal muscle 8, reactive tissue 10) stay, as the classifier has them for samples with too little tumour; the blood controls are EDTA blood, not tissue. The source leaves `manifestation` blank for all 28 controls, as a control is no tumour, while a sample sent for typing arrives with it entered; with the controls' six sites the blank flagged the 28 and 1 tumour, and every reactive-tissue control was a blank with site `Soft tissue, trunk, paraspinal` (10 of 10). The column is dropped (curator decision of 2026-12-07; LEAK-13): it is filled in for the tumour classes only. Dropping it alone moved a logistic regression's log loss by +0.0002 (SE 0.0001) on the methylation class, inside the noise, as the betas recognise the controls too. For the same reason `site` and `site_tissue` are set to missing for the 10 blood controls: their `Blood` level is the class and no other case has it, while 87 tumours are missing a site anyway, so the blank flags nothing (curator decision of 2026-12-13, review issue 11; `site_tissue` lowered a logistic regression's log loss by 0.0103 (SE 0.0019) with the level in, and its blank flag by +0.0005 (SE 0.0006)).
        - Features: GEO's beta values, processed per sample (minfi `preprocessIllumina`); the paper's later correction for array and material over all samples (limma `removeBatchEffect`) is not in them, so no value depends on another case's (LEAK-30 does not apply). GEO holds the same 408,768 CpG probes for both arrays, none on X or Y, against the paper's 428,230; we drop the 2,926 on the paper's filter lists (1,681 near a common SNP, a germline genotype; 1,283 that do not map uniquely; 38 on both), which leaves 405,842. No probe is constant or a copy of another, no two tumours are identical, and the closest pairs (Pearson 0.994 to 0.996) are blood controls. Stored as float32 (7 significant digits; the arrays measure about 3).
        - Missing and exact values (counted on the 1,077 cases): 18,544 betas in 7,255 probes are missing (at most 232 in a tumour), scattered over the probes and more numerous per tumour on EPIC, and stay missing; their pattern alone scores macro ROC AUC 0.554 on the centre sets, at the level of the array type alone (0.563), against 0.999 for 10,000 betas. Exact betas of 0 and 1 (0.47%, where background correction sets a channel to zero) are more frequent on 450k and frozen samples, and their pattern alone scores macro ROC AUC 0.718 on the centre sets (30,000 of the 130,297 probes that carry one), the stronger of the two patterns. They are GEO's own `NA`, written with the same constant detection p-value as every other value, and a probe's missing rows sit on one chip 27 times as often as chance and on one array date 14 times, against 7 for the diagnosis and 2.9 for the centre. Every case went through the same processing, so both follow the array, the material and the value, not a recording by class (LEAK-13); kept.
        - Clinical columns: `site` and `site_tissue` ship as categories, known when the tumour is sent. `site` is Supplementary Data 1's site with its parts stripped of spaces and joined by ", " and four misspellings fixed (`Soft tisse`, `abomen`, `thracic wall`, `pevic girdle`), which leaves 184 places for the 197 spellings of the 1,077 cases (173 in the kept rows), 102 of the kept tumours missing: the 87 the source leaves blank, the 10 blood controls and the 5 impossible places. Set to missing: the 4 femurs and 1 thigh listed under the upper limbs (`Bone, limbs, upper limbs, femur`, `Soft tissue, limbs, upper limbs, thigh`), places that cannot be, which are not read as lower limbs either, as the sender's slip is not resolved (CLEAN-11, curator decision of 2026-12-13); and the site of the 10 blood controls, whose `Blood` is their class (see Controls). `site_tissue` is the site's first part (soft tissue 479, bone 216, visceral 131, skin 49, intracranial 45, lymph node 2), missing for 97 rows — where the source leaves the site blank and for the blood controls, while the five impossible places keep the tissue they name, which is possible. Dropped: `Manifestation` (primary, recurrence or metastasis; missing for the 28 controls and 23 tumours, see Controls), `Methylation Class Name` (the source's clusters of these profiles; the target is the diagnosis), `Batch` (the array date), `DNA` (the material is the sending cohort here: 70 of the 84 frozen cases come from one trial cohort and 12 more from a single centre, and 44 of the 84 are rhabdomyosarcomas against 6.6% of all rows, so the column would carry who sent the sample, which the split holds out; that its `EDTA blood` level is the blood control class and that it disagrees with GEO's material for 51 cases are secondary reasons; LEAK-13, Andrej, 2026-12-16, review issue 14), the tumour cell content (estimated from the profile by a model), `IDAT` and `Colour`. `Supplier` (29 centres and studies in the kept rows; 20 diagnoses take 90% or more from one) ships as `centre`, the group column of the split, never a feature.
        - Potential leak, kept on purpose: the betas give the array type away (ROC AUC 1.00), and 33 of the 59 diagnoses are on one array type only (320 cases). On the five centre sets (logistic regression, 10,000 random probes, the scored tumours of the 26 two-array diagnoses), EPIC tumours put 0.121 of their probability on EPIC-only diagnoses and 450k tumours 0.069; on 450k-only diagnoses 450k tumours put 0.045 and EPIC tumours 0.048, so only the EPIC-only direction shows a gap. The within-diagnosis gap is 0.09 to 0.15 by probe draw (SE 0.03 to 0.05; 0.094, SE 0.028, on the sets of 2026-12-13). The held-out centre sets differ from their training sides in array mix (EPIC share of the held-out rows 0.33, 0.75, 0.38, 0.87 and 0.42 against 0.61, 0.51, 0.60, 0.46 and 0.58 in training), so a model leaning on the array pays for it in the score. No harmonisation within a tumour removes the route: dropping the probes with a missing value (log loss 0.475 to 0.480), ranking each tumour's betas (0.475 to 0.651, a loss rather than a gain) or taking the array as a feature (0.478) leave it as it is; the source's correction over all samples (limma `removeBatchEffect`) would make each value depend on other cases, test cases included. Both arrays ship with no extra preprocessing. The record carries `Class-dependent Recording` for it.
        - Anomaly: Supplementary Data 2's group sizes differ by one case from Supplementary Data 1's counts for three classes (malignant peripheral nerve sheath tumour 27 against 26, solitary fibrous tumour 27 against 26, mesenchymal chondrosarcoma 9 against 8); the counts here are Supplementary Data 1's.
        - Note: 40 arrays (35 + 5) are also in the Heidelberg CNS tumour series (cns_tumor_methylation_classification), with the same Sentrix IDs: 35 in GSE90496 (`REFERENCE_SAMPLE` 717, 721, 722, 725, 727, 729, 730, 731, 741, 744, 748, 755, 756, 759, 788, 798, 800 to 807, 811, 814, 820, 971, 973, 976, 977, 979 to 982) and 5 in GSE109379 (580, 600, 750, 939, 972): 10 schwannomas, 9 solitary fibrous tumours, 8 chordomas, 9 melanomas and 4 Ewing sarcomas, all from Heidelberg and Tübingen neuropathology. The tasks differ (PROV-7); dropping them here would cut melanoma from 12 cases to 3.
    """

    splits_comment = """
        Referring centres held out (curator decisions of 2026-12-04 and 2026-12-13): one repeat of five splits. The test side of each split is a set of referring centres and studies (`Supplier`, 29 in the kept rows, `CENTRE_SETS`; INFORM, PTT2.0 and MNP2.0 are multi-hospital trial cohorts, the others single institutes), and every other centre trains. A tumour is scored only where its diagnosis keeps at least five training tumours in that split (`MIN_TRAIN_PER_DX`), and the sets were searched for the tumours a split can score under that minimum: 711 of the 1,019 are scored, 141 to 145 per set, 24, 21, 23, 19 and 24 of the 59 diagnoses; no assignment of the centres can score more under that minimum, with five sets or any other number, as only 711 tumours have five tumours of their diagnosis from centres other than their own. The other 308 train in the four splits that do not hold out their centre and are never tested: the 156 of the 17 diagnoses one centre sent alone, and 152 whose diagnosis keeps fewer than five training tumours while their centre is out (accepted `splits_rows_never_tested`). The sets shipped until 2026-12-13 asked for one training tumour per tested diagnosis and scored 863 tumours, 163 of them (79 on a single training tumour) below five; a logistic regression scored 0.649 log loss on those 863, against 0.317 on the 711 that stay. The five splits are five populations rather than five draws of one: the same model scores 0.183, 0.137, 0.074, 0.174 and 0.064 on them, the largest sender among a set's scored tumours carries 57% to 83% of that set's loss, three senders carry 58% of the whole score, three diagnoses 51%, and a single scored tumour 5.1%, so the spread between the splits is case mix and not an estimate of the error. The ranking of the model families is the same in all five, which is what a benchmark needs. The scoring rule is public, so a participant can move the probability mass off the diagnoses a split cannot score and renormalise: worth 0.006 log loss of the best family's 0.127 (SE 0.0015), about 5% of the score, and the same for every participant. Closing it would mean not publishing the rule, which is worse.

        Why: the centre goes with the diagnosis (Cramér's V 0.63; the centre alone predicts the diagnosis at 31% accuracy against 6% from the shares) and shows in the profile: within one diagnosis, a multinomial logistic regression on 10,000 random probes (C=0.05, missing values filled with the training mean, no scaling) tells one centre's tumours from the others' at a median ROC AUC of 0.78 (46 diagnosis-centre pairs, 21 diagnoses) against 0.46 with the centres permuted, and 0.68 within one diagnosis and array type (31 pairs) against 0.45. Models use it: on the 711 scored tumours the logistic regression scores log loss 0.307 and 94.7% accuracy with the centre held out, against 0.094 and 98.5% under random folds (10,000 random probes, C=0.05, three seeds for the random folds); the sets of 2026-12-04 gave 0.317 on the same rows, so the minimum of five costs the design none of the shift it measures. A plain grouped split by centre (`StratifiedGroupKFold`) would leave about 43 test tumours per fold whose diagnosis has no training tumour, or about 12 with the single-centre diagnoses kept in training, and folds of 29 to 481 tumours over three seeds, as Heidelberg Neuropathology (174) and Jena Pathology (161) are single groups. Every model figure in these notes is a fit on 10,000 random probes with the missing values filled from the training side and no scaling — a multinomial logistic regression at C=0.05 where the text says logistic regression, and the named family where it names one; that sample draws no clinical column, so `site` and `site_tissue` are in none of them.

        Not tested: the 17 diagnoses one centre sent alone, on a new centre, and the tumours of 19 more whose diagnosis keeps fewer than five training tumours while their centre is out; Essen Dermatology, Friedrichshafen Dermatopathology and Würzburg Department of Developmental Biochemistry score no tumour in any split. The control tissues are effectively untested: 4 of the 28 control samples are ever scored, all of them blood, as skeletal muscle and reactive tissue are two of the 17 diagnoses one centre sent alone. The never-tested tumours are the harder ones: under stratified random folds the 308 score 0.153 log loss against 0.074 for the 711 the sets score, and the hardness sits in the 152 whose diagnosis is thin (0.209) rather than in the 156 of the diagnoses one centre sent alone (0.099). One repeat of five fixed splits instead of SPLIT-33's 10 x 3: the sets are fixed, so a repeat would copy them (accepted `splits_dimensions_off_protocol`). Slides and array dates mostly sit inside a centre: 30 of 403 slides (131 tumours) and 56 of 166 dates cross one. The arrays were not run at the sending centre, so holding a centre out holds out neither the chip nor the processing day; removing a scored tumour's same-diagnosis training batch-mates and refitting costs 0.013 log loss by slide (SE 0.015) over the 4.1% of scored tumours that have one, and 0.009 (SE 0.009) by array date over the 8.9% that do, beyond removing as many training tumours of that diagnosis from other batches — together under 1% of the score. Neither key is shipped. For a few rare diagnoses every training tumour of the class sits on the scored tumour's own batch, so no matched control exists for them.
    """

    # Task
    target = "diagnosis"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "The paper reports for its cross-validation 'an estimated error rate of 1.95% for raw scores and 0.65% "
            "for calibrated scores and a multi-class area under receiver operating characteristic curve of 0.99 and a "
            "Brier score of 0.05' (Methods, Classifier development): three metrics side by side, none named as the "
            "criterion (MET-5). The calibrated-score cut-off of 0.9 decides whether a case gets a class at all, not "
            "which one, so it fixes no threshold metric (MET-7). GEO and the classifier's site define none."
        ),
    )

    grouping = Grouping(
        on="centre",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is one referring centre or study (Supplementary Data 1's `Supplier`, 29 in the kept rows): the
            centre that sent the tumour for profiling. The classifier is used by centres whose tumours it was not built
            from, and the centre shows in the profile within a diagnosis, so whole centres are held out (in five fixed
            sets, `CENTRE_SETS`); each tumour is scored alone, as a sample is diagnosed alone, where its diagnosis
            keeps at least five training tumours in that split (`MIN_TRAIN_PER_DX`).
        """,
    )

    accepted_check_warnings = {
        "splits_rows_never_tested": (
            "308 tumours train in the four splits that do not hold out their centre and are never tested: the 156 of "
            "the 17 diagnoses one centre sent alone, and 152 whose diagnosis keeps fewer than five training tumours "
            "while their centre is held out, which would measure a starved training side rather than an unseen "
            "centre (Andrej, 2026-12-04 and 2026-12-13, review issue 9)."
        ),
        "splits_class_missing": (
            "Each test set is a few centres with their case mix: the five sets score 24, 21, 23, 19 and 24 of the 59 "
            "diagnoses, each with five or more training tumours from other centres (Andrej, 2026-12-04 and "
            "2026-12-13)."
        ),
        "splits_dimensions_off_protocol": (
            "One repeat of five fixed centre sets instead of 10 x 3: the sets are fixed, so a repeat would copy them "
            "(Andrej, 2026-12-04)."
        ),
        "groups_test_groups_few": (
            "Each test side holds 3 to 9 of the 29 referring centres, as five sets are what keeps every tested "
            "diagnosis in training; the five folds average the per-centre noise (Andrej, 2026-12-09, review issue 5)."
        ),
    }

    prepared_raw_files = ("reference_betas.parquet",)

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        # The two matrices are 4.9 GB of gzipped text; their reference cases' beta columns are joined on the probe
        # once and kept probe by sample (a parquet file of 1,077 columns; one of 400,000 columns would not be).
        import pyarrow as pa
        import pyarrow.csv as pacsv
        import pyarrow.parquet as pq

        blocks = []
        for file in MATRICES.values():
            with gzip.open(raw_dir / file, "rt") as handle:
                header = [name.strip('"') for name in handle.readline().rstrip("\n").split("\t")]
            # Each beta column is followed by its "Detection Pval" column; the names repeat, so name them apart.
            names = [
                f"{header[i - 1]} detection p" if name == "Detection Pval" else name for i, name in enumerate(header)
            ]
            betas = [name for name in names if name.startswith("REFERENCE_SAMPLE ") and not name.endswith(" p")]
            table = pacsv.read_csv(
                raw_dir / file,
                read_options=pacsv.ReadOptions(column_names=names, skip_rows=1, block_size=1 << 26),
                parse_options=pacsv.ParseOptions(delimiter="\t"),
                convert_options=pacsv.ConvertOptions(
                    include_columns=[names[0], *betas],
                    column_types={name: pa.float64() for name in betas} | {names[0]: pa.string()},
                ),
            )
            block = table.to_pandas().set_index(names[0])
            assert block.index.is_unique, file
            blocks.append(block)
        assert blocks[0].index.equals(blocks[1].index), "the two matrices hold different probes"
        betas = pd.concat(blocks, axis=1)
        betas.index.name = "probe"
        pq.write_table(pa.Table.from_pandas(betas, preserve_index=True), raw_dir / "reference_betas.parquet")

    def _load_raw(self, raw_dir: Path) -> dict[str, pd.DataFrame | pd.Series]:
        import pyarrow.parquet as pq

        return {
            "betas": pq.read_table(raw_dir / "reference_betas.parquet").to_pandas(),  # probe x sample
            "sd1": pd.read_excel(raw_dir / SD1_FILE, engine="openpyxl"),
            "sd2": pd.read_excel(raw_dir / "41467_2020_20603_MOESM5_ESM.xlsx", engine="openpyxl", header=1),
            "platform": pd.Series(
                {name: platform for platform, file in MATRICES.items() for name in sample_names(raw_dir / file)}
            ),
            "filters": pd.Series(
                {probe: file for file in PROBE_FILTERS for probe in (raw_dir / file).read_text().split()}
            ),
        }

    def _clean(self, raw: dict[str, pd.DataFrame | pd.Series]) -> pd.DataFrame:
        betas = raw["betas"]
        labels = reference_labels(raw["sd1"])
        # 1. One row per reference case: GEO's sample name is Supplementary Data 1's `ID` (all 1,077 match, and so do
        #    the IDAT names); the cases whose diagnosis is no label or has fewer than seven cases are dropped.
        assert set(betas.columns) == set(labels.index)
        betas = betas[labels.index[labels["kept"]]]
        # 2. The probes: GEO's 408,768 minus the 2,926 on the paper's filter lists (SNP and non-unique probes; GEO
        #    holds none on X or Y and none missing from EPIC).
        probes = betas.index[~betas.index.isin(raw["filters"].index)]
        # 3. The features: the betas as GEO publishes them, one row per case, stored as float32.
        features = betas.loc[probes].T.astype(np.float32)
        # 4. The clinical columns known at diagnosis; the diagnosis, the supplier, the batch, the DNA material, the
        #    purity estimate and the manifestation (blank for every control) are left out (curation notes).
        clinical = labels.loc[features.index, ["Site"]].rename(columns=str.lower)
        clinical["site"] = clean_site(clinical["site"])
        clinical.insert(1, "site_tissue", clinical["site"].str.split(", ").str[0])
        # The 5 impossible places become missing; the tissue they name is possible and stays (CLEAN-11).
        clinical.loc[clinical["site"].isin(IMPOSSIBLE_SITES), "site"] = np.nan
        # `Blood` is the blood controls' class, as the dropped `DNA` was (LEAK-13).
        blood = labels.loc[features.index, "diagnosis"].eq(BLOOD_CONTROL).to_numpy()
        clinical.loc[blood, ["site", "site_tissue"]] = np.nan
        # 5. The target: the diagnosis from pathology and molecular tests, not the methylation class, which the source
        #    drew by clustering these profiles.
        target = labels.loc[features.index, "diagnosis"].rename(self.target)
        # 6. The referring centre, the group the split holds out (no feature).
        centre = labels.loc[features.index, "Supplier"].str.strip().rename("centre")
        return pd.concat([target, centre, clinical, features], axis=1)

    def _make_splits(self, df: pd.DataFrame) -> SplitPlan:
        centre = df["centre"].astype(str).to_numpy()
        diagnosis = df[self.target].astype(str).to_numpy()
        listed = [c for centres in CENTRE_SETS for c in centres]
        assert len(listed) == len(set(listed)), "a centre is in two sets"
        assert set(listed) == set(centre), "the sets do not cover the centres"
        folds = {}
        for k, centres in enumerate(CENTRE_SETS):
            held = np.isin(centre, centres)
            train = np.flatnonzero(~held)
            trained = pd.Series(diagnosis[train]).value_counts()
            enough = trained.index[trained >= MIN_TRAIN_PER_DX]
            # A tumour whose diagnosis keeps fewer than MIN_TRAIN_PER_DX training tumours sits this split out: it
            # would measure a starved training side, not an unseen centre (the 17 single-centre diagnoses included).
            test = np.flatnonzero(held & np.isin(diagnosis, enough))
            assert (trained.reindex(sorted(set(diagnosis[test]))) >= MIN_TRAIN_PER_DX).all(), (
                f"set {k}: a tested diagnosis keeps fewer than {MIN_TRAIN_PER_DX} training tumours"
            )
            folds[k] = (train.tolist(), test.tolist())
        return SplitPlan(splits={0: folds})

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["centre", "site", "site_tissue"])

    def _decisions(self, raw: dict[str, pd.DataFrame | pd.Series], df: pd.DataFrame) -> list[Decision]:
        labels = reference_labels(raw["sd1"])
        kept = labels[labels["kept"]]
        named = ~labels["diagnosis"].str.contains(DROPPED_DIAGNOSES)
        steps = pd.DataFrame(
            {
                "cases": [
                    len(labels),
                    int((~named).sum()),
                    int((named & ~labels["kept"]).sum()),
                    len(kept),
                ],
                "diagnoses": [
                    labels["diagnosis"].nunique(),
                    labels.loc[~named, "diagnosis"].nunique(),
                    labels.loc[named & ~labels["kept"], "diagnosis"].nunique(),
                    kept["diagnosis"].nunique(),
                ],
            },
            index=pd.Index(
                [
                    "reference set (synonyms joined)",
                    "dropped: not otherwise specified, or with BCOR or CIC alteration",
                    f"dropped: fewer than {MIN_CASES} cases",
                    "kept",
                ],
                name="step",
            ),
        )
        crossing = (
            kept.groupby("diagnosis")["class"]
            .agg(lambda c: "; ".join(f"{k} ({v})" for k, v in c.value_counts().items()))
            .rename("methylation classes (cases)")
            .to_frame()
        )
        crossing = crossing[crossing.iloc[:, 0].str.contains("; ")]
        platform = raw["platform"].reindex(kept.index)
        by_array = pd.crosstab(kept["diagnosis"], platform).reindex(columns=["450k", "EPIC"], fill_value=0)
        single = by_array[(by_array == 0).any(axis=1)]
        arrays = pd.DataFrame(
            {
                "classes": [len(by_array), int((by_array["EPIC"] == 0).sum()), int((by_array["450k"] == 0).sum())],
                "cases": [int(by_array.to_numpy().sum()), int(single["450k"].sum()), int(single["EPIC"].sum())],
            },
            index=pd.Index(["all", "on the 450k array only", "on the EPIC array only"], name="shipped classes"),
        )
        n_probes = len(raw["betas"])
        dropped = raw["filters"][raw["filters"].index.isin(raw["betas"].index)].value_counts()
        probes = pd.DataFrame(
            {"probes": [n_probes, *dropped.to_numpy(), n_probes - int(dropped.sum())]},
            index=pd.Index(
                ["in GEO's matrices (both arrays)", *[f"dropped: on {f}" for f in dropped.index], "kept"],
                name="step",
            ),
        )
        return [
            Decision(
                title="Target: the diagnosis, not the methylation class",
                why=(
                    "The source's methylation classes are clusters of these same profiles ('methylation data were "
                    "analysed by unsupervised hierarchical clustering and t-SNE thereby identifying groups of tumours "
                    "sharing methylation patterns', on the 20,000 most variable CpG sites), so a model would learn the "
                    "clustering of its own inputs. Supplementary Data 1's diagnosis comes from the pathology and "
                    "tumour-specific molecular tests of the 'comprehensively pre-characterized cases'; for 62 of the 65 "
                    "classes it is the histology Supplementary Data 2 gives per class, case for case. Dropped: the "
                    "diagnoses that name no type, the BCOR and CIC round cell tumours whose diagnosis may follow the "
                    "class, and diagnoses with fewer than seven cases, the source's own floor for a class."
                ),
                evidence=steps,
            ),
            Decision(
                title="Diagnoses that span methylation classes",
                why=(
                    "The diagnosis joins tumours the clustering split (the four conventional-chondrosarcoma "
                    "subgroups, the MPNST-like sarcomas) and keeps tumours whose profile clustered with another type "
                    "under their own diagnosis."
                ),
                evidence=crossing,
            ),
            Decision(
                title="Probes: GEO's matrices minus the paper's SNP and non-unique probe lists",
                why=(
                    "GEO's two matrices hold the same 408,768 CpG probes, already without the X and Y probes and "
                    "the 450k probes missing from EPIC; the paper also removed probes near a common SNP (the "
                    "patient's genotype) and probes that do not map uniquely, with the lists of the Heidelberg "
                    "classifier's training code."
                ),
                evidence=probes,
            ),
            Decision(
                title="Array type follows the class",
                why=(
                    "The array type is not a column, but the betas give it away, and many classes were profiled "
                    "on one array type only. A model can lean on the array; the curation notes give the size of "
                    "that shortcut."
                ),
                evidence=arrays,
            ),
        ]
