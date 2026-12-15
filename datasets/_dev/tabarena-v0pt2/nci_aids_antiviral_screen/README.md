---
report_format: data-foundry-report-v2
unique_name: nci_aids_antiviral_screen
container_format: 2
checksum: v2:7d1c5b23202f7d66556164cc4f62ba147a7f31d5fdf0c3e9d3241a6659380e1f
build:
  uuid: 01a27284-546c-7e14-bc05-5b4a36611a50
  checksum: v2:7d1c5b23202f7d66556164cc4f62ba147a7f31d5fdf0c3e9d3241a6659380e1f
  built_at: '2026-12-14T03:06:48+00:00'
  path: nci_aids_antiviral_screen/01a27284-546c-7e14-bc05-5b4a36611a50
  data_foundry_version: 0.0.5
  git_sha: 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8
  libraries:
    python: 3.12.3
    pandas: 2.3.3
    numpy: 2.1.3
    pyarrow: 20.0.0
    scikit-learn: 1.7.2
    polars: 1.41.1
build_stale: false
data:
  n_rows: 41140
  n_features: 1
  dtypes:
    category: 1
    string: 2
  n_test_dataset_rows: null
task:
  target: active_in_screen
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: context
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: active_in_screen
  time_on: null
  group_on: scaffold
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 20774
    test_groups_per_fold:
      min: 6887
      max: 6953
  special_features:
    SMILES: smiles, one column; encoding required; recommended encoding rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Grouped splits on the Bemis-Murcko scaffold of the compound (its structure
    without common salts and solvents): all compounds of one series stay on one side,
    so a model predicts compounds of a series it has not seen; compounds without a
    ring are held out one by one. The bare benzene ring (5.1% of the compounds) is
    one group, below the tenth of the compounds above which a scaffold counts as no
    series. Compounds with similar but not identical scaffolds can be on both sides.


    The split still leaves the test compounds close to the training ones: 78.1% of
    the test compounds of repeat 0 have a training compound above Tanimoto 0.4 (87.7%
    of the actives), the median nearest is 0.517, and 15.5% have one at 0.7 or more
    (Morgan radius 2, 2,048 bits, on the structure without its salts). Lo-Hi (Steshin
    2023, arXiv 2310.06399, Sec. 5.2) measured the same on MoleculeNet''s cut of this
    screen, "56% of HIV test molecules have a train neighbor with a Tanimoto similarity
    > 0.4", and concludes it is unsuitable for hit identification. So the scores stand
    for a compound of a series that has not been tested; finding a chemical class
    nobody has seen is a harder task than this split measures.


    Potential leak, kept on purpose: the NSC number counts the compounds in the order
    they were registered, so neighbouring numbers are usually analogs submitted together.
    For two consecutive NSC numbers P(the next compound is active | this one is active)
    is 0.343 against a base rate of 0.034, and still 0.283 when the two sit in different
    scaffold groups; 81.9% of the test compounds of repeat 0 have a training compound
    within 5 NSC numbers, 7.5% one that is also a close analog (10.0% of the actives).
    The batch stays out of the group key because the NSC number is not shipped (the
    one feature column is the structure), so no model can recognise a submission batch;
    the only channel is structural resemblance, which the series grouping already
    holds out. Holding the batches out as well (the series key plus every pair of
    consecutive NSC numbers that is also a close analog) moves ROC AUC from 0.802
    to 0.800, inside the 0.012 to 0.025 standard deviation over the folds (untuned
    LightGBM on the recommended encoding over the nine splits, 2026-11-02); a looser
    batch key (NSC numbers within 2 at Tanimoto 0.5 or more) gives 0.787 with a fold
    spread of 0.020, and makes the folds uneven (11,547 to 17,917 test compounds).
    sarcoma discloses its tissue source site the same way instead of grouping on it.
    Revisit if a release ships the NSC number or another submission key as a column.


    Split by registration order, measured and not taken (Andrej, 2026-11-11): the
    NSC number is the NCI''s registration order, so it looked like a time index for
    a screening use case. It is not the order compounds entered the screen: the numbers
    run from 48 to 706,805 and about a quarter of the compounds sit below 609,000,
    registered into the repository long before the screen began, and no public table
    maps NSC numbers to dates. Four windows from the highest numbers down, each trained
    on every lower number (training sides 50.0%, 62.5%, 75.0% and 87.5%; 184 to 257
    actives each), against the same test compounds drawn scaffold-disjoint and at
    random from all other numbers; untuned LightGBM and random forest on the recommended
    encoding, ROC AUC for confirmed active (CA or CM) against inactive, means over
    the four windows:


    | Scheme | ROC AUC, LightGBM / RF | Close training analog | Test scaffold in training
    |

    |---|---|---|---|

    | By registration order | 0.749 / 0.774 | 8.4% | 32.5% |

    | Scaffold-disjoint | 0.717 / 0.739 | 4.3% | 0 |

    | Random | 0.762 / 0.770 | 9.8% | 34.9% |

    | The shipped scaffold folds | 0.786 / 0.796 | 15.4% | 0 |


    A forward split on this order leaves a third of the test compounds a training
    compound of their own series and scores close to a random split, so it would follow
    an order the screen never ran in while holding out less than the series grouping
    does; the newest window cannot be compared at all, since nothing is registered
    after it. The record''s `Time:` fact was corrected to `Inferred` at the same time,
    since an order survives and no calendar.'
  n_train:
    min: 25892
    max: 28565
  n_test:
    min: 12575
    max: 15248
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted: {}
decisions:
- From the screen's conclusions to the shipped compounds
- The two active conclusions are merged
- Compounds concluded both active and inactive are dropped
---

# nci_aids_antiviral_screen

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `active_in_screen`, scored with `roc_auc` on grouped splits by `scaffold`. 41,140 rows and 1 features. Source: GOV Website (2004).

Built as `01a27284-546c-7e14-bc05-5b4a36611a50` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Does a compound protect human cells from HIV in the US National Cancer Institute's antiviral screen, judged from its structure alone?

**Use case.** For example, a medicinal chemistry team ranks compounds it has not tested by their predicted anti-HIV activity and decides which to send to a cell-based antiviral screen such as the NCI's.

**One row.** One compound of the NCI's AIDS antiviral screen with a public structure and the screen's conclusion (May 2004 release): 41,140 compounds, salt forms of one compound counted once, without the compounds the screen concluded both active and inactive.

**Predicted.** Whether the screen concluded the compound active, read by trained staff from its dose-response curves in infected cells: active (3.4%, the confirmed active and confirmed moderately active of the source merged) or inactive (96.6%).

**Known at prediction time.** The compound's two-dimensional structure as tested, counter-ions included, without stereochemistry (the source has none), as a SMILES string that the benchmark encodes. Nothing measured in the screen.

**What the test data stands for.** Whole chemical series are held out: compounds that share a ring skeleton stay on one side, so a test compound belongs to a series the model has not seen. Compounds without a ring are held out one by one.

**Our changes to the source.** We merge the screen's two active conclusions into one active class, as every published task on this file does; join the conclusions to the structures by the NCI's compound number; read the structure file's charge code 4 as the +1 it means; drop structures RDKit cannot read and the stereochemistry the source did not draw; keep one row per compound, salt forms merged; and split by series.

> **Use case fit: direct (the rows, features and split mirror the use case).** The structure is known before a compound is screened, the label is the screen's own conclusion, and a held-out series stands for a series not yet tested: 15.5% of the test compounds have a close analog in training (Tanimoto 0.7 or more), against 32.0% under a random split. Compounds submitted together (consecutive NSC numbers) are not held out, a dependency kept on purpose that the splits comment measures.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/nci_aids_antiviral_screen.md`](../../../../curation/records/nci_aids_antiviral_screen.md)
- The original source: <https://wiki.nci.nih.gov/display/NCIDTPdata/AIDS+Antiviral+Screen+Data>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/nci_aids_antiviral_screen/`. To get them:

```text
The files are the attachments of the NCI Developmental Therapeutics Program's "AIDS Antiviral Screen Data" page on the NCI wiki (source_url; attachments dated 2013-09-09): the screening results of May 2004 and the structures of October 1999. dtp.cancer.gov, whose bulk-data page lists the same files, served a certificate that expired on 2026-10-29. Downloaded 2026-11-01.

mkdir -p local-data-warehouse/nci_aids_antiviral_screen && for f in aids_conc_may04.txt aids_ec50_may04.txt aids_ic50_may04.txt AIDO99SD.BIN; do wget -O local-data-warehouse/nci_aids_antiviral_screen/$f "https://wiki.nci.nih.gov/download/attachments/158204006/$f?version=1&modificationDate=1378736563000&api=v2"; done

AIDO99SD.BIN is Unix `compress` (.Z) data, as the page says; gzip reads the format. Uncompress it into the SD file the definition reads:

gzip -dc < local-data-warehouse/nci_aids_antiviral_screen/AIDO99SD.BIN > local-data-warehouse/nci_aids_antiviral_screen/AIDO99SD.sdf

sha256 of aids_conc_may04.txt: a652638eefa255964a6ea8c0dc2dd2c71a8ad634def1d05877bc524619342410
sha256 of aids_ec50_may04.txt: 1957694f7628e8b771ca98a2f7a29a7443b110bf0b417e82ae794f2d086b0bb4
sha256 of aids_ic50_may04.txt: b0fe4562bc0a6bdf6293ba7ad1e1e28c1416c826555f5765d6b1f239c600e691
sha256 of AIDO99SD.BIN: 823daad2fab43a5e37b1037fbd874f57556bf4932145b45ec20671ba5f36b9b7
sha256 of AIDO99SD.sdf: db3a96d3540663551be8d376d8ef8318a2329f9698510f53a990ef0ef0d06ff2

On first use, `_prepare_raw_files` reads the SD file with RDKit into aido99sd_smiles.csv: per record the NSC, the CAS RN, the SMILES as published without stereochemistry (the file's charge code 4 read as +1), and the SMILES without common salts and solvents.
```

On first use, `_prepare_raw_files` writes `aido99sd_smiles.csv` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/nci_aids_antiviral_screen   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/nci_aids_antiviral_screen   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://wiki.nci.nih.gov/display/NCIDTPdata/AIDS+Antiviral+Screen+Data |
| year | 2004 |
| domain | chemistry & material science |
| license | Not stated (the DTP page names no terms; a release of the US National Cancer Institute) |
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | nci_dtp_aids_antiviral_screen_2004,weislow1989new |
| rows x columns | 41,140 x 3 |
| task.target | active_in_screen |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | grouped_non_iid |
| task.stratify_on | active_in_screen |
| task.group_on | scaffold |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | area under the ROC curve |
| reason | The DTP release scores nothing: the screen concludes per compound, and the page names no metric. The benchmarks that defined a task on this file all score the active-against-inactive label shipped here, and all but one score it by ROC-AUC: MoleculeNet (Wu et al. 2018) and OGB under a scaffold split ('for ogbg-molhiv, we use ROC-AUC for evaluation', ogb.stanford.edu/docs/graphprop), and ChemPile likewise; the 2007 HIVA challenge ranked its cut by the balanced error rate, which needs a threshold none of them fixes. So the target is theirs and the metric is theirs (MET-4 by analogy: the origin is `context` and not `original`, since our source is the DTP release, which scores nothing); roc_auc is also what a screening team reads, since it ranks compounds for the next plate rather than classifying them, and it is unmoved by the 3.4% base rate. One caveat on comparing numbers: reading the source's charge code as the +1 it means leaves our structures different from MoleculeNet's, and from OGB's built on it, on 690 compounds, so a score here is close to but not literally the ogbg-molhiv leaderboard's (PROV-15). |

<details>
<summary>Feature types: 1 categorical, 0 string, 0 datetime, smiles `SMILES`</summary>

- categorical (1): `active_in_screen`
- string (0): none
- datetime (0): none
- special feature `SMILES`: smiles, one column; encoding required; recommended encoding rdkit2d-maccs-ecfp4-rdkit2026.03.6-r1

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{nci_dtp_aids_antiviral_screen_2004,
  author={{National Cancer Institute, Developmental Therapeutics Program}},
  title={{AIDS} Antiviral Screen Data},
  year={2004},
  howpublished={\url{https://wiki.nci.nih.gov/display/NCIDTPdata/AIDS+Antiviral+Screen+Data}},
  note={Screening results of May 2004 (aids\_conc\_may04.txt) and structures of October 1999 (AIDO99SD)}
}
@article{weislow1989new,
  title={New Soluble-Formazan Assay for {HIV-1} Cytopathic Effects: Application to High-Flux Screening of Synthetic and Natural Products for {AIDS}-Antiviral Activity},
  author={Weislow, Owen S. and Kiser, Rebecca and Fine, Donald L. and Bader, John and Shoemaker, Robert H. and Boyd, Michael R.},
  journal={Journal of the National Cancer Institute},
  volume={81},
  number={8},
  pages={577--586},
  year={1989},
  doi={10.1093/jnci/81.8.577}
}
```

</details>

## Sample rows

The first 5 of 41,140 rows of the final frame (random rows: the frame is shuffled). Cells are cut at 40 characters.

| active_in_screen | SMILES | scaffold |
|---|---|---|
| No | Cn1c(=O)\[nH\]c2\[nH\]c3ccccc3c2c1=O | O=c1\[nH\]c(=O)c2c(\[nH\]1)\[nH\]c1ccccc12 |
| No | CS(=O)(=O)NOCCCCONS(C)(=O)=O | single: CS(=O)(=O)NOCCCCONS(C)(=O)=O |
| No | COc1cc(CNC(=S)CCCCCCCCCCC(C)C)ccc1O | c1ccccc1 |
| No | CC12SC(C)(c3c\[se\]cc31)C1C(=O)N(c3ccccc3… | O=C1C2C3SC(c4c\[se\]cc43)C2C(=O)N1c1ccccc1 |
| No | C\[P+\](C)(C)\[Ir-3\]1(\[P+\](C)(C)C)(\[P+\](C)… | O=C1\[OH+\]\[Ir-3\]\[NH\]C1Cc1ccccc1 |

## Curation notes

We start with aids_conc_may04.txt (the screen's conclusion for 43,850 compounds, May 2004) and AIDO99SD (42,687 structures as an SD file, October 1999) from the NCI Developmental Therapeutics Program's AIDS Antiviral Screen page, joined by NSC number, the NCI's compound id.

- Prediction point: a compound before it is screened. Its structure is known; the EC50 and IC50 of the screen, measured in the dose-response experiments the conclusion is read from, are not, so neither file is joined (only the decision tables read them).
- Target: `active_in_screen`, Yes when the screen concluded the compound active. The screen concludes confirmed active (CA), confirmed moderately active (CM) or confirmed inactive (CI), "determined by inspection of individual dose response curves and is an overall judgment by trained personnel" (DTP page); CA and CM merge into one active class, the target every published task on this file defines and the call a screening team acts on (CLEAN-17 as the convention of the field, USE-5; Lennart, 2026-11-02). The merge is the field's, not ours: the 2007 HIVA challenge, MoleculeNet (Wu et al. 2018), OGB's `ogbg-molhiv` and ChemPile all define it, over eighteen years. Measured on the shipped frame: 41,140 compounds, 1,404 active (3.4%), ROC AUC 0.80 (0.78 to 0.82) over the nine splits, untuned LightGBM on the recommended encoding (1,407 columns); MoleculeNet publishes 0.756 to 0.792 on its cut. What the merge gives up is in decision table 2: the two active classes are a potency scale, and the boundary between them is a DTP reporting convention that no publication we found states. It is not unverifiable, though: on the 387 actives for which both an EC50 and an IC50 were reached (178 CA, 209 CM), the log10 selectivity index (IC50 over EC50) separates CA from CM at ROC AUC 0.948 and one threshold on it (1.07, a selectivity index of about 12) reproduces 89.7% of the labels; potency alone (the EC50) gives 0.915; and models tell the two apart from the structure at ROC AUC 0.77. Keeping the three classes instead would ship 41,133 compounds (386 CA, 1,011 CM, 39,736 CI) and score a different target from every published task on this file, so its metric would fall back to log loss (MET-11); the recipe and its numbers stay here either way. The active against inactive line, unlike the CA/CM one, is documented: Weislow et al. 1989 gives the primary screen's protocol ("we have implemented, as our high-flux primary anti-HIV-1 screen, the cell-free virus protocol ... using the HIV-1 (RF) virus with the CEM-SS host cell") and the rule the word "confirmed" comes from ("If a test substance shows at least 30% protection against virus-induced cytopathic effects in the host cells, the microculture XTT antiviral assay is repeated"), and only 83 of the 42,038 CI compounds (0.2%) reached an EC50 at all, against 84.6% of CA and 40.7% of CM.
- What the conclusion is a judgment about: the XTT assay reads protection of the host cells from the virus, and its paper names its false-positive modes, "nonspecific reduction of XTT by test compounds", "poorly understood drug-cell-XTT interactions" and "human error", with the rare "restoration of XTT formazan production (protection against viral cytopathic effects) without suppression of virus replication" (Weislow et al. 1989). Some actives can therefore be artefacts of the assay rather than antivirals, and a model fitted here predicts this screen, artefacts included. The task probes are a hint of it: the best single feature is RDKit's azide count on 3 of the 9 splits and its azo count on 2, two redox-active groups; whether they mark real actives or the assay's non-specific reduction of XTT is not settled here. No single feature is a shortcut to the task (skill 0.019 against the best family's 0.166).
- Note on what a score here stands for: the library is the compounds the DTP held by 1999, so a model learns 1990s chemistry. Against a modern screening deck the hit rate would be lower than the 3.4% here, and the task is triage in front of the plates rather than a gate (the review panel's screening chemist, 2026-11-01).
- Not a regression on the EC50: the page calls the EC50 and IC50 "computer generated averages and don't necessarily capture everything that was considered when making the judgement", and the EC50 was not reached in 38,048 of the 39,365 rows (censored at the highest concentration).
- The join: 42,682 of the 43,850 conclusions have a structure (5 structures have no conclusion). The 1,168 without one are 26.5% active (3.5% of those with one): 254 were registered after the structure release (NSC above 706,805), and PubChem's DTP/NCI records of 25 sampled active ones hold no structure either (aurintricarboxylic acid polymer fractions, polyoxometalates, interferon-alpha, an oligonucleotide), substances without the small-molecule structure the task reads.
- Reading the structures: the records lack the `M  END` line that closes an SD connection table; `_read_structures` adds it. The charge column has to be read as the file writes it: code 4, which V2000 defines as a doublet radical, sits on the motifs the file also writes code 3 (+1) on, four-bonded phosphorus (538 atoms against 81 with code 3), bare sodium (426 against 25) and bare potassium (24 against 11); and the file writes codes 8, 9 and -1 as well, which V2000 does not define, so its charge column is not the strict format. Read as V2000, those atoms come out neutral and RDKit fills the free valence with hydrogens the file does not draw (`[NaH]`, `[PH](c1ccccc1)(c1ccccc1)c1ccccc1`), so code 4 is read as +1 before the block is sanitized (`_plus_one_charge_codes`, PROV-13). It changes 723 records, 690 of the shipped compounds (50 CA, 66 CM, 554 CI), and makes 2 unreadable ones readable. RDKit still rejects the valences of 607 records (513 hold a metal, 69 more boron; a charged chlorine or oxygen bonded to it), which are dropped (1 CA, 15 CM, 591 CI). The 1,455 readable structures with a metal stay as the source draws them (coordination bonds as charged bonds, such as a copper -3 with three oxygens +1).
- The repaired records are not charge-balanced: 631 of the 723 read net +1 and 42 net +2, because the source draws the partner anion protonated (a sodium phosphonate as the free acid beside `[Na+]`, NSC 224131) or draws no counter-ion at all (a phosphonium without its halide, NSC 4763). Deprotonating to balance them would be a fix of our own invention, not the source's drawing, so the drawing stays as published (P5 over P6).
- Stereochemistry removed: "No stereochemical information was used in the build" of the 3D coordinates (DTP page), so the stereo RDKit reads from them (25,366 of 42,080 structures) is arbitrary; the shipped SMILES carries none, so it is also the key of rows a 2D encoding cannot tell apart.
- The structure ships as `SMILES` (CLEAN-24 as amended, Lennart, 2026-11-01), declared in `special_features`, so a benchmark encodes it as a structure and never as text; the recommended encoding is `data_foundry.special.chemistry.encode_smiles` (RDKit's 2D descriptors, the 166 MACCS keys and the ECFP4 counts: 1,407 columns on these compounds). The values are RDKit's canonical form (`canonical_smiles`) of the whole structure as published, every fragment kept. The NSC and the CAS RN are dropped (identifiers; 999-99-9 marks an unknown CAS RN). The draft of the same day shipped RDKit's descriptors in place of the string; on that draft's encoding (383 descriptor columns, before the charge repair) the whole structure scored as well as its largest fragment (untuned LightGBM log loss 0.1563 against 0.1578, ROC AUC 0.908 against 0.898 for confirmed active against the rest; 2 seeds x 3 scaffold-grouped folds).
- Salt forms and copies (LEAK-19, LEAK-20): 3,130 of the 42,075 readable structures hold more than one fragment (counter-ions, which the file draws as bare cations such as `[Na+]`, solvents, complex partners). Salt forms of one compound are merged on the structure without RDKit's list of common salts and solvents (`FragmentRemover`: halides, metal ions, water, sulfate, ammonia, mesylate and others; organic counter-ions stay). The largest fragment is no such key here: in 57 groups (136 compounds) it would merge different compounds, such as dicyclohexylamine salts of different acids or crown-ether complexes of different tin compounds. 1,706 readable compounds share the key with another; the 39 compounds the screen concluded both active and inactive are dropped, all 104 rows (decision table), and of the others the first NSC is kept (831 rows dropped). 41,140 compounds remain: 1,404 active (390 CA, 1,014 CM) and 39,736 inactive, no two with one SMILES. 549 of them keep an organic counter-ion or a second component; the largest fragment of 49 of these is shipped as a compound of its own (a free form or another salt), 28 of them in another scaffold group, so a few near copies can sit across the split.
- Split (SPLIT-31 as amended): grouped on the Bemis-Murcko scaffold of the compound, its structure without common salts and solvents (`scaffold_groups`): 20,774 groups, 15,994 compounds alone (1,566 without a ring, 3.8%) and 4,780 series of 2 to 2,086. No scaffold holds a tenth of the compounds, so the bare benzene ring (2,086, 5.1%) stays one group. Under the groups 15.5% of the test compounds of repeat 0 have a training analog at Tanimoto 0.7 or more (Morgan radius 2, 2,048 bits, on the structure without its salts; median nearest 0.517), against 32.0% under a random split (0.606); for the actives 30.0% against 48.3%. MoleculeNet and OGB split this screen by scaffold too, and a scaffold split leaves this screen similar across the split either way: 78.1% of our test compounds have a training compound above Tanimoto 0.4, against the 56% Lo-Hi (Steshin 2023, Sec. 5.2) measured on MoleculeNet's cut, so the test side is a series not yet tested, not a new chemical class. The NSC number counts submission batches that the groups do not hold out; the splits comment has the numbers.
- Note: `hiva_agnostic` was the 2007 Agnostic Learning vs. Prior Knowledge challenge's cut of these compounds: its 4,229 labelled and 38,449 test compounds make 42,678, against the 42,682 conclusions with a structure here, and both are 3.52% active (149 of 4,229; 1,503 of 42,682). A linking run on 2026-11-01 recovered the NSC number behind its rows from their bits (97% with confidence) and every one of its 4,229 labels agrees with this file, so it adds no compound and no label; what it added was one 2006 ChemTK representation nobody can recompute. It is retired as a duplicate of this release (PROV-6; Lennart, 2026-11-02), and its BeyondArena and TabArena v0.1 containers stay as shipped.
- Note: MoleculeNet's HIV.csv (41,127 compounds: 404 CA, 1,039 CM, 39,684 CI) is this SD file read by an older RDKit, salts and the stereo of the coordinates kept, and it carries the charge-code artefact repaired here: 413 `[NaH]`, 24 `[KH]` and 254 `[PH]` against 16 `[Na+]`, 11 `[K+]` and 56 `[P+]` (PROV-15, a problem of that copy; another collection's version is no reason to keep ours damaged, EV-4). So after the repair our structures differ from MoleculeNet's, and from OGB's `ogbg-molhiv` built on it, on the 690 compounds the repair touched: 40,385 of MoleculeNet's 41,116 InChIKey skeletons are among ours, where 41,077 were before the repair. Its conclusions agree with ours for 40,311 of the 40,343 stereo-free SMILES both hold; the other 32 are structures entered here under several NSC numbers with different conclusions, of which MoleculeNet kept one.
- Licence: the DTP page states no terms.
- Time basis: UnseenGroup (Andrej, 2026-11-13; `Timeless` before, Andrej, 2026-11-12, review of how cuts of growing catalogues split): the use case screens compounds not tested yet, which whole scaffolds held out stand for. The screen's conclusion for a compound is a property of the compound, and the only order the source keeps, the NSC registration number, is not when a compound entered the screen (about a quarter were registered long before it began). A forward split on that order leaves 8.4% of the test compounds a close training analog against 9.8% for a random draw of the same size and 4.3% scaffold-disjoint (splits comment), so it carries no wave of arrivals the scaffold split misses. The split cannot test a chemical class the screen received only later.

## Splits

Repeated 3-fold cross-validation keeping each group of `scaffold` whole (shuffled group k-fold, a new draw per repeat), stratified on `active_in_screen`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 41,140 rows (SPLIT-33).

Grouped splits on the Bemis-Murcko scaffold of the compound (its structure without common salts and solvents): all compounds of one series stay on one side, so a model predicts compounds of a series it has not seen; compounds without a ring are held out one by one. The bare benzene ring (5.1% of the compounds) is one group, below the tenth of the compounds above which a scaffold counts as no series. Compounds with similar but not identical scaffolds can be on both sides.

The split still leaves the test compounds close to the training ones: 78.1% of the test compounds of repeat 0 have a training compound above Tanimoto 0.4 (87.7% of the actives), the median nearest is 0.517, and 15.5% have one at 0.7 or more (Morgan radius 2, 2,048 bits, on the structure without its salts). Lo-Hi (Steshin 2023, arXiv 2310.06399, Sec. 5.2) measured the same on MoleculeNet's cut of this screen, "56% of HIV test molecules have a train neighbor with a Tanimoto similarity > 0.4", and concludes it is unsuitable for hit identification. So the scores stand for a compound of a series that has not been tested; finding a chemical class nobody has seen is a harder task than this split measures.

Potential leak, kept on purpose: the NSC number counts the compounds in the order they were registered, so neighbouring numbers are usually analogs submitted together. For two consecutive NSC numbers P(the next compound is active | this one is active) is 0.343 against a base rate of 0.034, and still 0.283 when the two sit in different scaffold groups; 81.9% of the test compounds of repeat 0 have a training compound within 5 NSC numbers, 7.5% one that is also a close analog (10.0% of the actives). The batch stays out of the group key because the NSC number is not shipped (the one feature column is the structure), so no model can recognise a submission batch; the only channel is structural resemblance, which the series grouping already holds out. Holding the batches out as well (the series key plus every pair of consecutive NSC numbers that is also a close analog) moves ROC AUC from 0.802 to 0.800, inside the 0.012 to 0.025 standard deviation over the folds (untuned LightGBM on the recommended encoding over the nine splits, 2026-11-02); a looser batch key (NSC numbers within 2 at Tanimoto 0.5 or more) gives 0.787 with a fold spread of 0.020, and makes the folds uneven (11,547 to 17,917 test compounds). sarcoma discloses its tissue source site the same way instead of grouping on it. Revisit if a release ships the NSC number or another submission key as a column.

Split by registration order, measured and not taken (Andrej, 2026-11-11): the NSC number is the NCI's registration order, so it looked like a time index for a screening use case. It is not the order compounds entered the screen: the numbers run from 48 to 706,805 and about a quarter of the compounds sit below 609,000, registered into the repository long before the screen began, and no public table maps NSC numbers to dates. Four windows from the highest numbers down, each trained on every lower number (training sides 50.0%, 62.5%, 75.0% and 87.5%; 184 to 257 actives each), against the same test compounds drawn scaffold-disjoint and at random from all other numbers; untuned LightGBM and random forest on the recommended encoding, ROC AUC for confirmed active (CA or CM) against inactive, means over the four windows:

| Scheme | ROC AUC, LightGBM / RF | Close training analog | Test scaffold in training |
|---|---|---|---|
| By registration order | 0.749 / 0.774 | 8.4% | 32.5% |
| Scaffold-disjoint | 0.717 / 0.739 | 4.3% | 0 |
| Random | 0.762 / 0.770 | 9.8% | 34.9% |
| The shipped scaffold folds | 0.786 / 0.796 | 15.4% | 0 |

A forward split on this order leaves a third of the test compounds a training compound of their own series and scores close to a random split, so it would follow an order the screen never ran in while holding out less than the series grouping does; the newest window cannot be compared at all, since nothing is registered after it. The record's `Time:` fact was corrected to `Inferred` at the same time, since an order survives and no calendar.

3 repeat(s) x 3 fold(s) with seed 4267; train 25,892 to 28,565 rows, test 12,575 to 15,248 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 27754 | 13386 |
| 0 | 1 | 27992 | 13148 |
| 0 | 2 | 26534 | 14606 |
| 1 | 0 | 28565 | 12575 |
| 1 | 1 | 25892 | 15248 |
| 1 | 2 | 27823 | 13317 |
| 2 | 0 | 26242 | 14898 |
| 2 | 1 | 28514 | 12626 |
| 2 | 2 | 27524 | 13616 |

## Group structure

One group is a chemical series: the compounds whose structure, without common salts and solvents, shares one Bemis-Murcko scaffold (ring systems and the chains linking them; Bemis and Murcko 1996), computed with RDKit. A compound without a ring (3.8%) is a group of its own; no scaffold holds more than a tenth of the compounds (the bare benzene ring 5.1%), so none is split up (SPLIT-31). A team that screens for antivirals meets new compounds, many of a series not yet tested, so whole series are held out, as MoleculeNet and OGB split this screen. Each row is one prediction, made from the structure alone.

| field | value |
|---|---|
| group column | `scaffold` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 20,774 |
| rows per group (min / median / max) | 1 / 1.0 / 2,086 |
| largest group | 5.1% of the rows |
| test groups per fold | 6,887 to 6,953 |
| groups of two or more rows with a single label | 92.5% |
| label variance explained by the group | 0.64 (shuffled groups: 0.52) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. From the screen's conclusions to the shipped compounds

The conclusions are joined to the structures by NSC number; structures RDKit cannot read are dropped; a compound (the structure without common salts and solvents) tested with different conclusions is dropped, and one NSC number per compound is kept. 41,140 compounds remain.

| conclusion | conclusions | with a structure (NSC) | structure read by RDKit | compound with one outcome | shipped, one per compound |
|---|---|---|---|---|---|
| confirmed active (CA) | 617 | 422 | 421 | 410 | 390 |
| confirmed moderately active (CM) | 1195 | 1081 | 1066 | 1027 | 1014 |
| confirmed inactive (CI) | 42038 | 41179 | 40588 | 40534 | 39736 |
| total | 43850 | 42682 | 42075 | 41971 | 41140 |

### 2. The two active conclusions are merged

The screen concludes confirmed active (CA), confirmed moderately active (CM) or confirmed inactive (CI); the shipped label is CA and CM against CI, the target every published task on this file defines (MoleculeNet, OGB's ogbg-molhiv, the 2007 HIVA challenge, ChemPile) and the call a screening team acts on. What the merge gives up is in the table: the two active classes differ in how potent the compound is, as the moderately active ones reach their EC50 (half protection of the infected cells) less often and at higher concentrations, and their IC50 (half growth inhibition of uninfected cells) lies closer to it. The EC50 and IC50 are averages per highest tested concentration; a compound counts as reached when one average is not censored at the highest concentration. They are evidence only, never features. Keeping the three conclusions instead would ship 41,133 compounds (386 CA, 1,011 CM, 39,736 CI): 7 fewer, the compounds concluded CA under one NSC number and CM under another, which have one outcome here but no single conclusion there.

| conclusion | compounds | with an EC50 in molar units | EC50 reached (share) | median log10 EC50 where reached | IC50 reached (share) | median log10 IC50 where reached |
|---|---|---|---|---|---|---|
| confirmed active (CA) | 617 | 461 | 0.846 | -6.08 | 0.469 | -4.535 |
| confirmed moderately active (CM) | 1195 | 1096 | 0.407 | -4.55 | 0.479 | -4.215 |
| confirmed inactive (CI) | 42038 | 35349 | 0.002 | -6.9 | 0.469 | -4.55 |

### 3. Compounds concluded both active and inactive are dropped

A salt and its free form, or one compound under two NSC numbers, that the screen concluded active once and inactive once: one compound with no single outcome, so all its rows go (LEAK-20). CA, CM and CI are the screen's codes; a compound concluded CA and CM stays, since both are active.

| conclusions of one compound | compounds | NSC numbers |
|---|---|---|
| CI and CM | 33 | 77 |
| CA and CI | 4 | 14 |
| CA and CI and CM | 2 | 13 |
| total | 39 | 104 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


## Data checks

### Feature summary

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| active_in_screen | category | 0 | 0 | 2 | No, Yes |
| SMILES | string | 0 | 0 | 41140 | O=NC1C(Cl)C2CC1C1COCC21, Cn1c(=O)\[nH\]c2\[nH\]c3ccccc3c2c1=O, CS(=O)(=O)NOCCCCONS(… |
| scaffold | string | 0 | 0 | 20774 | c1ccccc1, c1ccncc1, O=c1ccn(C2CCCO2)c(=O)\[nH\]1, C(=Cc1ccccc1)c1ccccc1, O=C(C=Cc… |

### Target distribution

| active_in_screen | count | pct |
|---|---|---|
| No | 39736 | 96.59 |
| Yes | 1404 | 3.41 |

### Numeric features

No numeric features to summarize.

### Categorical features

<details>
<summary>Show the table (12 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| SMILES | 1 | O=NC1C(Cl)C2CC1C1COCC21 | 1 | 0 |
| SMILES | 2 | Cn1c(=O)\[nH\]c2\[nH\]c3ccccc3c2c1=O | 1 | 0 |
| SMILES | 3 | CS(=O)(=O)NOCCCCONS(C)(=O)=O | 1 | 0 |
| SMILES | 4 | COc1cc(CNC(=S)CCCCCCCCCCC(C)C)ccc1O | 1 | 0 |
| SMILES | 5 | CC12SC(C)(c3c\[se\]cc31)C1C(=O)N(c3ccccc3)C(=O)C12 | 1 | 0 |
| active_in_screen | 1 | No | 39736 | 96.59 |
| active_in_screen | 2 | Yes | 1404 | 3.41 |
| scaffold | 1 | c1ccccc1 | 2086 | 5.07 |
| scaffold | 2 | c1ccncc1 | 166 | 0.4 |
| scaffold | 3 | O=c1ccn(C2CCCO2)c(=O)\[nH\]1 | 161 | 0.39 |
| scaffold | 4 | C(=Cc1ccccc1)c1ccccc1 | 160 | 0.39 |
| scaffold | 5 | O=C(C=Cc1ccccc1)c1ccccc1 | 147 | 0.36 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27284-546c-7e14-bc05-5b4a36611a50 |
| checksum | v2:7d1c5b23202f7d66556164cc4f62ba147a7f31d5fdf0c3e9d3241a6659380e1f |
| built_at | 2026-12-14T03:06:48+00:00 |
| path | nci_aids_antiviral_screen/01a27284-546c-7e14-bc05-5b4a36611a50 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
