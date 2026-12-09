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
    # A variant WHO 2016 lists under its entity, and a fetal sample of the same normal tissue.
    "Tanycytic ependymoma": "Ependymoma",
    "Normal pituitary anterior lobe (fetal tissue, gestation week 20)": "Normal pituitary anterior lobe",
}
"""Diagnoses written as another one: the clustering-defined medulloblastoma groups into their WHO entity, a sample
description into its diagnosis, a variant into its entity."""

CLINICAL = {"Age (years at operation)": "age", "Sex": "sex", "Tumour Location": "location"}
"""The case list's columns the neuropathologist holds for every sample, shipped as features; "not available" is a
blank. Of the location only its first part ships, the compartment (supratentorial, posterior fossa, spinal, ...)."""
FAMILY = {
    "Diffuse astrocytic and oligodendroglial tumours": (
        "Anaplastic astrocytoma, IDH-mutant",
        "Anaplastic oligodendroglioma, IDH-mutant and 1p/19q-codeleted",
        "Diffuse astrocytoma, IDH-mutant",
        "Diffuse midline glioma, H3 K27M-mutant",
        "Glioblastoma, IDH-mutant",
        "Glioblastoma, IDH-wildtype",
        "Gliosarcoma, IDH-wildtype",
        "Oligodendroglioma, IDH-mutant and 1p/19q-codeleted",
    ),
    "Other astrocytic tumours": (
        "Anaplastic pilocytic astrocytoma",
        "Anaplastic pleomorphic xanthoastrocytoma",
        "Pilocytic astrocytoma",
        "Pilomyxoid astrocytoma",
        "Pleomorphic xanthoastrocytoma",
        "Subependymal giant cell astrocytoma",
    ),
    "Ependymal tumours": (
        "Anaplastic ependymoma",
        "Ependymoma",
        "Ependymoma, RELA fusion-positive",
        "Myxopapillary ependymoma",
        "Subependymoma",
    ),
    "Other gliomas": ("Angiocentric glioma", "Astroblastoma", "Chordoid glioma of the third ventricle"),
    "Choroid plexus tumours": (
        "Atypical choroid plexus papilloma",
        "Choroid plexus carcinoma",
        "Choroid plexus papilloma",
    ),
    "Neuronal and mixed neuronal-glial tumours": (
        "Central neurocytoma",
        "Cerebellar liponeurocytoma",
        "Desmoplastic infantile astrocytoma and ganglioglioma",
        "Diffuse leptomeningeal glioneuronal tumour",
        "Dysembryoplastic neuroepithelial tumour",
        "Ganglioglioma",
        "Paraganglioma",
        "Rosette-forming glioneuronal tumour",
    ),
    "Tumours of the pineal region": (
        "Papillary tumour of the pineal region",
        "Pineal parenchymal tumour of intermediate differentiation",
        "Pineoblastoma",
    ),
    "Embryonal tumours": (
        "Atypical teratoid/rhabdoid tumour",
        "CNS embryonal tumour, NOS",
        "Embryonal tumour with multilayered rosettes, C19MC-altered",
        "Medulloblastoma, genetically defined, SHH-activated",
        "Medulloblastoma, genetically defined, WNT-activated",
        "Medulloblastoma, non-WNT/non-SHH",
    ),
    "Tumours of the cranial and paraspinal nerves": ("Melanotic schwannoma", "Schwannoma"),
    "Meningiomas": ("Atypical meningioma", "Meningioma"),
    "Mesenchymal, non-meningothelial tumours": (
        "Ewing sarcoma / peripheral primitive neuroectodermal tumour",
        "Haemangioblastoma",
        "Solitary fibrous tumour / haemangiopericytoma",
    ),
    "Melanocytic tumours": ("Malignant melanoma", "Melanocytoma"),
    "Lymphomas and other haematolymphoid tumours": ("Diffuse large B cell lymphoma (DLBCL)", "Plasmacytoma"),
    "Tumours of the sellar region": (
        "Adamantinomatous craniopharyngioma",
        "Granular cell tumour",
        "Papillary craniopharyngioma",
        "Pituicytoma",
        "Spindle cell oncocytoma",
    ),
    "Pituitary adenomas (WHO classification of endocrine tumours)": (
        "Pituitary adenoma ACTH producing",
        "Pituitary adenoma TSH producing",
        "Pituitary adenoma densely granulated GH/STH producing",
        "Pituitary adenoma gonadotropin producing",
        "Pituitary adenoma prolactin producing",
        "Pituitary adenoma sparsely granulated GH/STH producing",
    ),
    "Tumours outside the CNS classification (bone, sinonasal, eye)": (
        "Chordoma",
        "Esthesioneuroblastoma/Olfactory neuroblastoma",
        "Retinoblastoma",
    ),
    "Normal tissue": (
        "Normal Pons",
        "Normal cerebellum cortex",
        "Normal corpus callosum",
        "Normal cortex",
        "Normal hypothalamus",
        "Normal pineal gland",
        "Normal pituitary anterior lobe",
    ),
}
"""The family of each shipped diagnosis, for a family-level secondary score (review issue 2): the chapters of the WHO
2016 CNS classification (Louis et al. 2016), the pituitary adenomas by the WHO classification of endocrine tumours
(2017), the three tumours outside both by their organ, and the normal tissues as one family."""
MIN_CASES = 8
"""Diagnoses with fewer cases are left out: the source's own minimum per class ("minimum of eight cases per group"),
which gives every stratified test fold two cases of each diagnosis."""

N_PROBES_KEPT = 428_799
"""CpG probes the paper kept: "In total, 428,799 probes targeting CpG sites were kept" (Methods). GEO's beta file
holds exactly these: none is on the authors' four exclusion lists (mnp_training, `filter/`; checked 2026-11-08)."""

CENTRE = "Tissue source"
"""The case list's column of the centre, trial or registry that sent each case (52 in the kept rows): the split's group,
never a feature."""

CENTRE_SETS = {
    0: (
        "Amsterdam Academic Medical Center",
        "German Glioma Network",
        "HIT2000 trial / HIT2000 registry",
        "International Cancer Genome Consortium",
        "Johns Hopkins, Baltimore",
        "Ludwig-Maximilians University Hospital, Munich",
        "MD Anderson Cancer Center, Houston",
        "Teleton Kids Institute, Perth",
        "University Hospital of Bern",
        "University Hospital of Cork",
        "University Hospital of Erlangen",
        "University Hospital of Essen",
        "University Hospital of Hannover",
        "University Hospital of Homburg/Saar",
        "University Hospital of Lyon",
        "University Hospital of Melbourne",
        "University Hospital of Vienna",
    ),
    1: (
        "Beaumont Hospital, Dublin",
        "Charite Universitaetsmedizin Berlin",
        "Istituto Giannina Gaslini, Genoa",
        "La Sapienza Hospital, Rome",
        "Neuroonkologische Arbeitsgemeinschaft (NOA) trial cohort",
        "Queen's Hospital, Romford",
        "University Hospital of Basel",
        "University Hospital of Bergen",
        "University Hospital of Duesseldorf",
        "University Hospital of Freiburg",
        "University Hospital of Giessen",
        "University Hospital of Heidelberg",
        "University Hospital of Leipzig",
        "University Hospital of Magdeburg",
        "University Hospital of Odense",
        "University Hospital of Tuebingen",
        "University Hospital of Wuerzburg",
        "University of California, San Francisco",
    ),
    2: (
        "BioChain Institute, Inc. (commercial)",
        "Burdenko Neurosurgery Institute, Moscow",
        "Centre Hospitalier Sainte Anne, Paris",
        "Hospital for Sick Children, Toronto",
        "INFORM (INdividualized Therapy FOr Relapsed Malignancies in Childhood) Registry",
        "McGill Children's Hospital, Montreal",
        "New York University Langone",
        "St. Jude Childrens Research Hospital, Memphis",
        "The Institute of Cancer Research, London",
        "University College London Hospitals",
        "University Hospital of Bonn",
        "University Hospital of Cambridge",
        "University Hospital of Frankfurt am Main",
        "University Hospital of Goettingen",
        "University Hospital of Muenster",
        "University Hospital of Zurich",
        "University of Virginia",
    ),
}
"""The test sides of the split: the 52 tissue sources of the kept cases in three fixed sets (review issue 12, b).

Searched once (2026-12-03) over assignments of the sources to three sets: 100,000 random assignments, the best 30 then
improved by moving one source at a time, ranked first by the tested samples whose diagnosis would have no training
sample from a source outside the set (0 for the chosen sets), then by the spread of the tested samples per set (885,
884 and 885), with no set under half the mean. The samples of the 10 diagnoses one source sent alone (128) are never
tested: while their source is held out they sit the split out, and they train in the other two splits.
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


def clinical(cases: pd.DataFrame, sentrix: pd.Series) -> pd.DataFrame:
    """The case list's age (a number), sex and location compartment of each sample, "not available" as a blank."""
    by_id = cases.set_index(cases["Sentrix ID (.idat)"].str.strip())[list(CLINICAL)].rename(columns=CLINICAL)
    out = by_id.reindex(sentrix.to_numpy()).reset_index(drop=True)
    out = out.apply(lambda col: col.str.replace(r"\s+", " ", regex=True).str.strip())
    out = out.mask(out.eq("not available"))
    out["age"] = pd.to_numeric(out["age"], errors="raise")
    out["location"] = out["location"].str.split(r"[;,]").str[0].str.strip().str.lower()
    return out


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
            "array and gets the integrated WHO diagnosis, whose molecular part (IDH, 1p/19q, H3 K27M, RELA fusion, "
            "WNT or SHH activation) otherwise needs several separate tests next to the histology."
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
            "The methylation level (beta value, 0 to 1) at 428,799 CpG sites, whether the tissue was formalin-fixed "
            "and paraffin-embedded or frozen, and the patient's age and sex and the tumour's location compartment "
            "(supratentorial, posterior fossa, spinal, ...), each blank for some samples."
        ),
        split=(
            "Whole tissue sources (the centres, trials and registries that sent the cases) are held out, in three "
            "fixed sets of sources, so the test data stands for samples from a centre the model has not seen; every "
            "tested diagnosis keeps training samples from other sources, and the 128 samples of the 10 diagnoses one "
            "source sent alone train but are never tested."
        ),
        changes=(
            "The source predicts its methylation classes, which were partly drawn by clustering these profiles; we "
            "predict the pathological diagnosis instead, with the two clustering-defined medulloblastoma groups "
            "merged into their WHO entity and the 19 samples of diagnoses below 8 cases left out. We add the tissue "
            "material, age, sex and location compartment as inputs."
        ),
        fit="approximate",
        fit_reason=(
            "The profile is what such a lab measures, but clinicians use the array mainly to refine or correct the "
            "histology (the methylation class), not to reproduce it; the diagnoses follow WHO 2016, which WHO 2021 "
            "replaced; and the reference cohort holds selected samples of high tumour content, cleaner than routine "
            "cases."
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
        frame does not ship) plays no role. Not tested: the 10 diagnoses that one source sent alone, on a new centre,
        and a sample profiled on a later array.
        """,
    )
    accepted_check_warnings = {
        "splits_rows_never_tested": (
            "The 128 samples of the 10 diagnoses one tissue source sent alone train in two splits and sit out the "
            "third: with their source held out their diagnosis would have no training sample (Andrej, 2026-12-07, "
            "review issue 12)."
        ),
        "splits_class_missing": (
            "Each test set is a group of sources with their case mix, so not every diagnosis is tested in every set; "
            "every tested diagnosis has training samples from sources outside the set (Andrej, 2026-12-07, review "
            "issue 12)."
        ),
        "splits_dimensions_off_protocol": (
            "One repeat of three fixed source sets instead of 10 x 3: the sets are fixed, so a repeat would copy them "
            "(Andrej, 2026-12-07, review issue 12)."
        ),
        "groups_test_groups_few": (
            "A test set holds 17 or 18 of the 52 tissue sources: three sets are what keep every tested diagnosis in "
            "training (10 diagnoses come from one source), and each set still tests 884 or 885 samples (Andrej, "
            "2026-12-07, review issue 12)."
        ),
        "groups_largest_share_high": (
            "Heidelberg, the source's own centre, sent 776 of the 2,782 samples (28%); it is one real centre, held out "
            "whole in the second set, where 685 of its samples are tested (Andrej, 2026-12-07, review issue 12)."
        ),
        "task_stratify_high_cardinality": (
            "The diagnosis (74 values) is the stratification column the metadata names; the shipped splits are the "
            "three fixed source sets of `_make_splits`, which do not stratify, so the warning does not describe them "
            "(Andrej, 2026-12-07, review issue 12)."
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

        - Prediction point: a tumour sample, taken at surgery or biopsy, has been profiled on the 450k array, and the model gives its integrated WHO 2016 diagnosis from the beta values, the tissue material and the patient's age, sex and the tumour's location compartment, which the neuropathologist holds when the sample comes in; the histology and the centre's diagnosis do not enter.
        - Rows: 2,782 of the 2,801 samples of the reference set (the 19 of diagnoses below 8 cases are left out, see Target), one per patient ("n=2801 patients", overall design; "2,801 biologically independent samples", Extended Data Fig. 1). No two profiles are equal, and the closest pair correlates 0.951 (centred betas of 20,000 random probes), two normal cerebellum samples, so no tumour seems profiled twice. The GEO accession is an identifier and is not shipped. The validation set (GSE109379, 1,104 samples) is left out: its classes are the classifier's own calls, not a diagnosis.
        - Features: the 428,799 beta values (the methylated share at each CpG site, 0 to 1) as GEO ships them, processed per sample (minfi `preprocessIllumina`: background correction and scaling of each array's two colour channels to control probes, against the array itself or one fixed reference) and not corrected across samples. GEO's file holds exactly the paper's 428,799 probes: none is on the authors' four exclusion lists (3,965 cross-hybridising, 32,260 missing from the EPIC array, 7,998 near a SNP, 11,551 on the X or Y chromosome; mnp_training, `filter/`), and it has no SNP-genotyping or non-CpG probe. No value is missing, and no probe is constant or a copy of another. The detection p-value GEO ships next to each beta value is left out: a quality measure of the probe's signal, which the classifier does not read.
        - Material: Potential leak, kept on purpose: `material` (FFPE or frozen) is a feature, tied to the diagnosis (37 of the 74 diagnoses are FFPE only, 634 samples). The lab knows it when it profiles a sample, and the authors' classifier reads it too: it removes the material's effect from the values with a linear batch correction fitted on the training samples (mnp_training, `R/batchadjust.R`). Measured on the methylation classes before the re-target (2026-12-03), it added little: alone it lowers the log loss from the class shares' 4.19 to 4.04, and a random forest on the 10,000 probes of highest variance scores 0.728 without it and 0.731 with it (6 shipped splits). The betas carry it anyway (ROC AUC 0.976 from the betas, logistic regression, 3 folds), yet models do not read it as a class cue: in the 56 classes of both materials, samples of their class's rarer material score a log loss of 0.64 against 0.65 for the others (random forest without the column, 3 splits). Frozen samples score better than FFPE ones (0.54 against 0.82), and routine cases are mostly FFPE.
        - Clinical fields: `age` (years at operation), `sex` and `location` (the compartment, the first part of the case list's "Tumour Location": supratentorial 1,296, posterior fossa 828, spinal 131, mesenchyme 55, meningeal unspecified 31, peripheral nerve 12) come from Supplementary Table 2, joined on the Sentrix id; "not available" is a blank (age 298, sex 56, location 429 of the 2,782 rows). The neuropathologist holds all three when a sample comes in. Their blanks follow the source more than the diagnosis, but through the source some diagnoses: the age is blank for the 19 commercial normal-tissue samples (BioChain: 12 of the 13 normal cortex, 7 of the 8 normal cerebellum) and for 25% to 38% of glioblastoma IDH-wildtype, pineoblastoma and diffuse midline glioma (mostly from Burdenko, Moscow); the location is blank for every one of the 38 samples of the NOA trial cohort (anaplastic gliomas) and for 43% of the anaplastic oligodendrogliomas. Measured with and without the columns and with their blanks alone in the review (issue 8 and the blank issue that follows it).
        - Centre: `centre` is the case list's `Tissue source` (spaces normalised), the centre, trial or registry that sent the case: 52 in the kept rows, Heidelberg 776 of them, 10 diagnoses (128 samples, four of the seven normal tissues among them) from one source only, 25 with 80% or more from one. It is the group column of the split (review issue 12) and never a feature: a new centre's sample carries no source the model has seen. The source shows in the profile within a diagnosis (splits comment).
        - Outdated (record marker `Outdated`, SEL-18; review issue 10): the diagnoses follow WHO 2016; WHO 2021 (CNS5) replaced it, renamed several entities and defines some types by their methylation profile, so a lab today reports other names for part of these tumours. The case list cannot be mapped to WHO 2021 without a new review of each case, so the labels stay as recorded and the era is a note.
        - Diagnosis families: `FAMILY` maps each shipped diagnosis to its WHO 2016 chapter (17 families: the pituitary adenomas by the WHO classification of endocrine tumours, the three tumours outside both by organ, the 7 normal tissues as one), for a family-level secondary score (review issue 2); it does not ship yet, as the frame holds a scoring column only when the metric reads it.
        - Target: `diagnosis`, the case list's "Pathological Diagnosis (WHO 2016)", the integrated diagnosis of the histology and the molecular markers WHO 2016 names (IDH mutation, 1p/19q codeletion, H3 K27M, RELA fusion, WNT or SHH activation, C19MC). 2,492 of the 2,801 cases had a central neuropathology review (Heidelberg 2,022, Bonn 223, Duesseldorf 145, Muenster 102), 290 a local one and 19 none (commercial samples). Spaces are normalised (the file pads some names), and five diagnoses are written as another (`MERGED`): the provisional medulloblastoma groups 3 (77) and 4 (138) as WHO's entity "medulloblastoma, non-WNT/non-SHH", as the groups have no definition outside molecular profiling; "low tumour cell content glioblastoma, IDH wildtype with high inflammatory cell infiltration" (24) as glioblastoma, IDH-wildtype, its diagnosis, since the rest describes the sample; tanycytic ependymoma (1) as ependymoma, a variant WHO lists under it; and one fetal normal pituitary as normal pituitary anterior lobe. The 10 diagnoses that then have fewer than 8 cases (19 samples: anaplastic meningioma 5, anaplastic astrocytoma IDH-wildtype 3, paediatric diffuse astrocytoma 3, anaplastic ganglioglioma 2, six with one) are left out (`MIN_CASES`, the source's own minimum per class). 74 diagnoses remain, 7 of them normal tissues (72 samples); glioblastoma, IDH-wildtype is the largest (391).
        - Label origin: the source's own target, the methylation class, is not used. The classes were drawn by unsupervised clustering of these same profiles ("All histopathological entities and variants were analysed by unsupervised clustering ... This iterative process led to the designation of 82 CNS tumour classes", Capper et al. 2018), and only 29 of the 82 tumour classes equal one WHO entity; a model would partly recover the clustering that made the labels (SEL-4). The diagnosis comes from the pathologists' review, not from the clustering: 30 of the 74 diagnoses span two or more methylation classes (glioblastoma, IDH-wildtype 15), and cases diagnosed as ganglioglioma, pilocytic astrocytoma or pleomorphic xanthoastrocytoma sit in the methylation class of reactive tissue, so the diagnosis was not rewritten to the class. The molecularly defined diagnoses (H3 K27M 78, RELA fusion 70, WNT 39, C19MC 43) match one methylation class each; the case list does not say whether their marker was tested apart from the array, but either way the label is a fact about the tumour, not a cluster.
        - Small classes: 19 diagnoses have 10 or fewer samples (166 rows), the smallest 8, so a test fold holds 2 or 3 of them.
        - Note: on the methylation classes, before the re-target, a logistic regression on the 2,000 probes of highest variance reached a macro ROC AUC of 1.000 and a log loss of 0.11 (LightGBM 0.48, random forest 0.80, class shares 4.19); the diagnosis is harder by construction, as 30 diagnoses span several methylation classes and histology separates some tumours the profile does not (the README's probe gives the scores on the diagnosis).
        - Note (measured on the methylation classes, before the re-target): the arrays were hybridised in batches of 1 to 12 samples per chip (691 chips, the first part of the Sentrix id in the file names), and a class's samples often share one: 59% of the samples have a same-class chip-mate (34% of chip-mates share the class, 2% by chance), while a new patient's sample comes on a new chip. The batch shows weakly: same-class pairs correlate 0.697 on one chip and 0.656 across chips, and in the shipped splits a test sample with a same-class chip-mate in training scores a log loss of 0.97 against 1.00 without one (mean over 81 classes, lower in 58% of them; random forest on the 10,000 probes of highest variance, 3 splits). Holding out whole chips raises the log loss from 0.73 to 0.83 on the classes still in training (6 splits each), mostly because a class's samples leave training together, and leaves 9 to 29 test samples of an absent class in 4 of 6 splits. The shipped split holds out whole tissue sources, which hold out the chip-mates of most chips with them; the chip is not shipped.
        - Note: 35 arrays of this set are also in GSE140686, the reference of the sarcoma classifier (`sarcoma_methylation_classification`), matched by chip and position: schwannoma 10, melanoma 8, solitary fibrous tumour 7, chordoma 7, Ewing sarcoma 3. They stay here; the two tasks are distinct (CNS diagnoses against the sarcoma classes). They are 35 of the 40 arrays `sarcoma_methylation_classification` shares with the Capper series: the other 5 come from the validation set GSE109379, which this dataset leaves out. Both datasets keep their shared arrays; no array repeats within either one. The shared samples are GSM2403937, GSM2403951, GSM2403953, GSM2403955, GSM2403956, GSM2403957, GSM2403958, GSM2403960, GSM2403961, GSM2403962, GSM2404018, GSM2404240, GSM2404242, GSM2404250, GSM2404254, GSM2404430, GSM2404433, GSM2404434, GSM2404472, GSM2404538, GSM2404566, GSM2404610, GSM2404651, GSM2404732, GSM2404852, GSM2405070, GSM2405126, GSM2405127, GSM2405128, GSM2405183, GSM2405218, GSM2405304, GSM2405314, GSM2405370 and GSM2405632 (`SHARED_WITH_SARCOMA_METHYLATION`).
        - Note on fit: the reference cohort holds selected samples of 70% tumour content or more, re-reviewed, in diagnoses of 8 or more cases (marked `Selection Bias`); and the slide, which the pathologist has, is not in the data. In the source's prospective series the classifier gave no class to 127 of 1,104 cases and disagreed with the pathologist for 139 (Results, "Clinical implementation"). Scores here therefore overstate the performance on routine cases. The diagnoses follow WHO 2016; WHO 2021 (CNS5) has since renamed several entities and defines some by their methylation profile.
        - Note: the IDATs (`GSE90496_RAW.tar`, 23 GB) are not downloaded; the beta file is their per-sample processing, so no step over all samples has to be undone.
    """
    splits_comment = """
        Tissue sources held out (curator decision of 2026-12-07, review issue 12, b): one repeat of three splits. The test side of each split is a set of tissue sources (the case list's centres, trials and registries, 52 in the kept rows, `CENTRE_SETS`), with 885, 884 and 885 tested samples (55, 64 and 54 of the 74 diagnoses); every other source trains (1,869, 1,798 and 1,897 samples). The sets were searched so that every diagnosis tested in a set keeps training samples from a source outside it; Heidelberg (776 samples, 685 of them tested) is in the second set. The 128 samples of the 10 diagnoses one source sent alone are never tested: while their source is held out they sit the split out, and they train in the other two (accepted `splits_rows_never_tested`).

        Why: the source goes with the diagnosis (the source alone predicts it at 30% accuracy against 14% from the shares) and shows in the profile: within one diagnosis, a logistic regression on 10,000 random probes tells one source's samples from the others' at a median ROC AUC of 0.90 against 0.48 with the labels permuted (0.84 within FFPE and 0.79 within frozen samples alone). Models use it: on the same 2,654 samples, the logistic regression scores log loss 0.81 and 77% accuracy with their source set held out, against 0.37 and 88% under random folds; with a source's training samples removed, its test samples score 0.75 against 0.37 when as many samples per diagnosis leave from other sources. A plain split grouped by source would lose diagnoses from training (10 come from one source only) and give folds of very different size, as Heidelberg is one group.

        Not tested: the 10 single-source diagnoses on a new centre. One repeat of three fixed splits instead of SPLIT-33's 10 x 3: the sets are fixed, so a repeat would copy them (accepted `splits_dimensions_off_protocol`). The array chip sits inside the source for most chips, so the split holds out chip-mates too. Protocol: a model scores each test sample on its own; rebalancing a test fold's predicted probabilities to the training class shares uses the test block as a whole (log loss 0.117 to 0.108 on the methylation classes under random folds, measured by the task gamer), which a deployed classifier that types one sample at a time does not have, and a method that does this is called out (LEAK-9).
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
            (in three fixed sets, `CENTRE_SETS`); each sample is scored, as a sample is diagnosed alone.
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
            "concordance of its calls with the pathologists' diagnoses."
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
        # 5a. The age, sex and location compartment the neuropathologist holds (review issue 8), blanks as missing.
        for name, values in clinical(raw["cases"], annotation["sentrix"]).items():
            df[name] = values.to_numpy()
        # 5b. The tissue source, the group the split holds out (review issue 12); never a feature.
        df["centre"] = tissue_source(raw["cases"], annotation["sentrix"]).to_numpy()
        # 5. Diagnoses below the source's minimum of 8 cases leave (19 samples in 10 diagnoses).
        counts = df[self.target].map(df[self.target].value_counts())
        df = df.loc[counts >= MIN_CASES].reset_index(drop=True)
        assert set(df[self.target]) == {dx for members in FAMILY.values() for dx in members}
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
        single = np.isin(diagnosis, centres_per_dx.index[centres_per_dx == 1])
        assert (centres_per_dx == 1).sum() == 10, "the single-source diagnoses changed"
        assert single.sum() == 128, single.sum()
        folds = {}
        for k, centres in CENTRE_SETS.items():
            held = np.isin(centre, centres)
            # A held-out source's samples of a single-source diagnosis sit this split out: no training sample.
            train, test = np.flatnonzero(~held), np.flatnonzero(held & ~single)
            assert not set(centre[train]) & set(centre[test]), f"set {k}: a source on both sides"
            assert set(diagnosis[test]) <= set(diagnosis[train]), f"set {k}: a tested diagnosis has no training sample"
            assert len(test) >= MIN_TEST_SAMPLES, f"set {k}: {len(test)} tested samples"
            folds[k] = (train.tolist(), test.tolist())
        return SplitPlan(splits={0: folds})

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["material", "sex", "location", "centre"])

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
