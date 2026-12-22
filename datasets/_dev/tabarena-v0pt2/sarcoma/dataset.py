"""Curated dataset definition for `sarcoma` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from data_foundry.definition import AbstractCuratedDataset, Decision, Metric, Source, TaskSummary, TimeBasis

OMICS = {"exp": "mRNA", "methy": "Methy", "mirna": "miRNA"}
"""The omic files of the benchmark (features x samples) and the prefix their columns get."""

REVIEWED_HISTOLOGY = {
    "STLMS": "Leiomyosarcoma",  # soft tissue
    "ULMS": "Leiomyosarcoma",  # uterine
    "DDLPS": "Dedifferentiated liposarcoma",
    # one spectrum of disease in the TCGA study and one class of the methylation classifier (Koelsche et al. 2021)
    "UPS": "Undifferentiated pleomorphic sarcoma or myxofibrosarcoma",
    "MFS": "Undifferentiated pleomorphic sarcoma or myxofibrosarcoma",
    "SS": "Synovial sarcoma",
    "MPNST": None,  # 5 patients: below 10, dropped
}
"""The reviewed types of the TCGA sarcoma study (`short_histo`), mapped to the target; None drops the type."""


def primary_tumour_profiles(raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """One row per patient with a primary-tumour sample in all three omics; the omic blocks side by side.

    The sample names are TCGA barcodes cut to the sample type (`TCGA.3B.A9HI.01`); type 01 is the primary tumour.
    """
    blocks = []
    for file, prefix in OMICS.items():
        omic = raw[file]
        primary = [c for c in omic.columns if c.split(".")[3] == "01"]
        block = omic[primary].T
        block.index = [c[:12] for c in primary]  # the patient barcode, `TCGA.3B.A9HI`
        assert block.index.is_unique, file
        block.columns = [f"{prefix}_{c}" for c in block.columns]
        blocks.append(block)
    patients = sorted(set.intersection(*(set(b.index) for b in blocks)))
    return pd.concat([b.loc[patients] for b in blocks], axis=1)


def reviewed_types(master: pd.DataFrame) -> pd.Series:
    """The expert-reviewed type (`short_histo`) of each patient of the TCGA study, indexed like the omic rows."""
    assert (master["TCGA_barcode"].str[13:15] == "01").all()
    types = pd.Series(
        master["short_histo"].to_numpy(),
        index=master["TCGA_barcode"].str[:12].str.replace("-", ".", regex=False).to_numpy(),
    )
    assert types.index.is_unique
    return types


def submitted_types(clinical: pd.DataFrame) -> pd.Series:
    """The submitted histological type of each patient's primary tumour (the clinical file), indexed like the rows."""
    primary = clinical[clinical["sampleID"].str[13:15] == "01"]
    patients = primary["sampleID"].str[:12].str.replace("-", ".", regex=False)
    types = pd.Series(primary["histological_type"].to_numpy(), index=patients.to_numpy())
    assert types.index.is_unique
    return types


class Sarcoma(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Which type of soft-tissue sarcoma is this tumour, judged from its molecular profiles?",
        use_case=(
            "A sarcoma reference centre types its own new patients' tumours from their methylation or expression "
            "profiles, to support or check a hard diagnosis; the DNA-methylation sarcoma classifier of Koelsche et "
            "al. (2021) offers such typing as a diagnostic service. The first version of TabPFN-Wide benchmarked this "
            "cohort."
        ),
        row=(
            "The primary tumour of one patient of the TCGA sarcoma study whose type expert pathologists confirmed "
            "(201 patients; period not stated)."
        ),
        predicted=(
            "The reviewed histological type: leiomyosarcoma (40%), undifferentiated pleomorphic sarcoma or "
            "myxofibrosarcoma (one class, 30%), dedifferentiated liposarcoma (25%) or synovial sarcoma (5%)."
        ),
        known="25,910 measurements of the tumour: gene expression, DNA methylation and microRNA expression.",
        split=(
            "Random patients, so the test data stands for a reference centre's new patients from its own referral "
            "stream; one centre gives half the rows and most dedifferentiated liposarcomas, so the scores read better "
            "than for a classifier used at another centre."
        ),
        changes=(
            "The source is a clustering benchmark without a label; we add the expert-reviewed type of the TCGA study "
            "instead of the submitted diagnosis, merge the two leiomyosarcoma sites and, as the study does, "
            "undifferentiated pleomorphic sarcoma with myxofibrosarcoma, and drop the 5 nerve-sheath tumours and the "
            "array's genotype probes."
        ),
        fit="approximate",
        fit_reason=(
            "Four expert-confirmed types, profiled on three omics, stand in for a classifier that faces every "
            "referred sarcoma: the review left out uncertain cases and rarer types, a lab mostly has one methylation "
            "array, and the tumour site, known before profiling, is withheld. The source's preprocessing over all "
            "patients is a weak potential leak kept on purpose (curation notes), not a reason for the fit."
        ),
    )

    # Dataset
    unique_name = "sarcoma"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            # the preprocessed TCGA benchmark of the Shamir lab (Tel Aviv University); the measurements are TCGA's
            platform="Other",
            url="https://acgt.cs.tau.ac.il/multi_omic_benchmark/download.html",
            license="TCGA open-access data (NCI GDC open tier); the benchmark page's footer reads 'All rights reserved'; "
            "the reviewed histology is a supplement of the TCGA publication on the GDC",
            year="2018",
            bibtex="""
                @article{rappoport2018multi,
                  title={Multi-omic and multi-view clustering algorithms: review and cancer benchmark},
                  author={Rappoport, Nimrod and Shamir, Ron},
                  journal={Nucleic Acids Research},
                  volume={46},
                  number={20},
                  pages={10546--10562},
                  year={2018},
                  doi={10.1093/nar/gky889}
                }
                @article{tcga2017sarcoma,
                  title={Comprehensive and Integrated Genomic Characterization of Adult Soft Tissue Sarcomas},
                  author={{Cancer Genome Atlas Research Network}},
                  journal={Cell},
                  volume={171},
                  number={4},
                  pages={950--965.e28},
                  year={2017},
                  doi={10.1016/j.cell.2017.10.014}
                }
            """,
        ),
    )
    download_description = """
        We download the preprocessed TCGA sarcoma omics and the clinical data of Rappoport & Shamir (2018) from the
        benchmark page https://acgt.cs.tau.ac.il/multi_omic_benchmark/download.html (files dated 16 July 2018;
        md5 sarcoma.zip caa80f17838be76ad658a1d9581f688f, clinical.zip bf06f12bdc4244f0f5c50a78f88a5589), and the
        expert-reviewed histology of the TCGA sarcoma study (Cell 2017), `SARC_Master_Patient_Table.xlsx` from its
        GDC publication page https://gdc.cancer.gov/about-data/publications/sarc_2017 (GDC file
        20cb9a7c-28a9-49ff-9e7d-8e7af0c722d9, md5 42146699371fd1582f8f04c05a03f8f5).

        mkdir -p local-data-warehouse/sarcoma && cd local-data-warehouse/sarcoma
        wget https://acgt.cs.tau.ac.il/multi_omic_benchmark/data/sarcoma.zip
        wget https://acgt.cs.tau.ac.il/multi_omic_benchmark/data/clinical.zip
        unzip sarcoma.zip exp methy mirna && unzip clinical.zip clinical/sarcoma && rm sarcoma.zip clinical.zip
        wget -O SARC_Master_Patient_Table.xlsx https://api.gdc.cancer.gov/data/20cb9a7c-28a9-49ff-9e7d-8e7af0c722d9
    """
    curation_comments = """
        We start with the sarcoma files of the multi-omic cancer benchmark of Rappoport & Shamir (2018): gene expression (`exp`), DNA methylation (`methy`, 450k array) and miRNA expression (`mirna`), plus the clinical file `clinical/sarcoma`. The label comes from the master patient table of the TCGA sarcoma study (`SARC_Master_Patient_Table.xlsx`, GDC publication page).

        - Prediction point: a primary soft-tissue sarcoma has been profiled on the three platforms, and the model assigns its histological type from these profiles; no clinical column enters.
        - Task: multiclass classification of the histological type, benchmarked on this cohort by the first version of TabPFN-Wide (Kolberg et al. 2025, arXiv 2510.06162v1, Sec. 5.1, Table 1, Tables A2-A3; 259 patients, label not stated), whose latest version uses the cohort only for attention analysis; typing sarcomas from molecular profiles is a diagnostic practice (Koelsche et al. 2021). The source is a clustering benchmark without a target.
        - Label: the reviewed type (`short_histo`) instead of the clinical file's submitted `histological_type`. The TCGA study confirmed 206 sarcomas by expert pathology review, excluded the others (QC failures, non-sarcomas, uncertain types) and reclassified 20 (decision table). For dedifferentiated liposarcoma the review also required a 12q15 copy-number gain in the study's own data (Cell 2017, Methods), and all 8 relabels into or out of that class follow it. The copy number is not shipped.
        - Rows: the primary tumours (TCGA sample type 01) of the 257 patients with all three omics, restricted to the 206 reviewed patients, one row per patient; the barcode is not a feature. We drop the 5 MPNST (fewer than 10), which leaves 201 rows.
        - Target: four classes, leiomyosarcoma 80, undifferentiated pleomorphic sarcoma or myxofibrosarcoma 61 (44 + 17), dedifferentiated liposarcoma 50 and synovial sarcoma 10 (3-4 per test fold). Soft-tissue and uterine leiomyosarcoma are one type, as in the clinical file: whether the tumour sits in the uterus is known before profiling, so nobody predicts it.
        - Undifferentiated pleomorphic sarcoma (UPS) and myxofibrosarcoma (MFS) are one class (Lennart, 2026-10-22): the TCGA study that supplies the label finds "MFS and UPS to be largely indistinguishable across multiple platforms" and analyses them "as a single spectrum of disease", and the DNA-methylation classifier used in diagnostics has one class for both (Koelsche et al. 2021), so the lab that types from molecular profiles acts on one class. Pathologists tell them apart from the slide, which this table does not hold. Kept apart, the pair barely separated (ROC AUC 0.60-0.66 within the pair, three runs); a random forest predicted MFS for none of the 51 MFS test rows (17 patients over three repeats); the pair, 30% of the rows, carried 51.5% of its log loss, and the merge lowers that log loss from 0.650 to 0.461.
        - Features: the three omic blocks side by side, each column prefixed with its omic (`mRNA_`, `Methy_`, `miRNA_`), with the gene names as the source wrote them through R's `make.names` and the values as shipped (mRNA and miRNA normalised per sample). We drop the 61 `Methy_rs*` columns, the array's SNP genotyping probes: the patient's germline genotype, not methylation, with no class signal (best one-vs-rest ROC AUC 0.77 among 244 tests, 61 probes by four classes). We drop the columns that are constant over the 201 rows and those that copy an earlier column (decision table).
        - Potential leak, kept on purpose: the benchmark's preprocessing ran over all 269 samples of the cohort (261 primary tumours, 4 normal tissues, 3 recurrences, 1 metastasis), test rows included: it removed patients and features with over 20% missing values, imputed the rest by k-nearest neighbours on every omic, and kept the 5,000 methylation probes of highest variance (Rappoport & Shamir 2018, Suppl. File 1). None of the three steps uses the label. The source's steps were not re-run; a step of the same kind fitted on training and test rows, a scaler, moves a logistic regression's log loss over the 60 shipped splits by 0.0001 (0.2958 against 0.2959 fitted on training rows only). The imputed values leave no footprint in the number format, so their share is unknown. Accepted with this measurement (Andrej, 2026-12-12; kept since Lennart, 2026-10-19).
        - Split: IID over patients, one row each, since a sarcoma reference centre types the tumours of its own new patients (splits comment; kept over a split by institution, Lennart, 2026-10-22, and Andrej, 2026-12-12). Memorial Sloan Kettering (MSK, site codes DX and IS) gives 103 of the 201 rows; the 31 site codes are 29 institutions. Held out as institution folds (MSK one fold, the other 28 institutions in two stratified group folds, 10 seeds), the log loss rises by +0.09 for a random forest and +0.15 for a logistic regression against random test folds of the same size, of which +0.03 and +0.06 remain against random folds with the same size and class counts: most of the cost is the class mix a centre with other referrals sees, the rest the site recognised. MSK holds 40 of the 50 dedifferentiated liposarcomas, shows within them at ROC AUC 0.69 to 0.73 (MSK against the rest, 0.65 for the 95th percentile of shuffled labels), and adds +0.03 (forest) to +0.06 (logistic) log loss beyond the class mix when institutions are held out; the record carries the marker `Class-dependent Recording` for it.
        - Split by entry into TCGA, checked and not taken (2026-11-12): the programme is closed (the GDC lists the cohort's 261 cases, none added after the study that supplies the label), so no later wave exists to hold out. The TCGA batch (aliquot plate) is recoverable from the GDC API, not from our rows, whose barcodes are trimmed to the sample; the rows' plates are 15 shipment batches of 3 to 8 sites each (DX on all 15), and holding plates out costs nothing (random forest log loss 0.496 against 0.511 for matched random folds, logistic regression 0.342 against 0.351). The one date per case, the year of diagnosis (257 of 261 cases, 199 of the 201 rows, 1994 to 2013, 169 of them 2009 or later), dates the patient, not the case's entry.
        - Note: the generated-data probe flags rule leaves of two classes: `mRNA_MDM2.4193` alone separates dedifferentiated liposarcoma (ROC AUC 1.000), since MDM2 sits on the 12q15 amplicon the review required, and `mRNA_TLE1.7088` alone separates synovial sarcoma, the standard stain for that diagnosis. Unlike coad's copy-number block, the defining measurements (the 12q15 copy number, the SS18-SSX fusion) are not shipped, a lab measures MDM2 and TLE1 at typing anyway, and the rest of the profile carries the task: over the 60 shipped splits a logistic regression's log loss is 0.296 with all features, 0.302 without the 12q13-15 genes and TLE1, and 0.306 also without every feature that alone separates either class at one-vs-rest ROC AUC 0.90 or more (LightGBM 0.337, 0.457 and 0.589). The label is no cross-check of a diagnosis read from the same profile, as in `tcga_lung_histology`: a separate central expert review set it and reclassified 20 submitted diagnoses. So the columns stay (SEL-5).
        - Not read: the benchmark's `survival` file, the patients' follow-up after diagnosis.
    """
    split_leaf = "L-EXP.random"
    time_basis = TimeBasis(
        "Timeless",
        """
        the histological type of a profiled primary tumour does not change once it is assigned.
        It cannot test profiles from other platforms or laboratories.
        """,
    )
    splits_comment = """
        IID over patients, stratified on the type: each patient is one row, and a sarcoma reference centre types the tumours of its own new patients. Memorial Sloan Kettering (site codes DX and IS) gives 103 of the 201 rows and 40 of the 50 dedifferentiated liposarcomas; the 31 site codes are 29 institutions. Institution folds (MSK one fold, the other 28 institutions in two stratified group folds, 10 seeds) raise the log loss from 0.474 to 0.562 for a random forest (500 trees) and from 0.307 to 0.456 for a logistic regression against random test folds of the same size (+0.09, +0.15), and by +0.03 and +0.06 against random folds with the same size and class counts: most of the cost is the class mix a centre with other referrals sees, a small part the site recognised (within dedifferentiated liposarcomas MSK against the rest: ROC AUC 0.69-0.73, against 0.65 for the 95th percentile of shuffled labels). The scores read better than for a classifier used at another centre.
    """

    # Task
    target = "histological_type"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "The source (Rappoport & Shamir 2018) is a clustering benchmark without a label, and the TCGA "
            "study (Cell 2017) defines no prediction metric. TabPFN-Wide (Kolberg et al. 2025, arXiv "
            "2510.06162) benchmarked SARC in its first version (AUROC 0.954, with AUPRC and accuracy; 259 "
            "patients, label not stated; Sec. 5.1, Table 1, Tables A2-A3), and its latest version says SARC "
            "'is only used for attention analysis' (Table 1 caption). The first version's task is not this "
            "reviewed four-type label, so no metric is defined for this task."
        ),
    )

    def _load_raw(self, raw_dir: Path) -> dict[str, pd.DataFrame]:
        raw = {file: pd.read_csv(raw_dir / file, sep=" ", index_col=0) for file in OMICS}
        raw["master"] = pd.read_excel(
            raw_dir / "SARC_Master_Patient_Table.xlsx", sheet_name=0, usecols=["TCGA_barcode", "short_histo"]
        )
        raw["clinical"] = pd.read_csv(
            raw_dir / "clinical" / "sarcoma", sep="\t", usecols=["sampleID", "histological_type"]
        )
        return raw

    def _clean(self, raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
        # 1. Primary tumours of the patients with all three omics (257), the omic blocks side by side.
        df = primary_tumour_profiles(raw)
        # 2. The target: the reviewed type of the TCGA study; patients outside its 206 and the 5 MPNST are dropped.
        types = reviewed_types(raw["master"]).reindex(df.index)
        unknown = set(types.dropna()) - set(REVIEWED_HISTOLOGY)
        assert not unknown, f"reviewed types without a mapping: {unknown}"
        df[self.target] = types.map(REVIEWED_HISTOLOGY).to_numpy()
        df = df[df[self.target].notna()]
        # 3. Drop the array's SNP genotyping probes (`Methy_rs*`, a germline genotype, not methylation).
        df = df.drop(columns=[c for c in df.columns if c.startswith("Methy_rs")])
        # 4. Drop the feature columns that are constant over these rows, then those that copy an earlier column.
        features = df.drop(columns=[self.target])
        constant = features.columns[features.nunique() <= 1]
        features = features.drop(columns=constant)
        duplicated = features.columns[features.T.duplicated(keep="first").to_numpy()]
        return df.drop(columns=[*constant, *duplicated])

    def _decisions(self, raw: dict[str, pd.DataFrame], df: pd.DataFrame) -> list[Decision]:
        patients = primary_tumour_profiles(raw).index
        reviewed = reviewed_types(raw["master"]).reindex(patients)
        table = (
            pd.DataFrame(
                {
                    "submitted (clinical file)": submitted_types(raw["clinical"]).reindex(patients).fillna("(none)"),
                    "reviewed (TCGA 2017)": reviewed.fillna("not in the reviewed 206"),
                    "shipped as": reviewed.map(REVIEWED_HISTOLOGY).fillna("(dropped)"),
                }
            )
            .value_counts()
            .rename("patients")
            .reset_index()
        )
        n_source = sum(raw[file].shape[0] for file in OMICS)
        n_snp = sum(str(probe).startswith("rs") for probe in raw["methy"].index)
        n_kept = df.shape[1] - 1
        columns = pd.DataFrame(
            {"columns": [n_source, n_snp, n_source - n_snp - n_kept, n_kept]},
            index=pd.Index(
                [
                    "omic features in the source files",
                    "SNP genotyping probes (`Methy_rs*`), dropped",
                    "constant or duplicated, dropped",
                    "features kept",
                ],
                name="step",
            ),
        )
        return [
            Decision(
                title="Target: the type confirmed by TCGA's expert pathology review",
                why=(
                    "The clinical file holds the submitted diagnosis. The TCGA sarcoma study confirmed 206 cases by "
                    "expert review, excluded the others (QC failures, non-sarcomas, uncertain types) and reclassified "
                    "20. The table pairs the two labels for the 257 patients with all three omics; the shipped type "
                    "merges the two leiomyosarcoma sites and, as the study does, UPS with MFS, and drops MPNST."
                ),
                evidence=table,
            ),
            Decision(
                title="Genotype probes, constant and duplicated columns are dropped",
                why=(
                    "The `rs` probes of the methylation array measure the patient's germline genotype, not the tumour's "
                    "methylation, and carry no class signal. Zero-only genes and miRNAs carry nothing, and an exact "
                    "copy of a column adds nothing."
                ),
                evidence=columns,
            ),
        ]
