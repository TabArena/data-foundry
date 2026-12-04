---
unique_name: scf_household_portfolio_components
name: 'Survey of Consumer Finances: household asset and debt components (Federal Reserve)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- No Good Target (yet)
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: GOV Website
collection_period: 1989-2025
domain: finance
problem_type: Regression
source_links:
- https://www.federalreserve.gov/econres/scfindex.htm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 2, `No Good Target (yet)`: the Federal Reserve's Survey of Consumer Finances holds each family's balance sheet in detail, but it is "a triennial cross-sectional survey" for statistics on U.S. families, no actor acts on one family's predicted holdings, and missing amounts are imputed five times, so part of every target is a model's draw.
- Source: Board of Governors of the Federal Reserve System, SCF, triennial since 1989; 2025 the newest survey, 4,367 families interviewed, missing data "imputed five times using a multiple imputation technique" in five implicates, so the public file has 21,800 records for 4,360 families (seven removed for disclosure avoidance) and about 350 summary-extract variables (the search's count, not recounted).
- Multi-target set: holdings of directly held stocks, retirement accounts, home equity, credit-card debt and other debt of one family. The portfolio is chosen jointly (shares of one net worth), so the joint distribution matters for allocation; per-target prediction suffices for a single amount.
- Use case: none named. Reading: a financial adviser or lender estimating a household's holdings from income and demographics; not in the source. Collection: a new cross-section every three years, each wave dated by its year; the five implicates are five rows of one family; type `Survey`.
- Split: leaf open at [SUR.meets]: the population at a later round (Order and windows step on the survey year, [L-ORDER.windows]; 13 waves from 1989) or families like those sampled (Fill-in step, the family as unit, [L-FILL.unit]); the implicates of a family stay on one side either way.
- Siblings and duplicates: no SCF record. External collections: none found.
- Better data: none found for the cross-section; the SCF 2007-2009 panel re-interview (not checked in this pass) would give a prospective target (the change in holdings).
- Papers and pages: the SCF index page (https://www.federalreserve.gov/econres/scfindex.htm) and the codebooks of each wave.
- Metric: none found (SCF pages); the fallback per target.
- Risks for /add-dataset: the target and use case (SEL-3, USE-1); imputed target values (five implicates: one implicate, their mean, or only fully reported amounts changes the target; PROV); summary variables that add up the targets (net worth, total assets and debt, LEAK); the list sample oversamples wealthy families (weights; Selection Bias); disclosure edits of the public file.
- Priority: gap 0 (finance 18), use case 0, source + (Federal Reserve documentation), shape + (about 4,400 families per wave over 13 waves, mixed features), risk - (no target with a decision; imputed targets).
