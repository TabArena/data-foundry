---
unique_name: berka_czech_bank_loan_status
name: PKDD'99 Financial (Berka) / Czech bank loans
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Target: Revised Later'
original_source: Other
year: '1999'
collection_period: 1993-1998
domain: finance
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://relational.fel.cvut.cz/dataset/Financial
- https://sorry.vse.cz/~berka/challenge/pkdd1999/berka.htm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: the classic real relational bank database (8 tables, loan status from the account's transaction history), but only 682 loans and 76 bad ones, so `Too Small` is the open question.
- Source: PKDD'99 Discovery Challenge, Petr Berka (University of Economics, Prague), 1999, data of a Czech bank, anonymised; mirrored by the CTU Prague Relational Learning Repository ("Financial", Motl and Schulte, arXiv 1511.03086). As published (from search snippets and write-ups; both the PKDD page and the CTU page timed out from here): 8 tables, account (4,500), client (5,369), disp (5,369), order (6,471), trans (about 1.06M), loan (682), card (892), district (77); about 1.09M rows in total (CTU). Target `loan.status`: A finished OK, B finished unpaid, C running OK, D running in debt (606 good vs 76 bad when A+C vs B+D). Tables the task needs and joins: loan N:1 account (`account_id`, one loan per account); account 1:N trans and 1:N order (histories to aggregate, cut at `loan.date`); account 1:N disp N:1 client, disp 1:N card (owners and cards); account N:1 district and client N:1 district (lookups). 6 to 8 tables, entity the loan, 682 rows; the merge is non-trivial (a transaction history per account, as-of the loan date).
- Use case: the bank decides at the loan start whether to grant it (the CTU page's standard task: predict the outcome of finished loans, A vs B, "at the time of the loan start"; the PKDD page's own words are about telling good from bad clients, "whom to watch carefully"); fit approximate (the source is a discovery challenge, no fixed task). Collection: loans granted 1993-1998 with a date per loan (`Samples: Over Time`, `Time: Dated`); finished loans carry their outcome after a varying term (`Target: Varying Delay`), running loans (C, D) carry their state at the end of the data (`Target: Revised Later`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the loan date) because new loans after the data ([LOG.meets]) and a recorded date ([ORDER.order] yes); open: whether three windows of 682 loans with 76 bad ones (31 among the 234 finished loans) hold the scored units SPLIT-14 asks for ([ORDER.windows], else [ORDER.exception] or the forced step), and whether running loans enter at all.
- Siblings and duplicates: none in `curation/records/` (grep berka, pkdd, Financial, relational.fel); the other CTU records of this run (`ctu_thrombosis_collagen` is the other PKDD'99 set, a different database). External collections: CTU relational repository, ReDeLEx (`ctu-financial`), getML's `load_loans`.
- Better data: quick look only (data scouts covered the search): no larger public bank database with loan outcomes and account histories found; the CTU's other bank-like databases (CS, Credit) are synthetic.
- Papers and pages: Berka, "Guide to the Financial Data Set" (PKDD'99); KDnuggets 99:09 announcement; Motl and Schulte 2015 (CTU repository); many relational-learning papers use it (ReDeLEx, getML).
- Metric: none found from the source (a discovery challenge; the PKDD page lists no evaluation; CTU lists the task only); the fallback `roc_auc` (MET-8); inputs the loan date for the split (ships).
- Risks for /add-dataset: features must be cut at `loan.date`: `trans.balance` and loan repayments after the start give the outcome away (CTU warns that ignoring this inflates accuracy; LEAK checks); the label for running loans is not final (USE-3); 682 rows and 76 positives (TP-9, `Too Small`); district demographics are one read of 1995/1996 (`Features: Read Later` possible). Licence/access: no licence found; open download without sign-in (CTU public MariaDB server, the PKDD page's ASCII files), not re-checked today because both hosts were unreachable from here.
- Priority: gap 0 (finance, binary), use case + (loan decision at the start, stated by CTU), source + (Berka's guide, CTU repository), shape 0 (682 loans, below about 1,000 units; 6-8 tables), risk - (temporal leak through balances, tiny positive count). Joins are what this run asks for and are not counted as a risk.
