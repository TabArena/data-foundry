---
unique_name: ecommerce_customer_churn_ankitverma
name: E-Commerce customer churn analysis and prediction
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
- Missing source information
- Data Quality Issue
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
- Database Snapshot
collections:
- https://arxiv.org/abs/2611.12942
original_source: Kaggle
year: '2021'
collection_period: Unknown
domain: business & marketing
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/ankitverma2010/ecommerce-customer-churn-analysis-and-prediction
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, `Missing source information`, `Data Quality Issue`, PROV-3): the second half of the file is the first half reworked: rows 2,816-5,630 repeat rows 1-2,815 in the same order with the same churn label, every count column raised by exactly 1, the cashback by exactly 25 and category labels swapped for synonyms; the upload names no company, period or collection.
- Source: Kaggle upload by ankitverma2010, "Ecommerce Customer Churn Analysis and Prediction" (one file, `E Commerce Dataset.xlsx`, created 2021-01-26; CC BY-NC-SA 4.0, noted only, EV-4); the description is a data dictionary only, with no origin; later users call the company "a leading online e-commerce company" (arXiv 2510.11604) or the data "synthetic" (an RPubs note), neither with a source. As published: sheet `E Comm`, 5,630 customers x 20 columns (`CustomerID` 50001-55630, `Churn` 16.8%), and a `Data Dict` sheet.
- Evidence (measured on the file as published, 2026-12-01, pairing row i with row i + 2,815): `Churn`, `CityTier`, `Gender`, `SatisfactionScore`, `MaritalStatus` and `Complain` equal in 100% of pairs; `NumberOfDeviceRegistered` and `NumberOfAddress` +1 in all 2,815 pairs; `Tenure`, `WarehouseToHome`, `HourSpendOnApp` and `DaySinceLastOrder` +1 in every pair where both values are present; `OrderCount`, `CouponUsed` and `OrderAmountHikeFromlastYear` +1 in 92-93% of pairs (the rest missing); `CashbackAmount` +25.00 in all pairs; `PreferredLoginDevice` "Phone" becomes "Mobile Phone" in 707 of 947 rows, `PreferedOrderCat` "Mobile" becomes "Mobile Phone" in all 806, `PreferredPaymentMode` "COD" and "Cash on Delivery" swap; the churn rate by `CustomerID` decile repeats exactly (0.190, 0.174, 0.149, 0.174, 0.155, then the same five). The 556 exact duplicate rows arXiv 2611.12942 removed are a smaller trace of the same rework.
- Use case: an online retailer scoring customers for a retention offer; not reached, as the rows are not a real draw.
- Siblings and duplicates: none (grep ankitverma, ecommerce-customer-churn); precedents under PROV-3: tour_travels_churn, credit_card_customers and bank_customer_churn (Kaggle churn uploads retired as reworked or generated). External collections: arXiv 2611.12942 (a replication check only, excluded from its summaries, "origin unstated").
- Papers and pages: arXiv 2611.12942; arXiv 2510.11604.
- Metric: none from a source (a Kaggle dataset without an evaluation); not needed for a reject.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 25: "Tabular Foundation Models vs Tuned Gradient Boosting for Telecom Churn: A Profit- and Calibration-Aware Evaluation" (https://arxiv.org/abs/2611.12942).
- E-Commerce customer churn analysis and prediction: binary churn; 5,074 x 18 after removing 556 duplicates, 16.6% churn; access: open (CC BY-NC-SA 4.0); the paper's use: replication check only (earlier benchmark's headline dataset); excluded from summaries; remarks: Origin unstated per the paper (Kaggle upload of unknown provenance); ~10% exact duplicate rows.
