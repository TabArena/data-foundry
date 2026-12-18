---
unique_name: cesnet_quic22_service_classification
name: 'CESNET-QUIC22: QUIC traffic dataset for service classification'
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 4
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Many features
- Many class
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- Dated Event Log
original_source: Other
year: '2022'
collection_period: Oct 2022 - Nov 2022
domain: technology & internet
required_split:
- Temporal (NON-IID)
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://zenodo.org/record/7409923
- https://doi.org/10.1016/j.dib.2023.108888
- '# the evaluation paper (TMA 2023) with the weekly split'
- https://tma.ifip.org/2023/wp-content/uploads/sites/12/2023/06/tma2023-final13.pdf
v2_path: datasets/_dev/tabarena-v0pt2/cesnet_quic22_service_classification_1m/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-08):** `TBD -> Yes`, priority 4: 153 million QUIC flows of four weeks on a Czech research backbone (CESNET2, November 2022), labelled with 102 web services from the decrypted SNI, with flow statistics, packet histograms and the sizes, directions and times of the first 30 packets; the authors' own study names the operator's decision, splits by week and finds LightGBM on par with a multi-modal CNN, so it is a wide numeric multiclass task outside biology.
- Source: Luxemburk, Hynek, Čejka, Lukačovič, Šiška (CESNET), "CESNET-QUIC22: A large one-month QUIC network traffic dataset from backbone lines", Data in Brief 2023, 108888 (doi 10.1016/j.dib.2023.108888; publisher page 403, not read); Zenodo concept 7409923 (v1 2022-12-07, latest 10728760 of 2024-02-29, CC BY 4.0): one zip of 20.95 GB (89 GB unpacked) and `servicemap.csv` (services, providers and the SNI domains used for labelling). As published (Zenodo): weeks W-2022-44 to W-2022-47 (31.10. to 27.11.2022) with 32.6M, 42.6M, 33.7M and 44.1M flows, 153M in all; 30 fields: ID, SRC_IP, DST_IP, DST_ASN, ports, protocol, QUIC_VERSION, QUIC_SNI, QUIC_USER_AGENT, first and last packet times, duration, bytes and packets each way, PPI (sizes, directions and inter-packet times of the first 30 packets), PPI length, duration and roundtrips, four 8-bin packet histograms, APP (102 services and 3 background classes), CATEGORY and three flow-end reasons. Services were subsampled at collection, the more prevalent ones more, so "the class imbalances in the dataset differ from the true distribution of the original network" (TMA paper, footnote 2); JSON files with the flow counts before sampling ship.
- The task's table: one row per flow, 153M rows (stated) x about 133 numeric inputs (8 flow statistics, 32 histogram bins, 3 end reasons and 90 packet values: the TMA paper's FLOWSTATS and PSTATS), with QUIC version, user agent, destination ASN and ports to weigh; target APP (105 classes). The paper trains on the first week (30M flows) and tests on 20M flows of the next three; a cut is needed (a training week and later test windows, capped). Access: open, CC BY 4.0, one 21 GB zip; the CESNET DataZoo library (github.com/CESNET/cesnet-datazoo) serves sized subsets.
- Use case: an ISP's monitoring system identifies the web service behind an encrypted QUIC flow without decrypting the handshake, for "QoS prioritization, or the enforcement of network-usage policies" and against "SNI faking" and Encrypted Client Hello (Luxemburk, Hynek, Čejka, "Encrypted traffic classification: the QUIC case", TMA 2023, Sec. I, read). Fit direct: the SNI gives the ground truth and is withheld from the inputs, as it would be under Encrypted Client Hello. Regime temporal: train on one week, test on the following weeks (TMA Sec. IV), which measures the drift the paper studies.
- Siblings and duplicates: `cesnet_os_fingerprinting_2024` (CESNET, operating system from TCP/IP flows; kept for later by the curator), `tls_os_fingerprinting_masaryk` and `operating_system_and_browser_identification_in_tls_traffic` predict an operating system, another target (PROV-7). No service-classification record (grep: cesnet, quic, traffic classification). The same group's CESNET-TLS22 and CESNET-TLS-Year22 hold the TLS counterpart (another protocol; no record). External collections: none found.
- Better data: none searched (found by the data-scouting run of 2026-11-08). In passing: CESNET-QUICEXT-25 (https://zenodo.org/records/17249078, 2025-10-02, CC BY 4.0, the same group): a year of QUIC flows on CESNET3 (June 2024 to May 2025) sampled uniformly 1:100, so with the network's own service mix, with the same flow, histogram and PPI fields plus extended QUIC and TLS handshake fields and QUIC_SNI, but no service label: one would be built from the SNI with `servicemap.csv`. Newer and longer; whether it holds the same task depends on that labelling, the curator's call.
- Papers and pages: the TMA 2023 paper (read: Table I gives LightGBM 80.87% accuracy, 98.26% provider-level accuracy, 80.65% macro F1 and 78.05% macro recall, against 77.41%, 97.94%, 82.74% and 80.60% for the multi-modal CNN and 68.68% accuracy for a lookup of destination IPs); the Data in Brief article (not read); the DataZoo documentation.
- Metric: the TMA paper reports accuracy, provider-level accuracy, macro F1 and macro recall side by side (Sec. IV, Table I) with no single criterion, so the fallback `log_loss` (MET-5, MET-8); its footnote that recall survives the per-service sampling while accuracy and F1 do not bears on MET-2 (the class mix is not the network's). Inputs: none.
- Risks for /add-dataset: QUIC_SNI is the label's source and goes (LEAK-10), as do ID and SRC_IP; DST_IP and DST_ASN identify many services by lookup (the paper's IP baseline), an input the operator has but that goes stale, so its place is a choice; the user agent may name the app; the per-service sampling makes the class mix artificial (MET-2); the PPI is a packet sequence for which CNNs are the field's other tool, though LightGBM matched one here (SEL-12 holds on the paper's numbers); 153M rows need a cut that keeps every service in each window (TP-8).
- Priority: gap + (multiclass is thin), use case + (the paper names the operator's decisions), source + (data paper, documented Zenodo release, an evaluation paper), shape + (millions of flows, about 133 inputs, weekly windows), risk - (SNI and IP shortcuts, a sampled class mix).

Found by the data-scouting run of 2026-11-08 for the large-datasets review (wide tables outside biology and medicine, and tables with 2M+ rows).

CC (2026-11-08, Lennart): accepted for adding (`Yes`) in the screening review of the large candidates, round 2 (wide tables outside biology and medicine, tables with 2M+ rows).

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (made: the use case reworded to labelling exported flow records for reporting, accounting and audit, with the first-30-packets score in the notes, log loss 0.260 against 0.220, USE-3, LEAK-1; the closed world named in the fit note, USE-8; the class mix from the source's per-service sampling in the metric reason, MET-5, MET-6; the 1-in-20 sample of a temporal frame recorded as a departure, class shares hold; split notes on the 31 Oct-1 Nov capture break, the 17 Nov holiday and sampling drift, SPLIT-20; negative inter-packet gaps and dst_asn 65535 to missing, CLEAN-11; ppi_dir as a named CLEAN-14 exception; 132 features; quic_version 0xfaceb00x named as Meta's QUIC stacks). Correction to the screening: the task ships 102 classes and draws from the release's 140.47M service flows; 105 classes and 153M flows are the release's totals. Disputed: USE-6/USE-10 (the server address and network as inputs), USE-5/USE-8 (the closed world), MET-5/MET-16 (class-weighted log loss); for the curator: issues 1-3. Priority 4: gap +, use case +, source +, shape +, risk - (gap: multiclass is thin; use case: the evaluation paper names the operator's decision; source: data article, documented Zenodo release and an evaluation paper; shape: 2.5M rows, 132 features, temporal; risk: the server address is much of the score, a sampled class mix, a closed world).

CC (2026-12-02, Andrej): the server's address (`dst_ip`) and its network (`dst_asn`) stay inputs (review issue 1, ok, as implemented A): the source kept the address out of its models to study the encrypted-traffic features apart, while the operator's use case holds it; the task becomes improving over a lookup of known servers.

CC (2026-12-02, Andrej): the closed world of 102 services stays (review issue 2, ok, as implemented A): we follow the source's task.

CC (2026-12-02, Andrej): the check warning `task_stratify_high_cardinality` stays unaccepted (review issue 4, ok, as implemented B).

CC (2026-12-02, Andrej): the score stays plain log loss on the release's class mix, not a class-weighted one (review issue 3, ok, as implemented A).

CC (2026-12-02, Andrej): the whole-flow columns (the flow's counters, `flow_end_reason`, the packet histograms) stay as inputs at the export point (review issue 7, ok, as implemented A).

CC (2026-12-02, Andrej): the declared horizon is checked: three one-day test windows after a one-day gap, on diverse days above the half-of-the-data floor: Sunday 27 November, Tuesday 22 November and the 17 November holiday, replacing the twelve days 16 to 27 November; for data of this size three splits are enough (review issue H, change, F).

CC (2026-12-03, Andrej): the declared horizon (one-day test windows, 3 windows at fixed cutoffs 2022-11-17, 2022-11-22 and 2022-11-27, gap 1 day) is checked and signed off as declared (review issue H, ok).

CC (2026-12-03, Andrej): the declared split (temporal on `time_first`, windows of 1 day, 3 windows at fixed cutoffs, gap 1 day) is checked and signed off as declared.

CC (2026-12-03, Andrej): the declared metric (plain log loss on the release's class mix, the fallback for multiclass classification) is checked and signed off as declared.

CC (2026-12-12, Andrej): the check warning `task_stratify_high_cardinality` on the target is accepted in substance (review issue 8, change, A), superseding the 2026-12-02 line on issue 4; the check no longer raises it since it stopped warning when the stratification column is the target, so nothing goes into `accepted_check_warnings`.

CC (2026-12-12, Andrej): `ppi_dir_02` to `ppi_dir_30` ship as categories in words, `client to server` and `server to client`, instead of +1 / -1 numbers (review issue 9, change, B: "Make them categories"); no exception to the rule that a code is a category remains.

CC (2026-12-12, Andrej): the whole-flow columns (the flow's counters, `flow_end_reason`, the packet histograms) stay at the export point (review issue 10, ok, as implemented A): "We had very specific and clear reasons for this decision. Both options are valid and are slightly different tasks:  We go with the visibility on exported flow records task. It matches what the source's models actually do, even though it does not match the use case the source names as its motivation." The potential-leak note gives their gain on the shipped frame, 0.013-0.017 log loss per window (about 15% of the score).

CC (2026-12-15, Andrej): review issues 11 and 12 retired without a decision. 11 (the target's category order): the scorer reads the sorted categories whatever the declared order, and a target whose declared order is not sorted already ships elsewhere, so nothing here changes; the point belongs to the collection, where it holds for every many-class target. 12 (the fit line's word budget): the three facts are in the curation notes, where the definition check's hint puts the evidence, and which clause a 70-word field carries is an editing choice. No data, split or metric change.
CC (2026-12-16, Andrej): review issue 13 decided (change, A): no `Selection Bias` marker, and the `Rows:` bullet of the curation notes now carries the fact that sets this case apart from the two malware releases that took the marker eleven days earlier — the flows left out have no class in the 102-service label space, while their excluded files have a class the model predicts — and that the per-service sampling of the listed services changes only the class shares. Text only; no data, split or metric change.

**Assessment (AI, 2026-12-12):** second round applied. `dataset check`: 0 errors, 135,926,482 rows x 135 columns, no stratify warning (the check skips the target); its one warning (task summary fields over 70 words, from this round's text) fixed and the definition check clean. Task probe with the directions as categories: random forest 0.614 (macro ROC AUC 0.962), class shares 3.537, the linear model and the default LightGBM collapse (24.9, 22.5) as before the change; leak probe stopped after three hours (all features 0.504, unchanged). Text fixes in `dataset.py` from the second-round panel: model figures on the shipped frame with a random 1M training draw (stabilised LightGBM 0.078 / 0.104 / 0.074, without the address 0.253 / 0.294 / 0.235, address lookup 0.81-0.87, unseen addresses 0.17-0.29% against the 1M draw), the LightGBM default collapse and its fix, the closed world's size (one QUIC flow in seven) and the Encrypted Client Hello caveat in the fit, the gap as a refit lag, two weekend-like windows, the capture end, the test-side reason for the whole release and its memory cost, and the stale counts (1,304 negative gaps, 9 services, 112 flows, 135.9M rows shipped, copies only through the start time, Apple's network).

**Assessment (AI, 2026-12-15):** third-round review panel (full, eleven documents): ship after changes, text only. No agent found a leak and nothing reopens issues 1 to 10. Applied without a decision, nineteen corrections: the overrunning flows, 133 of the service flows and 131 of the shipped frame, not 112, with the millisecond rounding separated from them; the whole-flow gain, 0.013 to 0.018 by its own numbers and 0.018 to 0.020 on a fresh 200-tree fit, and the first-30-packets arm named as a lower bound, since `ppi_len` is min(`packets` + `packets_rev`, 30) on every test flow and the missing pattern of the 88 per-packet columns repeats it, so a pre-close frame cannot be built by dropping columns; the copies across the split, now 635 pairs on the frame and 785 on the release compared value by value, with 826 named as the count under a hash that treats a stored -0.0 as 0.0, and the copies stated as at most 6 of a window's 500,000 test flows, none once the start time counts, where the page had 20 to 64 "at most 0.001%" (64 of 500,000 is 0.013%); the pure-value sentence, re-run on the shipped frame, which has eight values, not seven, the eighth `ppi_size_03` = 114 bytes on 1,403,074 `apple-privaterelay` flows; the release-frame level counts 19,046 and 1,250 beside the shipped frame's 18,859 and 1,230; the difficulty note, where the probe's linear model and default LightGBM are saturated rather than weak and reference points are given so a diverged run can be told from a bad one; `time_first` as a model input, which costs 0.0006 to 0.0024 log loss handed to a tree as a raw epoch second, reversing the sign the first round recorded; where the unlisted flows would land (63.7% of the background flows go to an address that also serves a listed service, raising `google-services` by 150% in a byte report); the fold spread as a spread across kinds of day, with the three 1M draws sharing 62% to 84% of their rows because the sampler permutes once with one seed for every fold; acceptance entries for the two heavy checks, with what was run instead and on which frame; the gap's export counts, 3,387 / 3,318 / 2,012 and mapped to the right windows; the rounding behind "21 of the 102 services"; the statistic behind "about 1.7 times", which no natural measure reaches; the capture end as a start time; the row budget's train-side ground; the comparison with the field, quoted from the source's Table I at 80.87% accuracy; the score's per-flow weight against the report's per-byte weight; and the nearest opposite precedent named. The rule file's stale figures for this dataset are corrected in the same change. For the curator: issues 11 to 13. Priority unchanged.

## Review

**Outcome:** added as `cesnet_quic22_service_classification_1m`. QUIC flow records of four weeks on the CESNET2 backbone (31 October to 27 November 2022), labelled with one of 102 web services from the server name, which is not an input; every flow of the release (140.47M of the 102 services), tested on three one-day windows (Thursday 17 November, a public holiday; Tuesday 22 November; Sunday 27 November; 500k flows each) after a one-day gap, with every flow before the gap on each train side (a benchmark fits on a random million); the AI recommends shipping it after the panel's changes, which are made. Second round (2026-12-12): all three issues decided and applied. Third round (2026-12-15): issues 11 to 13 open.

```text
Verdict: ship after changes (made).
Validity: the prediction point is the exported flow record, so the whole-flow counters and histograms are legitimate inputs; the use case now says "label exported flow records" (reporting, accounting, audit), and the notes give the score if the model had only the first 30 packets (log loss 0.092 / 0.122 / 0.087 against 0.078 / 0.104 / 0.074 with whole-flow inputs on the shipped windows, a random 1M training flows; kept by the curator, 2026-12-12, issue 10). The server name and user agent are dropped (the label is mapped from the server name). The closed world of 102 services is named in the fit note. Each split trains on 60-96% of the flows, all before a one-day gap that covers the record's export (up to about 6 minutes after the first packet) and a nightly refit.
Value: real backbone traffic with headroom: a stabilised LightGBM log loss 0.074-0.104 (class-balanced 0.20-0.25; the library defaults collapse), random forest 0.614 (the linear model collapses), a lookup of the server address 0.81-0.87, the class shares 3.54 (the shipped windows, a random 1M training flows).
Quality: negative inter-packet gaps (1,304 cells) and the reserved network number 65535 (30 flows) are now missing; the packet directions ship as categories in words (issue 9, B, 2026-12-12); the release ships whole, without a sample before the split (2026-12-02).
Weighed: source +, size +, headroom +, the 2022 view of server addresses before Encrypted Client Hello -.
Changed (no decision needed): the use case reworded to labelling exported flow records, with the first-30-packets score in the notes; the closed world named in the fit note; the record corrected to 102 classes and 140.47M service flows (the source's 105 and 153M kept as the source's figures); the metric reason notes that the class mix comes from the source's per-service sampling; the 1-in-20 sample recorded as a departure (replaced on 2026-12-02 by the whole release, issue 6); split notes on the 31 Oct-1 Nov capture break and the 17-18 Nov holiday and bridge day; negative gaps and dst_asn 65535 set to missing; ppi_dir kept numeric as a named exception; feature count 132 (134 on the whole release, both smallest size bins shipped, 2026-12-02) and the 0xfaceb00x versions named as Meta's.
Probes on the full release (2026-12-02, the three one-day windows of 17, 22 and 27 November, 134 features), on the row budget's sampled rows: each train side is the benchmark's draw of 1M rows, each test side as stored (500,000); 2,913,884 of the 135,926,482 rows probed (the frame no longer holds 26 November, which no window trains or tests on). Task probe (3 windows), log loss: the class shares 3.536, random forest 0.588 (macro ROC AUC 0.984; skill +0.84, +0.82, +0.84 per window), linear model 0.657 (0.987), the untuned LightGBM 23.5 (it diverges on every frame so far); flag few_minority (livescore 1 and bitdefender-nimbus 2 flows in the probe's random 200k of a window's test flows; the stored 500k of 17 November hold about 8 and 6). Leak probe (3 splits, 133 features): the all-features fit diverges like the task probe's LightGBM (0.508); each feature alone, macro ROC AUC: dst_ip 0.982, dst_asn 0.834, psize_bin3_rev 0.729, ppi_size_01 0.722, ppi_ipt_02 0.675; missing indicators at most 0.586; number format 0.502; no test flow has an exact copy in its train side (1,500,000 test rows checked against the full train sides); 1-NN label agreement 0.789 on the closest tenth, 0.613 on all (chance 0.041). Target by period flags 27 November: its row count (500,000) is the test-side cap, as no window trains on it, and its YouTube share (6.7%, z +4.3) is the Sunday level. Neither is right-censoring.
For the curator: nothing open; 1 to 7 and H decided (2026-12-02): plain log loss (3), the whole-flow columns kept (7), three one-day windows after a one-day gap (H). Second round decided 2026-12-12: the stratify warning accepted in substance, no longer raised on the target (8), the packet directions as categories in words (9), the whole-flow columns kept at their re-measured gain of 0.013-0.017 log loss (10).
```

The smallest size bins of both histograms, once dropped as constant with `ember2024_malware_detection`'s issue 3, ship since 2026-12-02 (issue 5, B): on the full release `psize_bin1_rev` is non-zero in 79 flows and `psize_bin1` in 16.

**Main points:** Decided 2026-12-02/03: issues 1 to 7 and H (the server's address and network kept, the closed world of 102 services, plain log loss, the stratify warning left open, both smallest size bins shipped, the whole release shipped, the whole-flow columns kept, three one-day test windows after a one-day gap on 17, 22 and 27 November). Second round decided 2026-12-12: the stratify warning on the target accepted in substance and no longer raised (8, A), `ppi_dir_02` to `ppi_dir_30` shipped as categories in words (9, B), the whole-flow columns kept for the task of visibility on exported flow records (10, A). Third round (2026-12-15): three open, issue 11 (the target's 102 categories ship in first-appearance order while the score reads them sorted, so a participant who fits on `y.cat.codes` is scored through a permutation: 0.565 becomes 32.8), issue 12 (`fit_reason` is 66 of its 70 words, so the closed world's measured direction cannot enter it without dropping a clause the curator approved) and issue 13 (a `Selection Bias` marker, against the row added for the two malware datasets).

**Horizon:**

* **Verdict:** three one-day windows after a one-day gap, on Thursday 17 November (the public holiday), Tuesday
  22 November and Sunday 27 November, implemented (option F): the curator's choice of 2026-12-02, three splits for data
  of this size on diverse days above the half-of-the-data floor; it replaces the twelve days 16 to 27 November
  (option C)[^h-split12].
* **Gap: why there was none, and why there is one now:** the earlier answer was that the label is the server name of the
  connection's own first packet. That holds for when the label exists, but the monitor holds a flow's record, and so its
  label, only at export: up to about 6 minutes after the first packet (65 s idle timeout, 5-minute active timeout,
  flows up to 364 s long). Without a gap, 1,783 to 3,915 training flows of each 4-day window (at most 0.004% of a train
  side) were exported after their window began, labels the monitor could not yet hold; the taxi and delivery tasks set
  a gap wherever any such rows exist[^h-split10]. A gap of minutes would cover that delay; a one-day gap also stands for
  a nightly refit (the flows up to midnight are labelled and trained on during the next day, and the model labels the
  day after), the data-snapshot gap of the same rule. The sources are silent on both: the evaluation paper (TMA 2023)
  trains once on the first week and tests the next three with no gap, and says only that "substantial data drift can
  develop within a single week" (Sect. VI); CESNET's DataZoo sets train and test periods with no gap option; the
  Zenodo page names no cadence; the Data in Brief article could not be read (the publisher's page refused the fetch),
  and the earlier panel cited its Sect. 3.2 only for the export timeouts.
* **Length and cadence:** one day, a daily refit (assumed; no source gives a cadence), three windows. The floor sets
  the space: a window's train side must hold half of the 140.47M service flows, which first holds for a train side
  ending on 15 November (54.4%); a train side ending on 14 November holds 49.2%[^h-split14]. With a one-day gap the
  candidate test days are 16 to 27 November; the three implemented ones, 17, 22 and 27 November, train on 59.7%, 71.2%
  and 96.4%, all above the floor.
* **Time frame and diversity:** the three windows span 17 to 27 November, the last eleven days of the release. The candidates are the twelve days 16 to 27 November: four weekend days (19, 20, 26,
  27 November), the Czech holiday of 17 November and its bridge day, and six working days (16, 21 to 25 November). The
  three shipped days take one of each kind of day whose class mix differs (YouTube 6.7% of the flows on Sunday
  27 November, 6.4% on the holiday, 4.8% on Tuesday 22 November; 6.5% to 7.0% on weekend days, 4.5% to 5.1% on working
  days), five days apart; each has its own, longer train side (59.7%, 71.2%, 96.4% of the service flows), so they count
  as three splits, the number SPLIT-15 aims at for this size[^h-split15]. The newest day must be tested, so the weekend
  day is 27 November.
* **Options:** counted on 2026-12-02 on all 140,473,648 service flows with the definition's split code
  (`TemporalSplits.bounds`, Prague days); test sizes before the 500k cap, train shares of all service flows (the
  README's window table gives 61.7%, 73.6% and 99.6% for F, its base being the shipped frame of 135,926,482 rows); every
  window holds all 102 services and 500k of it is tested.

  | | Option | Windows | Test days (weekday mix) | Test windows | Train share | Training flows exported after the window began | Pro | Con |
  |---|---|---|---|---|---|---|---|---|
  | A | Four days, no gap (before 2026-12-02) | 3 | 16-19, 20-23, 24-27 Nov (Wed-Sat with the holiday and bridge day; Sun-Wed; Thu-Sun) | 13.69M, 25.77M, 17.18M | 59.7%, 69.4%, 87.8% | 3,387, 1,783, 3,915 | the widest windows the floor allows | each window mixes weekdays unevenly; no gap for the export delay |
  | B | Two days after a one-day gap | 6 | 16-17, 18-19, 20-21, 22-23, 24-25, 26-27 Nov (Wed-Thu, Fri-Sat, Sun-Mon, Tue-Wed, Thu-Fri, Sat-Sun) | 5.05M to 15.71M | 54.4% to 92.8% | 0 | a refit every two days; twice as many windows | pairs mix a weekend day with a working day in three windows |
  | C | One day after a one-day gap (implemented until 2026-12-03) | 12 | 16 to 27 Nov, one day each: 4 weekend days, the holiday and bridge day, 6 working days | 1.87M to 7.89M | 54.4% to 96.4% | 0 | every weekday type tested on its own; a nightly refit; 12 train sides | twelve fits per model; the cadence is assumed |
  | D | One day after a 15-minute gap | 13 | 15 to 27 Nov, one day each (adds Tuesday 15 Nov) | 1.87M to 7.89M | 54.4% to 98.0% | 0 | covers the export delay with the least lost history | no time for a refit pipeline between snapshot and use |
  | E | One day after a one-day gap, down to 30% (curator's exception) | 18 | 10 to 27 Nov: adds 10-15 Nov, the second weekend and the end of the paper's drift week | 1.87M to 7.89M | 32.1% to 96.4%; 6 windows under half (32.1%, 37.3%, 42.2%, 45.7%, 47.3%, 49.2%) | 0 | the widest spread; tests the week after Google's certificate change | six windows below the floor, each a named exception |
  | F | Three one-day windows after a one-day gap, on diverse days (implemented; the curator's choice) | 3 | Thu 17 Nov (holiday), Tue 22 Nov (working day), Sun 27 Nov (weekend day) | 2.47M, 7.89M, 2.78M | 59.7%, 71.2%, 96.4% | 0 | one window per kind of day, spread over the candidates; three fits per model, SPLIT-15's count | no window on the bridge day or a Saturday; fewer test days |

  Unseen categories in a test day (the candidate days of C): 0.004% to 0.10% of its flows go to a server address its
  train side never shows, at most 0.001% to a network; no QUIC version is new. The rarest service of a day keeps about
  1.5 to 28 flows in its stratified 500k; on the three days of F about 6 to 18 (bitdefender-nimbus 29 of 2.47M flows on
  17 November, 51 of 2.78M on 27 November; uber 287 of 7.89M on 22 November).
* **Recommendation:** C: the most diverse split the floor allows without an exception, with a gap that covers the
  export delay and a nightly refit; D if the curator wants the gap to cover only the export delay (one more window), E
  if the drift week should be tested at the cost of six exceptions. **Decision:** confirm the implemented option, or
  choose another?

**Andrej (2026-12-02, discuss):** We just want 3 splits for data of this size. One day with a one day gap is reasonable. Just define three diverse days above the 50% floor.

**Resolved (2026-12-02, Andrej):** change (his note): three one-day windows after a one-day gap on diverse days above the 50% floor, "we just want 3 splits for data of this size" (option F): Sunday 27 November (the newest day, which is always tested; a weekend day), Tuesday 22 November (a plain working day) and Thursday 17 November (the public holiday), five days apart, training on 96.4%, 71.2% and 59.7% of the service flows, each on a different history. `dataset.py`: `TemporalSplits(window=1, unit="days", gap=1, cutoffs=("2022-11-27", "2022-11-22", "2022-11-17"))`, the task summary's split text, the splits comment, the row-budget and rare-service notes and the window table (the twelve candidate days, the three shipped ones marked); the record has the CC line.

**Andrej (2026-12-03, ok):** ok.

**Resolved (2026-12-03, Andrej):** the ok mark: as implemented, three one-day windows after a one-day gap (cutoffs 27, 22 and 17 November 2022). `dataset.py` unchanged; the record has the CC line.

**Notes for the AI:** on B, set `TemporalSplits(window=2, unit="days", n_windows=6, gap=1)`; on D,
`TemporalSplits(window=1, unit="days", n_windows=13, gap=15, gap_unit="minutes")`; on E,
`TemporalSplits(window=1, unit="days", n_windows=18, gap=1)` and accept `splits_train_under_half` with the curator's CC
line; on A, `TemporalSplits(window=4, unit="days", n_windows=3)`. Then rewrite `task_summary.split`, the splits
comment and the Decision table, and re-run `dataset check`.

[^h-split12]: **SPLIT-12** (Should): the curator signs off on the horizon and the test windows of every new temporal
  dataset.
[^h-split10]: **SPLIT-10** (Should): when a label is known only some time after its row, train on the rows whose label
  is known by the window's start, with a gap of about the label's delay; a planning gap or a data snapshot is a gap
  too.
[^h-split14]: **SPLIT-14** (Must): at least three windows, each training on at least half of the data (down to 30% as
  the curator's exception).
[^h-split15]: **SPLIT-15** (Must for the newest window, Should for the others): the newest window is always tested;
  the others are chosen from the use case, and walking back from the newest needs its reason; the number of windows
  aims at the count an IID split of the task would get, counted by training side.

**Issues for the curator:**

1. **Keep the server's address and network as inputs?**

   * **Problem:**
     - The label comes from the server name, which is dropped; the server address (`dst_ip`) and its network (`dst_asn`) are kept, and much of the score comes from looking up known servers: log loss 0.19-0.20 with them and 0.51-0.54 without, a gain of about 0.32-0.35.
     - The source's own models leave the address out and report a lookup of addresses as a separate baseline (68.68% accuracy).
   * **Effect on the task:** with the address, LightGBM log loss 0.195 and 0.192 (newest and oldest window), without both columns 0.507 and 0.544; the blind reviewer's accuracy / macro F1 0.948 / 0.868 with, 0.869 / 0.654 without.
   * **Experiments:** the address alone as a lookup of each server's earlier services scores 0.84-0.88 log loss and 68-70% accuracy, far from the model; 99.9% of test flows go to a server seen before; 0.2-0.74% of test addresses are unseen; 16.7% of the addresses serve several services and carry 62.9% of the flows.
   * **Consistency:**
     - `ugr16` drops its addresses, but its label was assigned on the addresses; here the label comes from the server name, which sets the case apart.
     - `2_month_survival_rate_prediction` kept the source's comparator out; `breast_cancer_prediction` kept the actor's own input (BI-RADS)[^prec]. The question is which of the two the address is.
   * **Panel:**
     - Advocate (keep): the operator holds and uses lists of server addresses (domain practitioner); the paper names an ensemble with the address as future work.
     - Critic (concern, does not ask to drop): the source's models and CESNET's DataZoo treat the address as an "other field", not a model input, and the address is worth less under Encrypted Client Hello and shared CDN fronts.
     - Mediator: rank does not settle it; the address is known at the prediction point[^use6], so it is a weighing call against precedent[^use10].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep both (implemented) | `dst_ip` and `dst_asn` stay as categories; the fact that sets the case apart from `ugr16` (the label comes from the server name, the address is a raw field of the operator's flow record) goes into the Cases table of use_case.md | the operator's own field at the prediction point; the model still beats the lookup by far | much of the score is a lookup of known servers; departs from the source's ML task |
     | B | Drop both | the side-channel task of the source's models | follows the source's models and `ugr16`; tests the traffic features alone | throws away an input the operator has and uses |

   * **Recommendation:** A: the address is a raw field of the flow record, not another predictor's output for the target. **Decision:** A or B?

   **Resolved (2026-12-02, Andrej):** the ok mark: A, `dst_ip` and `dst_asn` stay as categories. Andrej's reason: the departure from the source is fine here, since the source separated the features for analytical purposes while the use case itself would have them; the task then becomes improving over the look-up. The row is in the Cases table of the use-case guide; `dataset.py` unchanged (its shortcut note already gives the operator's view of the address); the record has the CC line.

   **Notes for the AI:** on A, add the row to the Cases table of `.claude/skills/knowledge-curation/references/use_case.md` with the curator's reason. On B, add `dst_ip` and `dst_asn` to the dropped columns in `_clean` and `_feature_types`, rewrite the "Potential shortcut" note and `known`, re-run `dataset check` and the leak and task probes.

   [^use6]: **USE-6** (Must): anything known at the prediction point is a legitimate input, including a number the company itself produces.
   [^use10]: **USE-10** (Must): decide from the use case whether the entity the model predicts for is new or known, before choosing the split; with **SPLIT-13** (Should): look for grouped structure inside a temporal task.
   [^prec]: Precedents from the precedent checker's report: `ugr16` (batch of 2026-11-08), `2_month_survival_rate_prediction` (Lennart, 2026-10-26), `breast_cancer_prediction` (Lennart, 2026-10-15).

2. **Keep the closed world of 102 services, or let the model meet unknown services?**

   * **Problem:**
     - The release's three background classes (`google-background`, `facebook-background`, `default-background`; 8.3% of the release; about 16% of the source's flows by another count, before the per-service sampling) hold flows of services outside the 102 and are left out.
     - So the test never asks the model to reject an unknown service, which a deployed monitor always meets.
   * **Effect on the task:** not measured. An "other" class built from the background flows would be about 8.3% of the release, about as large as the largest service (`google-www`, 7.1-7.9% of a test day), and a mix of many services; tests would then also score how well the model rejects unknown services, which today's numbers do not show. For scale, the input set moves the score by about 0.04 (log loss 0.260 with the first 30 packets only, against 0.220 shipped).
   * **Consistency:** the source's evaluation paper (TMA 2023) trains and scores on the 102 services and names unknown services as a limitation; its data article keeps the background flows "for open-world scenarios".
   * **Panel:**
     - Domain practitioner: an operator always meets unknown services, so prefers 105 classes or an "other" class.
     - Advocate: the source's benchmark task is 102 classes, and the background classes are mixed buckets, not services.
     - Mediator: the fit note now names the closed world[^use8]; the class set is the curator's call[^use5].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | 102 services (implemented) | background flows left out; the fit note names the closed world | the source's benchmark task; every class is one service | no test of unknown services |
     | B | One "other" class | the three background classes merged into one, 103 classes | the model must flag what it does not know | a mixed class whose mix is a sampling artefact |
     | C | 105 classes as released | the three background classes kept apart | the release as published | the background classes are buckets by provider, not services |

   * **Recommendation:** A, the source's task, with the gap stated in the fit note. **Decision:** A, B or C?

   **Resolved (2026-12-02, Andrej):** the ok mark: A, the 102 services, background flows left out; "we follow the source in this case". `dataset.py` unchanged; the record has the CC line.

   **Notes for the AI:** on B or C, change step 1 of `_clean` (map or keep the `-background` classes), the `predicted` and `fit_reason` text and the Decision table, re-run `dataset check` and the task probe.

   [^use5]: **USE-5** (Must): predict what the actor would act on, at the resolution they act on it.
   [^use8]: **USE-8**: the fit is honest; an approximate fit names its gap.

3. **Score plain log loss, or weight the classes equally?**

   * **Problem:**
     - The class mix comes from the source's per-service sampling (the biggest services kept 1 flow in 15, the rarest kept whole), so it is not the network's mix.
     - Plain log loss weighs each class by its share in the release; a class-weighted log loss would weigh the 102 services equally.
   * **Effect on the task:** not measured; the ten rarest services hold 0.08% of a test window and 1.5% of LightGBM's log loss.
   * **Consistency:** the source reports accuracy, macro F1 and macro recall side by side and says only recall does not depend on the sampling; with no single metric chosen by the source, the default is plain log loss on the release's mix[^met5][^met16].
   * **Panel:**
     - Domain practitioner: would pick models by macro recall or a class-balanced log loss, since the mix is a sampling artefact.
     - Advocate: plain log loss scores the probabilities the operator thresholds and adds up.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Plain log loss (implemented) | the fallback on the release's mix | the default; scores the probabilities as used | the mix is the release's sampling, not the network's |
     | B | Class-weighted log loss | each service counts equally | does not depend on the sampling, like the source's macro recall | a new metric choice; the rarest services (15-24 test flows) weigh as much as YouTube |

   **Answer (AI, 2026-12-02):** the sources soften the imbalance in the data and train unweighted, but judge models with class-averaged metrics; measured, plain log loss ranks models like a log loss on the network's own mix, while a class-balanced log loss reorders the close LightGBM variants by how they treat the rare services. The side issue is real but small, and it runs in the operator's favour.
     - **What the sources say about the imbalance** (quotes):
       - Data article (Data in Brief 2023, Sect. 3.4): "we decided to use a dynamic sampling ratio for each service to soften the class imbalances in the dataset"; "The top 5% of services are sampled with a 1:15 ratio", "The rest 35% are sampled with a ratio ranging between 1:2 and 1:9", "the bottom 60% of services are not sampled at all"; the ratios were "updated every five minutes", and the user chooses "whether to use the dataset’s service distribution with softened imbalances" or to resample back to the network's with the published counts.
       - Release README: "Flow counts before sampling can be used to compute sampling ratios of individual services and to resample the dataset back to the original service distribution."
       - Evaluation paper (TMA 2023, footnote 2): "because each service was sampled in a different ratio during the dataset collection (more prevalent services were subsampled more), the class imbalances in the dataset differ from the true distribution of the original network. As a result, the accuracy and F1-score metrics would be different if the models were deployed there. However, the recall metric is not affected by subsampling and thus translates well into the environment of the original network." The paper trains with plain cross-entropy (Sect. IV-A4) and an unweighted LightGBM, and reports accuracy, provider accuracy, macro F1 and macro recall.
       - The group's TLS paper on the same collection design (Computer Networks 2023, Sect. 2.1.2): the sampling is meant "to soften the huge imbalances between the top 20 services and the rest"; "For the purpose of training the 200-services classifier, it is suitable to include all samples of the less prevalent services and omit some samples of the top services." Sect. 6.1: "F1-score is more suitable for comparison of classification performance in high-imbalance settings, such as the one with web services traffic."
       - CESNET-TLS-Year22 (Scientific Data 2024, Methods): "the dynamic sampling strategy ensures that even minority classes are represented with a sufficient amount of flows"; its drift study reports accuracy only.
       - CESNET DataZoo: no class-weight option; rare classes are handled by `min_train_samples_per_app` (default 100, applications below it are disabled). Its overview notes for the newer QUICEXT-25 release: "Compared to previous datasets, which had a per-application sampler to soften class imbalances, CESNET-QUICEXT-25 used 1:100 uniform sampling WITHOUT class rebalancing." The group's example notebooks train LightGBM unweighted and report accuracy and macro recall.
       - Practice in the field (Koumar, Hynek, Čejka, CNSM 2023, Sect. VI): "most of the concerned related works do not deploy any imbalanced learn techniques."
       - Reading: practitioners here soften the imbalance in the data (the per-service sampler), train unweighted on that mix, and judge models with a class-averaged metric next to accuracy; the authors themselves say only the class-averaged recall carries over to the network. Nobody in these sources reweights the loss.
     - **Experiment (2026-12-02):** the shipped definition on the 1-in-20 sample, its three 4-day windows; per window a stratified draw of 1M flows from every earlier flow as training, scored on all flows of the window (684k to 1.29M, not capped at 500k). Scores: plain log loss (the release's mix), class-balanced log loss (the mean over the 102 services of each service's mean log loss), a network-mix log loss (each service's mean log loss weighted by its flows before sampling in that window, from the release's per-day counts), macro recall, accuracy. Values are the mean ± SD over the 3 windows; differences are paired per window. With 1M training flows LightGBM reaches 0.096 to 0.125, against the 0.20 the record gives for 100k.

       | Model | Plain LL | Class-balanced LL | Network-mix LL | Macro recall | Accuracy | Rarest 50: mean LL | Rarest 50: recall |
       |---|---|---|---|---|---|---|---|
       | LightGBM, stabilised, unweighted | **0.096 ± 0.011** | 0.247 ± 0.016 | **0.087 ± 0.010** | 0.938 ± 0.006 | 0.969 ± 0.003 | 0.361 | 0.918 |
       | LightGBM, stabilised, sqrt-balanced weights | 0.096 ± 0.010 | 0.198 ± 0.012 | 0.093 ± 0.010 | 0.949 ± 0.005 | 0.969 ± 0.003 | 0.273 | 0.937 |
       | LightGBM, stabilised, balanced weights | 0.108 ± 0.012 | **0.179 ± 0.012** | 0.113 ± 0.012 | **0.954 ± 0.004** | 0.965 ± 0.004 | 0.240 | 0.945 |
       | the same, probabilities shifted back to the training shares | 0.112 ± 0.012 | 0.393 ± 0.028 | 0.094 ± 0.010 | 0.921 ± 0.007 | 0.965 ± 0.003 | 0.618 | 0.893 |
       | LightGBM, 63 leaves, unweighted | 0.125 ± 0.011 | 0.409 ± 0.026 | 0.101 ± 0.010 | 0.928 ± 0.005 | 0.966 ± 0.003 | 0.601 | 0.906 |
       | the same, probabilities shifted to a uniform prior | 0.139 ± 0.013 | 0.271 ± 0.021 | 0.136 ± 0.014 | 0.945 ± 0.004 | 0.963 ± 0.004 | 0.355 | 0.933 |
       | LightGBM, small (15 leaves, 100 rounds), unweighted | 0.152 ± 0.014 | 0.265 ± 0.012 | 0.154 ± 0.013 | 0.928 ± 0.006 | 0.952 ± 0.004 | 0.347 | 0.915 |
       | LightGBM, 63 leaves, balanced weights | diverged in 2 of 3 windows (9.3 and 10.9; 0.152 in the third) | | | | | | |
       | Logistic regression (numeric inputs, one-hot QUIC version, end reason, top 100 networks) | 1.099 ± 0.028 | 2.096 ± 0.055 | 1.089 ± 0.030 | 0.518 ± 0.007 | 0.670 ± 0.008 | 2.94 | 0.395 |
       | Class shares of the training side | 3.543 ± 0.022 | 6.179 ± 0.006 | 3.112 ± 0.007 | 0.010 | 0.076 | 7.76 | 0 |
       | Uniform over 102 services | 4.625 | 4.625 | 4.625 | 0.010 | 0.000 | 4.63 | 0.02 |

       "Stabilised": 300 rounds, learning rate 0.1, 63 leaves, L2 1, leaf outputs clamped at 2, a hessian floor of 10; the plain 63-leaf runs use a hessian floor of 1 and no clamp. "Rarest 50": the 50 services with the fewest test flows of the window (3.0% of its flows).
     - **Does the ranking change?** Not between model families (LightGBM, logistic regression, the class shares rank the same on every score), but yes among the LightGBM variants, in every window:

       | Pair (A minus B, paired over 3 windows) | Plain LL | Class-balanced LL | Network-mix LL | Macro recall |
       |---|---|---|---|---|
       | stabilised unweighted minus stabilised balanced | -0.012 ± 0.001 | +0.068 ± 0.005 | -0.026 ± 0.002 | -0.016 ± 0.003 |
       | stabilised unweighted minus stabilised sqrt-balanced | -0.0006 ± 0.0003 | +0.049 ± 0.008 | -0.006 ± 0.000 | -0.012 ± 0.004 |
       | 63 leaves unweighted minus small unweighted | -0.027 ± 0.003 | +0.144 ± 0.015 | -0.054 ± 0.003 | -0.000 ± 0.001 |

       Plain log loss picks the unweighted model, the class-balanced one the balanced-weight model; the network-mix log loss keeps the plain ranking of the 10 models that trained, except that the balanced-weight model drops from third to fifth (0.113 on the network, behind its own prior-shifted version, 0.094, and the 63-leaf unweighted model, 0.101). A post-hoc prior shift, no refit, moves a model between the two: the 63-leaf LightGBM goes from 0.409 to 0.271 class-balanced log loss when its probabilities are shifted to a uniform prior, and loses 0.014 plain log loss.
     - **Where plain log loss comes from:**

       | Model | Top 10 services: share of flows | their share of plain LL | Rarest 50: share of flows | their share of plain LL |
       |---|---|---|---|---|
       | LightGBM, stabilised, unweighted | 55.5% | 45.6% | 3.0% | 6.4% |
       | LightGBM, 63 leaves, unweighted | 55.5% | 37.1% | 3.0% | 8.7% |
       | LightGBM, stabilised, balanced | 55.5% | 58.6% | 3.0% | 3.9% |

       On the network the mix is steeper: the same top 10 services hold 76% of the flows before sampling, the rarest 50 0.4% (release counts, each window). A class-balanced log loss gives the top 10 services 9.8% of the score and the rarest 50 49%.
     - **The side issue:** yes, a model can win plain log loss while being worse on the rare services, but the gap is calibration and a few points of recall, not failure. The 63-leaf LightGBM beats the small one by 0.027 ± 0.003 plain log loss at the same macro recall (0.928), while its rarest 50 services score a mean log loss of 0.60 against 0.35 (class-balanced log loss 0.409 against 0.265); the stabilised unweighted model beats the balanced one by 0.012 ± 0.001 with rarest-50 recall 91.8% against 94.5%. A model that is poor on the rare services in the plain sense (logistic regression, rarest-50 recall 40%) loses on every score. The network weighs rare services even less than the release, so the plain-log-loss winner is also the network's winner; plain log loss under-rewards rare-service quality relative to the source's macro recall, it does not reward neglecting them.
     - **A second effect against weighting:** LightGBM with balanced weights at a plain setting diverged in two of three windows (log loss 9 to 11): the largest weights (about 230 for the rarest service, 41 to 43 of the 1M training flows, against 0.13 for the largest) need clamped leaf outputs to train. A class-balanced score would make that trick part of the task; none of the sources train with class weights.
     - **Reading for the options:** A scores what an operator deploying on the network would see (the network-mix ranking), B what the source's macro recall measures (each service equal). The two disagree only among close LightGBM variants, by 0.01 to 0.03 plain log loss, and the disagreement is mostly the prior the probabilities carry, which a participant can change after fitting. A network-weighted log loss (each test flow weighted by its service's sampling ratio, from the published counts) would be the most deployment-faithful score, but it is a design weight in the score, which the metric rules leave out, and it ranks like A here.

   * **Recommendation:** A (plain log loss), unchanged, now with evidence: it ranks the models as a log loss on the network's own service mix does (only the balanced-weight model moves, from third to fifth), the sources train unweighted on the softened mix, and the side issue is small (a plain-log-loss win of 0.01 to 0.03 for models less calibrated on the rarest services, at equal or slightly lower macro recall). B would follow the source's class-averaged metrics but reward a post-hoc prior shift (0.409 to 0.271 without a refit) and class weights that make a plain LightGBM diverge. Add to the metric reason that the rarest 50 services carry 4% to 9% of the score (3% of the flows) and that the score does not carry the network's mix, where the top 10 services hold 76% of the flows. **Decision:** A or B?

   **Resolved (2026-12-02, Andrej):** the ok mark: as implemented (A), plain log loss on the release's class mix, the AI's answer stands. `dataset.py` unchanged (the metric reason as it was); the record has the CC line.

   **Notes for the AI:** on B, declare a class-balanced log loss in `metric` (check the library has one, or propose it), re-run `dataset check` and the task probe.

   [^met5]: **MET-5** (Should): a paper's metric is the source's metric only when it is one deliberate choice; several reported ones mean the fallback; with **MET-6** (Should): a threshold metric only with a threshold the source fixes.
   [^met16]: **MET-16** (Should): a survey or design weight is never a feature; the task is scored unweighted.

4. **Accept the stratify warning with this text?**

   * **Problem:**
     - `dataset check` warns that the split is stratified on `service`, which has 102 values.
     - `service` is the target itself, stratified on purpose so each 500k test window keeps its rare services (15-24 test flows of the rarest), and a benchmark's 1M draw from a train side keeps the class shares (`train_sampling` stratifies on the service); since the port onto main each train side holds every earlier flow of the sample (4.19M to 6.17M), so it is no longer a stratified draw in the container (corrected 2026-12-01).
   * **Effect on the task:** none; the draws keep the class shares of each window and of a benchmark's training million, which the check takes for a high-cardinality column other than the target.
   * **Consistency:** keeping every class in each window follows the rare-class rule[^tp8].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Accept | the text below written into `dataset.py` on yes | the warning is answered with its reason; the rare services stay in every window | none found |
     | B | Do not accept (implemented) | the warning stays open | none | a known, explained warning stays on the dataset |

   * **Recommendation:** A. **Decision:** accept the warning with this text, yes or no?

   **Resolved (2026-12-02, Andrej):** the ok mark: as implemented (B), the warning is not accepted and stays open on the dataset; `dataset.py` unchanged; the record has the CC line.

   **Notes for the AI:** on yes, write `accepted_check_warnings = {"task_stratify_high_cardinality": "service is the target (102 classes); the row budget is stratified on it on purpose so each 500k test window keeps its rare services (15-24 test flows of the rarest) and a benchmark's 1M training draw keeps the class shares"}` in `dataset.py` and re-run `dataset check`.

   [^tp8]: **TP-8**: rare classes stay; the cut keeps every class in each window.

5. **Keep dropping the smallest server-side size bin now that its six non-zero flows ship?**

   * **Problem:**
     - `psize_bin1_rev` (server packets under 16 bytes) is 1 to 3 in 6 of the 7.0M sampled flows and 0 in all others; it was dropped as constant because none of the 6 was in the earlier frame of a random 1M per train side[^clean5].
     - Main's row budget, met in the port onto main (AI, 2026-12-01), keeps every earlier flow on a train side and caps only the test windows, so the container now holds the 7.0M sampled flows but the newest window's unsampled ones, and 5 of the 6 flows ship (counted below).
     - The column is then constant neither over the task rows nor in the shipped frame, so the reason given for the drop no longer holds; ember2024_malware_detection's issue 3 (one rule for both) has the same answer turn.
   * **Effect on the task:** none measurable: 5 non-zero values in 6.67M shipped flows. All six non-zero flows are `apple-privaterelay` (76,201 flows in the frame), so the column carries a sliver of that class's signal, nothing more.
   * **Experiments:** counted on the prepared 1-in-20 sample (7,026,437 flows of the 102 services, Prague days as `_clean` sets them; no model), 2026-12-01; `psize_bin1` (client side) is 0 in every flow:

     | Flow's day | `psize_bin1_rev` | Where it falls | Ships |
     |---|---|---|---|
     | 3 November | 1 | train side of all three windows | yes |
     | 4 November (two flows) | 1, 1 | train side of all three windows | yes |
     | 14 November | 2 | train side of all three windows | yes |
     | 21 November | 1 | middle window's test period, train side of the newest | yes (in the frame; tested only if drawn into the middle window's 500k) |
     | 24 November | 3 | newest window | only if drawn into its 500k of 860,292 |
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Drop (implemented until 2026-12-02) | `psize_bin1_rev` stays in the dropped constants | the column set as reviewed | drops a column that is not constant, with a reason that no longer holds |
     | B | Keep (implemented) | `psize_bin1_rev` ships, with the client side's `psize_bin1` still dropped as constant | the histogram as the source publishes it; the constant-column rule as written | one more column of almost only zeros |

   * **Recommendation:** B: the count settles the condition (5 of the 6 flows are in the frame, 4 of them on every train side), so the column is not constant in what ships and the drop's reason no longer holds. **Decision:** A or B?

   **Resolved (2026-12-02, Andrej):** B. Keep.
   CC (2026-12-02, Andrej): `psize_bin1_rev` ships; on the full release it is non-zero in 79 of 140,473,648 service flows (1 to 3, all `apple-privaterelay`), and the client side's `psize_bin1` is not constant either (16 flows, 11 services), so it ships too: 32 histogram columns.

   **Notes for the AI:** on B, remove `"psize_bin1_rev"` from the constant-column drop in `_clean` and its comment, rewrite the "Constant over the task rows" bullet (the client side's bin only; the server side's 6 non-zero flows, all `apple-privaterelay`, 5 in the frame) and the histogram bullet (31 count columns, 133 features), re-run `dataset check`. On A, rewrite the drop's reason (it is no longer "none in the shipped frame").

   [^clean5]: **CLEAN-5** (Should): drop constant columns, all-missing columns and exact copies of another column.

6. **Keep the fixed 1-in-20 sample of the release, taken before the windows are cut?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: the panel recorded the sample as a departure under "Changed (no decision needed)", so no curator has decided it, and the guide sentence the departure cites is gone from main.
   * **Problem:**
     - `_prepare_raw_files` keeps 1 flow in 20 of the release (a fixed hash of the flow id) before any window is cut: 7,026,437 of the release's 140.47M service flows, so each train side holds 4.19M to 6.17M flows instead of about 84M to 123M.
     - The departure note cites a definitions-guide sentence that a temporal frame is not sampled before the split, which main's guide has replaced by windows built on the full data and train sides that keep all earlier rows (a benchmark draws its million at fit time), and no guide rule names a sample taken before the windows.
     - The reason given still holds: the 28 daily files hold 153M flows (89 GB unpacked), which no build holds.
   * **Effect on the task:** for the benchmark's fit, none expected: it draws a random 1M of the newest year before each window, here all earlier flows, and a uniform hash keeps every day and service at the same rate (class shares of the sample match the release per window and train side, chi-square p 0.35 to 0.99, the definition's note). What changes is what a model can see beyond 1M rows (at most 6.17M flows), and rarer server addresses appear less often in the history: 0.06% to 0.14% of test rows carry a category the train side never shows (the README's window table, mostly `dst_ip`), which a full history would lower.
   * **Experiments:** none run; the effect of a larger history on the score was not measured.
   * **Consistency:** no other v0.2 definition samples before its windows; `_1m` versions keep every train row and cap the test windows at 500k.
   * **Panel:** recorded as a departure by the builder; nobody disputed it (the panel's agreed changes).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the 1-in-20 sample (implemented until 2026-12-02) | the departure note reworded to cite main's guide (train sides keep every earlier row) and the size that forbids it | a benchmark's 1M draw has the release's mix; the build fits | history beyond 6.17M flows is lost; a departure from the row budget's rule |
     | B | A larger fixed sample (1 in 10) | the same hash with a smaller modulus: about 14.05M service flows, train sides about 8.4M to 12.3M | twice the history for models that read more than 1M rows; fewer unseen addresses | a frame about twice as large (6.67M rows now); build memory not measured; no change for a 1M fit |
     | C | The whole release, no sample before the split (implemented; the curator's choice) | all 153,226,273 flows written, 140,473,648 of the 102 services; the row budget caps each test window at 500k and a benchmark fits on a random 1M of each train side | every train side holds every earlier flow, as the row budget's rule asks; no departure to explain | a frame of 136M rows and a build of about 450 GB of memory |

   * **Recommendation:** A: the sample changes nothing for the benchmark's 1M fit, and a larger one doubles the build for models that read beyond the budget; the point deserves a look because a departure from the row budget's rule was never put to a curator and its cited rule has changed. **Decision:** A or B?

   **Resolved (2026-12-02, Andrej):** the full release, no sample before the split; the common row budget and sampler do the rest.
   CC (2026-12-02, Andrej): `_prepare_raw_files` now writes all 153,226,273 flows (140,473,648 of the 102 services) and the departure note is gone; each train side holds 76.5M to 135.4M flows, from which a benchmark draws its 1M, and each one-day test window keeps 500k of its 1.87M to 7.89M flows.

   **Notes for the AI:** on A, reword the "Departure:" bullet of `curation_comments`: the row budget's rule (definitions guide, "Larger than the row budget": every train side keeps all earlier rows) instead of the removed "a temporal frame is not sampled" sentence; re-run `dataset check`. On B, set `SAMPLE_ONE_IN = 10`, re-run `_prepare_raw_files` (the whole zip is read again), update every count in `curation_comments`, the splits comment and the Horizon block, re-run `dataset check` and the task and leak probes.

   **Note (AI, 2026-12-12):** the Consistency line's "no other v0.2 definition samples before its windows" no longer holds: sorel_malicious_pe keeps a sample by SHA-256 prefix (four sixteenths of its release, 4,876,749 of 19,389,877 files, since 2026-12-13) before its split. The decision above does not rest on it.

7. **Keep the whole-flow columns, which exist only once the flow ends?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: every input the definition keeps under a "Potential leak, kept on purpose" note gets its own curator issue; this one was settled by the panel's use-case rewording, with no curator words.
   * **Problem:**
     - The flow's counters (`duration`, bytes and packets each way), `flow_end_reason` and the 30 packet-histogram columns are computed over the whole flow, so they exist only when the flow record is exported (idle for 65 s, or after 5 minutes).
     - The definition keeps them because the use case was reworded to labelling exported records (reporting, accounting, audit); the source's evaluation paper names inline uses, "QoS prioritization, or the enforcement of network-usage policies", which act before the flow ends.
   * **Effect on the task:** at a point right after the first 30 packets, without these columns and `time_first`, a LightGBM scores mean log loss 0.260 against 0.220 with the shipped features (3 windows, the panel's task gamer); the panel measured a gain of 0.034 to 0.045 per window.
   * **Consistency:** the record's screening counts the flow statistics, histograms and end reasons among the inputs of the paper's own LightGBM, so the source's model reads them too; the prediction point is the use case's[^c7-use3].
   * **Panel:** the task gamer found the gain; the mediator had the use case reworded to the export point and the score put in the notes; nobody asked to drop the columns.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep them at the export point (implemented) | the use case labels exported flow records; the first-30-packets score stays in the notes | the operator's flow record as exported; the source's model reads the same columns | not the inline decision the source names first |
     | B | Drop them: predict after the first 30 packets | `duration`, bytes and packets each way, `flow_end_reason` and the 30 histogram columns leave (96 features); the use case returns to the inline decision | fits QoS prioritization and policy enforcement, the source's named uses | departs from the paper's input set; the reporting use case loses information it holds |

   **Answer (AI, 2026-12-02):** the sources name inline uses, but their models, their collection point and the operator's own deployment all work on the exported flow record; A is the realistic task, B a narrower variant that would not serve the named inline uses either.
     - **Use cases the sources name** (quotes):
       - Evaluation paper (TMA 2023, Sect. I): "The motivation behind TLS service classification arises from a number of reasons, such as SNI faking [7], Encrypted Client Hello [8], QoS prioritization, or the enforcement of network-usage policies." The same section frames the problem as monitoring: "it might not be feasible for monitoring infrastructure on the service-provider level to handle decryption on such a scale".
       - The group's TLS paper (Luxemburk and Čejka, "Fine-grained TLS services classification with reject option", Computer Networks 2023, Sect. 1): "Network operators leverage information about web services for firewall decisions, QoS prioritization, and enforcement of network-usage policies."
       - Data article (Data in Brief 2023, Value of the Data): research uses only, "the design and real-world evaluation of QUIC web services classifiers", traffic-type classifiers, out-of-distribution detection and "other deployment-related problems"; it names no operator decision (no QoS, no early classification).
       - So there are three candidate uses: (1) inline control (QoS, policy, firewall), named as motivation; (2) visibility on exported flow records (monitoring, reporting, accounting, audit), the frame the paper's own words and pipeline fit; (3) a research benchmark of classifiers on flow records, what the data article offers.
     - **What the source's models read:** the whole-flow record, not the first 30 packets.
       - TMA Sect. IV-A1b: "We use all FLOWSTATS fields available in the dataset: the number of transmitted bytes and packets in both directions, the duration of flow, and the flow export reason." The histograms "contain binned counts of packet sizes and inter-packet times for each direction across the entire flow."
       - Sect. IV-B: the LightGBM uses "the same FLOWSTATS and PSTATS input features"; "LightGBM relies much more on FLOWSTATS features—the relative importance of FLOWSTATS and packet sizes is almost the same" (Sect. IV-B2).
       - The paper does not separate early from late classification; its only packet-position variant drops the first eight (handshake) packets for robustness to drift (Sect. VI-VII: "In encrypted traffic analysis, it is standard to use the first N packets of communication").
       - Data article (Sect. 3.2): the exporter ran with "an active timeout of 5 min and an inactive (idle) timeout of 65 s", and the "histograms are not limited to the first 30 packets". The export reason and the duration exist only at export.
     - **Where the operator deploys it:** a passive collector of exported records, not an in-path device.
       - Data article (Sect. 3): the monitoring points are "connected to a single or multiple 100 Gbps peering lines via passive optical TAPs"; flows go over IPFIX to "a single flow collector" (IPFIXcol2) and on to the NEMEA framework for "stream-wise and efficient flow processing". A tap sees a copy of the traffic, so it can label but cannot prioritise or block a flow.
       - The same group's flow extension for classification computes its features over the whole flow and is exported with the record; "the NetTiSA plugin has already been deployed in the production CESNET2 network with eight monitoring probes, with approximately 200 thousand flows each second" (Koumar, Hynek, Pešek, Čejka, NetTiSA, arXiv 2310.05530, Sect. 8). CESNET's production path for classification features is the exported record.
       - The TLS paper (Sect. 2.1.1) gives the export-time logic for long connections: "the label predicted for the handshake flow can be reused for the rest of the TLS communication", i.e. the first exported record labels the later ones, which is accounting and reporting, not an inline decision.
     - **Realism and impact:**
       - Inline QoS or policy enforcement is the higher-stakes use per decision, but it runs on an in-path device that decides within the first few packets; neither the release's collection (passive taps, export after 65 s idle or 5 min) nor its features (the first 30 packets as exported, no per-packet timing of the decision) reproduce that device. Option B's point "after the first 30 packets" is not that point either: 59% of the flows have fewer than 30 packets, so for them B's point is the end of the flow, and a QoS device would not wait 30 packets.
       - Visibility on exported records is the pipeline CESNET itself runs and what the paper's models implement; with Encrypted Client Hello the server name disappears from exactly these records, which is the paper's stated reason for the work.
       - The cost of the choice is small: the whole-flow columns gain 0.034 to 0.045 log loss per window (0.220 against 0.260 at the first-30-packets point; the panel's task gamer, 3 windows), a moderate gap; both points leave a hard task.

   * **Recommendation:** A: the evaluation paper's own models read the flow counters, the export reason and the whole-flow histograms; the release comes from passive taps feeding a flow collector, the path CESNET also uses in production for its whole-flow classification features; the inline uses the paper names would need an in-path device that decides within a few packets, which neither option reproduces; B's 30-packet point matches no named device. The whole-flow columns are worth 0.034 to 0.045 log loss. B stays a defensible second task if the benchmark should measure early classification, not a replacement. **Decision:** A or B?

   **Resolved (2026-12-02, Andrej):** the ok mark: as implemented (A), the whole-flow columns (the flow's counters, `flow_end_reason`, the packet histograms) stay at the export point. `dataset.py` unchanged; the record has the CC line.

   **Notes for the AI:** on B, drop the 36 whole-flow columns in `_clean` and `_feature_types` (keep `ppi_len`, `ppi_duration`, `ppi_roundtrips`, which count the first 30 packets), rewrite the use case, `known`, the prediction-point bullet and the histogram bullet, re-run `dataset check` and the task and leak probes; decide `time_first` on its own (the monitor holds the start time at either point).

   [^c7-use3]: **USE-3** (Must): name the prediction point; a value that did not exist at that point is a leak (with **LEAK-10**, Must: a feature holds only what existed at the prediction point).

8. **Accept the stratify warning on `service`, the target?**

   * **Problem:**
     - `dataset check` warns `task_stratify_high_cardinality` because the split stratifies on `service` (102 values), which is the target itself; the check never compares the stratify column with the target, and its own hint says "usually you want the target column".
     - Issue 4 found no effect on the task and recommended accepting, but the 2026-12-02 mark "ok, as implemented" kept B (not accepted) with no fact that sets this dataset apart.
     - The same curator accepted the same warning on the target on cns_tumor_methylation_classification and sarcoma_methylation_classification a week later.
   * **Reopens:** issue 4, settled by Andrej on 2026-12-02 as option B (the warning stays unaccepted).
   * **Background:** the time windows fix the splits by day; stratifying on the service only shapes the random 500k draw inside each test day, so that every service stays in every window (each test day holds all 102 services)[^r8c].
   * **Effect on the task:** none; the rows, windows and scores are the same either way, only the warning's state on the dataset changes.
   * **Experiments:** the rarest service in each stratified 500k test window, counted on the kit's splits (split auditor); the recorded figure came from the earlier 1-in-20 sample:

     | Count | Recorded (issue 4, 1-in-20 sample) | Second round (shipped frame; 17 / 22 / 27 Nov) | Source |
     |---|---|---|---|
     | test flows of the rarest service | 15-24 | 6 / 18 / 9 | split auditor |
     | services in each test window | 102 | 102 / 102 / 102 | split auditor, claim auditor |

   * **Consistency:** cns_tumor_methylation_classification (74 diagnoses) and sarcoma_methylation_classification (59 diagnoses) accepted the warning on the target; their accepted texts give as the reason that their fixed source or centre sets ignore the stratification[^r8d]. Here the stratification does shape something: the 500k draw inside each test day, which is the purpose of stratifying on the target. Either way the warning is a false positive. No other definition has it, and leaving it open here departs from both[^r8a][^r8b].
   * **Panel:** the devil's advocate and the critic find decision 4 falls (a known false positive left open); the precedent checker calls it a departure without a stated reason; the advocate concedes it; the mediator rules it falls and recommends A.
   * **Reflection:** the issue misled. Issue 4 marked "Do not accept" as the implemented row while it recommended A, so the `ok` mark (as implemented) took B, with no reason given. A warning that follows from the chosen split should have reached the curator already accepted, together with that split[^r8e].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Accept (implemented: the check no longer raises it) | the warning goes into the accepted warnings with the text below; the README lists it as accepted on purpose | the warning is answered with its reason; matches the two methylation datasets | none found |
     | B | Leave open (implemented until 2026-12-12) | the warning stays open on the dataset | the 2026-12-02 call | a known false positive stays open; no fact sets the case apart from the two acceptances |

   * **Recommendation:** A: the warning fires on the target, which its own hint recommends, the split is fixed by day, and the same warning was accepted on two later many-class datasets. **Decision:** A or B?

   **Notes for the AI:** on A, write `accepted_check_warnings = {"task_stratify_high_cardinality": "service is the target (102 classes); the time windows fix the splits, and stratifying on the service only shapes the 500k draw inside each test day, which keeps every service in every window"}` in `dataset.py` (replacing any older wording), re-run `dataset check`, and add a CC line to the record (review issue 8, A) that supersedes the 2026-12-02 one on issue 4. On B, nothing changes; a CC line gives the fact that sets the case apart from cns_tumor_methylation_classification and sarcoma_methylation_classification. Outside this record: the check could skip itself when the stratify column is the target (a change to the check for every many-class dataset, for a GitHub issue).

   **Andrej (2026-12-12, change):** Option A: Accept.

   **Resolved (2026-12-12, Andrej):** A: the warning is accepted in substance and no longer raised, since the check stopped warning when the stratification column is the target (changed for every dataset on 2026-12-12), so nothing goes into `accepted_check_warnings`. This supersedes the 2026-12-02 decision on issue 4. `dataset.py` unchanged for it; the record has the CC line. `dataset check` (2026-12-12, after issues 9 and 10): 0 errors, no `task_stratify_high_cardinality`; its one warning, the task summary's row and fit fields over 70 words, came from this round's text fixes and is fixed (the definition check is clean).

   [^r8a]: definitions.md, "Bundle checks": a warning that is correct for the dataset goes into `accepted_check_warnings` with its reason.
   [^r8b]: principles.md, "Consistent judgement": a precedent decided the other way, and the same curator on the same rule, ask for the fact that sets the case apart.
   [^r8c]: **TP-8**: rare classes stay; the cut keeps every class in each window.
   [^r8d]: cns_tumor_methylation_classification, the accepted warning in `dataset.py` (its split set by review issue 12, Andrej, 2026-12-07): "the shipped splits are the three fixed source sets of `_make_splits`, which do not stratify"; sarcoma_methylation_classification, the accepted warning in `dataset.py` (review issue 5, Andrej, 2026-12-09): "the centre sets fix the folds, so the stratification does not shape them".
   [^r8e]: review practice: a warning that follows from the chosen split is proposed for acceptance with the split decision, not as an item of its own.

9. **Sign off the packet directions `ppi_dir_02` to `ppi_dir_30` as numbers, an exception to the rule that a code is a category?**

   * **Problem:**
     - `ppi_dir_02` to `ppi_dir_30` hold only +1 (client to server), -1 (server to client) or missing, a two-valued code that the cleaning rule types as a category[^r9a], yet the definition keeps them as numbers and calls this "a named exception".
     - The exception comes from the AI assessment of 2026-11-09: no curator CC line covers it, and the rule's cases table has no row of kind `exception` for this dataset[^r9b].
     - An exception to a rule needs the curator's sign-off.
   * **Background:**
     - The fact the definition gives: the field's packet-sequence models multiply each packet's size by its direction's sign, so the number carries the meaning, and +1 / -1 as numbers lose nothing.
     - The column auditor found only +1, -1 or missing in the 29 columns (no other value), missing exactly past the flow's packet count `ppi_len`; `ppi_dir_01` is always +1 and is dropped as constant.
     - The library has no special-feature kind for a packet sequence yet; the definition says to revisit when one lands.
   * **Effect on the task:** none on the information; as numbers or as two-level categories the columns hold the same information, and only how a model reads them changes (a sign it can multiply, or 29 categorical columns).
   * **Consistency:** the one exception to this rule so far kept codes as numbers for a different fact: credit_card_clients_default's undefined repayment codes stay on the one delay scale because they are each column's most common values[^r9c]. No packet-sequence dataset has been decided under the rule (tls_os_fingerprinting_masaryk_1m has no packet sequence).
   * **Panel:** the precedent checker found the departure with its fact named but no sign-off and recommends confirming it; the critic asks for the sign-off and the cases row; the domain practitioner, as the operator, confirms the field encodes directions as +1 / -1 numbers; the advocate concedes the missing sign-off; the mediator recommends A.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Sign off the exception (implemented until 2026-12-12) | the columns stay numbers; a CC line and a cases row of kind `exception` record the fact; revisit when a packet-sequence feature kind lands | the encoding the field uses; lossless; no data change | one more exception to the rule |
     | B | Make them categories (implemented) | `ppi_dir_02` to `ppi_dir_30` typed as two-level categories, the exception sentence removed | the rule as written | loses the arithmetic sign the field's models use; 29 more categorical columns |

   * **Recommendation:** A: the values are a sign, not a label of a state, the numbers are lossless, and the field's models use them as numbers. **Decision:** A or B?

   **Notes for the AI:** on A, add a CC line to the record (review issue 9, A: `ppi_dir_02` to `ppi_dir_30` stay numbers, +1 / -1, an exception to CLEAN-14 because the field's sequence models multiply the sizes by the sign and the numbers are lossless; revisit when a packet-sequence feature kind lands) and a CLEAN-14 row of kind `exception` in `knowledge-curation/references/cleaning_features.md` with that fact, the date and the curator; `dataset.py` stays as it is. On B, type the 29 columns as `category` in `_feature_types`, drop the exception sentence from the packet-sequence note, re-run `dataset check` and the task and leak probes.

   **Andrej (2026-12-12, change):** Option B: Make them categories.

   **Resolved (2026-12-12, Andrej):** B: `ppi_dir_02` to `ppi_dir_30` ship as categories in words, `client to server` (+1) and `server to client` (-1), missing past the flow's packet count; `_clean` raises on any other value, `_feature_types` lists the 29 columns as categorical, and the packet-sequence note no longer names an exception to the rule that a code is a category (a model can rebuild the sign from the category). No cases row is added (no exception remains). `dataset check` (2026-12-12): 0 errors, 135,926,482 rows; the stratify warning of issue 8 is gone. Task probe (3 windows, the directions as categories): random forest log loss 0.614 (macro ROC AUC 0.962), class shares 3.537; the linear model (24.9) and the default LightGBM (22.5) collapse as they did before the change (24.5 and 21.8 in the second round's probe). Leak probe: stopped after three hours with its first lines only (all features 0.504, shallow trees 0.656 / 0.672, against 0.508 and 0.654 / 0.673 before the change); the single-feature rows were not reached.

   [^r9a]: **CLEAN-14** (Should): a fixed, finite set of values is typed as a category, by meaning.
   [^r9b]: principles.md, "Exceptions and amendments": an exception names its fact and the higher principle it serves, and goes in as a row of kind `exception` in the rule's cases table.
   [^r9c]: CLEAN-14 cases table, credit_card_clients_default, kind `exception` (Andrej, 2026-11-04).

10. **Keep the whole-flow columns, now that their gain measured on the shipped frame is 0.013-0.017 log loss, not 0.034-0.045?**

   * **Problem:**
     - The definition's `Potential leak, kept on purpose:` note gives the whole-flow columns' size as mean log loss 0.260 without them against 0.220 with them (a gain of 0.034-0.045 per window), measured on the earlier 1-in-20 sample with 100k training flows.
     - On the frame that ships, with the benchmark's random 1M training flows and the stored 500k test windows, the gain is 0.013-0.017 per window (devil's advocate).
     - A potential leak kept on purpose is the curator's call, so a changed size goes back to the curator[^r10b]; A keeps the columns with the note restated, B drops them.
   * **Reopens:** issue 7, settled by Andrej on 2026-12-02 as option A (the columns stay at the export point).
   * **Background:**
     - The whole-flow columns are the flow's counters (`duration`, bytes and packets each way), `flow_end_reason` and the 32 packet-histogram columns: they exist only once the flow record is exported (idle for 65 s, or after 5 minutes), which is the use case's prediction point.
     - The comparison point is "right after the first 30 packets": the same model without these columns and without `time_first`.
     - The frame changed on 2026-12-02 (the full release and one-day windows) after the first-round measurement.
   * **Effect on the task:** with the columns, a model scores 0.013-0.017 lower log loss than at the first-30-packets point. The gain is smaller in log loss because the 1M fit scores lower overall. As a share of the score it has not moved: the first-30-packets point costs about 15% of the log loss on every frame (table).
   * **Experiments:** LightGBM log loss (lower is better), with all shipped features and at the first-30-packets point. The second-round rows are on the three shipped windows (17 / 22 / 27 Nov). The recorded row is on the earlier three four-day windows. The second-round runs use 200 rounds, learning rate 0.1 and `max_delta_step` 2 (the claim auditor 31 leaves; the devil's advocate 63 leaves, L2 1, `min_sum_hessian_in_leaf` 10). The share is the gain divided by the first-30-packets score:

     | Frame and training size | All features | First-30-packets point | Gain per window | Gain as share of the score | Source |
     |---|---|---|---|---|---|
     | 1-in-20 sample, 100k training flows (recorded) | 0.220 (mean of 3 windows) | 0.260 (mean) | 0.034-0.045 | 15% (of the means) | first-round task gamer; the definition's note, issue 7 |
     | 1-in-20 sample, 150k training / 100k test flows per shipped window | 0.133 / 0.179 / 0.136 | 0.164 / 0.213 / 0.164 | 0.028-0.035 | 19% / 16% / 17% | second-round claim auditor |
     | shipped frame, a random 1M training flows, the stored 500k test flows | 0.078 / 0.104 / 0.074 | 0.092 / 0.122 / 0.087 | 0.013-0.017 | 16% / 14% / 15% | second-round devil's advocate |

   * **Consistency:** tls_os_fingerprinting_masaryk_1m has the same export point and keeps its flow duration; the precedent checker finds issue 7 consistent with it[^r10a].
   * **Panel:** the devil's advocate measured the smaller gain and finds decision 7 stands with the alternative cheaper than recorded; the advocate: the smaller gain makes the choice matter less, not a reason to change it; the critic: issue 7 was a weighing whose cost the curator saw inflated; the mediator: decision 7 stands, it rests on the export point. The second round's task gamer had not reported when this was written; a known exploit becomes an issue only if its measured gain differs from the restated note.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the columns, restate the note (implemented) | the whole-flow columns stay at the export point; the note gives 0.013-0.017 per window on the shipped frame with the 1M draw, labelled with frame and training size | the operator's flow record as exported; the source's models read the same columns; the note matches what ships | not the inline decision the source names first |
     | B | Drop the whole-flow columns | the 38 columns leave (96 features), the prediction point moves to right after the first 30 packets, the use case returns to the inline decision | fits QoS prioritization and policy enforcement, the source's named uses | departs from the paper's input set; the reporting use case loses what its record holds; reverses issue 7 |

   * **Recommendation:** A. Issue 7 kept the columns because of the export point, not because of the gain's size. On the shipped frame the gain is smaller in log loss but the same share of the score (about 15%), so the weighing has not moved. The note should give the size that holds for what ships. **Decision:** A or B?

   **Notes for the AI:** on A, rewrite the `Potential leak, kept on purpose:` sentence in `curation_comments`: "at a point right after the first 30 packets, without these whole-flow columns and `time_first`, a LightGBM scores 0.092 / 0.122 / 0.087 log loss against 0.078 / 0.104 / 0.074 with the shipped features (17 / 22 / 27 November; trained on a random 1M flows of each train side, tested on the stored 500k; a gain of 0.013-0.017 per window)"; re-run `dataset check`; a CC line (review issue 10, A). On B, follow issue 7's notes for B: drop the 38 whole-flow columns in `_clean` and `_feature_types` (keep `ppi_len`, `ppi_duration`, `ppi_roundtrips`), rewrite the use case, `known`, the prediction-point bullet and the histogram bullet, re-run `dataset check` and the task and leak probes, decide `time_first` on its own, and add a CC line that supersedes issue 7's.

   **Andrej (2026-12-12, ok):** We had very specific and clear reasons for this decision. Both options are valid and are slightly different tasks:  We go with the visibility on exported flow records task. It matches what the source's models actually do, even though it does not match the use case the source names as its motivation.

   **Resolved (2026-12-12, Andrej):** as implemented (A): the whole-flow columns stay at the export point. The `Potential leak, kept on purpose:` note in `dataset.py` now gives the size on the shipped frame (0.092 / 0.122 / 0.087 log loss at the first-30-packets point against 0.078 / 0.104 / 0.074 with the shipped features, 17 / 22 / 27 November, a random 1M training flows, the stored 500k test flows: a gain of 0.013-0.017 per window, about 15% of the score) and the curator's reason: the task is the visibility on exported flow records, which is what the source's models do, not the inline use the source names as its motivation. The use case (labelling exported flow records for reporting, accounting and audit) and the fit note already say the same; the record has the CC line.

   [^r10a]: **USE-3** (Must): name the prediction point; a value that did not exist at that point is a leak (with **LEAK-10**, Must: a feature holds only what existed at the prediction point).
   [^r10b]: review practice: every `Potential leak, kept on purpose:` note gets its own curator issue; one whose measured size changes goes back to the curator.

11. **Sort the target's 102 categories, or name the order they ship in?**

   * **Problem:**
     - `service` ships as a category whose 102 values run in first-appearance order (`discord`, `instagram`,
       `facebook-graph`, `facebook-media`, `google-www`, ...), while the scorer reads a probability array in the
       sorted order of the classes.
     - A participant who takes the cheap path on a 136M-row frame — fit on `y.cat.codes`, hand back `predict_proba`
       in code order — is scored through a permutation of 102 classes.
     - Neither the generated page nor the task description a participant receives names the order.

   * **Background:** the contract is documented (the sorted order of the classes, or a frame whose columns are the
     class names, which the scorer matches by name), so this is not a scorer defect; it is a shipped frame whose own
     order differs from the order the score reads. Sorting in `_clean` changes the stored frame, so it takes effect
     only when the container is next built, and this frame costs about 450 GB to build.

   * **Effect on the task:** none on rows, features, folds or the metric. It decides whether an accurate model can be
     scored at 32.8 by a mistake the frame invites, and read that as a property of the task.

   * **Experiments:** the blind reviewer, who did not know the stored order was unsorted, found it from the kit and
     measured the cost on fold r0f0:

     | prediction | scored | log loss |
     |---|---|---|
     | random forest, fold r0f0 | as intended, by class name | 0.565 |
     | the same prediction | through the stored category order | 32.8 |

   * **Consistency:** one definition in the collection touches category order at all
     (`allstate_claim_prediction_challenge_1m`), and none sorts a target's categories at build time, so there is no
     practice to follow either way; the mismatch exists wherever a multiclass target's categories are not sorted. Here
     it runs over 102 classes and 136M rows, where `cat.codes` is the cheap way to fit[^met2].

   * **Panel:** the critic recommends sorting at the next rebuild with a sentence until then; the advocate concedes
     the finding, would not hold the dataset for it, and asks that the free fix not wait on a contested rebuild. Both
     agree a note alone is enough protection today, that no rebuild should be triggered for this alone, and that the
     question also belongs to the collection.

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Name the order, sort nothing | one sentence in the curation notes, which the generated page carries | free, today; the contract already protects a participant who returns class names | the shipped frame's order still disagrees with the order the score reads |
     | B | Name it now and sort at the next rebuild | A, plus `service` reordered to sorted categories in `_clean`, with a note that the shipped container predates it | the mismatch disappears whenever the container is next built, at no cost of its own | until then the definition and the shipped frame differ, which the note must say |
     | C | Sort and rebuild now | `_clean` reordered and the container rebuilt | the mismatch is gone immediately | about 450 GB of memory for a category order |
     | D | Leave the order as it is and say nothing (implemented) | nothing changes | no work | an accurate model can be scored at 32.8 and read it as the task |

   * **Recommendation:** B. The sentence costs nothing and protects a participant today; the sort is tidiness that
     should ride on the next build rather than call one. **Decision:** A, B, C or D?

   **Notes for the AI:** on A, add to `curation_comments` after the target's description: "`service` ships as a
     category in the order the services first appear in the release, not in sorted order, while the score reads the
     sorted order of the classes (or a frame whose columns are the class names): a model fitted on the category codes
     must map its columns back by name." On B, the same sentence plus, at the end of `_clean`,
     `df["service"] = df["service"].cat.reorder_categories(sorted(df["service"].cat.categories))` with a comment, and
     a clause in the same sentence saying the shipped container was built before the sort. On C, B plus a rebuild and
     a dated entry in the working copy's `CHANGELOG.md`. On D, nothing.

   **Resolved (2026-12-15, Andrej):** retired, no decision needed. The scorer reads
   `sorted(target.cat.categories)` whatever the declared order, and a target whose declared order is not sorted
   already ships (`hepatitis_c_prediction`'s ordinal `Category`), so the frame breaks no contract and no option here
   touches the rows, the features, the folds or the metric. That a many-class target in an arbitrary order invites a
   `cat.codes` fit holds for every such target, so it goes to the collection rather than to this dataset.
   `dataset.py` unchanged; the record has the CC line.

12. **What the fit line says, now that it is 66 words of its 70**

   * **Problem:**
     - `task_summary.fit_reason` names the closed world's size (one QUIC flow in seven belongs to no listed service)
       but not where those flows land, which this round measured.
     - The field is 66 words against the check's cap of 70, so the shortest form of that fact puts it at 83 and the
       drafted form at 99: it can only go in by taking a clause out.
     - Two further gaps measured this round are unnamed there as well: a faked server name maps through the authors'
       list to the service it names, so such a flow carries that label here, and the QUIC version mix is caught
       mid-migration (draft 29 at 3.4%, Meta's mvfst codes at 6.6%), both of which the use case's own motivation
       raises.

   * **Background:** the fit is `approximate`, and an approximate fit names its gap[^use8]. All three facts are going
     into the curation notes in this round's changes (the closed world's direction as a measured paragraph); the
     question is only what the one-paragraph fit line a reader sees carries.

   * **Effect on the task:** none on the data, the split or the metric.

   * **Experiments:** measured by the domain practitioner over all 153,226,273 release flows, and the word counts of
     the field as it stands:

     | | measured |
     |---|---|
     | background flows whose address also serves a listed service | 63.7% (`default-background` 27.5%, `google-background` 96.0%, `facebook-background` 99.9%) |
     | byte report, inflation from unlisted traffic | `google-services` +150%, `google-play` +44%, all 102 +5.0%, the three largest services at most +1.8% |
     | `fit_reason` as it stands | 66 words (cap 70) |
     | the drafted clause / its shorter half / a rewrite that drops two clauses | 99 / 83 / 65 words |

   * **Consistency:** the four other closed-world datasets in the collection (`sarcoma_methylation_classification`,
     `tcga_pancancer_tumor_type`, `treehouse_pediatric_tumor_type`, `cns_tumor_methylation_classification`) each name
     their closed set in one clause of `fit_reason`; this is the only one that quantifies the excluded share, and
     none of the five names where the excluded cases land.

   * **Panel:** the domain practitioner ranks the mechanism second of its six text items and drafted the clause; the
     critic asks for it and the advocate concedes it. Neither checked the field's word budget, which is why the choice
     comes here rather than being applied.

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave the fit line as it is (implemented) | the line keeps its four gaps and the closed world's size; the direction, the missing reject stage, the faked name and the version mix live in the curation notes | inside the cap; every measured fact is written somewhere | the fit a reader skims gives the gap's size and not its direction |
     | B | Swap one clause | "labels and test flows have readable server names" is replaced by "most of them to addresses that also serve a listed one" | the direction is in the fit line, inside the cap | the premise of the Encrypted Client Hello clause that follows it goes |
     | C | Rewrite to 65 words | keeps the direction and the missing reject stage, drops "no unknown service is tested" and the readable-names clause | both new facts in the fit line | two clauses the curator approved on 2026-12-02 go, for two that the notes already carry |
     | D | Raise the cap for this field | a change to the shared check | nothing is lost | a shared check changed for one dataset; it belongs to the collection, not here |

   * **Recommendation:** A. The gap's size is the fit line's job and the mechanism is the notes' job; B and C both pay
     for a sentence with a sentence. **Decision:** A, B, C or D?

   **Notes for the AI:** on A, nothing (the notes change is already applied). On B, in `fit_reason` replace "labels
     and test flows have readable server names, while flows Encrypted Client Hello hides sit behind shared CDN
     addresses" by "most of them to addresses that also serve a listed one; flows Encrypted Client Hello hides sit
     behind shared CDN addresses", then re-run the definition check and confirm the field is at most 70 words (it
     lands at 68). On C, replace the whole field with this 65-word version and re-run the definition check: "The flow
     records, features and server-name labels are what such a monitor exports. Gaps: a closed world (one QUIC flow in
     seven belongs to no listed service, most of them to addresses that also serve one, and no row here sets a reject
     threshold); flows Encrypted Client Hello hides sit behind shared CDN addresses; the class mix is the release's
     sampling; one network, four weeks." On D, leave this dataset alone and raise it as a collection item.

   **Resolved (2026-12-15, Andrej):** retired, no decision needed. All three facts are in `curation_comments` with
   this round's changes, and the definition check's own hint puts the evidence there rather than in `fit_reason`.
   Which clause a 70-word field carries is an editing choice, and no option touches the data, the split or the
   metric. `dataset.py` unchanged; the record has the CC line.

13. **A `Selection Bias` marker, against the row added for the two malware datasets?**

   * **Problem:**
     - The monitor sees one QUIC flow in seven that belongs to no listed service and those flows are dropped, while
       the release also sampled the listed services at their own rates (the top 5% one in fifteen, the bottom 60% not
       at all).
     - Eleven days ago the same question on `ember2024_malware_detection` and `sorel_malicious_pe` produced a
       `Selection Bias` marker and a Cases row, on the ground that the excluded files have a true class and reach a
       deployed detector.
     - This record carries no marker and the question has never been put.

   * **Background:** the fact that sets this case apart is evident from the data but is written nowhere: the excluded
     flows have no class in the 102-class label space, where the excluded malware files are malicious or benign, both
     in the label space. That makes this a closed-world case, and the within-label-space part of the sampling is the
     no-marker clause of the selection guide (one class sampled differently from the same population, which changes
     only the class shares).

   * **Effect on the task:** none on the data. A marker is a label on the record that a later reader filters and
     compares by.

   * **Experiments:** no model; counts only.

     | | measured |
     |---|---|
     | QUIC flows the monitor received that belong to no listed service | 202,463,811 of 1,330,112,175 (15.22%) |
     | service flows per day before sampling | 84.2% to 85.1% |
     | listed services whose sampling ratio moves across days | 22 of 102 (ratios to one decimal) |

   * **Consistency:** none of the four other closed-world datasets carries the marker either, so adding it here would
     make five records answer one question two ways; the two malware datasets that carry it exclude cases that do have
     a class the model predicts.

   * **Panel:** the precedent checker raised it as one of its four departures, recommends against the marker, and
     notes that the distinguishing fact is recorded nowhere; neither seat disputes that reading.

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No marker, one sentence | the curation notes name the malware pair and the distinction (their excluded files have a class we predict; our excluded flows do not) | a later reader who finds the malware row sees why this case is not it | one more sentence |
     | B | Add the marker | `Selection Bias` on the record, and a Cases row | the same answer as the malware pair eleven days ago | the four closed-world siblings would then be inconsistent with this one |
     | C | No marker and nothing written (implemented) | nothing changes | no work | one question, two answers, eleven days apart, with no fact recorded between them |

   * **Recommendation:** A. **Decision:** A, B or C?

   **Notes for the AI:** on A, append to the `Rows:` bullet of `curation_comments`: "The flows left out have no
     class in the 102-service label space, which is why no `Selection Bias` marker is set here, unlike the two malware
     releases that drop files whose true class is one the model predicts; the per-service sampling of the listed
     services changes only the class shares." On B, add `Selection Bias` to the record's tags, write the same sentence
     with the opposite conclusion, and add a Cases row to the use-case guide. On C, nothing.

   **Andrej (2026-12-16, change):** Option A: No marker, one sentence.

   **Resolved (2026-12-16, Andrej):** change, A: no `Selection Bias` marker. The `Rows:` bullet of `curation_comments` now ends with the distinguishing fact: the flows left out have no class in the 102-service label space, unlike the two malware releases that drop files whose true class is one the model predicts, and the per-service sampling of the listed services changes only the class shares. Text only; no data, split or score change.

**Review panel:** ship after changes, text only (third-round mediator, 2026-12-15). Third round: no defect, no leak, and no row, feature, fold or metric changes. The round was convened on the task probe's `few_minority` flag; four panelists counted the shipped folds and all 102 services are in every 500,000-row window (rarest 9, 18 and 6), so the flag is the probe's own unstratified 200,000-row test-side cap. The two heavy bundle checks were run outside the bundle on all 18,350,075,070 cells and come back empty: no duplicate column, no duplicate row over the 135 columns or the 134 features, and at most 6 of a window's 500,000 test flows have a feature copy anywhere in its train side, none once the start time is counted. The address stays the strongest input by the curator's decision, and the page now makes the comparison the field rule asks for: the evaluation paper's own best model reaches 80.87% accuracy against 97.5% here, the difference being the four identity columns the paper leaves out and the one-day horizon against its three test weeks. Nineteen corrections needed no decision and are made, among them three counted statements the second round left wrong. Three questions go to the curator (issues 11 to 13). **Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: decisions 1, 2, 3, 5, 7 and H stand, 6 on another reason (one-day test windows from a 1-in-20 sample would hold 1 to 3 flows of the rarest service); decision 4 falls (issue 8, the stratify warning on the target); the `ppi_dir` exception was never signed off (issue 9); the whole-flow columns' potential-leak note quotes a size measured on the earlier frame (issue 10); text fixes that need no decision, still to be made in `dataset.py` (model figures re-measured on the shipped frame with the 1M draw, the LightGBM default collapse, the 15% of the network's QUIC flows outside the 102 services and the ECH caveat in the fit, the gap as a refit lag). Second-round task gamer (reported after the issues were written; nothing reopens): no exploit within the benchmark's protocol. Its gains (up to 0.029 log loss against the honest model) all train on labelled rows outside a split's training side (the test day's other flows, the gap day, the labels of neighbouring flows at the same `dst_ip`), which the protocol does not allow. Training on the most recent rows of the training side instead of a random draw scores 0.010-0.017 better, a participant's choice. ship after changes (mediator). Tier full: claim auditor, column auditor, split auditor, domain practitioner, blind reviewer, task gamer, precedent checker, advocate, critic, mediator; the rebuttal round was skipped, as the advocate's and the critic's briefs converged on ship after changes. The mediator ran no new experiment. Final leak-stability run: did not finish; its first lines match the builder's run (all features 0.984). Claim audit: no claim that bears on validity refuted; negative gaps, the QUIC version attribution and the feature count corrected. Blind review: would benchmark; main concern the server address. Task gamer: the whole-flow columns gain 0.034-0.045 log loss over a first-30-packets point (the use case reworded to exported records, the number in the notes). Debate: agreed on the split, the dropped server name and the export point; disputed: the address (issue 1), the closed world (issue 2), class weighting (issue 3).

<details><summary>Mediator: cesnet_quic22_service_classification</summary>

```text
MEDIATOR REPORT: cesnet_quic22_service_classification (folder cesnet_quic22_service_classification_1m), 2026-11-09
There was no rebuttal round. Both opening briefs reach the same position, "ship after changes", and neither asks for the dataset to be excluded. I ran no new experiment: the reports already agree on every fact that matters, so nothing needed settling by a test.

SUMMARY (15 lines)
1. Verdict: ship after changes. No unfixable Must failure was found; every agent ends at ship with changes or notes.
2. The gamer's only exploit is the 30 whole-flow columns, worth 0.034-0.045 log loss. It is a wording problem, not a leak (USE-3 / LEAK-1). Fix now: the use case becomes "labelling exported flow records" and the columns stay.
3. Changes that need no decision: record corrected (102 classes shipped, 140.47M service flows); closed world named in the fit note (USE-8); class mix from per-service sampling noted (MET-5/6); the sampled temporal frame recorded as a departure; split notes; CLEAN-11 repairs; ppi_dir as a named CLEAN-14 exception; feature count 132; quic_version 0xfaceb00x documented as Meta.
4. Curator issue 1 (USE-6, a Must; a weighing call against precedent): keep or drop dst_ip and dst_asn. Log loss is 0.19-0.20 with them and 0.51-0.54 without. Ranked first.
5. Curator issue 2 (USE-5/USE-8): the closed world of 102 classes, or an "other" class, or 105 classes.
6. Curator issue 3 (MET-5/6, a Should): plain or class-weighted log loss.
7. Across datasets: the 1-in-20 sample of a temporal frame is the 4th case in the batch, so an amendment of definitions.md is due.

JUDGMENT RECORD
Verdict: ship after changes.
Validity: USE-3 / LEAK-1 triggered and fixed by rewording (the prediction point is the exported flow record, so the whole-flow columns are legitimate). LEAK-10 holds (SNI dropped: the label is mapped from it). USE-6 holds for the address; whether to keep it is issue 1. USE-5 / USE-8: the closed world is stated in the fit note; the choice of class set is issue 2. SPLIT-14 holds (4-day windows, 59.7/69.4/87.8% train). SPLIT-10 holds with no gap needed (at most 0.0006% of flows straddle a boundary). SPLIT-20 needs notes added.
Value: real backbone traffic with signal and headroom (LightGBM 0.20 log loss; dummy 3.54; address lookup 0.84-0.88).
Quality: CLEAN-11 repairs (61 negative inter-packet gaps -> missing; dst_asn 65535 -> missing). CLEAN-14 departure kept as a named exception (ppi_dir +1/-1 numeric). The pre-split sample of a temporal frame is recorded as a departure from a Should.
Weighed: source +, size +, headroom +, 2022 pre-ECH view of server addresses -.
For the curator: issue 1 (address as input), issue 2 (closed world), issue 3 (class-weighted log loss).

CHANGES TO MAKE NOW (no decision needed)
1. USE-3 / USE-8 (Must): reword task_summary and use_case to "label exported flow records": reporting, accounting, SNI-less audit. Remove "QoS priorities" and inline enforcement. State in the notes that at the first-30-packets point the score is 0.260 log loss against 0.220 shipped (task gamer).
2. USE-8 (Must): the fit note names the closed world. Background flows (about 16% in the source, 8.3% by another count) are dropped and the test never asks the model to reject an unknown service.
3. Record fields: 105 classes / 153M rows -> 102 classes shipped / 140.47M service flows, keeping the source totals as the source's figures.
4. MET-5 / MET-6 note: the class mix comes from the source's per-service sampling (TMA footnote 2: the mix does not carry over to a network). Put this in the metric comment.
5. definitions.md "Temporal data: the frame is not sampled" (Should): record the fixed 1-in-20 hash sample as a departure. Class shares hold (chi-square p 0.35-0.99).
6. SPLIT-20 notes:
   - 31 Oct-1 Nov is a capture break with a different class mix (instagram 10% against about 4.5%).
   - 17 Nov holiday and a bridge day fall in the oldest test window.
   - Shifts in the sampling rate show as drift.
   - Dropping 31 Oct-1 Nov is optional; the measured gain is 0.007-0.012, near noise, so I do not recommend it.
7. CLEAN-11: negative inter-packet gaps (61 cells) -> missing; dst_asn 65535 -> missing.
8. CLEAN-14: ppi_dir_02 to _30 stay numeric as a named exception (the sign multiplies the packet sizes in the field's sequence models; lossless). Replace "CLEAN-26 by analogy" with that fact. Revisit when the PacketSequence kind lands (precedent checker option c).
9. Feature count: 133 -> 132 in the builder text. Document quic_version 0xfaceb00x as Meta's QUIC stacks.

ISSUES FOR THE CURATOR (ranked: validity first, Must first)

Issue 1. Server address and network (dst_ip, dst_asn) as inputs. Rules: USE-6 (Must) against USE-10 / SPLIT-13 and the precedents.
- This is not a conflict that rank settles. USE-6 allows the columns, because the monitor sees them at the prediction point. No higher Must forbids them. Whether to follow the source's ML task is a weighing against precedent, so it is the curator's call.
- Problem: with the address, much of the score is a server lookup.
- Effect: log loss 0.19-0.20 with both columns, 0.51-0.54 without. Blind reviewer: accuracy / macro-F1 0.948 / 0.868 with, 0.869 / 0.654 without.
- Advocate (keep):
  - The operator holds and uses IP lists (domain practitioner).
  - The address alone as a lookup is far from the model: 0.681 accuracy, 0.84-0.88 log loss.
  - 99.9% of test flows go to a known server, so a recurring server is part of the task.
  - The paper proposes an ensemble with the address as future work.
- Critic (concern, but does not ask to drop):
  - The source's ML models leave the address out and report an "IP baseline" (68.68%) beside them.
  - DataZoo lists DST_IP, DST_ASN and SRC_PORT as "other fields", not model inputs.
  - The address is worth less under ECH and shared CDN fronts.
- Precedents:
  - ugr16 drops its addresses. That label was assigned on the addresses; here it comes from the SNI, so the case is set apart.
  - 2_month_survival_rate_prediction (curator, 2026-10-26) kept the source's comparator out.
  - breast_cancer_prediction (curator, 2026-10-15) kept the actor's own input (BI-RADS).
- What would settle it: the curator's reading of whether the address is the actor's own field (like BI-RADS) or the source's separate comparator (like prg2m).
- Options: (a) keep, and write the fact that sets the case apart into the use_case.md Cases table; (b) drop both, following the source's ML task.
- Lean: (a). The address is a raw field of the flow record, not another predictor's output for the target.

Issue 2. Closed world (USE-5 / USE-8, Must). The fit statement is fixed now; choosing the class set is the curator's call.
- Domain practitioner: an operator always meets unknown services, so prefers 105 classes or an "other" class.
- Advocate: the source's benchmark task is 102 classes, and the background classes are mixed "other X" buckets, not services.
- What would settle it: whether the use case needs open-set rejection. If yes, add an "other" class built from the dropped background flows.

Issue 3. Class-weighted log loss (MET-5 / MET-6, Should; MET-16 is the default).
- Domain practitioner: would select models by macro recall or class-balanced log loss, because the class mix is an artefact of sampling.
- Advocate: plain log loss scores the probabilities the operator thresholds and aggregates.
- Effect: not measured.
- What would settle it: whether the mix of the release should count as the population's mix.

AGREED FACTS
- Release: 1-in-20 hash sample of 140.47M service flows, 102 classes. 3 temporal 4-day windows; each split's training rows end before its test window.
- Leaks: none among the 132 features at the export point. The 30 whole-flow columns exist only at flow end.
- Gamer, on mean log loss across splits (differences under about 0.01 are noise):
  - shipped features: 0.2195
  - first-30-packets point (whole-flow columns and time_first dropped): 0.2599
  - first-30-packets point, trained on the last 8 days: 0.2404
  - Other tested attacks gave no gain beyond noise: row order, copies, test-window context, EM priors, formats, identifiers.
- Address: lookup alone gives 0.84-0.88 log loss and 68-70% accuracy. 0.2-0.74% of test addresses are unseen. dst_ip has 5,702 levels and is typed categorical, consistent with the census_tract precedent.
- SNI dropped under LEAK-10: the label is mapped from the SNI.

TASK GAMER EXPLOITS, MAPPED
1. Whole-flow columns (gain 0.034-0.057). Rules: LEAK-1 / USE-3.
   - Known: the definition's prediction point is the export, and the paper's inputs include these columns.
   - Not covered by a "Potential leak, kept on purpose" note. The gamer measured against a first-30-packets point that only the use_case wording implies.
   - Resolved by change 1 (rewording), with the measured gain written into the notes.
2. H1, old training rows (honest gain 0.028-0.030). Rule: SPLIT-20 notes. The training window is the participant's choice; not an issue.
3. H2, time_first as a feature (gain 0.004-0.013, near noise). Participant's choice; no change.

CONSISTENCY WITH PRECEDENT
- 7 of 10 calls follow precedent.
- The address kept departs from the batch's ugr16 call and from the curator's 2_month call. Facts that may set it apart: the label comes from the SNI, not the address; the address is the operator's own raw field. It goes to the curator as issue 1.
- The pre-split sample of a temporal frame is the 4th case in the batch: an amendment item for the across-datasets list.
- ppi_dir against the fingerprint-bits rows of CLEAN-14 (2026-10-21): departure with a reason that holds, recorded as an exception.
- The QUIC_SNI drop matches tls_os's drop of the HTTP User-Agent OS fields: consistent.
- No drift found.
```

</details>

<details><summary>Claim audit: cesnet_quic22_service_classification</summary>

```text
CLAIM AUDITOR - cesnet_quic22_service_classification_1m (record cesnet_quic22_service_classification), 2026-11-09

Verdict: ship after note changes. No claim that bears on validity is refuted: the prediction point holds (no kept
column comes from the SNI, the user agent or the category), so do the 1-in-20 sample, the UTC-to-Prague shift, the
TIME_LAST drop, the background share, the address numbers (re-tested on the shipped splits with my own code), the
4-day windows against the paper's weeks, the probe re-run, the rare classes and the metric. Refuted or incomplete,
in rank order: (1) P3, the use case names decisions taken during the connection (QoS priorities, enforcing policies),
but the prediction point is the record's export and the features are whole-flow counters; (2) P4 SPLIT-20, the
"first two days" anomaly is a break in what was captured (another class mix), not only a volume dip; (3) P4
SPLIT-20, the oldest test window holds the 17 November national holiday and a bridge day, unmentioned, and they break
claim 38's working-day band; (4) five small number or attribution slips. None moves a score by more than 0.0015 nats.

Sources read: dataset.py and README.md (df-large), the record, claims.md, builder_report.md, the probe outputs; the TMA
2023 paper in full (text extracted to the agent's work foldertma.txt), the Data in Brief article in full
(paper/dib.txt), the zip's stats-dataset.json and the 28 daily stats-*.json; the Zenodo API for 10728760 and 7409924;
the IANA QUIC registry and the quicwg "QUIC Versions" wiki. Rules: principles.md, evidence.md, metrics.md, splits.md,
use_case.md, leak_checks.md, task_probes.md.

Tests run (scripts and outputs in the agent's work folder):
  a1_sample_checks.py -> a1_sample_checks.json: the 1-in-20 sample and the all-flow counts (shares, time zone,
     constants, histograms, addresses, windows, daily counts, window lengths).
  a2_container.py -> a2_container.json: the container through the definition (2,500,000 x 133, peak 15 GB); the
     scorer on a dummy per fold; classes per fold; addresses seen in the shipped train sides.
  a3_address.py -> a3_address_rep0.json, a3_address_rep2.json: LightGBM (the builder's settings, 250 trees,
     min_child_weight 1, 4 threads) on 100k shipped train rows and 100k shipped test rows, with and without
     dst_ip + dst_asn; the paper's IP baseline (majority service per address) on the full shipped sides.
  a4_first_days.py -> a4_first_days.json: the class prior and an address lookup trained with and without
     31 Oct - 1 Nov.
  Inline: the release's per-service sampling ratios (stats-dataset.json) and the daily received/seen/saved counts.

CLAIM TABLE
(claim | where | test | result | evidence | rule)

1 | Zenodo concept 7409923; 7409924 of 2022-12-07, 10728760 of 2024-02-29; same zip; md5 2d52...; CC BY 4.0 | claims 1, download_description | Zenodo API for both records | holds | 10728760: 2024-02-29, cc-by-4.0, conceptrecid 7409923, zip 20,952,008,298 B md5 2d52ad44...; 7409924: 2022-12-07, same size and md5; logs/md5.txt matches | PROV-1, EV-4
2 | servicemap.csv md5 89b5... | claims 2 | Zenodo API | holds | 9,519 B, md5 89b5080480db4be0c31bbbbdedd62451 | PROV-1
3 | 28 daily CSVs, one 30-column header | claims 3, _prepare_raw_files | zip listing; the header check in code | holds | 28 flows-2022*.csv.gz from 20221031 to 20221127; the code raises on any other header | PROV-13
4 | 153,226,273 flows | claims 4, notes | sum of flow_counts; stats-dataset.json | holds | 153,226,273 both | PROV-3
5 | CESNET2, about half a million users, 31 Oct - 27 Nov 2022 | claims 5, row | DiB Specifications and Sect. 3 | holds | "around half a million users"; Table 2 "31.10.2022-27.11.2022" | PROV-16
6 | client addresses Crypto-PAn, server addresses intact | claims 6 | DiB Specifications, 3.5 | holds | "Client IP addresses were anonymized; server IP addresses were left intact" | SEL-1
7 | bibtex DiB 46, 108888 | claims 7 | DiB header | holds | "Data Brief. 2023 Jan 9;46:108888. doi: 10.1016/j.dib.2023.108888" | PROV-10
8 | use case (ISP monitor, QoS, policies, SNI faking, ECH, without handshake decryption) | task_summary.use_case | TMA Sect. I | holds as a quote; PARTLY REFUTED against the prediction point, see R1 | "SNI faking [7], Encrypted Client Hello [8], QoS prioritization, or the enforcement of network-usage policies"; the features are whole-flow counters known only at the export | USE-1, USE-3
9 | fit approximate, gaps named (per-service sampling, background out, one network) | fit_reason | DiB 3.4; stats-dataset.json | holds | "top 5% ... 1:15; the bottom 60% ... not sampled"; measured 42 of 102 services saved at <= 1:1.67, 60 unsampled; release-mix entropy 3.55 nats against 2.95 for the network's (seen) mix | USE-8
10 | prediction point = the record's export, idle 65 s, active 5 min | notes bullet 1 | DiB 3.2; the first packet of every task flow | holds | DiB "active timeout of 5 min and an inactive (idle) timeout of 65 s"; ppi_size_01 >= 1200 B (min 1200, median 1250) and direction +1 on 100% of 7,026,437 task flows: every record starts with the client Initial, so no continuation record of a split connection is in the data | USE-3, LEAK-10
11 | fixed 1-in-20 SplitMix64 sample by ID, 7,663,274 flows, no ID repeats; keeps the shares | version_comment, notes | chi-square of sampled against all-flow counts / 20 | holds | 7,663,274 = 5.0013%; 7,663,274 unique IDs; per class chi2 102.2 on 105 classes (p 0.56, max |z| 3.0, jsdelivr); per hour 666.8 on 673 hours (p 0.56); per hour x class 30,763 on 30,734 cells (p 0.45) | PROV-3, EV-1
12 | three background classes, 12,752,625 flows = 8.3%, leave; the paper's task is 102 services | notes, Decision 2 | counts; TMA appendix and Sect. VI; TMA IV-A4 | holds | 12,752,625 / 153,226,273 = 8.32%, sampled 1:15 (0.0667, stats-dataset.json "backgrounds"); TMA "out_features=102", "standard closed-world classification"; the paper's "first week ... 30 million flows" matches the 30.03M SERVICE flows of week 44 (32.6M with background): the paper dropped the background too | USE-5, MET-2
13 | 7,026,437 task rows in the sample; 2,500,000 shipped | version_comment | a1, a2 | holds | 7,026,437; container 2,500,000 x 133 (132 features) | -
14 | background 1:15; 46 of 102 services have saved < seen, lowest 1/15 | claims 14 | stats-dataset.json | holds in substance, count slip | 46 only at a 0.1% tolerance; strictly 77 have saved < seen (31 lose a handful of flows); 42 are sampled at <= 1:1.67; lowest ratio 1/15.000 | EV-7 (nit)
15 | uber 6,239 in the release; 15-24 of the rarest per shipped test window; the ten rarest 0.08% of rows, 1.5% of the loss | notes, claims 15 | counts; a2 per-fold counts; probes/rare_class_loss_w2.json | holds | uber 6,239; shipped test minima 24 (uber), 23 (uber), 15 (livescore); all 102 classes in every test fold, one class below 20 (oldest); rarest-10 loss share 0.0151 on 0.0008 of the rows (one fit, with the address) | TP-8
16 | each of 36,948 server names maps to one class | notes | group by QUIC_SNI | holds | 36,948 names, 0 with two classes; CATEGORY is a function of APP (1 value per class) | LEAK-10
17 | QUIC_SNI, QUIC_USERAGENT (0.22%), CATEGORY dropped | notes, _clean | the dropped list; feature_columns | holds | none of the three among the 132 features; UA on 0.225% of task flows | LEAK-10
18 | ID, SRC_IP dropped; TIME_LAST = TIME_FIRST + DURATION within 30 us | notes | |TIME_LAST - TIME_FIRST - DURATION| over 7.66M flows | holds | max 30 us, 99.9th percentile 13 us | CLEAN-3, CLEAN-5
19 | constants: PROTOCOL 17, DST_PORT 443, ppi_dir_01 +1, ppi_ipt_01 0, psize_bin1 0; psize_bin1_rev non-zero on 6 | notes | n_unique on task rows | holds | 1 value each; psize_bin1_rev non-zero on 6 of 7,026,437 | CLEAN-5
20 | 88 packet columns; positions past ppi_len missing; 59.2% < 30 packets; sizes 12-1,472; gaps up to 64,999 ms | notes, claims 20 | a1 | holds with an omission | sizes 12-1,472; gaps max 64,999 ms but MIN -4 ms: 57 task flows hold negative gaps (unmentioned); 59.4% of the task flows have < 30 packets (59.5% in the shipped frame), not 59.2% | CLEAN-11 (nit)
21 | 30 histogram columns; size bins sum to the packet count (100%), gap bins to packets - 1 (100% / 99.97%) | notes | sums | holds | 100.000% / 100.000% / 99.99999% / 99.975% | -
22 | end-reason flags exclusive; idle 99.50%, active 0.45%, other 0.04% | notes, _clean | sums | holds | exclusive on 100%; 99.502 / 0.454 / 0.044% | CLEAN-12
23 | QUIC versions 0x1 90.0%, 0xfaceb002 6.6%, 0xff00001d 3.4%, 0xfaceb001 1,289, 0xfaceb00e 3; names "from the IANA registry" | notes, code comment, claims 23 | counts; IANA registry; quicwg wiki | holds, attribution wrong | counts exact; IANA's QUIC Versions registry lists none of 0xfaceb00x or 0xff00001d; the quicwg "QUIC Versions" wiki lists 0xfaceb00[0-f] Facebook mvfst and 0xff000000+ IETF drafts (0x1d = 29), so the code comment's names are right | EV-2 (nit)
24 | dst_ip 8,255 (3.4% IPv6), dst_asn 487; 5,702 / 336 shipped; 16.7% of addresses serve several services, 62.9% of flows; 99.9% seen before | notes | a1, a2 | holds | 8,255; IPv6 is 3.44% of the flows (10.2% of the addresses); 487; multi-service 16.7% / 62.9%; seen in all earlier sampled flows 99.94 / 99.89 / 99.86%, in the shipped 1M train side 99.81 / 99.64 / 99.75% | USE-6
25 | address as a lookup: log loss 0.83-0.86, 68.5-70.3%; paper's IP baseline 68.68% | notes | lookup on the SHIPPED train sides (a4); majority per address (a3); TMA Table I | holds | shipped train sides: log loss 0.855 / 0.874 / 0.836, accuracy 69.3 / 68.3 / 70.3%; majority-per-address 69.3% (newest), 70.2% (oldest); TMA Table I "IP baseline 68.68%" | TP-4
26 | LightGBM log loss 0.507 / 0.544 without address and network, 0.195 / 0.192 with; accuracy 86.1 -> 94.4%, macro recall 60.0 -> 81.5% | notes | own re-fit on the shipped splits (a3), same settings, other rows | holds | newest: 0.507 without, 0.190 with (accuracy 85.95 -> 94.48%, macro recall 59.8 -> 85.0%); oldest: 0.545 without, 0.190 with (85.07 -> 94.63%, 60.8 -> 84.6%) | USE-6, EV-6
27 | release times are UTC: daily files from about 22:55 UTC of the day before; peak 9-12 UTC; DST ended before the first flow; shipped as Prague time | notes, _clean | per-file min, 0.1% quantile, max; date match | holds | every file's min 22:54-22:58 UTC, 0.1% quantile 22:59:56-23:01:43 UTC, max 22:58:43-22:58:54 UTC; the Prague date equals the file's date for 99.89-99.96% of a file's flows, the UTC date for 95.8-98.4%; trough 3 UTC, peak 9-10 UTC; DST ended 30 Oct 01:00 UTC, first flow 30 Oct 22:55 UTC. DiB gives no time zone, so this rests on the measurement | EV-2
28 | the first two days hold about half the flows at every hour, "which the source does not explain" | notes (Anomaly) | daily stats-*.json (received/seen/saved), class mix per day | numbers hold; the reading is INCOMPLETE, see R2 | the source's own counts: total-received 27.9M and 28.2M against 70.2-75.8M on every later Monday and Tuesday; the class mix moves too: Google services 42.7 / 38.8% of seen service flows against 57.5-64.0% on every other day, Meta 35.5 / 36.4% against 13.8-17.1%; the day's mix (release counts) against the 2-27 Nov pool, total variation 0.30 / 0.29 against 0.018-0.113 on every other day; Google's sampling ratio unchanged (seen/saved 9.7 / 9.5 against 9.4-9.6) | SPLIT-20, PROV-3
29 | 29,987 flows over 300 s (max 360.17 s); 8 with PPI_DURATION > DURATION + 1 ms | notes | a1 | holds | 29,987; 360.1656 s; 8 | -
30 | 4-day windows train on 59.7 / 69.4 / 87.8%; weekly 71.2 / 49.2 / 21.4%; 5 days leave the oldest at 47.3% | splits_comment, Decision 1 | train shares from the all-flow counts by Prague day, window lengths 3-7 days | holds | 4 d: 87.77 / 69.43 / 59.68%; 5 d oldest 47.26%; 7 d 71.19 / 49.18 / 21.38%; 3 d 92.8 / 76.6 / 68.1% | SPLIT-14
31 | the paper trains on week 1 (30M) and tests on a 20M subset of weeks 2-4 and per week | splits_comment | TMA IV-A4, V | holds | "trained on the first week ... which consists of 30 million flows"; "tested using a 20 million subset from the remaining three weeks"; Table II per week | SPLIT-19
32 | Google's certificate change drove a drop within the second week | splits_comment | TMA V-A, Fig. 5, Sect. VI | holds (the paper's supported hypothesis) | Fig. 5 "in the second week (7th-13th Nov. 2022). The average recall of Google services dropped from ~92% to ~67%"; Sect. VI "substantial data drift can develop within a single week" | SPLIT-12
33 | no gap: the label is the connection's own server name | splits_comment | DiB 3.2-3.3; the first-packet test of row 10 | holds | the SNI comes from the record's own Initial packet, present in every record | SPLIT-9, SPLIT-10
34 | test pools 684k-1.29M keep 500k; train pools 4.19-6.17M keep 1M; stratified | version_comment | a1, a2 | holds | pools 684,195 / 1,288,936 / 860,292; train pools 4,193,014 / 4,877,209 / 6,166,145; shipped 1,000,000 / 500,000 per split, train ends before test starts, no overlap | SPLIT-14
35 | metric: fallback log loss; the paper reports four metrics side by side; footnote 2; nothing on Zenodo or in DiB; unweighted (MET-16) | metric reason, README Metric | read TMA IV (preamble), IV-A3, IV-B1, V-A, VI and DiB once more; scorer on a dummy per fold | holds (a wording note, see N1) | TMA: "we measure accuracy, macro averaged F1-score, and macro averaged recall" plus provider-level accuracy; "an apparent trade-off when choosing the classifier depending on the preferred metric"; model selection "based on the classification performance on the validation set" (metric not named); abstract "up to 88% accuracy" is a headline (MET-5); DiB defines none. Computable: spec log_loss, origin fallback, no inputs, no scoring columns, no weights; dummy prior 3.539 / 3.522 / 3.567, uniform 4.625 per fold; every fold holds all 102 classes. Same target, same 102 classes, same (release) class mix as the paper's evaluation | MET-1, MET-2, MET-5, MET-6, MET-11, MET-16
36 | task probes (stable LightGBM): dummy 3.542, drift 3.552, linear 0.772, RF 0.677, LightGBM 0.202, best single dst_ip 1.041; stock LightGBM diverged (24.7) | notes | probes/task/*.json, probes/task_default_lgbm/*.json; scratch/leak_probes_stable.py | holds | numbers match to 3 decimals; stock LightGBM 24.742 (macro AUC 0.517), its single-feature fit 21.8; the wrapper only sets min_child_weight 1.0 and learning rate 0.05 by setdefault; evidence.md lists "ran a model that diverged" (force_2020) as a probe-made flag; my own LightGBM (a3) lands at 0.190 on the shipped splits, the same range | EV-3, TP-1
37 | leak probes: 0.984 all, 0.966 without dst_ip, packet sizes alone 0.82-0.86, missing 0.582, format 0.649, no exact copies, 1-NN 0.546 / 0.749 / 0.040 | notes | probes/leak/*.json | holds, one nit | numbers match; over the probed features 1 of 1,500,000 test rows has an exact copy in its train side (same label); over all columns 0; the forced heavy check finds 0 duplicate rows in the frame | LEAK-16 to LEAK-21
38 | YouTube 6.5-7.0% on weekend days, 4.5-5.1% on working days from 2 November | notes (probe 13) | YouTube share per Prague day (all-flow counts) | PARTLY REFUTED, see R3 | weekend days 6.48-6.96%; working days 4.52-5.07% except Thursday 17 November: 6.35%, a weekend-like day (the Czech national holiday) | EV-7

The declared metric (MET-1 to MET-3), tested separately: see row 35. I looked once more for a primary metric: TMA
reports four metrics and names the trade-off; footnote 2 argues only that recall survives the sampling, not that it is
the criterion; DiB and the Zenodo page define none. MET-5 fallback holds; MET-11 (log loss over a macro AUC for a
multiclass task) holds; MET-3 not applicable (classes). Computable on every fold (MET-2).

IMPLIED CLAIMS
I1 | every kept feature exists at the prediction point and none derives from the SNI, UA or category (LEAK-10) | DiB Table 1 and 3.2 field by field; the first-packet test (row 10); SNI->class 1:1 (row 16) | holds | packet sizes/directions/gaps (PSTATS), whole-flow counters and histograms (PHISTS), end reason, version from the clear long header, ports, server address and its ASN (a lookup on the address): none is read from the decrypted ClientHello; dst_asn 36183 -> apple-privaterelay is an address property, not a label copy | LEAK-10, USE-6
I2 | the prediction point fits the use case | task_summary.use_case vs known | PARTLY REFUTED (R1) | bytes, packets, duration, the four whole-flow histograms and the end reason exist only at the export (after 65 s idle or the 5 min timeout); QoS priority and policy enforcement on that connection act before it | USE-1, USE-3
I3 | the split is the one the use case needs | splits_comment | holds, with two unchecked breaks (R2, R3) | temporal, each window trains on all earlier flows, no gap needed (row 33); SPLIT-14 Must over SPLIT-19 Should: weekly windows leave two windows below 50% (row 30) and the paper's design shares one train side (one evaluation) | SPLIT-14, SPLIT-19, SPLIT-20
I4 | the target is the real-world target | predicted | holds | the service from the record's own SNI by the authors' list, 1:1 per name; closed world (issue 2 already drafted) | USE-5
I5 | no row is a copy across the split | notes | holds | 0 over all columns (leak probe, heavy check); 1 of 1.5M over the probed features | LEAK-16
I6 | the record's "105 classes", "153M rows", "fit direct", "train on one week" | record Comments (AI screening) | superseded, not refuted | the definition measured and argued each departure: 102 (background, issue 2), 7.03M sampled task flows -> 2.5M shipped (version_comment), approximate with named gaps, 4-day windows (SPLIT-14); by EV-2 the later measured stage wins; the record has no assessment line saying so yet | EV-2, process

REFUTED OR INCOMPLETE, RANKED (validity first, Must first)

R1 (P3; USE-1 and USE-3, Must; wording) The use case names in-flow decisions at an after-the-flow prediction point.
   Claim: "labels each QUIC connection ... for quality-of-service priorities, usage policies and catching faked
   server names" (task_summary.use_case; TMA Sect. I) with "known: ... the bytes and packets each way, the duration
   and why the record ended; histograms of all packet sizes and gaps" (task_summary.known).
   Test: when do those inputs exist? DiB 3.2: the record is exported after 65 s idle or the 5 min active timeout, and
   "histograms are not limited to the first 30 packets". A QoS priority or a block on that connection is taken while
   it runs, before any of those exist. Catching a faked server name, per-service accounting and auditing usage
   policies can wait for the export. The task is the paper's (TMA IV-A1b uses all FLOWSTATS, the end reason
   included), so the data are right and only the decision named is off.
   Changes: nothing in the data; the use case and fit_reason. Mildest remedy: name the decisions taken at the export
   (per-service traffic reporting and policy auditing, catching faked server names, labelling for later flows of the
   same service), or say that QoS acts on the service's later flows. Not a leak: the column auditor reached the same
   point independently.

R2 (P4; SPLIT-20, Should) The first two days are a break in the collection, not only a volume dip.
   Claim: "the first two days ... hold about half the flows ... at every hour of the day ..., which the source does not
   explain; they are training history only" (notes, Anomaly; claims 28).
   Test: the release's own daily statistics (received, seen and saved per service) and the class mix per day.
   Result: the volume numbers hold, but the source's network-wide count halves too (total-received 27.9M and 28.2M
   against 70.2-75.8M on every later Monday and Tuesday), and the mix of services changes: Google 42.7 / 38.8% of the
   seen service flows against 57.5-64.0% on every other day, Meta 35.5 / 36.4% against 13.8-17.1%; total variation
   against the 2-27 Nov mix 0.30 / 0.29, against at most 0.113 on any other day (weekends 0.09-0.11). The sampling
   ratio of Google's services is unchanged (9.7 / 9.5 against 9.4-9.6), so this is not the sampling: some part of the
   network (a monitoring point or line, by inference) was not captured on 31 October and 1 November.
   Effect: those days are 5.3 / 6.7 / 7.8% of the shipped train sides (newest to oldest); dropping them moves the
   class prior's log loss by at most 0.0015 nats and the address lookup's by at most 0.001 (a4). The paper's week-1
   training included them.
   Changes: the note and the record, not the score. Mildest remedy: rewrite the Anomaly bullet with the source's own
   counts and the mix shift (keep, with the paper's precedent and the measured effect); the alternative, starting the
   history on 2 November, keeps the oldest window at about 57.7% of the service flows (above SPLIT-14's floor).

R3 (P4; SPLIT-20, Should) The oldest test window holds a national holiday and a bridge day.
   Claim: probe 13's "4.5-5.1% on working days from 2 November" (notes; claims 38), and the splits comment's silence
   on atypical days.
   Test: daily received counts and class mix from the release's statistics.
   Result: Thursday 17 November 2022 (Struggle for Freedom and Democracy Day, a Czech public holiday; calendar fact)
   had 23.4M received flows against 62.3-67.2M on the other Thursdays, YouTube 6.35% of service flows, and a
   weekend-like mix (total variation 0.111); Friday 18 November had 31.7M against 47.7-49.2M on the other Fridays.
   These two days are 42.1% of the oldest test window's rows (a3), and the window also holds a Saturday.
   Changes: nothing in the data (holidays recur and the operator meets them; the model trains on four weeks with
   weekends); the notes. Mildest remedy: one sentence in the splits comment and probe 13's bullet ("17 November,
   a public holiday, and 18 November look like weekend days"); the band in claim 38 then holds.

R4 (process and nits; no rule above P7 moved)
   - claims 14: "46 of the 102 services have saved < seen": strictly 77; 46 only at a 0.1% tolerance; 42 are
     sampled at 1:1.67 or more.
   - claims 23: the QUIC version names are not in the IANA registry; the quicwg "QUIC Versions" wiki confirms them.
   - claims 20 / notes: 57 task flows hold negative inter-packet gaps (to -4 ms), unmentioned (CLEAN-11; the column
     auditor proposes the fix); "59.2% under 30 packets" is 59.4% of the task flows.
   - claims 37 / notes "No test flow has an exact copy in its train side": 1 of 1.5M over the probed features
     (same label); 0 over all columns. Write "no copy over all columns".
   - builder report: "133 features" / "133 numeric inputs": 132 features, of which 4 categorical and 1 datetime.
   - record: the AI screening's 105 classes, 153M rows, fit direct and weekly split stand without an assessment
     line pointing at the definition's measured departures (EV-2: the later stage wins; issue 2 covers the classes).

N1 (P6; MET-2, MET-16, weigh; not refuted) The metric reason uses TMA footnote 2 as an argument about accuracy and
   F1, but log loss depends on the class mix just as much: the release's mix (entropy 3.55 nats; google-ads 7.1%)
   differs from the network's seen mix (2.95 nats; google-ads 13.3%). Scoring the release's mix is what the paper
   did (MET-2 holds) and DiB leaves the choice to the user ("whether to use the dataset's service distribution with
   softened imbalances or resample it back"); the fit_reason already names the gap. Mildest remedy: one clause in the
   reason ("log loss, like accuracy, depends on the mix; we score the release's mix as the paper did").

UNTESTED (and why)
   - Why 31 October and 1 November were captured partly: the source is silent; "a monitoring point or line missing"
     is inference (EV-2 rank 5) from the received counts and the mix.
   - That 17 November is a public holiday: a calendar fact, not from the source; the data agree (weekend-like counts
     and mix).
   - The hidden-group probe (the builder stopped it): not re-run; the address recurrence it targets was measured
     directly (row 24).
   - The exact Optuna/early-stopping criteria of the paper (validation "classification performance", metric not
     named): not knowable from the text; it does not change MET-5.
   - Each LightGBM comparison in rows 26 and 36 is one fit per window on 100k rows (mine and the builder's), not the
     tuned benchmark methods (EV-8).

work folder the agent's work folder (a1-a4 scripts and JSON, frame.parquet
and splits.npz: the shipped frame and splits, 0.3 GB, reusable by other panel agents).
```

</details>

<details><summary>Column audit: cesnet_quic22_service_classification</summary>

```text
COLUMN AUDITOR - cesnet_quic22_service_classification_1m (record cesnet_quic22_service_classification), 2026-11-09

Verdict: ship after small changes. No leak among the 132 features at the definition's prediction point (the flow
record's export); one P3 question on the use-case wording against that point; three small P7 cleaning items.

Sources read: dataset.py and README.md (df-large), the record, builder_report.md, the Data in Brief article
(paper/dib.txt, Table 1 and Sect. 2-3), the TMA 2023 paper (the agent's work foldertma.txt, Sect. IV-A1),
principles.md, use_case.md, leak_checks.md, cleaning_features.md. Measurements on the prepared 1-in-20 sample
(flows_sample.parquet, 7,026,437 flows of the 102 services) and the dtype probe (rerun: the agent's work folder: ,
1 of 131 flagged, dst_asn, the same as the builder's). Scripts in the agent's work folder; outputs in
the agent's work folder.

Count: the frame has 133 columns = 132 features + the target (README n_features 132). The builder report's "133
features" and "133 numeric inputs" are off by one and not all numeric (4 categorical, 1 datetime); the prompt
repeated the 133. 132 = 88 packet-sequence + 30 histogram + 8 counters + flow_end_reason + quic_version + src_port +
dst_ip + dst_asn + time_first.

PREDICTION POINT. curation_comments bullet 1: "the flow record is exported (idle 65 s, or 5 minutes of activity)".
At that point every kept column exists. The TMA paper's own inputs are the same (Sect. IV-A1b: "We use all FLOWSTATS
fields ...: bytes and packets in both directions, the duration of flow, and the flow export reason", plus "packet
histograms ... for each direction across the entire flow"), and tls_os_fingerprinting_masaryk_1m uses the same
export point with whole-flow durations (precedent). Against the prompt's "first 30 packets" point, the whole-flow
columns are NOT known: see finding 1.

COLUMN TABLE
(known at export = the definition's prediction point; "first 30" = known once the flow's first 30 packets are seen)

column | meaning (DiB Table 1 / Sect. 2; TMA IV-A1) | known at prediction? | dtype and cleaning | verdict | rule
service (target) | web service from the SNI via servicemap.csv, 102 classes | label, set at connection start | category, source's names | fine | CLEAN-25, USE-5
ppi_size_01 | UDP payload size of packet 1, the client Initial | export yes; first 30 yes | float32 bytes; 11 values in 7.0M flows (1250 87%... 1200, 1357, 1232, 1350, 1252, 1230, 1337, 1330): the client stack's padding target, not the SNI length (see finding 4) | fine | LEAK-10 (checked), USE-6
ppi_size_02..30 (29) | payload sizes of packets 2-30, missing past ppi_len | yes / yes | float32 bytes, 12-1472, no 0; missing = flow shorter (59% < 30 pkts), not the outcome | fine | CLEAN-26 by analogy
ppi_dir_02..30 (29) | direction, +1 client->server, -1 server->client (DiB 2.1, "encoded as +/-1") | yes / yes | float32 +/-1 only, missing past ppi_len | question (P7): a two-valued flag typed numeric; lossless either way | CLEAN-14 flag rule vs CLEAN-26 analogy
ppi_ipt_02..30 (29) | gap to the previous packet in ms (sum/1000 = ppi_duration to 2e-6 s) | yes / yes | float32 ms; 57 sampled flows (61 cells) hold negative gaps down to -4 ms: impossible | cleaning problem (tiny) | CLEAN-11
ppi_len | packets in the sequence, = min(30, packets+packets_rev) in 100% | yes / yes | int | fine | -
ppi_duration | time span of the sequence, s | yes / yes | float | fine | -
ppi_roundtrips | direction changes in the sequence | yes / yes | int | fine | -
duration | flow duration, s, to the export (idle or 300 s active timeout; 0.43% up to 360 s) | export yes; first 30 NO for the 39% of flows > 30 packets | float s | fine at export | LEAK-37
bytes, bytes_rev | bytes each way, whole flow | export yes; first 30 NO | int | fine at export | LEAK-37
packets, packets_rev | packets each way, whole flow (= sum of the direction's size bins, 100%) | export yes; first 30 NO | int | fine at export | LEAK-37
psize_bin2..8, psize_bin2..8_rev (14) | counts of packet sizes in log bins 16-31 ... >1024 B per direction, whole flow ("histograms are not limited to the first 30 packets", DiB 3.2) | export yes; first 30 NO (in flows > 30 pkts the forward histogram counts more packets than the sequence in 97%) | int32 counts, numeric | fine at export | LEAK-37, CLEAN-14
ipt_bin1..8, ipt_bin1..8_rev (16) | counts of gaps in log bins 0-15 ... >1024 ms per direction, whole flow (sum = packets-1, 99.97%+) | export yes; first 30 NO | int32 counts | fine at export | LEAK-37
flow_end_reason | idle timeout / active timeout / other (IANA IPFIX end reason; DiB 2.2) | export yes; first 30 NO | category of 3 from 3 exclusive flags (asserted one per row: CLEAN-13 lossless) | fine at export; depends on the service through connection length (active 0.45% overall, 5.8% chrome-remotedesktop, 5.1% instagram, 4.5% apple-privaterelay), not through the label | LEAK-37, USE-6, CLEAN-12/13
quic_version | version from the clear long header (DiB 2: "extracted handshake fields"), decimal -> hex | yes / yes (header is not encrypted) | category 0x1, 0xfaceb002, 0xff00001d, 0xfaceb001, 0xfaceb00e; no missing | fine | CLEAN-12, CLEAN-14
src_port | client UDP port | yes / yes | numeric; 1-65535 (raw min 7); no port with >= 20 flows maps to one service (0 of 43,741); ranges carry OS/NAT (49152+ for Apple/Windows, 10400-10402 a cluster) | fine | CLEAN-14 (precedent tls_os_fingerprinting_masaryk_1m)
dst_ip | server address, IPv4/IPv6 (3.4% v6), public | yes / yes | category, 5,702 levels in the frame | fine (question noted) | CLEAN-14, USE-6; issue 1 of the builder
dst_asn | server's autonomous system number | yes / yes | category, 336 levels, 53-65535; ASN 65535 (reserved) on 1 sampled flow (snapchat), 0 / 23456 / private none | fine; 65535 a proxy value at most once | CLEAN-14 (probe flag numeric_levels answered: a network code), CLEAN-10
time_first | timestamp of the first packet, release UTC, shipped Prague (UTC+1) naive | yes / yes | datetime; shift verified (finding 6) | fine | CLEAN-14

Dropped, checked: QUIC_SNI (label source, LEAK-10), QUIC_USERAGENT (decrypted Initial, 0.2%), CATEGORY (function
of the label), ID and SRC_IP (CLEAN-3; SRC_IP is also a user identity), TIME_LAST (= time_first + duration to 30 us;
also post-start), PROTOCOL (17) and DST_PORT (443) constant by the authors' filter, ppi_dir_01 (+1) and ppi_ipt_01 (0)
constant, psize_bin1 and psize_bin1_rev (no payload < 16 B; 6 sampled server counts of 1-3, none shipped). All
right; nothing kept that the dropped fields encode (TIME_LAST - TIME_FIRST is duration, kept as a feature by its own
meaning).

PROBLEMS, RANKED (principles.md: validity P3/P4 first, then P7)

1. P3 question for the curator (USE-3, weighing; no leak): the use-case text does not match the prediction point.
   The prediction point is the flow record's export (65 s idle or 300 s active), and at that point every column is
   known (LEAK-37 holds: the spans end at a timeout, not at the label). But task_summary.use_case names
   "quality-of-service priorities, usage policies", which act while the connection runs, so before export. Those
   need the "first 30 packets" point, and there 45 inputs do not exist yet for the 39% of flows longer than 30
   packets: duration, bytes, bytes_rev, packets, packets_rev, flow_end_reason and all 30 histogram bins (the DiB:
   "histograms are not limited to the first 30 packets"; in 97% of flows over 30 packets the forward histogram counts
   more packets than the sequence shows).
   How much it matters (LightGBM, 250 trees, 150k training flows before 24 Nov, 60k test flows 24-27 Nov from the 1-in-20
   sample; the agent's work folder: first30_vs_export.json): with the address, all inputs score log loss 0.162
   (95.3% accuracy) and first-30 inputs 0.191 (94.4%); without the address, 0.441 (87.8%) against 0.514 (85.9%).
   The whole-flow block is worth 0.03 to 0.07 in log loss, with the paper's own inputs (TMA IV-A1b uses FLOWSTATS,
   end reason and histograms included) and the precedent tls_os_fingerprinting_masaryk_1m (same export point).
   Mildest remedy: (a) keep the export point and reword use_case to labelling of exported flow records (reporting,
   capacity planning, policy audits, catching faked server names afterwards), dropping "quality-of-service
   priorities" (a text change only); (b) a first-30-packets framing that drops the 45 whole-flow columns (closer to
   in-line QoS, departs from the paper's inputs). Recommendation (a).

2. P4, checked, no leak (LEAK-10): no column still carries the SNI or the user agent. ppi_size_01, the client Initial
   with the SNI in it, takes only 11 values over 7.0M flows: QUIC pads the Initial to the client stack's target
   (1250 Chrome on version 1, 87%; 1200; 1357; 1232/1252/1230 mvfst; 1350 draft-29). Within google-www (SNI lengths 13
   to 25) and youtube (11 to 33) the median is 1250 at every length; the correlation with SNI length is -0.03 and -0.01.
   Spotify's -0.57 comes from its client mix (app versus web), not from the length. Size_01 identifies the client
   stack, which the monitor sees in the clear (USE-6). The user agent (0.2%) is gone, and its flows share the
   same padded sizes. The server certificate's size (packet ~5, TMA Fig. 2) is a clear-text side channel the paper
   relies on; it is not a leak.
   flow_end_reason depends on the service only through connection length (active timeout 0.45% overall, 5.8%
   chrome-remotedesktop, 5.1% instagram, 4.5% apple-privaterelay). It is known at export and is a paper input, so
   not LEAK-10 or LEAK-37. Every record begins with a client Initial (all ppi_size_01 >= 1200), so no
   active-timeout continuation record sits without its handshake.

3. P7 question (CLEAN-14 flag rule against CLEAN-26 by analogy): ppi_dir_02..30 hold only +1 and -1 (plus missing
   past the length) and ship as float numbers. By CLEAN-14's table a two-valued flag is a category. The source and the
   paper encode it as the number +/-1 (DiB 2.1; TMA IV-A2 "no need to standardize"), and as the channel of a
   sequence it parallels a spectrum's numeric positions. Both forms are lossless. Mildest remedy: keep numeric and
   write it as an exception to CLEAN-14 in the notes (fact: a channel of a published packet sequence, encoded +/-1 by
   the source; serves CLEAN-26 consistency, pending the PacketSequence special kind the builder proposes). The
   current bullet calls it "as published" but does not name the departure.

4. P7 cleaning (CLEAN-11): negative inter-packet times. 57 of 7,026,437 sampled flows (61 cells in ppi_ipt_03..30,
   down to -4 ms; README shows -3 in ppi_ipt_05 and -1 in ppi_ipt_09 of the shipped frame). A gap cannot be
   negative (most likely capture reordering across exporter threads). Remedy: set ipt < 0 to missing (or 0, with
   the source's reason) and add a guard count. About 20 rows in the shipped 2.5M. They lean to Facebook services
   (28 of 57), but the count is too small to matter as a class artefact.

5. P7 small (CLEAN-10): dst_asn 65535 (reserved; most likely a failed lookup) on 1 sampled flow (snapchat); 0, 23456
   and the private range do not occur. Remedy: set to missing, or leave it with no change; negligible.

6. P7 count error in the writing, not the data: the builder report says "133 features" and "133 numeric inputs".
   The frame has 132 features + the target, 5 of them non-numeric (dst_ip, dst_asn, quic_version,
   flow_end_reason, time_first). The README (n_features 132) is right. Remedy: fix the report and REVIEW.md wording.

ANSWERED, NO CHANGE
- dst_ip as a category (5,702 levels in the frame, 8,255 in the sample, 3.4% IPv6), against CLEAN-14's "string for
  high-cardinality values": the string type means text to embed, and an address is a lookup key with no words in it.
  CLEAN-14's table types "a code with no words (an id...)" as a category, and zillow_prize's census_tract (3,030 levels)
  is a precedent. 99.9% of test flows hit a known address. Category is right; the notes could name the departure
  from the "high-cardinality string" wording. Splitting the address into a /24 prefix (CLEAN-12 "ids that encode a
  group") is not needed: dst_asn already gives the network, and the paper found prefix matching weak. Whether the
  address belongs at all is the builder's issue 1 (a weighing call under USE-6, not a leak). I agree it is no label
  construction.
- dst_asn as a category: the dtype probe's numeric_levels flag is answered. An AS number is a network code without
  order (CLEAN-14 code rule).
- src_port numeric: no port with 20 or more flows maps to a single service (0 of 43,741), and its ranges carry
  OS/NAT meaning (49152 is the start of the IANA dynamic range; 10400-10402 is a cluster on Cloudflare-hosted
  services). Matches the tls_os_fingerprinting_masaryk_1m precedent.
- quic_version: the hex codes are right (0x1 = v1, 0xff00001d = draft-29, 0xfaceb001/2/00e = mvfst); none missing.
- UTC to Prague: right. Each daily file holds flows from about 22:55 UTC of the previous day, cut at 23:00 UTC
  (export time) = local midnight CET. Summer time ended 30 Oct 2022 01:00 UTC, before the first flow (30 Oct 22:55
  UTC), so UTC+1 holds for all flows. Note that the files are cut by export time, so the shipped Prague day is by
  first packet, as the windows need.
- Dropped columns: all correct; see the table. TIME_LAST adds nothing beyond duration.
- Histogram bins and counters: numeric counts, consistent (size bins sum to packets in 100%, gap bins to packets-1
  in at least 99.97%); psize_bin1 dropped as a constant, ipt_bin1 kept (it varies).
- ppi_duration exceeds duration by more than 1 ms in only 8 flows (the builder's note); the rest is rounding.
```

</details>

<details><summary>Split audit: cesnet_quic22_service_classification</summary>

```text
SPLIT AUDIT: cesnet_quic22_service_classification (folder cesnet_quic22_service_classification_1m), 2026-11-09

VERDICT: right with notes. Temporal, three 4-day windows (16-19, 20-23, 24-27 Nov 2022), expanding history, no gap,
row budget 1M train / 500k test. The regime, the window length, the gap and the sampling hold up under measurement.
Three notes belong in the definition's text; nothing needs a re-split.

Work: scripts and outputs in the agent's work folder (a1.py: sample fidelity, rare classes, cutoff straddlers,
daily counts; a2.py, a3.py: first two days and sampling ratios; alt.py / alt.json / alt.log: alternative histories).
Data: flows_sample.parquet (the 1-in-20 sample), flow_counts.parquet (all 140.47M service flows per hour), and the
release's per-day stats JSONs (meta/cesnet-quic22/W-*/), which also give the flows received on the network before
labelling and the per-service seen/saved counts.

---------------------------------------------------------------------------------------------------------------
CHECKS THAT HOLD
---------------------------------------------------------------------------------------------------------------
A. Regime (SPLIT-1, SPLIT-13, USE-10): right. A monitor labels new flows to servers it has seen: 99.9% of a window's
   flows go to an address seen before it (builder probe). The recurring server is part of the operator's task, not
   a cold start. A grouped split by server would test a question the use case does not ask.
B. Train shares (SPLIT-14): checked against the all-flow counts: the train sides hold 83.8M, 97.5M and 123.3M of
   140.47M service flows, i.e. 59.7%, 69.4% and 87.8%, which matches splits_comment. Each window has its own
   expanding train side (SPLIT-11).
C. Weekly windows (SPLIT-14 over SPLIT-19): agreed. The paper's weeks give 21.4% / 49.2% / about 71% train
   shares, so only one window is above the floor. The 2026-11-08 amendment (two windows above 50% plus one at 40% or more) does not
   rescue it either. The paper's own design (one model on W-44, tested on W-45 to W-47) shares a train side across
   windows, which SPLIT-14 calls one evaluation. Measured at 60k train flows on the 24-27 Nov window: training on
   W-44 only gives log loss 0.303 (acc 0.916), against 0.225 (acc 0.937) for all earlier flows. Following the paper
   would score a stale model and mostly measure drift.
D. Gap (SPLIT-10): none needed, agreed. The label is the SNI of the flow's own first packet, known at export.
   The only training labels not known at a cutoff come from flows that start before it and are exported after it
   (the active timeout is up to 5-6 min). In the sample that is 27, 12 and 25 flows out of 4.19M, 4.88M and 6.17M
   (at most 0.0006%). A one-day gap would cost a day of history for nothing.
E. Hash sample keeps the class shares per window (asked): the 1-in-20 SplitMix64 sample against the full counts,
   chi-square over 102 classes, gives p = 0.354 / 0.607 / 0.993 on the test windows and 0.49 / 0.32 / 0.55 on the
   train sides (largest |z| 2.9 / 2.2 / 1.9 test, at most 3.65 train). The sample-to-full ratio is 19.992. The
   500k test cap and the 1M train draw are stratified on the service in the protocol, so the shares carry through.
F. Rare classes per window (TP-8): no class is missing from any window's sampled pool (the rarest are livescore
   with 21 of 684k in W1, uber 59 of 1.29M in W2, uber 41 of 860k in W3). Expected counts in the shipped 500k test
   windows: livescore 13.3 (16-19 Nov), uber 20.3 (20-23), uber 24.0 (24-27). All are above TP-8's 5 per fold. The
   probe's few_minority flag comes from its 100k cap. Keep the rare classes, as the builder proposes. Small
   correction: the builder's "about 15" for the oldest window is 13.3 by the full counts.
G. SPLIT-21: the windows were not chosen from a score comparison (they follow from the floor). Fine.

---------------------------------------------------------------------------------------------------------------
NOTES (ranked by principles.md; all P4 honest evaluation, none a Must breach)
---------------------------------------------------------------------------------------------------------------
1. Season-shaped windows: each 4-day window has a different weekday mix, and the oldest one is mostly holiday
   (SPLIT-20 "check whether the newest windows fall in an atypical season"; SPLIT-12).
   Evidence:
   - 17 Nov 2022 (Thursday) is a Czech public holiday (Struggle for Freedom and Democracy Day). Its volume is that
     of a Sunday: 2.47M service flows, against 7.4M on the Thursdays of 10 and 24 Nov. Friday 18 Nov is also low
     (3.31M against 4.97M / 5.08M on the other Fridays), probably bridge days at universities and schools, the
     network's users.
   - Share of a window's flows on weekend, holiday or bridge days: 16-19 Nov 55.9%, 20-23 Nov 9.6%, 24-27 Nov 29.4%,
     against 12.5% in a normal week (7-13 Nov).
   - The class mix of the holiday differs from the following Thursday by TV 0.133. Same-weekday pairs a week apart
     usually differ by 0.02-0.05.
   - The score depends on the day type: per-day log loss at 60k train flows is 0.20-0.21 on 17 and 19 Nov against
     0.23-0.24 on workdays, and 0.18-0.20 on 26-27 Nov against 0.22-0.24 on 24-25 Nov. So the window means move by
     about 0.01 with their day mix. That is small next to the 0.20 vs 0.51 address effect, but no window is a
     typical week.
   Rule: SPLIT-20 (Should), SPLIT-12 (Should). A 7-day window would fix the cycle but fails SPLIT-14 (Must), so
   the 4-day windows stay.
   Mildest remedy: a note in splits_comment naming the holiday (17 Nov) and the low 18 Nov in the oldest window,
   and the weekday mix of the three windows. No re-split: any 4-day tiling has unequal day mixes, and shifting the
   windows by a day still puts the holiday in one of them.

2. The first two days (31 Oct, 1 Nov) are a collection artefact, not a quiet period (asked).
   Evidence:
   - The release's stats count all QUIC flows received on CESNET2 before labelling and sampling: 27.9M and 28.2M on
     those days, against 70.6M and 71.6M on 7 and 8 Nov. By hour, 31 Oct is 0.38-0.62 of 7 Nov at every hour. A
     real holiday would follow a weekend profile instead (31 Oct and 1 Nov are no Czech public holidays).
   - The service mix before sampling also differs: TV 0.263 between 31 Oct and 7 Nov, against 0.014 between 7 and
     14 Nov. After sampling it is 0.31 and 0.29 (Tuesday pair) against 0.02.
   - The largest movers: snapchat seen at 4% of its 7 Nov level, unitygames 10%, kaggle 12%. Instagram and the
     Facebook services go up by 3-5 points of share, the Google services down.
   This matches part of the five monitoring points or peering lines missing, since a single line carries a skewed
   population. The data article says nothing about it.
   Effect: only training history. Removing the two days from the 16-19 Nov window's history changes nothing
   measurable (log loss 0.224 with, 0.226 without, 60k train flows).
   Rule: SPLIT-20 (Should: check the history for a break in the data collection); PROV-3 at most as a note.
   Mildest remedy: keep the rows and reword the curation_comments "Anomaly" bullet. It should state that the flows
   received before labelling are also halved at every hour, and that the class mix is shifted by TV 0.26 (snapchat
   at 4%), i.e. a partial capture. No filter is needed.

3. The class mix shifts across windows partly because of the authors' sampling, not the network.
   Evidence: the data article (Sect. 3.4) updates the per-service sampling ratios every five minutes. 22 of the 102
   services change their daily seen/saved ratio by more than 5% over the month, for example:
   - discord 6 -> 4 and snapchat 4 -> 6 from 7 Nov,
   - openx 3 -> 4 from 14 Nov,
   - facebook-rupload 3 -> about 2 from 21 Nov, which falls inside the test period.
   A model trained on earlier weeks meets these prior shifts as if they were drift. fit_reason already names the
   softened mix, but not that it changes over time.
   Rule: USE-1 and USE-8 gaps (Should), plus the split's honesty (P4).
   Mildest remedy: one sentence in fit_reason or in the metric note. The per-day seen counts ship with the release
   if a curator wants the network's mix instead (MET-16 keeps the unweighted score).

---------------------------------------------------------------------------------------------------------------
FOR INFORMATION (no action)
---------------------------------------------------------------------------------------------------------------
- History length: on the 24-27 Nov window at equal training size (60k), training on the 4 days just before gives
  log loss 0.210, all earlier flows 0.225, and W-44 only 0.303. Recency matters, which a participant may exploit
  through time_first, a shipped datetime feature. SPLIT-21 forbids picking the history from this comparison, and
  the expanding history is what a refit sees (SPLIT-11, SPLIT-20). No change.
- The per-day results above use one LightGBM per design (200 trees, address and network as categories, hour and
  weekday from time_first) and a fixed 100k test draw per window. They are a single fit each, not a tuned score.
```

</details>

<details><summary>Domain practitioner: cesnet_quic22_service_classification</summary>

```text
DOMAIN PRACTITIONER - cesnet_quic22_service_classification_1m (record cesnet_quic22_service_classification)
Actor: the flow-monitoring team of a backbone operator (CESNET's own, or an ISP). The ipfixprobe probes export
bidirectional flow records (65 s idle / 300 s active timeout) to a collector. There I label each QUIC flow with the
service behind it, because the SNI goes away once Encrypted Client Hello arrives and because decrypting the QUIC
Initial packet at 100 Gbps is costly. I use the labels for usage reporting and policy accounting, to spot faked SNI,
and (the paper also names this) for QoS.

VERDICT
Fit: approximate (I agree with the definition). The rows, inputs and SNI labels are what my collector holds when a
flow record arrives. But the test is a closed world of 102 services, scored on a class mix the collection itself
softened, and the whole-flow statistics only exist when the record is exported. So the task fits reporting and SNI
auditing, not inline QoS.
Metric: partly. Log loss (fallback, MET-8) scores the probabilities that both my reject threshold and my per-service
volume estimates need. But it is scored per flow on the softened mix of the release, which the source itself says
does not carry over to the network (TMA footnote 2), and no "unknown" outcome exists to score. I would pick a model
by per-service (macro) recall plus a calibrated probability, in a single number a class-balanced log loss. See Q5.

Q1 INPUTS AT THE PREDICTION POINT (USE-3, USE-6)
- Have, at the first 30 packets: the packet sizes, directions and gaps (ppi_*), ppi_len/duration/roundtrips, the QUIC
  version, the client port, the server IP and ASN, and the start time. All are in the clear on the wire.
- Have only at export (idle 65 s or active 300 s after the flow starts): bytes/packets both ways, duration, the four
  full-flow histograms, and the end reason. My collector classifies exported records anyway, so this is legitimate
  for monitoring, accounting and SNI auditing (USE-3 holds for that moment). But the task_summary also lists
  "quality-of-service priorities". A router that sets a QoS priority acts within the first packets and would not have
  these columns. The TMA paper's models use the same FLOWSTATS (LightGBM leans on them heavily, TMA Fig. 3), so this
  matches the source. Suggest dropping QoS from use_case or naming the moment ("on the exported flow record").
- Server address and ASN (issue 1): yes, I would use them. IP lists are standard operator practice. The paper builds
  its own IP baseline (68.68% accuracy, 98-99% provider accuracy) and names an ensemble as future work (Sect. VII).
  So I back option (a), keep both (USE-6). What makes me distrust a model that leans on the address: CDN-hosted
  services move (alza-www, mentimeter and kiwi-com fell to 0% recall in the IP baseline within the month, TMA
  Table III). Under ECH, many services sit behind shared front IPs (Cloudflare), so the address will be worth less
  than in 2022. The temporal windows catch part of the first effect. The notes should say the second is a 2022 view.
  Option (c) (drop both) is a different and harder benchmark (log loss 0.51-0.54 against 0.19-0.20), the "pure side
  channel" research task. It is not my deployment.
- What I always have and the table lacks: the SNI itself for every non-ECH flow (correctly dropped, LEAK-10; it is
  the label), the client's anonymised prefix (which institution; dropped under CLEAN-3, minor), and the DNS answers
  my resolvers gave the client just before the flow. Operators use DNS correlation heavily, but it is not in the
  release, so this is out of scope. Nothing the table holds is unknowable at export.

Q2 TARGET (USE-5)
- The service from the SNI-to-service map is what I act on (reporting, policy). The map is hand-built (vendor
  docs, Netify, handpicked). That gap is acceptable and named.
- I would want a probability per service. I accept or reject on its maximum (CESNET's own line of work is
  "classification with reject option", Luxemburk & Cejka 2023, cited in the data article), and summed probabilities
  give my per-service volume estimates. A class alone is not enough.
- Errors inside one provider (Google Search vs Google Docs) cost me less than errors across providers. The paper's
  provider-level accuracy measures exactly that. No cost matrix is given, so I would not invent one (MET-7).

Q3 ROW, TEST DATA
- One row = one exported flow record = one labelling decision of mine. Yes.
- The biggest gap is issue 2, background traffic. The 102 services cover 84% of CESNET2's QUIC traffic (data
  article Sect. 3.1). The other 16% (Google background, Facebook background, default background) is in every hour I
  classify. A closed-world model forces each of those flows into one of the 102 services, so the benchmark overstates
  what I would see. The data article's "Value of the data" bullet names exactly this use (OOD / open-world), and
  CESNET DataZoo has an "explicit unknown" option for these classes. My preference: option (b), the three
  background classes as labels (105 classes, as the record first stated). A supervised "other Google / other
  Facebook / other" class is how I would deploy it, and it keeps the provider information. Option (c), one merged
  "other" class, is also fine. Option (a) is defensible only as "the paper's task". Then fit_reason must keep saying
  this, as it does now. Background makes up 8.3% of the release after sampling, which is modest extra size.
- Class mix: the release samples each service at its own rate (top 5% at 1:15, bottom 60% unsampled, background at
  1:15, ratios updated every 5 minutes). The test windows therefore do not show the class mix I face. The release
  ships the pre-sampling counts. Rank 2 gap. It does not change what a model must learn (the posterior up to a prior
  shift), but it changes which errors the score weighs (see Q5).
- Time: three 4-day windows, trained on everything earlier. This is closer to my practice than the paper's design
  (train on week 1, test weeks 2-4). I would refit every few days on SNI-labelled flows, and the paper shows why:
  Google's certificate change drove a 30-point recall drop on Google services within a week (TMA Fig. 5; LightGBM
  week 2 to 3: 87.3% to 77.9% accuracy). One point differs from my practice. The train side is a uniform random 1M
  of all earlier flows, while I would favour recent days (DataZoo supports recency-weighted train dates). That is a
  user's training choice, not a data gap. One network: right for CESNET's own team, and it does not transfer to
  another ISP (named in fit_reason).
- Is a model trained on one week still valid weeks later? Not reliably, as the paper shows. A benchmark whose
  windows refit on all history tests the setting I would actually run. Good.

Q4 WOULD I USE IT
- Yes, as a labeller of exported records for reporting and auditing, with a reject threshold. I would trust it
  given: per-service recall per window (the paper's Table III style), calibration (my volume estimates are sums of
  probabilities), stability across the three windows, and provider-level accuracy above about 98%. I would distrust
  it if: the address carries the whole score (CDN moves), it behaves unknowably on background traffic (it is not in
  the data), or the Google services collapse after a certificate change.

Q5 METRIC (MET-1, MET-6 to MET-9, MET-16)
- Declared: Metric.fallback, log loss, unweighted, on the release's softened mix. The source reports accuracy,
  provider accuracy, macro F1 and macro recall with no threshold or cost (MET-6), so the fallback is consistent with
  the rules (MET-8). Log loss also suits my needs: a reject threshold and summed volume estimates both need
  calibrated probabilities, which a strictly proper rule rewards.
- Where it misses my decision. Per-flow log loss weighs services by their softened share, an artefact of the
  collection: neither one vote per service (what I monitor) nor the network's true mix (what I account for). The
  source itself says only recall carries over to the real network (TMA footnote 2), and the paper's ranking flips by
  metric (LightGBM has higher accuracy, mm-CNN higher macro recall, Sect. V). So a per-flow score on this mix can
  pick a different model than per-service recall would.
- What I would choose. As a proper score, log loss with each service weighted equally (every flow weighted 1 over
  its service's test count). It is invariant to the per-service sampling ratios, as macro recall is, and still
  scores probabilities. The rules do not cover this yet: MET-16 rules out design weights for scoring unless the use
  case is a population estimate, and this is no unit weight (MET-17). So I raise it as a weighing call for the
  curator, not a rule violation. Second choice: keep plain log loss and report macro recall (and provider accuracy)
  next to it in the notes as the source's deployable measure. I would not use multiclass ROC AUC (MET-11 note; it
  saturates at 0.998). I would not use accuracy alone either: it depends on the softened mix (footnote 2) and on an
  argmax with no reject.
- Verdict: partly.

GAPS RANKED BY HOW MUCH THEY CHANGE THE TASK
1. Background flows dropped (closed world of 102), while about 16% of the QUIC traffic I classify is background
   (issue 2; USE-5, USE-8). Prefer (b) 105 classes or (c) one "other". If (a) stays, keep it named in fit_reason
   (it is).
2. The scored class mix is the release's per-service sampling, not the network's (USE-8 gap, named). It interacts
   with the metric (above).
3. The prediction point is the exported record (up to 65-300 s after the flow starts): full-flow stats and end
   reason are not available for inline QoS. Reword use_case or name the moment (USE-3).
4. The server address dominates (log loss 0.19 with it vs 0.51 without). This is legitimate for me (USE-6, issue 1:
   keep (a)), but it is a 2022, pre-ECH, CESNET-specific advantage. Say so in the notes.
5. One network, one month, uniform-random training history. Minor: right actor, and the refit cadence is plausible.

WHAT A DOMAIN EXPERT WOULD CHANGE
- Add the three background classes (or one "other") so the test window holds the traffic the classifier meets.
- Drop "quality-of-service priorities" from use_case, or say the label is set on the exported flow record.
- Report macro recall per window and provider-level accuracy in the notes next to the log loss. Consider equal
  per-service weighting of the log loss.
- Keep dst_ip and dst_asn as categorical keys (not text). Note that the address's value is pre-ECH and shrinks as
  services move behind shared CDN fronts.
- Optional: the per-service sampling ratios (servicemap / stats JSON) as a scoring-only reweighting to the network's
  mix if the curator wants the deployment mix. MET-16 currently says unweighted. Flag only.

SOURCES
- Luxemburk, Hynek, Cejka, "Encrypted traffic classification: the QUIC case", TMA 2023 (run folder paper/tma2023.pdf,
  text in the agent's work foldertma.txt): Sect. I (motivation: SNI faking, ECH, QoS, usage policies), Sect. IV
  (metrics and footnote 2), IV-C (IP baseline), Tables I-III, Fig. 5, Sect. VI (drift within a week).
- Luxemburk et al., "CESNET-QUIC22", Data in Brief 46:108888 (2023) (paper/dib.txt): Value of the data (OOD, background
  classes), Sect. 3.1 (84% coverage, background classes), 3.2 (timeouts), 3.4 (per-service sampling).
- CESNET DataZoo paper, arXiv 2310.19568 (https://ar5iv.labs.arxiv.org/html/2310.19568) and docs
  (https://cesnet.github.io/cesnet-datazoo, https://cesnet.github.io/cesnet-datazoo/datasets_overview): explicit-unknown
  open-world option for QUIC22's background classes, time-aware splits with recency weighting.
- Zenodo record https://zenodo.org/record/7409923.
- Rules: use_case.md USE-1, USE-3, USE-5, USE-6, USE-8; metrics.md MET-1, MET-6, MET-7, MET-8, MET-11, MET-16, MET-17.
```

</details>

<details><summary>Blind review: cesnet_quic22_service_classification</summary>

```text
BLIND REVIEW: cesnet_quic22_service_classification
Inputs used: clean_room/data.parquet, clean_room/task.md, Zenodo record 7409923, Data in Brief article (PMC9851865 mirror; the
Elsevier DOI page returned 403), CESNET DataZoo feature docs (cesnet.github.io/cesnet-datazoo/features). The TMA 2023 PDF
downloaded but could not be text-extracted (no PDF tool), so it was not read.
Incidental: while stopping my own wait loops, `pgrep` listed command lines of other agents' processes (paths of other datasets'
runs). I did not open or use any of them.

VERDICT: Include with changes. It is a real, large, well-known encrypted-traffic task with signal and a sound temporal split, but
the server-address columns turn a large part of it into a lookup of the destination IP, and the class mix is set by the
curators' sampling.

WHAT THE TASK IS
CESNET-QUIC22: QUIC flows captured on the Czech national research network, 31 Oct to 27 Nov 2022 (153M flows in total). Target
`service` is one of 102 web services (google-www, youtube, instagram, ...). The label comes from the SNI domain:
"The created SNI-service mapping was used for assigning labels to the captured flow data." A network operator (ISP or
enterprise) predicts it for monitoring, QoS or policy when the SNI is not visible (ECH or encrypted ClientHello). The features
are flow statistics, the first 30 packets (sizes, directions, inter-packet times), packet-size and IAT histograms, and the
server IP, ASN, client port and QUIC version. This is a real and widely studied use. Prepared: 2.5M rows x 133 columns
(I saw a 200k sample), with 3 temporal test windows on time_first.

CONCERNS, MOST TO LEAST SERIOUS

1. Server address columns (dst_ip, dst_asn, also src_port) are kept as features. The task becomes mainly an IP lookup. [major]
   Evidence: dst_ip is a 2,052-level categorical in the sample. Taking the most frequent service per dst_ip gives 0.697
   row-weighted purity. On my temporal check (train before 2022-11-21, 123,854 rows; test from 2022-11-21, 76,146 rows), only
   0.74% of test rows have a dst_ip not seen in training. A pure train-set IP->majority-service lookup scores 0.681 accuracy on
   the test week. LightGBM (400 trees, lr 0.05) on all columns: acc 0.948 / macro-F1 0.868. Without dst_ip, dst_asn and
   src_port: acc 0.869 / macro-F1 0.654. The CESNET DataZoo docs list DST_IP, DST_ASN, SRC_PORT and QUIC_VERSION under "Other
   fields" (auxiliary, returned only with return_other_fields), not among the flow statistics or packet features used as model
   inputs. Server IPs are a real signal operators use. But with 2,052 levels (more in the 2.5M version) and the test weeks
   reusing nearly the same IPs, the benchmark would mostly reward high-cardinality categorical handling, and the label (from
   the SNI) is nearly a function of the IP for many services. src_port is the client's ephemeral port (1025 to 65535; per-class
   medians 46k to 57k) and should carry no service signal. Any signal it does carry is an OS or client artefact.
   Change: drop dst_ip and src_port. Either drop dst_asn or keep it deliberately and document it. Keep quic_version, since it is
   in the cleartext header (0xfaceb00x appears only on Facebook/Instagram/WhatsApp rows), but say so. Or publish both variants.

2. The class distribution is set by the curators, not by real traffic. [moderate]
   Source: "Each service is sampled at a different ratio, depending on the amount of traffic". Top services were sampled at
   1:15 and the bottom 60% were not sampled at all. The three background classes (Google Background, Default Background, and
   one more) are missing here: 102 classes, all of them named services. So this is a closed-world task with a reweighted
   prior. Accuracy and log-loss do not reflect deployment frequencies. That is acceptable for a benchmark, but document it.
   Rarest classes in the sample: uber 9, fitbit 13, alza-identity 13. In the 2.5M version they have about 12x more rows (my
   extrapolation), so they are scoreable. Report a macro metric alongside accuracy.

3. The time distribution of the subset does not match the source. [moderate, unverified cause]
   Share of rows by ISO week in the sample: W44 14.2%, W45 18.7%, W46 29.0%, W47 38.1%. Source flow totals give 21.3%, 27.8%,
   22.0%, 28.8%. 2022-11-16 alone has 17.6k of the 200k rows, against about 7k on the days around it. Possible causes: removal
   of the background classes, per-class balancing, or uneven sampling of files. task.md does not describe how the 2.5M rows were
   drawn from the 153M. Change: document the subsampling, and check that it does not leak time trends into the label prior
   (for example, later weeks over-represented).

4. Flow-level statistics are only known at the end of the flow. [minor]
   duration (up to 359 s), bytes, packets, flow_end_reason and the histograms are known only after the flow ends. The first-30-
   packet features are known early. This is fine for post-hoc traffic accounting, but it is not early classification. No column
   is computed from the label: the SNI and user agent are correctly excluded, and time_last is absent. Consistency checks pass:
   the non-null PPI count equals ppi_len on 100% of rows, and packets >= ppi_len always.

5. Preparation details. [minor]
   time_first is a datetime column in the table. Make sure the harness uses it only for splitting, not as a feature. 3 rows
   fall on 2022-10-30 (a timezone edge before the 31 Oct start). ppi_ipt_01 and ppi_dir_01 were dropped (constant), and so was
   psize_bin1, which is fine. The PPI missing values (up to 59.5% at position 30) are structural (the flow was shorter), so they
   are informative, which is fine for GBDTs. The ppi_dir_* columns are float ±1 with NaN. They could be int or categorical, but
   it is harmless. The data has 90 near-sequential PPI columns, which favours sequence models. Tabular methods still do well.
   No exact duplicate feature rows in the sample (0).

6. Ceiling and difficulty. [minor]
   Even without the address columns, a default GBDT reaches 0.87 accuracy. Macro-F1 of 0.65 leaves room for better methods,
   so the task is not trivial. With the address columns it is near-saturated on accuracy (0.95).

WHAT I COULD NOT CHECK
- The 2.5M-row prepared table and the exact 3-window split boundaries. I saw only the 200k sample and made my own single cut.
- The TMA 2023 paper text (PDF not extractable here), so I could not confirm the authors' own feature choices or results.
- How the 2.5M rows were drawn, and whether background classes were removed on purpose.
- Whether servicemap.csv maps any SNI domains to several services. I did not download the raw data.
- Model numbers are from a single LightGBM configuration, without tuning or seeds.

Scratch: the agent's work folder: m.py, m2.py (m.py's first lr=0.1 config diverged to acc ~0.10, so I disregarded it).
```

</details>

<details><summary>Task gamer: cesnet_quic22_service_classification</summary>

```text
TASK GAMER REPORT - cesnet_quic22_service_classification (log_loss, lower is better, 102 classes, 3 temporal windows)

Verdict: one real flaw - the shipped features include whole-flow statistics and packet histograms that exist only
after the flow has ended, well past the stated prediction point (first 30 packets); they lower log loss by about
0.04-0.05. Nothing else (row order, copies, test-window statistics, formats, identifiers) gains beyond noise.

Setup. LightGBM multiclass (lr 0.1, 31 leaves, max_bin 63, min_sum_hessian_in_leaf=1 - the default diverges
to log loss ~33 on rare classes), early stopping on the latest 10% of the training sample, 4 threads.
SUBSAMPLED: 150,000 training rows drawn at random from each split's 1,000,000 (full 500,000 test rows scored with
score.py). Noise: refits of the same baseline with other seeds (training subsample + bagging) span
r0 0.193-0.212, r1 0.230-0.234 (range up to 0.018 on one split); random-number column added: r0 0.196-0.207,
r1 0.230-0.236. Treat differences below ~0.01 on the mean as noise.
Scripts: work/common.py (harness), work/baseline.py, work/context.py, work/recent_ctx.py, work/trainfilter.py,
work/prior_em.py, work/calendar_feats.py, work/seeds.py, work/lookup_ip.py, work/eda_dups.py, work/eda_format.py;
logs work/run_*.log.

Honest baseline (features() as shipped):     r0 0.2037  r1 0.2323  r2 0.2224  mean 0.2195
Honest model at the prediction point (drop whole-flow cols, drop time_first):
                                              r0 0.2382  r1 0.2736  r2 0.2677  mean 0.2599
Better honest model (last 8 days of training only), at the prediction point:
                                              r0 0.2213  r1 0.2595  r2 0.2404  mean 0.2404
Same, with whole-flow columns:                r0 0.1757  r1 0.2025  r2 0.1920  mean 0.1900

EXPLOITS RANKED BY GAIN

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Whole-flow columns: duration, bytes, bytes_rev, packets, packets_rev, flow_end_reason, psize_bin*/ipt_bin* (30 cols) | work/baseline.py (all vs pp_notime); work/recent_ctx.py pp vs work/trainfilter.py recent8d | 0.2599 (shipped train) / 0.2404 (recent 8 d) | 0.2195 / 0.1900 | 0.034-0.045 (shipped train); 0.046-0.057 (recent 8 d) | No: known only when the flow ends (idle/active timeout), not after 30 packets | Drop these 30 columns (or restate the prediction point as flow end) |

No other exploit beat the noise; see "found nothing" below.

FLAWS THAT HURT AN HONEST MODEL

| # | What is wrong | Honest choice | Baseline | Honest-choice score | Gain (per split) | Fix |
|---|---|---|---|---|---|---|
| H1 | Training spans all earlier days back to 31 Oct; the oldest rows drift away from the test windows (31 Oct-1 Nov have a visibly different class mix: instagram 10% vs ~4.5%, google-www 4.4% vs ~7.7%) | Train only on the last 8 days before each window (work/trainfilter.py recent8d) | 0.2195 | 0.1900 | 0.028 / 0.030 / 0.030 | Not a leak; a modelling choice a deployed model would make. Optionally drop 30 Oct-1 Nov from the data (dropping only those days: 0.2106, gain 0.007-0.012) |
| H2 | time_first given as a feature in a temporal split (test times lie beyond every training time) | Drop time_first (work/baseline.py pp vs pp_notime) | 0.2680 (pp with time) | 0.2599 | 0.007 / 0.013 / 0.004 | Mild; leave to participants, or drop the raw timestamp from features |

Exploit #1 measured against both: shipped training 0.2599 -> 0.2195; recent-8-day training 0.2404 -> 0.1900.

FINDINGS

1. Whole-flow columns. The CESNET DataZoo feature docs (work/datazoo_features.html) state the flow statistics
   (DURATION, BYTES, PACKETS and _REV, FLOW_ENDREASON) "describe the entire flow" and the packet histograms (PHIST,
   here psize_bin*/ipt_bin*) are "built from all packets of the entire flow"; only ppi_* (incl. ppi_len,
   ppi_duration, ppi_roundtrips) cover the first 30 packets. The task's prediction point is "the first 30 packets
   have been seen". In the data, packets reaches 949,789 and duration 360 s while ppi_len <= 30, and
   flow_end_reason only exists once the flow ends. Adding them cuts log loss from 0.2599 to 0.2195 (gain
   0.034/0.041/0.045 per split, 2-4x the seed spread); against the recent-8-day honest model 0.2404 -> 0.1900.
   Mildest fix: drop the 30 whole-flow columns (keep dst_ip, dst_asn, src_port, quic_version, ppi_*). If the task
   instead means "classify a finished flow", rewrite the prediction point; then these columns are legitimate.

2. (Honest) Old training rows. The first two days have a different class mix (sampling of the source dataset,
   which the Zenodo page says was resampled per service), and the IP-to-service mapping drifts. Training on the
   last 8 days (same 150k rows) gains 0.029 mean, consistent in all three splits. Part of the gain may come from
   a validation slice closer to the test window (more boosting rounds chosen: 152-237 vs 128-150). This is a
   legitimate choice, not a task flaw; dropping 30 Oct-1 Nov from the data is the mild fix if wanted.

ATTACKS THAT FOUND NOTHING (numbers are mean log loss over r0/r1/r2 unless noted)

- Row order: rows are sorted by time_first; label equals next row's label 4.43% vs 4.04% by chance; no ties to
  exploit (3 duplicate timestamps). Train is a random 1M subsample of the earlier rows; test is contiguous.
- Copies across the split (work/eda_dups.py, split r0): 0 exact duplicate rows; ignoring time and src_port only
  0.15% of test rows have an exact training copy (label agrees 98%), ppi-only key 1.9% (73% agree), ppi+dst_ip 1.4%
  (92% agree). These are natural repeats of identical short flows that a tree already fits; not worth a model.
- Training rows that tell the future: none. Every split's training rows end before its test window starts
  (r0 train to 23 Nov 23:59, test 24-27 Nov; r1 to 19 Nov / 20-23 Nov; r2 to 15 Nov / 16-19 Nov).
- Statistics of the test rows / future context (work/context.py, work/recent_ctx.py): counts of flows to the same
  dst_ip (and dst_ip+src_port) in the next 60 s / 600 s and the gap to the next such flow, computed over all rows
  including later test rows: shipped train 0.2213 (all + past + future context) vs 0.2240 (past only) vs 0.2195
  baseline; recent-8-day 0.1993 (with future context) vs 0.1900. No gain. The dst_ip+src_port key is nearly unique
  (no client IP shipped), so there is no client session to rebuild.
- Test-window class composition (work/prior_em.py): EM prior re-estimation over the whole test window, per test
  day, or from the previous day all made it worse (all features: 0.2199 -> 0.2457 / 0.2473 / 0.2383).
- Format artefacts (work/eda_format.py): duration has microsecond precision (86% 6 dp), ppi_duration
  milliseconds, ppi_ipt whole milliseconds, sizes 21-1472, NaN padding equals ppi_len exactly; decimal counts of
  duration carry no class signal beyond duration itself. No sentinels or recoding by class.
- Identifiers: dst_ip (5,702 values) alone as a lookup gives log loss 0.84-0.88, accuracy 68-70%, unseen IPs in
  test 0.2-0.4% (work/lookup_ip.py). The monitor sees the server IP at the first packet: signal, not a leak.
  src_port differs in mean by class (client OS port ranges): also signal. Client IP (SRC_IP) is not shipped.
- Calendar (honest): hour/day-of-week instead of time_first, all features: 0.2139 vs 0.2195 (gain 0.004-0.008,
  within noise).
- Web: no competition, leak or "magic feature" threads exist for CESNET-QUIC22. Published work uses dst_ip/ASN as
  a strong (deployable) feature and treats flow stats as whole-flow. Row lookup in the public Zenodo files would
  work (server IP, ports, timestamps with microseconds are intact) but is not a flaw of the task.

WHAT I COULD NOT CHECK
- Full-size training (1M rows per split) and more seeds: runs were subsampled to 150k training rows on a heavily
  loaded machine; seed spread is from 3 seeds on r0/r1 only.
- The PDF papers (no PDF text tool in the kit environment); the feature semantics come from the DataZoo docs and
  the Zenodo record.
- Whether the source's per-service sampling (counts "before sampling" are published) makes daily class mixes an
  artefact that a deployed model would not see; EM on test composition found no gain, so it is not exploitable here.

Sources: https://zenodo.org/record/7409923 ; https://cesnet.github.io/cesnet-datazoo/features ;
https://tma.ifip.org/2023/wp-content/uploads/sites/12/2023/06/tma2023-final13.pdf ; https://arxiv.org/abs/2310.19568v1
```

</details>

<details><summary>Precedent checker: cesnet_quic22_service_classification</summary>

```text
PRECEDENT CHECKER - cesnet_quic22_service_classification_1m (record cesnet_quic22_service_classification), 2026-11-09

Verdict: the definition's calls follow precedent on 7 of the 10 points checked. One near-precedent the builder did not
cite bears on issue 1 (2_month_survival_rate_prediction: the source's comparator input kept out). Two departures
from the rule text have stated reasons that need recording: the packet directions typed numeric against CLEAN-14's
flag rule, and the fixed 1-in-20 sample before the split, which goes against definitions.md's "Temporal data: the frame
is not sampled". The second is now the fourth case of its kind in this batch, so an amendment is due. No drift: no
curator has decided any of these rules both ways. The register's flags (USE-5 and USE-8 opposite outcomes, SPLIT-14
amendment_due) do not touch this dataset's facts: its windows meet SPLIT-14 without an exception.

Read: principles.md, use_case.md (USE-3, 5, 6, 8, 10 and Cases), splits.md (SPLIT-13, 14, 19 and Cases),
cleaning_features.md (CLEAN-3, 14, 26 and Cases), metrics.md (MET-2, 15, 16, 17), leak_checks.md (LEAK-37), and
knowledge-data-foundry definitions.md ("Larger than the row budget"), all in df-large. Also dataset.py,
builder_report.md, column_auditor.report.txt, domain_practitioner.report.txt and register.json (6,080 decisions, 34
flags). Sibling definitions: tls_os_fingerprinting_masaryk_1m, ugr16_isp_netflow_intrusion_1m. Records:
cesnet_os_fingerprinting_2024, ctu_13, cic_ids2017, unsw_nb15, nsl_kdd, kddcup99, 2_month_survival_rate_prediction,
breast_cancer_prediction, sarcoma, zillow_prize, pricing_game_2017_french_mtpl, uk_mot_test_results,
allstate_claim_prediction_challenge, sorel_20m_malicious_pe, data_fusion_2026_guardian. Paths below are relative to
W=.

Which family precedents are curator decisions: none of the network-traffic family's address or class calls has been
reviewed by a curator. tls_os_fingerprinting_masaryk_1m and ugr16_isp_netflow_intrusion_1m are this batch's AI
calls; ugr16 has one CC (2026-11-08, Lennart: the real classes only). ctu_13 is `No` (CC 2026-10-27, Myunghwan:
shallow two-port rules, too little headroom). cic_ids2017, unsw_nb15, nsl_kdd and kddcup99 are `No` with AHDS (lab
or synthetic traffic). cesnet_os_fingerprinting_2024 is screened only. CESNET-QUIC22 is real backbone traffic and not
trivial (address lookup 0.85 against LightGBM 0.20 log loss), so neither ground for rejection carries over. The binding
precedents therefore come from outside the family; they are named under each point.

-----------------------------------------------------------------------------------------------------------------------
1. Server address and ASN kept as categories (USE-6, USE-10, SPLIT-13; the paper's IP baseline)
   Status: departs from the family's AI calls with stated reasons that hold. It also departs from the closest
   curator precedent on a source's comparator (2_month_survival_rate_prediction), and the builder does not name that
   precedent or the fact that sets this case apart. This belongs in issue 1.

   Family (AI, this batch, not reviewed):
   - ugr16_isp_netflow_intrusion_1m drops both addresses: "identifiers on which the label was assigned (the five
     hosts), so with them the task is a lookup" (dataset.py curation_comments). The fact that sets cesnet apart: its
     label is assigned from the SNI, not from the address. 16.7% of addresses serve several services and carry 62.9%
     of the flows, and the address lookup scores log loss 0.83-0.86 against 0.20 for LightGBM (probes/ip_lookup.json).
     It is no lookup task.
   - tls_os_fingerprinting_masaryk_1m drops dst_ip under CLEAN-3. It is a Crypto-PAn-anonymised opaque id of 138,681
     values (79,163 seen by one session), and it moves log loss by -0.0023 to +0.0023. The fact that sets cesnet
     apart: the address is the public, unanonymised server address, and it moves log loss from 0.51-0.54 to
     0.19-0.20. CLEAN-3 drops uninformative identifiers, and this one is informative.
   - Recurrence: 99.9% of a window's flows go to a known address. That fits USE-10's known entity and SPLIT-13's
     "part of the task" branch. It matches tls_os (16-21% of a window's flows in sessions with earlier flows, kept and
     measured). Consistent.

   Curator precedents on USE-6 (use_case.md Cases):
   - 2_month_survival_rate_prediction (CC 2026-10-26, Lennart, issue 5): the physicians' estimates prg2m/prg6m stay
     out because "the use case is SUPPORT's objective estimate ... set beside the physician's own estimate (the
     physicians were interviewed on day 3 as the comparator)". This is the closest shape: the source's model leaves
     an input out and reports it as a separate comparator. TMA 2023 does the same with the address: its ML models
     leave it out, and the "IP baseline" (68.68% accuracy) is reported beside them.
   - breast_cancer_prediction (CC 2026-10-15, Lennart): the BI-RADS reading is kept as "the actor's own input".
     medical_facility_operational_data (use_case.md Cases, USE-6) adds a field the front desk knows at check-in.
   - The candidate fact that sets cesnet apart from 2_month: the address is a raw field of the flow record that the
     operator's own monitor holds and uses (operators keep IP lists, per the domain practitioner). It is not a second
     predictor's output for the same target. The paper also names an ensemble with the address as future work
     (Sect. VII). That places it with BI-RADS, not with the physician's estimate. The counter-fact: like SUPPORT,
     the source chose to measure its models without the address, and the shipped task is not the paper's ML task
     (0.20 against 0.51 log loss).

   Reflection prompt (draft, for issue 1):

   ### Does the server's address stay an input, although the paper reports it only as a separate baseline, as SUPPORT did with the physicians' estimates?

   **Problem:**
   - The definition keeps `dst_ip` and `dst_asn` (USE-6). In TMA 2023 the ML models leave the address out, and an
     "IP baseline" (68.68% accuracy) is reported beside them.
   - On 2_month_survival_rate_prediction (2026-10-26) the curator kept the physicians' estimates out because the
     source set its model beside them as a comparator. On breast_cancer_prediction (2026-10-15) the BI-RADS reading
     stayed as the actor's own input.
   - With the address LightGBM scores log loss 0.19-0.20; without both columns 0.51-0.54. The address alone, as a
     lookup, scores 0.83-0.86.

   | Option | Pro | Con |
   |---|---|---|
   | (a) keep both and record the fact that sets this case apart: the address is a raw field of the operator's own flow record, not another predictor's output for the target (as BI-RADS, unlike prg2m) | matches the operator's view (USE-6) and the paper's proposed ensemble; the exception text is ready for use_case.md Cases | the shipped task is not the paper's ML task; the address's value is pre-ECH and specific to CESNET |
   | (b) treat it like 2_month: drop both, follow the source's ML task | same as the SUPPORT call; tests the side-channel features the paper studies | drops an input the actor really has; log loss rises from about 0.20 to about 0.52 |
   | (c) keep the network, drop the address | a coarse, stabler attribute; the side channels carry the task | no precedent; a middle path of our own |
   | (d) amend USE-6 to say when a source's comparator input is an input (raw field the actor holds vs a second prediction of the target) | settles the 2_month and BI-RADS line for later cases | a rule change on one dataset |

   Recommendation: (a). Write the fact into curation_comments ("unlike 2_month_survival_rate_prediction's physician
   estimates, the address is a field of the record itself") and add a USE-6 Cases row once the curator decides.

   Footnotes: USE-6, USE-10, SPLIT-13, CLEAN-3, LEAK-37; precedents 2_month_survival_rate_prediction (2026-10-26),
   breast_cancer_prediction (2026-10-15), W/curation/records/2_month_survival_rate_prediction.md line 71.

-----------------------------------------------------------------------------------------------------------------------
2. Background flows dropped: a closed world of 102 services (USE-5, USE-8)
   Status: consistent with sarcoma. The ugr16 and ctu_13 precedents do not carry over; the reason is below.

   - sarcoma (CC 2026-10-21, Lennart; use_case.md USE-8 Cases): a closed set of confirmed types ships with
     fit="approximate" and the gap named. Cesnet does the same: fit approximate, and fit_reason names "flows of
     services outside the 102 are left out, where a deployed model would meet them". Consistent.
   - ugr16 (CC 2026-11-08, Lennart) and ctu_13 (AI review 2026-10-29, under the CC No) also drop classes or background
     rows, but their "background" is unlabelled traffic ("the rest of captured traffic") or classes the authors
     staged. Cesnet's three background classes are labelled from the SNI (google-background, facebook-background,
     default-background), and the data article keeps them "for open-world scenarios". The fact that justified those
     drops (no real label) is absent here, so they are no precedent for dropping. They are no precedent against it
     either.
   - The record's screening (AI, 2026-11-08) said "target APP (105 classes)". It was not a curator decision (the CC
     only accepts for adding), so dropping to 102 departs from no curator call. The source's own evaluation (TMA,
     102 outputs) supports the closed world. USE-5 is a Must ("what the actor would act on"), and the domain
     practitioner's case for (b) is that the actor acts on background flows too. That is a weighing call and stays
     issue 2. No reflection prompt: this is no departure from a rule or a precedent.
   - The 16% background share in the network's traffic (DiB Sect. 3.1: the 102 services cover 84%) is a selection
     its setting does not share. Under USE-8's selection-bias paragraph (Lennart, 2026-10-27) that makes the fit
     approximate, as declared, with the selection named. Consistent.

-----------------------------------------------------------------------------------------------------------------------
3. Prediction point at flow export with whole-flow statistics (USE-3, LEAK-37)
   Status: consistent with tls_os_fingerprinting_masaryk_1m (export at the connection's end or after 5 minutes;
   duration and flow fields as inputs) and with ugr16_isp_netflow_intrusion_1m ("when the border router exports a
   finished flow record"). TMA's own FLOWSTATS are the same columns.
   Not a precedent question, but a USE-3 wording mismatch the other two definitions do not have: task_summary.use_case
   says "for quality-of-service priorities", a decision taken inline within the first packets, before export (the
   column auditor and the domain practitioner raise it too). Name the moment ("on the exported flow record") or drop
   QoS from use_case.

-----------------------------------------------------------------------------------------------------------------------
4. 4-day windows instead of the paper's weekly periods (SPLIT-14 Must over SPLIT-19 Should)
   Status: consistent. A higher-ranked Must decides, so no exception record is needed.
   - tls_os_fingerprinting_masaryk_1m: half-days instead of the paper's "train day 1, test days 2-5", the widest length
     that keeps three windows above the floor. ugr16_isp_netflow_intrusion_1m: 5-day windows. Cesnet: 4 days (59.7,
     69.4 and 87.8% train shares on all 140M service flows; 5 days would leave the oldest at 47.3%). The same rule
     applied the same way.
   - The paper's design also trains one model for three test periods, which SPLIT-14 calls one evaluation, not three.
     So SPLIT-19 yields on two counts.
   - The SPLIT-14 amendment of 2026-11-08 (wisconsin: one older window may train on at least 40% when two windows are
     above the floor) does not open weekly windows. Weekly gives one window above the floor (the week of 14 November
     is at 49.2%, the week of 7 November at 21.4%). Checked, not applicable.
   - Register flag amendment_due SPLIT-14 (five exceptions): this dataset adds none.

-----------------------------------------------------------------------------------------------------------------------
5. The fixed 1-in-20 hash sample before the split
   Status: departs from the stated repository protocol, with a reason (size). It is the fourth case of the same kind
   in this batch, so an amendment of definitions.md is due.
   - The protocol (knowledge-data-foundry definitions.md, "Larger than the row budget"): "Temporal data: the frame is
     not sampled. The windows (at least 3) are built on the full data, then sample_temporal_splits keeps ...".
   - Cesnet samples the release before the split: 1 in 20 by the SplitMix64 hash of the flow's ID, 7.66M of 153M
     flows (version_comment). The reason given: one pass over a 21 GB zip (89 GB unpacked), peak 19.3 GB. The
     safeguards: the window table is built from counts of all flows (flow_counts.parquet), the key does not depend on
     the label, no class share changes in expectation, and every window and train side stays above its budget (684k
     to 1.29M per test window against 500k; 4.19M to 6.17M per train side against 1M). Given those, the draws match
     what a direct draw from all flows would give in distribution.
   - The same kind in this batch: ugr16_isp_netflow_intrusion_1m (1-in-20 hash of the row position, mail flows only),
     sorel_20m_malicious_pe_1m (a sixteenth by SHA-256 prefix), data_fusion_2026_guardian_1m (a uniform random tenth
     "so the frame fits in memory", still TODO(verify)). None is reviewed by a curator. The data_fusion case uses no
     fixed hash, so it is weaker than the others.

   Reflection prompt (draft, cross-dataset: an amendment, not a per-dataset issue):

   ### Should a temporal `_1m` version be allowed to sample its raw rows by a fixed, label-free hash before the split, as four definitions of this batch do?

   **Problem:**
   - definitions.md says a temporal version's frame is not sampled. cesnet_quic22 (1/20), ugr16 (1/20), sorel_20m
     (1/16) and data_fusion_2026_guardian (1/10, random) sample before the split because the full release does not fit
     in memory.
   - Under conditions it changes nothing in distribution: the key does not depend on the label or the time, the
     windows are cut on counts of all rows, and every side stays above its budget. Without them it can shift windows
     or thin rare classes.
   - Four cases of one reason, unreviewed (principles.md: the third exception of the same kind calls for an
     amendment).

   | Option | Pro | Con |
   |---|---|---|
   | (a) amend definitions.md: a pre-split sample is allowed for a release too large to hold, by a fixed hash of a label-free unique key, with the windows cut on the full counts and every side above its budget, stated in version_comment | records what four definitions do; the conditions are checkable | one more protocol path to maintain |
   | (b) keep the rule; each case is an exception with its reason | no protocol change | four exceptions with the same reason, the case the amendment rule is for |
   | (c) require the full-frame path (stream all rows, sample in the split) | one protocol for all | out of reach for 153M x 133 or larger releases on the current memory budget |

   Recommendation: (a), with data_fusion_2026_guardian brought to a fixed hash, or noted as the case without one.

   Footnotes: definitions.md "Larger than the row budget"; principles.md "Exceptions and amendments"; SPLIT-14,
   TP-8.

-----------------------------------------------------------------------------------------------------------------------
6. Fallback log loss, unweighted, on the release's sampled class mix (MET-16; class-weighted log loss as an alternative)
   Status: consistent with the rule as written. The alternative has no rule and no precedent behind it and would
   need an amendment, not an exception.
   - MET-16 (2026-11-06, Lennart): scored unweighted unless the use case is a population estimate. The definition
     follows it and says so in the metric's reason. MET-2's Cases (emscad, taiwanese_bankruptcy_prediction: score the
     class balance the shipped rows hold) and ugr16 (unweighted although the spam share moves from 51-61% to 18-26%)
     are scored the same way. The fallback over the source's four threshold metrics follows the tension row (MET-4 to
     MET-9: gallstone_disease and ljubljana_breast_cancer to the fallback, Lennart, 2026-10-21) and
     hepatitis_c_prediction (CC 2026-10-21: no balanced accuracy the paper did not choose).
   - A class-balanced log loss (the domain practitioner's first choice) is no design weight under MET-16 and no unit
     weight under MET-17, which needs units of repeated rows. No definition in the working copy declares one (grep:
     none). The tension row says "we never invent a cost or threshold the source did not fix". The case for it does
     have a fact behind it: the source itself says the mix is an artefact and that only recall survives it (TMA
     footnote 2). Taking it would amend MET-16 or MET-17 (a per-class weight when the source sampled by class). That
     is the curator's call. If raised, raise it as an amendment question, not as an exception.

-----------------------------------------------------------------------------------------------------------------------
7. Packet sequences as plain columns (CLEAN-26 by analogy; the proposed PacketSequence special-feature kind)
   Status: consistent. The proposed kind is a deliberate amendment, the right channel.
   - CLEAN-26 covers spectra, CLEAN-24 SMILES, and the library knows those two kinds only. Shipping the positions as
     published numeric columns, without scaling or zeroing, follows CLEAN-26's "never processed in the data". It also
     matches uniform_soybean_tests_yield (weather as one column per variable and day, no special kind) and
     huesken_sirna_efficacy (CC 2026-11-04/05, Lennart: the sequence kept as descriptors, SEL-12, Revisit later).
   - A PacketSequence kind would amend CLEAN-26's scope (or add a rule) and change the library. It goes to the main
     session and the curator as a proposal, which is how CLEAN-26 itself came in (Andrej's PR #21, 2026-11-02).
     Not drift.

-----------------------------------------------------------------------------------------------------------------------
8. ppi_dir_02..30 (+1/-1) typed numeric against CLEAN-14's flag rule
   Status: departs with a stated reason ("CLEAN-26 by analogy"), but CLEAN-26 does not cover this column. A spectrum
   position is a measured quantity; a direction is a two-valued code.
   - CLEAN-14 (amended 2026-10-21, Lennart, home_credit_default_risk: "one clear way to treat 0/1 flags"; Cases:
     qsar_oral_toxicity, hiva_agnostic, qsar_tid_11 fingerprint bits categorical; 35 definitions' flags) says a
     two-valued column is categorical when its meaning makes it a yes/no flag, "a fingerprint bit" included. A
     direction is such a code by meaning (client to server, or back). The +/-1 coding does not make it a count.
   - The candidate fact that sets it apart: the direction is one channel of one sequence object whose standard
     readers (the paper's CNN, size x direction features) use the sign as a number. The release codes it +/-1 for
     that reason (DiB 2.1). Typing 29 columns categorical would split the object that the proposed PacketSequence
     kind would declare. The loss is nil either way (the column auditor calls it lossless).

   Reflection prompt (draft):

   ### Do the packet directions stay +1/-1 numbers, against CLEAN-14's rule that a two-valued code is categorical?

   **Problem:**
   - `ppi_dir_02` to `ppi_dir_30` hold only +1 (client to server), -1 and missing past the flow's length. By meaning
     each is a two-valued code, which CLEAN-14 types categorical (fingerprint bits, 2026-10-21).
   - The definition keeps them numeric "by analogy" with CLEAN-26, which covers spectra, measured quantities per
     position.
   - The sign is used as a number by the sequence models of the field (size x direction), and the release codes it
     that way.

   | Option | Pro | Con |
   |---|---|---|
   | (a) keep numeric, recorded as an exception to CLEAN-14: a direction is a channel of a packet sequence whose sign the field's models multiply with the sizes; it moves to the PacketSequence declaration when that kind exists | keeps the sequence whole; as published; serves P7's "as an expert would ship it" | an exception to a rule the curator wanted to have "one clear way" |
   | (b) treat it like the fingerprint bits: categorical | follows CLEAN-14 and its 2026-10-21 Cases | 29 categorical columns inside a numeric sequence; a sequence encoder must cast them back |
   | (c) amend CLEAN-14: positions of a declared special feature keep the source's numeric coding | settles it for every future sequence kind | waits for the PacketSequence kind |

   Recommendation: (a) now, (c) when the PacketSequence kind lands. Replace "CLEAN-26 by analogy" with the stated
   fact in curation_comments.

   Footnotes: CLEAN-14, CLEAN-26, CLEAN-24; Cases rows cleaning_features.md lines 361-362.

-----------------------------------------------------------------------------------------------------------------------
9. dst_ip as a 5,702-level category against CLEAN-14's "string for ... high-cardinality values"
   Status: consistent with the curator's reading of CLEAN-14 in the Cases.
   - Categorical precedents: zillow_prize census_tract (CC 2026-10-26, Lennart: 3,030 levels, median 40 sales, 0.2%
     of test rows unseen; the 55,601-level block dropped as a near-identifier), allstate submodel (2,379 levels),
     uk_mot make (11,191 spellings, 58 cover 99%).
   - String precedents: pricing_game_2017_french_mtpl pol_insee_code (17,794 communes, median 2 policies each, "high-
     cardinality text") and uk_mot model (54,868 values with trim words).
   - The dividing facts are rows per level, unseen levels at test time, and whether the value has text structure.
     dst_ip has 5,702 levels over 2.5M rows (about 440 per level), 99.9% of test flows go to a seen address, and an
     address has no words. That puts it with census_tract, not the communes. dst_asn (336 levels in the frame, a
     network code) is categorical by meaning, as the "codes shipped as numbers as categories" Cases row says (sberbank
     ID_metro). lt_vehicle_loan_default_prediction's pincode stays numeric (CC 2026-11-05) because its masked
     numbering kept a geographic order. ASN numbers carry no such order. Consistent.

-----------------------------------------------------------------------------------------------------------------------
10. Further point in the family (not in the prompt): QUIC_SNI dropped (LEAK-10), although tls_os keeps its SNI (USE-6)
   Status: consistent. The fact that sets it apart is written down: here the label is the SNI mapped by servicemap.csv
   (each of the 36,948 sampled names maps to one class), so the SNI is a function of the label. In tls_os the label is
   the OS from DHCP and the SNI is an input. The user agent drop matches tls_os's drop of the HTTP User-Agent OS
   fields.

-----------------------------------------------------------------------------------------------------------------------
Drift and repeated exceptions
- Drift: none found. No curator has decided USE-6 addresses, CLEAN-14 for addresses, or the network family's class
  sets both ways. The register's drift flags (SEL-16, post-outcome feature, scaling over all rows) do not involve
  this dataset.
- Repeated exceptions: the pre-split sample (point 5) is the fourth of one kind, so an amendment is due. "Paper's
  split replaced for SPLIT-14" recurs (tls_os, ugr16, cesnet), but a Must decides it, so it is no exception and needs
  no amendment.

Footnote rule IDs: USE-3, USE-5, USE-6, USE-8, USE-10, SPLIT-13, SPLIT-14, SPLIT-19, LEAK-10, LEAK-37, MET-2, MET-16,
MET-17, CLEAN-3, CLEAN-14, CLEAN-24, CLEAN-26; definitions.md "Larger than the row budget".
```

</details>

<details><summary>Advocate: cesnet_quic22_service_classification</summary>

```text
ADVOCATE OPENING BRIEF - cesnet_quic22_service_classification_1m (2026-11-09)
Position: ship as defined (102 classes, address kept, export point), with note-only changes that need no decision.

1. The task is real, large and hard, and the evidence agents found no leak. Claim auditor: no validity claim refuted;
   column auditor: no leak among the 132 features at the definition's prediction point (flow export); split auditor:
   "right with notes, nothing needs a re-split"; gamer: nothing but the whole-flow columns beats noise. Real backbone
   traffic, LightGBM 0.20 log loss vs address lookup 0.85, so neither family ground for rejection (lab traffic, too
   little headroom; ctu_13, cic_ids2017) applies. Rules: USE-3/USE-6 (Must) met; precedent checker: 7 of 10 calls follow
   precedent.

2. Server address and ASN stay (issue 1, option a). USE-6 (Must): anything known at the prediction point is a
   legitimate input; the monitor sees dst_ip/dst_asn in the clear. The domain practitioner, the actor, would use them
   ("IP lists are standard operator practice") and the paper builds an IP baseline and proposes the ensemble. The gap
   (0.51 -> 0.19; blind 0.869 -> 0.948 acc) is signal an operator has, not leakage; the lookup alone is 0.681 acc, far
   from the model. The blind reviewer's DataZoo "other fields" argument is a convention of the loader, not a rule; a
   Must outranks a source's default feature list. USE-10/SPLIT-13: 99.9% of test flows go to known servers, so the
   recurring server is the task, not a cold start. Mildest remedy: write the measured gap and CDN drift in the notes.

3. The whole-flow columns are not a leak; the use_case wording is. The definition's point is the exported record
   (column auditor; the TMA paper's own inputs are FLOWSTATS + whole-flow histograms; precedent
   tls_os_fingerprinting_masaryk_1m). The gamer's 0.04-0.05 gain is against a "first 30 packets" point the definition
   never names. Fix with no decision: drop "quality-of-service priorities" from use_case, say "on the exported flow
   record" (USE-3 Must, USE-8 Must fit wording). Rewording outranks dropping 30 columns (remedy ladder: mildest fix).

4. Dropping background flows (issue 2) keeps the source's 102-class closed-world task. USE-5 (Must) predicts what the
   actor acts on; the paper's task and benchmark are 102 classes. The 8.3% background classes are "other X" buckets,
   not services. State the closed world in USE-8 fit; 105 classes is an option for the curator, not a defect. Record
   says 105/153M: fix the record text to 102 classes / 140.47M service flows.

5. Split is sound and measured. 4-day windows meet SPLIT-14 (Must) with 59.7/69.4/87.8% train; no gap needed (at most
   0.0006% straddlers, SPLIT-10); hash sample keeps class shares (chi-square p 0.35-0.99). Notes only: holiday 17 Nov
   in the first window, first two days a capture artefact, sampling-rate shifts as drift. Training-window choice
   (gamer H1) is the participant's, not ours.

6. Metric: log loss (MET-8 Should) scores the probabilities the operator thresholds and aggregates; class-weighted log
   loss is a curator option (domain), not a required change. Unweighted on the release mix follows MET-16.

7. Small cleaning, no decision: negative IPT (61 cells) and dst_asn 65535 -> missing; fix "133 features" to 132;
   document quic_version 0xfaceb00x = Meta. ppi_dir ±1 numeric is a named, lossless CLEAN-14 departure (precedent
   checker: stated reason holds); the 1-in-20 sample of a temporal frame is the 4th case -> amendment to definitions.md
   (cross-dataset item), not a block on this dataset.
```

</details>

<details><summary>Critic: cesnet_quic22_service_classification</summary>

```text
CRITIC OPENING BRIEF - cesnet_quic22_service_classification_1m (record cesnet_quic22_service_classification), 2026-11-09

Position: ship only after the changes below. None is a ground for exclusion: the task is real backbone traffic, has
signal and headroom (log loss 0.20 vs 3.54 dummy), and every phase-A agent ends at "ship with changes/notes".

1. The use case names a moment the features do not fit (USE-3 Must, LEAK-1 Must).
   Problem: task_summary/use_case lists QoS priorities and enforcing policy, decisions taken inside the connection,
   but the prediction point is the exported flow record (idle 65 s / active 300 s) and 30 columns (bytes, packets,
   duration, end reason, the full-flow histograms) only exist then. Effect: a reader takes the score as an inline
   classifier's; at the first-30-packets point it is 0.260 not 0.220 log loss (task gamer, 0.034-0.045 per window).
   Evidence: task_gamer exploit #1; column_auditor finding 1; domain_practitioner Q1; claim_auditor P3 (rank 1).
   Remedy: reword use_case and task_summary to labelling exported flow records (reporting, accounting, SNI audit);
   drop QoS/inline enforcement. Columns stay (source's own inputs, TMA IV-A1b).

2. The server address makes much of the task a lookup, and the source's models leave it out (USE-6 Must vs
   USE-10 / SPLIT-13; precedent ugr16 drops addresses, 2_month_survival_rate keeps a source comparator out).
   Evidence: log loss 0.19-0.20 with dst_ip+dst_asn vs 0.51-0.54 without (builder); acc 0.948/macro-F1 0.868 vs
   0.869/0.654, a train-set IP->majority lookup alone 0.681 acc, 0.74% unseen IPs in test (blind reviewer); DataZoo
   lists DST_IP, DST_ASN, SRC_PORT, QUIC_VERSION as "other fields", not model inputs. USE-6 lets them in, so I do not
   ask to drop them. Remedy: curator call on issue 1 with these numbers; the notes name the precedent that sets this
   case apart (label from SNI, not address), and that under ECH/shared CDN fronts the address is a 2022 view worth
   less (domain practitioner). Document quic_version 0xfaceb00x = Meta stacks.

3. Closed world: background flows (about 16%) dropped, no "other" outcome (USE-5 Must, USE-8 Must).
   Effect: an operator always meets unknown services; the test never asks the model to reject one.
   Evidence: domain_practitioner (prefers 105 classes or an 'other' class); builder issue 2; record says 105 classes.
   Remedy: curator call on issue 2; at minimum the fit statement (USE-8) names the closed world and its share, and
   the record's 105-class/153M-row figures are corrected to the shipped 102 classes / field rows.

4. The class mix is the curators' per-service sampling, scored unweighted (MET-5/MET-6, Should).
   Evidence: release samples top services at different ratios; TMA footnote 2 says the mix does not carry to the
   network; domain practitioner would select by macro recall / class-balanced log loss.
   Remedy: a note in the metric comment; class-weighted log loss left as a named curator call, not a blocker.

5. A temporal frame sampled before the split (definitions.md "Temporal data: the frame is not sampled", Should).
   Evidence: precedent checker: fixed 1-in-20 hash sample, fourth such case in the batch. The split auditor shows
   class shares hold (chi-square p 0.35-0.99), so no harm measured. Remedy: record the departure; amendment of the
   rule is a cross-dataset item, not this dataset's blocker.

6. Split text misses two facts (SPLIT-20 Should).
   Evidence: claim_auditor/split_auditor: 31 Oct-1 Nov are a capture break (other class mix: instagram 10% vs ~4.5%),
   not a volume dip; the oldest test window holds the 17 Nov holiday and a bridge day. Remedy: notes in
   splits_comment; optionally drop 31 Oct-1 Nov (gain 0.007-0.012, task gamer H1). No re-split.

7. Small cleaning and count slips (quality only, never a reason to exclude).
   CLEAN-11: 61 negative inter-packet gaps (to -4 ms) -> missing; dst_asn 65535 -> missing (CLEAN-11 sentinel);
   CLEAN-14: ppi_dir +-1 typed numeric, record as a named exception; builder's "133 numeric features" is 132 mixed
   (column auditor). Remedy: repair in the definition.
```

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

**Judgment record**

```text
Verdict: ship after changes.
Validity: USE-6 / USE-10 hold (address kept, 3x gap on the shipped frame); USE-3 / LEAK-10 hold (export point);
  USE-5 holds, USE-8 holds once fit_reason gives the 15% closed-world share and the ECH caveat; SPLIT-10 / -14 / -15
  hold (gap reworded as a refit lag); TP-8 holds (full release keeps every service in every test day).
Value: TP-4 headroom smaller than recorded (LightGBM 0.074-0.104, not 0.20), still real (class-balanced LL 0.20-0.25,
  random forest 0.588).
Quality: CLEAN-14 departure (ppi_dir numeric) kept, never signed off; CLEAN-11 repairs hold.
Weighed: size +, source +, closed world -, one network -.
For the curator: issue 8 (accept the stratify warning), issue 9 (sign off the ppi_dir exception).
```

**Per decision**

| Decision | Ruling | What was tried |
|---|---|---|
| 1 Address and network kept (A) | stands | re-run on the shipped windows, 1M draw: 0.074-0.104 with, 0.235-0.294 without (recorded 0.19 vs 0.51-0.54); lookup 0.81-0.87; unseen address 0.17-0.29% of test flows; ugr16 set apart by its address-based labels (devil's advocate, precedent checker) |
| 2 Closed world of 102 (A) | stands | the cited 8.3% is the release after 1-in-15 background sampling; the network's share is 15% (84.2-85.1% service flows every day, `stats-*.json`, domain practitioner). Both sides keep A (the source's task, USE-5); the 15% goes into `fit_reason` (USE-8). No reasonable case for B was made: an `other` class would score a sampling artefact |
| 3 Plain log loss (A) | stands | re-run on the shipped frame: unweighted beats balanced weights on plain LL by 0.011-0.017 and on network-mix LL by 0.024-0.032, loses on class-balanced LL by 0.054-0.057; same signs and sizes as recorded |
| 4 Stratify warning not accepted (B) | **falls** | the warning fires on the target; `_check_stratify` never compares with the target; the issue found "effect: none" and recommended A; the same curator accepted it on cns_tumor_methylation (12-03/07) and sarcoma_methylation (12-09) |
| 5 Smallest size bins ship (B) | stands | non-constant (79 and 16 flows); "11 services" is 9 (claim auditor) |
| 6 Full release (C) | stands, on another reason | the recorded reason (the row budget does the rest) is weak: a uniform hash gives the 1M draw the same distribution. The test side decides: a 1-in-20 sample leaves 123k-395k flows per test day and 1.4 / 2.6 expected flows of the rarest service on 17 / 27 Nov (TP-8, devil's advocate `mix_shift.out`) |
| 7 Whole-flow columns kept (A) | stands | gain on the shipped frame 0.013-0.017 (recorded 0.034-0.045); the decision rests on the actor's export point (USE-3), not the gain's size; a smaller gain makes the choice matter less |
| H Three one-day windows, one-day gap (F) | stands | split auditor "right with notes"; 59.7 / 71.2 / 96.4% train; 261-440 training flows exported after the snapshot, none after the window start |

**Issues for the curator (ranked)**

**Issue 8. Accept the stratify warning on `service`, the target? (decision 4 falls)**

* **Problem:** `task_stratify_high_cardinality` fires because the split stratifies on `service` (102 values), which
  is the target; the check never compares the stratify column with the target, and its own hint says "usually you
  want the target column". Issue 4 recommended accepting; the 12-02 "ok, as implemented" left it open (B) with no
  fact that sets cesnet apart.
* **Effect on the task:** none; the windows are fixed by day, and stratifying only shapes the 500k draw in each test
  day so that every service stays in every window (TP-8).
* **Numbers:** rarest service per test window 15-24 flows (recorded, old sample) vs 6-18 (split auditor, shipped
  frame).
* **Consistency:** cns_tumor_methylation (accepted 12-03/07) and sarcoma_methylation (12-09) accepted the same
  warning on the target.
* **Options:** A accept, with the text "`service` is the target (102 classes); the time windows fix the splits, and
  stratifying on the service only shapes the 500k draw inside each test day, which keeps every service in every
  window"; B leave open (implemented).
* **Recommendation:** A. Separately, a tooling item for the check: skip it when `stratify_on` is the target.
* **Reflection:** a rule that misled, read literally: the `ok` mark means "as implemented", and the implemented row
  was B while the recommendation was A; the mark did not carry a reason. Under the house rule, a warning that follows
  from the chosen split is proposed for acceptance with the decision.

**Issue 9. Sign off `ppi_dir_02..30` as numeric, an exception to CLEAN-14?**

* **Problem:** the definition calls the numeric typing of the packet directions "a named exception to CLEAN-14", but
  the exception came from the AI assessment of 2026-11-09; no CC line covers it and cleaning_features.md has no cesnet
  `exception` row (precedent checker C). An exception needs the curator's sign-off.
* **Effect on the task:** small; the values are only +1 / -1 or missing (column auditor), numeric is lossless, and
  the field's sequence models multiply sizes by the sign (domain practitioner).
* **Options:** A sign off (CC line + CLEAN-14 Cases row of kind `exception`; revisit when a packet-sequence kind
  lands), implemented in the definition; B make them categories (CLEAN-14's default).
* **Recommendation:** A.

**Changes that need no decision (text fixes)**

1. Model figures (EV-8): replace the 1-in-20 / 100k figures in the Value line, the shortcut and TP-4 notes, issues
   1/3/7's evidence and the `Potential leak, kept on purpose:` note (0.260 vs 0.220) with the shipped-frame 1M
   numbers above, labelled with frame and train size.
2. LightGBM library defaults collapse (log loss 29.7-31.4, also without the address); `min_sum_hessian_in_leaf` 10 and
   `max_delta_step` 2 fix it. Replace "the untuned LightGBM diverges (23.5)" with that; flag to the benchmark
   maintainers (cross note: cns, treehouse, tcga).
3. `fit_reason` (USE-8): one QUIC flow in seven on the network belongs to no listed service (84-85% service flows
   every day, release stats); labels and test flows come from flows with a readable server name, and ECH-hidden flows
   sit behind shared CDN addresses where the address says less.
4. Splits comment (SPLIT-10, SPLIT-15, LEAK-24): the gap is a refit lag in which every training label is known before
   the window starts (not "the snapshot of a nightly refit"); two of three windows are weekend-like (17 Nov holiday,
   27 Nov Sunday); the capture end drops about 0.12% of 27 Nov's longest flows.
5. Row-budget note (decision 6): write the test-side reason; drop "no other v0.2 definition samples before its
   windows" (sorel does).
6. Counts: `_clean` 4b 61 -> 1,304 negative gaps; `psize_bin1` 11 -> 9 services; Apple 36183 not single-service on the
   full release; task summary 140.5M vs 135.9M shipped; duration overrun 133 vs 112; span starts 30 Oct 23:54; lookup
   range 0.81-0.87; 878 near-duplicate pairs without `time_first`; `duration` units (seconds); 21-service ratio drift
   (about 1.7x the network's weekday drift) in the sampling sentence.

Not issues: `dst_asn` reading back as int64 in the kits (kit-builder bug, cross note); the memory cost of a re-check
(about 450 GB; probe job killed twice), a known limit to record.

**Task gamer**

Reported after the issues were filed; nothing reopens. No format, order, copy or time artefact moves the score past
noise (about ±0.003 per window). The honest LightGBM (1M training rows, `min_child_weight=1`, `max_delta_step=1`)
scores 0.100 / 0.135 / 0.103 log loss. Every gain found trains on labelled rows outside the split's training side,
which the protocol does not allow:

| Exploit | Gain vs the honest model (r1 / r2; r0 not possible) | Maps to |
|---|---|---|
| Train on the test day's other labelled rows | 0.029 / 0.026 | fit on the training side only |
| Train on the gap day | 0.023 / 0.015; 0.006 / 0.000 against a model on the newest training rows | fit on the training side only; the gap is H |
| Neighbouring rows' labels at the same `dst_ip` | 0.009 / 0.004; worse on r0 | fit on the training side only |

- Training on the newest 10M training rows instead of a random draw gains 0.010-0.017 on every window. This is the
  participant's choice that the first round recorded under the training-side notes.
- `time_first` dropped or reduced to the hour: within noise. `dst_asn` as a number or a category: within noise.
- The codes of the `dst_ip` categories follow first appearance over all rows, test rows included. A model reading
  the codes as numbers learns how new an address is; as categories they carry nothing. Not measured.

**Agreed facts**

Every number in the tables above; no fact is disputed between advocate and critic.

**Consistency with precedent**

Decision 1 consistent (ugr16 set apart by address-based labels; masaryk by the SNI next to the address); decision 7
consistent with masaryk's export point; H consistent with SPLIT-14/-15/-19/-33; issue 8 follows cns and sarcoma;
decision 2 follows sarcoma's closed set with an approximate fit.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

Evidence (all in `reports/devils-advocate_scripts/`):

* `mix_shift.py` → `mix_shift.out` (login node, KB-sized JSON): train-side vs test-day class mix, in the release and
  on the network; what a 1-in-20 sample leaves in the one-day test windows.
* `window_models.py`, `window_models2.py` → `window_*.json/.out`, `window2_*.json/.out`, `results_table.txt`: six
  runs (16 CPUs, 110G), one per shipped window, on the
  participant kit. Per window: train = a random 1M of the train side (every flow before the one-day gap; seed 0; all
  102 services drawn, rarest 33-98 flows); test = the stored 500k of the window (`splits.parquet`, side `test`). Time
  as hour and weekday. Models: LightGBM with library defaults; "stabilised" = 200 rounds, learning rate 0.1, 63
  leaves, L2 1, `max_delta_step` 2, `min_sum_hessian_in_leaf` 10 (the earlier answer's setting, 200 not 300 rounds).
  Scores: plain log loss, class-balanced log loss (mean of per-service mean), network-mix log loss (each test flow
  weighted by its service's seen/saved ratio of that day, from `stats-*.json`), accuracy, macro recall.

**Results (the shipped frame, the benchmark's 1M train draw, the stored 500k test windows)**

| Model | 17 Nov | 22 Nov | 27 Nov | Record's figure (frame, train size) |
|---|---|---|---|---|
| LightGBM stabilised, all features: plain LL | 0.078 | 0.104 | 0.074 | 0.195 / 0.192 (1-in-20, 100k); "Value: LightGBM 0.20" |
| accuracy / macro recall | 97.5% / 93.6% | 96.6% / 93.0% | 97.6% / 94.8% | 86.1-94.4% / 60.0-81.5% |
| same, no `dst_ip`/`dst_asn` | 0.253 | 0.294 | 0.235 | 0.507 / 0.544 |
| same, first-30-packets point (no whole-flow columns, no time) | 0.092 | 0.122 | 0.087 | 0.260 vs 0.220 (gain 0.034-0.045) |
| same, balanced class weights: plain / class-balanced / network-mix LL | 0.089 / 0.198 / 0.096 | 0.121 / 0.196 / 0.128 | 0.086 / 0.142 / 0.090 | 0.108 / 0.179 / 0.113 |
| unweighted: class-balanced / network-mix LL | 0.252 / 0.072 | 0.253 / 0.096 | 0.199 / 0.066 | 0.247 / 0.087 |
| LightGBM library defaults, all features | 31.1 (acc 9.8%) | 29.7 (14.0%) | 31.4 (9.1%) | "diverges (23.5)" |
| LightGBM library defaults, no address/network | 32.6 (5.6%) | 31.2 (9.7%) | 30.7 (11.0%) | not run |
| Address lookup from the 1M draw / from the full train side | 0.822 / 0.811 | 0.861 / 0.849 | 0.866 / 0.856 | 0.84-0.88 (record), 0.83-0.86 (definition) |
| Test flows to an address unseen in the 1M draw / in the full train side | 0.29% / 0.08% | 0.18% / 0.01% | 0.17% / 0.004% | 0.004-0.10% (full side) |

**Part 1: overlooked problems**

**O1. The record's model numbers come from a frame and training size that no longer ship (quality of the evidence; Should)**

* **Problem.** Every model figure behind issues 1, 3 and 7 and the Value line was measured on the old 1-in-20 sample
  with 100k training flows and 4-day windows (decisions.md flags this only for issue 3). On the shipped frame with the
  benchmark's 1M draw, LightGBM scores 0.074-0.104 log loss (97% accuracy), not 0.20; without the address 0.235-0.294,
  not 0.51-0.54; the whole-flow columns gain 0.013-0.017, not 0.034-0.045.
* **Effect.** No decision flips (see Part 2): the address gap is still about 3x, the whole-flow gain gets smaller, and
  plain log loss still ranks like the network's mix. But the record and README overstate how far a strong model is
  from the ceiling ("headroom: LightGBM 0.20") and overstate the cost of option B on issue 7 by about 2.5x. Headroom
  remains: random forest 0.588 and linear 0.657 (task probe), class-balanced LL 0.20-0.25 for the best model.
* **Options.** A: replace the figures in the curation notes, the Value line and the issue texts with the 1M numbers
  above (pro: claims on the shipped data; con: a text pass). B: leave them, marked "earlier frame, 100k" (pro: no work;
  con: a reader takes 0.20 as the benchmark's level).
* **Recommendation:** A.
* **Reflection:** evidence missing. The frame changed on 2026-12-02 (full release, one-day windows) after the
  experiments; only issue 3 carries a staleness note. Rule: the house rule that page and record facts are counted on
  the shipped data. A re-run on the new frame was due when the frame changed.

**O2. LightGBM with library defaults collapses on this task, with or without the address (value; question nobody asked)**

* **Problem.** The notes record "the untuned LightGBM diverges (23.5)" as a fact; nobody asked why or whether a column
  causes it. Measured: library defaults give log loss 29.7-31.4 and 9-14% accuracy; without `dst_ip`/`dst_asn` the
  same (30.7-32.6, 6-11%). A hessian floor and a leaf-output clamp fix it (0.074-0.104).
* **Effect.** Not a data defect: no column causes it (the address, the 19k-level category, is ruled out). It is the
  learner's multiclass instability on 102 classes with rare ones. But a benchmark run whose GBM configurations lack
  such a floor will score garbage here, so the dataset can rank numerical stability rather than modelling.
* **Options.** A: a sentence in the notes (the default collapses; with `min_sum_hessian_in_leaf` 10 and
  `max_delta_step` 2 it trains; not caused by the address), for the benchmark maintainers to check their configs.
  B: nothing.
* **Recommendation:** A (information, no data change).
* **Reflection:** a question nobody asked. The probe output was read as "model diverges" and moved past.

**Gaps looked at and found sound**

* Address on the 1M draw: the "99.9% seen" fact was counted against the full train side; against the benchmark's 1M
  draw 0.17-0.29% of test flows meet an unseen address, and a lookup built from 1M scores within 0.01 of one built
  from the full side. Decision 1's facts carry over to what the model sees.
* Label shift from the per-service sampling (the domain practitioner's 21 services with changing ratios): the excess
  cross-entropy of the train-side mix on the test day is 0.057 / 0.007 / 0.037 nats in the release against 0.032 /
  0.004 / 0.022 on the network; re-sampling the train side at the test day's ratios changes it by at most 0.005. The
  ratio changes add almost nothing; the softened mix amplifies the real weekday drift by about 1.7x. Small; a note at most.
* No leak beyond the disclosed ones (column auditor, claim auditor; I found nothing to add).

**Part 2: the decisions**

| # | Decision (who, when) | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| 3 | Plain log loss, not class-weighted (Andrej, 12-02; signed off 12-03) | the mix is a sampling artefact; the source judges by macro recall; class weights win the class-balanced score | stabilised LightGBM unweighted vs balanced weights on the shipped windows, 1M train | unweighted minus balanced: plain -0.012 / network-mix -0.026 / class-balanced +0.068 (recorded) vs -0.011 to -0.017 / -0.024 to -0.032 / +0.054 to +0.057 (mine) | **stands** | MET-5, MET-16 |
| 7 | Whole-flow columns kept at the export point (Andrej, 12-02) | the source's first-named uses are inline (QoS, policy); the use case was reworded to fit the columns | first-30-packets variant on 1M | gain 0.034-0.045 (recorded, 100k) vs 0.013-0.017 (mine, 1M) | **stands** (cost of the alternative smaller than recorded) | USE-3, LEAK-10 |
| 1 | `dst_ip`, `dst_asn` stay inputs (Andrej, 12-02) | much of the score is a lookup; the source's models leave it out; ugr16 dropped addresses | no-address variant and lookup on 1M; unseen share vs 1M draw | with/without 0.19 / 0.51-0.54 (recorded) vs 0.074-0.104 / 0.235-0.294 (mine); lookup 0.84-0.88 vs 0.81-0.87; unseen 0.004-0.10% vs 0.17-0.29% (1M draw) | **stands** | USE-6, USE-10 |
| 6 | Full release, no 1-in-20 sample (Andrej, 12-02) | the 1M fit is the same from a uniform 1-in-20 sample; the full frame costs ~450 GB and killed the panel's probe job twice (OUT_OF_MEMORY at 440G) | what 1-in-20 leaves in one-day test days (`stats-*.json`) | train 76.5M-135.4M (recorded) vs a 1-in-20 test day of 123k / 395k / 139k flows, rarest service 1.4 / 14 / 2.6 expected flows, 2 services under 5 on 17 and 27 Nov (mine) | **stands**, on a reason the record does not give: one-day windows need the full release to keep the rare services in test | TP-8, the row budget |
| 2 | Closed world of 102 services (Andrej, 12-02) | USE-5: the operator meets unknown services; 15% of the network's QUIC flows are of no listed service (domain practitioner, `stats-*.json`) | none beyond the count; an open-world task was not built | "not measured", 8.3% of the release (recorded) vs 84.2-85.1% service flows per day on the network | **stands** (the source's task, the fit names the gap); the fit text should give the 15% | USE-5, USE-8 |
| 4 | Stratify warning left unaccepted (Andrej, 12-02) | the warning fires on the target itself, which its own hint recommends ("usually you want the target column"); the same curator accepted it on cns_tumor (12-03/12-07) and sarcoma (12-09) | read `bundle.py`: the check counts distinct values and never compares with `target` | — | **falls** | definitions.md "Bundle checks"; consistent judgement |
| 5 | Smallest size bins ship (Andrej, 12-02) | 95 non-zero cells in 140M flows; noise columns | none needed | 16 / 79 flows (holds); "11 services" is 9 (claim auditor) | **stands** | CLEAN-5 |
| H | Three one-day windows, 17/22/27 Nov, one-day gap (Andrej, 12-02/03) | the gap is called a nightly snapshot but training labels are not bounded by it (precedent checker: 261-440 flows); three of twelve candidate days | class-mix shift per window (above); per-window scores | train 59.7/71.2/96.4% (holds); scores vary by window (22 Nov hardest: 0.104 vs 0.074-0.078) | **stands**; the snapshot wording is the precedent checker's point | SPLIT-10, -14, -15 |

**Decision 4 (falls): the stratify warning**

* **Case.** `task_stratify_high_cardinality` warns that a 102-value stratification column makes near-deterministic
  splits and "usually you want the target column". The column is the target (`stratify_on='service'`, target
  `service`); the check (`bundle.py`, `_check_stratify`) never compares the two, so it fires on exactly the setting it
  recommends. Leaving a known false positive open is inconsistent with the same curator's acceptance on
  cns_tumor_methylation_classification and sarcoma_methylation_classification a week later.
* **Options.** A: accept with "service is the target (102 classes); stratified on purpose so every one-day test window
  keeps all services (TP-8)" (pro: matches the two later acceptances; con: none). B: keep it open (the 12-02 call; con:
  no fact sets the case apart). C: fix the check to skip `stratify_on == target` (pro: removes the false positive for
  every many-class dataset; con: a code change outside this dataset, its own PR).
* **Recommendation:** A now; C as a separate tooling item.
* **Reflection:** a weighing call with no reason recorded ("ok, as implemented B"), taken before the two precedents;
  the check's hint misled no one but was not read against the target.

**Decision 6 (stands, with a different reason)**

The record rests the full release on the row budget's rule (train sides keep every earlier row). That reason alone is
weak: the benchmark fits on a random 1M, which a uniform 1-in-20 hash gives with the same distribution. The decisive
fact is the test side: one-day windows from a 1-in-20 sample would hold 123k-395k flows and about 1.4 and 2.6
bitdefender-nimbus flows on 17 and 27 November. Suggest writing that reason into the notes. The cost is real: the
prepared probe job was killed twice for memory at 440G, so the frame's size limits review.

**Ranked summary**

1. O1: model figures predate the shipped frame; at the benchmark's 1M: 0.074-0.104 LL (not 0.20), 0.235-0.294 without the address (not 0.51-0.54), whole-flow gain 0.013-0.017 (not 0.034-0.045). Text only.
2. Decision 4 falls: the stratify warning fires on the target; accept it as on cns_tumor and sarcoma.
3. O2: LightGBM library defaults collapse (LL ~30, acc 6-14%), with or without the address; a note for the benchmark.
4. Decisions 1, 2, 3, 5, 6, 7, H stand; 6 on the test-side reason (1-in-20 days keep 1-3 flows of the rarest service).

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Position: ship after text fixes.** Six of the seven decisions hold on the frame that now ships, several more
strongly than recorded. I concede decision 4 (the stratify warning) and the stale model figures.

**Opening brief**

**1. The server's address and network stay inputs (issue 1). Holds, and the margin holds on the shipped frame.**

* **Evidence.** The devil's advocate re-ran it on the shipped windows with the benchmark's 1M draw. LightGBM scores
  0.074 / 0.104 / 0.074 log loss with the address and 0.253 / 0.294 / 0.235 without it. That is still about a 3x gap,
  as recorded (0.19 against 0.51-0.54 on the old frame). A lookup of the address alone scores 0.81-0.87, so the model
  adds a lot beyond the lookup. The blind reviewer, without our notes, finds the same: about 10 points of accuracy over
  an IP lookup, and it kept both columns. 0.17-0.29% of test flows meet an address unseen in the 1M draw. The column
  auditor finds no leak. The domain practitioner confirms the operator holds the address and the ASN at export.
* **Rule.** USE-6 (Must): what is known at the prediction point is an input. USE-10 (Must): the use case predicts for
  known servers. The source left the address out to study the encrypted features on their own, which is an analysis
  choice and not a use-case constraint.
* **Against the objection.** The ugr16 precedent dropped addresses because its labels were assigned on the addresses.
  Here they come from the SNI (precedent checker: consistent, the Cases row sets the two apart). masaryk drops `dst_ip`
  because there the address adds nothing next to the SNI and belongs to a peer, not to the predicted server.
  The domain practitioner's point on ECH is that hidden flows sit behind shared CDN addresses. That is a fit statement
  for `fit_reason` (USE-8, mildest remedy), not a reason to drop an input (USE-12: a weak spot in the features is no
  reason to change a real task).

**2. Plain log loss on the release's mix (issue 3). Holds, reproduced on the new frame.**

* **Evidence.** The recorded experiment predates the full release, so the devil's advocate re-ran it on the shipped
  windows (`devils-advocate.md`, results table). Unweighted training still beats balanced class weights on plain log
  loss (by 0.011-0.017) and on the network-mix log loss (by 0.024-0.032). It loses only on the class-balanced score
  (by 0.054-0.057). These are the same signs and sizes as recorded (-0.012 / -0.026 / +0.068). So plain log loss ranks
  models the way the network's own mix would. The domain practitioner, acting as the operator, would pick plain log
  loss: he sums probabilities into volumes and needs calibrated per-flow probabilities (MET-8).
* **Rule.** MET-5 (Should): the paper reports four metrics side by side, so the fallback applies. MET-16 (Should): the
  score is unweighted, since a design weight applies only to a population estimate, which this task is not. MET-6:
  accuracy, macro F1 and macro recall need a threshold the source does not fix.
* **Against the objection.** The blind reviewer prefers macro recall because of the paper's footnote 2. The footnote
  explains why recall is not affected by sampling. It does not choose recall as the criterion (MET-5), and a
  hard-label metric fails MET-6/MET-8. The class-balanced log loss can sit in the notes as information.

**3. The whole-flow columns stay at the export point (issue 7). Holds, and the alternative now costs less than recorded.**

* **Evidence.** The column auditor finds every shipped column held by the monitor at export, with no leak. The domain
  practitioner, as operator, holds them all at export (idle 65 s / active 5 min). On the shipped frame the whole-flow
  columns gain 0.013-0.017 log loss (devil's advocate; recorded: 0.034-0.045). The source's own LightGBM reads the same
  FLOWSTATS. The precedent masaryk has the same export point and keeps its duration (precedent checker: consistent).
* **Rule.** USE-3 (Must): the prediction point is the exported flow record. LEAK-10 (Must): a feature holds only what
  existed then, and these columns did.
* **Against the objection.** The source names inline uses (QoS) first. But the export point is the actor's real
  decision point for labelling and accounting. The register's LEAK-10 "exclude" cases are about columns that may
  postdate their prediction point, which these do not. The smaller gain makes the choice matter less either way. It is
  not a reason to change it. The 12-01 writing rule adds a `**Trade-off:**` line to the issue format. That is text
  for the notes, not a change to the decision.

**4. Three one-day windows, 17 / 22 / 27 Nov, after a one-day gap (H). Holds; I concede two wording points.**

* **Evidence.** Split auditor: "right with notes". The tree reaches L-ORDER.windows. Train shares are 59.7 / 71.2 /
  96.4%, above the 50% floor. The gap (one day) is far longer than the export delay of about 6 minutes. The newest
  day is a window and is complete except for its last minutes. The precedent checker finds the design consistent with
  SPLIT-14, -15, -19 and -33.
* **Rule.** SPLIT-14 (Must): at least 3 windows above the floor. SPLIT-15 (Must for the newest window, Should for the
  others): the newest day is tested, and the other days are picked for diversity (a holiday and a working day), not
  for their scores. SPLIT-10 (Must): train as deployed.
* **Concessions (text only).** (a) "Snapshot of a nightly refit" claims a label bound that the definition does not
  apply. 261-440 training flows were exported after the snapshot but before the window start, which is 2-5 flows
  after the 1M draw. Mildest remedy: the precedent checker's option (a), rewording the gap as a refit lag in which
  every label is known before the window starts. (b) Two of the three windows are weekend-like, and the end of
  capture drops about 0.12% of 27 Nov's longest flows (LEAK-24, split auditor). Disclose both in the splits comment.
  Neither changes a window.

**5. The full release, no 1-in-20 sample (issue 6). Holds, on a stronger reason than the one recorded.**

* **Evidence.** The devil's advocate counted what a 1-in-20 sample would leave in the one-day test windows: 123k-395k
  flows per day, with about 1.4 and 2.6 expected flows of the rarest service on 17 and 27 Nov, and 2 services under 5
  flows. The full release keeps every service in every 500k test window (the issue 4 text gives 15-24 test flows of
  the rarest).
* **Rule.** TP-8 (Must): a short class is a question about that class, and a test window with 1-3 of its flows cannot
  answer it. The row budget's rule (train sides keep every earlier row; the benchmark draws its 1M at fit time) is
  met without a departure.
* **Against the objection.** The cost (a build of about 450 GB; the panel's probe job ran out of memory twice) is an
  engineering cost and outranks no rule. sorel samples 1 in 16 before its split, but that is sorel's departure, to
  be judged in sorel's debate (cross notes). It is not a reason to reopen this one. Remedy: write the test-side
  reason into the notes.

**6. Closed world of 102 services (issue 2) and the smallest size bins (issue 5). Both hold.**

* **Closed world.** The source's task is the 102 services (TMA Table I), and the blind reviewer's own reading is the
  same. The fit is declared approximate and names the closed world. Precedent: sarcoma's closed set with an
  approximate fit (precedent checker). The only new fact is the size of the gap: 15% of the network's QUIC flows
  belong to no listed service on every one of the 28 days (domain practitioner, `stats-*.json`). Mildest remedy: put
  that number into `fit_reason` (domain practitioner option A). Adding an `other` class would bring back a 1-in-15
  sampled share, a design artefact, and depart from the source. Rules: USE-5 and USE-8 (Must): the fit states the gap,
  and the actor acts on the listed services.
* **Size bins.** The columns are not constant (79 and 16 non-zero flows), so CLEAN-5 (Should) does not drop them.
  Fix the text "11 services" to 9 (claim auditor).

**7. What I concede, each with the mildest remedy that keeps the dataset**

* **Decision 4 falls.** The warning fires on the target itself, and the check never compares the stratify column with
  the target (`bundle.py`). The issue's own text found "Effect on the task: none" and recommended accepting. The same
  curator accepted the same warning on cns_tumor (12-03/12-07) and sarcoma (12-09). Rule: definitions.md "Bundle
  checks" and principles.md "Consistent judgement". Remedy: accept the warning with the reason that the windows are
  fixed by day, and stratifying on the 102 services only shapes the 500k draw so that every service stays in every
  window (TP-8). Separately, a tooling fix: skip the warning when `stratify_on == target`.
* **Stale model figures (devil's advocate O1).** "LightGBM 0.20" in the Value line and the issue figures come from
  the 1-in-20 sample with 100k training flows. Replace them with the shipped-frame numbers (0.074-0.104; without the
  address 0.235-0.294; whole-flow gain 0.013-0.017). No decision flips.
* **The `ppi_dir` numeric typing** needs a CC line and a CLEAN-14 exception row in the Cases table (precedent checker
  C, option a). The fact behind it holds: the field multiplies sizes by the +1/-1 sign, and the domain practitioner
  confirms this.
* **Notes for the record.** The LightGBM library defaults collapse (log loss ~30) with or without the address
  (devil's advocate O2, blind reviewer). This comes from the learner, not the data, and is a note for the benchmark
  maintainers. The text fixes from the claim and column auditors: the 30 Oct start, 1,304 negative gaps rather than
  61, units for `duration`, the 878 near-duplicate pairs once `time_first` is left out, and the lookup range
  0.83-0.86 against 0.84-0.88.
* **Not the dataset's problem.** `dst_asn` lost its category dtype in the kit parquet, a kit-builder bug. The
  container restores the categories. The blind reviewer was told and treated `dst_asn` as categorical.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Position: ship after changes.** No Must fails beyond repair, no leak, and I do not ask to exclude. One past decision
falls (4), one stands on a reason the record does not give (6), the fit statement leaves out the size of its main gap,
and the figures behind three decisions describe a frame that no longer ships.

**Opening brief (most fundamental first)**

**1. The fit names the closed world but not its size, nor the population the labels come from (USE-8 Must; USE-5)**

* **Problem.** `fit_reason` says flows of other services "are left out". On the network, 84.2%-85.1% of QUIC flows on
  every one of the 28 days belong to a listed service (release `stats-*.json`, 1.128 of 1.330 billion; domain
  practitioner `stats.py`), so a deployed labeller forces about one flow in seven into a wrong class. Issue 2 was
  decided on "effect: not measured" and "8.3% of the release"; the 8.3% is the release after 1-in-15 sampling of the
  background, not what the operator meets. Second gap: labels and test flows are flows whose server name was readable;
  the flows the use case targets (SNI hidden, e.g. ECH behind a shared CDN front) sit where the address says least,
  while here 15,484 of 19,046 addresses serve one service and the address alone gives macro AUC 0.982 (domain
  practitioner, gap 2). Third: the class mix is sampled with ratios that themselves move day to day (21 of 102
  services, e.g. discord 4.0 to 6.0), which amplifies the real weekday drift about 1.7x, small in size (excess
  cross-entropy 0.057/0.007/0.037 nats release vs 0.032/0.004/0.022 network; devil's advocate `mix_shift.out`).
* **Effect.** A reader takes the score for a labeller's error on the network; it is the error on the known-service,
  SNI-readable 85%, with the address at its most informative.
* **Remedy (mildest).** Keep decision 2 (the source's 102-class task, USE-5); add to `fit_reason`: "one QUIC flow in
  seven on the network belongs to no listed service (84-85% service flows every day, release stats)" and "labels and
  test flows come from flows with a readable server name; flows hidden by ECH sit behind shared CDN addresses, where
  the address says less"; add the 21-service ratio fact to the splits comment's sampling-drift sentence. If the second
  curator, seeing 15% instead of 8.3%, wants the open world tested, option B (an `other` class) is the row to reopen;
  I do not press it, since the background mix is itself a 1-in-15 sampling artefact.

**2. The splits comment states three things the data does not bear out (SPLIT-10 Must; SPLIT-15; LEAK-24)**

* **Snapshot wording (SPLIT-10).** The comment calls the one-day gap "the snapshot of a nightly refit". SPLIT-10: a
  snapshot gap bounds the labels by the end of training (`label_known_by="train_end"`; meituan, fugaku). The
  definition filters only on `time_first`: 261/382/440 training flows (27/22/17 Nov) start before the snapshot and are
  exported after it (precedent checker); none reaches the window start (split auditor: latest train
  export 00:04:42-00:04:59 on the gap day). Remedy: reword the gap as a refit lag, with every training label known
  before the window starts (precedent checker option a). No data change.
* **Newest window truncated at capture end (LEAK-24, minor).** The capture ends on export time: 27 Nov 23:50-24:00
  holds 24,404 flows vs 27,730-27,940 on earlier Sundays (-12%), long flows missing; about 3,400 flows, 0.12% of the
  day, ~600 of the stored 500k (split auditor note 1). Remedy: one sentence in the splits comment.
* **Two of three windows are weekend-like (SPLIT-15).** 17 Nov's mix is a Sunday's (TV distance 0.13 to the previous
  Thursday; YouTube 6.35%), so the mean weights weekend-like traffic 2/3 against 15.5% of the release (split auditor
  note 2). The choice follows SPLIT-15 (holidays are periods to test); the weighting is unstated. Remedy: a sentence.

**3. Decision 4 (stratify warning left unaccepted) falls (definitions.md "Bundle checks"; principles.md "Consistent judgement", cases 2 and 3)**

* **Evidence.** `task_stratify_high_cardinality` fires on `stratify_on='service'`, which is the target; the check
  (`bundle.py`, `_check_stratify`) never compares the column with the target, and its own hint says "usually you want
  the target column" (devil's advocate). The same curator accepted the same warning on cns_tumor_methylation
  (2026-12-03/07) and sarcoma_methylation (2026-12-09) (precedent checker). The 12-02 "ok, as implemented B" gives no
  fact that sets cesnet apart; the AI's own recommendation then was A. definitions.md: a warning that is correct for
  the dataset goes into `accepted_check_warnings` with its reason.
* **Remedy.** Accept with: "service is the target (102 classes); the time windows fix the splits, and stratifying on
  the service only shapes the 500k draw inside each test day, which keeps every service in every window (TP-8)". The
  issue-4 text's "15-24 test flows of the rarest" is the old sample's; today it is 6-18 (split auditor). Separately, a
  tooling item: skip the check when `stratify_on` is the target.

**4. Decision 6 (full release) stands only on a reason nobody wrote (TP-8 Must; the row budget)**

* **Evidence.** The record rests C on "the common row budget and sampler do the rest". That reason is weak: the
  benchmark fits a random 1M of each train side, which a uniform 1-in-20 hash gives with the same distribution
  (issue 6's own chi-square p 0.35-0.99). The decisive fact is the test side: a 1-in-20 sample leaves one-day test
  days of 123k/395k/139k flows and 1.4 and 2.6 expected flows of the rarest service on 17 and 27 Nov, two services
  under 5 (devil's advocate, `stats-*.json`). The cost is real: about 450 GB to build; the panel's probe job was
  killed for memory twice at 440G, so task and leak claims 28-29 could not be re-checked this round (claim auditor
  item 8). The cross-dataset note shows sorel samples before its windows, contradicting issue 6's "no other v0.2
  definition samples before its windows".
* **Remedy.** Write the test-side reason into the row-budget note (one-day windows need the full release to keep
  every service in test, TP-8), drop the false "no other definition samples" claim, and record the memory cost
  as a known limit for re-checks.

**5. The model numbers behind decisions 1, 3, 7 and the Value line come from a frame that no longer ships (EV-8 Should)**

* **Evidence.** On the shipped frame, the benchmark's 1M draw and the stored 500k windows (devil's advocate, six
  runs): stabilised LightGBM 0.078/0.104/0.074 log loss, 96.6-97.6% accuracy, not "0.20"/"0.195/0.192"; without
  the address 0.235-0.294, not 0.507-0.544; first-30-packets 0.092/0.122/0.087, a gain of 0.013-0.017 for the
  whole-flow columns, not 0.034-0.045 (issue 7's option B was priced 2.5x too high). Issue 3's experiment was flagged
  stale in decisions.md only; re-run, the ordering holds (unweighted minus balanced: plain -0.011 to -0.017,
  network-mix -0.024 to -0.032, class-balanced +0.054 to +0.057). No decision flips on these, but issue 7 is a
  weighing call whose cost the curator saw inflated.
* **Remedy.** Replace the figures in the shortcut note, the TP-4 note, the Value line and issues 1/3/7's evidence with
  the 1M numbers, labelled with frame and train size. Same pass, the stale counts: `_clean` 4b "61 cells" -> 1,304;
  `psize_bin1` "11 services" -> 9; Apple 36183 "single service" is false on the full release (7 of 1.6M other);
  task_summary "all 140.5M flows" vs 135.9M shipped; duration-overrun 133 vs 112; span starts 30 Oct 23:54 (1,799
  flows); lookup 0.84-0.88 (Cases row) vs 0.83-0.86 (definition) vs 0.81-0.87 measured; "no exact copies" holds only
  with `time_first` (878 pairs without it, 35 with different services); units of `duration`/`ppi_duration` (seconds)
  unstated. (claim auditor, column auditor, precedent checker.)

**6. LightGBM with library defaults collapses here, and the notes read it as a data fact (evidence.md "probe flags", force_2020; EV-3)**

* **Evidence.** Library-default LightGBM: log loss 29.7-31.4, accuracy 9-14%; without the address the same
  (30.7-32.6) (devil's advocate). With `min_sum_hessian_in_leaf` 10 and `max_delta_step` 2: 0.074-0.104. The blind
  reviewer hit the same (lr 0.1, 63 leaves: ~6% accuracy) without our notes. The notes' "the untuned LightGBM diverges
  (23.5), as on every frame so far" and the leak-probe line "the all-features fit diverges like the untuned LightGBM
  (0.508)" report the learner, not the data; evidence.md (force_2020) says a diverged probe model is no reading of the
  data.
* **Effect.** A benchmark whose GBM configurations lack a hessian floor ranks numerical stability on this dataset,
  not modelling; it is also a cross-dataset concern for the other many-class sets (cns, treehouse, tcga).
* **Remedy.** A note: the default diverges on 102 classes with rare ones, the address is not the cause, and the two
  settings that fix it; flag to the benchmark maintainers. No data change.

**7. `ppi_dir_02..30` kept numeric as "a named exception to CLEAN-14" without a curator's sign-off or a Cases row (CLEAN-14 Should; principles.md "Exceptions and amendments")**

* **Evidence.** The exception comes from the AI assessment of 2026-11-09; no CC line covers it and
  cleaning_features.md has no cesnet row of kind `exception` (precedent checker C). Values are only +1/-1 or missing
  (column auditor). The fact is sound (the field's models multiply size by sign; lossless).
* **Remedy.** The curator confirms the exception and a CLEAN-14 Cases row is added (precedent checker option a).

**Not pressed**

* Decision 1 (address kept): stands on the 1M re-run (3x gap still; unseen-address share 0.17-0.29% vs the 1M draw);
  only its figures are stale (point 5). The ECH caveat goes into the fit (point 1).
* Decision 3 (plain log loss): the blind reviewer would score macro recall (TMA footnote 2), but the source names no
  criterion (MET-5), recall scores hard labels (MET-6), and plain log loss ranks like the network's mix on the re-run;
  MET-16's default holds.
* Decisions 5, 7, H: stand. The 26 Nov capture gap is already out of every split; the blind reviewer's "27 Nov ~20
  rows/h" is its 200k sample of a day cut to 500k, not a capture fault. `dst_asn` reading back as int64 in the kits is
  a kit-builder bug, not the dataset's.
* Task gamer: pending; I will take its findings into the rebuttal.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

Verdict: the definition's claims hold on the data. No validity claim is refuted. I found six small factual slips
(a stale code comment, two counts that are off, a purity claim that is false on the full release, a row description
that overstates what ships, and a start date that is one day late). The model-based claims replicate on an
independent draw.

Inputs read: `dataset.py`, `README.md`, the record's front matter and `## Comments`, `panel/claims.md`,
`panel/context.md` and `panel/check.txt` (0 errors; the 1 warning is `task_stratify_high_cardinality`). The record's
`## Review`, `decisions.md` and `debated.json` were not read. The probes produced nothing: `cq_probes` was killed
twice with exit 137, so `probes/*.log` are empty and `cq_probes2` was still pending. My own tests replace them.

**Evidence (all in `reports/claim_auditor/`)**

* `audit_full.py` → `audit_full.out`: a run (16 CPUs) that reads the whole typed release,
  `flows_all.parquet` (153,226,273 flows, 140,473,648 of them service flows). It computes counts, constants, repairs,
  address facts, unseen addresses per shipped window, and row hashes over the shipped columns (exact copies, and
  cross-split copies without `time_first`).
* `audit_models.py` → `audit_models.out`: LightGBM on the old 1-in-20 sample (`flows_sample.parquet`, 7,026,437
  service flows). For each shipped window, training is a random 150k flows before the gap and testing is a random
  100k flows of the window. Settings: 200 rounds, learning rate 0.1, 31 leaves, `max_delta_step` 2. Variants: all
  shipped features, without address and network, and without the whole-flow columns and the time. Alongside them,
  an exact-match address lookup (the paper's IP baseline).
* `flow_counts.parquet` read on the login node (144 KB): per-day counts, window and train sizes, class shares.
* `tma2023_text.txt`: the text of the TMA 2023 paper. I also read the Zenodo API for record 10728760 and v1 7409924,
  and the Data in Brief article on PMC (PMC9851865).

**Claim table**

| # | Claim (where) | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 3 | "all 140.5M flows of the release's 102 services" (task_summary.row) | shipped frame vs. service flows | **Refuted (wording)**. 140,473,648 service flows exist, but 135,926,482 ship (README n_rows). 26 Nov (2,265,310) is in no split, and 27 Nov keeps 500k of 2,781,856 | README L9/L175; flow_counts | writing |
| 3 | "31 October to 27 November 2022" | min `time_first` | Holds approximately. 1,799 service flows start on 30 Oct, 23:54-23:59 Prague time (train_start 2022-10-30 23:54:23) | flow_counts; README split table | – |
| 10, 12 | 153,226,273 flows, no ID repeats, parquet 15.9 GB | count, n_unique(ID) | Holds: 153,226,273 / 153,226,273; file is 15,927,249,948 B | audit_full.out | – |
| download | Zenodo 10728760 of 2024-02-29; zip 20,952,008,298 B, md5 2d52ad44…, same as v1 of 2022-12-07; servicemap md5 89b5080… | Zenodo API, local md5 | Holds | Zenodo API | PROV |
| 13 | 140,473,648 service flows; train sides 83.8M to 135.4M; test days 2.47M to 7.89M | counts | Holds: 83,836,541 / 100,009,968 / 135,426,482; 2,468,405 / 7,893,883 / 2,781,856 | flow_counts | – |
| 14 | 3 background classes are 8.3% of the release and sampled 1:15; kept "for open-world scenarios" (Sect. 3.1); the paper's 102 outputs | counts, article, paper App. A | Holds: 8.32%. The article says background is 1:15 (3.4) and "open-world" (3.1). Paper: `Linear(600, 102)` | flow_counts; PMC; tma txt L970 | USE-8 |
| 15 | 197,513 SNI names, each mapped to one class; user agent in 0.23% of flows | group_by | Holds: 197,513, none with more than one service; UA 0.225% | audit_full.out | LEAK-10 |
| 16 | TIME_LAST = start + DURATION within 30 µs | max deviation | Holds: 30.0 µs | audit_full.out | CLEAN-3 |
| 17 | Constants: PROTOCOL 17, DST_PORT 443, ppi_dir_01 +1, ppi_ipt_01 0 | n_unique | Holds (all are single-valued) | audit_full.out | CLEAN-5 |
| 17 | `psize_bin1` non-zero in 16 flows "(1, once 5; 11 services)"; `psize_bin1_rev` in 79 flows (1 to 3; all apple-privaterelay) | count | 16 flows and max 5 hold, but they span **9 services**, not 11. The `_rev` part holds: 79 flows, max 3, all apple-privaterelay | audit_full.out | – |
| 18 | ppi_len runs 2 to 30; 59.3% of flows have fewer than 30 packets | min/max/share | Holds: 2, 30, 59.34% | audit_full.out | – |
| 19 | "a direction's size bins sum to its packet count" | sum of psize_bin1..8 vs PACKETS, per direction | Holds: 0 mismatches either way | audit_full.out | – |
| 20 | End reasons: idle 99.5%, active 0.46%, other 0.04%; exactly one flag per flow | shares | Holds: 99.50 / 0.456 / 0.044; 0 flows break the exactly-one rule | audit_full.out | CLEAN-12 |
| 20 | QUIC versions: 0x1 90.0%, 0xfaceb002 6.6%, 0xff00001d 3.4%; 0xfaceb001 and 0xfaceb00e rare | shares | Holds: 89.97 / 6.60 / 3.42 / 0.02 / 101 flows | audit_full.out | CLEAN-14 |
| 21 | 19,046 addresses; 14.2% IPv6 carrying 3.4% of flows; 1,250 ASNs; 18.7% of addresses serve several services and carry 64.4% of flows; 15,484 serve one service | group_by | Holds: 19,046; 2,705 (14.2%); 3.45%; 1,250; 3,562 (18.7%) carrying 64.37%; 15,484 | audit_full.out | USE-6 |
| 21 | 99.9% or more of a window's flows go to an address seen before its gap (0.004% to 0.10% unseen) | first-seen day per address | Holds for the shipped days: 0.079% (17 Nov), 0.014% (22 Nov), 0.004% (27 Nov) | audit_full.out | – |
| 21, 28 | The address carries most of the score; the lookup scores about 68.5-70.3% accuracy (paper 68.68%); without the address LightGBM is much worse | replication on an independent draw (1-in-20 sample, 150k train / 100k test per window) | Holds in direction and size. All features: log loss 0.133 / 0.179 / 0.136 (17 / 22 / 27 Nov). Without address and network: 0.424 / 0.483 / 0.406. Lookup: accuracy 70.7 / 67.9 / 69.0%, log loss 0.84 to 0.90 | audit_models.out | USE-6 |
| 11, 56 | Whole-flow columns gain about 0.04 log loss (0.220 vs 0.260 at the first-30-packets point) | variant without the whole-flow columns and the time | Holds: +0.031 / +0.035 / +0.028 log loss (0.164 / 0.213 / 0.164 against 0.133 / 0.179 / 0.136) | audit_models.out | LEAK-1, USE-3 |
| 22 | The release's times are UTC; each daily file starts at 23:00 UTC of the day before (local midnight); flows peak at 9-12 UTC; Prague time is UTC+1 for every flow | per-file time range; hourly profile | Holds. Every file spans about 22:54 UTC of the day before to 22:58:5x UTC (the first minutes are flows exported after the boundary). The hourly peak is 9-11 UTC at 7.7%. The first flow is at 30 Oct 22:54 UTC, after the switch from summer time | audit_full.out; flow_counts | – |
| 24, 31 | 31 Oct and 1 Nov have about half the flows (3.3M against 7.4-7.9M); Instagram about 10% against about 4.5% | per-day counts | Holds: 3.30M and 3.27M; Instagram 9.7% and 10.4%, then 4.1-5.3% | flow_counts | SPLIT-20 |
| 25 | 1,304 flows, one cell each, with a negative inter-packet gap, minimum -153 ms | count of flows and cells | Holds: 1,304 flows, 1,304 cells, minimum -153. **The `_clean` comment step 4b says "61 cells": stale** | audit_full.out; dataset.py `_clean` 4b | CLEAN-11 |
| 25 | `dst_asn` 65535 in 30 flows | count | Holds: 30 | audit_full.out | CLEAN-11 |
| 26 | 600,867 flows (0.43%) last more than 300 s, up to 364 s | count, max | Holds: 600,867; 363.6 s | audit_full.out | – |
| 26 | 133 flows have a packet-sequence duration more than 1 ms above the flow's | PPI_DURATION (seconds, per Zenodo) > DURATION + 0.001 | **112** on the service flows, not 133 (133 may count all flows including background; not run). No flow is off if PPI_DURATION were milliseconds | audit_full.out | – |
| 27 | Every test window holds all 102 services; rarest: bitdefender-nimbus 29 of 2.47M (17 Nov), 51 of 2.78M (27 Nov), uber 287 of 7.89M (22 Nov); about 6 to 18 in the stratified 500k | per-day counts | Holds: 102 services in every window, with exactly those counts. 29 × 500k / 2.47M ≈ 5.9 | flow_counts | TP-8 |
| 27 | No exact copies over the shipped columns | row hash over the 134 shipped columns plus the target | Holds, but only because `time_first` has microseconds: 140,473,648 distinct rows. Without `time_first`: 878 duplicate pairs, 35 of them with different services. Test flows with a no-time copy in their train side: 20 / 64 / 30 (≤ 0.001%; mostly microsoft-outlook and gmail) | audit_full.out | LEAK |
| 27 | Pure values: Instagram 157.240.30.63, Spotify 35.186.224.25, 8.8.8.8 / 8.8.4.4 → dns-doh, network 36183 → apple-privaterelay | group_by | The four addresses are single-service on the full release (4.6M, 4.1M, 2.08M, 2.09M flows). **Network 36183 is not pure on the full release**: apple-privaterelay 1,598,587, dns-doh 6, youtube 1 (the claim was made on the 1-in-20 frame) | audit_full.out | – |
| 30 | 17 Nov is a Thursday public holiday; 22 Nov a Tuesday; 27 Nov a Sunday | calendar | Holds. 17 Nov is the Day of Struggle for Freedom and Democracy | – | – |
| 30 | Train shares 59.7% / 71.2% / 96.4%; a 15 Nov window would train on 49.2% | counts | Holds: 0.5968 / 0.7119 / 0.9641; 15 Nov 0.4918 | flow_counts | SPLIT-14 |
| 30, 45 | YouTube 6.7% (27 Nov), 6.4% (17 Nov), 4.8% (22 Nov); weekends 6.5-7.0%; working days from 2 Nov 4.5-5.1% | per-day shares | Holds: 6.70 / 6.35 / 4.78; weekends 6.49-6.96; working days 4.52-5.07 | flow_counts | SPLIT-15 |
| 30 | The one-day gap covers the export delay (label known at export, at most about 6 minutes after the first packet) | max duration plus the 65 s idle timeout | Holds: the longest flow lasts 363.6 s, so export is at most about 7 min after start, far less than the 1-day gap | audit_full.out | SPLIT-10 |
| 30 | The paper trains on week 1 and tests on weeks 2-4; "substantial data drift can develop within a single week" (Sect. VI); Google certificate change | paper text | Holds: Sect. IV for the protocol, Sect. VI line 722 for the quote, Sect. V-A for the certificate change | tma txt | – |
| 18 | The paper's LightGBM reads "each packet position in PSTATS as a separate feature" (Sect. IV-B) | paper text | Holds (verbatim) | tma txt L433 | – |
| 21 | The IP baseline is 68.68% (Table I); an ensemble with it is future work (Sect. VII) | paper text | Holds | tma txt L311, L818 | – |
| 14 | Unknown classes are named as a limitation (Sect. VI) | paper text | Holds ("standard closed-world classification", Sect. VI) | tma txt L780 | USE-8 |
| 33 | Metric: the paper reports four hard-label metrics with none primary (MET-5, MET-6); footnote 2 says accuracy and F1 depend on the sampling and recall does not; the data article and Zenodo name no metric | paper text; Zenodo; PMC | Holds. Table I and II report Acc, Prov. acc, F1 and Recall side by side with no criterion named, and footnote 2 is quoted correctly. Fallback log loss is computable: each test window has all 102 classes (rarest about 6 in 500k), and no scoring column is needed | tma txt L260-311 | MET-5, MET-6, MET-2 |
| 33 | Unweighted on the release's mix (MET-16); the per-service sampling is the article's Sect. 3.4 (top 5% 1:15, 35% 1:2-1:9, bottom 60% unsampled) | article | Holds as a fact. Whether to weight is a decision, not tested here | PMC | MET-16 |
| 35 | Weekly counts 32.6M / 42.6M / 33.7M / 44.1M | counts by ISO week | Holds: 32.67M (+1,959 in week 43) / 42.60M / 33.77M / 44.18M | flow_counts | – |
| 37, 56 | Passive TAPs; exporter timeouts 5 min active and 65 s idle; server addresses not anonymised; client addresses by Crypto-PAn | article | Holds | PMC | USE-6 |
| README | 134 features | 148 typed columns − 14 dropped + `flow_end_reason` − target | Holds | – | – |
| – | Implied: every feature is known at the export point | timing of each column | Holds for the export point. All the whole-flow columns exist at export; the address, network, port and QUIC version are in the clear. `time_first` is known | – | LEAK-1 |
| 28, 29 | Probe numbers (random forest 0.588, linear 0.657, class shares 3.536; untuned LightGBM diverges at 23.5; single-feature AUCs) | rerun the probes | **Untested**. Both runs of the prepared probes were killed for memory (exit 137); the third run was still pending. My LightGBM replication covers the address and whole-flow claims, not these figures | logs/cq_probes_1538157.out | TP-4 |

**Refuted and untested claims, ranked**

None touches validity: no leak, no shift in the prediction point, no split error, no metric error. Each item below
is wording or a count.

1. **The row description overstates what ships** (task_summary.row: "all 140.5M flows of the release's 102
   services"). The container holds 135,926,482 rows: 26 Nov trains no window and 27 Nov keeps 500k of 2.78M. A
   reader of the README sees "140.5M" next to `n_rows: 135926482`.
   * What it changes: the reader's picture of the frame, not the task.
   * Mildest remedy: "of the release's 140.5M flows of the 102 services, 135.9M ship: every flow up to 25 November
     and 500k of 27 November (26 November is in no split)".
2. **The `_clean` comment is stale** (step 4b: "negative inter-packet gaps (61 cells, ...)"). The data and the
   curation note both give 1,304 cells.
   * What it changes: nothing in the data.
   * Mildest remedy: change "61 cells" to "1,304 cells".
3. **One purity claim is false on the full release**: "Apple's network 36183 for `apple-privaterelay`" as a value
   held by a single service. On the full release that network also has 6 dns-doh flows and 1 youtube flow. The claim
   came from the 1-in-20 frame.
   * Mildest remedy: "almost only apple-privaterelay (7 of 1.6M flows are other services)", or drop the example.
4. **`psize_bin1` covers 9 services, not 11** (16 flows; the count and the maximum are right).
   * Mildest remedy: change "11 services" to "9 services".
5. **The packet-sequence duration overrun is 112 service flows, not 133.** It may be 133 over all flows including
   background; I did not run that.
   * Mildest remedy: recount on the task rows, or say which rows the 133 counts.
6. **The span starts on 30 October, not 31 October**: 1,799 service flows start on 30 October, 23:54-23:59 Prague
   time, as the README's own train_start shows. This is negligible.
   * Mildest remedy: none needed, or "(from the last minutes of 30 October)".
7. **"No exact copies" holds only through the microsecond start time.** Without `time_first`, 878 pairs of flows are
   identical and 35 of those pairs carry different services. 20 to 64 test flows per window have a copy in their
   train side (at most 0.001%).
   * What it changes: nothing measurable. These are tiny, common flows (Outlook, Gmail).
   * Mildest remedy: optionally add "without the start time, 878 pairs repeat (0.001%)" so the claim is not read as a
     strong one.
8. **Untested**: the task and leak probe figures (claims 28 and 29) could not be re-run here because the prepared
   probes were killed for memory.
   * Remedy: rerun them in `cq_probes2` if the panel needs those exact figures. The direction is confirmed above.

Not a claim but worth a line: the capture ends at 22:58:53 UTC on 27 November, so flows of the newest window that
started in its last few minutes and were still open at the end are missing. That is about 0.4% of the day. I did not
measure the effect and expect it to be immaterial.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Verdict: no leak and no cleaning error in the shipped columns.** Every column is something the flow monitor holds
when it exports the record, the stated prediction point. Every cleaning step checks out on the full frame. Two small
text fixes, one note to add, and one tooling note for the panel (not the dataset).

**Evidence base**

* Full frame: the participant kit's `data.parquet`. It has 135,926,482 rows and 135 columns: the shipped frame
  without 26 November, and with each test day cut to its 500k rows. A run on 16 CPUs
  ran `reports/column-auditor_scripts/audit.py`.
  It reports, for each column, the missing share, the minimum and the maximum. It also gives per-day missing shares
  and means (`reports/column-auditor_scripts/perday.parquet`), consistency checks, row order, and the raw
  negative-gap counts from `flows_all.parquet` (the 102 services, before `_clean`).
* Sample: the clean room's 200,000 random rows (seed 0). Script `reports/column-auditor_scripts/sample_checks.py`,
  output in `sample_checks.out`. It checks how the packet sequence, the histograms and the derived fields relate.
* The probe logs `panel/probes/{dtypes,leak,task}.log` were empty when I read them. `cq_probes2` was still pending on
  `cpuhighmem96`, so I answered the dtype questions by hand (below).

**Files of the release**

On Zenodo, record 10728760 has two files: `cesnet-quic22.zip` and `servicemap.csv`. Both are downloaded. The zip
holds:

* 28 daily `flows-*.csv.gz` files. `_prepare_raw_files` reads all 28 (it matches the regex and checks each header).
* A `stats-*.json` file per day and a `stats-week.json` per week: flow counts before and after the per-service
  sampling.
* `dataset-statistics/`: the version, ASN, app, category and user-agent counts, and a PDF.
* `README.md`, which is the codebook.

None of the files left out holds rows or features: they are counts and documentation. Nothing is missing.

**Column table**

The prediction point is the export of the flow record (65 s idle or the 5-minute active timeout). At that moment
the monitor holds the whole record except the decrypted handshake fields.

| column | meaning (codebook: release README.md) | known at prediction? | dtype and cleaning | verdict |
|---|---|---|---|---|
| `service` (target) | web service, mapped from the SNI by `servicemap.csv`; 102 classes after the 3 background classes leave | target | category | fine |
| `dst_ip` | server address; 18,859 in the kit frame, IPv4 and IPv6 as text | yes, clear header (USE-6) | category, no missing | fine. Stays a category of about 19k levels; CLEAN-14's "string for high-cardinality" would make it free text, which is worse for a repeated server id. Disclosed shortcut, kept by decision; no label construction |
| `dst_asn` | server's autonomous system, looked up by the exporter | yes | category (Int64 codes); 65535 becomes missing (30 raw flows, confirmed); no 0 | fine |
| `src_port` | client's UDP port (1% quantile 5,034, median 54,761) | yes | int32, numeric | fine (ranges carry the client stack; same as the precedent in `tls_os_fingerprinting_masaryk_1m`) |
| `quic_version` | version in the long header of the Initial, written in hex | yes, cleartext | category; 5 levels (`0x1` 90.1%, `0xfaceb002` 6.6%, `0xff00001d` 3.3%, `0xfaceb001`, `0xfaceb00e`) | fine |
| `time_first` | time of the first packet, UTC turned into Prague time | yes | datetime, sorted ascending over the whole frame (CLEAN-23 for a temporal task: holds) | fine. 1,799 rows fall on 30 Oct Prague time (see P3) |
| `duration` | flow duration in **seconds** (0 to 363.6) | at export, yes | float64 | fine. 0.43% above 300 s, as the record notes |
| `bytes`, `bytes_rev` | UDP payload bytes plus 28 bytes per packet (IP+UDP headers) each way; median gap to the PPI payload is exactly 28 per packet | at export | int64; no zeros | fine |
| `packets`, `packets_rev` | packets each way | at export | int32; minimum 1 | fine |
| `ppi_len` | packets in the sequence | yes | int8, 2 to 30. Equals min(30, packets+packets_rev) on every row (0 mismatches) | fine (derived, redundant) |
| `ppi_duration` | duration of the sequence in **seconds** = sum of `ppi_ipt`/1000 (100% of the sample within 2 ms) | yes | float64 | fine. The seconds unit is not written anywhere in the notes (P2) |
| `ppi_roundtrips` | number of client-to-server then server-to-client transitions in `ppi_dir` (100% match on the sample; equals ceil(direction changes/2)) | yes | int8, 0 to 15 | fine (derived, redundant) |
| `ppi_ipt_02`..`_30` (29) | gap before packet k, in ms, 0 to 64,999 (bounded by the 65 s idle timeout) | yes | float32. Missing beyond `ppi_len`; 1,304 negative cells set to missing (CLEAN-11) | fine. `_clean`'s comment says "61 cells" (P1) |
| `ppi_dir_02`..`_30` (29) | direction ±1 | yes | float32, only ±1 or missing (0 other values); missing exactly beyond `ppi_len` | fine (the CLEAN-14 exception is named) |
| `ppi_size_01`..`_30` (30) | UDP payload size of packet k | yes | float32. `ppi_size_01` is 1,200 to 1,357 on every row (the padded Initial); others 12 to 1,472 | fine |
| `psize_bin1..8`, `psize_bin1_rev..8_rev` (16) | histogram of packet sizes over the whole flow, per direction | at export | int32. Sum equals `packets` / `packets_rev` on every row (0 mismatches); on flows fully inside the PPI, binning the payload sizes reproduces the histogram (99.96% / 99.97%) | fine; same unit as `ppi_size` (payload) |
| `ipt_bin1..8`, `ipt_bin1_rev..8_rev` (16) | histogram of inter-packet gaps over the whole flow, per direction | at export | int32. Sum is `packets` − 1 or − 2 | fine |
| `flow_end_reason` | why the record ended: idle 99.50%, active 0.45%, other 0.05% | at export | category from three exclusive flags (asserted) | fine. 94% of active-timeout records last ≥ 300 s |

Columns dropped, and why they stay out: `QUIC_SNI` and `QUIC_USERAGENT` (they come from the decrypted Initial; the
SNI defines the label), `CATEGORY` (a function of the label), `ID`, `SRC_IP` (anonymised client), and `TIME_LAST`
(start plus duration). Also the constants `PROTOCOL`, `DST_PORT`, `ppi_dir_01` and `ppi_ipt_01`: in the raw 102-service
flows, `ppi_ipt_01` ≠ 0 and `ppi_dir_01` ≠ 1 occur 0 times each. All drops are correct.

**Leak and timing checks (SPLIT-32 patterns)**

* **Post-outcome values.** None. The label comes from the SNI of the connection's first packet. Every whole-flow
  column (counters, duration, histograms, end reason) exists at export, which is the stated prediction point. Their
  timing is a use-case choice, already disclosed under "Potential leak, kept on purpose" with the first-30-packets
  comparison (0.260 against 0.220). Nothing new to add.
* **Continuation records.** None. A connection cut by the active timeout would continue in a new record without an
  Initial. Every row has `ppi_size_01` ≥ 1200, the size of a padded Initial, and `ppi_dir_01` = +1. So every row is
  the first record of its connection, and no continuation record (unlabelled, or labelled from its sibling) is in the
  frame.
* **Values looked up later or fitted over the release.** `dst_asn` is the exporter's enrichment at capture time.
  Nothing is fitted over the release.
* **An id or a row order that encodes the label.** The frame is sorted by `time_first`. Two adjacent rows share their
  service 4.96% of the time, against 4.02% by chance. Inside a test window, 4.47% to 4.57% against 4.19% to 4.32% by
  chance (the per-service mean position rank varies by sd 0.055 to 0.061). That is the small clustering of concurrent
  connections from the same session in time, not a storage order. No exploitable order.
* **Columns that stop or start being recorded.** No column changes its missing share in steps. In the sequence
  columns the daily missing shares vary by up to 8 points, following the weekday/weekend cycle of `ppi_len`. Daily
  means move with the same cycle (for example `ppi_ipt_09` 11.6 to 28.7 ms, `ppi_size_02` 630 to 720). Two capture
  days differ in level (31 Oct and 1 Nov: mvfst 13% to 14% against about 6% later; IPv6 6% to 8% against about 3%),
  which the record already notes as a capture break. None of this would make `splits_feature_missing_in_test` fire.

**Problems, ranked**

No Must or Should problem. In order:

**P1. Stale code comment (text, trivial).** `_clean` step 4b says "negative inter-packet gaps (61 cells ...)". The
raw 102-service flows hold **1,304** negative cells in 1,304 flows (column auditor's full audit), which matches the
`curation_comments` repair note. The 61 is likely the count from the old 1-in-20 sample. Remedy: change the comment
to 1,304.

**P2. Units not stated for `duration` and `ppi_duration` (text, trivial).** Both are in seconds; the gaps
`ppi_ipt_*` are in milliseconds, and the notes give that unit. Remedy: add "in seconds" to the `known` field or to
the packet-sequence note. CLEAN-21 holds, since each column has one unit.

**P3. 1,799 flows start on 30 October, Prague time (note, train-only).** These rows have `time_first` before the
release's first local midnight. They are flows already running when the capture began, so they are length-biased:
mean duration 22.4 s against about 9 s, active timeout 2.3% against 0.4%. The curation note "each daily file runs
from 23:00 UTC of the day before" is true for the start of the files, not for every flow's `time_first`. They are
training history only and their effect is negligible. Mildest remedy: one clause in the "Anomaly" note. Dropping
them is not needed.

* **Option A (recommended).** Add the clause.
* **Option B.** Leave as is.

The mirror effect at the end of 27 November is too small to see: flows starting in the last minutes and outliving
the capture are missing. On that day the share of flows longer than 300 s is 0.48%, against 0.49% to 0.53% on the
other Sundays.

**Note for the panel (tooling, not the dataset)**

`dst_asn` reads back as **int64**, not as a category, from both the participant kit's and the clean room's
`data.parquet`. Their pandas metadata says categorical, but pyarrow drops the integer dictionary on the round trip.
A toy reproduces it: `pd.Series(..., dtype="Int64").astype("category").to_parquet()` reads back as float64 or
int64. The container is not affected: `restore_categories` in `curation_container.py` re-applies the categories
from `categories.json`. But the task gamer's and the blind reviewer's numbers treat the network number as numeric.
Their results that involve `dst_asn` slightly understate a categorical encoding. The same applies to any dataset
with integer-coded categories in a kit (`clean_room.py` writes `data.df.to_parquet` without the categories file).

**Scripts and outputs**

All in the column auditor's scripts folder:

* `audit.py`, `perday.parquet`
* `sample_checks.py`, `sample_checks.out`

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

Second round of PR #185, fresh panel. Read: `dataset.py`, the record's front matter and `## Comments` (not `## Review`,
not `decisions.md` / `debated.json`), `panel/check.txt`, `panel/context.md`, the participant kit's `task.md` /
`task.json`, `split_tree.md`, `splits.md` (SPLIT-10, -12, -14, -15, -32, -33).

**Verdict: right with notes.** The tree reaches the leaf the definition names, the windows, gap and floor hold on the
kit's own splits, the gap covers the label's export delay with room to spare, and the newest day is complete except for
its last minutes. Two notes, neither a defect of the split's design.

**Evidence (scripts and jobs)**

* `reports/split-auditor_scripts/counts.py` (login node, the 144 KB `flow_counts.parquet`): service flows per Prague
  day and hour, YouTube share, cumulative train share, class-mix distance (total variation) to the same weekday a week
  earlier.
* `reports/split-auditor_scripts/kit_splits.py` (16 CPUs, 60 GB peak, 40 s): the kit's
  `splits.parquet` joined to `data.parquet` (`time_first`, `duration`, `service`; all 135,926,482 rows), and
  `flows_all.parquet` (all 153.2M release flows) for the full test days and the end of capture.

**The tree (SPLIT-36)**

Record type `Dated Event Log` (one flow record per row, dated by its first packet).

* LOG.meets (use case): the operator labels flows of its own network after the data (later flows, the same servers
  and clients). Not a new place or network, not a fill-in of gaps → **Order and windows step**, time key the arrival
  date (`time_first`).
* ORDER.order: yes, recorded to the microsecond.
* ORDER.windows: yes; with one-day windows and a one-day gap, 12 candidate days (16 to 27 November) each train on at
  least half the rows.
* ORDER.small: no (a training side of 84M to 135M rows).
* Leaf **L-ORDER.windows** (`Temporal · windows on the time key`). Same as `split_leaf = "L-ORDER.windows"` and the
  shipped `temporal` declaration. No forced leaf, no exception.

Regime: known-entity stream. 99.9% or more of each window's flows go to a server address seen before the gap (the
definition's figure, consistent with the use case: the operator's own network). `Entities: Recur` (servers, clients)
is the regime here, not a reason to group: the client address is dropped and the use case does not meet new servers by
design. Collection facts (`Samples: Over Time`, `Time: Dated`, no Target tag) match the source: the label (server
name) exists with the first packet, and features and label reach the monitor together at export.

**The shipped windows (kit `splits.parquet`)**

| Fold | Test day | Test rows (of the day) | Train rows | Train share (of 140.47M) | Train `time_first` max | Latest train export (`time_first` + `duration`) | Classes in test |
|---|---|---|---|---|---|---|---|
| r0f0 | Sun 27 Nov | 500,000 (2,781,856) | 135,426,482 | 96.4% | 25 Nov 23:59:59.98 | 26 Nov 00:04:42 | 102 |
| r1f0 | Tue 22 Nov | 500,000 (7,893,883) | 100,009,968 | 71.2% | 20 Nov 23:59:59.97 | 21 Nov 00:04:50 | 102 |
| r2f0 | Thu 17 Nov (holiday) | 500,000 (2,468,405) | 83,836,541 | 59.7% | 15 Nov 23:59:59.96 | 16 Nov 00:04:59 | 102 |

* Each test day is exactly one Prague day; each train side ends at the start of the gap day (16, 21, 26 Nov); every
  kit row is in at least one split (26 Nov and the unsampled rows of 27 Nov are not in the frame, as the CHANGELOG says).
* Floor (SPLIT-14): all three above 50%; no exception needed. Least test window: 500,000 scored rows (≥ 33).
* Count (SPLIT-15): an IID split of 140M rows would get 3 splits (SPLIT-33, ≥ 250,000 units: 1 repeat of 3 folds);
  3 windows ship, each with its own training side. Target met.
* Stratification: within each test day, every service's sampling rate is the same up to rounding (17 Nov 0.195 to
  0.207, 22 Nov 0.0627 to 0.0640, 27 Nov 0.176 to 0.185): a stratified draw. Services under 33 test flows: 4, 1 and 5
  per window (rarest 6, 18, 9 flows); the definition's TP-8 note covers this.
* Newest window is the newest day (SPLIT-15 Must). The other two: a working day in the newest week and the national
  holiday of the third week; earlier weeks are blocked by the floor (15 Nov trains on 49.2%, as the definition says;
  re-computed: through 13 Nov is 0.4918 of the service flows).

**Gap and label delay (SPLIT-10, SPLIT-12)**

* Label delay measured: the longest flow lasts 363.6 s (99.99th percentile 322 s); a record leaves the monitor at most
  about 65 s after its last packet. The latest export of any training flow is 00:04:42 to 00:04:59 into the gap day,
  so with the one-day gap no training label is in flight at any window's start; the 1,783 to 3,915 flows the
  definition counts for a gapless design are real but need only a ~6-minute gap.
* So the one-day gap is mostly the refit snapshot, not the label delay: our assumption ("for example with a model
  refit every night": train during day D-1 on flows up to midnight, label day D). The source states no refit cadence
  and uses no gap (TMA 2023: train on week 1, test weeks 2-4 with one model). SPLIT-10 allows a snapshot gap.
* Options weighed (shares from `counts.py`):

| Option | Window / gap | Candidates above 50% | Train shares of 17 / 22 / 27 Nov | Test rows each | Note |
|---|---|---|---|---|---|
| A (implemented) | 1 day / 1 day | 16-27 Nov (12) | 59.7% / 71.2% / 96.4% | 500k | nightly refit with a training day |
| B | 1 day / export cut (train only on flows exported before the window, ~6 min) | 15-27 Nov (13) | 64.0% / 76.6% / 98.0% | 500k | continuous refit; the strictest label rule with nothing more |
| C | 7 days / 0 (the paper's test weeks) | only 21-27 Nov (71.2%); 14-20 Nov trains on 49.2% | n/a | 500k | fewer than 3 windows above the floor; fails SPLIT-14 without an exception |

  Recommendation: A. B changes little (one more candidate, a few points of train share) and drops the refit's
  training time; C cannot give three windows. A rests on an assumed cadence, which the splits comment already says.

**Newest period complete**

* 27 Nov holds 2,781,856 service flows, more than the earlier Sundays (2,711,636 / 2,705,675 / 2,484,914); YouTube
  6.70% against 6.90% to 6.96%; class mix distance to 20 Nov 0.020 (other Sunday pairs 0.021 to 0.023). Hour 23 holds
  186,698 flows against 188,335 to 190,300. No download or scrape cut at the day level (LEAK-24 not triggered).

**Notes (ranked)**

1. **The capture ends on export time, so the newest window's last minutes lose their longer flows (LEAK-24, minor).**
   The release's daily files are cut by when a record left the monitor: the first file holds 1,799 flows that started
   on 30 Oct 23:54 to 24:00 Prague, before the stated start (8.3% of them lasting over 65 s), and at the other end no
   27 Nov flow starts after 23:58:52.7. Flows starting 23:50 to 24:00 on 27 Nov: 24,404, against 27,730 to 27,940 on
   the three earlier Sundays (-12%), with 1.99% lasting over 65 s against 2.39% to 2.58% and the longest 320 s against
   338 to 359 s. About 3,400 flows (0.12% of the day, ~600 of the stored 500k test flows) are missing, biased to long
   flows. Measured: the shortfall; not measured: its effect on a score (it will be small). Mildest remedy: end the
   newest window at the last minute whose flows were all exported (a filter dropping 27 Nov flows that start after
   about 23:53, `time_first` + 365 s + 65 s ≤ capture end), or one sentence in the splits comment. The 1,799 early
   flows sit in training only and need at most a correction of "31 October to 27 November" (they are 30 Oct 23:54 on).
   Option A: disclose only. Option B: the filter. Recommendation: A (0.12% of one window).
2. **Two of three windows are weekend-like days.** 17 Nov's class mix is a Sunday's (distance 0.13 to the Thursday a
   week earlier, YouTube 6.35% against 4.5% to 5.1% on working days), so the mean of three windows puts 2/3 of its
   weight on weekend-like traffic, which is 15.5% of the release's service flows (Saturdays, Sundays and 17 Nov: 21.7M
   of 140.5M). SPLIT-15 names holidays as periods a deployed model must handle and asks for diverse days, so the
   choice follows the rule; the weighting is a consequence the splits comment does not state. Option A: keep, add the
   sentence. Option B: replace 17 Nov with a working day of the third week (16 Nov, a holiday eve with 6.04M flows, is
   the only Mon-Thu candidate before 21 Nov; 18 Nov is a bridge day with 3.31M). Option C: four windows, adding 16 Nov
   (trains on the flows through 14 Nov, 54.4%). Recommendation: A; this is a note, not an issue for a decision unless
   the curator wants the score to stand for the operator's flow-weighted mix.

**Checked, nothing found**

* Time column = prediction moment (USE-3): `time_first` precedes the export (the prediction point) by at most ~6 min,
  inside the one-day gap; no creation-before-launch effect.
* No input issued ahead of the time column (no forecast or quote).
* No time on risk / training weight.
* No same-session or same-day adjacency between train and test (one full day between them).
* Windows chosen without model scores (the definition cites class-mix statistics and the floor).
* The `time_first` input: the operator holds it at the export point (time-column actor test); not a split problem.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

**Verdict**

Fit **approximate** (agree with the declared fit): the flow records, the inputs and the SNI-derived labels are exactly
what an ipfixprobe-based monitor exports and how such operators build training labels, but the task is a closed world
that misses one QUIC flow in seven the monitor actually meets, and its class mix is the release's sampling, not the
network's. Ship as is; one wording addition to `fit_reason` (gap 1 below) and one to the notes (gap 3) are worth
making. Metric: **yes, mostly** (plain log loss is what I would pick; see the metric section).

**The five questions, as the operator**

1. **Inputs at the prediction point.** At export (idle 65 s / active 5 min) I hold every shipped column: the PPI
   sequence, counters, histograms, end reason, QUIC version (clear long header), ports, server address and ASN
   (ASN from my own BGP/GeoIP enrichment), start time. Nothing shipped is unavailable to me (USE-3, USE-6). What I
   would always have but is not here: the client's address/subnet (dropped, CLEAN-3; for me it is the institution
   behind the flow, a real input, but privacy and the Crypto-PAn anonymisation make dropping it reasonable), and
   the reverse-DNS / prior-SNI cache per server address, which is what the `dst_ip` lookup stands in for. The SNI
   itself I also hold for nearly every flow of 2022 (the QUIC Initial is protected only with keys derived from the
   public connection ID); the use case rightly frames the model as the fallback when SNI is hidden or untrusted.
2. **Target.** The service from SNI via the authors' domain map is what I report on; for accounting it is the
   decision I act on, not a proxy. I want a probability per service (to aggregate expected volumes per service and
   to flag low-confidence flows for audit), not just a hard class.
3. **Row and test data.** One flow record = one labelling decision: matches. Test = the next day after a nightly
   refit: realistic (operators retrain daily to weekly; the source's paper shows drift within a week). The one-day
   gap is more than the label delay (minutes), harmless.
4. **Would I use it.** Yes as a labeller for reporting; I would distrust it on flows the training never covered
   (gaps 1 and 2) and I would want its calibration checked on the network's mix before summing probabilities into
   volumes (gap 3).
5. **Metric.** See below.

**Gaps between the dataset and the real decision (ranked by how much they change the task)**

1. **Closed world: 15% of the QUIC flows the monitor sees are of no listed service.** From the release's
   `stats-*.json` (`total-services / total-received`): 84.2% to 85.1% on every one of the 28 days (1.128 of 1.330
   billion flows over the month; script `domain-practitioner_scripts/stats.py`). In deployment every one of those
   flows is forced into one of the 102 services. The record names the closed world in `fit_reason` and in the notes
   (background classes, open world as the source's limitation) but not its size. Options: **A** (recommended) keep
   the closed world (the source's task, already decided) and add the number to `fit_reason`: "one QUIC flow in seven
   on the network belongs to no listed service (release stats, every day 84-85% service flows)"; **B** add an
   `other` class from `default-background` (sampled 1 in 15 per the record, so its share would again be a design
   artefact; and it departs from the paper's 102-way task). A changes no data.
2. **The test flows are ones whose server name was readable; the flows the use case targets are not.** In Nov 2022
   practically no QUIC flow used Encrypted Client Hello. Under ECH as deployed today (Cloudflare: one shared outer
   name `cloudflare-ech.com`, on by default for free zones; Cloudflare ECH docs), the hidden flows concentrate on
   shared CDN fronts, where the server address carries far less of the service than on this data (here 15,484 of
   19,046 addresses serve one service, and the address alone is worth macro AUC 0.982). So the benchmark measures
   the classifier on the population where the address lookup is strongest. This is inherent to every SNI-labelled
   traffic dataset and no reason to change the task (USE-12; the address is a legitimate input, USE-6); it belongs in
   `fit_reason` beside the closed world: "labels and test flows come from flows with a readable server name; flows
   hidden by ECH sit behind shared CDN addresses, where the address says less".
3. **Class mix is the release's sampling; the ratios are published.** The release's README says the per-day
   `seen`/`saved` counts "can be used ... to resample the dataset back to the original service distribution". Ratios
   run from 1 (25 services kept whole) to 15 (youtube, google-play, google-ads, google-gstatic); class entropy is
   3.55 nats as shipped against 2.95 on the network (google-ads 7.1% shipped vs 13.3% seen); 21 of the 102 services
   change ratio across days (e.g. discord 4.0 to 6.0, facebook-rupload 1.9 to 2.8), which shows as drift in the
   windows (script `domain-practitioner_scripts/ratios.py`). The record notes the sampling and that the "counts
   before sampling ship with the release", but not that the ratios themselves move from day to day. Suggest adding
   the 21-service fact to the split notes' sentence on sampling drift (a note, no data change).
4. **One network, four weeks, autumn 2022.** QUIC versions (draft-29 at 3.4%, Meta's mvfst codes) and Google's
   certificate change are of their time; a model would not transfer as is. Already in `fit_reason`; fine.
5. **Client address dropped.** For an NREN the institution is a strong prior (a university's mix differs from a
   hospital's). Dropping it is correct for privacy (CLEAN-3) and is the source's choice; mention only.

**What a domain expert would change**

Nothing in the data. Two text additions (gaps 1 and 2 in `fit_reason`, gap 3 in the notes). An expert would also
expect the per-packet columns to be read as a sequence (the field uses 1D CNNs on PPI); the record already says the
library has no packet-sequence feature kind and to revisit when it lands, which is right. The directions as +1/-1
numbers match how the field encodes them (sizes multiplied by the sign).

**Does the metric score the decision?**

**Yes, mostly.** For labelling flows to report and account per service I sum probabilities into expected flow counts
and audit low-confidence flows: I need calibrated per-flow probabilities, which a strictly proper rule rewards
(MET-8); the paper reports accuracy, macro F1, macro recall and provider accuracy side by side with no criterion
(MET-5) and fixes no threshold or cost (MET-6, MET-7), so the fallback `log_loss` is correct, at the unit I act on
(a flow, MET-1). Two partial mismatches, neither worth a change on its own:
* Calibration on the release's mix is not calibration on my network's mix (gap 3). Because train and test share the
  same sampled mix the benchmark is internally consistent, and the use case is per-flow labelling, not a population
  estimate, so MET-16 says unweighted. Option B, weighting the score by each service's seen/saved ratio of the day
  (a label-dependent scoring column, never a feature), would score the network's mix and push the score towards the
  four Google services at ratio 15; I would not take it: it rewards one mix over another without changing which
  model is better calibrated per flow. Keep A.
* For volume accounting, bytes matter more than flow counts (a YouTube flow carries far more than a google-ads flow);
  a byte-weighted log loss would score that, but no source uses it and inventing one breaks MET-7's "never invent a
  cost". Mention only.

**Checks I ran**

* Release `stats-*.json`, 28 days + dataset total (login node, KB-sized JSON from the zip): service share of all
  received QUIC flows 84.2%-85.1% per day; sampling ratio 1 to 15; 25 services unsampled; 21 services with changing
  ratios; class entropy 3.551 shipped vs 2.952 seen nats (matches the probe's class-share log loss 3.536).
  Scripts: `reports/domain-practitioner_scripts/stats.py`, `ratios.py`. No model fitted (none needed).

**Sources**

* Release README in `cesnet-quic22.zip` (Zenodo 10.5281/zenodo.7409923), its `stats-*.json` files.
* `dataset.py` notes quoting the TMA 2023 paper (Luxemburk, Hynek, Čejka) and the Data in Brief 2023 article.
* [Cloudflare ECH protocol docs](https://developers.cloudflare.com/ssl/edge-certificates/ech),
  [Cloudflare: announcing Encrypted Client Hello](https://blog.cloudflare.com/announcing-encrypted-client-hello/),
  [RFC 9849 (TLS ECH)](https://datatracker.ietf.org/doc/rfc9849/notprepped/): shared outer name, default on free zones.
* Rules: USE-1, USE-3, USE-6, USE-8, USE-12, CLEAN-3, MET-1, MET-5 to MET-8, MET-16.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

Saved by the orchestrator from the agent's returned text (write blocked). Scripts baseline.py, baseline2.py; logs job_1538416.log, job_1538438.log in isolated/cesnet_quic22_service_classification/clean_room/. It read one file outside the clean room: the web-fetched copy of the public TMA 2023 paper PDF. Worked on the 200k-row sample; was told dst_asn is categorical (kit dtype fault).

**Verdict: include with changes.** Real, documented task (operator labels encrypted QUIC flows by service); CESNET2 backbone, CC BY 4.0, temporal split matches the authors' protocol. Settle: closed world, class sampling rates, dst_ip treatment.

Task: one QUIC flow, 31 Oct-27 Nov 2022; inputs = first-30-packet sizes/directions/times, flow stats, histograms, dst IP/ASN, QUIC version; label = service from SNI via fixed map (SNI absent). Source (TMA 2023): train week 1, test weeks 2-4; LightGBM / CNN ~87-88% accuracy; IP lookup ~69% (98% provider level).

**Numbers (train ISO week 44, 44k rows; test weeks 45-47, ~50k each)**

| Model | Wk45 acc | Wk46 acc | Wk47 acc | Wk45 macro-recall |
|---|---|---|---|---|
| Majority class | 0.077 | | | |
| IP lookup (most frequent service per dst_ip in train) | 0.683 | 0.684 | 0.666 | |
| RF 300 trees, flow features only | 0.764 | 0.731 | 0.722 | 0.487 |
| RF + dst_asn | 0.766 | 0.734 | 0.726 | 0.501 |
| RF + dst_asn + dst_ip codes | 0.808 | 0.778 | 0.768 | 0.554 |
| LightGBM lr 0.03, 400 rounds, flow only | 0.427 | 0.423 | 0.414 | 0.229 |
| LightGBM lr 0.1, 63 leaves | ~0.06 (diverged) | | | |

dst_asn never used as raw int64 (categorical in LightGBM, category codes in RF); dst_ip as category codes. Signal clear; model beats IP lookup by ~10 points; accuracy falls week 45→47 (authors: Google TLS certificate change). Untuned LightGBM unstable on 102 classes with tiny classes (baseline issue, not data).

**Concerns**
1. **Closed world:** full release 153M flows incl. three background classes (Google, Facebook, other; 1:15 sampled); table 135.9M rows, 102 classes. State "known services only", or keep background as a class.
2. **Class distribution set by the authors' sampling:** paper: class imbalances differ from the true distribution; recommends recall ("not affected by subsampling"). Sample: largest class 15,062 vs uber 4. Score with macro-recall or macro-F1, not accuracy or log loss.
3. **dst_ip / dst_asn inputs vs the source treating IP as a separate baseline:** both visible on the wire (no leak); dst_ip 2,072 values in 200k; 98% of test-week IPs seen in week 44; +~4 points; fails for Cloudflare-hosted (IPs changed). Keep both and say so, or drop dst_ip to match the source; store dst_asn categorical.
4. **Drift within the test period:** later windows harder; don't average windows as equal draws.
5. **Capture gap:** no rows on 2022-11-26; 11-27 starts ~20 rows/h vs ~190/h on 11-25 evening; 10-30 4 rows (start boundary).
6. **Minor:** src_port mostly noise; time_first should be split column only; ppi_ipt_01 / ppi_dir_01 absent (constant); packet columns NaN-padded; whole-flow totals known only at flow end (fits finished-flow records, not mid-flow); 37 exact duplicates in 200k ignoring time/port.

**Not checked**
Full table; window definitions (assumed ISO weeks 45-47); that the 17M missing rows are exactly the background classes; servicemap accuracy; a tuned GBDT.

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

Script: `reports/precedent-checker_scripts/snapshot_count.py` (6 s).

**Verdict**

The main decisions (address kept, closed world, plain log loss, whole-flow columns, three diverse one-day windows)
follow their precedents or name the fact that sets them apart. Two departures have no stated reason: the stratify
warning left unaccepted while the same curator accepted the same warning on two later many-class datasets, and the
CLEAN-14 exception for `ppi_dir_*` has no curator CC line and no row in the Cases table. A third is small: the gap
is called a nightly snapshot, but the definition has no `label_known_by="train_end"` bound. I measured that one: it
touches 261 to 440 training flows.

**Register flags touching the dataset**

All four are `opposite_outcomes` flags over many pairs. None is a real pair once the cases are read:

| Flag | Opposite case | Why it is no pair |
|---|---|---|
| LEAK-10 (65 keep / 4 exclude) | wild_type_attr_cardiac_amyloidosis (2026-11-26, codes written during the work-up dropped); meituan (2026-11-09, forecasts with unverified recording times) | Those columns may postdate the prediction point. cesnet's whole-flow columns exist at the export point by the use case's definition (the masaryk sibling has the same export point and keeps its duration) |
| USE-3 (24 / 3) | mic (2026-11-26, blank histories dropped), the two above | Other mechanisms (outcome-dependent blanks, timing) |
| USE-6 (25 / 1) | meituan | Same as above |
| SPLIT-13 (13 / 1) | online_shoppers (2026-11-26, retired for a session-cut record) | A recurring entity was not the question there |

**Per decision**

| # | Decision (date) | Result | Closest precedents |
|---|---|---|---|
| 1 | `dst_ip` and `dst_asn` kept as inputs (2026-12-02, issue 1) | consistent, reason stated | use_case.md Cases row USE-6/USE-10 for this dataset (set apart from ugr16, whose label was assigned on the addresses). tls_os_fingerprinting_masaryk_1m (PR #67, AI only) drops its `dst_ip`, but there the target is the client's OS, the address adds -0.002 to +0.002 log loss next to the SNI, and 79k of its 139k values are one session's peers. Here the address belongs to the predicted server. SPLIT-13: the use case predicts for known servers (99.9% seen before the gap) |
| 2 | Closed world of 102 services, background classes dropped (2026-12-02, issue 2) | consistent | sarcoma (USE-8 Cases: a closed set of confirmed types with an approximate fit). cesnet's `fit_reason` names the closed world and the fit is approximate. The source's own task scores the 102 classes (SPLIT-19/USE-5) |
| 3 | Plain log loss on the release's per-service-sampled mix (2026-12-02, issue 3; signed off 12-03) | consistent | MET-16 default: no weighting unless the task is a population estimate. A training-only design weight is a "may", and no definition with class-rate sampling declares one (only cns_tumor/sarcoma declare `used_by="training"`, for other reasons). No `Selection Bias` marker is consistent with selection.md's "No marker when: one class was oversampled … changes only the class shares" (credit_g, churn_telco_south_asia) |
| 4 | Check warning `task_stratify_high_cardinality` left unaccepted (2026-12-02, issue 4, "as implemented B") | **departs without a stated reason (drift)** | cns_tumor_methylation_classification (accepted 2026-12-03 and 2026-12-07, 74 diagnoses) and sarcoma_methylation_classification (accepted 2026-12-09, 59 diagnoses: "the centre sets fix the folds, so the stratification does not shape them"). Same curator, same check, opposite outcome a week later. No other definition has the warning. Reflection prompt A below |
| 5 | Whole-flow columns kept at the export point (2026-12-02, issue 7) | consistent | tls_os_fingerprinting_masaryk_1m: the same export point, flow duration as an input. The first-30-packets score is in the notes (0.260 vs 0.220) |
| 6 | Three one-day windows, 27/22/17 Nov, one-day gap (2026-12-02 change F; signed off 12-03) | consistent with SPLIT-14/15/33/19 | SPLIT-33: more than 250k units gives 1 x 3, so 3 windows is the target. SPLIT-15: the newest day is a window; the others are spread and picked on class-mix statistics, not on scores. SPLIT-14: all train shares are 59.7% or more. SPLIT-19: the paper's single training week shares one train side, so it is one split, and the reason is written down, as in masaryk. The gap is longer than the about-6-minute export delay: precedent ga_merchandise_store_sessions (a one-day refit gap where the label needs none) |
| 6b | The gap is framed as "the snapshot of a nightly refit", but the definition has no `label_known_on` / `label_known_by="train_end"` | **departs from SPLIT-10's letter, no reason stated; tiny** | SPLIT-10: "A gap that is a data snapshot … bounds the labels as well … (`Temporal(label_known_by="train_end")`; meituan_food_delivery_time's 21:00 snapshot)". fugaku_hpc_job_failure_1m also pairs its one-day gap with a label filter. Measured (all service flows): 261 / 382 / 440 training flows (0.0002% to 0.0005%) start before the snapshot and are exported after it (27 / 22 / 17 Nov). None is exported after the window start. Reflection prompt B below |
| 7 | `ppi_dir_02`-`ppi_dir_30` (+1/-1) kept numeric, "a named exception to CLEAN-14" (AI assessment 2026-11-09) | **departs, fact named, but no curator sign-off recorded and no Cases row** | principles.md, "Exceptions and amendments": an exception names its fact and the higher principle it serves, and goes in as a row of kind `exception` in the rule's Cases table. cleaning_features.md has no cesnet row, and no CC line covers it. Closest exception: credit_card_clients_default (codes kept on one numeric scale, fact recorded). If a curator turn in `## Review` settles it, only the Cases row is missing. Reflection prompt C below |
| 8 | `src_port` numeric, `dst_asn`/`dst_ip`/`quic_version` categorical, `flow_end_reason` merged (CLEAN-12/14) | consistent | masaryk: `src_port` numeric. zillow `census_tract`: 3,030 levels, categorical. `dst_ip` at 19,046 levels sits near CLEAN-14's "string for high-cardinality" line, but no case sets a threshold; not flagged |
| 9 | 31 Oct / 1 Nov capture break kept as training history | consistent in outcome; wording leans on a score | SPLIT-11 (expanding train side) carries the keep. The comment's "dropping them gained 0.007 to 0.012 … near noise, so they stay" reads as a history decided from a comparison over a few test windows (SPLIT-21, aeolus). Rewording suggestion only: keep the number as information and rest the keep on SPLIT-11 and the participant's choice |
| 10 | SEL-5 (a label mapped from the server name by a fixed table: the name and the category are dropped, a real task remains) | consistent | selection.md Cases row for this dataset |

Small fact drift: the USE-6/USE-10 Cases row gives the address lookup as log loss 0.84-0.88, while the definition
and README give 0.83-0.86. One of them should be aligned.

Cross note (not cesnet's departure): masaryk (PR #67, no curator split decision yet) ships half-day windows with no
gap and keeps flows still open at a cutoff. That is the same export mechanism cesnet handles with a gap. When masaryk
is reviewed, cesnet (2026-12-02/03) is its precedent.

No third exception of one kind and no amendment due.

**Reflection prompts**

**A. Accept the stratify warning, as on the two methylation datasets?**

**Problem:**
* cesnet leaves `task_stratify_high_cardinality` (102 services) unaccepted (2026-12-02, issue 4, B), and the CC line
  gives no reason.
* The same curator accepted the same warning on cns_tumor_methylation_classification (2026-12-03/12-07) and
  sarcoma_methylation_classification (2026-12-09). Sarcoma's reason: the fixed folds mean the stratification does not
  shape them.
* Here the time windows fix the splits too. The stratification only shapes the random 500k draw inside each test day
  (v2 split protocol), and every day holds all 102 services.

| Option | Pro | Con |
|---|---|---|
| (a) Accept the warning with "the windows are fixed by day; stratifying by the 102 services only shapes the 500k draw within each day, which keeps every service in every window (TP-8)" | Matches cns/sarcoma; the README lists it under "Accepted on purpose" | Needs a re-check of the definition |
| (b) Keep it unaccepted, and record the fact that sets cesnet apart from the methylation datasets | Keeps the 12-02 call | No such fact is evident |
| (c) Reopen the two methylation acceptances to match cesnet | Consistent | Undoes two later, reasoned calls |

**Recommendation:** (a).

Rules: (note 1) (note 2)

Note 1: definitions.md, "Bundle checks": a warning that is correct for the dataset goes into `accepted_check_warnings` with its reason.
Note 2: principles.md, "Consistent judgement", cases 2 and 3 (a precedent decided the other way; the same curator drifting on the same rule).

**B. Bound the training labels by the nightly snapshot the gap stands for?**

**Problem:**
* The splits comment calls the one-day gap "the snapshot of a nightly refit". SPLIT-10 then requires a training row's
  label to be known by the end of training (`label_known_by="train_end"`), as meituan_food_delivery_time and
  fugaku_hpc_job_failure_1m do.
* cesnet filters training rows only on `time_first`. 261 / 382 / 440 training flows (27 / 22 / 17 Nov windows)
  started before the snapshot and were exported after it. None reaches the window start. Source: the precedent checker's count over
  all 140.47M service flows.
* After the 1M training draw this is 2 to 5 flows per window: the score cannot move.

| Option | Pro | Con |
|---|---|---|
| (a) Reword: the gap is a refit lag (build and roll-out), and every training label is known before the window starts (SPLIT-10's `window_start` reading; ga_merchandise_store_sessions) | No data change; true to the measured facts | Drops the snapshot story the use case tells |
| (b) Declare `label_known_on` = `time_first` + `duration` (the export time) with `label_known_by="train_end"` | Follows the letter of SPLIT-10 and the meituan/fugaku precedents | Adds a non-feature column; removes 261 to 440 rows to no measurable effect |
| (c) Leave as is | No work | The comment claims a snapshot the definition does not apply |

**Recommendation:** (a): the facts say no training label arrives after the window starts, and the comment should
say that instead of a snapshot.

Rules: (note 3)

Note 3: SPLIT-10 (Must): train as deployed; a gap that is a data snapshot bounds the labels by the end of training.

**C. Record the `ppi_dir` numeric typing as the curator's exception to CLEAN-14?**

**Problem:**
* `ppi_dir_02` to `ppi_dir_30` hold only +1 / -1, a two-valued direction code. CLEAN-14 types such a code as a
  category.
* The definition calls it "a named exception to CLEAN-14": sequence models multiply the sizes by the sign, and the
  number is lossless. That fact comes from the AI assessment of 2026-11-09. No CC line covers it, and
  cleaning_features.md has no exception row for it.

| Option | Pro | Con |
|---|---|---|
| (a) Confirm the exception. The fact: a packet's direction is a sign that the field's models multiply into the size, so the number carries the meaning (serves P3, the use case's models). Add a CLEAN-14 Cases row of kind `exception` | Matches the exception process; the typing stays | One CC line and one table row |
| (b) Type them categorical, as CLEAN-14 says | The rule as written | Loses the arithmetic sign the field uses; 29 extra categorical columns |
| (c) Amend CLEAN-14: a signed direction (+1/-1) is a number | Settles future packet-sequence datasets (masaryk has no PPI; the CESNET siblings would) | A rule change for one case so far |

**Recommendation:** (a).

Rules: (note 4) (note 5)

Note 4: CLEAN-14 (Should): categorical for a fixed, finite set of values, by meaning.
Note 5: principles.md, "Exceptions and amendments": an exception names its fact and the higher principle, and goes into the rule's Cases table.

</details>
