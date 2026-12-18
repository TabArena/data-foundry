---
unique_name: fr_sirene_bodacc_company_failure
name: France SIRENE + BODACC (company insolvency)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: GOV Website
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.data.gouv.fr/datasets/base-sirene-des-entreprises-et-de-leurs-etablissements-siren-siret
- https://www.data.gouv.fr/datasets/bodacc
- https://bodacc-datadila.opendatasoft.com/explore/dataset/annonces-commerciales/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: France's business register (SIRENE, INSEE) with dated history files for legal units and establishments, joined on SIREN to the BODACC's 3.39M collective-procedure notices (DILA) since 2008: whether a company enters insolvency proceedings within a year, from its structure, establishments and change history as of a reference date; feature-poor without financials, but the histories allow honest as-of features.
- Source: INSEE, "Base Sirene des entreprises et de leurs établissements (SIREN, SIRET)", data.gouv.fr (licence `lov2`, Licence Ouverte 2.0; modified 2026-12-14): monthly stock files `StockUniteLegale` (990 MB zipped), `StockEtablissement` (2.9 GB), `StockUniteLegaleHistorique` (1.28 GB), `StockEtablissementHistorique` (1.26 GB), `StockEtablissementLiensSuccession` (122 MB), `StockDoublons`, in CSV and Parquet, with documentation; NAF 2025 replaces NAF 2008 from January 2027. DILA, "BODACC", data.gouv.fr (`fr-lo`): announcements of the commercial courts' registries, including "les procédures collectives et les avis de dépôt des comptes des sociétés", BODACC A, B and C, via an API and historical XML flows. The API (2026-12-17) counts 3,394,214 announcements of family `collective` (procédures collectives), each with publication date, court, department, SIREN (`registre`) and a judgement field (nature and date).
- Tables and joins: `StockUniteLegale` 1:1 the legal unit (entity; tens of millions including ceased units, not counted), `StockUniteLegaleHistorique` 1:n (dated periods of name, legal category, activity, employer status, administrative state), `StockEtablissement` 1:n and `StockEtablissementHistorique` 1:n on SIREN, `LiensSuccession` (transfers between establishments), BODACC announcements 1:n on SIREN (collective procedures: the label; filings of accounts and modifications: features before the reference date): 5-6 tables, non-trivial merge (establishment counts and moves, change histories, prior notices).
- Use case: a lender, trade-credit insurer or supplier rates a company's risk of insolvency; fit approximate (the source names no prediction); target written by the curation: the opening of a redressement or liquidation judiciaire within 12 months of a reference date, which BODACC dates per SIREN. Collection `Samples: Over Time`, `Time: Dated` (creation dates, history periods, BODACC dates), `Target: Varying Delay`, `Entities: Recur` (a unit's establishments and periods); type `Dated Event Log` (open between that and `Database Snapshot`: the stock is one extract, but every history row and notice records its date).
- Split: leaf [L-ORDER.windows] because [DB.meets] or [LOG.meets] a population scored at reference dates for what follows, with the reference dates rebuilt from the history files; open: whether the history files record every field a feature needs (the workforce band carries its own year only in the stock).
- Siblings and duplicates: none of SIRENE or BODACC (grep; `pricing_game_2017_french_mtpl` mentions INSEE for other data). Task family: `american_companies_bankruptcy` (`Yes`), `polish_companies_bankruptcy` (`No (Retired)`), `br_receita_cnpj_company_status` and `uk_companies_house_dissolution` (this run). External collections: none found.
- Better data: a complement rather than a replacement: INPI's open annual accounts (RNE "comptes annuels", balance sheets of companies that do not opt for confidentiality) would add financials on SIREN; access by an INPI account (not checked).
- Papers and pages: the INSEE documentation of the stock and history files; the DILA BODACC presentation PDFs (not opened); Banque de France's company-failure statistics use the same judgements.
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: features read from the current stock for a past reference date leak a later state (use the history files; LEAK-10); ceased units whose closure follows the procedure (`etatAdministratif` C) are the outcome, not a feature; BODACC matching by SIREN (individual entrepreneurs, registry codes); class imbalance (a small yearly insolvency rate); size (sample units, row budget); the NAF 2025 switch. Open, Licence Ouverte; a script can fetch both (the BODACC export or API, the SIRENE stable URLs).
- Priority: gap 0, use case 0 (ours), source + (INSEE and DILA, documented), shape + (millions of companies, 5-6 tables with histories), risk - (our own target, thin features without accounts).
