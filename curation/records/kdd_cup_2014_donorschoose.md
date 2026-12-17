---
unique_name: kdd_cup_2014_donorschoose
name: KDD Cup 2014 - Predicting Excitement at DonorsChoose.org
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: Kaggle
year: '2014'
domain: education
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/c/kdd-cup-2014-predicting-excitement-at-donors-choose
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 4: DonorsChoose.org classroom projects, scored at
posting for whether they become "exciting" (a documented outcome rule); the project row plus its requested resources
(one-to-many) and the history of the same teacher and school form a real relational task with a dated arrival.
- Source: DonorsChoose.org with ACM SIGKDD on Kaggle, "KDD Cup 2014 - Predicting Excitement at DonorsChoose.org"
  (May-Jul 2014). As published (Kaggle page not read, the command line refused the credentials; figures from
  write-ups, to verify): `projects.csv` (one row per project, about 664k, posted 2002 to May 2014: school, teacher,
  subject, poverty level, grade, price, eligibility flags), `resources.csv` (1:N per project, the items requested with
  vendor, unit price, quantity; several million rows), `essays.csv` (1:1, title, short description, need statement,
  essay text), `donations.csv` (1:N, every donation with donor, amount, date; training projects only),
  `outcomes.csv` (1:1, training projects: `is_exciting` and its components). Tables the task needs: projects +
  resources (aggregate) + essays (lengths or text features) + earlier projects and outcomes of the same teacher and
  school (self-join on teacherid/schoolid, dated before posting): 3 tables at least, 5 in the release. Entity: the
  project at posting; the positives start in April 2010 (label not tracked earlier), about 6% exciting (write-ups).
  Merge non-trivial: resources and the teacher's history are child tables to aggregate; donations of the project
  itself arrive after posting and are out (leak).
- Use case: the source's own: "identify projects that are exceptionally exciting to the business, at the time of
  posting" so DonorsChoose can help them early (competition page as quoted by write-ups); actor DonorsChoose staff,
  moment the posting, decision which projects to promote; fit direct. Collection: projects dated by `date_posted`; the
  label is computed from donations and activity after posting (funding window of up to about 4 months, so a varying
  delay); teachers and schools recur. Type Dated Event Log.
- Split: leaf L-ORDER.windows (Temporal · windows on the time key) via LOG.meets "cases after the data", time key
  `date_posted`, gap by the label delay (SPLIT-10); the source's own split is temporal (test = projects posted in 2014,
  labels hidden). Open: the hidden test labels leave 2010-04 to 2013-12 as the labelled span; teacher-level grouping
  as a second check (USE-10).
- Siblings and duplicates: no other DonorsChoose record (grep donorschoose, donors-choose, application-screening).
  Related, not the same task: Kaggle "DonorsChoose.org Application Screening" (2018, approval of a proposal) and
  "Data Science for Good: DonorsChoose.org" (2018, projects to May 2018 with donors, schools and teachers, no
  `is_exciting`); DonorsChoose open data on ICPSR (study 37898, 2002-2019). None scores the same label.
- Papers and pages: Kaggle competition; winning entry code (github.com/yoonkim/kdd_2014); DataRobot write-up; DSSG
  course material uses the same tables (github.com/dssg/donors-choose).
- Metric: ROC AUC (competition leaderboard, from the write-ups; Kaggle evaluation tab not read); deliberate (MET-4);
  inputs none.
- Risks for /add-dataset: `is_exciting` is a rule over outcome flags (fully funded, teacher-referred donor, great
  chat, green donation, plus thresholds; the exact rule to read on the Kaggle data page): its inputs are all
  post-posting, none may reach the features (SEL-5 does not bite since the inputs are not features at posting);
  donations of earlier projects only up to the posting date; the essays are free text (NLP-heavy features; SEL-12 is a
  question only if text dominates); winning solutions used a time-decay "discount" on predictions, a sign the
  positive rate drifts. Licence and access: Kaggle competition rules (registration, rule acceptance); DonorsChoose
  publishes open data separately (terms not read). Fetched with the Kaggle command line.
- Priority: gap + (education thin, 4 accepted), use case + (named by the source), source + (DonorsChoose and the
  KDD Cup page document the files and label), shape + (hundreds of thousands of projects, mixed features, dated),
  risk - (post-posting outcome tables to cut, heavy joins).
