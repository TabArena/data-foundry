"""Curated dataset definition for `mortgage` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Metric,
    Source,
    TaskSummary,
    Temporal,
    TemporalSplits,
    drop_columns,
)

STATUS = {0: "active", 1: "default", 2: "payoff"}
"""The source's `status_time` codes ("Default (1), payoff (2), and nondefault/nonpayoff (0)") and our labels."""

LOAN_KEY = ["id", "orig_time", "balance_orig_time"]
"""A loan: a borrower id with its origination period and original balance. 59 ids carry two keys; 44 of them are one
mortgage whose origination period or balance is revised, the other 15 hold two mortgages."""

MAX_LTV = 300
"""An LTV (%) above which the balance conflicts with the original balance (CLEAN-11)."""

COPIED_IDS = [35310, 3020]
"""Borrower ids whose rows equal those of another id (35309, 3018) in every column, over 15 and 8 quarters."""

PLACEHOLDER_RATE = 37.5
"""The current interest rate of 44 loans in period 22, their first row, followed by rates of 6.1-6.5%."""

LOAN_STATE = ["balance_time", "interest_rate_time"]
"""The loan's own state on a row, replaced by its value at the loan's previous observation (the LTV is recomputed)."""

MACRO_LAGS = {"hpi_time": 2, "gdp_time": 2, "uer_time": 1}
"""Quarters back to the newest value of each macro column that is published when a quarter starts. The house price
index of a quarter's last month and a quarter's GDP growth come out one to two months after the quarter ends, the
unemployment rate of a quarter's first month in its second month."""

FIRST_PERIOD = pd.Period("2000Q2", freq="Q")
"""The calendar quarter of period 1: the only alignment under which the source's house price index and unemployment
rate match the public series (SPCS10RNSA, UNRATE), the index on a quarter's last month and the rate on its first."""

MARKET_RATE = "MORTGAGE30US.csv"
"""Freddie Mac's weekly 30-year fixed mortgage rate (Primary Mortgage Market Survey) from FRED; each week's value is
published on the Thursday it is dated, so a quarter's mean is known when the next quarter starts (lag 1)."""

REAL_ESTATE_FLAGS = {
    "REtype_CO_orig_time": "condominium",
    "REtype_PU_orig_time": "planned_urban_development",
    "REtype_SF_orig_time": "single_family",
}
"""The one-hot real-estate flags of the data page; a row with none of them set is `other`."""

ORIGINATION_FIELDS = ["Interest_Rate_orig_time", "mat_time", "FICO_orig_time", "LTV_orig_time"]
"""Origination fields that change within a loan (the interest rate in 2,313 loans, the maturity in 807, the credit
score in 366, the LTV in 18); each row takes the loan's first recorded value."""


def deduplicated(raw: pd.DataFrame) -> pd.DataFrame:
    """The raw rows with period 51's doubled records removed, keeping the event copy where two copies differ only in
    the status.
    """
    record = [c for c in raw.columns if c not in ("default_time", "payoff_time", "status_time")]
    return raw.sort_values("status_time", ascending=False, kind="stable").drop_duplicates(subset=record)


def quarterly_market_rate(weekly: pd.DataFrame, periods: pd.Index) -> pd.Series:
    """The mean of FRED's weekly 30-year fixed rate over the calendar quarter of each period (period 1 = 2000 Q2)."""
    quarter = pd.to_datetime(weekly["observation_date"]).dt.to_period("Q")
    mean = weekly.groupby(quarter)["MORTGAGE30US"].mean()
    calendar = [FIRST_PERIOD + int(p) - 1 for p in periods]
    return pd.Series(mean.reindex(calendar).to_numpy(), index=periods)


class Mortgage(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Will a mortgage default, be paid off, or stay active in the coming quarter?",
        use_case=(
            "At the start of each quarter, a lender scores every mortgage it holds for whether, during the quarter, "
            "it defaults, is paid off or stays active, as in the book's own out-of-time backtest; a loan that joins "
            "the book during a quarter is scored from then on, over the shorter rest of that quarter."
        ),
        row=(
            "One US mortgage in one quarter, for 50,000 borrowers observed from 2000 Q2 to 2015 Q1 (Credit Risk "
            "Analytics, Baesens et al. 2016): a closed book that ages, with a pool of seasoned loans added in 2013 Q1."
        ),
        predicted=(
            "The loan's status at the end of the quarter: active (93.29%), paid off (4.28%) or defaulted (2.44%)."
        ),
        known=(
            "The quarter, the loan's dates and origination terms (balance, rate, LTV, credit score, property), its "
            "balances at its previous two observations and their ratio, its "
            "rate and LTV at its previous observation, the macro figures and the market mortgage rate as published "
            "by the quarter's start, and the loan's rate minus that rate. In the quarter a loan joins the book only "
            "its dates and origination terms are known."
        ),
        split=(
            "Each test window is one quarter, in the three periods the book went through: 2015 Q1 in the calm years "
            "(the newest), 2012 Q2 in the recovery and 2009 Q3 in the crisis, each trained on every earlier quarter; "
            "a test loan's earlier quarters are in training, as for a lender scoring the loans it holds."
        ),
        changes=(
            "We use each loan's state at its previous observation (and its balance at the one before) and the economic "
            "figures as published by the quarter's start, since the own-quarter values partly record the event or come "
            "out later. Origination fields keep the loan's first value. We add the balance ratio and the market "
            "mortgage rate (FRED), and drop the last row of loans that leave early without a recorded event."
        ),
        fit="direct",
        fit_reason=(
            "Everything the model sees is known when the quarter starts, or when the loan joins the book during it "
            "(the GDP figures may carry later revisions; "
            "vintage unknown), the outcome falls within the quarter, and later quarters are tested, as in the book's "
            "backtest."
        ),
    )

    # Dataset
    unique_name = "mortgage"
    domain = "finance"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="http://www.creditriskanalytics.net/datasets-private2.html",
            license="Use only in conjunction with the Credit Risk Analytics textbooks; commercial use prohibited (the agreement "
            "on the book's download form, http://www.creditriskanalytics.net/datasets.html). Note: the site's terms "
            '(http://www.creditriskanalytics.net/terms.html) say "You must not: Republish material from Credit Risk '
            'Analytics [...] Redistribute content from Credit Risk Analytics".',
            year="2016",
            bibtex=r"""
                @book{baesens2016credit,
                  title={Credit Risk Analytics: Measurement Techniques, Applications, and Examples in {SAS}},
                  author={Baesens, Bart and R{\"o}sch, Daniel and Scheule, Harald},
                  publisher={John Wiley \& Sons},
                  address={Hoboken, NJ},
                  year={2016},
                  isbn={978-1-119-14398-7},
                  doi={10.1002/9781119449560}
                }

                @misc{fred_mortgage30us,
                  title={30-Year Fixed Rate Mortgage Average in the United States [MORTGAGE30US]},
                  author={{Freddie Mac}},
                  howpublished={retrieved from FRED, Federal Reserve Bank of St. Louis, https://fred.stlouisfed.org/series/MORTGAGE30US},
                  year={2026},
                  note={Primary Mortgage Market Survey, weekly; retrieved 2026-10-22}
                }
            """,
        ),
    )
    download_description = """
        We download mortgage_csv.rar from the data page of the book "Credit Risk Analytics" (Baesens, Roesch and
        Scheule, Wiley 2016) and extract mortgage.csv from it. The book's site asks for a name and an agreement on
        http://www.creditriskanalytics.net/datasets.html before it shows the data page; the file link itself needs no
        login. Any RAR extractor works (unrar from https://www.rarlab.com, unar, 7z, bsdtar). The page also offers the
        data in two SAS formats (mortgage_9.4.rar, mortgage_earliersas.rar).

        mkdir -p local-data-warehouse/mortgage
        wget -O local-data-warehouse/mortgage/mortgage_csv.rar http://www.creditriskanalytics.net/uploads/1/9/5/1/19511601/mortgage_csv.rar
        unrar x local-data-warehouse/mortgage/mortgage_csv.rar local-data-warehouse/mortgage/
        rm local-data-warehouse/mortgage/mortgage_csv.rar

        sha256 of mortgage_csv.rar: 1ce1c9be8d9a86edef040ca54c392bbfd609354a852507db63f20776a0b88924
        sha256 of mortgage.csv: f8e819eb02a3bfb575d927c878e921faf6c0751e2e19056100e7e9dee76cc1a8 (68,397,638 bytes)

        The market mortgage rate comes from FRED (Federal Reserve Bank of St. Louis), series MORTGAGE30US: Freddie
        Mac's weekly 30-year fixed rate from its Primary Mortgage Market Survey (https://fred.stlouisfed.org/series/MORTGAGE30US).
        No login is needed.

        wget -O local-data-warehouse/mortgage/MORTGAGE30US.csv "https://fred.stlouisfed.org/graph/fredgraph.csv?id=MORTGAGE30US"

        The file grows by one row a week, so its checksum changes; we use the weeks of 1999 Q4 to 2014 Q4 only. sha256
        of the copy downloaded on 2026-10-22 (2,899 weeks, 1971-04-02 to 2026-10-15):
        869ba44fd0e3633fcb57f0c782875e340b272b21895abb9f581c3f269a4d730c (46,979 bytes)
    """
    curation_comments = """
        We start with mortgage.csv from the data page of the book Credit Risk Analytics (Baesens, Roesch and Scheule 2016): one row per loan and period for 50,000 US mortgage borrowers.

        - Prediction point: the start of each quarter. A lender scores every loan it still holds for whether, during the quarter, the loan defaults, is paid off or stays active. A loan that joins the book during a quarter is scored from the day it joins, over the shorter rest of that quarter (Lennart, 2026-10-22; USE-3): 8,132 rows with `time == orig_time` (37 in the test windows), and in the same way the first panel row of every loan that enters the pool during a quarter. On these rows only the dates and the origination terms are known; the lagged loan state is missing. US lenders book an expected-loss allowance (CECL) from the day a loan joins the book.
        - Target: `status`, the source's `status_time`, as `default`, `payoff` and `active` (the competing-risks form of the book's R Companion, chapter 11; unverified, we found no copy of the R Companion); we drop its indicator columns `default_time` and `payoff_time`. The source does not state its default definition.
        - Note: a binary default-only companion (`default_time` scored by ROC AUC, as in the book's chapter 6 models and chapter 13 backtest) might be reasonable in the future; for now the curator keeps the three classes alone (Lennart, 2026-10-22).
        - Label not recorded, rows dropped (LEAK-25, CLEAN-15): 501 loans leave the data before period 60 without an event, and the codebook says observations are censored when borrowers refinance; it does not say which exits those are, so the last row's label is unknown. We drop these 501 last rows (8 in the test windows; 36 have a zero balance, against 2 of 533,608 other active rows). 58 of them end a loan key whose id continues under another key (all in train).
        - The loan's balance, interest rate and LTV come from its previous observation (`*_lag_1`), and its balance also from the observation before (`balance_time_lag_2`): on an event row the row's own state partly records the event (decision table), and the earlier state is what the lender knows (garments_worker_productivity precedent). The data has no delinquency field, so the payment history comes only through the two balances (a balance that stops amortising).
        - Added column `balance_ratio_lag_1_to_2`, `balance_time_lag_1 / balance_time_lag_2` (missing when the balance two observations back is missing or zero): a balance that stops falling stands in for a missed payment, the days-past-due field a lender has and the data lacks (CLEAN-19; Lennart, 2026-10-22). The information is in the two raw balances, but untuned LightGBM does not find it there: in the mediator's runs (periods 60 / 59 / 58, the test windows until 2026-11-11, as for every LightGBM figure of these notes) the raw `balance_time_lag_2` alone moved the 3-class log loss from 0.1200 / 0.1321 / 0.1359 to 0.1201 / 0.1315 / 0.1357, the ratio to 0.1179 / 0.1271 / 0.1287, and the default ROC AUC from 0.57-0.66 to 0.76 / 0.85 / 0.82. On the shipped columns: log loss 0.1180 / 0.1274 / 0.1293 and default ROC AUC 0.75 / 0.84 / 0.81, against 0.1201 / 0.1327 / 0.1364 and 0.57 / 0.68 / 0.59 without the ratio.
        - Added columns from outside the source (Lennart, 2026-10-22: "this sounds like a good way to make the data better"): `market_rate_30y_lag_1`, the mean of Freddie Mac's weekly 30-year fixed mortgage rate (FRED series MORTGAGE30US, Primary Mortgage Market Survey) over the calendar quarter before the predicted one, and `rate_minus_market_rate_lag_1`, the loan's rate at its previous observation minus it: the refinance incentive that drives payoffs. Each weekly value is published on the Thursday it is dated, so the previous quarter's mean is known when the quarter starts (lag 1). Periods map to calendar quarters with period 1 = 2000 Q2, the one alignment under which the source's house price index and unemployment rate match the public series. Licence: FRED marks the series "Copyrighted: Citation Required" ("Copyright, 2016, Freddie Mac. Reprinted with permission"; data "as is", no warranties); the citation is in the bibtex. On the shipped columns, dropping the two market columns changes the log loss by -0.0003 / +0.0007 / -0.0005 (periods 60 / 59 / 58; no clear gain for untuned LightGBM).
        - The macro columns hold the predicted quarter's own values (as the book's PD models use them), published during or after it. We use the newest values published when the quarter starts: unemployment one quarter back, GDP growth and the house price index two quarters back (decision table).
        - Note: the GDP figures may carry later revisions; their vintage is unknown (period 60: 2.84 in the file, 4.0 in FRED's current release). Dropping `gdp_time_lag_2` changes LightGBM's log loss by -0.0007 to -0.0001 over periods 58 to 60, the three test windows until 2026-11-11, so no revision signal reaches the score.
        - `LTV_time_lag_1` follows the source's formula with the previous balance and the index two quarters back. `hpi_orig_time` is published two quarters after origination; until then it is missing and the LTV keeps the house value at origination.
        - Period 51 is doubled for 312 loans: we drop the exact copies. Where two copies differ only in the status (7 loans), we keep the payoff copy: all 7 loans end at period 51, so the second copy is damage to the file, not an ambiguous label (an exception to LEAK-20, Lennart, 2026-10-22) (a departure from LEAK-20, which drops both copies; open for the curator).
        - An origination interest rate, original balance or current interest rate of 0 becomes missing (89,990, 270 and 25 rows); the source's `LTV_time` is missing on exactly the 270 zero original-balance rows. A current rate of 37.5% becomes missing: 44 loans hold it in period 22, on their first row, and 6.1-6.5% from the next row on, so it is a placeholder.
        - We drop `id`, the borrower id in file order. 59 ids carry two keys (origination period and original balance): 44 of them are one mortgage with a revised origination field, the other 15 hold two mortgages. A loan is an id with its origination period and original balance; this key only finds a loan's previous observations.
        - Ids 35310 and 3020 equal ids 35309 and 3018 in every column over 15 and 8 quarters: we drop them (23 rows, periods 24 to 41; one would fall in the test window of period 38). Kept: 12 rows from 6 pairs of ids that match in one quarter only, separate loans on the same terms (2 pairs differ in the status).
        - The three real-estate flags (at most one set per row) become one category `real_estate_type`, `other` where none is set.
        - Note: `time`, `orig_time`, `first_time` and `mat_time` stay period numbers; the periods are quarters from 2000 Q2 to 2015 Q1.
        - Origination fields held at the loan's first recorded value (Andrej, 2026-11-27): the source rewrites `Interest_Rate_orig_time`, `mat_time`, `FICO_orig_time`, `LTV_orig_time` and the property type inside a loan, and on 3,108 of the 3,269 changed rates the new value is the row's own-quarter rate, the value the lagged columns leave out. Each row now takes the loan's first recorded (non-missing) value of the four numeric fields and the loan's first property type, so the rate's missing flag no longer moves within a loan (it moved in 1,397 loans, and payoff was 7.95% on those flip rows against 2.52% on the loan's other rows). Before the change, 33,457 of the 621,653 rows (3,084 loans; 3,450 of the 33,356 test rows) held a value of one of these five fields that differs from the loan's first recorded one: 24,190 rows for the interest rate (2,313 loans), 8,988 for `mat_time` (807), 4,248 for the credit score (366), 297 for the LTV (18) and 766 for the property type (54 loans). Loans whose rate is missing on every row stay missing. The LightGBM figures of these notes were measured before this change.
        - Impossible balances become missing (CLEAN-11; Lennart, 2026-10-22): 38 rows whose source `LTV_time` is above 300% (up to 803.5%) carry a balance far above the loan's original balance (570,000 on an original 60,495). We mask the balance before it is lagged, so the 37 `LTV_time_lag_1` values above 300% and the lag-2 balances and ratios built from those balances are missing; the highest LTV left is 261.4%.
        - Note: unlike the book's retired HMEQ data (homeq_default_prediction), the loans show no generation artefacts (label-free nearest-neighbour distance: ROC AUC 0.52 for default, HMEQ 0.92).
        - Split: temporal, one quarter per window, like the book's out-of-time backtest: periods 60, 49 and 38, the calm years, the recovery and the crisis (CC 2026-11-11; splits comment). Train and test are a closed book that ages, with a pool of 1,728 seasoned loans added at period 52, so a test window stands for a run-off book, not a lender's book with new loans.
        - Note (measured on periods 60, 59 and 58, the test windows until 2026-11-11): the task probes flag `drift_baseline` and `one_feature` (the single feature is `time`): 74-83% of LightGBM's gain over the all-history class shares is the quarter's overall event rate. The task stays: estimating the quarter's level is part of a PD model's job, and log loss is a proper score that rewards getting it right. With the balance ratio the level is 61-75% of the gain. LightGBM trained on the full train side also beats the previous quarter's class shares in each window (log loss 0.1180, 0.1274, 0.1293 against 0.1251, 0.1385, 0.1394 in periods 60, 59, 58).
        - Potential leak, kept on purpose (an evaluation channel, LEAK-9; the later-rows probe, 2026-11-30): a loan's rows end at its default or payoff, so a test loan's later quarters in the shipped frame say it was still active. In the windows of periods 49 and 38, 95.9% and 93.0% of the test rows have a later row of their loan (the loan rebuilds from its origination fields; no id is needed), and the number of later rows ranks the outcome at ROC AUC 0.999 and 0.993 (the number of earlier rows: 0.61); a per-loan count of later rows cut log loss from 0.179 and 0.276 to 0.025 and 0.032 (review issue 17). The newest window, period 60, has no later rows. A model fit on a split's two sides and given each test row alone cannot read it, so the score is honest. Protocol: each test row is predicted from the training rows and its own features only; no feature or model step may read rows outside the split's two sides, such as a per-loan row count built over the whole frame.
    """

    # Task
    target = "status"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "The book uses the data for many PD/LGD examples with assorted diagnostics (ROC/AUC for binary default, "
            "calibration plots), not one metric for this three-outcome task."
        )
    )

    # Splits
    splits_comment = """
        The book's own out-of-time backtest fits on the periods before 60 and tests on period 60 (R Companion code,
        chapter 13, "Backtesting PD at level 1": `mortgage[mortgage$time < 60, ]` against
        `mortgage[mortgage$time > 59, ]`; unverified, we found no copy of the R Companion). We simulate a model that is
        refit every quarter and scores the loans active in the next one: 3 test windows of one period each, each trained
        on all earlier periods. One quarter is the book's backtest window and the label's own horizon (the loan's status
        at the end of the quarter), and the use case scores the book at every quarter's start; no source gives a refit
        cadence (the horizon checked, CC 2026-11-11). The windows, newest first (CC 2026-11-11): period 60 (2015 Q1),
        the book's backtest quarter, in the calm years (0.5% of the loans default and 1.8% are paid off in the
        quarter); period 49 (2012 Q2), in the recovery (2.1% and 1.9%); and period 38 (2009 Q3), in the crisis (4.4% and
        2.4%; its train side defaults at 2.5% a quarter). The 26 quarters from 2008 Q4 (period 35) on keep half the rows
        for training; the three windows are spread over them 11 quarters apart, so they fall in three regimes, three
        years and three different quarters of the year, instead of the three newest, calm quarters. Test 8,004, 9,431
        and 15,921 loan-quarters, train 613,649, 513,686 and 376,900 (98.7%, 82.6% and 60.6% of the rows): the book is
        a closed panel that ages, so an older window holds more and younger loans and its train side covers fewer
        years. A test quarter's loans have their earlier quarters in train (99.4%, 99.7% and 99.98% of the test rows),
        as for a lender scoring the loans it holds. The status of a quarter is known when the next one starts, so
        every training label is known at the cutoff and there is no gap.
    """
    split_leaf = "L-ORDER.windows"
    temporal = Temporal(
        on="time",
        splits=TemporalSplits(window=1, unit="unique", cutoffs=(60, 49, 38)),
        horizon=1,  # one period, a quarter
        horizon_unit="steps",
        time_unit="quarters",
    )

    def _load_raw(self, raw_dir: Path) -> dict[str, pd.DataFrame]:
        return {"loans": pd.read_csv(raw_dir / "mortgage.csv"), "market_rate": pd.read_csv(raw_dir / MARKET_RATE)}

    def _clean(self, raw: dict[str, pd.DataFrame]) -> pd.DataFrame:
        loans = raw["loans"]
        # Period 51 is doubled for 312 loans: keep one row per record, and the event copy where the two copies differ
        # only in the status.
        df = deduplicated(loans)

        # Two ids copy another id row for row: keep the first id.
        df = df[~df["id"].isin(COPIED_IDS)].copy()

        # Number the loans (an id with its origination period and original balance) before the zeros become missing.
        df["loan"] = df.groupby(LOAN_KEY, sort=False).ngroup()

        # Proxy missing values: an origination rate, original balance or current rate of 0.
        for column in ["Interest_Rate_orig_time", "balance_orig_time", "interest_rate_time"]:
            df[column] = df[column].mask(df[column] == 0)
        df["interest_rate_time"] = df["interest_rate_time"].mask(df["interest_rate_time"] == PLACEHOLDER_RATE)

        # The origination fields hold the loan's first recorded value on every row: the source rewrites them inside a
        # loan (on 3,108 of the 3,269 changed rates the new value is the row's own-quarter rate), and whether the rate
        # is filled moves with the outcome. A loan's property type is its first row's, as it cannot change mid-life.
        df = df.sort_values(["loan", "time"], kind="stable")
        by_loan = df.groupby("loan", sort=False)
        for column in [*ORIGINATION_FIELDS, *REAL_ESTATE_FLAGS]:
            df[column] = by_loan[column].transform("first")

        # A balance that puts the source's own LTV above 300% conflicts with the original balance (570,000 on an
        # original 60,495): impossible, so it becomes missing before it is lagged (CLEAN-11).
        df["balance_time"] = df["balance_time"].mask(df["LTV_time"] > MAX_LTV)

        # The loan's balance at its previous-but-one observation, and its balance and rate at its previous
        # observation, in place of the row's own state.
        df = df.sort_values(["loan", "time"], kind="stable")
        df["balance_time_lag_2"] = df.groupby("loan", sort=False)["balance_time"].shift(2)
        df[LOAN_STATE] = df.groupby("loan", sort=False)[LOAN_STATE].shift(1)

        # The ratio of the two lagged balances: about 1 when a payment was missed (the data has no delinquency field).
        lag_2 = df["balance_time_lag_2"].mask(df["balance_time_lag_2"] == 0)
        df["balance_ratio_lag_1_to_2"] = df["balance_time"] / lag_2

        # The last row of a loan that leaves the panel before its last period without an event: the exit was not
        # recorded (the source says loans are censored when borrowers refinance), so the row's label is unknown.
        last = df.groupby("loan", sort=False).cumcount(ascending=False) == 0
        df = df[~(last & (df["status_time"] == 0) & (df["time"] < loans["time"].max()))]

        # The macro values as published when the quarter starts (the source holds one value per period).
        assert (df.groupby("time")[list(MACRO_LAGS)].nunique() == 1).all().all()
        macro = df.groupby("time")[list(MACRO_LAGS)].first()
        for column, lag in MACRO_LAGS.items():
            df[column] = (df["time"] - lag).map(macro[column])

        # The market's 30-year fixed rate of the previous calendar quarter (published by the quarter's start), and the
        # loan's rate at its previous observation minus it: the refinance incentive.
        market = quarterly_market_rate(raw["market_rate"], pd.Index(sorted(df["time"].unique())) - 1)
        df["market_rate_30y_lag_1"] = (df["time"] - 1).map(market)
        df["rate_minus_market_rate_lag_1"] = df["interest_rate_time"] - df["market_rate_30y_lag_1"]

        # The LTV of the previous balance, by the source's formula (balance over the value at origination moved with
        # the house price index) with the index as published. The origination quarter's index is published two
        # quarters later; until then it is missing and the house keeps its value at origination.
        published = df["time"] - df["orig_time"] >= 2
        df["hpi_orig_time"] = df["hpi_orig_time"].where(published)
        index_change = (df["hpi_time"] / df["hpi_orig_time"]).where(published, 1.0)
        house_value = df["balance_orig_time"] / (df["LTV_orig_time"] / 100) * index_change
        df["LTV_time"] = df["balance_time"] / house_value * 100
        lagged = [*LOAN_STATE, "LTV_time"]
        df = df.rename(
            columns={**{c: f"{c}_lag_1" for c in lagged}, **{c: f"{c}_lag_{k}" for c, k in MACRO_LAGS.items()}}
        )

        # The one-hot real-estate flags as one category, in place of the first flag.
        flags = list(REAL_ESTATE_FLAGS)
        df[flags[0]] = np.select(
            [df[flag] == 1 for flag in flags], list(REAL_ESTATE_FLAGS.values()), default="other"
        ).astype(object)
        df = df.rename(columns={flags[0]: "real_estate_type"})

        # The target: the status of the period, with readable labels.
        df["status_time"] = df["status_time"].map(STATUS)
        df = df.rename(columns={"status_time": self.target})
        return drop_columns(df, ["id", "loan", "default_time", "payoff_time", *flags[1:]])

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        # investor_orig_time is a 0/1 flag (CLEAN-14)
        return FeatureTypes(categorical=["real_estate_type", "investor_orig_time"])

    def _decisions(self, raw: dict[str, pd.DataFrame], df: pd.DataFrame) -> list[Decision]:
        # How the row's own balance moves on event rows against the loan's previous row.
        frame = deduplicated(raw["loans"]).sort_values([*LOAN_KEY, "time"], kind="stable")
        ratio = frame["balance_time"] / frame.groupby(LOAN_KEY, sort=False)["balance_time"].shift(1)
        rows = frame.assign(ratio=ratio)[ratio.notna()]
        test_periods = sorted(self.temporal.splits.cutoffs, reverse=True)
        rows = rows.assign(
            period=np.where(rows["time"].isin(test_periods), "test periods (60, 49, 38)", "other periods"),
            status=rows["status_time"].map(STATUS),
        )
        table = rows.groupby(["period", "status"]).agg(
            rows=("ratio", "size"),
            zero_balance=("balance_time", lambda s: f"{(s == 0).mean():.2%}"),
            balance_down_over_5pct=("ratio", lambda s: f"{(s < 0.95).mean():.1%}"),
            balance_unchanged=("ratio", lambda s: f"{(s == 1).mean():.1%}"),
        )
        windows = df[df["time"].isin(test_periods)].groupby("time")[self.target].value_counts().unstack()
        windows.index.name = "test period"
        own = raw["loans"].groupby("time")[list(MACRO_LAGS)].first()
        used = df.groupby("time")[[f"{c}_lag_{k}" for c, k in MACRO_LAGS.items()]].first()
        macro = pd.concat([own.add_suffix(" (own quarter)"), used], axis=1).loc[test_periods].round(3)
        macro.index.name = "test period"
        return [
            Decision(
                "A loan's balance, LTV and rate come from its previous observation",
                "On an event row the row's own balance records the event (a paid-off or sharply reduced balance, a "
                "balance left unchanged by the missed payments that make a default). At the start of a quarter a "
                "lender knows the loan's state at its previous observation.",
                table,
            ),
            Decision(
                "Temporal split: three quarters, each trained on all earlier quarters",
                "The book's backtest trains on the periods before 60 and tests on period 60, in the calm years; periods "
                "49 and 38 add a quarter of the recovery and one of the crisis. A lender scores the loans it holds, so "
                "a test quarter's loans have their earlier quarters in train.",
                windows,
            ),
            Decision(
                "Macro values as published when the quarter starts",
                "The source's macro columns hold the quarter's own values (the house price index of its last month, "
                "the unemployment rate of its first month, its GDP growth), published during or after the quarter. "
                "The model sees the unemployment rate one quarter back and the GDP growth and house price index two "
                "quarters back.",
                macro,
            ),
        ]
