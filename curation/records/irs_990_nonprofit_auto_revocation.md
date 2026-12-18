---
unique_name: irs_990_nonprofit_auto_revocation
name: IRS Form 990 e-file data (990, 990-EZ, 990-PF with schedules) plus IRS Exempt Organizations Business Master File
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: finance
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.irs.gov/newsroom/irs-makes-electronically-filed-form-990-data-available-in-new-format
- https://registry.opendata.aws/irs990/
- https://www.irs.gov/charities-non-profits/form-990-series-downloads
- https://www.irs.gov/charities-non-profits/tax-exempt-organization-search-bulk-data-downloads
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: whether a US tax-exempt organization loses its exemption by automatic revocation (no 990-series return or notice for three consecutive years) after its last e-filed return, from its yearly returns and schedules; the IRS publishes the revocation list with dates and the e-file XML by year, but the label is defined by the absence of filings, the relational tables must be parsed from XML, and small organizations (990-N) never enter the e-file data.
- Source: IRS, Form 990 Series Downloads (read 2026-12-17): XML e-file returns with a CSV index per year, 2019-2026 on irs.gov (the AWS copy, 2011 onward, was deprecated after 2021); Tax Exempt Organization Search bulk downloads: Automatic Revocation List (pipe-delimited, "for not filing a Form 990-series return or notice for three consecutive years", with the revocation date; entries of 2020-04-01 to 07-14 carry a wrong date, the correct one 2020-07-15), Publication 78, Form 990-N e-Postcard; the Exempt Organizations Business Master File (one row per EIN) separately. No licence stated. Tables the task needs, on EIN: BMF (entity: organization; ~1.9M exempt organizations, unverified) 1:n returns (one per tax year: 990, 990-EZ, 990-PF header and parts), 1:n repeating groups parsed from the XML (officers and compensation Part VII, grants Schedule I, related organizations Schedule R, ...), revocation list (label), 990-N notices (1:n, the small filers' "notice"): 4-6 tables after parsing; the schedules are nested XML, not published tables (count of usable groups unverified). Entity: organization at its last return, ~300-500k e-filed returns a year (scout). Merge non-trivial (yearly financial history, officer and grant groups).
- Use case: a funder, donor-advised fund or state charity regulator screening grantees for lapse; a reading; fit approximate. Collection `Samples: Over Time` (tax years), `Time: Dated` (tax period, revocation date, posting date), `Target: Varying Delay` (three missed filing years, then posting), `Entities: Recur` (an organization's returns each year); type `Panel Data`.
- Split: leaf [L-ORDER.windows] because [PAN.when] after, [PAN.units] the same organizations, [PAN.calendar] shared tax years; open: e-filing became mandatory only for tax years from mid-2020 (Taxpayer First Act), so earlier gaps in e-files are paper filings, not non-filing; with returns from 2019 and a 3-year lapse, labels are complete only for last returns of about 2019-2021 (few windows).
- Siblings and duplicates: `uk_charity_register_removal` (`TBD -> Yes`, 2: removal of charities in England and Wales; the same task, another regulator, 13 published tables). Not a duplicate.
- Better data: quick look only: GivingTuesday's 990 Data Commons (parsed e-file data 2011 onward with a column concordance; not opened) would give the earlier years and parsed tables; no record.
- Papers and pages: the IRS download pages, Publication 5891 (dataset guide, not opened); nonprofit-failure literature (Searing; not read).
- Metric: none found, so the fallback `roc_auc` (MET-1).
- Risks for /add-dataset: the label is the absence of three filings, so the last return is by construction the last input; organizations that dissolve and notify (a final return) are not revoked (exclude or a second class); reinstatements (not in the list's fields) blur the label; e-file coverage before 2020 is partial; XML schemas change by year (a parser per version); officer names dropped. Open downloads, no account; a script can fetch the zips, but XML-to-table parsing is the main build.
- Priority: gap 0, use case 0 (a reading), source + (IRS pages and guide), shape + (hundreds of thousands of organizations, yearly history), risk - (absence-defined label, short e-file history).
