---
unique_name: br_tse_candidates_election
name: Brazil TSE electoral open data (candidates, assets, results)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: GOV Website
domain: social science
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://dadosabertos.tse.jus.br/
- https://dadosabertos.tse.jus.br/dataset/candidatos-2022
- https://dadosabertos.tse.jus.br/dataset/candidatos-2024
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: Brazil's electoral court publishes every candidacy since the 1990s with the candidate's profile, declared assets, campaign accounts and the result; elected or not, from the registration file and the asset declarations, is a clear binary target with real child tables, in a thin domain; the outcome depends on the other candidates of the same race.
- Source: Tribunal Superior Eleitoral, Portal de Dados Abertos (dadosabertos.tse.jus.br, CKAN, 190 datasets), licence Creative Commons Attribution on the candidate and accounts datasets (CKAN API, 2026-12-17). "Candidatos - 2022": `consulta_cand_2022.zip` (per state plus `BRASIL`, with `leiame.pdf`), `consulta_cand_complementar`, `bem_candidato` (assets), `consulta_coligacao`, `consulta_vagas`, `motivo_cassacao`, `rede_social_candidato`; "Prestação de Contas Eleitorais - 2022": candidates' and parties' accounts, bank statements, FEFC and party-fund allocations; "Resultados - 2022" separately. Previewed `consulta_cand_2022_BRASIL.csv` (2026-12-17): 29,321 rows x 50 columns (election, office, `SQ_CANDIDATO`, party, federation and coalition, candidacy status, birth state and date, gender, education, marital status, race, occupation, `DS_SIT_TOT_TURNO`), 29,269 distinct `SQ_CANDIDATO`; `DS_SIT_TOT_TURNO`: SUPLENTE 14,624, NÃO ELEITO 11,275, #NULO 1,661, ELEITO POR QP 1,184, ELEITO POR MÉDIA 388, ELEITO 137, 2º TURNO 52. The 2024 municipal candidate file is 79 MB zipped (many more candidates; not counted).
- Tables and joins: `consulta_cand` 1:1 the candidacy (entity: 29,321 rows in 2022), `consulta_cand_complementar` 1:1, `bem_candidato` 1:n on `SQ_CANDIDATO` (declared assets by type and value), `rede_social_candidato` 1:n, campaign receipts and expenses 1:n (post-outcome in part), `consulta_vagas` n:1 (seats per office and unit): at least 3 tables, with non-trivial aggregation of assets (and of receipts up to a cut-off); `votacao` results are the label's source and stay out.
- Use case: a party allocating campaign funds (the FEFC allocation is in the data) or a donor or analyst estimating a candidacy's chance at registration; fit approximate (the source names no prediction). Collection `Samples: Over Time` (elections every two years, municipal and general alternating), `Time: Dated` (`ANO_ELEICAO`, `DT_ELEICAO`), `Target: Fixed Delay` (the result on election day after registration), `Entities: Recur` (candidates run again; CPF and voter-title columns); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] because [LOG.meets] cases after the data (the next election), windows by election; open: municipal and general elections are different races (one type per task, or both with the type as a feature), and whether a candidate's earlier candidacies may enter.
- Siblings and duplicates: none of TSE (grep TSE, eleição, election); `anes_voting_2026` (`Yes`) predicts voters, another task. External collections: Base dos Dados mirrors TSE (not checked).
- Papers and pages: the portal and `leiame.pdf` (not opened); political-science work on campaign spending and election success in Brazil (not read).
- Metric: none found (portal), so the fallback `roc_auc` (MET-1); inputs: the race (office and unit) if the curator wants it scored within races.
- Risks for /add-dataset: the outcome depends on rival candidates and on the party list's total votes (proportional seats `POR QP`/`POR MÉDIA`), so rows of one race are not independent: group by race or keep whole elections in a window; campaign receipts and expenses run to after election day (a cut-off at registration or a fixed date; LEAK-10); `#NULO` and rejected candidacies (`DS_SITUACAO_CANDIDATURA`) are no prediction point; personal identifiers (CPF, voter title, e-mail, name) are dropped; gender and race as features in a task about elected office is a curator's call (SEL-1 is not triggered by the source; note it). Open download, CC BY; a script can fetch the zips from cdn.tse.jus.br.
- Priority: gap + (social science has 3 accepted datasets), use case 0 (ours), source + (TSE with a readme per file), shape + (tens of thousands to hundreds of thousands of candidacies per election, asset and finance child tables), risk - (race dependence, post-election accounts).
