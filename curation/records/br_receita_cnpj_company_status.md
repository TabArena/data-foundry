---
unique_name: br_receita_cnpj_company_status
name: Brazil Receita Federal CNPJ open data
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Database Snapshot
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- 'Features: Read Later'
original_source: GOV Website
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://dadosabertos.rfb.gov.br/CNPJ/dados_abertos_cnpj/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: Brazil's register of companies (CNPJ), released monthly in 4 main and 6 lookup tables, holds closed establishments with their closure date and reason, so a "closed within N months" label sits in one release; but the features are as of the release, there are no financials, and the files moved in 2026, so the task is plausible and secondary.
- Source: Receita Federal do Brasil, "Dados Abertos do CNPJ", monthly releases. The record's link (dadosabertos.rfb.gov.br/CNPJ/dados_abertos_cnpj/) now serves a SERPRO file-share page, and the arquivos.receitafederal.gov.br path returned 404 (2026-12-17); a third-party project notes that the RFB changed the page and file paths at the end of January 2026 and that the files are listed in the dados.gov.br catalogue. Not previewed. Layout (from the RFB layout dictionary as described by third parties, not opened): `Empresas` (CNPJ base, name, legal nature, responsible's qualification, share capital, size, federal entity), `Estabelecimentos` (CNPJ base, order, check digits, head office or branch, trade name, `situação cadastral` with its date and reason, activity start date, main and secondary CNAE, address, phone, e-mail, special situation), `Sócios` (partner type, name, masked CPF or CNPJ, qualification, entry date, country, legal representative, age band), `Simples` (Simples and MEI options with dates), and lookups `Cnaes`, `Motivos`, `Municipios`, `Naturezas`, `Paises`, `Qualificacoes`.
- Tables and joins: `Empresas` 1:1 the company (entity, about 60M per the scout, not counted) 1:n `Estabelecimentos` 1:n `Sócios` 1:1 `Simples` on CNPJ base, plus 6 lookups: 10 tables, 4 that carry data. The merge is non-trivial (branches, partners and their entry dates to aggregate).
- Use case: a lender, supplier or KYC provider screens a company's risk of closing; fit approximate; target and window ours (the closure reason separates voluntary closure, merger and administrative closure for not filing, a choice to make). Collection `Samples: Over Time`, `Time: Dated` (activity start, status and partner-entry dates), `Target: Varying Delay`, `Entities: Recur` (a company's branches and partners), `Features: Read Later` (share capital, size, address and partners are current as of the release); type `Database Snapshot` (one extract per month, the company's attributes undated).
- Split: leaf [L-ORDER.windows] because [DB.meets] a whole population scored at a date, for what happens after it, with scoring dates rebuilt from earlier monthly releases; open: how far back past monthly releases are published (the as-of features depend on them).
- Siblings and duplicates: none of CNPJ (grep). Task family: `fr_sirene_bodacc_company_failure`, `uk_companies_house_dissolution` (this run), `american_companies_bankruptcy` (`Yes`). External collections: Base dos Dados and CNPJá mirrors (not checked).
- Papers and pages: the RFB open-data repository and layout PDF (not opened).
- Metric: none found, so the fallback `roc_auc` (MET-1); inputs none.
- Risks for /add-dataset: features as of the release for a label set earlier (LEAK-10; use earlier monthly releases as the feature source); administrative closures for missing declarations mean the label partly reads the company's filing behaviour; millions of MEI micro-entrepreneurs dominate; partners' names and masked CPFs are personal data (drop); the 2026 alphanumeric CNPJ. **How the data is fetched:** the files moved in 2026 to a SERPRO share whose script access was not tested; the licence was not verified.
- Priority: gap 0, use case 0 (ours), source + (RFB with a layout dictionary), shape + (millions of companies, 4 data tables with branches and partners), risk - (features as of the release, access moved).
