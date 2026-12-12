"""Curated dataset definition for `cobranded_credit_card_default` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import itertools
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from data_foundry.definition import (
    AbstractCuratedDataset,
    FeatureTypes,
    Grouping,
    Metric,
    NonFeature,
    Source,
    TaskSummary,
    TimeBasis,
    decode,
)

# The competition's masked names and the meaning its Data_Dictionary.csv gives each (amounts in $, tenures in days
# unless named otherwise). The names stay close to the dictionary's words.
COLUMN_NAMES = {
    "mvar1": "credit_score",  # credit-worthiness score from the borrower's credit history
    "mvar2": "enquiry_score",  # score of the number and riskiness of credit enquiries
    "mvar3": "default_severity_any_loan",  # severity of past defaults on any loan (amount, time since, number)
    "mvar4": "default_severity_auto_loans",
    "mvar5": "default_severity_education_loans",
    "mvar6": "min_credit_revolving_cards",  # minimum credit available on all revolving cards
    "mvar7": "max_credit_active_lines",
    "mvar8": "max_credit_revolving_cards",
    # mvar9 and mvar24: the dictionary's meaning (credit / utilization on cards with a missed payment); the data
    # contradict it (curation notes), the names stay the source's
    "mvar9": "credit_on_cards_missed_one_payment",
    "mvar10": "total_credit_accepted_lines",
    "mvar11": "dues_collected_after_default",  # dues collected post default where the due amount was over 500
    "mvar12": "amount_due_active_cards",
    "mvar13": "card_payments_previous_year",  # annual amount paid towards all cards during the previous year
    "mvar14": "annual_income",
    "mvar15": "property_value",  # estimated market value of a property owned or used
    "mvar16": "n_revolving_cards_full_limit",
    "mvar17": "n_cards_full_limit",
    "mvar18": "n_lines_full_limit",
    "mvar19": "n_cards_75pct_limit",
    "mvar20": "n_lines_75pct_limit",
    "mvar21": "utilization_revolving_cards",  # average utilization of active revolving cards (%)
    "mvar22": "utilization_lines_opened_2y",  # lines activated in the last 2 years (the file's values: % x 100)
    "mvar23": "utilization_cards_opened_1y",  # cards activated in the last year (the file's values: % x 100)
    "mvar24": "utilization_cards_missed_payment_6m",
    "mvar25": "avg_tenure_revolving_cards",
    "mvar26": "tenure_oldest_card",
    "mvar27": "tenure_oldest_revolving_card",
    "mvar28": "days_since_last_missed_payment",  # 30386 (83 years) for 27.7% of the rows: no missed payment
    "mvar29": "tenure_oldest_line",
    "mvar30": "max_tenure_auto_loans",
    "mvar31": "max_tenure_education_loans",
    "mvar32": "sum_tenure_active_cards_months",
    "mvar33": "years_at_address",
    "mvar34": "n_lines_missed_one_payment_6m",
    "mvar35": "n_revolving_cards_missed_one_payment_2y",
    "mvar36": "n_active_lines",
    "mvar37": "n_cards_tenure_2y",
    "mvar38": "n_lines_opened_2y",
    "mvar39": "n_lines_delinquent",
    "mvar40": "utilization_education_loans",
    "mvar41": "utilization_auto_loans",
    "mvar42": "financial_stress_index",  # from collection trades, bankruptcies, tax liens
    "mvar43": "n_high_risk_lines_never_missed_2y",
    "mvar44": "ratio_max_to_sum_amount_due",
    "mvar45": "n_mortgages_missed_two_payments",
    "mvar46": "n_auto_loans_missed_two_payments",
    "mvar47": "product",  # the card applied for: C charge, L lending
}

# The three codes the competition's file uses for a missing value ("N/A" is an empty cell in the Kaggle copy). Each
# column uses exactly one of them (curation notes).
MISSING_CODES = ["missing", "na", ""]

# The largest distance in application numbers between two copies of one application form (curation notes).
REENTRY_GAP = 300

# The repeat-applicant link (curation notes): both rows with at least LINK_MIN_PRESENT of the 47 features filled, and
# at least LINK_MIN_EQUAL of the 47 equal; a missing value counts as equal to a missing value.
LINK_MIN_EQUAL = 44
LINK_MIN_PRESENT = 20
MISSING_SENTINEL = -9e18

# An income value that is no income (CLEAN-11).
INCOME_PLACEHOLDER = 990_999_999

# Collected after a default, so their timing against the application cannot be shown: dropped (curator's call,
# 2026-12-12; curation notes). They leave after the copy check and the applicant link, which compare all 47 columns.
POST_DEFAULT_COLUMNS = [
    "dues_collected_after_default",
    "default_severity_any_loan",
    "default_severity_auto_loans",
    "default_severity_education_loans",
]


class CobrandedCreditCardDefault(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Will an applicant for a co-branded credit card default within 12 months of applying?",
        use_case=(
            "A card issuer underwrites each application when it arrives, from the application form and a credit "
            "bureau pull, and decides which applications to process and which to decline."
        ),
        row=(
            "One application for a store's co-branded card (a charge card or a lending card): the labelled "
            "applications of American Express's 2018 student competition Analyze This (79,984 after copies of a "
            "re-entered form; 184 applicants applied twice or three times)."
        ),
        predicted=(
            "Whether the applicant missed three payments in total across all open credit lines within 12 months "
            "of applying (24.6% did)."
        ),
        known=(
            "The card applied for, annual income, years at the address, and the credit bureau's view at application: "
            "a credit score, an enquiry score, credit limits, balances, utilizations, account tenures and counts of "
            "missed payments (43 inputs)."
        ),
        split=(
            "Random applicants of the same file: all applications of one applicant stay on one side, so the test "
            "data stands for new applicants of the same period."
        ),
        fit="approximate",
        fit_reason=(
            "Features are dated at the application, the label 12 months later, as an underwriter's. But the story "
            "is invented and the masked rows' origin unstated; the label is a bureau flag across all trades, charge "
            "cards riskier than lending cards (32.0% against 11.1%), the bad rate far above a card book's; later "
            "applications are untested."
        ),
    )

    # Dataset
    unique_name = "cobranded_credit_card_default"
    domain = "finance"
    sources = (
        Source(
            role="publication",
            # The competition's own page is not public. The earliest public copy of its training file (byte-equal)
            # is a participant's repository of 2018-10-01, days after the competition.
            platform="Other",
            url="https://github.com/Pranjalab/Pran_Amex/tree/0e3c19685c2ba75f192fe1148208b9e3cc881431/Data",
            license=None,
            year="2018",
            bibtex=r"""
                @misc{amex2018analyzethis,
                  author       = {{American Express}},
                  title        = {Campus Analyze This 2018: co-branded credit card default},
                  year         = {2018},
                  howpublished = {Data science competition for students of Indian institutes; files re-hosted at
                                  \url{https://github.com/Pranjalab/Pran_Amex}},
                }
            """,
        ),
        Source(
            role="copy",
            # The earliest copy that also holds the dictionary and the official "Evaluation criteria".
            name="prakharpartha/AmEx--Analyse-This-2018 (2019): the three data files, the dictionary, the criteria",
            platform="GitHub",
            url=(
                "https://github.com/prakharpartha/AmEx--Analyse-This-2018/tree/"
                "496b92fed8b5b644fd1d511bdc507e6e15e2031f/Data"
            ),
            license=None,
            year="2019",
        ),
        Source(
            role="copy",
            name="Kaggle, thedevastator (2022), credited to data.world/amitkishore",
            platform="Kaggle",
            url="https://www.kaggle.com/datasets/thedevastator/predicting-co-branded-credit-card-defaults-in-re",
            license="Copyright of the original authors (Kaggle: copyright-authors)",
            year="2022",
            files=("Training_dataset_Original.csv",),
        ),
    )
    data_tags = ("Anonymized",)
    split_leaf = "L-FORCED.groups"
    time_basis = TimeBasis(
        "ForcedGroupedFromTemporal",
        """
        applications that arrive one by one (the competition: "thousands of residents in the city submitted their
        application forms"), released without a date. The application number runs contiguously over the file and is
        taken as an inferred order without a calendar (SPLIT-22): of the repeat applicants (grouping), the
        later-numbered application carries the higher enquiry score in 156 of 163 pairs, 44 of 44 at 301 to 5,000
        numbers apart, in every third of the file; beyond 5,000 numbers it is unchecked (5 pairs). Along the number the
        default rate rises from 21.8% to 27.8%, about 1.6 of the 6.0 points from the charge-card share (60% to 68%) and
        the rest from the applicants' features; a small drift remains beyond them (about 1 point from the first tenth to
        the last, z about 3.7), the features tell the second half from the first at ROC AUC 0.62, and
        `card_payments_previous_year` is missing for 17.8% and 14.9% of the first tenths and about 9% later. But the
        number has no calendar: neither a date nor a rate of numbers per month places the 12-month label delay on it, so
        no window gap can be set, and the forced step applies. The SPLIT-32 reading on the newest three tenths is flat
        for LightGBM (forward minus contemporaneous +0.0002 ROC AUC and +0.0001 log loss on average, within their spread
        and floor); the foundation-model arm was not run, so the reading is partial. Whether later applications may be
        taken as interchangeable is a person's call (AssumedStationaryRelation is set by a curator only); the
        application-time credit siblings (give_me_some_credit, home_credit_default_risk, heloc) were not taken as
        stationary on 2026-11-18, and no person has given a reason here. Whole applicants are held out instead of rows
        (the unit check). The leaderboard and evaluation files (no labels) carry numbers in two later blocks.
        """,
    )
    download_description = """
        kaggle datasets download thedevastator/predicting-co-branded-credit-card-defaults-in-re -p local-data-warehouse/cobranded_credit_card_default/ --unzip

        The Kaggle copy is the competition's Training_dataset_Original.csv re-saved: a leading `index` column, the
        code N/A written as an empty cell and whole numbers in ten columns written as 1.0; every value is the same
        (checked cell by cell against the copies in the competition's repositories, 2026-11-30).
    """
    curation_comments = """
        We start with Training_dataset_Original.csv (80,000 applications x 49 columns) of the Kaggle copy; its
        Data_Dictionary.csv names every column.

        - Prediction point: the application (T0). The competition: "Data consists of independent variables at the
          time T0 and the actual performance of the individual (Default/ Non Default) after 12 months i.e., at time
          T12", the default being "a customer has missed cumulative of 3 payments across all open trades".
        - Files: the competition also released Leaderboard_dataset.csv and Evaluation_dataset.csv (25,000
          applications each, application numbers 350053-375052 and 570075-595074) without labels; they are left out.
          The Kaggle copy holds only the training file and the dictionary.
        - We drop `index` (the re-upload's row number) and `application_key` (the competition's application number,
          contiguous 230032-310031 in the file's order; it orders an applicant's applications but has no calendar,
          see the time basis).
        - Missing values: the file codes them as `missing` (20 columns), `na` (15) and `N/A` (10; an empty cell in the
          Kaggle copy); every column uses one code only, so the three are one meaning and all become missing values
          (CLEAN-10). Missingness carries signal (rows without `credit_score` default at 37.2%, against 24.0%) and
          stays as it is.
        - We rename the masked columns `mvar1`-`mvar47` after the dictionary (`COLUMN_NAMES` in the code), decode
          the product (C charge card, L lending card) and the target (1 Yes).
        - Note: `days_since_last_missed_payment` is 30386 (83 years) for 22,189 rows (9.7% default): the bureau's
          value for no missed payment, kept as recorded. `utilization_lines_opened_2y` and
          `utilization_cards_opened_1y` are written as percent times 100 (10000 is full use), the other utilizations
          in percent; each column keeps its own scale.
        - Note (CLEAN-1): the data contradicts the dictionary's meaning of two columns, whose names we keep from the
          source's only primary document. `credit_on_cards_missed_one_payment` is filled and above 0 for 20,882 of the
          22,180 applicants who never missed a payment, and above `total_credit_accepted_lines` in 58.8% of the rows;
          `utilization_cards_missed_payment_6m` is filled for 20,350 applicants who never missed a payment.
        - Income (CLEAN-11): `annual_income` takes 1,566 values, 95% of the rows a multiple of 247.751 (a hundredth
          of 24,775.1): 1, 1.2, 1.72, 2.28, 2.92, 3.6, 5 and 10 times 24,775.1 hold most rows, an income recorded on a
          coarse scale and multiplied by one constant (a masking of the values). The 3 values of 990,999,999, off that
          grid, become missing; the rows stay. 2,073 rows with income 0 (10.4% default; mostly lending cards) and the
          other high incomes are kept as recorded.
        - Real data (PROV-3): the origin of the masked rows is unstated, so the tests are named. Test 1: the Kaggle
          copy equals the competition's file cell for cell (0 differences, 80,000 x 49). Test 4: 0 of 64 columns are
          uniform within a class. Test 6: the nestings the dictionary implies hold with 0 violations (minimum <=
          maximum revolving credit, the full-limit counts nested, oldest revolving card <= oldest card <= oldest
          line), and a repeat applicant's later application carries the earlier one's enquiry (grouping); the income
          default rate falls over its levels (39.7% at 24,775, 16.8% at 247,751). Test 7: no rule leaf; the best
          single feature reaches ROC AUC 0.774 against 0.837 for LightGBM (task probe). Test 8 (pairwise form):
          69.0% of 1,806 column pairs are dependent within a class (a real table about 53%, santander's generated one
          5.1%). Tests 4, 7 and 8 on the 43 inputs. We read the data as masked but real.
        - Copies (on the 47 source columns, before the drop): 71 rows fall in 28 groups with the same 47 values. 13
          groups lie within 1 to 294 application numbers of each other (12 within 12) and hold full bureau files (30
          to 46 of 47 columns present), all with one label and the same enquiry score, which a second application
          would raise: a form keyed again; we keep the first and drop the 16 later copies (LEAK-18, LEAK-19). The
          other 15 groups lie 4,023 to 60,080 numbers apart and have 3 or 4 columns present (applicants without a
          bureau file); such coarse repeats are natural and stay (LEAK-18), including the one group of 6 whose labels
          differ (LEAK-20).
        - Repeat applicants, grouped (LEAK-42 verdict 2, SPLIT-24 calibrated link, LEAK-43): rows with at least 20 of
          the 47 source columns filled that agree on at least 44 of them are one applicant (missing equals missing; any
          distance in application number; exact by blocking on four disjoint column sets). 185 links join 369 rows
          into 184 applicants (183 pairs, 1 triple). What differs is what a second application changes: the enquiry
          score (134 pairs), the credit score, the product (49), the income. The link is real: 130 pairs within 300
          numbers against 0 at lags of 20,001 to 20,300 numbers; the label travels: the pairs agree in 95.1% against
          74.5% that the features predict and 62.9% by chance; on the linked rows LightGBM reaches ROC AUC 0.871 with
          random folds and 0.841 with the pairs grouped (0.8403 on all rows either way; all 47 columns). The
          competition says "A resident of the city can submit only a single application form"; the pairs show
          otherwise. `applicant` is the smallest application number of the group (the column is split metadata,
          never a feature).
        - Dropped on the curator's call (Andrej, 2026-12-12): `dues_collected_after_default` (dues collected after a
          default where more than 500 was due) and the three default-severity columns (`default_severity_any_loan`,
          `default_severity_auto_loans`, `default_severity_education_loans`). The columns are collected after a
          default, so their timing against the application cannot be shown. The collections column is filled for 44%
          of the rows (37.7% default, against 14.3% when empty), mostly where a severity is recorded (28,692 of 42,626
          rows, against 6,489 of 37,374 without); within every risk decile of a LightGBM fit without it the filled
          rows default at the rate the model predicts (largest gap 2.9 points), a test that did not show a leak but
          cannot date the column. The four leave after the copy check and the applicant link, which compare all 47
          columns; 43 inputs remain. The drop costs LightGBM ROC AUC 0.8380 -> 0.8371 and `budgeted_selection_score`
          35.96 -> 35.94 points per row (task probe, the 9 shipped splits; SD across splits about 0.12 points).
        - Metric: the competition's own score, `budgeted_selection_score` (MET-4; Andrej, 2026-11-30). The official
          "Evaluation criteria" process the submitted order until a $50,000 budget for the 25,000-row leaderboard file
          runs out; on our folds the budget is scaled to $2 per scored row (MET-2), and the score is the points per
          row. From probabilities each row takes the label with the more expected points per dollar (a default only
          above p of about 0.45) and the rows are processed by that value, least risky first. On our folds the budget
          reaches the lowest-risk ~38% of the applications and every model labels them all non-default, so the score
          is the non-default share there. Over 11 models it ranks as ROC AUC does at Kendall tau 0.82 (5 of 55 pairs
          reversed) and separates models about three times less (median paired |t| 7.0 against 22.6).
        - Note (probe 17): the number format alone reaches ROC AUC 0.734; its best columns are
          `n_mortgages_missed_two_payments` (0.624, as much as its missingness alone), `n_lines_full_limit` (0.598)
          and `credit_on_cards_missed_one_payment` (0.591), values the bureau records for every row, not a recording
          that differs by class.
    """
    non_features = (
        NonFeature(
            "application_key",
            "identifier",
            "the competition's application number, contiguous over the file's order; orders applications, no calendar",
        ),
    )

    # Task
    target = "Default"
    problem_type = "binary_classification"
    metric = Metric.source(
        "budgeted_selection_score",
        original=(
            "the competition's budgeted processing score: applications processed in the submitted order, each with a "
            "0/1 default prediction, until a $50,000 budget for the 25,000-row file runs out; $5 for a predicted and "
            "actual non-default, $10 otherwise; +100 points for a correct non-default or a correct default, -50 for a "
            "default predicted as none, 0 for a false default; the leaderboard score is the points at that stop"
        ),
        reference=(
            "https://github.com/prakharpartha/AmEx--Analyse-This-2018/blob/496b92fed8b5b644fd1d511bdc507e6e15e2031f/"
            "Data/Evaluation%20criteria.docx"
        ),
        params={
            "budget_per_row": 2.0,  # $50,000 for the 25,000 applications of the leaderboard file
            "costs": [[5, 10], [10, 10]],  # true class (No, Yes) x label (No, Yes)
            "points": [[100, 0], [-50, 100]],
        },
    )
    grouping = Grouping(
        on="applicant",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is one applicant as the data show it: applications that agree on at least 44 of the 47 bureau
            and form values (curation notes); what differs is what a second application changes (the enquiry score in
            134 pairs, the credit score, the product in 49, the income). Each application is one underwriting
            decision, so the prediction is per row; no context, because at the second application the first one's
            12-month label is not yet known. Whole applicants are held out, so a repeat applicant's label never sits
            in training for their other application. Each application has its own 12-month label: 9 of the 184
            applicants with several applications have both labels.
        """,
    )
    accepted_check_warnings = {
        "task_group_labels_mismatch": (
            "Labels per application: each application is one underwriting decision with its own 12-month outcome; "
            "the group is the applicant rebuilt from the features (184 applicants with 2 or 3 applications), held "
            "out whole so a repeat applicant's other label never sits in training; 9 of the 184 have both labels."
        ),
    }
    splits_comment = """
        Grouped by the rebuilt applicant (LEAK-42 verdict 2; leaf L-FORCED.groups): 184 applicants hold 369 rows, the
        rest one row each. The link's chance rate: 130 pairs within 300 application numbers against 0 at lags of
        20,001 to 20,300; the labels of linked rows agree in 95.1% of pairs against 74.5% predicted from the features
        and 62.9% by chance; on the linked rows LightGBM reaches ROC AUC 0.871 with random folds against 0.841 with
        the pairs grouped (0.8403 on all rows either way). The application number is taken as an order (Andrej,
        2026-11-30): the later-numbered application of a repeat applicant carries the higher enquiry score in 156 of
        163 pairs, up to 5,000 numbers apart, in every third of the file; dated applications, or pairs whose direction
        reverses at long distances, would overturn it. A temporal split on it is not declared: the number has no
        calendar, so the 12-month label delay cannot be set as a gap (time basis).
    """

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        # Every cell as text: the missing codes are mapped in `_clean`.
        return pd.read_csv(raw_dir / "Training_dataset_Original.csv", dtype=str, keep_default_na=False)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.drop(columns=["index"])  # the re-upload's row number
        # Missing codes: "missing", "na", and N/A (an empty cell in the Kaggle copy); one code per column.
        df = df.replace(dict.fromkeys(MISSING_CODES, np.nan))
        numeric = [c for c in df.columns if c != "mvar47"]
        df[numeric] = df[numeric].apply(pd.to_numeric, errors="raise")
        df = df.rename(columns={**COLUMN_NAMES, "default_ind": self.target})
        df = decode(df, {"product": {"C": "charge card", "L": "lending card"}, self.target: {0: "No", 1: "Yes"}})
        # A form entered again: a copy of all 47 features within 300 application numbers of the previous copy goes
        # (13 groups, 16 rows); copies far apart are thin bureau files that share their 3-4 values, and stay.
        features = list(COLUMN_NAMES.values())
        df = df.sort_values("application_key", kind="stable")
        since_copy = df.groupby(features, dropna=False)["application_key"].diff()
        df = df[~(since_copy <= REENTRY_GAP)]
        # The same applicant applying again: rows linked at >= 44 of 47 equal features, grouped (curation notes).
        df = df.assign(applicant=_applicants(df, features))
        # CLEAN-11: an income of 990,999,999 (3 rows, off the 247.751 grid every other high income sits on) is a
        # placeholder, not an income; the rows stay.
        df["annual_income"] = df["annual_income"].mask(df["annual_income"] == INCOME_PLACEHOLDER)
        # Collected after a default (curator's call, 2026-12-12); only after the copy check and the link above.
        return df.drop(columns=POST_DEFAULT_COLUMNS)

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["product", "applicant"])


def _applicants(df: pd.DataFrame, features: list[str]) -> np.ndarray:
    """The applicant of each row: the smallest application number among the rows linked to it, as text.

    Two rows are linked when both have at least LINK_MIN_PRESENT of the features filled and at least LINK_MIN_EQUAL
    of them are equal (a missing value equals a missing value), at any distance in application number. A pair that
    differs in at most 3 of 47 columns agrees fully on one of the four disjoint column sets `features[k::4]`, so
    blocking on each set finds every such pair exactly. Applicants are the connected components of the links.
    """
    a = df[features].copy()
    a["product"] = (a["product"] == "charge card").astype(float)
    values = a.to_numpy(dtype=np.float64)
    filled = ~np.isnan(values)
    values = np.where(filled, values, MISSING_SENTINEL)
    full = np.flatnonzero(filled.sum(axis=1) >= LINK_MIN_PRESENT)
    candidates: set[tuple[int, int]] = set()
    for k in range(4):
        block = pd.DataFrame(values[np.ix_(full, list(range(k, len(features), 4)))])
        for idx in block.groupby(list(block.columns), sort=True).indices.values():
            if len(idx) > 1:
                candidates.update(itertools.combinations(sorted(full[idx].tolist()), 2))
    pairs = np.array(sorted(candidates), dtype=np.int64).reshape(-1, 2)
    i, j = pairs[:, 0], pairs[:, 1]
    linked = (values[i] == values[j]).sum(axis=1) >= LINK_MIN_EQUAL
    i, j = i[linked], j[linked]
    n = len(df)
    graph = coo_matrix((np.ones(len(i)), (i, j)), shape=(n, n))
    _, component = connected_components(graph, directed=False)
    sizes = np.bincount(component)
    # The links found on 2026-11-30: 185 pairs in 184 applicants of 2 or 3 rows, 369 rows.
    assert (len(i), int((sizes > 1).sum()), int(sizes[sizes > 1].sum())) == (185, 184, 369)
    first = pd.Series(df["application_key"].to_numpy()).groupby(component).transform("min")
    return first.astype("int64").astype(str).to_numpy()
