"""Curated dataset definition for `alfa_bank_credit_history_default_1m` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    Metric,
    Source,
    TaskSummary,
    Temporal,
    TemporalSplits,
    decode,
    drop_columns,
)

TRAIN_DIR = "train_data"
TARGET_FILE = "train_target.csv"
FEATURES_FILE = "application_features.parquet"

SKIPPED_FIELDS = ("id", "rn")
"""Every other column of the product table is one of the 59 coded fields that the counts are built from."""

STATIC_FIELDS = (
    ("pre_loans_credit_limit", 5),
    ("pre_pterm", 5),
    ("pre_loans_credit_cost_rate", 4),
    ("enc_loans_account_cur", 2),
    ("enc_loans_account_holder_type", 3),
    ("pclose_flag", 1),
)
"""The product fields that do not change between two bureau reports of the same product (its limit, planned term,
cost, currency, the client's relation to it), with the bits each code needs; they link two applications of one client
(`client_keys`). The credit type is not among them: the source recoded it twice on products of every age (code 7 from
application 1,306,006, code 6 from about id 2,200,000), so a report from before a recode would not match the same
client's report after it (curator, 2026-12-12, review issue 10)."""
LINK_MIN_PRODUCTS = 5
"""An application links to a later one when its whole history, read on `STATIC_FIELDS`, is the start of the later
history (rn orders the products by opening date, so a later report appends the newer products) or equals it, and the
earlier history holds at least this many products. At 5 products a control that shuffles the products within each
position across applications finds no link, and the linked pairs agree on the default as at 6 (the later application
defaults in 87% of the pairs where the earlier one did, against 2% where it did not)."""

ONE_PRODUCT_CODES = ("pre_loans_total_overdue__0", "pre_loans_total_overdue__1", "pre_loans_max_overdue_sum__0")
"""`pre_loans_total_overdue` (current overdue debt) has code 1 on one product of the 26,162,717 (application
1,447,962) and code 0 on all others, so its count of code 0 equals `n_products` on every other application; code 0 of
`pre_loans_max_overdue_sum` occurs on that same product only. The three counts are dropped. Five more codes of other
fields occur on a single product each, in other applications; they stay."""

LABELLED_END = 2_850_000
"""The first application id left out: the newest 150,000 labelled applications default at 2.79% (the newest 75,000 at
2.61%, the next 2.97%), below every earlier period of 75,000 (2.99% to 4.15%), as labels not yet set at the release end would; whether
it is immaturity or a change of applicants cannot be told, so they go (LEAK-24; curator, 2026-12-04, review issue 8)."""
WINDOW = 250_000
"""Applications per test window, about 2 months (0.7 to 0.85 months per 100,000 applications, from the payment records
of products open in two linked reports); half the competition's test of 500,000 (review horizon, 2026-12-03)."""
GAP = 670_000
"""Applications between a window's training side and its start, the estimate of the default's delay, about 4.7 to 5.7
months (0.7 to 0.85 months per 100,000 applications): by then most defaults of a loan have shown. Among returning
clients (linked by `client_keys`) the earlier loan's default rate falls from 4.6% under 150,000 ids apart to 0.47% at
670,000-720,000, 0.34% at 720,000-770,000 and 0.13% to 0.15% only past 870,000. The curve falls smoothly, with no edge
of the delay between 670,000 and 720,000 (about 5.0 to 6.1 months), both inside the conversion's uncertainty, and
670,000 was chosen within that range, so that every window trains on half the data or more (curator, 2026-12-12,
review issue 11)."""
SPLIT_WINDOWS = TemporalSplits(window=WINDOW, unit="rows", n_windows=3, gap=GAP)


def _mix64(x: np.ndarray) -> np.ndarray:
    """The splitmix64 finalizer: a fixed bijective mix of 64-bit integers (the same on every machine)."""
    x = (x ^ (x >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    x = (x ^ (x >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    return x ^ (x >> np.uint64(31))


def _read_products(path: Path) -> pd.DataFrame:
    """One product file, with the ids as int32 and the codes as int16 (checked to round-trip)."""
    raw = pd.read_parquet(path)
    small = raw.astype({c: np.int32 if c == "id" else np.int16 for c in raw.columns})
    assert all((small[c].to_numpy() == raw[c].to_numpy()).all() for c in raw.columns), (
        f"{path.name}: a value overflowed"
    )
    return small


def count_features(products: pd.DataFrame, fields: list[str]) -> pd.DataFrame:
    """Per application: the number of products, and per field and code the number of products with that code.

    The organisers' boosting baseline (one-hot encode every field, sum per application) plus `n_products`. The codes of
    every field are interval or category numbers assigned at random by the organisers, so a count per code is the
    lossless summary; no order of the codes is assumed.
    """
    ids, row = np.unique(products["id"].to_numpy(), return_inverse=True)
    n_products = np.bincount(row, minlength=len(ids))
    assert n_products.max() < 2**8, "a count does not fit in uint8"
    columns = {"n_products": n_products.astype(np.uint8)}
    for field in fields:
        codes, code = np.unique(products[field].to_numpy(), return_inverse=True)
        counts = np.bincount(row * len(codes) + code, minlength=len(ids) * len(codes)).reshape(len(ids), len(codes))
        for j, value in enumerate(codes):
            columns[f"{field}__{value}"] = counts[:, j].astype(np.uint8)
    return pd.DataFrame(columns, index=pd.Index(ids, name="id"))


def client_keys(products: pd.DataFrame) -> pd.Series:
    """Per application: the smallest id among the applications linked to it (`LINK_MIN_PRODUCTS`), or its own id.

    Each product's `STATIC_FIELDS` are packed into one integer and mixed; a history's prefix of length k is the sum of
    its first k mixed products, each times a fixed mix of its position (64-bit, wrapping). An application of at least
    `LINK_MIN_PRODUCTS` products links to every other application whose prefix of the same length has the same value;
    linked applications are joined into connected components.
    """
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components

    ordered = products.sort_values(["id", "rn"], kind="stable")
    packed = np.zeros(len(ordered), dtype=np.uint64)
    for field, bits in STATIC_FIELDS:
        values = ordered[field].to_numpy().astype(np.int64)
        assert ((values >= 0) & (values < 2**bits)).all(), f"{field} does not fit in {bits} bits"
        packed = (packed << np.uint64(bits)) | values.astype(np.uint64)
    ids = ordered["id"].to_numpy().astype(np.int64)
    position = ordered["rn"].to_numpy().astype(np.uint64)
    with np.errstate(over="ignore"):
        term = _mix64(packed + np.uint64(1)) * (_mix64(position + np.uint64(0x9E3779B97F4A7C15)) | np.uint64(1))
        running = np.cumsum(term, dtype=np.uint64)
    starts = np.r_[True, ids[1:] != ids[:-1]]
    group = np.cumsum(starts) - 1
    before = np.r_[np.uint64(0), running[:-1]][np.flatnonzero(starts)]
    with np.errstate(over="ignore"):
        prefix = running - before[group]
    length = np.bincount(group)[group]
    rn = ordered["rn"].to_numpy()
    frame = pd.DataFrame({"id": ids, "k": rn, "prefix": prefix})
    full = frame[(rn == length) & (rn >= LINK_MIN_PRODUCTS)]
    prefixes = frame[rn >= LINK_MIN_PRODUCTS]
    links = full.merge(prefixes, on=["k", "prefix"], suffixes=("_a", "_b"))
    links = links[links["id_a"] != links["id_b"]]

    all_ids = np.unique(ids)
    index = pd.Index(all_ids)
    x, y = index.get_indexer(links["id_a"]), index.get_indexer(links["id_b"])
    graph = coo_matrix((np.ones(len(x), dtype=np.int8), (x, y)), shape=(len(index), len(index)))
    _, component = connected_components(graph, directed=False)
    smallest = pd.Series(all_ids).groupby(component).transform("min").to_numpy()
    return pd.Series(smallest, index=pd.Index(all_ids, name="id"), name="client_key")


class AlfaBankCreditHistoryDefault1m(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Will an applicant default on the loan the bank issues, judged from the credit-bureau history?",
        use_case=(
            "When a client applies for a loan, Alfa-Bank scores the applicant from the credit-bureau report, the past "
            "credit products with their limits, balances and late payments, to decide whether to issue it."
        ),
        row=(
            "One loan application with a label, that is a loan the bank issued (the oldest 2,850,000 of the "
            "competition's 3,000,000 training applications), with the client's bureau history up to the application."
        ),
        predicted="Whether the client defaulted on the loan (3.6% did); the source states no horizon.",
        known=(
            "The number of past credit products and, for each coded field of a product, how many products carry each "
            "code (417 counts); the amounts and day counts arrive cut into intervals numbered at random."
        ),
        split=(
            "Each test window is 250,000 consecutive applications (about 2 months); training is the applications up "
            "to 670,000 before it (about 5 months, by when most defaults of a loan have shown), without other "
            "applications of the window's clients, of which a benchmark fits on a million."
        ),
        changes=(
            "We count the codes of each application's products as the organisers' baseline did, split the labelled "
            "applications by their order, as the test labels are not public, drop the newest 150,000, whose default "
            "rate falls below any earlier period, leave a gap for the default to show, and remove linked earlier "
            "applications."
        ),
        fit="approximate",
        fit_reason=(
            "The bureau report is the bank's real input at application, but the values are cut into intervals numbered "
            "at random, there are no dates, and a default has no stated horizon, so the gap of about 5 months is "
            "estimated from the data."
        ),
    )

    # Dataset
    unique_name = "alfa_bank_credit_history_default_1m"
    domain = "finance"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://ods.ai/competitions/dl-fintech-bki",
            license=(
                "Competition rules (Data Fest 2022 rules, 6.1.5 and 6.1.9): participants must not reproduce, publish "
                "or pass on the data without the organiser's consent. The organiser still hosts the files without a "
                "login on ODS.ai; the later Hugging Face copy mllab/alfa_bki (2023) is labelled CC BY 4.0 by its "
                "uploader"
            ),
            year="2022",
            bibtex=r"""
                @misc{AlfaBank2022CreditHistories,
                  author = {{Alfa-Bank} and {Open Data Science}},
                  title  = {Data Fest 2022: Credit Scoring Competition on Credit History Data},
                  year   = {2022},
                  howpublished = {\url{https://ods.ai/competitions/dl-fintech-bki}},
                  note   = {Data science competition on ODS.ai, 4 June to 31 July 2022; baselines at https://github.com/SmirnovValeriy/dl-fintech-bki}
                }
            """,
        ),
    )
    data_tags = ("Anonymized",)
    split_leaf = "L-ORDER.windows"
    download_description = """
        The organiser's files on the competition's data tab (https://ods.ai/competitions/dl-fintech-bki/data), downloadable without a login (checked 2026-11-09). We download the labelled training files; the test labels were never released.

        mkdir -p local-data-warehouse/alfa_bank_credit_history_default && cd local-data-warehouse/alfa_bank_credit_history_default
        wget https://storage.yandexcloud.net/ds-ods/files/materials/3c36dbad/train_target.csv
        wget https://storage.yandexcloud.net/ds-ods/files/materials/f020b5d6/train_data.zip
        wget https://storage.yandexcloud.net/ds-ods/files/materials/12a02f6d/description.xlsx
        unzip train_data.zip && rm train_data.zip

        This gives train_target.csv (28,888,898 bytes, sha256 9aa12a8e...7df9), description.xlsx and the 12 files train_data/train_data_<0-11>.pq (403,391,940 bytes; 26,162,717 product rows of 3,000,000 applications). Fallback: the Hugging Face copy pytorch-lifestream/alfa-scoring-bki (same row counts, 2026-11-08). `_prepare_raw_files` counts the codes per application once into application_features.parquet.
    """
    curation_comments = """
        We start with train_target.csv and the 12 product files train_data/train_data_*.pq of the Data Fest 2022 credit-history competition (Alfa-Bank with ODS.ai), from the organiser's files on ODS.ai.

        - Prediction point: a client applies for a loan. The bank knows the client's credit-bureau history "up to the moment of the application" (organisers' baseline notebook: "кредитной истории клиента до момента подачи заявки на новый кредит"); every day count of a product runs to the "date of data collection", which is that moment. The loan applied for is not in its own history: only 23% of applications have their newest product in the most recent opening interval (the order of the intervals recovered from `rn`, in the note on the rules below), where a later report would put it for all of them (LEAK-10). The target `default` is the source's `flag`, "1 - факт ухода клиента в дефолт" (1: the client defaulted on the loan), with no horizon stated; 106,442 of 3,000,000 applications (3.55%).
        - Features: the source is a sequence of credit products per application (8.7 on average, 1 to 58), each with 59 coded fields. We count, per application, the products with each code of each field (`{field}__{code}`, 419 counts, 416 after the drop below), as the organisers' boosting baseline did (CV ROC AUC 0.763, about 0.795 on the public test; https://github.com/SmirnovValeriy/dl-fintech-bki, gb_baseline), and add the number of products (`n_products`). No top solution is published (searched the ODS page, GitHub and Habr, 2026-11-09); the best private score was 0.783 ROC AUC. Counts stay numeric (CLEAN-14: an aggregate over a history). The counts are a bag of codes: they lose the order of the products and how recent each one is, which the sequence models of the competition used, so scores stay below theirs (untuned LightGBM 0.73 ROC AUC on our windows against 0.783 best private on the sequences; CLEAN-19).
        - Encoding: the organisers cut every amount, day count and ratio into intervals and numbered the intervals at random, and recoded every categorical field to random integers (description of the fields, data tab), so the codes carry no order and no field can be put back on its scale; we keep them as published (`Anonymized`). The fields themselves are documented: days since opening and to the planned and actual closing, limit, next payment, outstanding and overdue amounts, cost of credit, late-payment counts by bucket, utilisation ratios, 25 monthly payment statuses, the client's relation to the product, its status, currency and type.
        - Potential leak, kept on purpose: the organisers' intervals were cut before release, over data that likely held the test applications too (the counts per interval of `pre_loans_credit_limit` are near even, 18 of 20 between 1.0M and 1.5M of 26.2M products, as quantile intervals give). A label-free transform over all rows is a weak leak (LEAK-30); the cut points are not published, so it cannot be undone.
        - Real, not generated (PROV-3, SEL-16): the competition rules call the data "fictitious credit histories" of a "fictitious client" (rules 3.3, the only use of the word), while the competition page calls them carefully anonymised data of Alfa-Bank's clients ("Все публикуемые данные тщательно анонимизированы") and the mllab/alfa_bki card says they come "from the real data source of credit history bureaus". We read "fictitious" as the rules' legal wording for depersonalised records (curator, 2026-12-03), on these tests over all rows; each control is the same statistic with the products shuffled across applications or each field shuffled on its own (independent marginals):
          - The same client's report read again: 61,961 pairs of applications (103,519 applications) where a history of 6 or more products, read on the fields that do not change between reports, is the start of a later application's history; 0 in both controls (124,138 pairs at 3 or more products, against 369 with the products shuffled).
          - Time runs one way: a shared product's "days since opening" interval is older in the later report in 53.7% of cases, the same in 46.3% and younger in 0.09%; the months between the two reports (growth of the payment record of products open in both) rise with the id distance (median 1 month at 50,000-200,000 ids apart, 3 at 300,000-500,000, 6 at 750,000-1,000,000; Spearman 0.46 over 59,815 pairs).
          - The payment-status strings of shared products agree with the later report's at a median of 0.977 (76.1% of pairs at 0.95 or more), against 0.608 for an unrelated later application; only the moving fields change between reports (outstanding amount on 8.9%, status on 6.5% of shared products).
          - Structure within a product: the months without a payment record form one block, the months before opening, on 97.5% of the products with such months (0.09% with the fields independent); a ratio follows its parts (entropy of utilisation given outstanding and limit 0.47 of its own, 1.00 with the fields independent); 75.5% of the products with a 30-60-day delay carry status code 2 in their 25 months (0.18% of those without); 46.1% of product rows are exact copies of another (0.0% with the fields independent). Every `is_zero_*`, `pclose_flag` and `fclose_flag` = 1 falls into a single code of the field it summarises, and `rn` moves `pre_since_opened` one way in 99.53% of 14.8M changes between consecutive products (42% shuffled).
          - A lender's outcomes across rows a generator would draw independently: in linked pairs the later application defaults in 87% to 94% of cases when the earlier one did, against 1.5% to 3.3% when it did not, and the earlier default rate of returning clients falls with the months between the reports (2.35% at 0 months, 3.06% at 1-2, 1.63% at 3-5, 0.54% at 6-8, 0.10% at 9-12), as a client whose default shows gets no new loan. The default rate rises with the bureau risk signals (3.2% with no 90-day delay, 8.6% with three or more; 2.9% to 10.2% with the recency of the newest product; 5.2% for a single product).
          - Not testable: Benford's law and rounding, as every amount arrives as an interval number. The sibling card-transactions competition of Data Fest 2022 links no rules of its own, so its wording cannot settle the word. A real table reworked by noise on single codes cannot be fully excluded, but it would not keep one client's reports consistent across applications and months.
        - Time: the data has no dates, but the organiser's description of the fields states the order (description.xlsx, sheet 1, row `id`, re-read 2026-11-09): "Идентификатор заявки. Заявки пронумерованы так, что более поздним заявкам соответствует более поздняя дата." (Application id. The applications are numbered so that a later application has a later date.) Also the 12 files hold consecutive blocks of 250,000 ids. We keep `id` as the time column `time_index` (SPLIT-7, SPLIT-22). It orders and splits the rows and is no model input (curator, 2026-12-03): a running application number lies beyond the training range in every test window, so a model can read it only as "newer than any training row", which cannot generalise. `Temporal(..., time_of="label")` is the API's way to keep a time column out of the inputs; the id dates the application, the prediction point, not the moment the label became known.
        - Dropped: `pre_loans_total_overdue` (current overdue debt) has code 1 on one product of the 26,162,717 and code 0 on all others, so its count of code 0 equals `n_products` on every other application; code 0 of `pre_loans_max_overdue_sum` sits on that same product. The three counts go (`ONE_PRODUCT_CODES`). Code 0 is not "no overdue debt": by `is_zero_over2limit`, 7% of products have some, so the organisers' intervals put all values but one into one interval and the field carries nothing as published. Five other codes occur on one product each and stay.
        - Repeat clients: there is no client id, but a client's later bureau report lists the same products again, with the newer ones after them. We link two applications when the earlier history, read on the fields that do not change between reports (`STATIC_FIELDS`), is the start of the later one or equals it, over at least 5 products (`client_keys`): 80,271 links join 136,321 applications (4.5%) into 63,836 clients. The credit type is not among the fields, as the source recoded it twice on products of every age (feature note below), so a report from before a recode would not match the same client's later report; at 5 products a control that shuffles the products within each position across applications finds no link (0 at 5 and at 6 products), and the links agree on the default as at 6 (later default after an earlier one 0.873 over all linked pairs, against 0.902 with the earlier key of 6 products with the credit type; curator, 2026-12-12, review issue 10). Over consecutive linked pairs the later application defaults in 89.7% of cases when the earlier one did and in 2.0% when it did not, while the earlier one had defaulted in only 47.5% of the later defaults. The flag has no stated horizon, and the bank granted the later loan, so the earlier default had not shown at the later application: a training row's flag can carry what happened after a test application was made, and its own outcome with it (SPLIT-9, as for alfa_battle_2_0_task_2). Each training side leaves out the applications linked to an application of the test window (`exclude_test_entities_on`): 5,696, 4,120 and 3,832 per window, newest first (first decision). In the three windows 45, 47 and 32 test applications have a linked earlier application (at least 670,000 applications before, the gap) that defaulted, and default at 22.2%, 25.5% and 25.0%; the other linked ones default at 2.5% and the unlinked ones at 3.5% (on the earlier windows of 500,000 with no gap: 131 at 71.0%, as the closest pairs then sat on both sides). The gap covers the typical delay, not its tail, so the filter is still needed. On those earlier windows untuned LightGBM on 1M training rows gained -0.0007 to +0.0019 ROC AUC from the linked rows on the whole window and +0.0024 to +0.0102 on the linked test applications (one draw per window; two draws from one pool differ by 0.0016). Histories under 5 products are not linked, so the filter is partial; links at long distance agree less (later default after an earlier one: 36% for the 11 earlier defaults among pairs over 1,000,000 ids apart, against 89% within 300,000), so some may be chance matches, which only cost training rows.
        - Credit type recoded (a change of recording on the feature side): code 7 of `enc_loans_credit_type` appears from application 1,306,006, as part of code 1 relabelled, old products included (code 1 falls from about 9% to 0.5% of the products), and code 6 from about id 2,200,000 (0 in every training side, on 2% to 6.6% of the test applications of the two newer windows); `dataset check` reports such shifts as `splits_feature_rare_rate_shift`. Dropping all 31 flagged columns changes ROC AUC by -0.0011 to +0.0004, and no mapping between the codes is published, so the counts stay as published. Smaller level shifts: `pre_since_confirmed` (codes 1, 3, 13) and `pre_loans_credit_cost_rate` (codes 0, 8, 11, 13) at about ids 1,300,000 and 1,900,000; the mean number of products rises from 7.8 to 10.3 over the release.
        - Protocol (LEAK-9, an evaluation channel): a client's later application lists the earlier loan again with its payment record, and its own default follows the earlier one, so a later application of the same client in the shipped frame (in a later test window, or later in the same window) can tell a test application's outcome. Measured on the linked applications (`client_keys`, 6 products or more) of the windows of 500,000 of 2026-12-01 (ids 1,500,000-2,499,999), where 1.4% to 2.2% of the test applications had a later one: the later application's new products add +0.08 to +0.10 ROC AUC to the test application's own counts (untuned LightGBM, grouped by client), and the later application's default flag alone ranks the earlier default at 0.96 to 0.97. No shipped column keys a client (the later-rows probe finds no unit), so a model fit on a split's two sides and given each test row alone cannot read it, and the score is honest. The protocol reads only the fold's training side and each test row's own features; no feature or model step may read other test rows or rows outside the split's two sides.
        - Cut at the release end: the newest 150,000 applications (ids 2,850,000-2,999,999) are dropped. They default at 2.79% (the newest 75,000 at 2.61%, the next 2.97%), below every earlier period of 75,000 (2.99% to 4.15%; leak probe of 2026-12-01 on 40 periods: z -3.2, the newest 600,000 pooled at z -4.3), the mark of labels not yet set (LEAK-24); the source states no horizon and no dates, and released one extraction. A model trained on the applications before 2,500,000 predicts most of the fall (its mean prediction drops from 3.6% to 2.9-3.1%, the observed minus predicted rate -0.2 to -0.5 points, within that of the blocks from 2,620,000 to 2,740,000), so it may be a change of applicants instead; as neither can be shown, the curator took the safe side, which the size of the data affords (2026-12-04, review issue 8, B; second decision). After the cut the newest blocks of 100,000 default at 3.3% to 3.9%, and the leak probe flags no period (2026-12-04: the newest of 40 periods at z -1.2, the newest 8 pooled at z -2.8).
        - Duplicates: the inputs are the counts alone (`time_index` is no input), so 51,804 of the 2,850,000 applications share their counts with another (16,423 profiles, 51,192 of them one-product histories), 12,408 of them in profiles with both labels: natural repeats of coarse codes (LEAK-18), kept; across the split 0.7% to 0.8% of each test window's applications have an exact copy in its training side (0.72% to 0.79%, 2026-12-12; 0.1% with copies of both labels, leak probe of 2026-12-04). Of the 300 applications with an identical history of 5 or more products (150 pairs), every pair shares its label: the same client's report twice; at 5 products and more they are linked.
        - Row budget: every train side holds 1,426,168 to 1,924,304 applications after the gap and the repeat-client filter, over TabArena v0.2's budget of 1M training rows, so the dataset ships as this `_1m` version. Each test window holds 250,000 applications, under the test budget, so none is sampled; the train sides keep every eligible application, and a benchmark sub-samples them (until 2026-12-01 the definition drew a random 1M of all earlier applications itself, in one random order for all windows; the framework no longer lets a `_1m` version build its own split). An application id has no calendar, so no time unit is set: the windows count applications (`unit="rows"`), which declares the id an order without a calendar, and the benchmark's default sampler takes the newest 1M applications of each train side (the curator's choice of a sampler for an order without a calendar, 2026-12-03, review issue 5, C). The newest rows beat a random 1M of all earlier ones by +0.0009 to +0.0046 ROC AUC (300k each).
    """

    # Task
    target = "default"
    problem_type = "binary_classification"
    metric = Metric.source(
        "roc_auc",
        original="ROC AUC",
        reference=(
            "https://ods.ai/competitions/dl-fintech-bki (Проверка решений: 'Метрика соревнования – ROC AUC'; scored "
            "on the private part of the test set)"
        ),
        definition="ROC AUC of the default flag per application",
    )

    # Splits
    splits_comment = """
        A scoring model is refit on the applications so far and used on the next ones (SPLIT-11). The competition trained on 3,000,000 applications and tested on the next 500,000 (ids 3,000,000-3,499,999 in test_target.csv), whose labels are not public, so we cut the labelled applications by their stated order (SPLIT-12, SPLIT-19). The window is a count of applications because the data has no dates; the competition speaks of "M months" of training and "the following K months" of test. From the payment records of products open in two linked reports of one client, 100,000 applications span about 0.7 to 0.85 months, so the 3,000,000 applications cover about two years; the newest 150,000 are dropped (curation_comments, "Cut at the release end").
        Windows of 250,000 applications (about 2 months), the newest three of the 2,850,000 kept (ids 2,100,000-2,849,999), each trained on the applications up to 670,000 before its start. The gap follows the label's delay (SPLIT-10): a default shows months after the loan is issued, and among clients who came back the earlier loan's default rate falls from 4.6% under 150,000 ids apart to 1.2% at 450,000-570,000, 0.47% at 670,000-720,000, 0.34% at 720,000-770,000, and 0.13% to 0.15% only past 870,000, as a client whose default shows gets no new loan. The curve falls smoothly with no edge of the delay; the source states no horizon, so the gap is an estimate of the delay, set at about 5 months (the curator's horizon, 2026-12-03, gave "about 6 months", 720,000). At 0.7 to 0.85 months per 100,000 applications, 670,000 is about 4.7 to 5.7 months and 720,000 about 5.0 to 6.1, both inside the conversion's ±10%, and the data place no edge of the delay between them; 670,000 was chosen within that range, with the effect that every window trains on half the data or more (curator, 2026-12-12, review issue 11, B). By the curve, about 3.2% to 3.4% of the defaults among the newest million training applications of a window had not yet shown at its start (2.8% to 2.9% at 720,000); untuned LightGBM scores the two gaps alike (differences of -0.0001 to +0.0007 ROC AUC, seed noise up to 0.0010). The gap leaves ids 1,930,000-2,099,999 in no training side and no test window. A gap costs untuned LightGBM 0.002 to 0.007 ROC AUC at equal training size, measured on windows of 500,000: what the immature newest labels add, together with the cost of older data.
        Each training side leaves out the applications linked to an application of the test window (curation_comments, "Repeat clients"; 5,696, 4,120 and 3,832, newest window first): the flag has no horizon, and the bank granted the later loan, so the earlier default had not shown at the later application (the earlier application had defaulted in only 47.5% of the later defaults), and a training row's flag can carry a test application's own outcome; the gap covers the typical delay, not its tail (SPLIT-9). No row is filtered by its target. The training sides hold 1,924,304, 1,675,880 and 1,426,168 applications, 67.5%, 58.8% and 50.0% of the 2,850,000, each at SPLIT-14's floor of half or above. The windows are the newest three (SPLIT-15): the id has no calendar, so there are no seasons or years to pick, and with the gap and the floor no other layout of three windows of 250,000 fits.
        Protocol: each test application is predicted from the training side and its own features only; a later application of the same client, in a later window or later in the same one, may list the test application's loan with its payment record and carry its outcome in its own default (curation_comments, "Protocol"; LEAK-9).
    """
    # Each training side without the applications linked to the window's (curation notes, "Repeat clients"). The
    # application id counts applications, not time: no `time_unit`; the windows in rows declare it an order without a
    # calendar, and the default train sampler takes the newest rows (curator, 2026-12-03, review issue 5, C).
    # `time_of="label"` keeps the application id out of the inputs (curator, 2026-12-03): it dates the application,
    # but a running id only extrapolates.
    temporal = Temporal(on="time_index", splits=SPLIT_WINDOWS, exclude_test_entities_on="client_key", time_of="label")
    accepted_check_warnings = {
        "task_label_time_gap": (
            "`time_index` is the application id and dates the application, the prediction point, not the moment "
            'the default became known; it is declared `time_of="label"` only so that it orders and splits the rows '
            "and is no model input, as a running id that only extrapolates (Andrej, 2026-12-03). The gap of 670,000 "
            "applications (about 4.7 to 5.7 months) is the estimate of the default's own delay, which the id cannot show: each window trains "
            "only on loans whose default had time to show (SPLIT-10; review horizon, Andrej, 2026-12-03; review issue 11, Andrej, 2026-12-12)."
        ),
        "dataset_constant_column": (
            "`pre_loans3060__4` is 0 in every shipped row: its only non-zero application, 2,004,475, lies in ids "
            "1,930,000-2,099,999, which no window trains or tests on (the newest trains below 1,930,000, the oldest "
            "tests from 2,100,000), so it leaves the container with them. The column is kept as the organiser's "
            "encoding made it, as a column constant once rows in no split leave (Andrej, 2026-12-12, review issue 8)."
        ),
    }

    # The product table (26M rows) is counted and linked once; `_load_raw` starts from the result.
    prepared_raw_files = (FEATURES_FILE,)

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        paths = sorted((raw_dir / TRAIN_DIR).glob("train_data_*.pq"))
        assert len(paths) == 12, f"expected 12 product files, found {len(paths)}"
        # int64 as published; every code fits in int16 and every id in int32 (asserted by the cast's round trip)
        products = pd.concat([_read_products(p) for p in paths], ignore_index=True)
        products = products.sort_values(["id", "rn"], kind="stable").reset_index(drop=True)
        fields = [c for c in products.columns if c not in SKIPPED_FIELDS]
        assert len(fields) == 59, f"expected 59 product fields, found {len(fields)}"
        features = count_features(products, fields)
        features["client_key"] = client_keys(products).reindex(features.index).to_numpy()
        features.reset_index().to_parquet(raw_dir / FEATURES_FILE, index=False)

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        target = pd.read_csv(raw_dir / TARGET_FILE)
        features = pd.read_parquet(raw_dir / FEATURES_FILE)
        return target.merge(features, on="id", how="inner", validate="one_to_one")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()
        assert len(df) == 3_000_000, len(df)
        # 0. The newest 150,000 applications go: their default rate falls below any earlier period (LABELLED_END).
        df = df[df["id"] < LABELLED_END].reset_index(drop=True)
        # 1. The target as words, "Yes" the default (CLEAN-25).
        df = decode(df.rename(columns={"flag": self.target}), {self.target: {0: "No", 1: "Yes"}})
        # 2. The application id is the time order (description.xlsx); it stays as the time column, no model input.
        df = df.rename(columns={"id": "time_index"})
        # 3. A field with one code on all products but one, and the codes of that one product (ONE_PRODUCT_CODES).
        total_overdue, one_product, max_overdue = ONE_PRODUCT_CODES
        assert ((df[total_overdue] != df["n_products"]).sum(), (df[one_product] > 0).sum()) == (1, 1)
        assert (df[max_overdue] == df[one_product]).all(), f"{max_overdue} no longer marks the same product"
        df = drop_columns(df, list(ONE_PRODUCT_CODES))
        # 4. `client_key` links applications of one client; the split reads it (`exclude_test_entities_on`) and the
        #    frame drops it after the split.
        return df

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        everything = raw[["id", "flag", "client_key"]].sort_values("id", kind="stable").reset_index(drop=True)
        frame = everything[everything["id"] < LABELLED_END].reset_index(drop=True)
        rows = []
        for repeat, folds in SPLIT_WINDOWS.splits(frame, "id").items():
            train, test = frame.iloc[folds[0][0]], frame.iloc[folds[0][1]]
            removed = train[train["client_key"].isin(test["client_key"])]
            earlier = removed.groupby("client_key")["flag"].max()  # 1 when any linked earlier application defaulted
            linked = test[test["client_key"].isin(earlier.index)]
            earlier_flag = linked["client_key"].map(earlier)
            others = test[~test["client_key"].isin(earlier.index)]
            rows.append(
                {
                    "split": repeat,
                    "test ids": f"{test['id'].min():,}-{test['id'].max():,}",
                    "training applications removed": len(removed),
                    "test applications with a linked earlier one": len(linked),
                    "of them, the earlier one defaulted": int((earlier_flag == 1).sum()),
                    "their default rate": round(float(linked["flag"][earlier_flag == 1].mean()), 3),
                    "default rate when it did not": round(float(linked["flag"][earlier_flag == 0].mean()), 4),
                    "default rate of the other test applications": round(float(others["flag"].mean()), 4),
                }
            )
        blocks = everything.groupby(everything["id"] // 75_000 * 75_000)["flag"].agg(["size", "mean"])
        blocks = blocks.rename(columns={"size": "applications", "mean": "default rate"}).round(4)
        blocks.index.name = "first id of the period"
        return [
            Decision(
                title="Training sides without the earlier applications of the test window's clients",
                why=(
                    "A client's earlier application, linked by its bureau history (`client_keys`), can carry the "
                    "later one's outcome: its flag has no horizon, and as the bank granted the later loan, the earlier "
                    "default had not shown at the later application. Each training side leaves these earlier "
                    "applications out (`exclude_test_entities_on`, SPLIT-9)."
                ),
                evidence=pd.DataFrame(rows).set_index("split"),
            ),
            Decision(
                title="The newest 150,000 applications dropped (ids from 2,850,000)",
                why=(
                    "The newest two periods of 75,000 default at 2.61% and 2.97%, below every earlier period (2.99% "
                    "to 4.15%), as labels not yet set at the release end would (LEAK-24). A model trained on the earlier "
                    "applications predicts most of the fall, so it may be a change of applicants; as neither can be "
                    "shown, the curator dropped them (LABELLED_END; review issue 8, B)."
                ),
                evidence=blocks,
            ),
        ]
