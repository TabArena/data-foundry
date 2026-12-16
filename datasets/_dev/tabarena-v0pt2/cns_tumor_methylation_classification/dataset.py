"""Curated dataset definition for `cns_tumor_methylation_classification` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import csv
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

BETA_FILE = "GSE90496_beta.txt.gz"
"""GEO's processed data: one row per array probe, then per sample its beta value and its detection p-value."""

PREPARED = ("betas.float64", "betas_probes.txt", "betas_samples.txt")
"""The beta values as a raw float64 matrix (probes x samples, C order), its probe names and its sample columns."""

CASES_FILE = "41586_2018_BFnature26000_MOESM3_ESM.xlsx"
"""Supplementary Table 2 of Capper et al. (2018), the reference set's case list: per Sentrix id the tissue source, the
pathological diagnosis (WHO 2016), the mode of histological review, age, sex, location and the methylation class."""

DIAGNOSIS = "Pathological Diagnosis (WHO 2016)"
"""The case list's column the target comes from: the integrated diagnosis by the WHO classification of 2016."""

MERGED = {
    # WHO 2016 names one entity, "medulloblastoma, non-WNT/non-SHH", with the provisional variants group 3 and group 4,
    # which are defined by molecular profiling alone (no single marker): kept apart they would be classes of clustering.
    "Medulloblastoma, genetically defined, group 3": "Medulloblastoma, non-WNT/non-SHH",
    "Medulloblastoma, genetically defined, group 4": "Medulloblastoma, non-WNT/non-SHH",
    # The diagnosis is glioblastoma; the rest describes the sample (low tumour content, inflammation), a reading that
    # matches the methylation class of inflamed tissue one to one.
    "Low tumor cell content Glioblastoma, IDH wildtype with high inflammatory cell infiltration": (
        "Glioblastoma, IDH-wildtype"
    ),
    # A one-sample variant WHO 2016 lists under its entity, and a fetal sample of the same normal tissue: both would
    # fall below MIN_CASES on their own. Being a WHO variant is not itself a reason to merge, so the variants that
    # reach the floor as their own diagnosis (pilomyxoid astrocytoma 8, gliosarcoma IDH-wildtype 8, melanotic
    # schwannoma 8) stay as the case list signs them out.
    "Tanycytic ependymoma": "Ependymoma",
    "Normal pituitary anterior lobe (fetal tissue, gestation week 20)": "Normal pituitary anterior lobe",
}
"""Diagnoses written as another one: a label with no definition outside molecular profiling (the medulloblastoma
groups), a sample description that is not a diagnosis, and a one-sample variant and a fetal sample that the minimum
per class would otherwise drop."""

MIN_CASES = 8
"""Diagnoses with fewer cases are left out: the source's own minimum per class ("minimum of eight cases per group"),
which gives every stratified test fold two cases of each diagnosis."""

N_PROBES_KEPT = 428_799
"""CpG probes the paper kept: "In total, 428,799 probes targeting CpG sites were kept" (Methods). GEO's beta file
holds exactly these: none is on the authors' four exclusion lists (mnp_training, `filter/`; checked 2026-11-08)."""

CENTRE = "Tissue source"
"""The case list's column of the centre, trial or registry that sent each case (52 in the kept rows): the split's group,
never a feature."""

MIN_TRAIN_PER_DX = 5
"""Training samples a diagnosis needs in a split before its samples are tested there (curator decision of
2026-12-14, review issue 13): with fewer, a tested sample measures a training side the split starved rather than
a sample from a centre the model has not seen. The sets below were searched under it."""

CENTRE_SETS = {
    0: (
        "Beaumont Hospital, Dublin",
        "German Glioma Network",
        "Hospital for Sick Children, Toronto",
        "INFORM (INdividualized Therapy FOr Relapsed Malignancies in Childhood) Registry",
        "International Cancer Genome Consortium",
        "Istituto Giannina Gaslini, Genoa",
        "La Sapienza Hospital, Rome",
        "McGill Children's Hospital, Montreal",
        "Queen's Hospital, Romford",
        "St. Jude Childrens Research Hospital, Memphis",
        "Teleton Kids Institute, Perth",
        "The Institute of Cancer Research, London",
        "University College London Hospitals",
        "University Hospital of Basel",
        "University Hospital of Bern",
        "University Hospital of Bonn",
        "University Hospital of Duesseldorf",
        "University Hospital of Erlangen",
        "University Hospital of Frankfurt am Main",
        "University Hospital of Muenster",
    ),
    1: (
        "BioChain Institute, Inc. (commercial)",
        "Burdenko Neurosurgery Institute, Moscow",
        "Centre Hospitalier Sainte Anne, Paris",
        "Charite Universitaetsmedizin Berlin",
        "Ludwig-Maximilians University Hospital, Munich",
        "MD Anderson Cancer Center, Houston",
        "Neuroonkologische Arbeitsgemeinschaft (NOA) trial cohort",
        "New York University Langone",
        "University Hospital of Bergen",
        "University Hospital of Cambridge",
        "University Hospital of Essen",
        "University Hospital of Freiburg",
        "University Hospital of Giessen",
        "University Hospital of Goettingen",
        "University Hospital of Hannover",
        "University Hospital of Homburg/Saar",
        "University Hospital of Leipzig",
        "University Hospital of Magdeburg",
        "University Hospital of Melbourne",
        "University Hospital of Odense",
        "University Hospital of Tuebingen",
        "University Hospital of Vienna",
        "University Hospital of Wuerzburg",
        "University Hospital of Zurich",
        "University of Virginia",
    ),
    2: (
        "Amsterdam Academic Medical Center",
        "HIT2000 trial / HIT2000 registry",
        "Johns Hopkins, Baltimore",
        "University Hospital of Cork",
        "University Hospital of Heidelberg",
        "University Hospital of Lyon",
        "University of California, San Francisco",
    ),
}
"""The test sides of the split: the 52 tissue sources of the kept cases in three fixed sets (review issue 12, b),
searched again under `MIN_TRAIN_PER_DX` (review issue 13, c).

Searched over assignments of the sources to three sets (100,000 random assignments, the best 30 improved by
moving one source at a time), ranked by the samples a split can test under `MIN_TRAIN_PER_DX`, then by the spread
of the tested samples per set, with no set under 33: 2,389 samples of 64 diagnoses are tested, 796, 796 and 797
per set, the most any assignment can test under that minimum, whatever the number of sets. The other 393 samples
train in the two splits that do not hold out their source and are never tested: the 128 of the 10 diagnoses one
source sent alone, and 265 whose diagnosis keeps fewer than five training samples while their source is held out.
"""
MIN_TEST_SAMPLES = 33
"""The fewest tested samples a set may hold (SPLIT-14's 33 scored units)."""


SHARED_WITH_SARCOMA_METHYLATION = (
    "GSM2403937",
    "GSM2403951",
    "GSM2403953",
    "GSM2403955",
    "GSM2403956",
    "GSM2403957",
    "GSM2403958",
    "GSM2403960",
    "GSM2403961",
    "GSM2403962",
    "GSM2404018",
    "GSM2404240",
    "GSM2404242",
    "GSM2404250",
    "GSM2404254",
    "GSM2404430",
    "GSM2404433",
    "GSM2404434",
    "GSM2404472",
    "GSM2404538",
    "GSM2404566",
    "GSM2404610",
    "GSM2404651",
    "GSM2404732",
    "GSM2404852",
    "GSM2405070",
    "GSM2405126",
    "GSM2405127",
    "GSM2405128",
    "GSM2405183",
    "GSM2405218",
    "GSM2405304",
    "GSM2405314",
    "GSM2405370",
    "GSM2405632",
)
"""The 35 arrays of this series that GSE140686 (`sarcoma_methylation_classification`) holds too, matched by their
chip and position (Sentrix id) in the two series' file lists. Kept here; see the curation notes."""


def diagnosis(cases: pd.DataFrame, sentrix: pd.Series) -> pd.Series:
    """The WHO 2016 diagnosis of each sample (by its Sentrix id), spaces normalised and ``MERGED`` applied."""
    by_id = cases.set_index(cases["Sentrix ID (.idat)"].str.strip())[DIAGNOSIS]
    assert by_id.index.is_unique
    found = sentrix.map(by_id)
    assert found.notna().all(), "a sample without a row in the case list"
    return found.str.replace(r"\s+", " ", regex=True).str.strip().replace(MERGED)


def tissue_source(cases: pd.DataFrame, sentrix: pd.Series) -> pd.Series:
    """The centre, trial or registry that sent each sample (by its Sentrix id), spaces normalised."""
    by_id = cases.set_index(cases["Sentrix ID (.idat)"].str.strip())[CENTRE]
    found = sentrix.map(by_id)
    assert found.notna().all(), "a sample without a tissue source"
    return found.str.replace(r"\s+", " ", regex=True).str.strip()


def series_annotation(path: Path) -> pd.DataFrame:
    """One row per sample of the GEO series matrix: accession, title, methylation class, material, Sentrix id."""
    fields: dict[str, list[str]] = {}
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for line in f:
            if line.startswith("!series_matrix_table_begin"):
                break
            if not line.startswith("!Sample_"):
                continue
            key, *values = next(csv.reader([line.rstrip("\n")], delimiter="\t"))
            if key == "!Sample_characteristics_ch1":  # one line per characteristic: "methylation class: ..."
                name = values[0].split(": ", 1)[0]
                assert all(v.startswith(f"{name}: ") for v in values), name
                fields[name] = [v.split(": ", 1)[1] for v in values]
            elif key in ("!Sample_geo_accession", "!Sample_title") or (
                key == "!Sample_supplementary_file" and key not in fields
            ):
                fields[key] = values
    annotation = pd.DataFrame(
        {
            "gsm": fields["!Sample_geo_accession"],
            "title": fields["!Sample_title"],
            "methylation_class": fields["methylation class"],
            "material": fields["material"],
            "sentrix": pd.Series(fields["!Sample_supplementary_file"]).str.extract(r"_(\d+_R\d\dC\d\d)_Grn")[0],
        }
    )
    # The title is "<class>, sample <n> [reference set]"; <n> names the column `SAMPLE <n>` of the beta file.
    parts = annotation["title"].str.extract(r"^(.*), sample (\d+) \[reference set\]$")
    assert parts.notna().all().all(), "a title without a sample number"
    # (15 titles of `PLEX, PED A` keep a trailing space that the characteristic lacks)
    assert (parts[0].str.strip() == annotation["methylation_class"].str.strip()).all(), "title and class disagree"
    annotation["beta_column"] = "SAMPLE " + parts[1]
    return annotation


class CnsTumorMethylationClassification(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Which integrated diagnosis by the WHO classification of 2016 (74 diagnoses, including 7 normal tissues) "
            "does a central nervous system tumour sample have, judged from its DNA methylation profile?"
        ),
        use_case=(
            "A neuropathology lab profiles a brain or spinal tumour, after surgery or biopsy, on one methylation "
            "array and gets a classification that settles the molecular part of the integrated WHO diagnosis (IDH, "
            "1p/19q, H3 K27M, RELA fusion, WNT or SHH activation), which otherwise needs several separate tests "
            "next to the histology; the lab writes the integrated diagnosis with the slide beside the array."
        ),
        row=(
            "One tumour or control-tissue sample of one patient on the Illumina 450k array: 2,782 of the 2,801 samples "
            "of the DKFZ classifier's reference cohort (Heidelberg and partner centres, profiled 2011 to 2015)."
        ),
        predicted=(
            "The sample's pathological diagnosis (WHO 2016) from the source's case list, mostly after central review: "
            "74 diagnoses of 8 to 391 samples, 19 of them with 10 or fewer; 7 are normal tissues (72 samples)."
        ),
        known=(
            "The methylation level (beta value, 0 to 1) at 428,799 CpG sites and whether the tissue was "
            "formalin-fixed and paraffin-embedded or frozen."
        ),
        split=(
            "Whole tissue sources (the centres, trials and registries that sent the cases) are held out in three "
            "fixed sets, so the test data stands for samples from a centre the model has not seen. A sample is "
            "tested only where its diagnosis keeps five or more training samples once its source is held out: 2,389 "
            "samples of 64 diagnoses, while the other 393 train but are never tested."
        ),
        changes=(
            "The source predicts its methylation classes, which were partly drawn by clustering these profiles; we "
            "predict the pathological diagnosis instead, with the two clustering-defined medulloblastoma groups "
            "merged into their WHO entity and the 19 samples of diagnoses below 8 cases left out. We add the tissue "
            "material as an input."
        ),
        fit="approximate",
        fit_reason=(
            "The profile is what such a lab measures, but clinicians use the array mainly to refine or correct the "
            "histology, not to reproduce it; the grade within a type is a slide fact the profile predicts only in "
            "part; the diagnoses follow WHO 2016, which WHO 2021 replaced; and the cohort holds DNA from areas "
            "selected at 70% tumour cell content or more, cleaner than routine cases."
        ),
    )

    # Dataset
    unique_name = "cns_tumor_methylation_classification"
    domain = "medical & healthcare"
    sources = (
        # GEO series of the DKFZ (Heidelberg), public with the Nature paper; the paper is the first publication of the
        # task
        Source(
            role="publication",
            platform="Other",
            url="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90496",
            license=(
                "Public GEO data: NCBI places no restrictions on its use or distribution, though submitters may claim "
                "rights (GEO disclaimer); the submitters state no licence"
            ),
            year="2018",
            bibtex="""
                @article{capper2018dna,
                  title={{DNA} methylation-based classification of central nervous system tumours},
                  author={Capper, David and Jones, David T. W. and Sill, Martin and Hovestadt, Volker and Schrimpf, Daniel and Sturm, Dominik and Koelsche, Christian and Sahm, Felix and Chavez, Lukas and Reuss, David E. and others},
                  journal={Nature},
                  volume={555},
                  number={7697},
                  pages={469--474},
                  year={2018},
                  doi={10.1038/nature26000}
                }
            """,
        ),
    )
    split_leaf = "L-PLACE.sets"
    time_basis = TimeBasis(
        "UnseenGroup",
        """
        the classifier is an online tool that other centres send their profiles to (the source reports five external
        centres with reclassification rates of 6% to 25%), so the use case is a tumour from a centre the reference
        cohort does not hold, and the split holds out whole tissue sources (the case list's centres, trials and
        registries) in three fixed sets and trains on the others. The diagnosis of a profiled sample does not change
        once it is made, so when it was profiled (the case list's array dates, 2011-06-10 to 2015-12-18, which the
        frame does not ship) plays no role. Not tested: a diagnosis whose other sources hold fewer than five
        samples, on a new centre (the 10 diagnoses one source sent alone among them), a sample profiled on a later
        array, an array run in another laboratory — the arrays of this cohort were generated at two core facilities,
        not at the sending centre, though one of them is itself one of the 52 sources — and the labelling practice:
        2,006 of the 2,782 cases were centrally reviewed at one institution and sit in all three sets.
        """,
    )
    accepted_check_warnings = {
        "splits_rows_never_tested": (
            "393 samples whose diagnosis would keep fewer than five training samples with their source held out "
            "train in the two other splits and sit that one out; 128 of them belong to the 10 diagnoses one source "
            "sent alone, which have no training sample at all then (Andrej, 2026-12-14, review issue 13)."
        ),
        "splits_class_missing": (
            "Each test set is a group of sources with their case mix, so not every diagnosis is tested in every set; "
            "every tested diagnosis keeps five or more training samples from sources outside the set (Andrej, "
            "2026-12-14, review issue 13)."
        ),
        "splits_dimensions_off_protocol": (
            "One repeat of three fixed source sets instead of 10 x 3: the sets are fixed, so a repeat would copy them "
            "(Andrej, 2026-12-07, review issue 12)."
        ),
        "groups_test_groups_few": (
            "A test set holds 7, 20 or 25 of the 52 tissue sources and scores 7, 20 or 24 of them — the commercial "
            "supplier's 19 normal-tissue rows are held out in one set and scored in none, which is why the report "
            "reads max 24: the sets were searched for the samples a split "
            "can test with five training samples of their diagnosis, which puts Heidelberg's 776 samples in a set of "
            "7, and each set still tests 796 or 797 samples (Andrej, 2026-12-14, review issue 13)."
        ),
        "groups_largest_share_high": (
            "Heidelberg, the source's own centre, sent 776 of the 2,782 samples (28%); it is one real centre, held "
            "out whole in the third set, where 586 of its samples are tested (Andrej, 2026-12-14, review issue 13)."
        ),
    }
    download_description = """
        From GEO series GSE90496 (reference set of GSE109381), into the dataset's raw folder; the IDATs
        (`GSE90496_RAW.tar`, 23 GB) are not needed, the beta file is their processing.

        mkdir -p local-data-warehouse/cns_tumor_methylation_classification && cd local-data-warehouse/cns_tumor_methylation_classification
        B=https://ftp.ncbi.nlm.nih.gov/geo/series/GSE90nnn/GSE90496
        wget $B/suppl/GSE90496_beta.txt.gz                       # 9.9 GB, md5 b96fabf5099991341823506a83fc2945
        wget $B/suppl/GSE90496_methylationclassdescription.xlsx  # md5 19f821d01054c1d62aa6c19922612b9e
        wget $B/matrix/GSE90496_series_matrix.txt.gz             # GEO regenerates it; md5 7fb9d7368438318547a9d8dd71bb5429 (2026-08-29)
        # Supplementary Table 2 of Capper et al. (2018), the case list with the diagnoses; md5 cbc5a30c5dfb372ae373f9aac8a3fb90 (2026-12-03)
        wget "https://static-content.springer.com/esm/art%3A10.1038%2Fnature26000/MediaObjects/41586_2018_BFnature26000_MOESM3_ESM.xlsx"

        The first run writes `betas.float64` (9.6 GB), `betas_probes.txt` and `betas_samples.txt` next to them
        (`_prepare_raw_files`, about 4 minutes).
    """
    curation_comments = """
        We start with `GSE90496_beta.txt.gz` (the beta values of the 2,801 arrays as GEO processed them), the series matrix `GSE90496_series_matrix.txt.gz` (the methylation class, the material and the Sentrix id of each sample) and `GSE90496_methylationclassdescription.xlsx` (the class names) of GEO series GSE90496, the reference set of Capper et al. (2018), and the paper's Supplementary Table 2 (`41586_2018_BFnature26000_MOESM3_ESM.xlsx`, the case list), joined on the Sentrix id: every one of the 2,801 samples has its row, and its material agrees with GEO's for 2,797.

        - Prediction point: a tumour sample, taken at surgery or biopsy, has been profiled on the 450k array, and the model gives its integrated WHO 2016 diagnosis from the beta values and the tissue material, which the lab holds when the sample comes in; the histology, the centre's diagnosis and the case list's age, sex and location (see Clinical fields) do not enter.
        - Rows: 2,782 of the 2,801 samples of the reference set (the 19 of diagnoses below 8 cases are left out, see Target), one per patient ("n=2801 patients", overall design; "2,801 biologically independent samples", Extended Data Fig. 1). No two profiles are equal, and the closest pair correlates 0.951 (centred betas of 20,000 random probes), two normal cerebellum samples, so no tumour seems profiled twice. The GEO accession is an identifier and is not shipped. The validation set (GSE109379, 1,104 samples) is left out: its classes are the classifier's own calls, not a diagnosis.
        - Features: the 428,799 beta values (the methylated share at each CpG site, 0 to 1) as GEO ships them, processed per sample (minfi `preprocessIllumina`: background correction and scaling of each array's two colour channels to control probes, against the array itself or one fixed reference) and not corrected across samples. GEO's file holds exactly the paper's 428,799 probes: none is on the authors' four exclusion lists (3,965 cross-hybridising, 32,260 missing from the EPIC array, 7,998 near a SNP, 11,551 on the X or Y chromosome; mnp_training, `filter/`), and it has no SNP-genotyping or non-CpG probe. No value is missing, and no probe is constant or a copy of another. The detection p-value GEO ships next to each beta value is left out: a quality measure of the probe's signal, which the classifier does not read.
        - Class-dependent recording (record marker `Class-dependent Recording`): `material` (FFPE or frozen) is a feature, tied to the diagnosis (37 of the 74 diagnoses are FFPE only, 634 samples). The lab knows it when it profiles a sample, and the authors' classifier reads it too: it removes the material's effect from the values with a linear batch correction fitted on the training samples (mnp_training, `R/batchadjust.R`). Measured on the methylation classes before the re-target (2026-12-03), it added little: alone it lowers the log loss from the class shares' 4.19 to 4.04, and a random forest on the 10,000 probes of highest variance scores 0.728 without it and 0.731 with it (6 shipped splits). Measured again on the diagnosis (2026-12-12), it pays only where the training side is starved: on the samples whose diagnosis keeps five or more training samples it lowers a logistic regression's log loss by 0.0011 (SE 0.0003), the same small gain under random folds, while the 0.0053 (SE 0.0005) it gained over all samples of the sets searched for one training sample came 82% from the 342 samples tested on 1 to 4 training samples, which the minimum of five leaves out. The column has no blanks, and the case list's `Material type` disagrees with GEO's characteristic in 4 of the 2,782 rows (3 frozen in GEO and FFPE in the list, 1 the reverse); the frame keeps GEO's value, the series' own field. The betas carry it anyway (ROC AUC 0.976 from the betas, logistic regression, 3 folds), yet models do not read it as a class cue: in the 56 classes of both materials, samples of their class's rarer material score a log loss of 0.64 against 0.65 for the others (random forest without the column, 3 splits). Frozen samples score better than FFPE ones (0.54 against 0.82), and routine cases are mostly FFPE. 35 of the 52 sources sent one material only, but the 17 that sent both hold 1,933 of the 2,782 rows, so the column is no coarsening of the group key.
        - Clinical fields, left out (review issue 11, e, reversing issue 8, b): Supplementary Table 2 gives the patient's age, sex and the tumour's location for most cases, which the neuropathologist holds, but their blanks follow the source and through it some diagnoses (age 298, sex 56, location 429 of the 2,782 rows blank; the age blank for the 19 commercial normal-tissue samples, the location for all 38 samples of the NOA trial cohort). On the source sets searched under the minimum of five training samples the three columns add nothing: their values lower a logistic regression's log loss by 0.0008 (SE 0.0007), and shipping their blanks instead of imputing them changes it by +0.0002 (SE 0.0003). The 0.0069 the blanks gained on the sets searched for one training sample (re-measured 0.0053, SE 0.0005) came from the samples tested on 1 to 4 training samples, where the blank flags alone were worth 0.0167 (SE 0.0035); the minimum of five leaves those samples out, so the blanks are a recording of the source, not one that carries to a new centre. The three columns are not shipped. The case list's tumour-purity column is computed from these same methylation values — the 72 normal-tissue samples, which hold no tumour, get 0.43 to 0.66 — so it carries no information from outside the profile and is left out with the rest.
        - Centre: `centre` is the case list's `Tissue source` (spaces normalised), the centre, trial or registry that sent the case: 52 in the kept rows, Heidelberg 776 of them, 10 diagnoses (128 samples, four of the seven normal tissues among them) from one source only, 25 with 80% or more from one. It is the group column of the split (review issues 12 and 13) and never a feature: a new centre's sample carries no source the model has seen. The source shows in the profile within a diagnosis (splits comment).
        - Outdated (record marker `Outdated`, SEL-18; review issue 10): the diagnoses follow WHO 2016; WHO 2021 (CNS5) replaced it, renamed several entities and defines some types by their methylation profile, so a lab today reports other names for part of these tumours. The case list cannot be mapped to WHO 2021 without a new review of each case, so the labels stay as recorded and the era is a note.
        - Diagnosis families: the source groups its classes into eight families of histologically and biologically closely related classes, the distinction *of the classes inside* such a family being "currently without clinical impact" — telling one family from another is the call treatment hangs on — and reports both levels side by side (error 4.28% on classes, 1.14% on families), with no score that weighs one against the other. Under the WHO 2016 diagnosis target four families are one diagnosis each (ATRT, ENB, MB SHH, MB G3/G4 after the merge), GBM and LGG PA nearly so; PLEX and GLM IDH group diagnoses the target keeps apart by grade or 1p/19q status. The log loss on diagnoses stays; no family column ships (review issue 2, a).
        - Target: `diagnosis`, the case list's "Pathological Diagnosis (WHO 2016)", the integrated diagnosis of the histology and the molecular markers WHO 2016 names (IDH mutation, 1p/19q codeletion, H3 K27M, RELA fusion, WNT or SHH activation, C19MC). 2,492 of the 2,801 cases had a central neuropathology review (Heidelberg 2,022, Bonn 223, Duesseldorf 145, Muenster 102), 290 a local one and 19 none (commercial samples). Spaces are normalised (the file pads some names), and five diagnoses are written as another (`MERGED`): the provisional medulloblastoma groups 3 (77) and 4 (138) as WHO's entity "medulloblastoma, non-WNT/non-SHH", as the groups have no definition outside molecular profiling; "low tumour cell content glioblastoma, IDH wildtype with high inflammatory cell infiltration" (24) as glioblastoma, IDH-wildtype, its diagnosis, since the rest describes the sample; tanycytic ependymoma (1) as ependymoma, a variant WHO lists under it; and one fetal normal pituitary as normal pituitary anterior lobe. What the four merges have in common is not that WHO names a variant, but that the written label is no diagnosis the pathologist signs out (the clustering-defined groups, the sample description) or that it holds a single sample the minimum per class would drop; a WHO 2016 variant that reaches the floor as its own diagnosis stays as the case list records it (pilomyxoid astrocytoma 8, a variant of pilocytic astrocytoma, and on the same reading gliosarcoma IDH-wildtype 8 and melanotic schwannoma 8). Those 8 pilomyxoid samples carry 3.8% of the whole score at accuracy 0, their profiles sitting in the methylation classes of pilocytic astrocytoma: a limit of what a profile separates, which the benchmark should show (Andrej, 2026-12-16, review issue 18). The 10 diagnoses that then have fewer than 8 cases (19 samples: anaplastic meningioma 5, anaplastic astrocytoma IDH-wildtype 3, paediatric diffuse astrocytoma 3, anaplastic ganglioglioma 2, six with one) are left out (`MIN_CASES`, the source's own minimum per class). 74 diagnoses remain, 7 of them normal tissues (72 samples); glioblastoma, IDH-wildtype is the largest (391).
        - Label origin: the source's own target, the methylation class, is not used. The classes were drawn by unsupervised clustering of these same profiles ("All histopathological entities and variants were analysed by unsupervised clustering ... This iterative process led to the designation of 82 CNS tumour classes", Capper et al. 2018), and only 29 of the 82 tumour classes equal one WHO entity; a model would partly recover the clustering that made the labels (SEL-4). The diagnosis comes from the pathologists' review, not from the clustering: 30 of the 74 diagnoses span two or more methylation classes (glioblastoma, IDH-wildtype 15), and cases diagnosed as ganglioglioma, pilocytic astrocytoma or pleomorphic xanthoastrocytoma sit in the methylation class of reactive tissue, so the diagnosis was not rewritten to the class. 20 rows are named metastases (malignant melanoma 12, Ewing sarcoma/PNET 4, esthesioneuroblastoma 2, pineoblastoma 1, myxopapillary ependymoma 1); the primary's type may be on file, as for a recurrence; they stay, as the rule names recurrences, all 12 malignant melanoma rows here are named metastases in the case list, and typing the specimen is the re-check the use case asks for (curator's decision, 2026-12-14). The 87 rows the case list names as recurrences stay for the same reason, and no test information reaches training through them: the source gives one row per patient ("n=2801 patients", GEO's overall design), the closest pair of rows holding a recurrence correlates 0.9907 on 20,000 random probes against a 99th percentile of 0.9925 and control pairs up to 0.9969, 1 of the 87 has a partner at 0.99 or above in another source set, and 118 of the 129 pairs at 0.99 or above sit inside one set, which is held out whole; the case list records neither an earlier diagnosis nor treatment (curator's decision, 2026-12-14, with sarcoma_methylation_classification). The molecularly defined diagnoses (H3 K27M 78, RELA fusion 70, WNT 39, C19MC 43) match one methylation class each; the case list does not say whether their marker was tested apart from the array, but either way the label is a fact about the tumour, not a cluster: the source's class description names the alteration for three of the four (`DMG, K27` "harbor mutations of codon 27", `ETMR` C19MC amplification "(all cases of reference cohort)", `EPN, RELA` "harbor an oncogenic fusion") and for the WNT class it calls monosomy of chromosome 6 together with a CTNNB1 mutation "(almost) pathognomonic", and the alteration is what WHO 2016 defines the entity by.
        - Small classes: 19 diagnoses have 10 or fewer samples (166 rows), the smallest 8. How many samples of a diagnosis are tested does not follow its size under the source sets: 18 diagnoses, small and large, are tested on 1 to 4 samples, as only that many of their samples come from outside their main source, and 10 are never tested at all (review issue 13). The floor is the source's own minimum per class (eight cases), and the short diagnoses stay: the 13 scored diagnoses of 10 or fewer samples carry 11.1% of the best model family's log loss on 3.8% of the scored samples (14.4% under stratified random folds; training without them lowers the other diagnoses' loss by 4.6%), a share inside the band the short-class rule keeps. The keep is filed as a recorded exception to that rule together with the sibling sarcoma classifier, on the ground that carries it: a rare entity is what the use case sends to such a classifier, and that it is harder to get right is part of the task (Andrej, 2026-12-16, review issues 17 and sarcoma 13).
        - Note: on the methylation classes, before the re-target, a logistic regression on the 2,000 probes of highest variance reached a macro ROC AUC of 1.000 and a log loss of 0.11 (LightGBM 0.48, random forest 0.80, class shares 4.19); the diagnosis is harder by construction, as 30 diagnoses span several methylation classes and histology separates some tumours the profile does not.
        - Note (measured on the methylation classes, before the re-target): the arrays were hybridised in batches of 1 to 12 samples per chip (691 chips, the first part of the Sentrix id in the file names), and a class's samples often share one: 59% of the samples have a same-class chip-mate (34% of chip-mates share the class, 2% by chance), while a new patient's sample comes on a new chip. The batch shows weakly: same-class pairs correlate 0.697 on one chip and 0.656 across chips, and in the shipped splits a test sample with a same-class chip-mate in training scores a log loss of 0.97 against 1.00 without one (mean over 81 classes, lower in 58% of them; random forest on the 10,000 probes of highest variance, 3 splits). Holding out whole chips raises the log loss from 0.73 to 0.83 on the classes still in training (6 splits each), mostly because a class's samples leave training together, and leaves 9 to 29 test samples of an absent class in 4 of 6 splits.
        - Note (the array batch on the shipped target and sets, measured 2026-12-14): the shipped split holds out whole tissue sources, which does not hold out every chip-mate: 240 of the 541 chips with two or more samples hold samples of several sources, so holding a source out holds out neither the chip nor the processing day; 62% of the tested samples have no training sample on their chip (68%, 60% and 59% per split), and 5 to 9% have a same-diagnosis chip-mate there; and a quarter of the tested samples (590 of 2,389, 23% / 26% / 26% per split) have a training sample of their own diagnosis on their processing date. Neither the chip nor the date is shipped. What that neighbourhood is worth: removing a scored sample's same-diagnosis training batch-mates and refitting costs 0.093 log loss (SE 0.024) by date and 0.121 (SE 0.030) by chip beyond removing as many random training samples of that diagnosis, which over all scored samples is 0.023 of the 0.5618 shipped, about 4% of the score. Nothing of a test sample reaches training through it: the chip and the date are not shipped, so a model picks the batch up only through the betas, and a participant who votes with the chip-mates does worse than the prior. It is counted here because a new centre's sample would not have the neighbourhood, so the score is about 4% optimistic as a measure of transfer; the recording that causes it is the one the `Class-dependent Recording` marker names.
        - Note: 35 arrays of this set are also in GSE140686, the reference of the sarcoma classifier (`sarcoma_methylation_classification`), matched by chip and position: schwannoma 10, melanoma 8, solitary fibrous tumour 7, chordoma 7, Ewing sarcoma 3. They stay here; the two tasks are distinct (CNS diagnoses against the sarcoma classes). They are 35 of the 40 arrays `sarcoma_methylation_classification` shares with the Capper series: the other 5 come from the validation set GSE109379, which this dataset leaves out. Both datasets keep their shared arrays; no array repeats within either one. The shared samples are GSM2403937, GSM2403951, GSM2403953, GSM2403955, GSM2403956, GSM2403957, GSM2403958, GSM2403960, GSM2403961, GSM2403962, GSM2404018, GSM2404240, GSM2404242, GSM2404250, GSM2404254, GSM2404430, GSM2404433, GSM2404434, GSM2404472, GSM2404538, GSM2404566, GSM2404610, GSM2404651, GSM2404732, GSM2404852, GSM2405070, GSM2405126, GSM2405127, GSM2405128, GSM2405183, GSM2405218, GSM2405304, GSM2405314, GSM2405370 and GSM2405632 (`SHARED_WITH_SARCOMA_METHYLATION`).
        - Note on fit: the reference cohort holds DNA from areas selected at 70% tumour cell content or more by histology, re-reviewed, in diagnoses of 8 or more cases (marked `Selection Bias`); and the slide, which the pathologist has, is not in the data. In the source's prospective series the classifier gave no class to 127 of 1,104 cases and disagreed with the pathologist for 139 (Results, "Clinical implementation"). Scores here therefore overstate the performance on routine cases. The diagnoses follow WHO 2016; WHO 2021 (CNS5) has since renamed several entities and defines some by their methylation profile.
        - Note: the IDATs (`GSE90496_RAW.tar`, 23 GB) are not downloaded; the beta file is their per-sample processing, so no step over all samples has to be undone.
    """
    splits_comment = """
        Tissue sources held out (curator decisions of 2026-12-07 and 2026-12-14, review issues 12 b and 13 c): one repeat of three splits. The test side of each split is a set of tissue sources (the case list's centres, trials and registries, 52 in the kept rows, `CENTRE_SETS`), and a sample is tested only where its diagnosis keeps five or more training samples once its source is held out (`MIN_TRAIN_PER_DX`): 796, 796 and 797 tested samples (51, 52 and 54 of the 74 diagnoses, 64 over the three splits), against 1,832, 1,937 and 1,795 training samples. The sets were searched under that minimum and test the most samples any assignment can test under it. The other 393 samples are never tested: the 128 of the 10 diagnoses one source sent alone, and 265 whose diagnosis keeps fewer than five training samples while their source is held out; both train in the two splits that do not hold out their source (accepted `splits_rows_never_tested`). Heidelberg (776 samples, 586 of them tested) is in the third set. Three sets rather than five: each split already scores about 796 samples, so the sets need not be multiplied to average the per-place noise.

        Why: the source goes with the diagnosis (the source alone predicts it at 30% accuracy against 14% from the shares) and shows in the profile: within one diagnosis, a logistic regression on 10,000 random probes tells one source's samples from the others' at a median ROC AUC of 0.90 against 0.48 with the labels permuted (0.84 within FFPE and 0.79 within frozen samples alone). Models lose by it: the same model scores a log loss of 0.579 and 82.2% accuracy with the source set held out, against 0.389 and 87.6% under random folds on the same samples. The sets searched before, for one training sample per tested diagnosis, scored 0.840 over the 2,654 samples they tested but 0.581 over these 2,389, so what they measured beyond the sets shipping now was the training sides the split starved, not the source. A plain split grouped by source would lose diagnoses from training (10 come from one source only) and give folds of very different size, as Heidelberg is one group. The three splits are three populations rather than three draws of one: the same model scores 0.370, 0.706 and 0.610 on them, one sender carries 73.5% of the third split's scored samples and 83.5% of its loss and another 47.5% and 46.4% of the second's, so the spread between the splits is case mix and not an estimate of the error.

        Not tested: a diagnosis whose other sources hold fewer than five samples, on a new centre. The control tissues are effectively untested: 3 of the 72 normal-tissue samples are ever scored, as most of them come from one commercial supplier whose 19 rows — 12 of the 13 normal cortex and 7 of the 8 normal cerebellum cortex samples — are scored in no split. The 393 samples that are never scored are the easier ones, not the harder: under random folds the same model scores them 0.321 against 0.396 for the 2,389 that are scored, so leaving them out does not flatter the score. The rule is public, so a participant can move the probability mass off the diagnoses a split cannot score and renormalise: worth 0.005 to 0.007 log loss, under 1% of the score, and the same for every participant. One repeat of three fixed splits instead of SPLIT-33's 10 x 3: the sets are fixed, so a repeat would copy them (accepted `splits_dimensions_off_protocol`). 240 of the 541 chips with two or more samples hold samples of several sources, so holding a source out does not hold every chip-mate out: 62% of the tested samples have no training sample on their chip (68%, 60% and 59% per split), and 5 to 9% have a same-diagnosis chip-mate there.
    """

    # Task
    target = "diagnosis"
    grouping = Grouping(
        on="centre",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is one tissue source (Supplementary Table 2's `Tissue source`, 52 in the kept rows): the centre,
            trial or registry that sent the case. The classifier is an online tool used by centres whose samples it
            was not built from, and the source shows in the profile within a diagnosis, so whole sources are held out
            (in three fixed sets, `CENTRE_SETS`), and a sample is tested only where its diagnosis keeps five or more
            training samples (`MIN_TRAIN_PER_DX`); each tested sample is scored, as a sample is diagnosed alone.
        """,
    )
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "Capper et al. (2018) assess the cross-validated classifier 'by the misclassification error, multiclass "
            "area under the curve (AUC) and the multiclass Brier score' (Methods, 'Classifier performance measures'), "
            "and the authors' code (github.com/mwsill/mnp_training, CVresults.Rmd) reports the AUC, the "
            "misclassification rate, the Brier score and the log loss side by side; none is named as the criterion. "
            "These score the methylation class; for the diagnosis, our target, the source reports only the "
            "concordance of its calls with the pathologists' diagnoses. The source's calibrated-score threshold of "
            "0.9 decides whether a case gets a class at all, not which class, so it fixes no threshold metric."
        ),
    )

    prepared_raw_files = PREPARED

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        # Stream the 9.9 GB file once and keep the beta values only (every second column after the probe id); the
        # detection p-values are a quality measure of each probe's signal, not a methylation level.
        probes: list[str] = []
        with gzip.open(raw_dir / BETA_FILE, "rt", encoding="ascii") as f, (raw_dir / PREPARED[0]).open("wb") as out:
            header = f.readline().rstrip("\n").split("\t")
            samples = header[1::2]
            assert all(h == "Detection Pval" for h in header[2::2]), "the columns do not alternate beta / p-value"
            for line in f:
                fields = line.rstrip("\n").split("\t")
                probes.append(fields[0])
                values = fields[1::2]
                assert len(values) == len(samples), fields[0]
                out.write(np.asarray([np.nan if v in ("", "NA", "NaN") else v for v in values], dtype="<f8").tobytes())
        (raw_dir / PREPARED[1]).write_text("\n".join(probes) + "\n")
        (raw_dir / PREPARED[2]).write_text("\n".join(samples) + "\n")

    def _load_raw(self, raw_dir: Path) -> dict:
        probes = (raw_dir / PREPARED[1]).read_text().split()
        samples = (raw_dir / PREPARED[2]).read_text().strip("\n").split("\n")
        betas = np.memmap(raw_dir / PREPARED[0], dtype="<f8", mode="r", shape=(len(probes), len(samples)))
        classes = pd.read_excel(raw_dir / "GSE90496_methylationclassdescription.xlsx", dtype=str)
        return {
            "betas": betas,
            "probes": pd.Index(probes),
            "samples": pd.Index(samples),
            "annotation": series_annotation(raw_dir / "GSE90496_series_matrix.txt.gz"),
            "classes": classes,
            "cases": pd.read_excel(raw_dir / CASES_FILE, header=1, dtype=str),
        }

    def _clean(self, raw: dict) -> pd.DataFrame:
        annotation = raw["annotation"]
        # 1. The beta file holds the 428,799 CpG probes the authors kept, and nothing else.
        assert len(raw["probes"]) == N_PROBES_KEPT, len(raw["probes"])
        assert raw["probes"].str.startswith("cg").all()
        assert raw["probes"].is_unique
        # 2. One row per sample, in the order of the series matrix; read from disk once (probes x samples).
        columns = raw["samples"].get_indexer(annotation["beta_column"])
        assert (columns >= 0).all(), "a sample of the series matrix is not in the beta file"
        values = raw["betas"][:, columns]
        df = pd.DataFrame(values.T, columns=raw["probes"], copy=False)
        # 3. The material the DNA came from (formalin-fixed paraffin-embedded or frozen), known to the lab.
        df["material"] = annotation["material"].to_numpy()
        # 4. The target: the pathologists' WHO 2016 diagnosis from the case list (not the methylation class, which was
        #    partly drawn by clustering these profiles), with the clustering-defined medulloblastoma groups merged.
        df[self.target] = diagnosis(raw["cases"], annotation["sentrix"]).to_numpy()
        # 5a. Age, sex and location of the case list are not shipped: their blanks carry the diagnosis (review issue 11).
        # 5b. The tissue source, the group the split holds out (review issue 12); never a feature.
        df["centre"] = tissue_source(raw["cases"], annotation["sentrix"]).to_numpy()
        # 5. Diagnoses below the source's minimum of 8 cases leave (19 samples in 10 diagnoses).
        counts = df[self.target].map(df[self.target].value_counts())
        df = df.loc[counts >= MIN_CASES].reset_index(drop=True)
        assert len(df) == 2_782, len(df)
        assert df[self.target].nunique() == 74, df[self.target].nunique()
        # 6. No missing beta value, no constant probe and no repeated profile to handle (curation notes).
        return df

    def _make_splits(self, df: pd.DataFrame) -> SplitPlan:
        centre = df["centre"].astype(str).to_numpy()
        diagnosis = df[self.target].astype(str).to_numpy()
        listed = [c for centres in CENTRE_SETS.values() for c in centres]
        assert len(listed) == len(set(listed)), "a source is in two sets"
        assert set(listed) == set(centre), "the sets do not cover the sources"
        centres_per_dx = pd.Series(centre).groupby(diagnosis).nunique()
        assert (centres_per_dx == 1).sum() == 10, "the single-source diagnoses changed"
        folds = {}
        for k, centres in CENTRE_SETS.items():
            held = np.isin(centre, centres)
            train = np.flatnonzero(~held)
            trained = pd.Series(diagnosis[train]).value_counts()
            enough = trained.index[trained >= MIN_TRAIN_PER_DX]
            # A sample whose diagnosis keeps fewer than MIN_TRAIN_PER_DX training samples sits this split out: it
            # would measure a training side the split starved, not a centre the model has not seen (the samples of
            # the 10 diagnoses one source sent alone among them).
            test = np.flatnonzero(held & np.isin(diagnosis, enough))
            assert not set(centre[train]) & set(centre[test]), f"set {k}: a source on both sides"
            assert (trained.reindex(sorted(set(diagnosis[test]))) >= MIN_TRAIN_PER_DX).all(), (
                f"set {k}: a tested diagnosis keeps fewer than {MIN_TRAIN_PER_DX} training samples"
            )
            assert len(test) >= MIN_TEST_SAMPLES, f"set {k}: {len(test)} tested samples"
            folds[k] = (train.tolist(), test.tolist())
        return SplitPlan(splits={0: folds})

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["material", "centre"])

    def _decisions(self, raw: dict, df: pd.DataFrame) -> list[Decision]:
        annotation, cases = raw["annotation"], raw["cases"]
        written = cases.set_index(cases["Sentrix ID (.idat)"].str.strip())[DIAGNOSIS]
        written = annotation["sentrix"].map(written).str.replace(r"\s+", " ", regex=True).str.strip()
        shipped = diagnosis(cases, annotation["sentrix"])
        counts = shipped.map(shipped.value_counts())
        step = pd.Series("kept as written", index=annotation.index)
        step[written != shipped] = "written as another diagnosis"
        step[counts < MIN_CASES] = "left out: diagnosis below 8 cases"
        by_step = (
            pd.DataFrame(
                {"diagnosis as written": written, "step": step, "shipped as": shipped.where(counts >= MIN_CASES)}
            )
            .loc[step != "kept as written"]
            .value_counts(dropna=False)
            .rename("samples")
            .reset_index()
            .sort_values(["step", "samples"], ascending=[False, False], kind="stable")
            .set_index("diagnosis as written")
        )
        kept = counts >= MIN_CASES
        spans = (
            annotation.loc[kept]
            .groupby(shipped[kept])["methylation_class"]
            .nunique()
            .value_counts()
            .sort_index(kind="stable")
            .rename("diagnoses")
            .rename_axis("methylation classes the diagnosis spans")
            .to_frame()
        )
        per_dx = pd.crosstab(df[self.target], df["material"])
        kind = pd.Series("both materials", index=per_dx.index)
        kind[per_dx["Frozen"] == 0] = "FFPE only"
        kind[per_dx["FFPE"] == 0] = "frozen only"
        by_material = pd.DataFrame(
            {"diagnoses": kind.value_counts(), "samples": per_dx.sum(axis=1).groupby(kind).sum()}
        ).rename_axis("material within the diagnosis")
        return [
            Decision(
                title="Target: the WHO 2016 diagnosis, not the methylation class",
                why=(
                    "The methylation classes were partly drawn by clustering these same profiles, so a model would "
                    "recover the clustering that made the labels. The pathologists' integrated diagnosis comes from "
                    "outside the profiles: most diagnoses span one methylation class, but many span several."
                ),
                evidence=spans,
            ),
            Decision(
                title="Diagnoses merged or left out",
                why=(
                    "The provisional medulloblastoma groups 3 and 4 have no definition outside molecular profiling and "
                    "become WHO's entity non-WNT/non-SHH; a sample description becomes its diagnosis; a variant and "
                    "a fetal sample join their entity; diagnoses below the source's minimum of 8 cases leave."
                ),
                evidence=by_step,
            ),
            Decision(
                title="The tissue material is a feature, though tied to the diagnosis",
                why=(
                    "The lab knows whether the DNA came from formalin-fixed paraffin-embedded or frozen tissue, and "
                    "the authors' classifier reads it to correct the values. In the reference set many diagnoses "
                    "come from one material only."
                ),
                evidence=by_material,
            ),
        ]
