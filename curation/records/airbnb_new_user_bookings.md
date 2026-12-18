---
unique_name: airbnb_new_user_bookings
name: Airbnb New User Bookings
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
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
original_source: Kaggle
year: '2015'
collection_period: 2010-2014
domain: business & marketing
problem_type: Multiclass Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/c/airbnb-recruiting-new-user-bookings
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: fewer than 3 tables: the task joins only users and their web sessions (the two other files are country-level tables keyed by the target), sessions cover only users from 2014 on, and the source's aim (personalised content, NDCG@5 over destinations) leans to recommendation.
- Source: Airbnb via Kaggle, "Airbnb New User Bookings" (Recruitment, opened 2015-11-25, closed 2016-02-11, 1,458 teams; Kaggle API). As published (Kaggle file list; counts from write-ups): `train_users_2.csv` (213,451 users: account, first-active and first-booking dates, gender, age, signup method and flow, language, affiliate channel and provider, first device and browser, `country_destination`), `test_users.csv` (62,096, later sign-ups), `sessions.csv` (about 10.6M web actions: user, action, type, detail, device, seconds elapsed; users from 2014 only), `countries.csv` (10 destinations: distance, area, language distance) and `age_gender_bkts.csv` (population by destination, age and gender). Joins: user 1:N sessions on `user_id` (a history to aggregate); countries and age_gender_bkts join on the destination, the target, so they are no inputs for a user row. 2 tables the task needs; entity the new user, 213,451 rows (about 73k with sessions); the merge is non-trivial for the session users only.
- Use case: Airbnb: predicting a new user's first booking country lets it "share more personalized content with their community, decrease the average time to first booking, and better forecast demand" (competition overview, quoted in write-ups); fit approximate: personalisation is a recommendation use, though the target is the user's own observed choice (12 classes, NDF 58%, US 29%), a doubt rather than a SEL-9 reject. Collection: accounts created 2010 - mid 2014 (`Samples: Over Time`, `Time: Dated`), the first booking at any later time (`Target: Varying Delay`), NDF as of the data's end (`Target: Revised Later`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on `date_account_created`) because later sign-ups ([LOG.meets]; the source's test users are the later ones) and a recorded date ([ORDER.order] yes); open: the gap (a booking can come months later, so recent sign-ups are NDF by censoring), and windows only within 2014 if sessions are used.
- Siblings and duplicates: `airbnb` (the Inside Airbnb listings, another task and source); none of this competition (grep airbnb-recruiting, new user bookings). External collections: none found.
- Better data: quick look only (data scouts covered it): none found.
- Papers and pages: Kaggle competition; many write-ups (towardsdatascience, GitHub solutions).
- Metric: NDCG@5 over the ranked destinations (Kaggle API `NDCG@{K}`), the leaderboard metric (MET-4), a top-5 ranking of classes; inputs none.
- Risks for /add-dataset: `date_first_booking` is empty exactly for NDF users (drop: LEAK); sessions may include actions after the booking (as-of cut needs the session time, which the file lacks: only seconds elapsed); NDF mixes "never" with "not yet" (USE-3); age and gender messy. Licence/access: Kaggle competition rules; sign-in (the team's account has entered), then the Kaggle API.
- Priority: gap + (multiclass is thin), use case 0 (personalisation, approximate), source + (Airbnb's data description), shape 0 (213k users but only 2 tables to join), risk - (booking-date leak, censored NDF).
