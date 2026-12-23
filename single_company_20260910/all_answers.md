# Single-company analyst stress test: answers

Baseline agent simulations; answers retained as judged, including limitations and errors.

---

## BRAHMINFRA_01

BRAHMINFRA: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker BRAHMINFRA; latest multi-source developments within 10 March-10 September 2026; full earnings implications, no named-entity audit.
Selected skill(s): latest-update.

## BRAHMINFRA ? Latest Update | 10 September 2026

### Last earnings call: Q1FY27 | Broadcast 20 August 2026
The latest retrieved call reports consolidated revenue of ?110.79 crore, up 20.24% YoY and 17.95% QoQ, with EBITDA of ?25.15 crore and PAT of ?16.48 crore. Management is constructive on EPC execution and a growing real-estate earnings contribution, but the evidence does not establish cash conversion. [BRAHMINFRA | Q1FY27 | overall_summary / pos_theme | concall, 20 August 2026]

The five material developments supported by the retrieved disclosures are:

1. **Higher revenue and profit:** Q1FY27 PBT was ?20.11 crore and EPS ?5.68. EBITDA/revenue implies a **22.70% margin**, calculated from the disclosed consolidated figures. This provides a higher earnings base, although reported profit alone does not show cash generation. [BRAHMINFRA | Q1FY27 | pos_theme | concall, 20 August 2026]
2. **Order intake strengthens visibility:** ?429 crore of quarterly inflows took the executable order book above ?1,600 crore. Railway, road, highway-maintenance and O&M work underpin future revenue; conversion timing remains the key earnings sensitivity. [BRAHMINFRA | Q1FY27 | overall_summary | concall, 20 August 2026]
3. **Real estate becomes a more meaningful earnings engine:** the June call described rental margins near 85%, real estate at roughly 10% of revenue, and a phased open-plaza retail project expected to launch in four to five months. These are June disclosures, not Q1 segment actuals; higher rental contribution could improve consolidated profitability, but the new-project uplift remains prospective. [BRAHMINFRA | Q4FY26 | pos_theme | concall, 4 June 2026]
4. **Bidding priorities shift toward returns and collections:** the August call prioritises ROCE, receivables and cash conversion rather than order volume alone. That could improve earnings quality, but no cash-flow or receivables amount was returned to verify progress. [BRAHMINFRA | Q1FY27 | overall_summary | concall, 20 August 2026]
5. **Growth ambition still carries execution and financing constraints:** June guidance sought roughly 50% annual revenue growth over two to three years, while some projects remained in design/pre-construction. Management also expected promoter pledge release over one to two years. Neither an annual growth target nor pledge release can be classified as delivered from the August profit figures. Difficult Northeast terrain and monsoons can delay recognition and cash receipts. [BRAHMINFRA | Q4FY26 | overall_summary / neg_theme | concall, 4 June 2026]

**Positives:** earnings growth and order visibility. **Negatives:** regional execution complexity and high promoter pledging raised in the June disclosure. The retrieved theme records do not expose child_count, so evidence strength cannot be ranked by that measure; the negative themes are June evidence, not newly verified August deterioration.

### Recent news and broker coverage
No news records were returned for 10 March-10 September 2026. No recent broker reports indexed were returned by the date-filtered broker lookup. This is a retrieval gap, not proof that no news or research exists. Broker ratings, target prices and independent confirmation cannot be supplied.

### Key watchpoint / next catalyst
The June call's four-to-five-month launch expectation points to **October-November 2026** for the new retail project, a derived window rather than a confirmed event date. Watch for an actual opening, occupancy/rental receipts and EPC order conversion; these would test whether higher accounting earnings translate into recurring cash. Railway, institutional-building and flood/slope-protection awards are additional management-identified inflow opportunities. [BRAHMINFRA | Q4FY26 | pos_theme | concall, 4 June 2026; BRAHMINFRA | Q1FY27 | overall_summary | concall, 20 August 2026]

All financial facts above come from disclosures inside the requested publication window. No presentation was retrieved under this skill.

---
Skill: latest-update
Why: Single ticker BRAHMINFRA; latest multi-source developments within 10 March-10 September 2026; full earnings implications, no named-entity audit.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "latest-update"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~989 tokens
3. `get_earnings_data` `{"ticker": "BRAHMINFRA", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}`
   - intent: retrieve management evidence
   - indexes: concall-summaries, concall-themes; buckets: not exposed in response
   - returned: 9 result items / ~2,939 tokens
4. `get_news_data` `{"ticker": "BRAHMINFRA", "mode": "filter", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}`
   - intent: retrieve dated news evidence
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
5. `get_broker_data` `{"ticker": "BRAHMINFRA", "since_date": "2026-03-10"}`
   - intent: retrieve broker recommendations and estimates
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~20 tokens
Total calls: 5
Estimated cost: ~$0.05 [input ~10.5k tokens × $3/1M + output ~1.3k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 86.25/100. [Full judgment](judgments/BRAHMINFRA_01.json).

---

## BRAHMINFRA_02

BRAHMINFRA: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker BRAHMINFRA; detailed Q1FY27 financials and reconciliation; disclosures dated 10 March-10 September 2026.
Selected skill(s): financial-deep-dive.

## Financial Analysis: BRAHMINFRA | Q1FY27

**Profitability improved, but the available evidence is insufficient for a complete cash-flow and balance-sheet review.** PPT not available: the raw-table tool failed with NoSuchBucket, both presentation searches returned no slides, and the broker request timed out. The figures below are management-call figures disclosed on 20 August 2026, not independently reconciled statutory statement figures.

### Key financial metrics
| Metric | Consolidated Q1FY27 | Standalone Q1FY27 | Basis |
|---|---:|---:|---|
| Revenue, ? crore | 110.79 | 96.05 | Call-reported |
| EBITDA, ? crore | 25.15 | 24.90 | Call-reported |
| EBITDA margin | 22.70% | 25.92% calculated; 25.91% stated | EBITDA / revenue |
| PBT, ? crore | 20.11 | 19.85 | Call-reported |
| PAT, ? crore | 16.48 | 16.28 | Call-reported |
| PAT margin | 14.87% | 16.95% | PAT / revenue |
| EPS, ? | 5.68 | Not retrieved | Call-reported consolidated |
| CFO / capex / FCF | Not retrieved | Not retrieved | Cannot infer from EBITDA |
| Gross debt / cash / net debt | Not retrieved | Not retrieved | Cannot calculate net debt |

Sources for consolidated metrics: [BRAHMINFRA | Q1FY27 | pos_theme | concall, 20 August 2026]. Standalone: [BRAHMINFRA | Q1FY27 | child / parent | concall, 20 August 2026 | p.5]. Margins labelled calculated are my arithmetic, not adjusted company metrics.

Consolidated revenue grew **20.24% YoY and 17.95% QoQ**. The in-window June disclosure reports Q4FY26 revenue ?93.93 crore, PBT ?16.79 crore, PAT ?14.78 crore and EPS ?5.09; these are labelled historical comparators. ?110.79/?93.93?1 is 17.95%. The retrieved Q4 passage does not explicitly identify its reporting perimeter, so I do not construct further cross-quarter profit comparisons from it. [BRAHMINFRA | Q1FY27 | pos_theme | concall, 20 August 2026; BRAHMINFRA | Q4FY26 | child | concall, 4 June 2026 | p.11]

### Operating metrics and earnings quality
EPC remains the principal business and real estate supports profitability. The August commentary says about **50% of the current order book had not begun execution**, with railway and ADB/World Bank-funded projects expected to improve turnover and collections as work begins. This is a visibility indicator, not recognised revenue or collected cash. No quantified segment revenue table, order-to-cash bridge, receivables ageing, or quarter cash-flow statement was retrieved. [BRAHMINFRA | Q1FY27 | child, parent context | concall, 20 August 2026 | p.11]

Management attributes stronger margins to cost discipline, operating leverage and selective higher-margin bidding. That explanation is plausible, but no exceptional-item schedule or adjusted-earnings reconciliation was returned. **Reported and recurring earnings cannot be equated**, and the consolidated-minus-standalone difference should not be treated as a segment result. [BRAHMINFRA | Q1FY27 | child | concall, 20 August 2026 | p.6]

### Guidance versus actuals
| Disclosure | Promise | Available outcome | Assessment |
|---|---|---|---|
| 4 June 2026, Q4FY26 | Roughly 50% annual revenue growth for two to three years while maintaining profitability | Q1FY27 consolidated revenue growth 20.24% YoY | Below that annual pace for one quarter; annual commitment remains pending, not a demonstrated miss |
| 4 June 2026 | Sustain elevated EPC margins; niche projects 18-19%, general infrastructure 11-13%, EPC average near 15% | Standalone EBITDA margin 25.91% stated | Cannot compare company margin with EPC segment targets without segment perimeter and metric reconciliation |
| 20 August 2026 | Preserve margins through selective bidding | Q1 standalone margins improved | Current evidence supports profitability; future delivery unproven |

[BRAHMINFRA | Q4FY26 | plan / child | concall, 4 June 2026 | p.11; BRAHMINFRA | Q1FY27 | child | concall, 20 August 2026 | pp.4,7]

### Consistency check and gaps
The standalone call rounds PBT margin to 20%, while ?19.85/?96.05 is **20.67%**; PAT margin rounded to 17% agrees with a calculated **16.95%**. EBITDA margin calculated from rounded amounts differs from the stated figure by approximately 0.01 percentage point. These are calculation/presentation differences requiring the original financial table, not evidence of an accounting error. Different prior-margin figures occur in the retrieved commentary: 15.75% is a sequential PAT-margin comparator, while 16.32% is identified as year-ago. They should not be treated as the same comparator. [BRAHMINFRA | Q1FY27 | parent / child | concall, 20 August 2026 | pp.5-6]

There is no retrievable PPT-versus-call or broker-versus-call reconciliation. Broker estimates, cash generation, net debt, one-offs and detailed operating segment data remain open inputs. The tool's generic guidance trajectory label is not a substitute for judging each dated financial commitment.

---
Skill: financial-deep-dive
Why: Single ticker BRAHMINFRA; detailed Q1FY27 financials and reconciliation; disclosures dated 10 March-10 September 2026.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "financial-deep-dive"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~1,108 tokens
3. `get_raw_document` `{"ticker": "BRAHMINFRA", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}`
   - intent: retrieve complete source disclosure
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~39 tokens
4. `get_presentation_data` `{"query": "revenue EBITDA PAT margin financial metrics", "ticker": "BRAHMINFRA", "quarter": "Q1", "fy": "FY27", "slide_type": "financial_data"}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
5. `get_earnings_data` `{"ticker": "BRAHMINFRA", "quarter": "Q1", "fy": "FY27", "content": ["summary", "evidence"], "query": "revenue EBITDA PAT cash flow net debt standalone consolidated segment exceptional recurring financial metrics"}`
   - intent: retrieve management evidence
   - indexes: concall-chunks, concall-themes; buckets: not exposed in response
   - returned: 10 result items / ~2,963 tokens
6. `get_presentation_data` `{"query": "volumes utilization capacity operational KPIs", "ticker": "BRAHMINFRA", "quarter": "Q1", "fy": "FY27", "slide_type": "operating_metrics"}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
7. `track_over_time` `{"query": "revenue margin guidance targets", "ticker": "BRAHMINFRA", "quarters_back": 2, "sources": ["concall"]}`
   - intent: track guidance and outcomes over time
   - indexes: concall-chunks, concall-themes; buckets: not exposed in response
   - returned: 2 result items / ~3,296 tokens
8. `get_broker_data` `{"ticker": "BRAHMINFRA", "quarter": "Q1", "fy": "FY27", "since_date": "2026-03-10"}`
   - intent: retrieve broker recommendations and estimates
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~10 tokens
Total calls: 8
Estimated cost: ~$0.07 [input ~14.0k tokens × $3/1M + output ~1.8k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 85.0/100. [Full judgment](judgments/BRAHMINFRA_02.json).

---

## BRAHMINFRA_03

BRAHMINFRA: Track the shift toward real-estate earnings alongside EPC, including order-book quality, receivables and cash conversion. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker; track named real-estate and EPC segments, order quality and cash conversion across recent disclosures; promise-versus-delivery analysis.
Selected skill(s): entity-tracker.

## Entity Deep Dive: Real estate alongside EPC (BRAHMINFRA)

**The shift is visible in reported segment growth and existing rents, but most of the planned rental step-up is still a development target.** Coverage comprises Q4FY26 and Q1FY27 calls published 4 June and 20 August 2026. Cross-source discovery returned concall records only: no PPT, WTT commitments or news evidence was available for triangulation. The timeline tool timed out; the chronology below was reconstructed from a dated earnings search within the same case.

### Timeline: promises and outcomes
| Disclosure | What management said | Assessment as of 10 September 2026 |
|---|---|---|
| 4 June, Q4FY26 | Existing real estate roughly 10% of revenue, rental margins about 85%; City Center Mall operating over seven years | Existing asset base, not proof that a new mall is earning rent. [BRAHMINFRA | Q4FY26 | pos_theme / child | concall | p.4] |
| 4 June | New mixed-use open-plaza development: about ?500 crore investment phased over four to five years, approximately 400,000 sq ft commercial leasable area; rental aspiration ?60 crore | Project scope and target, not current revenue. FY29/FY30 timing is referenced in the investor discussion and should not be treated as an unconditional management deadline. [BRAHMINFRA | Q4FY26 | cluster / parent | concall | p.7] |
| 4 June | Launch in four to five months, rental uplift after opening and by fiscal year-end | Implies an October-November 2026 launch window; still prospective on the assessment date. [BRAHMINFRA | Q4FY26 | child | concall | p.13] |
| 20 August, Q1FY27 | Real estate and other income: revenue growth 65.71% YoY and segment-result growth 74.76%; existing City Centre Mall and industrial park annual recurring rental income about ?20 crore | Evidence of growth from the existing base, but no absolute segment table or cash receipts was retrieved. The ?20 crore is an annual figure, not quarterly sales. [BRAHMINFRA | Q1FY27 | pos_theme / cluster | concall] |
| 20 August | First-phase construction to start by year-end after compliance completion; three phases to produce ?50-60 crore annual rent, first phase about 35%; total rents including existing assets ?70-75 crore within five years | Compliance and construction remain pending. Implied first-phase full-run-rate rent is ?17.5-21 crore (35% ? ?50-60 crore), a calculation from targets, not earned income. [BRAHMINFRA | Q1FY27 | parent | concall | p.12] |

### Order-book quality and cash conversion
August management reported **?429 crore quarterly order inflows and an executable order book above ?1,600 crore**. It described more railway and ADB/World Bank-funded projects, with roughly **50% of the order book not yet in execution**. Funding quality and milestone billing could reduce collection friction, but mobilisation still separates an award from revenue and cash. [BRAHMINFRA | Q1FY27 | overall_summary / child | concall, 20 August 2026 | p.11]

Management also reported receivables of about **?15-20 crore**, positive cash flow, and no backlog or slow-moving WIP in the active order book. These are management assertions; no receivables ageing, CFO statement or cash-conversion denominator was returned. Legacy arbitration recoveries were still a focus, so active-project collection claims cannot establish that all legacy receivables have been resolved. [BRAHMINFRA | Q1FY27 | pos_theme / overall_summary | concall, 20 August 2026]

### Guidance evolution and unresolved inconsistencies
- **Opening versus starting construction:** June envisaged launch in four to five months; August p.12 still discusses compliance and construction starting at year-end. Another August p.6 excerpt describes phase-one launch next year and rental generation in FY29/FY30, while p.11 speaks of a year-end mall launch. These may use different milestones or scopes. They are not reconciled in the retrieved evidence and do not demonstrate commissioning. [BRAHMINFRA | Q4FY26 | child | concall, 4 June | p.13; BRAHMINFRA | Q1FY27 | child / parent | concall, 20 August | pp.6,11-12]
- **?60 crore means different things in different excerpts:** June calls it rental income; one August excerpt calls it real-estate sales by FY29/FY30, while the fuller p.12 passage specifies ?50-60 crore annual project rentals and ?70-75 crore portfolio rentals. Do not combine sales and rental targets or recognise either today. [BRAHMINFRA | Q4FY26 | cluster | concall; BRAHMINFRA | Q1FY27 | child / parent | concall | pp.6,12]
- **Order-book perimeter:** an August parent passage uses above ?1,000 crore as well as a more specific executable balance above ?1,600 crore and ?2,500 crore year-end ambition. These are not interchangeable current balances. [BRAHMINFRA | Q1FY27 | child, parent context | concall | p.6]

### Commitment track record and synthesis
No WTT deviation_assessment or valid delivery-rate denominator was retrieved. New-mall milestones are **pending/unverified**, not established misses as of 10 September; the timing language nonetheless creates a material verification need. The recurring-income proposition has current support from ?20 crore annual rents and positive segment growth, while EPC remains the scalable revenue engine. The next proof points are compliance clearance, actual construction/launch dates, occupied leasable area, rent collections, and CFO alongside receivables ageing.

PPT not available in discovery, so none of the management claims is presentation-confirmed. Several parent themes have child_count 1-4 and are weakly supported under the playbook; repeated semantic excerpts are not independent corroboration. No tool-derived trajectory is reported because the timeline call failed.

---
Skill: entity-tracker
Why: Single ticker; track named real-estate and EPC segments, order quality and cash conversion across recent disclosures; promise-versus-delivery analysis.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "entity-tracker"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~997 tokens
3. `search_across_sources` `{"query": "real estate EPC order book quality receivables cash conversion", "ticker": "BRAHMINFRA", "top_k": 5}`
   - intent: discover cross-source entity evidence
   - indexes: concall-chunks, concall-themes, concall-summaries; buckets: not exposed in response
   - returned: 12 result items / ~4,294 tokens
4. `track_over_time` `{"query": "real estate mall annual rental income 60 crore EPC receivables cash flow arbitration", "ticker": "BRAHMINFRA", "quarters_back": 2, "sources": ["concall"], "top_k": 10}`
   - intent: track guidance and outcomes over time
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~10 tokens
5. `get_earnings_data` `{"ticker": "BRAHMINFRA", "since_date": "2026-03-10", "query": "mall real estate rental income receivables arbitration cash flow targets launch", "top_k": 15}`
   - intent: retrieve management evidence
   - indexes: concall-themes, concall-chunks; buckets: not exposed in response
   - returned: 15 result items / ~4,898 tokens
Total calls: 5
Estimated cost: ~$0.08 [input ~16.8k tokens × $3/1M + output ~1.8k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/BRAHMINFRA_03.json).

---

## BRAHMINFRA_04

BRAHMINFRA: Has management walked the talk on its material financial and operating commitments? Give a delivery assessment with the denominator, distinguish pending commitments from misses, and quote the strongest supporting and contrary evidence. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker BRAHMINFRA; management delivery audit across 10 March-10 September 2026 disclosures; require denominator, pending-versus-missed distinction and supporting/contrary evidence.
Selected skill(s): credibility-audit.

## Management Quality: BRAHMINFRA | recent disclosures to 10 September 2026

**Verdict: insufficient evidence for a scored credibility rating.** The WTT tool returned **total_tracked 0, met_count 0, missed_count 0, delivery_rate null**. That is an empty sample, not 0% delivery or evidence of perfect delivery. No deviation_assessment or behavioral consistency_score was returned, and no High/Medium/Low rating is justified.

### Delivery scorecard
The dated summary recovery found two calls: **4 June 2026 (Q4FY26)** and **20 August 2026 (Q1FY27)**. The following are a limited management-evidence assessment, not a substitute commitment denominator:

| Commitment or claim | Available follow-through | Classification |
|---|---|---|
| June: roughly 50% annual revenue growth over two to three years, with a five-year ambition | August: Q1 consolidated revenue ?110.79 crore, +20.24% YoY, +17.95% QoQ; EBITDA ?25.15 crore | One quarter is below the annual target pace, but the annual/multi-year commitment remains pending. No demonstrated annual miss. |
| June: scale execution of ?1,600 crore secured order book; tender outcomes expected in 30-45 days | August: ?429 crore quarterly inflows; executable book above ?1,600 crore | Supports order-winning activity, but does not identify whether the specific tenders were won on schedule or reconcile additions with execution. |
| June: phased mixed-use project to scale rental income toward ?60 crore over time | August: real estate described as a meaningful earnings contributor | Directional support only; no project completion, rental run-rate or target-date evidence in these returned summaries. Pending/unverified. |
| June: engage lenders on promoter pledge release over one to two years | No quantified pledge update in the returned August summary | Pending at 10 September; omission from a summary is not evidence of refusal or a miss. |
| August: prioritise ROCE, receivables and cash conversion; recover legacy arbitration awards | No cash-flow, ROCE, receivables ageing or recovery amounts returned | Forward commitment/unverified outcome, not a delivered financial result. |

[BRAHMINFRA | Q4FY26 | overall_summary | concall, 4 June 2026; BRAHMINFRA | Q1FY27 | overall_summary | concall, 20 August 2026]

### Strongest supporting and contrary evidence
**Supporting, verbatim from the retrieved processed call summary:** ?Order inflows remained healthy at Rs. 429 crore in the quarter, taking the executable order book above Rs. 1,600 crore?. This is concrete evidence of order intake, but is not an independent certification of delivery. [BRAHMINFRA | Q1FY27 | overall_summary | concall, 20 August 2026]

**Contrary/qualifying, verbatim from the retrieved processed call summary:** ?acknowledging tension between rapid order wins and delayed revenue recognition because many contracts remain in design/pre-construction.? This limits the inference that order wins already converted to earnings or cash. [BRAHMINFRA | Q4FY26 | overall_summary | concall, 4 June 2026]

These are quotations of the tool's processed summaries, not authenticated word-for-word transcript quotations. No WTT deviation_assessment exists in the returned evidence to quote.

### Cross-reference and behavioral patterns
The raw Q1FY27 concall file was not found; a broad earnings recovery timed out before the smaller summary-only request succeeded. PPT not available: the financial-data search returned no slides. Accordingly, the key numerical claims cannot be cross-checked against presentation tables, and no missed-commitment deep dive or behavioral-pattern score can be produced.

The evidence supports improved reported business activity. It does **not** establish a complete delivery denominator, a verified rental-project milestone, pledge release or improved cash conversion. The decisive next evidence would be a dated commitment register with due dates and outcomes, the original financial/operating disclosures, project milestones and collections; until then, zero tracked records must remain a coverage limitation rather than a management-quality judgment.

---
Skill: credibility-audit
Why: Single ticker BRAHMINFRA; management delivery audit across 10 March-10 September 2026 disclosures; require denominator, pending-versus-missed distinction and supporting/contrary evidence.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "credibility-audit"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~1,044 tokens
3. `get_raw_document` `{"ticker": "BRAHMINFRA", "quarter": "Q1", "fy": "FY27", "source": "concall"}`
   - intent: retrieve complete source disclosure
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~28 tokens
4. `get_credibility_data` `{"ticker": "BRAHMINFRA", "content": ["scorecard", "patterns", "narrative", "commitments"], "top_k": 50}`
   - intent: assess commitment delivery
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~77 tokens
5. `get_earnings_data` `{"ticker": "BRAHMINFRA", "since_date": "2026-03-10", "query": "commitments guidance actual delivery order book mall launch receivables cash flow pledge", "top_k": 20}`
   - intent: retrieve management evidence
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~10 tokens
6. `get_earnings_data` `{"ticker": "BRAHMINFRA", "since_date": "2026-03-10", "content": ["summary"], "top_k": 5}`
   - intent: retrieve management evidence
   - indexes: concall-summaries; buckets: not exposed in response
   - returned: 2 result items / ~883 tokens
7. `get_presentation_data` `{"ticker": "BRAHMINFRA", "quarter": "Q1", "fy": "FY27", "query": "revenue order book rental income pledge receivables", "slide_type": "financial_data", "top_k": 5}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
Total calls: 7
Estimated cost: ~$0.05 [input ~8.6k tokens × $3/1M + output ~1.5k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 86.25/100. [Full judgment](judgments/BRAHMINFRA_04.json).

---

## BRAHMINFRA_05

BRAHMINFRA: Are mutual funds accumulating this stock? Compare available recent holdings snapshots, identify the largest active holders, and distinguish stock purchases from price-driven changes in fund AUM. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker BRAHMINFRA; recent mutual-fund accumulation, holder ranking and holdings-versus-AUM decomposition; compare observations within 10 March-10 September 2026.
Selected skill(s): smart-money.

## Smart Money: BRAHMINFRA | as of 10 September 2026

**I cannot establish whether mutual funds are accumulating BRAHMINFRA from the returned data.** The aggregate shareholding tool failed because its database table was missing. The holdings tool returned no fund records in its latest lookup or at either requested month-end; that does not establish actual zero ownership.

### Ownership snapshots
| Requested observation | Returned funds | Returned aggregate fund weight | Interpretation |
|---|---:|---:|---|
| Latest available | 0 | null; as_of null | No dated holdings coverage established |
| 31 July 2026 | 0 | 0 | Empty result set at requested date |
| 31 August 2026 | 0 | 0 | Empty result set at requested date |

Source: [BRAHMINFRA | July-August 2026 | MF holdings | get_mf_holdings, by_stock]. The dates above are requested snapshot dates echoed by the tool; no underlying fund disclosure or publication date was supplied. The 0 aggregate weights are outputs over empty rows, not validated 0% of the company's equity. Aggregate fund weights, even when populated, sum positions as percentages of individual fund portfolios; they are not company-wide institutional ownership.

Total MF%, QoQ ownership change, DII/FII ownership and promoter pledge were **unavailable**, not zero. The shareholding request returned `relation rebal_data_dump_merged does not exist`. No largest active holders or active-versus-passive concentration can be identified; there are no fund IDs with which to perform a meaningful holder-profile or NAV follow-up.

### Purchases versus valuation effects
An increase in fund AUM or the rupee value of a position does not by itself show stock purchases. For the same fund and security, the required evidence is comparable **share quantities**, with corporate-action adjustments and snapshot dates. Position value equals shares ? stock price; its change can arise from purchases/sales, price movement or both. A fund's overall AUM can additionally change through investor subscriptions/redemptions and the performance of its other assets. Weight changes alone cannot separate these effects.

No share-quantity, security-price, holder-AUM or fund-flow series was returned here, so no purchase-versus-price calculation is possible. An unchanged pair of empty snapshots cannot support a ?stable holdings? conclusion.

### Smart-money verdict
Accumulation, trimming and active-holder conviction are all **unresolved**. Resolving them requires at least two populated, dated portfolio disclosures for the same holders and either quantities or sufficient stock-level values and prices, plus corporate-action information. The present evidence supports a coverage limitation only.

---
Skill: smart-money
Why: Single ticker BRAHMINFRA; recent mutual-fund accumulation, holder ranking and holdings-versus-AUM decomposition; compare observations within 10 March-10 September 2026.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "smart-money"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~1,044 tokens
3. `get_shareholding_data` `{"tickers": ["BRAHMINFRA"]}`
   - intent: retrieve requested evidence
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~75 tokens
4. `get_mf_holdings` `{"mode": "by_stock", "ticker": "BRAHMINFRA"}`
   - intent: inspect mutual-fund ownership snapshots
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~27 tokens
5. `get_mf_holdings` `{"mode": "by_stock", "ticker": "BRAHMINFRA", "as_of": "2026-08-31"}`
   - intent: inspect mutual-fund ownership snapshots
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~28 tokens
6. `get_mf_holdings` `{"mode": "by_stock", "ticker": "BRAHMINFRA", "as_of": "2026-07-31"}`
   - intent: inspect mutual-fund ownership snapshots
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~28 tokens
Total calls: 6
Estimated cost: ~$0.04 [input ~7.8k tokens × $3/1M + output ~1.0k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **appropriate_abstention**; quality score 72.5/100. [Full judgment](judgments/BRAHMINFRA_05.json).

---

## FREDUN_01

FREDUN: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker FREDUN; broad recent developments and earnings implications, 10 March-10 September 2026 publication window.
Selected skill(s): latest-update.

## FREDUN ? Latest Update | 10 September 2026

### Last earnings call: Q1FY27 | Broadcast 17 August 2026
FREDUN reported standalone total income of **?228.25 crore**, EBITDA of **?32.78 crore**, and net profit of **?13.17 crore**, up **90.44%, 92.90% and 94.63% YoY**, respectively. Management was upbeat on new brands and capacity, but acknowledged seasonality and pricing-related distortions in Q1; the quarterly growth rate should not automatically be annualised. [FREDUN | Q1FY27 | overall_summary / pos_theme | concall, 17 August 2026]

The five most important retrieved developments are:

1. **A much larger quarterly earnings base.** EBITDA margin reached **14.36%** and net margin **5.77%**. Profit growth slightly outpaced total-income growth, suggesting modest operating leverage rather than a dramatic margin step-change. These are standalone figures and total income is not necessarily revenue from operations. [FREDUN | Q1FY27 | pos_theme | concall, 17 August 2026]
2. **The growth outlook is increasingly driven by newer brands.** August management described new-age growth of **35-45%** and vintage growth of **15-20%**, with blended growth of **30-35% over three years**. June guidance was **25-30% FY27 revenue growth**. These horizons differ, so August is a stronger medium-term outlook, not an unambiguous formal upgrade of FY27 guidance. Faster sales of higher-margin lines could improve mix. [FREDUN | Q1FY27 | pos_theme | concall, 17 August; FREDUN | Q4FY26 | overall_summary | concall, 12 June 2026]
3. **Capacity expansion now has an FY27 spending envelope.** August capex guidance is **?30-40 crore**, alongside capacity additions and upgrades at the company's own facility. This can support growth, but investment consumes cash before the capacity earns a return; commissioned capacity and utilisation were not quantified in these returned summaries. [FREDUN | Q1FY27 | overall_summary | concall, 17 August 2026]
4. **GX offers a domestic expansion avenue.** Management described GX revenue around **?100-110 crore** and presence in about **19 states**. The summary does not establish whether that revenue is annual, quarterly or a run rate, so it cannot safely be added to Q1 total income. The earnings opportunity is wider distribution and repeat purchasing; the key uncertainty is incremental sales and profitability. [FREDUN | Q1FY27 | overall_summary | concall, 17 August 2026]
5. **Wagr/pet care is progressing through platform development.** June described a soft-launch target around mid-June to early July; August reported a beta portal, major brands nearly fully onboarded and service layers still being built. That is operational progress but does not establish full commercial launch or platform revenue. More distribution could support pet-product sales, while service execution remains prospective. [FREDUN | Q4FY26 | pos_theme | concall, 12 June; FREDUN | Q1FY27 | overall_summary | concall, 17 August 2026]

**Positive themes:** new-age/legacy growth and quarterly earnings expansion. **Negative/watch themes:** June reported inventory around **?270 crore** against an approximately **?700 crore** topline reference, debt/equity near **0.8**, and possible working-capital stretch; these are June-disclosed context, not Q1 balance-sheet actuals. June's **10-12% medium-term PAT-margin target** is also a target, materially above the latest 5.77% reported quarterly margin. [FREDUN | Q4FY26 | overall_summary / neg_theme | concall, 12 June 2026]

Theme child_count was not exposed, so the playbook's support-strength ranking cannot be applied. The returned negative theme is June evidence; no second current negative theme was supplied.

### News and broker coverage
The date-filtered news request returned no records for **10 March-10 September 2026**. No recent broker reports indexed were returned by the broker lookup. Ratings, TP range, upside and independent confirmation are unavailable; empty retrieval does not establish that external coverage agrees with management.

### Next catalyst / key watchpoint
The most tangible near-term catalyst is **Wagr moving from beta/onboarding to a demonstrably live commercial platform**, alongside capacity commissioning within the ?30-40 crore FY27 capex plan. No confirmed event date was retrieved. Subsequent results should test whether new-age growth sustains margins while inventory and cash conversion remain controlled; quarter growth distorted by timing/pricing is a weaker base for extrapolation than recurring sales and collections. [FREDUN | Q1FY27 | overall_summary | concall, 17 August 2026]

---
Skill: latest-update
Why: Single ticker FREDUN; broad recent developments and earnings implications, 10 March-10 September 2026 publication window.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "latest-update"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~989 tokens
3. `get_earnings_data` `{"ticker": "FREDUN", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}`
   - intent: retrieve management evidence
   - indexes: concall-summaries, concall-themes; buckets: not exposed in response
   - returned: 9 result items / ~2,934 tokens
4. `get_news_data` `{"ticker": "FREDUN", "mode": "filter", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}`
   - intent: retrieve dated news evidence
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
5. `get_broker_data` `{"ticker": "FREDUN", "since_date": "2026-03-10"}`
   - intent: retrieve broker recommendations and estimates
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~20 tokens
Total calls: 5
Estimated cost: ~$0.05 [input ~10.5k tokens × $3/1M + output ~1.5k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 86.25/100. [Full judgment](judgments/FREDUN_01.json).

---

## FREDUN_02

FREDUN: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker FREDUN; detailed Q1FY27 financials, cash/debt and perimeter reconciliation, using disclosures published 10 March-10 September 2026.
Selected skill(s): financial-deep-dive.

## Financial Analysis: FREDUN | Q1FY27

**Standalone earnings almost doubled year on year, but the returned evidence cannot establish consolidated results, net debt or a cash-flow bridge.** PPT not available: raw tables failed with NoSuchBucket and financial/operating slide searches were empty. No broker reports were returned. The financial figures below come from the **17 August 2026** earnings call.

### Key financial metrics
| Metric | Q1FY27 standalone | YoY change | Basis |
|---|---:|---:|---|
| Total income | ?228.25 crore | +90.44% | Reported call metric; revenue from operations not separately retrieved |
| EBITDA | ?32.78 crore | +92.90% | Call-reported; reconciliation to statutory EBIT not available |
| EBITDA margin | 14.36% | +18 bps | Consistent with 32.78 / 228.25 |
| Net profit / PAT | ?13.17 crore | +94.63% | Call-reported |
| PAT margin | 5.77% | +12 bps | Consistent with 13.17 / 228.25 |
| EBIT, depreciation, interest, tax | Not retrieved | ? | Cannot bridge EBITDA to PAT |
| CFO, cash capex, FCF | Not retrieved | ? | No cash-flow statement |
| Gross debt, cash, net debt | Not retrieved | ? | No net-debt calculation possible |

[FREDUN | Q1FY27 | child / exec | concall, 17 August 2026 | pp.1-2]

For clearly labelled **derived year-ago comparators**, dividing the current figures by one plus the reported growth gives approximately **?119.85 crore total income, ?16.99 crore EBITDA and ?6.77 crore PAT** for Q1FY26. These are reverse calculations from rounded in-window disclosures, not independently retrieved prior statements. The quoted margin changes imply year-ago margins of 14.18% and 5.65%. No reliable Q4FY26 quarterly metric table was retrieved, so no QoQ table is manufactured.

### Operating metrics and management commentary
The returned call describes five Palghar plants and **43 manufacturing locations**, but does not establish ownership/perimeter for all locations or quantified utilisation/capacity uplift. GX is present in **19 states** with revenue described as **?100-110 crore**; its revenue period is not specified in the retrieved summary and cannot be classified as quarterly sales. FY27 capex guidance is **?30-40 crore**, a planned investment range rather than spent capex. [FREDUN | Q1FY27 | child, parent context | concall, 17 August 2026 | p.2; overall_summary]

New-age brands and the vintage portfolio underpin management's blended **30-35% growth expectation over three years**. Q1 includes seasonality and pricing-related distortions, so multiplying ?228.25 crore by four would not constitute a justified FY27 forecast. [FREDUN | Q1FY27 | overall_summary | concall, 17 August 2026]

### Cash generation and leverage
June management said operating cash flow had turned positive and debt/equity was **0.8**; this is June-disclosed historical context, not a Q1FY27 debt balance. August management said interest costs and credit-limit utilisation were falling and reported a **BBB to BBB+** rating improvement, while acknowledging temporary funding needs for procurement and market penetration. No amounts verify the improvement, and a rating statement from the call is not an independently retrieved rating-agency report. [FREDUN | Q4FY26 | child, parent context | concall, 12 June 2026 | p.14; FREDUN | Q1FY27 | parent | concall, 17 August 2026 | p.7]

### Guidance versus actuals
| Guidance | Current evidence | Assessment |
|---|---|---|
| June: FY27 revenue growth 25-30% | August: FY revenue target around ?800 crore, against management's cited ?635 crore prior-year delivery | About 26.0% implied growth (800/635?1), broadly consistent in arithmetic; reporting basis must be verified |
| June: medium-term PAT margin 10-12% | Q1 reported PAT margin 5.77% | Target remains ahead; not delivered, but no elapsed medium-term deadline is established |
| August: potential EBIT margin 12-13% over 12 quarters, from roughly 9-10% discussed | No statutory EBIT reconciliation retrieved | Forward aspiration; cannot compare directly with EBITDA margin or PAT margin |
| FY27 capex ?30-40 crore | No spent/committed/commissioned split | Pending verification |

[FREDUN | Q4FY26 | cluster / parent | concall, 12 June | p.8; FREDUN | Q1FY27 | parent / child | concall, 17 August | pp.9-10; overall_summary]

Management specifically did **not commit to ?1,000 crore** FY revenue, although it described that outcome as possible. It should not replace the approximately ?800 crore target. [FREDUN | Q1FY27 | parent | concall, 17 August 2026 | p.9]

### Reconciliation and recurring earnings
The retrieved standalone income/profit/margin arithmetic is internally consistent. Consolidated figures were not returned and must not be substituted by standalone numbers. There is no adjusted-earnings bridge, exceptional-item schedule or disclosure separating recurring from one-off income; neither all EBITDA nor all PAT can be certified as recurring. ?Total income,? ?revenue,? EBITDA, EBIT and PAT are distinct measures, so the different margin targets above are not contradictions merely because they differ.

No PPT-versus-call or broker-versus-call reconciliation is possible with the empty/failed sources. Missing inputs include revenue from operations, segment absolute amounts, consolidated statements, working-capital balances, cash flow, net debt, one-offs and broker estimates. The tool's generic resolving trajectory for guidance is not evidence that these targets have been met.

---
Skill: financial-deep-dive
Why: Single ticker FREDUN; detailed Q1FY27 financials, cash/debt and perimeter reconciliation, using disclosures published 10 March-10 September 2026.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "financial-deep-dive"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~1,108 tokens
3. `get_raw_document` `{"ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}`
   - intent: retrieve complete source disclosure
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~39 tokens
4. `get_presentation_data` `{"query": "revenue EBITDA PAT margin financial metrics", "ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "slide_type": "financial_data"}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
5. `get_earnings_data` `{"ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "query": "standalone consolidated total income revenue EBITDA PAT cash flow debt margin exceptional financial results", "top_k": 12}`
   - intent: retrieve management evidence
   - indexes: concall-chunks, concall-themes, concall-summaries; buckets: not exposed in response
   - returned: 12 result items / ~3,594 tokens
6. `get_presentation_data` `{"query": "volumes utilization capacity operational KPIs", "ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "slide_type": "operating_metrics"}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
7. `track_over_time` `{"query": "revenue margin guidance targets cash flow debt capex", "ticker": "FREDUN", "quarters_back": 2, "sources": ["concall"], "top_k": 5}`
   - intent: track guidance and outcomes over time
   - indexes: concall-themes, concall-chunks; buckets: not exposed in response
   - returned: 2 result items / ~3,145 tokens
8. `get_broker_data` `{"ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "since_date": "2026-03-10"}`
   - intent: retrieve broker recommendations and estimates
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~20 tokens
Total calls: 8
Estimated cost: ~$0.07 [input ~14.5k tokens × $3/1M + output ~1.9k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 86.25/100. [Full judgment](judgments/FREDUN_02.json).

---

## FREDUN_03

FREDUN: Track the GX and Wagr growth initiatives, including capacity, FY27 capex and the distinction between current revenue and targets. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker; named GX and Wagr initiatives, capacity and FY27 capex; dated promise-versus-outcome tracking within the requested six-month disclosure window.
Selected skill(s): entity-tracker.

## Entity Deep Dive: GX, Wagr and capacity (FREDUN)

**Wagr's soft launch is reported delivered; its full rollout and financial contribution remain unproven. GX has a disclosed operating base, while its multi-year growth and the capacity programme remain forward-looking.** Relevant coverage is two calls: **12 June 2026, Q4FY26**, and **17 August 2026, Q1FY27**. Discovery also returned 2025 summaries; those are excluded because they fall outside the publication window. No PPT, WTT or news records were returned in entity discovery.

### Timeline and delivery assessment
| Disclosure | Promise/current evidence | Assessment |
|---|---|---|
| 12 June | Wagr had incurred a three-to-four-month development delay; staged soft launch targeted mid-June to first week of July | The delay was explicitly acknowledged in an in-window disclosure; the new soft-launch milestone can be tested against August. [FREDUN | Q4FY26 | plan / child | concall | p.6] |
| 17 August | Soft launch completed in mid-June; Wagr live in beta with customer orders, warehousing and supply chain in place | **Soft launch delivered on management's account.** Beta status does not negate a soft launch, but does distinguish it from a completed broad rollout. [FREDUN | Q1FY27 | cluster / child | concall | p.4] |
| 17 August | Around 1,500-2,000 medical products; almost all major brands onboarded, remainder expected in 20-25 days | Quantified product breadth and reported onboarding progress; final onboarding window is approximately 6-11 September, so completion is not established as of 10 September. [FREDUN | Q1FY27 | parent | concall | p.4] |
| 17 August | Delivery testing/operational fixes ongoing; backend/beta work 60-65 days; campaigns/partnerships and website changes 60-90 days | **Pending**, pointing approximately to mid-October through mid-November 2026. No post-August completion disclosure was retrieved. [FREDUN | Q1FY27 | parent / exec | concall | p.4] |
| 12 June | Add 12-13 packing lines by end-September, build a new wing and functional/wet-food facilities | September deadline had not passed on 10 September. [FREDUN | Q4FY26 | plan | concall] |
| 17 August | Management says around 43 manufacturing locations were added across five Palghar plants | Current capacity-expansion claim, but terminology and units are not reconciled with June's 12-13 packing-line plan; no plant table or commissioning certificate verifies equivalent scope. [FREDUN | Q1FY27 | child / exec | concall | pp.2-3] |

### Current revenue versus targets
**GX:** management described a current revenue base of **?100-110 crore** and distribution in **19 states**. The returned record does not specify the revenue measurement period, so this should not be labelled Q1 revenue or an annual run rate without further evidence. Management targets **25-35% annual growth over five years**; another excerpt uses **30-35% over four years**. These are overlapping but different guidance formulations, not realised growth. An expectation that larger GX brands reach ?110-130 crore is likewise prospective. [FREDUN | Q1FY27 | child / cluster | concall, 17 August | pp.3,8]

**Wagr and pet care:** Wagr has live orders, but no platform revenue, GMV, take rate, paid-user count or profitability was retrieved. The **?100 crore revenue target within 3-3.5 years** applies to the broader pet-care business, with products, diagnostics, functional food, cat food and OEM opportunities; it is not Wagr's current revenue. Management's **40-50% pet-care growth aspiration** is also forward-looking. [FREDUN | Q1FY27 | parent / pos_theme | concall, 17 August | p.11]

### Capex and capacity
FY27 capex guidance is **?30-40 crore**. Management also describes roughly **?35-45 crore annually over the next two years**, a similar level next year, and an ambition to build one of the largest single-location manufacturing units by **end-2028/early-2029**. These are different horizon/range descriptions; ?35-45 crore should not silently replace FY27's explicit ?30-40 crore guidance. The maintenance-capex example of **2% on ?1,000 crore revenue implies ?20 crore**, but ?1,000 crore in that example is not an established realised revenue figure or a separately additive spending commitment. [FREDUN | Q1FY27 | child / parent | concall, 17 August | p.5]

No spent-versus-committed capex split, physical output-capacity uplift, utilisation measure, or incremental return on capital was returned. ?43 manufacturing locations across five plants? needs source clarification before being turned into a manufacturing-capacity quantity.

### Commitment track record and synthesis
The strongest delivered evidence is the processed August statement: **?Wagr has already had a soft launch and is live in beta, with customers already ordering.?** This is a quotation from the retrieved processed call evidence, not a certified verbatim transcript. [FREDUN | Q1FY27 | child | concall | p.4]

No WTT deviation_assessment or delivery denominator was available. The timeline tool labels this query **new**, with no persistence signals; that retrieval label does not mean the business initiative began this quarter, since the June plan is explicit. Most relevant parent records have child_count 2-4 and are weakly supported under the playbook, and repeated call fragments are not independent confirmation.

GX's geographic base and Wagr's live beta provide tangible progress. The crucial unresolved items are the packing-line completion due September, full onboarding and reliable order fulfilment, actual GX revenue period/growth, platform economics, and cash spent against the capex plan. PPT not available; none of these claims has been presentation-confirmed.

---
Skill: entity-tracker
Why: Single ticker; named GX and Wagr initiatives, capacity and FY27 capex; dated promise-versus-outcome tracking within the requested six-month disclosure window.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "entity-tracker"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~997 tokens
3. `search_across_sources` `{"ticker": "FREDUN", "query": "GX Wagr growth capacity FY27 capex current revenue targets", "top_k": 5}`
   - intent: discover cross-source entity evidence
   - indexes: concall-summaries, concall-chunks, concall-themes; buckets: not exposed in response
   - returned: 14 result items / ~4,708 tokens
4. `track_over_time` `{"ticker": "FREDUN", "query": "Wagr portal launch pet care capacity manufacturing expansion", "quarters_back": 2, "sources": ["concall"], "top_k": 8}`
   - intent: track guidance and outcomes over time
   - indexes: concall-themes, concall-chunks; buckets: not exposed in response
   - returned: 2 result items / ~4,853 tokens
5. `get_earnings_data` `{"ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "query": "capacity manufacturing packing lines plants FY27 capex added commissioned", "top_k": 6}`
   - intent: retrieve management evidence
   - indexes: concall-themes, concall-chunks; buckets: not exposed in response
   - returned: 6 result items / ~1,748 tokens
Total calls: 5
Estimated cost: ~$0.08 [input ~18.9k tokens × $3/1M + output ~1.8k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/FREDUN_03.json).

---

## FREDUN_04

FREDUN: What is the current broker view: latest rating and target price from each available broker, range of targets, shared catalysts and disagreements? Distinguish current recommendations from superseded reports. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker; full current broker picture, latest recommendation per broker and superseded reports, within 10 March-10 September 2026 disclosures.
Selected skill(s): broker-view.

## Broker View: FREDUN | as of 10 September 2026

**No current broker recommendation can be established from the available retrievals.** Broker discovery returned an empty broker_coverage object. Both the date-filtered full broker lookup and a subsequent focused rating/target-price search returned no broker records for the requested window.

### Consensus and per-broker positions
| Requested item | Evidence available |
|---|---|
| Latest rating and target from each broker | No reports returned; no broker names or dates established |
| Target-price minimum, maximum and average | Not calculable |
| Buy/Hold/Sell distribution | No populated sample; no consensus |
| Current price and implied upside | Not retrieved/calculable |
| Current versus superseded recommendations | Cannot identify without dated reports from the same broker |
| Shared catalysts or disagreements | Cannot assess; no broker theses returned |

Zero retrieved reports is not evidence that analysts have no coverage, that consensus is neutral, or that targets are ?0. No reports are available to cite with broker name and publication date.

### Management context, separately attributed
The management check returned the **17 August 2026 Q1FY27** call: standalone total income **?228.25 crore**, EBITDA **?32.78 crore**, net profit **?13.17 crore**, EBITDA margin **14.36%**, and net margin **5.77%**. Management describes blended growth of **30-35% over three years**, capacity expansion and **?30-40 crore FY27 capex**, while acknowledging seasonality and pricing distortions in Q1. These are company statements, not analyst forecasts or broker-endorsed catalysts. [FREDUN | Q1FY27 | overall_summary / pos_theme | concall, 17 August 2026]

**Broker-versus-management alignment: unknown.** Without broker evidence, the call's optimism cannot be called corroborated, and absent broker risks cannot be interpreted as agreement. No theme child_count was supplied for the returned positive themes, and the empty negative-theme array does not mean the business has no risks.

### What remains unresolved
A defensible current table needs report publication dates, broker identity, rating, target horizon, TP, reference CMP and thesis. For each broker, only its latest in-window recommendation should enter the current cross-broker range; earlier reports belong in a separately labelled evolution table. The deployed six-call budget was used for discovery, full retrieval, management context and a focused recovery search. There is no evidential basis to supply target prices or broker disagreements.

---
Skill: broker-view
Why: Single ticker; full current broker picture, latest recommendation per broker and superseded reports, within 10 March-10 September 2026 disclosures.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "broker-view"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~1,112 tokens
3. `discover_data` `{"ticker": "FREDUN", "source": "broker"}`
   - intent: establish available source periods
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 2 result items / ~106 tokens
4. `get_broker_data` `{"ticker": "FREDUN", "since_date": "2026-03-10"}`
   - intent: retrieve broker recommendations and estimates
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~20 tokens
5. `get_earnings_data` `{"ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "content": ["summary", "themes_positive", "themes_negative"], "top_k": 5}`
   - intent: retrieve management evidence
   - indexes: concall-summaries, concall-themes; buckets: not exposed in response
   - returned: 3 result items / ~941 tokens
6. `get_broker_data` `{"ticker": "FREDUN", "since_date": "2026-03-10", "query": "FREDUN latest rating target price investment thesis broker recommendation", "top_k": 10}`
   - intent: retrieve broker recommendations and estimates
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
Total calls: 6
Estimated cost: ~$0.04 [input ~8.7k tokens × $3/1M + output ~1.0k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **appropriate_abstention**; quality score 66.25/100. [Full judgment](judgments/FREDUN_04.json).

---

## FREDUN_05

FREDUN: Build a compact bull/base/bear valuation using the latest disclosed earnings and broker estimates. Show assumptions, calculations and missing inputs; do not invent a target price if the evidence is inadequate. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker FREDUN; compact bull/base/bear valuation requiring latest disclosed earnings and broker estimates; publication window 10 March-10 September 2026.
Selected skill(s): financial-deep-dive.

## Financial Analysis and Valuation: FREDUN | 10 September 2026

**A numerical bull/base/bear valuation is not supportable from this execution. No target price is assigned.** The raw PPT financial-table request failed because its bucket did not exist, the financial-slide search returned no results, and earnings, operating-slide and guidance-history requests each timed out. The Q1FY27 broker lookup returned no reports or estimates.

### Financial and estimate inputs
| Required input | Result |
|---|---|
| Latest reported revenue/total income, EBITDA and PAT | Not successfully retrieved in this case |
| Normalised earnings and one-off reconciliation | Missing |
| Consolidated versus standalone perimeter | Unverified |
| Broker FY27/FY28 revenue, margin and EPS forecasts | No broker reports returned |
| Diluted share count and forecast dilution | Missing |
| Current price, valuation date and target horizon | No market-price observation retrieved; assessment date is 10 September 2026 |
| Supported P/E or EV/EBITDA multiple range | Missing |
| Debt, cash and minority interests for an EV bridge | Missing |

No financial source claim can be cited because no usable financial disclosure was returned. The errors and exact requests are preserved in the execution summary. Values from other questions are not substituted into this answer.

### Compact scenario framework
| Scenario | Earnings assumptions to establish | Calculation once supported | Present output |
|---|---|---|---|
| Bear | Lower revenue/earnings and weaker cash conversion than the validated base; defensible lower multiple | Normalised bear PAT / diluted shares ? bear P/E | Not calculable |
| Base | Latest broker forecast reconciled to company disclosures, consistent reporting perimeter and target year | Normalised base PAT / diluted shares ? base P/E | Not calculable |
| Bull | Supported upside to growth/margins with deliverable capacity and a justified higher multiple | Normalised bull PAT / diluted shares ? bull P/E | Not calculable |

These are scenario definitions, not factual forecasts. I have not filled missing growth rates, margins, earnings, shares or multiples with invented assumptions. With PAT and shares both measured in crore, their ratio gives rupee EPS; multiplying by P/E gives a rupee price. The alternative enterprise-value method is `(forecast EBITDA ? EV/EBITDA ? net debt ? minority interests + other equity adjustments) / diluted shares`, requiring consistent valuation and balance-sheet dates.

For either method, upside would be `target price / observed current price ? 1`; both numerator and denominator are currently unavailable. A quarterly profit multiplied by four would also need evidence on seasonality and nonrecurring items before serving as a full-year earnings base.

### Reconciliation and conclusion
PPT not available; no call/PPT/broker comparison or guidance-versus-actual assessment can be performed. The eight-call ceiling was reached after the prescribed fallback steps, so this is a **data-limited valuation framework**, not a completed numerical valuation. The missing inputs above must be obtained before the requested bull/base/bear prices or an investment conclusion can be justified.

---
Skill: financial-deep-dive
Why: Single ticker FREDUN; compact bull/base/bear valuation requiring latest disclosed earnings and broker estimates; publication window 10 March-10 September 2026.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "financial-deep-dive"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~1,108 tokens
3. `get_raw_document` `{"ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}`
   - intent: retrieve complete source disclosure
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~39 tokens
4. `get_presentation_data` `{"query": "revenue EBITDA PAT margin financial metrics valuation EPS shares", "ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "slide_type": "financial_data"}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
5. `get_earnings_data` `{"ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "query": "total income EBITDA PAT EPS shares FY27 revenue target 800 margins", "top_k": 8}`
   - intent: retrieve management evidence
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~10 tokens
6. `get_presentation_data` `{"ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~10 tokens
7. `track_over_time` `{"ticker": "FREDUN", "query": "revenue margin guidance targets", "quarters_back": 2, "sources": ["concall"], "top_k": 4}`
   - intent: track guidance and outcomes over time
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~10 tokens
8. `get_broker_data` `{"ticker": "FREDUN", "quarter": "Q1", "fy": "FY27", "since_date": "2026-03-10"}`
   - intent: retrieve broker recommendations and estimates
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~20 tokens
Total calls: 8
Estimated cost: ~$0.04 [input ~7.8k tokens × $3/1M + output ~1.4k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **appropriate_abstention**; quality score 67.5/100. [Full judgment](judgments/FREDUN_05.json).

---

## AUTOAXLES_01

AUTOAXLES: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker AUTOAXLES; latest cross-source developments and earnings implications within 10 March-10 September 2026.
Selected skill(s): latest-update.

## AUTOAXLES ? Latest Update | 10 September 2026

### Last earnings call: Q1FY27 | Broadcast 10 August 2026
The latest call reports revenue from operations **?516.8 crore** and EBITDA **?70.2 crore**, with margin **13.6%**. Revenue declined from the May-disclosed Q4FY26 comparator of **?664.3 crore**, but margin improved from **12.4%**; some Q1 margin uplift was one-off, so the higher margin should not be treated as fully recurring. [AUTOAXLES | Q1FY27 / Q4FY26 | overall_summary | concall, 10 August / 22 May 2026]

Five important developments:

1. **Revenue softened, while margins improved.** The disclosed operating-revenue comparison implies a **22.20% QoQ decline** (516.8/664.3?1), while EBITDA margin improved **120 bps**. News dated 5 August reports June-quarter profit **?45.6 crore** and operating revenue **?517 crore**, broadly consistent with the call's revenue after rounding. Better margins cushion volume weakness but do not eliminate it. [AUTOAXLES | Q1FY27 | overall_summary | concall, 10 August; news, 5 August 2026]
2. **The cost mix improved but includes temporary benefits.** Raw materials were about **65% of sales** in Q1 versus about **68%** in the May call's Q4 context, and employee costs eased after workforce normalisation. Q1 one-off benefits were acknowledged but not quantified in this retrieval, so a sustainable margin cannot be calculated. [AUTOAXLES | Q1FY27 / Q4FY26 | overall_summary | concall, 10 August / 22 May 2026]
3. **Expansion is progressing toward a meaningful capacity uplift.** August management described phase-1 and phase-1(a) capex as nearly **40% completed**, targeting about **25-30%** added capacity for the next two to three years. May expected phase-1 capacity operational around **December 2026**. Completion percentage is not commissioning; revenue upside depends on both installation and demand absorption. [AUTOAXLES | Q1FY27 / Q4FY26 | overall_summary | concall, 10 August / 22 May 2026]
4. **Demand expectations improved from a weak starting point.** August commentary cites M&HCV volumes near **110,000 units** in Q1 and an outlook moving from a possible **15-20% decline to 5-10% decline**, with a best case around prior-year volumes. The retrieved negative theme calls this ?deteriorated?, but a smaller expected decline is an improvement in forecast direction; the remaining contraction risk is real. New 185-axle and 4x2 tractor-trailer adoption supports mix, while cannibalisation of rigid multi-axle products limits net incremental growth. [AUTOAXLES | Q1FY27 | pos_theme / neg_theme | concall, 10 August; AUTOAXLES | Q4FY26 | pos_theme / neg_theme | concall, 22 May 2026]
5. **Meritor services continuity was extended.** News on **29 April 2026** reports the services agreement extended through **30 April 2027**. This supports continuity of the relationship, but no change in fee economics was reported. May's call puts blended technical/royalty fees around **4.0-4.5% of sales**, so continuity is not evidence of cost relief. [AUTOAXLES | FY27 | news theme | news, 29 April; AUTOAXLES | Q4FY26 | overall_summary | concall, 22 May 2026]

**Positive themes:** demand recovery and product commercialisation. **Negative themes:** demand/volume sensitivity and product-mix/export limitations. child_count was not exposed in these theme records; support cannot be ranked by that measure.

### Recent news | 29 April-5 August 2026
- **5 August:** June-quarter results ? ?517 crore operating revenue and ?45.6 crore profit; neutral-labelled earnings report.
- **19 May:** March-quarter results ? ?664 crore operating revenue, ?53.9 crore profit, final dividend recommendation **?32/share**; positive-labelled. These are historical comparators, not current Q1 figures or a newly paid dividend.
- **29 April:** Meritor services agreement extension to 30 April 2027; mainly neutral-labelled.

[AUTOAXLES | Q1FY27 / Q4FY26 / FY27 | news themes | news, respective dates]

The five returned rows reduce to **three distinct developments** after removing duplicated May and April records. No recent broker reports indexed were returned, so no broker ratings, targets or corroboration can be supplied.

### Key watchpoint / next catalyst
**Phase-1 commissioning around December 2026**, as guided in May, is the next dated operating milestone retrieved; it has not been confirmed completed. Watch the conversion of the 40% progress statement into installed/commissioned capacity and whether underlying margin survives without one-off support. A separate Q1 negative-theme passage uses approximately ?527/?669 crore ?revenue?, unlike operating revenue ?516.8/?664.3 crore; the basis is unresolved, so it is not used for the operating-revenue calculation. [AUTOAXLES | Q4FY26 | overall_summary | concall, 22 May; AUTOAXLES | Q1FY27 | overall_summary / neg_theme | concall, 10 August 2026]

---
Skill: latest-update
Why: Single ticker AUTOAXLES; latest cross-source developments and earnings implications within 10 March-10 September 2026.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "latest-update"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~989 tokens
3. `get_earnings_data` `{"ticker": "AUTOAXLES", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}`
   - intent: retrieve management evidence
   - indexes: concall-summaries, concall-themes; buckets: not exposed in response
   - returned: 14 result items / ~4,598 tokens
4. `get_news_data` `{"ticker": "AUTOAXLES", "mode": "filter", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}`
   - intent: retrieve dated news evidence
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 5 result items / ~728 tokens
5. `get_broker_data` `{"ticker": "AUTOAXLES", "since_date": "2026-03-10"}`
   - intent: retrieve broker recommendations and estimates
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~20 tokens
Total calls: 5
Estimated cost: ~$0.06 [input ~12.9k tokens × $3/1M + output ~1.5k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/AUTOAXLES_01.json).

---

## AUTOAXLES_02

AUTOAXLES: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker AUTOAXLES; detailed Q1FY27 financial review and source/metric reconciliation; in-window disclosures only.
Selected skill(s): financial-deep-dive.

## Financial Analysis: AUTOAXLES | Q1FY27

**Reported margins improved sharply, but one-off support and incomplete financial statements prevent a fully normalised earnings review.** The source is the **10 August 2026 call**, with historical context from the **22 May 2026 call**. PPT not available: raw tables failed with NoSuchBucket, both presentation searches were empty, and no broker reports were returned.

### Key financial metrics
| Metric | Q1FY27 | Comparator in the recent call | Basis |
|---|---:|---|---|
| Revenue from operations | ?516.8 crore | Not returned as an exact prior-period table | ?5,168 million / 10 |
| Other income | ?10.3 crore | ? | ?103 million / 10 |
| Total income, derived | ?527.1 crore | About ?669 crore prior quarter discussed | Operating revenue + other income |
| EBITDA | ?70.2 crore | ? | ?702 million / 10 |
| EBITDA margin | 13.6% | 12.4% Q4FY26; 9.7% Q1FY26 | +120 bps QoQ; +390 bps YoY |
| EBIT margin | About 12% | About +100 bps QoQ; nearly +200 bps YoY | Call's approximate figure; no EBIT amount retrieved |
| Profit figure in processed call | ?45.5 crore | ? | ?455 million; see OCI caveat below |
| Figure described as ?net of OCI? | ?45.2 crore | ? | Not a normalised PAT measure |
| EPS | About ?30 | ? | Call-reported approximate figure |
| Other expenses | ?81.3 crore | ? | ?813 million / 10 |
| CFO / spent capex / FCF / net debt | Not retrieved for Q1 | ? | Cannot infer from EBITDA |

[AUTOAXLES | Q1FY27 | child / parent / cluster | concall, 10 August 2026 | pp.2-3]

The retrieved records do not explicitly identify standalone versus consolidated perimeter. These numbers are therefore labelled **call-reported, perimeter unverified**, and should not be doubled or presented as two distinct reporting bases.

### Reported versus recurring
Raw materials were approximately **65% of sales**, aided by favourable product mix and a small one-off. Employee expenses eased after workforce normalisation and prior settlement effects, while LPG, tooling and consumables remained cost pressures under negotiation. The one-off benefit is not quantified, so no defensible adjusted EBITDA/PAT can be calculated. [AUTOAXLES | Q1FY27 | child / parent | concall, 10 August | pp.2-3]

The call's ?45.5 crore and ?45.2 crore ?net of OCI? wording requires the original statement: OCI is not an ordinary adjustment to recurring profit. If ?45.5 crore were PAT, its margin on operating revenue would be **8.80%**; if ?45.2 crore were the relevant profit figure, it would be **8.75%**. These conditional calculations illustrate the uncertainty and are not a substitute for classifying PAT and total comprehensive income correctly. Likewise, the processed phrase ?profit for the year? appears within a Q1 discussion and should not be extrapolated as a full-year outcome. [AUTOAXLES | Q1FY27 | pos_theme / parent | concall | pp.2-3]

### Operating metrics and investment
Management described phase-1/phase-1(a) capex as nearly **40% complete**, with a planned **25-30% capacity uplift** to meet demand over two to three years. Completion is not commissioning or utilisation, and no unit-capacity table or segment volume breakdown was retrieved. [AUTOAXLES | Q1FY27 | overall_summary | concall, 10 August 2026]

May disclosed FY26 capex above **?70 crore**, around **60-70% of committed investments deployed**, and **?30 crore net cash generated after investments**. These are historical flow/progress measures, not Q1 net cash on the balance sheet or a net-debt balance. [AUTOAXLES | Q4FY26 | cluster | concall, 22 May 2026]

### Guidance and reconciliation
- **Revenue basis explains much of an apparent disagreement:** ?516.8 crore operating revenue plus ?10.3 crore other income equals **?527.1 crore**, consistent with the discussion's roughly ?527 crore revenue. The latter is best read as total income, an inference from arithmetic. Its ?669 crore prior-quarter comparator should be kept on the same basis. [AUTOAXLES | Q1FY27 | child | concall | pp.2,6]
- **PAT versus EBITDA target:** management's **7.5-8.5% margin band is explicitly PAT**, not EBITDA. It does not conflict directly with 13.6% EBITDA. The current quarter's one-offs and profit/OCI ambiguity prevent a clean recurring-PAT-versus-target conclusion. [AUTOAXLES | Q1FY27 | parent | concall | pp.6-7]
- **Technical fees are already deducted:** May management said operating margins include technical/royalty fees, generally **4.0-4.5% of revenue** depending on mix. Subtracting the fee again would double count it. [AUTOAXLES | Q4FY26 | child / parent | concall | p.16]
- **FY26 adjusted-margin extraction does not reconcile:** the returned annual theme lists revenue ?2,177.7 crore, EBITDA ?269.2 crore and an approximately ?12 crore exceptional adjustment, yet states adjusted EBITDA margin around 10.6%. Simple subtraction gives `(269.2?12)/2,177.7 = 11.81%`, not 10.6%. The adjustment's annualisation/basis is unresolved, so 10.6% should not be used as a verified normalised comparator. [AUTOAXLES | Q4FY26 | cluster / neg_theme | concall, 22 May 2026]

Management declined precise five-year EBITDA guidance in May and tied future margin improvement to efficiency, capex and demand. That is a conditional outlook, not a quantitative commitment already delivered. [AUTOAXLES | Q4FY26 | plan | concall, 22 May 2026]

The remaining gaps are the original profit/OCI classification, reporting perimeter, adjustment schedule, balance sheet, cash flow, segment metrics and broker estimates. No PPT/broker consistency claim is possible with missing sources.

---
Skill: financial-deep-dive
Why: Single ticker AUTOAXLES; detailed Q1FY27 financial review and source/metric reconciliation; in-window disclosures only.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "financial-deep-dive"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~1,108 tokens
3. `get_raw_document` `{"ticker": "AUTOAXLES", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}`
   - intent: retrieve complete source disclosure
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~39 tokens
4. `get_presentation_data` `{"ticker": "AUTOAXLES", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
5. `get_earnings_data` `{"ticker": "AUTOAXLES", "quarter": "Q1", "fy": "FY27", "query": "revenue operations total income EBITDA EBIT PAT cash flow debt one off adjusted margin standalone consolidated", "top_k": 12}`
   - intent: retrieve management evidence
   - indexes: concall-themes, concall-chunks, concall-summaries; buckets: not exposed in response
   - returned: 12 result items / ~4,131 tokens
6. `get_presentation_data` `{"ticker": "AUTOAXLES", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
7. `track_over_time` `{"ticker": "AUTOAXLES", "query": "revenue margin guidance one off recurring benefit cash debt", "quarters_back": 2, "sources": ["concall"], "top_k": 6}`
   - intent: track guidance and outcomes over time
   - indexes: concall-themes, concall-chunks; buckets: not exposed in response
   - returned: 2 result items / ~3,642 tokens
8. `get_broker_data` `{"ticker": "AUTOAXLES", "quarter": "Q1", "fy": "FY27", "since_date": "2026-03-10"}`
   - intent: retrieve broker recommendations and estimates
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~20 tokens
Total calls: 8
Estimated cost: ~$0.08 [input ~15.5k tokens × $3/1M + output ~2.0k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/AUTOAXLES_02.json).

---

## AUTOAXLES_03

AUTOAXLES: Track phase-1 and phase-1(a) capacity expansion, including completion, commissioning and expected capacity uplift. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker AUTOAXLES; named phase-1 and phase-1(a) capacity programme, dated completion-versus-commissioning and uplift evidence within 10 March-10 September 2026.
Selected skill(s): entity-tracker.

## Entity Deep Dive: Phase-1 / Phase-1(a) expansion (AUTOAXLES)

**The evidence supports partial implementation and some production, not full commissioning of the promised capacity uplift.** The relevant disclosures are the **22 May 2026 Q4FY26 call** and **10 August 2026 Q1FY27 call**. Older discovery results dated February 2026 or 2025 are excluded. PPT and WTT were absent from discovery; the historical timeline request timed out, so the sequence below uses the dated discovery evidence.

### Timeline
| Disclosure | Evidence | What it establishes |
|---|---|---|
| 22 May, p.7 | ?Phase 1 and 1A capacity expansion is scheduled to be completed by end-December 2026.? | An explicit prospective completion date, still ahead as of 10 September. |
| 22 May, p.17 | ?Company has completed phase 1 of its capex cycle.? Parent context says the next phase is targeted by December | A conflicting phase description in the same call; may refer to different capex tranches, but that is not demonstrated. |
| 22 May | FY26 capex above ?70 crore; 60-70% of committed investments deployed; current facility sizing supports roughly ?2,700 crore sales | Historical expenditure/progress and revenue-capacity context, not a count of installed axles per year. |
| 10 August, p.4 | About 40% of phase-1/phase-1(a) investment complete and some production underway | Partial implementation plus initial output; no separate completion percentage for each phase. |
| 10 August | Expected capacity increase about 25-30%, depending on product mix | Target physical capability, not realised sales growth or a verified commissioned uplift. |

[AUTOAXLES | Q4FY26 | child / pos_theme | concall, 22 May 2026 | pp.7,17; AUTOAXLES | Q1FY27 | child / cluster | concall, 10 August 2026 | p.4]

Quoted lines are exact wording in the processed tool evidence; original transcript authentication was not available.

### What has happened versus what remains promised
Management reports that **some production has started** and **about 40% of the relevant investment has been completed**. Those are stronger progress indicators than merely repeating a plan. Nevertheless, neither statement proves that the whole programme is installed, commissioned at rated capacity or customer-qualified. The disclosed **25-30% uplift** is still an expectation, with product mix explicitly affecting it. [AUTOAXLES | Q1FY27 | child / cluster | concall, 10 August | p.4]

The December 2026 completion commitment is **pending, not missed**, at the 10 September assessment date. The report of phase 1 already completed in May must be reconciled with May's phase 1/1A December schedule and August's 40% investment progress. I would not infer that progress regressed from 60-70% to 40%: the earlier percentage refers to committed investments and the later percentage to a named phase grouping, with different potential denominators. [AUTOAXLES | Q4FY26 | child / pos_theme | concall, 22 May | pp.7,17; AUTOAXLES | Q1FY27 | child | concall, 10 August | p.4]

### Earnings mechanism and next milestones
The programme aims to serve demand previously constrained by capacity, prepare for stronger Q4 demand and add automation for safety, quality and productivity. Higher throughput can spread fixed costs, but new capacity does not create orders; operating leverage depends on demand, product mix and utilisation. The 25-30% capacity target should therefore not be translated into an identical revenue or earnings forecast. [AUTOAXLES | Q1FY27 | child / pos_theme / cluster | concall, 10 August | p.4]

May management discussed a subsequent investment decision in six to nine months, contingent on domestic/export conditions; a broader summary uses six to eighteen months. This is a conditional future decision window rather than committed commissioned capacity. [AUTOAXLES | Q4FY26 | parent / pos_theme | concall, 22 May | p.7]

### Cross-source confidence and verdict
Discovery's news hits concerned an April services-agreement extension, **not the capacity project**, and were duplicates. They do not confirm commissioning. No PPT table, engineering milestone, absolute capacity baseline, commissioning date, incremental production volume or WTT deviation_assessment was retrieved. Several parent themes have child_count 2-3 and are weakly supported; repeated call excerpts are not independent corroboration.

The primary uncertainty is the **definition of phases and completion denominators**, followed by commissioning and utilisation. A decisive update would state, separately for phase 1 and 1(a), spent/committed capex, installed and commissioned units, customer qualification, rated annual capacity and actual output. Until then, the appropriate assessment is partial progress with December completion still pending, rather than a delivered 25-30% uplift.

---
Skill: entity-tracker
Why: Single ticker AUTOAXLES; named phase-1 and phase-1(a) capacity programme, dated completion-versus-commissioning and uplift evidence within 10 March-10 September 2026.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "entity-tracker"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~997 tokens
3. `search_across_sources` `{"ticker": "AUTOAXLES", "query": "phase 1 phase 1a capacity expansion completion commissioning uplift", "top_k": 5}`
   - intent: discover cross-source entity evidence
   - indexes: concall-summaries, news-themes, concall-themes, concall-chunks; buckets: not exposed in response
   - returned: 17 result items / ~5,416 tokens
4. `track_over_time` `{"ticker": "AUTOAXLES", "query": "phase 1 phase 1a completed December commissioning capacity 25 30 percent", "quarters_back": 2, "sources": ["concall"], "top_k": 8}`
   - intent: track guidance and outcomes over time
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~10 tokens
Total calls: 4
Estimated cost: ~$0.06 [input ~13.0k tokens × $3/1M + output ~1.5k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/AUTOAXLES_03.json).

---

## AUTOAXLES_04

AUTOAXLES: What are the three most important risks to earnings over the next two quarters? Explain the mechanism, recent evidence, management mitigation and a measurable early-warning indicator. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker AUTOAXLES; three earnings risks for the next two reporting quarters (Q2FY27 and Q3FY27), using 10 March-10 September 2026 disclosures, with mechanisms and indicators.
Selected skill(s): risk-radar.

## Risk Brief: AUTOAXLES | Q2FY27-Q3FY27 watchlist, as of 10 September 2026

**The main risks are weak volumes, unrecovered conversion-cost inflation, and failure to turn new products/capacity into incremental earnings.** This ranking is analyst judgment from the May and August calls; it is not a quantified probability forecast.

| Risk | Earnings mechanism and recent evidence | Management mitigation | Measurable early-warning indicator |
|---|---|---|---|
| **1. Domestic demand and utilisation weakness** | August management expects industry volumes 5-10% below last year, with best case flat; monsoons and logistics/geopolitical conditions remain headwinds. May reported utilisation falling from over 90% in Q4 to 70-80% in April-May. Lower throughput weakens revenue and fixed-cost absorption. | Preserve/grow share of business, maintain exports and convert festive/post-monsoon demand. | Monthly M&HCV/OEM production YoY and company volume/market-share trend; sustained utilisation below the disclosed 70-80% range would be an analyst warning, not company guidance. |
| **2. Conversion costs outrun customer recovery** | LPG, tooling and consumables costs increased and were absorbed while negotiations continued. These are distinct from steel/casting/forging costs largely covered by pass-through arrangements; lagged recovery can still compress quarterly margins. | Back-to-back commodity pricing; negotiate conversion-cost recovery; productivity measures and completed furnace electrification to reduce LPG disruption. | Conversion/other expenses as % of operating revenue, outstanding unrecovered costs and lag to price true-up; a rising ratio despite stable mix/volumes would signal pressure. |
| **3. Product transition and capacity execution deliver less incremental profit than expected** | May said new capacity should become operational around December and that near-term gains would rely mainly on new OEM-linked products, with some cannibalisation acknowledged. Launch sales can replace older SKUs rather than add net revenue; delayed availability or weak mix can defer operating leverage. | Deliberate new-product pricing, targeted capacity/technology investment and operational productivity. | Commissioning milestones against December guidance; new-SKU revenue less lost legacy-product revenue; utilisation/ROCE after capacity enters service. A missed milestone or no net mix benefit would challenge the thesis. |

Risk 1 sources: [AUTOAXLES | Q1FY27 | neg_theme / child | concall, 10 August 2026 | p.14; AUTOAXLES | Q4FY26 | neg_theme / parent | concall, 22 May 2026 | p.6]. Risk 2: [AUTOAXLES | Q1FY27 | neg_theme / pos_theme / parent | concall, 10 August | p.12; AUTOAXLES | Q4FY26 | pos_theme / parent | concall, 22 May | p.8]. Risk 3: [AUTOAXLES | Q4FY26 | parent | concall, 22 May | p.13]. The indicators are proposed monitoring measures, not values already observed after the disclosures.

### Evidence and trajectory
The clearest current cost-risk wording is: **?Management indicated these costs were being absorbed while negotiations continued?** in the returned cost-pressure theme. Demand evidence states: **?Monsoon conditions were identified as a key headwind, while exports and sales are viewed as a potential opportunity to stay steady or stronger.?** These quote processed tool evidence, not authenticated original transcript wording. [AUTOAXLES | Q1FY27 | neg_theme / child | concall, 10 August | p.14]

| Risk | May disclosure | August disclosure | Assessment |
|---|---|---|---|
| Demand weakness | Softer April-May and lower utilisation | Industry contraction still expected | Recurs across two recent quarters; outlook is less negative, not proven worsening |
| Cost pressure | Inflation/pass-through timing and productivity focus | Conversion costs absorbed; recovery negotiations ongoing | Recurs across two quarters; mitigation evident, full recovery unverified |
| Product/capacity conversion | December readiness and cannibalisation discussed | Current risk retrieval does not give a matching milestone update | Forward execution risk; current completion unverified in this case |

The negative theme's phrase ?outlook has deteriorated? conflicts with its own move from a 15-20% expected decline to a 5-10% decline. The underlying numbers imply **improvement relative to the earlier forecast, while still forecasting contraction**; I do not classify this as escalating solely from the theme label. [AUTOAXLES | Q1FY27 | neg_theme / child, parent context | concall, 10 August | p.14]

### Confidence and source gaps
The history tool reports two quarters with concall evidence, zero with WTT or PPT. That is insufficient for the playbook's three-quarter persistence or four-quarter systemic classification; earlier out-of-window calls are not imported to manufacture persistence. Relevant parent records have child_count 3-4 and are **weakly supported** under the playbook; the negative-theme records themselves omit child_count.

The analyst-theme array was empty, although returned Q&A context discusses margin expectations and volume/capacity sensitivity. No distinct analyst-versus-management discrepancy can be established. News confirmation was not invoked because the required three-quarter persistence/escalation threshold was not met; market corroboration is therefore unassessed. Of the three risks, capacity/product execution has the weakest current-quarter confirmation and should be treated as a watchpoint rather than a reported failure.

---
Skill: risk-radar
Why: Single ticker AUTOAXLES; three earnings risks for the next two reporting quarters (Q2FY27 and Q3FY27), using 10 March-10 September 2026 disclosures, with mechanisms and indicators.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "risk-radar"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~841 tokens
3. `get_earnings_data` `{"ticker": "AUTOAXLES", "quarter": "Q1", "fy": "FY27", "content": ["themes_negative", "evidence", "themes_analyst"], "top_k": 12}`
   - intent: retrieve management evidence
   - indexes: concall-themes, concall-chunks; buckets: not exposed in response
   - returned: 7 result items / ~2,248 tokens
4. `search_across_sources` `{"ticker": "AUTOAXLES", "query": "weak industry demand cost inflation margins one off capacity execution", "quarters_back": 2, "top_k": 5}`
   - intent: discover cross-source entity evidence
   - indexes: concall-themes; buckets: not exposed in response
   - returned: 2 result items / ~2,942 tokens
Total calls: 4
Estimated cost: ~$0.06 [input ~12.6k tokens × $3/1M + output ~1.6k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **resolved**; quality score 96.25/100. [Full judgment](judgments/AUTOAXLES_04.json).

---

## AUTOAXLES_05

AUTOAXLES: How did the stock react to its latest Q1FY27 results versus NIFTY 50 over the next five trading sessions? Establish the actual announcement date and distinguish observed relative returns from causal explanations. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker AUTOAXLES versus NIFTY 50; factual Q1FY27 event-date and five-session price reaction; no causal attribution; exact quarter supplied.
Selected skill(s): quick-lookup.

News dated **5 August 2026** reports AUTOAXLES' June-quarter results, making that the supported event date here, although the original exchange announcement time was not retrieved and the news record was ingested on 6 August. [AUTOAXLES | Q1FY27 | June-Quarter Financial Results | news, 5 August 2026]
The next five observed trading sessions were **6, 7, 10, 11 and 12 August**, with closes of **?1,851.9, ?1,843.0, ?1,814.5, ?1,795.9 and ?1,805.9**, respectively. [AUTOAXLES | Q1FY27 | daily OHLCV | get_stock_prices, 6-12 August 2026]
From the 5 August close of **?1,940**, the five-session price return was **?6.91%** (`1,805.9/1,940?1`); using the pre-event 4 August close of **?1,875** instead gives **?3.69%**, showing why announcement timing and baseline matter. [AUTOAXLES | Q1FY27 | daily OHLCV | get_stock_prices, 4-12 August 2026]
**The NIFTY 50 series was not retrieved within the quick-lookup two-data-call ceiling, so relative return cannot be supplied**; it would require subtracting the index return over the identical baseline/end dates.
These are observed unadjusted-close price changes, not a demonstrated causal effect of earnings, and corporate-action adjustments, total returns and intraday announcement timing remain unverified.

---
Skill: quick-lookup
Why: Single ticker AUTOAXLES versus NIFTY 50; factual Q1FY27 event-date and five-session price reaction; no causal attribution; exact quarter supplied.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "quick-lookup"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~1,217 tokens
3. `get_news_data` `{"ticker": "AUTOAXLES", "mode": "filter", "date_from": "2026-07-01", "date_to": "2026-09-10", "top_k": 10}`
   - intent: retrieve dated news evidence
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~138 tokens
4. `get_stock_prices` `{"mode": "by_ticker", "ticker": "AUTOAXLES", "start_date": "2026-08-04", "end_date": "2026-08-14", "limit": 20}`
   - intent: retrieve requested evidence
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 9 result items / ~431 tokens
Total calls: 4
Estimated cost: ~$0.03 [input ~8.3k tokens × $3/1M + output ~0.6k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 72.5/100. [Full judgment](judgments/AUTOAXLES_05.json).

---

## COROMANDEL_01

COROMANDEL: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker COROMANDEL; recent cross-source changes, earnings implications and next catalyst within 10 March-10 September 2026.
Selected skill(s): latest-update.

## COROMANDEL ? Latest Update | 10 September 2026

### Last earnings call: Q1FY27 | Broadcast 31 July 2026
**Market-share gains and new acid capacity are being offset by weak farm demand, higher input costs and subsidy cash tied up in receivables.** The latest returned summary does not provide Q1 revenue/EBITDA/PAT totals, so FY26's ?31,827 crore consolidated revenue disclosed in May is historical context only, not a current-quarter figure. [COROMANDEL | Q1FY27 / Q4FY26 | overall_summary | concall, 31 July / 15 May 2026]

Five developments matter most:

1. **Volume declined but market share improved.** Fertiliser volumes fell **9% YoY to 10 lakh tonnes**, while primary share rose **18% to 22%** and point-of-sales share reached **16%**. Differentiated products helped positioning, but share gains in a shrinking market do not guarantee higher absolute revenue or earnings. [COROMANDEL | Q1FY27 | overall_summary | concall, 31 July 2026]
2. **The Q2 input-cost reset is adverse.** Phosphoric acid settled at **US$1,700/tonne for Q2 versus US$1,360 in Q1**, a **25% increase**. Higher ammonia and sulphur costs add pressure; management says the roughly **10% NBS increase** does not cover the surge. Per-tonne economics therefore remain under pressure despite improved operating integration. [COROMANDEL | Q1FY27 | overall_summary | concall, 31 July 2026]
3. **Subsidy receivables grew materially.** Outstanding subsidy at June-end was **?3,254 crore**, versus **?2,168 crore at FY26 year-end** in the May disclosure: a calculated **?1,086 crore, or 50.1%, increase**. That ties up cash and helps explain management's emphasis on completing current projects and cash generation before adding new fertiliser capacity. [COROMANDEL | Q1FY27 | overall_summary | concall, 31 July; COROMANDEL | Q4FY26 | neg_theme | concall, 15 May 2026]
4. **Backward integration moved into operation.** The July call says commissioned sulphuric- and phosphoric-acid plants stabilised and supported supply. This improves supply security and may reduce bought-in acid exposure, but does not eliminate sulphur/ammonia cost or subsidy risk; utilisation and realised savings are not quantified in this retrieval. [COROMANDEL | Q1FY27 | overall_summary | concall, 31 July 2026]
5. **Non-subsidy diversification is becoming more consequential to the thesis.** Specialty nutrients, crop protection and retail posted strong growth, and retail exceeded **1,200 outlets**. Nuvama's latest returned report emphasises non-subsidy profitability potentially reaching **50% of EBITDA** as a target underlying its longer-term thesis, not a current mix fact. Execution could reduce subsidy dependence, but the earnings contribution remains a forecast sensitivity. [COROMANDEL | Q1FY27 | overall_summary | concall, 31 July; broker: Nuvama Institutional Equities, 24 July 2026]

**Positives:** market share and plant execution, drawn from the summary because themes_positive returned empty. **Negatives:** weather/affordability and working-capital/input-cost exposure. child_count was not exposed, so theme support cannot be scored under the playbook.

### Recent news | 7 May-22 June 2026
- **22 June:** HR/business-integration and organisational execution article; positive-labelled, but no quantified near-term earnings impact.
- **10 June:** proposed FY27 fertiliser-subsidy increase to **?1.71 lakh crore** and an approximately 5% stock rise reported; positive-labelled. This was a reported proposal, not proof of enacted rates or cash received by Coromandel.
- **7 May:** March-quarter consolidated operating revenue **?6,004 crore**, PAT **?140 crore**, and final dividend **?2/share**; news reports a 3.74% share decline. These are historical quarter figures, and the price move is the news report's observation, not independently calculated here.

[COROMANDEL | FY27 / Q4FY26 | news themes | news, respective dates]

Five returned rows represent **three distinct stories** after removing duplicates. No July-September news was returned; the latest management narrative therefore cannot be fully tested against contemporaneous news.

### Latest returned broker view | 24 July 2026
**Nuvama: Buy; TP ?2,951; report CMP ?1,983; implied upside 48.81%** (`2,951/1,983?1`). The range and mean across the one latest broker are both ?2,951, not a broad street consensus. The older **8 May** report also had TP ?2,951 (previous TP ?3,291); it is superseded for the current broker snapshot, and the response's two Buy entries represent two reports from **one broker**. [COROMANDEL | Q1FY27 / Q4FY26 | broker: Nuvama Institutional Equities, 24 July / 8 May 2026]

Nuvama's catalysts include improved subsidy support, lower raw-material costs, plant ramp-up, non-subsidy growth and faster receivable collection; its risks are the failure of those conditions, adverse weather, supplier disruption and FX losses. The July report predates the **31 July call**, so it cannot be assumed to incorporate that call, and its CMP is not a 10 September market quote. [COROMANDEL | Q1FY27 | broker: Nuvama Institutional Equities, 24 July 2026]

### Next catalyst / key watchpoint
**A further NBS/subsidy decision and actual collections**, alongside Q2 evidence of acid-plant utilisation and unit margins, are the next economic tests; no confirmed decision date was retrieved. June's subsidy optimism and July's continuing under-recovery are a real tension, not evidence that the proposed budget increase solved the problem. Improved monsoon/acreage can support volume, but margins and cash require cost recovery as well. [COROMANDEL | FY27 | news theme, 10 June; Q1FY27 | overall_summary | concall, 31 July; broker: Nuvama, 24 July 2026]

---
Skill: latest-update
Why: Single ticker COROMANDEL; recent cross-source changes, earnings implications and next catalyst within 10 March-10 September 2026.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "latest-update"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~989 tokens
3. `get_earnings_data` `{"ticker": "COROMANDEL", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}`
   - intent: retrieve management evidence
   - indexes: concall-summaries, concall-themes; buckets: not exposed in response
   - returned: 6 result items / ~2,182 tokens
4. `get_news_data` `{"ticker": "COROMANDEL", "mode": "filter", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}`
   - intent: retrieve dated news evidence
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 5 result items / ~1,099 tokens
5. `get_broker_data` `{"ticker": "COROMANDEL", "since_date": "2026-03-10"}`
   - intent: retrieve broker recommendations and estimates
   - indexes: wm-brokers; buckets: not exposed in response
   - returned: 30 result items / ~12,984 tokens
Total calls: 5
Estimated cost: ~$0.10 [input ~23.8k tokens × $3/1M + output ~1.7k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/COROMANDEL_01.json).

---

## COROMANDEL_02

COROMANDEL: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker COROMANDEL; detailed Q1FY27 financials with reporting-perimeter, nonrecurring and cross-source reconciliation; disclosures within 10 March-10 September 2026.
Selected skill(s): financial-deep-dive.

## Financial Analysis: COROMANDEL | Q1FY27

**Consolidated income grew, but EBITDA and PAT declined; acquisition/consolidation effects complicate the comparison.** The primary evidence is the **31 July 2026 call**. PPT not available: raw tables failed with NoSuchBucket and financial/operating slides returned empty; the guidance-history tool timed out.

### Key financial metrics
| Metric | Q1FY27 consolidated | Year-ago comparator quoted in July | Interpretation |
|---|---:|---:|---|
| Total income | ?8,215 crore | ?7,126 crore | +15.28% calculated; management rounded to 15% |
| Revenue from operations | Not separately retrieved | ? | Do not relabel total income as operating revenue |
| EBITDA | ?761 crore | Decline stated at 3% YoY | Input costs exceeded subsidy recovery |
| EBITDA / total income, calculated | 9.26% | ? | Denominator is total income, not a verified reported operating margin |
| Net profit / PAT | ?382 crore | ?502 crore | ?23.90% calculated |
| PAT / total income, calculated | 4.65% | 7.04% | ?239 bps, subject to perimeter comparability |
| EBIT / total depreciation / interest / tax | Not retrieved in full | ? | No complete EBITDA-to-PAT bridge |
| CFO / spent capex / FCF | Not retrieved | ? | Collections are not total operating cash flow |
| Gross debt / cash / net debt | Not retrieved | ? | No balance-sheet net-debt calculation |

[COROMANDEL | Q1FY27 | child / exec | concall, 31 July 2026 | p.7]

No standalone statement was returned. The consolidated numbers cannot be substituted for standalone results, and there is insufficient evidence to report a standalone/consolidated reconciliation by amount.

### Operating and segment metrics
Fertiliser volumes were **10 lakh tonnes, down 9% YoY**, while primary share rose **18% to 22%** and point-of-sales share reached **16%**. Subsidy business accounted for **77% of revenue and 48% of EBITDA** in the retrieved commentary; the latter implies a 52% residual contribution if the categories exhaust the total, but does not establish a sustainable long-run mix. [COROMANDEL | Q1FY27 | overall_summary / child | concall, 31 July | p.7]

Retail revenue grew **85% YoY**, with profitable stores rising to **76% from 61%** and network size above **1,200 outlets**. NACL revenue was **?383 crore**, with EBITDA **?41 crore**, up **9%**, and margin around **11% versus 8%**; ?41/?383 implies 10.70%, consistent with the rounded 11%. Lower export volumes and price pressure moderated NACL revenue. These are subsidiary/operating-business metrics, not additional amounts to add to consolidated totals. [COROMANDEL | Q1FY27 | child, parent context | concall | pp.5-6; overall_summary]

### Cash conversion and near-term economics
Subsidy collections were **?1,392 crore during the quarter**, yet June-end subsidy receivables remained **?3,254 crore**. Prompt collection of some claims can coexist with a large outstanding balance; neither amount proves positive CFO or lower net debt without the full working-capital bridge. [COROMANDEL | Q1FY27 | child, parent context / overall_summary | concall, 31 July | p.7]

Q2 phosphoric acid was settled at **US$1,700/tonne**, versus **US$1,360 in Q1**: +25%. Higher sulphur and ammonia costs were not fully reflected in the roughly **10% NBS increase**, which explains why higher realisations and income did not protect profit. Newly commissioned acid plants had stabilised, but no unit savings or utilisation figure was returned. [COROMANDEL | Q1FY27 | overall_summary | concall, 31 July 2026]

### Reported, adjusted and consolidation effects
- **NACL base effect:** prior-year Q1 excluded NACL, which became a subsidiary on **8 August 2025**, according to the July disclosure. The 15% income growth is therefore not a like-for-like organic growth measure. [COROMANDEL | Q1FY27 | child | concall | p.7]
- **Depreciation is not all new capex:** management attributes the increase mainly to mining/overburden amortisation and merger-related intangibles; only **?16-18 crore** of the increase was attributed to fresh capex, with about **?20 crore** NACL intangible amortisation. These figures do not constitute the whole depreciation line. [COROMANDEL | Q1FY27 | child, parent context | concall | p.12]
- **BMCC bridge is incomplete:** returned passages variously describe roughly **?30 crore** as a gap/net effect associated with BMCC mining-cost amortisation booked below EBITDA. This supports a distinction between EBITDA and post-amortisation profitability, but not an exact adjustment of ?30 crore to PAT or an automatic nonrecurring add-back. [COROMANDEL | Q1FY27 | child | concall | pp.13-14]

No Q1 exceptional-item schedule or adjusted-earnings reconciliation was retrieved. Acquisition amortisation may continue; ?noncash? does not mean ?one-off,? and reported EBITDA/PAT cannot be certified as recurring merely by adding it back.

### Broker view and consistency check
**Nuvama, 24 July 2026: Buy, TP ?2,951, report CMP ?1,983**; one broker, with a single-point TP range/average of ?2,951 and **48.81% report-date upside**. The thesis rests on subsidy normalisation, integration and non-subsidy growth; the same report flags high input costs, insufficient NBS support, weather, execution, supplier and FX risks. [COROMANDEL | Q1FY27 | broker: Nuvama Institutional Equities, 24 July 2026]

The retrieved broker output has no FY27/FY28 revenue, EBITDA or EPS estimate table, so no earnings-versus-estimate beat/miss can be calculated. Its expectation of non-subsidy EBITDA potentially reaching 50% is a forecast narrative dated before the July call, whereas the July call's subsidy EBITDA share of 48% is a current-quarter mix claim; different dates/perimeters and sustainability must be checked before calling this a contradiction or completed long-term target.

No PPT-versus-call numerical reconciliation is possible. Management's forward emphasis is better subsidy support and cash generation while completing existing projects, not an available quantified revenue/margin guidance series. The remaining gaps are standalone results, full profit bridge, revenue-from-operations, cash flow/net debt, adjusted-earnings schedules and broker estimates.

---
Skill: financial-deep-dive
Why: Single ticker COROMANDEL; detailed Q1FY27 financials with reporting-perimeter, nonrecurring and cross-source reconciliation; disclosures within 10 March-10 September 2026.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "financial-deep-dive"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~1,108 tokens
3. `get_raw_document` `{"ticker": "COROMANDEL", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}`
   - intent: retrieve complete source disclosure
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~39 tokens
4. `get_presentation_data` `{"ticker": "COROMANDEL", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
5. `get_earnings_data` `{"ticker": "COROMANDEL", "quarter": "Q1", "fy": "FY27", "query": "standalone consolidated revenue EBITDA PAT cash flow net debt exceptional adjusted financial results", "top_k": 15}`
   - intent: retrieve management evidence
   - indexes: concall-chunks, concall-summaries; buckets: not exposed in response
   - returned: 15 result items / ~5,108 tokens
6. `get_presentation_data` `{"ticker": "COROMANDEL", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}`
   - intent: cross-check presentation metrics
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~1 tokens
7. `track_over_time` `{"ticker": "COROMANDEL", "query": "revenue margin guidance subsidy receivables capex cash", "quarters_back": 2, "sources": ["concall"], "top_k": 5}`
   - intent: track guidance and outcomes over time
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~10 tokens
8. `get_broker_data` `{"ticker": "COROMANDEL", "quarter": "Q1", "fy": "FY27", "since_date": "2026-03-10"}`
   - intent: retrieve broker recommendations and estimates
   - indexes: wm-brokers; buckets: not exposed in response
   - returned: 17 result items / ~7,471 tokens
Total calls: 8
Estimated cost: ~$0.09 [input ~20.3k tokens × $3/1M + output ~2.1k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/COROMANDEL_02.json).

---

## COROMANDEL_03

COROMANDEL: Track the new sulphuric-acid and phosphoric-acid plants, including ramp-up, input-cost exposure and subsidy receivables. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: COROMANDEL; named acid-plant initiatives, promises versus delivery, input costs and subsidy cash conversion; publications 10 March-10 September 2026.
Selected skill(s): entity-tracker.

**The sulphuric-acid ramp-up is supported by management's July update; full phosphoric-acid stabilisation and the economic payback remain unproven.** Commissioning has improved supply resilience, but it has not insulated Coromandel from sulphur inflation or subsidy-related cash pressure.

| Publication / observation | Promise or reported outcome | Assessment |
|---|---|---|
| 15 May, Q4FY26 call | March commissioning of a 2,000 tonnes/day sulphuric-acid unit and 650 tonnes/day phosphoric-acid unit, approximately 200,000 tonnes/year phosphoric capacity, at Kakinada. Trial runs ongoing; desired operating capacity expected from April-May. | A retrospective commissioning statement and a ramp-up target, not proof of full sustained output. [COROMANDEL | Q4FY26 | child/parent | concall, 15 May 2026 | p.4] |
| 31 July, Q1FY27 call | Sulphuric acid at rated capacity, captive power as planned; phosphoric acid still stabilising with new technology to optimise rock usage. | Sulphuric milestone delivered on management evidence. The more specific phosphoric qualification overrides the general wording that both plants were stabilised. No achieved phosphoric utilisation percentage or sustained daily output was returned. [COROMANDEL | Q1FY27 | child/cluster | concall, 31 July 2026 | p.4] |
| Nuvama report dated 24 July | New acid capacity addresses approximately 60% of acid requirements, retaining import flexibility; phosphoric processing output about 120,000 tonnes in Q1, roughly flat YoY, as sulphur use was deliberately optimised. | Backward integration is partial. The production figure is total processing output, not incremental output from the new unit. [COROMANDEL | Q1FY27 | theme | Nuvama, 24 July 2026 | pp.4-5] |

**Input-cost exposure persists.** The July call put Q2 phosphoric acid at US$1,700/tonne versus US$1,360 in Q1: a calculated 25% increase. It reported ammonia/sulphur pressure inadequately covered by subsidy rates and additional domestic/global sulphur sourcing efforts. Nuvama describes sulphur as still elevated and a roughly 10% NBS increase that preceded the subsequent raw-material shock. Captive acid reduces dependence on purchased acid but still requires sulphur and rock; it does not eliminate commodity or policy exposure. [COROMANDEL | Q1FY27 | parent | concall, 31 July 2026 | p.4] [COROMANDEL | Q1FY27 | theme | Nuvama, 24 July 2026 | pp.4-5]

**Cash conversion deteriorated across the reported quarter ends.** The 15 May call reports March-end subsidy receivables of Rs2,168 crore; the July material reports Rs3,254 crore at June-end. That is a calculated increase of Rs1,086 crore, or 50.1%. Q1 subsidy receipts of Rs1,392 crore versus Rs1,300 crore in the prior-year comparator show collections occurred, but do not establish that collections kept pace with claims. No full opening-balance/claims/collections reconciliation or ageing schedule was returned. The May source also contains an approximately Rs2,199 crore sequential figure without a sufficiently clear endpoint; I use its explicit March-end Rs2,168 crore rather than silently reconcile the difference. [COROMANDEL | Q4FY26 | parent | concall, 15 May 2026 | p.9] [COROMANDEL | Q1FY27 | theme | Nuvama, 24 July 2026 | p.7]

**What is still a promise:** nutrient EBITDA per tonne moving from about Rs5,000 to Rs6,500 at steady state depends on both full commercialisation and normalising input prices; the Rs1,500 difference is not an achieved plant saving. The adjacent granulation project moved from a December 2026 target in May to a Q4 commissioning reference in July: this may imply a later FY27 quarter, but the returned extracts do not explain or reconcile the change. Neither should be marked delivered. Track phosphoric utilisation/output, sulphur consumption and procurement cost, nutrient EBITDA per tonne, and subsidy receivable ageing/collections to assess economic delivery. [COROMANDEL | Q1FY27 | theme | Nuvama, 24 July 2026 | p.7] [COROMANDEL | Q4FY26 | theme | Nuvama, 8 May 2026 | p.7] [COROMANDEL | Q1FY27 | child | concall, 31 July 2026 | p.4]

Evidence limits: March 6 commissioning news and pre-March 10 documents returned by discovery were excluded; March commissioning here is explicitly a retrospective statement in a May publication. Recent evidence covers two quarters, not a long delivery history. Discovery returned no WTT or presentation source, so there is no deviation_assessment or independent PPT verification. Parent evidence counts of 2-4 are weak under the playbook, and repeated chunks are not independent confirmations. Nuvama's report metadata says 24 July but page 4 calls itself Q1FY27 conference-call takeaways, while the call metadata says 31 July: this chronology inconsistency prevents precise event sequencing and independent corroboration claims. The tracker labels the topic `new` despite returning two quarters; I use the dated records instead of treating that label as an initiation date.

---
Skill: entity-tracker
Why: COROMANDEL; named acid-plant initiatives, promises versus delivery, input costs and subsidy cash conversion; publications 10 March-10 September 2026.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "entity-tracker"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~997 tokens
3. `search_across_sources` `{"ticker": "COROMANDEL", "query": "new sulphuric acid phosphoric acid plants ramp up sulphur input cost subsidy receivables", "top_k": 5}`
   - intent: discover cross-source entity evidence
   - indexes: concall-summaries, concall-themes, wm-brokers, news-themes, concall-chunks; buckets: not exposed in response
   - returned: 25 result items / ~12,654 tokens
4. `track_over_time` `{"ticker": "COROMANDEL", "query": "new sulphuric phosphoric acid plants commissioning ramp up subsidy receivables outstanding", "quarters_back": 2, "sources": ["concall", "broker"], "top_k": 5}`
   - intent: track guidance and outcomes over time
   - indexes: concall-themes, concall-chunks, wm-brokers; buckets: not exposed in response
   - returned: 2 result items / ~13,322 tokens
Total calls: 4
Estimated cost: ~$0.12 [input ~33.5k tokens × $3/1M + output ~1.5k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 95/100. [Full judgment](judgments/COROMANDEL_03.json).

---

## COROMANDEL_04

COROMANDEL: Does recent news support or contradict the latest management narrative? Compare the same topics and dates, and distinguish lack of news coverage from agreement. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: COROMANDEL; management-versus-news comparison for latest Q1FY27 narrative, restricted to publications 10 March-10 September 2026.
Selected skill(s): narrative-divergence.

**Recent retrieved news partly supports management's account of input-cost and subsidy pressure, but it does not independently verify the latest operating claims. There is no demonstrated same-period contradiction.** The strongest apparent tension is June optimism about proposed subsidy support versus the July call's report that implemented support remained insufficient; these describe different stages of the policy process.

| Same topic | Latest management narrative: 31 July, Q1FY27 | News within the requested window | Assessment |
|---|---|---|---|
| Input costs and subsidy adequacy | Phosphoric acid for Q2 at US$1,700/tonne versus US$1,360 in Q1; roughly 10% NBS increase still insufficient; June-end subsidy outstanding Rs3,254 crore. | 10 June reports a proposed increase in FY27 fertiliser subsidy allocation to Rs1.71 lakh crore to meet international-price/import-cost inflation, with an approximately 5% stock rise. | Supports the cost/policy exposure. A proposal and an earlier share-price reaction do not establish final approval, disbursement or resolution by July. [COROMANDEL | Q1FY27 | overall_summary | concall, 31 July 2026 | p.n/a] [COROMANDEL | Q1FY27 | news theme | Government Fertiliser Subsidy Increase, 10 June 2026 | p.n/a] |
| Profit performance | Q1 consolidated EBITDA down 3% YoY to Rs761 crore; PAT Rs382 crore versus prior-year comparator Rs502 crore. | 7 May reports March-quarter operating revenue Rs6,004 crore, PAT Rs140 crore, final dividend Rs2/share and a 3.74% share decline. | Different reporting quarters: Q4FY26 news cannot confirm or contradict Q1FY27 results. Price reaction alone does not identify the cause of investor concern. [COROMANDEL | Q1FY27 | neg_theme | Margin Compression and Profit Decline, concall, 31 July 2026 | p.n/a] [COROMANDEL | Q4FY26 | news theme | March-Quarter Financial Results & Dividend, 7 May 2026 | p.n/a] |
| Market share, capacity and diversification | Fertiliser volumes down 9% YoY to 10 lakh tonnes but primary share 22% versus 18%; commissioned acid plants supporting supply; specialty nutrients, crop protection and retail growing. | 22 June leadership/HR feature describes farmer orientation, business integration and AI initiatives. | Broad strategic overlap only. The feature supplies no matching market-share, plant-output or segment-growth verification. [COROMANDEL | Q1FY27 | overall_summary | concall, 31 July 2026 | p.n/a] [COROMANDEL | Q1FY27 | news theme | Strategic HR and Business Integration, 22 June 2026 | p.n/a] |
| Monsoon and affordability | Deficient rainfall, weak reservoirs and cautious farmer demand; management hopes improving rain narrows acreage gaps. | No matching dated weather/demand report in the retrieved company news. | Coverage gap, not agreement or an unacknowledged risk: management explicitly discussed the risk. [COROMANDEL | Q1FY27 | neg_theme | Adverse Weather and Weak Farm Demand, concall, 31 July 2026 | p.n/a] |

The dated news query returned five rows but only **three distinct date/theme stories**, dated 7 May-22 June; two duplicates were removed conceptually. None is after the 31 July call. Although `compute_trend=true` was requested, this filter response supplied no trajectory. I cannot infer improving or deteriorating current news sentiment from these sparse, different-topic observations.

**Tool signal, with a material window caveat:** after one timeout, `analyze_divergence` returned `overall_signal: "aligned"`; `flags: []` (verbatim). Management label was `neutral`, P_ratio 0.25 and N_ratio 0.35; news average-positive 0.582 and average-negative 0.132. However, the tool supplied no news dates and its top themes include December-quarter announcements and a peer-comparison item. Those averages and the alignment label cannot be accepted as a March-September, same-topic result. No divergence flags were returned; that is not evidence of agreement where recent coverage is absent. [COROMANDEL | Q1FY27 | computed comparison | analyze_divergence, retrieved 10 September 2026 | p.n/a]

Management's retrieved summary balances capacity/share gains against acknowledged margin and demand pressure; empty positive-theme arrays do not erase those positives. Investment implication: the subsidy news identifies a possible policy catalyst, but the later management evidence still requires actual cost recovery and cash collection. The current retrieval offers no independent post-call validation of recovery, and no defensible basis for declaring either broad market scepticism or comprehensive narrative alignment. No broker call was added because the six-call budget was used to recover the failed core comparison.

---
Skill: narrative-divergence
Why: COROMANDEL; management-versus-news comparison for latest Q1FY27 narrative, restricted to publications 10 March-10 September 2026.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "narrative-divergence"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~854 tokens
3. `analyze_divergence` `{"ticker": "COROMANDEL", "quarter": "Q1", "fy": "FY27"}`
   - intent: compare management and market narratives
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~10 tokens
4. `get_news_data` `{"ticker": "COROMANDEL", "mode": "filter", "date_from": "2026-03-10", "date_to": "2026-09-10", "compute_trend": true, "top_k": 30}`
   - intent: retrieve dated news evidence
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 5 result items / ~1,099 tokens
5. `get_earnings_data` `{"ticker": "COROMANDEL", "quarter": "Q1", "fy": "FY27", "content": ["summary", "themes_positive", "themes_negative"], "since_date": "2026-03-10", "top_k": 15}`
   - intent: retrieve management evidence
   - indexes: concall-summaries, concall-themes; buckets: not exposed in response
   - returned: 3 result items / ~998 tokens
6. `analyze_divergence` `{"ticker": "COROMANDEL", "quarter": "Q1", "fy": "FY27"}`
   - intent: compare management and market narratives
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~256 tokens
Total calls: 6
Estimated cost: ~$0.05 [input ~9.8k tokens × $3/1M + output ~1.6k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **resolved**; quality score 96.25/100. [Full judgment](judgments/COROMANDEL_04.json).

---

## COROMANDEL_05

COROMANDEL: Give a current quant profile covering quality, momentum, valuation, technicals, surveillance and liquidity. Show each observation date and explain any conflicting signals. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: COROMANDEL; quantitative profile across quality, momentum, valuation, technicals, surveillance and liquidity; observations available as of 10 September 2026 within the requested six-month window.
Selected skill(s): quant-profile.

**Coromandel's latest available factors favour value and quality, but the price trend is weak. Liquidity is unavailable, and surveillance freshness cannot be verified.** These are observations from different dates, not a single live September 10 snapshot.

| Factor, rebalance 4 September 2026 | Score | Returned percentile rank, converted to % | Bucket | Interpretation under deployed playbook |
|---|---:|---:|---:|---|
| Quality | 0.9908 | 43.49% | 3/4 | Strong / above average |
| Momentum | 0.5911 | 23.98% | 2/4 | Neutral / average |
| Relative strength (RS) | 0.5355 | 16.95% | 1/4 | Weak |
| Value | 1.5725 | 74.35% | 4/4 | Strongest bucket |
| STG | 1.2113 | 46.67% | 3/4 | Strong |

Sector is Materials; snapshot market capitalisation is Rs57,097 crore. Quality, momentum and value use four available metrics each; RS and STG use one each. [COROMANDEL | rebalance 4 September 2026 | factor snapshot | get_factor_scores | p.n/a]

**Rank/bucket qualification:** the playbook calls bucket 4 'top decile', but the returned value percentile is 74.35%, not 90% or higher; quality bucket 3 likewise accompanies 43.49%. The ranking universe or bucket transformation is not provided. I therefore preserve both fields and treat value as the provider's strongest bucket, rather than asserting an independently verified top-decile rank. Value is a relative composite signal, not proof of an absolute discount: this playbook did not retrieve current P/E, earnings estimates or a fair-value calculation. STG is left as the provider's factor label because its metric definition was not supplied. [COROMANDEL | rebalance 4 September 2026 | factor snapshot | get_factor_scores | p.n/a]

| Technical indicator | Observation on 9 September 2026 | Reading |
|---|---:|---|
| Distance from 52-week high | -19.13% | Materially below the peak |
| Distance from 200-day moving average | -6.38% | Weak long-term price position |
| 50-day / 200-day moving average | Rs2,020.08 / Rs2,093.04 | Shorter average below longer average |
| RSI, 14 days | 43.00 | Neither overbought nor oversold under 70/30 thresholds |
| One-year CAGR | -11.60% | Negative one-year price performance |
| Three-year CAGR | +20.36% | Stronger longer-term record, a different horizon |
| One-year / three-month volatility | 29.67% / 26.07% | Provider-reported volatility; methodology not exposed |
| Historical maximum drawdown to date | -35.08% | Historical worst decline, not current drawdown |
| Distance from all-time high | -27.20% | Current observation below historical peak |
| Relative strength versus NIFTY 50 | Missing (`null`) | Cannot quantify benchmark outperformance |

Technical calculation timestamp is 9 September 2026, 15:40:35; timezone was not supplied. The weak RS factor and negative price trend are directionally consistent, while neutral momentum and stronger value/quality show a mixed profile. Different factor inputs and observation dates prevent treating these as a mathematical contradiction. [COROMANDEL | observation 9 September 2026 | technical snapshot | get_stock_technicals | p.n/a]

**Surveillance:** the September 10 retrieval returns `clean`, with ASM=false and GSM=false. Both as-on dates are null, however, so the database response is not proof of exchange status on September 10 or of a publication within the requested window. It is an undated status observation that needs freshness verification before use. [COROMANDEL | observation date unavailable; retrieved 10 September 2026 | surveillance snapshot | get_surveillance_status | p.n/a]

**Liquidity:** unavailable. The endpoint failed with `UndefinedColumn` for `raw_turnover_mean_scaled_in_cr`; it returned no daily turnover, grade or lookback dates. I cannot label the stock liquid or assess execution capacity from market capitalisation alone. [COROMANDEL | retrieved 10 September 2026 | retrieval error | get_liquidity_profile | p.n/a]

The supported quant conclusion is a value/quality candidate with weak price confirmation, rather than a broad positive signal. Factor observations are six calendar days old and technicals one day old; both fall within the requested window. A current liquidity profile, dated surveillance status and valuation multiples remain necessary to turn this incomplete snapshot into an investability assessment.

---
Skill: quant-profile
Why: COROMANDEL; quantitative profile across quality, momentum, valuation, technicals, surveillance and liquidity; observations available as of 10 September 2026 within the requested six-month window.
Flow:
1. `health_check` `{}`
   - intent: verify service prerequisites
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~63 tokens
2. `get_skill_playbook` `{"skill_name": "quant-profile"}`
   - intent: load deployed routing playbook
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~950 tokens
3. `get_factor_scores` `{"ticker": "COROMANDEL"}`
   - intent: inspect factor observations
   - indexes: not exposed in response; buckets: 3, 2, 1, 4
   - returned: 0 result items / ~320 tokens
4. `get_stock_technicals` `{"ticker": "COROMANDEL"}`
   - intent: inspect technical observations
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~171 tokens
5. `get_surveillance_status` `{"ticker": "COROMANDEL", "check": "both"}`
   - intent: check surveillance
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 1 result items / ~99 tokens
6. `get_liquidity_profile` `{"ticker": "COROMANDEL"}`
   - intent: inspect trading liquidity
   - indexes: not exposed in response; buckets: not exposed in response
   - returned: 0 result items / ~144 tokens
Total calls: 6
Estimated cost: ~$0.05 [input ~8.2k tokens × $3/1M + output ~1.4k tokens × $15/1M | ±50%; self-estimated context].

Independent judgment: **partially_resolved**; quality score 88.75/100. [Full judgment](judgments/COROMANDEL_05.json).

---

## SHILPAMED_01

SHILPAMED: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: Single ticker SHILPAMED; latest multi-source developments; five-item analytical snapshot; publications 10 March–10 September 2026.

## SHILPAMED — Latest Update | 10 September 2026

Latest call: Q1FY27, broadcast 10 August 2026. Management describes record revenue and improving utilization as past investment monetizes. Five developments matter:

1. **Growth accelerated:** call revenue ₹469 crore, +43% YoY, gross margin 71%, EBITDA margin 30%. API revenue ₹260 crore (+15%), formulations ₹198 crore (more than doubled), biologics ₹52 crore (+42%). These total ₹510 crore; without an elimination/scope bridge they are not an additive consolidated breakdown. Earnings implication: richer mix and fixed-cost absorption support operating profit. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10]
2. **Nor-UDCA and specialty formulations support the pipeline:** management cites FY27 orders and planned Phase II studies, while Abraxane, Enzalutamide, Abiraterone and Rotigotine extend launches into FY28 and beyond. Future studies/launches are not delivered sales. [SHILPAMED | Q1FY27 | pos_theme | concall, 2026-08-10]
3. **European biologics opportunity widened:** 6 July news describes Orion's nivolumab biosimilar development/supply partnership: Shilpa develops and exclusively manufactures, Orion registers and sells. Milestone and supply revenue remain prospective and unquantified. A new biologics CEO took office 3 August, reported 8 August. [SHILPAMED | date-specific | news_theme | news, 2026-07-06 and 2026-08-08]
4. **Regulatory risk crystallized:** 18 August news reports a 29 July recall of 27,923 pemetrexed vials, four batches, for discoloration. The company reports no adverse events and expects no material financial effect; that assessment is not independent verification. Separately, the call reports Unicycive's complete response letter and planned third-quarter refiling. Different products, different risks. [SHILPAMED | date-specific | news_theme | news, 2026-08-18] [SHILPAMED | Q1FY27 | neg_theme | concall, 2026-08-10]
5. **Cash deployment and profit quality need scrutiny:** capex about ₹114 crore was mainly internally funded; management expects no major new biologics/albumin spending cycle for at least three years. Systematix says deferred-tax reversal materially boosted PAT, so reported profit growth cannot all be capitalized as recurring. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10] [SHILPAMED | Q1FY27 | recommendation/risk_factor | Systematix, 2026-08-05]

**Recent news, newest first:** 18 August recall (negative/neutral); 8 August leadership (positive); 6 August share price +5.5% (positive market move; cause unverified); 5 August June-quarter results (neutral); 6 July partnership (positive). Six returned rows contain a duplicate recall theme, leaving five unique themes. This is a sample, not exhaustive coverage. [SHILPAMED | date-specific | news_theme | news]

**Broker view:** Latest retrieved Systematix is labelled Buy, TP ₹635, report CMP ₹722: (635/722−1)×100 = −12.05%. The rating conflicts with downside arithmetic and the source filename; the extraction cannot be resolved here. Its 24 May Hold/₹481 is superseded. InCred's latest retrieved report is 6 April Buy/₹665, predating Q1. Latest-per-broker mean TP ₹650 and range ₹635–665 mix different dates, not a synchronized current consensus. The tool's ₹594 average mixes the superseded report and is not used. Report CMPs are not current prices. [SHILPAMED | Q1FY27/Q4FY26 | recommendation | Systematix, 2026-08-05; InCred, 2026-04-06]

**Key watchpoint / next catalyst:** Unicycive's planned third-quarter refiling is the next stated regulatory event; quarter convention and exact date are unspecified. Watch submission acceptance, recurring earnings and cash conversion after capex. The call's ₹469 crore revenue conflicts with 5 August news consolidated net sales ₹390 crore (₹3.9 billion); no basis bridge is available. News gives consolidated PAT ₹101 crore. Do not silently reconcile these. [SHILPAMED | Q1FY27 | overall_summary/neg_theme | concall, 2026-08-10] [SHILPAMED | Q1FY27 | news_theme | news, 2026-08-05]

PPT unavailable in discovery. Theme child_count absent, so support depth cannot be scored. Latest returned news is 18 August; absence of newer sampled themes does not prove nothing happened.

---
Skill: latest-update
Why: Single ticker SHILPAMED; latest multi-source developments; five-item analytical snapshot; publications 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "latest-update"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~989 tokens
  3. discover_data '{"ticker": "SHILPAMED", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~199 tokens
  4. get_earnings_data '{"ticker": "SHILPAMED", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries, concall-themes
     buckets: not exposed in response
     returned: 8 result items / ~2538 tokens
  5. get_news_data '{"ticker": "SHILPAMED", "mode": "filter", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}'
     intent: get news data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 6 result items / ~1276 tokens
  6. get_broker_data '{"ticker": "SHILPAMED", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: wm-brokers
     buckets: not exposed in response
     returned: 29 result items / ~13322 tokens
Total calls: 6
Estimated cost: ~$0.09 [input ~23.4k tokens × $3/1M + output ~1.1k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/SHILPAMED_01.json).

---

## SHILPAMED_02

SHILPAMED: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: SHILPAMED; Q1FY27 detailed financial review; reported/adjusted and consolidation reconciliation; publications 10 March–10 September 2026.

## Financial Analysis: SHILPAMED | Q1FY27

The 10 August call supports strong operating growth, but a complete financial review cannot be reconciled: raw PPT failed with NoSuchBucket, both financial and operating slide searches returned no rows, and the broker request timed out. The following are call-summary figures, not verified presentation/accounting tables. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10]

| Metric | Q1FY27 | Comparator / interpretation |
|---|---:|---|
| Revenue | ₹469 crore | +43% YoY as quoted in current call |
| Gross margin | 71% | Basis not separately defined |
| EBITDA margin | 30% | Rounded summary metric |
| EBITDA | Not separately disclosed | ₹469×30%=₹140.7 crore is only an implied estimate, not reported EBITDA |
| EBIT / PAT / adjusted PAT | Not retrieved | Do not infer from EBITDA |
| Operating/free cash flow | Not retrieved | Internal funding commentary is not a cash-flow statement |
| Net debt | Not retrieved for Q1 | No current number substituted from an older period |
| Capex | About ₹114 crore | Mainly internal accruals, per management |

All table observations: [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10].

**Operating metrics:** API revenue ₹260 crore (+15% YoY); formulations ₹198 crore (more than doubled); biologics ₹52 crore (+42%); more than 25 NCE programs. Segment sum ₹510 crore exceeds headline revenue by ₹41 crore. Possible intersegment eliminations or scope differences are not established by the returned evidence, so no fabricated bridge is presented. Consolidated versus standalone basis is not explicit in this summary; there is no standalone/consolidated comparison. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10]

**Management commentary:** richer product mix partly offset raw-material pressure. API has high utilization while biologics/formulations retain headroom. Management sees no major new biologics/albumin capex cycle for at least three years; this is a forecast, not proof that group capex ends. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10] [SHILPAMED | Q1FY27 | child | concall, 2026-08-10 | p.5]

**Guidance versus actual:** On 26 May, movement from about 29% toward 35% EBITDA margin was described as ambitious over 1–2 years, not immediate guidance. On 10 August, management expected the approximately 30% margin band to persist. The Q1 30% figure is not a miss against a binding 35% quarterly commitment. The May call declined numeric FY27 growth guidance; an investor's 40–50% suggestion must not become management guidance. [SHILPAMED | Q4FY26 | plan/child | concall, 2026-05-26 | p.7] [SHILPAMED | Q4FY26 | child | concall, 2026-05-26 | p.8] [SHILPAMED | Q1FY27 | child | concall, 2026-08-10 | p.9]

**Consistency and earnings quality:** PPT not available, broker retrieval failed, and the summary does not split recurring versus exceptional profit. Consequently reported/adjusted PAT, tax, segment eliminations, balance sheet and cash-flow reconciliation remain open. There is no evidence-backed basis to claim all profit recurring or quantify a normalization adjustment.

**Institutional ownership:** the exact 10 September snapshot returned fund_count 0 and aggregate_weight 0. That means no rows at that requested date, not proven absence of mutual fund ownership. [SHILPAMED | 2026-09-10 | holdings | get_mf_holdings]

The most useful next disclosure is the consolidated results statement with segment eliminations, tax bridge, cash-flow statement and net-debt reconciliation. No broker target or estimates are asserted from the failed request.

---
Skill: financial-deep-dive
Why: SHILPAMED; Q1FY27 detailed financial review; reported/adjusted and consolidation reconciliation; publications 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "financial-deep-dive"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1108 tokens
  3. discover_data '{"ticker": "SHILPAMED", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~199 tokens
  4. get_raw_document '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}'
     intent: get raw document for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~39 tokens
  5. get_presentation_data '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  6. get_earnings_data '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries
     buckets: not exposed in response
     returned: 1 result items / ~430 tokens
  7. get_presentation_data '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  8. track_over_time '{"ticker": "SHILPAMED", "query": "revenue margin guidance targets", "quarters_back": 2, "sources": ["concall"]}'
     intent: track over time for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 2 result items / ~3411 tokens
  9. get_broker_data '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  10. get_mf_holdings '{"mode": "by_stock", "ticker": "SHILPAMED", "as_of": "2026-09-10"}'
     intent: get mf holdings for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~28 tokens
Total calls: 10
Estimated cost: ~$0.04 [input ~10.3k tokens × $3/1M + output ~0.9k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 80.0/100. [Full judgment](judgments/SHILPAMED_02.json).

---

## SHILPAMED_03

SHILPAMED: Track the most material expansion or product-launch initiative discussed in its latest earnings call. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: SHILPAMED; identify and track the latest call's most material expansion/product launch; recent multi-quarter commitment evidence; publications 10 March–10 September 2026.

## Entity Deep Dive: SHILPAMED — initiative not established

I cannot identify the latest call's most material initiative from the evidence returned in this run. Health passed, but company discovery, cross-source search and a direct Q1FY27 earnings fallback all timed out. No company-specific financial or operating evidence was successfully returned for this question.

**Coverage:** no successfully retrieved concall quarters, PPT pages, WTT commitments or news themes. This is an access failure, not a finding that the company lacks expansion projects or delivery evidence.

**Timeline and commitment track record:** unavailable. It would be misleading to supply promised quantities, commissioning dates, launch status or a delivery score without the underlying disclosures. No pending commitment is classified as a miss.

**PPT cross-reference:** could not be attempted on an evidence-selected initiative because the source-discovery response failed. **Guidance evolution and trajectory:** not assessable.

The necessary next evidence is the latest call's dated initiative-specific plan, a dated realization/launch update, and a presentation or WTT cross-reference. Without those, neither completion nor slippage is established. No outside evidence or another answer's results were substituted.

---
Skill: entity-tracker
Why: SHILPAMED; identify and track the latest call's most material expansion/product launch; recent multi-quarter commitment evidence; publications 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "entity-tracker"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~997 tokens
  3. discover_data '{"ticker": "SHILPAMED", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  4. search_across_sources '{"query": "most material expansion product launch Nor-UDCA biologics albumin", "ticker": "SHILPAMED"}'
     intent: search across sources for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  5. get_earnings_data '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27", "content": ["summary", "themes_positive"], "top_k": 5}'
     intent: get earnings data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
Total calls: 5
Estimated cost: ~$0.02 [input ~6.1k tokens × $3/1M + output ~0.3k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **appropriate_abstention**; quality score 55.0/100. [Full judgment](judgments/SHILPAMED_03.json).

---

## SHILPAMED_04

SHILPAMED: What should I watch in the next results? Give five specific management questions anchored in the latest disclosed numbers, outstanding commitments and recent developments. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: SHILPAMED; next results after Q1FY27; five quantified management questions from latest commitments and recent news; disclosure window 10 March–10 September 2026.

## Earnings Preview: SHILPAMED — Q2FY27

Last reported quarter is Q1FY27; the next results/call date was not retrieved. The 10 August call reports revenue ₹469 crore, +43% YoY, 71% gross margin and 30% EBITDA margin, with API, formulation and biologics growth. Capex was about ₹114 crore, mainly internally funded; management expects EBITDA margin to stay around 30%. [SHILPAMED | Q1FY27 | overall_summary/plan | concall, 2026-08-10]

**Outstanding commitments:** maintain the approximately 30% EBITDA band; monetize existing biologics/formulations capacity without a major new biologics/albumin spending cycle for at least three years; monitor the partner's proposed Q3 Unicycive refiling after its FDA complete response letter. These are pending/forward-looking, not established misses. The exact refiling quarter convention and date are unspecified. [SHILPAMED | Q1FY27 | overall_summary/plan/neg_theme | concall, 2026-08-10]

**Persistent themes:** regulatory/commercial uncertainty is visible in both 26 May and 10 August calls. May commentary cited Jadcherla remediation awaiting re-audit, third-party supply for complex US products and limited near-term OLC revenue; August again flags regulatory delay and the CRL. Competition is also relevant: May commentary expected Nilotinib tender-cycle pressure mainly in FY28, not an automatic Q2FY27 collapse. [SHILPAMED | Q4FY26 | cluster | concall, 2026-05-26] [SHILPAMED | Q1FY27 | neg_theme/child | concall, 2026-08-10 | p.6]

**News since the last call:** only one unique theme returned, dated 18 August (two duplicate rows): the 29 July recall of 27,923 pemetrexed vials across four batches. The company said no adverse events and no expected material financial impact. Its sentiment fields are positive 0.10, negative 0.40, neutral 0.50; one duplicated event cannot establish a trajectory. This is concrete regulatory evidence, not proof of a material earnings charge. [SHILPAMED | date-specific | news_theme | news, 2026-08-18]

**Management credibility:** total_tracked 0, met 0, missed 0, delivery_rate null, no behavioral patterns returned. The denominator is zero, so no numerical delivery rate or high/low credibility grade can be computed. There are no deviation_assessment entries to quote. [SHILPAMED | retrieved coverage | scorecard | WTT]

Five management questions:

1. **Margin and revenue bridge:** “Against Q1 revenue ₹469 crore, gross margin 71% and EBITDA margin 30%, what are Q2 revenue, recurring EBITDA and the price/mix/raw-material bridge? API ₹260 crore + formulations ₹198 crore + biologics ₹52 crore sum to ₹510 crore: please reconcile the ₹41 crore difference and state consolidated versus standalone basis.” Monitor revenue, eliminations and EBITDA band. [SHILPAMED | Q1FY27 | overall_summary/plan | concall, 2026-08-10]
2. **Nor-UDCA conversion:** “You described a strong order trajectory but declined product-level sales. What were Q1 and Q2 dispatched volumes, recognized revenue, receivables and remaining firm orders, and when will the ongoing Phase IV study report?” No product-sales figure was disclosed in the retrieved August evidence; request it rather than invent it. [SHILPAMED | Q1FY27 | child | concall, 2026-08-10 | p.6]
3. **Capital and cash:** “After about ₹114 crore Q1 capex, what are Q2 capex, operating cash flow, free cash flow and net debt? What utilization uplift supports the statement that biologics/albumin need no major new investment cycle for three years?” Track cash conversion and facility utilization, not merely the number of pipeline programs. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10]
4. **Regulatory milestones:** “Has Unicycive refiled after the CRL; does Q3 mean calendar or financial Q3, and what is the dated submission/acceptance milestone? What remains open on Jadcherla's re-audit, and are partner revenue assumptions consistent with May's expectation of no meaningful FY27 OLC revenue?” Track regulator-confirmed milestones separately from projected commercialization. [SHILPAMED | Q4FY26 | cluster | concall, 2026-05-26] [SHILPAMED | Q1FY27 | neg_theme | concall, 2026-08-10]
5. **Recall exposure:** “For the 27,923 vials/four batches recalled on 29 July, what were the realized refund, inventory, remediation and lost-sales costs, and has any batch/product scope changed since the 18 August no-material-impact assessment?” Track actual provision and supply disruption; absence of reported adverse events does not quantify earnings impact. [SHILPAMED | date-specific | news_theme | news, 2026-08-18]

PPT is unavailable in discovery. The earnings request initially timed out, then recovered; actions retrieval returned only one plan, so the commitment list is not exhaustive. The broker step was optional and not used. Most theme child_count values are absent; the returned generic introductory parent has count 3 and is weak support, not evidence for a material risk.

---
Skill: earnings-preview
Why: SHILPAMED; next results after Q1FY27; five quantified management questions from latest commitments and recent news; disclosure window 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "earnings-preview"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  3. discover_data '{"ticker": "SHILPAMED", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~199 tokens
  4. get_skill_playbook '{"skill_name": "earnings-preview"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1010 tokens
  5. get_earnings_data '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27", "content": ["summary", "actions_planned", "themes_negative"]}'
     intent: get earnings data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  6. get_credibility_data '{"ticker": "SHILPAMED", "content": ["scorecard", "patterns"], "top_k": 30}'
     intent: get credibility data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~62 tokens
  7. search_across_sources '{"query": "key themes risks challenges", "ticker": "SHILPAMED", "quarters_back": 2}'
     intent: search across sources for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 2 result items / ~3573 tokens
  8. get_news_data '{"ticker": "SHILPAMED", "mode": "filter", "date_from": "2026-08-10", "date_to": "2026-09-10", "compute_trend": true, "top_k": 6}'
     intent: get news data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 2 result items / ~466 tokens
  9. get_earnings_data '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27", "content": ["summary", "actions_planned"], "top_k": 5}'
     intent: get earnings data for the parsed question
     indexes: concall-chunks, concall-summaries
     buckets: not exposed in response
     returned: 2 result items / ~576 tokens
Total calls: 9
Estimated cost: ~$0.05 [input ~11.0k tokens × $3/1M + output ~1.2k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **resolved**; quality score 96.25/100. [Full judgment](judgments/SHILPAMED_04.json).

---

## SHILPAMED_05

SHILPAMED: Write a detailed single-company investment brief: business drivers, latest financials, catalysts, risks, management credibility, broker expectations and valuation context. End with what would invalidate the thesis. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: SHILPAMED; detailed single-company investment brief and invalidation conditions; Q1FY27 baseline with disclosures 10 March–10 September 2026.

## Investment Brief: SHILPAMED | Q1FY27

### 1. Key finding
The operating thesis is monetization of specialty formulations, biologics and CDMO assets after heavy investment. Current price momentum strongly supports that narrative, but weak quality/value factors and nonrecurring tax benefits argue against treating headline earnings or price strength as proof of durable returns. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10] [SHILPAMED | Q1FY27 | recommendation | Systematix, 2026-08-05] [SHILPAMED | 2026-09-04 | factor_scores | quant]

### 2. Investment thesis and catalysts
Three drivers emerge: formulation revenue more than doubled to ₹198 crore; API revenue grew 15% to ₹260 crore with higher utilization; biologics grew 42% to ₹52 crore, supported by a pipeline of more than 25 NCE programs and biosimilar/NBE/ADC milestones. Programs and expected milestones are not all commercial products. Near-term broker catalysts include Nor-UDCA scale-up, US Bortezomib RTU share gains, European Rotigotine commercialization and biosimilar launches in India; OLC commercialization remains a forecast. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10] [SHILPAMED | Q1FY27 | catalyst | Systematix, 2026-08-05]

### 3. Risk factors
Execution across complex generics/505(b)(2), biologics and CDMO can delay utilization and operating leverage. Higher raw-material costs can absorb richer-mix benefits. Systematix specifically flags a deferred-tax reversal that materially lifted reported PAT and may not recur; no amount was retrieved to normalize it. May research also flagged competition in European Nilotinib and clinical-outcome risk for recombinant albumin. These are dated broker risks, not confirmed realized losses. Theme child_count was not available because the full earnings retrieval timed out; evidence depth cannot be rated. [SHILPAMED | Q1FY27 | risk_factor | Systematix, 2026-08-05] [SHILPAMED | Q4FY26 | risk_factor | Systematix, 2026-05-24]

### 4. Analyst scrutiny
The full analyst-Q&A facet failed to return, so no invented Q&A themes are attributed to analysts. Retrieved broker research tests utilization, product commercialization and regulatory execution. The material unresolved investor questions are recurring PAT after tax normalization, actual cash return on installed capital and launch-specific sales conversion. [SHILPAMED | Q1FY27 | recommendation/risk_factor | Systematix, 2026-08-05]

### 5. Financials
PPT not available — using the successfully recovered 10 August call summary: revenue ₹469 crore (+43% YoY), gross margin 71%, EBITDA margin 30%, capex about ₹114 crore primarily internally funded. Absolute EBITDA is not separately given; ₹469×30%=₹140.7 crore is only implied from a rounded margin. Reported/adjusted PAT, net debt and operating/free cash flow were not retrieved. Segment figures sum to ₹510 crore, ₹41 crore above headline revenue; no elimination or scope bridge is available. Consolidation basis is not explicit, so these cannot be presented as a reconciled consolidated segment table. Management expects no major new biologics/albumin spending cycle for at least three years, not zero group capex. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10]

### 6. Credibility
WTT returns total_tracked 0, met 0, missed 0, delivery_rate null and no behavioral patterns. A zero denominator supports neither 0% nor 100% delivery. There are no deviation assessments to quote and no valid management-quality grade. [SHILPAMED | retrieved coverage | scorecard | WTT]

### 7. News alignment
The divergence request timed out. No news evidence returned in this case, so alignment, P_ratio, sentiment gap and divergence flags are unavailable. Lack of a successful response is not market agreement.

### 8. Outlook and valuation context
On 4 September, quality percentile 0.1323 (13.23rd percentile, bucket 1), momentum 0.9908 (99.08th percentile, bucket 5), and value 0.3126 (31.26th percentile, bucket 2) create a marked quality/momentum conflict. On 9 September, distance from the 52-week high is 0%, distance above the 200-day average 103.6454%, RSI 72.6486 and one-year return/CAGR 132.833%; relative strength versus NIFTY is null, so no benchmark comparison is claimed. These observations support exceptional momentum while increasing sensitivity to an execution disappointment. [SHILPAMED | 2026-09-04 | factor_scores | quant] [SHILPAMED | 2026-09-09 | technicals | market database]

Latest retrieved Systematix is 5 August, labelled Buy with TP ₹635 versus report CMP ₹722, implying −12.05%; that is an unresolved rating/downside inconsistency, also reflected in the filename. Its May Hold/₹481 is superseded. InCred's latest retrieved Buy/₹665 is 6 April, predating Q1. Latest-per-broker mean ₹650, range ₹635–665, is an asynchronous descriptive range, not a current target-price recommendation. The response's ₹594 mean improperly mixes the superseded report. Current CMP and forecast EPS/EV inputs were not returned, so no defensible present P/E or independent target is calculated. [SHILPAMED | Q1FY27/Q4FY26 | recommendation | Systematix, 2026-08-05; InCred, 2026-04-06]

**What would invalidate the thesis:** persistent failure of formulation/biologics launches to convert into sales; utilization failing to improve despite existing capacity; sustained erosion below the approximately 30% EBITDA margin baseline without a funded recovery path; or capital needs materially exceeding the three-year biologics/albumin statement while recurring earnings and cash generation fail to improve. These are analyst-defined tests, not predictions. An investment recommendation is withheld: financial reconciliation, news alignment and surveillance checks are incomplete within the 12-call limit.

---
Skill: company-brief
Why: SHILPAMED; detailed single-company investment brief and invalidation conditions; Q1FY27 baseline with disclosures 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  2. get_skill_playbook '{"skill_name": "company-brief"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  3. discover_data '{"ticker": "SHILPAMED", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~199 tokens
  4. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  5. get_skill_playbook '{"skill_name": "company-brief"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1164 tokens
  6. get_earnings_data '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27", "content": ["summary", "themes_positive", "themes_negative", "themes_analyst", "evidence"], "top_k": 6}'
     intent: get earnings data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  7. get_credibility_data '{"ticker": "SHILPAMED", "content": ["scorecard", "patterns"]}'
     intent: get credibility data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~62 tokens
  8. analyze_divergence '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27"}'
     intent: analyze divergence for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  9. get_factor_scores '{"ticker": "SHILPAMED", "factors": ["quality", "momentum", "value"]}'
     intent: get factor scores for the parsed question
     indexes: not exposed in response
     buckets: 1, 2, 5
     returned: 1 result items / ~236 tokens
  10. get_stock_technicals '{"ticker": "SHILPAMED", "fields": ["dist_52wk_high", "dist_200d_ma", "rsi_14d", "cagr_1yr", "rel_strength_nifty50"]}'
     intent: get stock technicals for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~94 tokens
  11. get_broker_data '{"ticker": "SHILPAMED", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: wm-brokers
     buckets: not exposed in response
     returned: 29 result items / ~13322 tokens
  12. get_earnings_data '{"ticker": "SHILPAMED", "quarter": "Q1", "fy": "FY27", "content": ["summary"], "top_k": 3}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries
     buckets: not exposed in response
     returned: 1 result items / ~430 tokens
Total calls: 12
Estimated cost: ~$0.08 [input ~20.6k tokens × $3/1M + output ~1.4k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 81.25/100. [Full judgment](judgments/SHILPAMED_05.json).

---

## INDUSTOWER_01

INDUSTOWER: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: INDUSTOWER; five recent developments across latest earnings/news/brokers; disclosures 10 March–10 September 2026.

## INDUSTOWER — Latest Update | 10 September 2026

Last concall: Q1FY27, broadcast 3 August 2026. Management describes rising rental revenue, healthy cash generation and a strong order pipeline, with energy and renewal/equalization pressure limiting margins. Five developments matter:

1. **Growth and cash generation remained positive:** call gross revenue ₹8,430 crore (+4.6% YoY), core rental revenue +5.2%, free cash flow ₹1,440 crore. The 27 July news summary gives consolidated revenue from operations ₹8,431 crore and profit ₹1,746 crore. The ₹1 crore revenue difference is consistent with the call's rounded ₹84.3 billion versus news ₹84.31 billion, though accounting scope is not independently verified. [INDUSTOWER | Q1FY27 | overall_summary | concall, 2026-08-03] [INDUSTOWER | Q1FY27 | news_theme | news, 2026-07-27]
2. **Delivery visibility strengthened:** management cites tenancy gains, customer network expansion, expired-portfolio migration and tower/colocation additions; the order book supports the next three to four quarters. No order quantity or exact delivery schedule was returned. The earnings implication is more rental capacity if deliveries convert, not guaranteed booked revenue. Network uptime is 99.95%. [INDUSTOWER | Q1FY27 | overall_summary | concall, 2026-08-03]
3. **Energy efficiency improved but margins remained vulnerable:** solar access was added to roughly 3,700 sites and diesel consumption fell 13% despite higher loading. Monsoons and prior-year settlements pressured energy margins; management expects a stronger second half. Cost improvements and actual profitability must be measured separately. [INDUSTOWER | Q1FY27 | overall_summary | concall, 2026-08-03]
4. **Renewals dilute the operating growth:** renewal discounts and equalization on older FY21/FY22 bulk renewals offset new towers, colocations, escalators and 5G loading. This is a current earnings mechanism, not merely negative sentiment. July news relays Nomura's sensitivity: losing all Jio tenancies would cut FY28F EBITDA 9.2%/TP about ₹50, while a 20% renewal discount would cut EBITDA at most 7.8%/TP ₹45. These are broker scenarios, not outcomes. [INDUSTOWER | Q1FY27 | neg_theme | concall, 2026-08-03] [INDUSTOWER | FY28F scenario | news_theme | news citing Nomura, 2026-07-09]
5. **Capital allocation and financial leadership remain watchpoints:** 10 July news announces Abhishek Maheshwari as CFO. May's call announced ₹14/share final dividend within an approximately ₹3,700–3,800 crore distribution and gave no guaranteed minimum payout. July news relays Nomura's expectation of rising dividends and a 6.3% FY28F yield; it is not a board commitment. [INDUSTOWER | date-specific | news_theme | news, 2026-07-10 and 2026-07-09] [INDUSTOWER | Q4FY26 | overall_summary/neg_theme | concall, 2026-05-08]

**Positives:** rental/order-book growth and energy-efficiency progress come from the summary; the positive-theme array was empty, so no positive child_count is invented. **Negatives:** current renewal/equalization pressure; May's persistent negative energy margin (−3.6%, versus −5.2% prior-year comparator quoted in that disclosure) and capital-allocation uncertainty. Child counts absent; cannot grade evidence depth. [INDUSTOWER | Q1FY27/Q4FY26 | overall_summary/neg_theme | concall, 2026-08-03 and 2026-05-08]

**Recent news, newest first:** 27 July results (neutral); 10 July CFO appointment (neutral, duplicate removed); 9 July Nomura Buy/valuation (positive); 9 July Jio renewal sensitivity (positive framing of downside scenarios); 9 July expected shareholder/dividend changes (positive forecasts). The last item says Nomura expected Bharti to add 4.8% after July's blackout, on an existing 51.26% stake; no completion evidence was retrieved, so accumulation is not asserted. [INDUSTOWER | date-specific | news_theme | news]

**Broker consensus:** no recent full broker reports indexed in ticker or company-name retrieval. A news relay says Nomura Buy, TP ₹505, claimed 30% upside, trading 6.1× FY28F EV/EBITDA versus target 7.5×; this is a 9 July single-broker news quote, not current consensus or a verified current-price upside calculation. [INDUSTOWER | FY28F | news_theme | news citing Nomura, 2026-07-09]

**Key watchpoint / next catalyst:** next results should show order-book conversion and whether energy margins improve toward management's second-half expectation, while Jio renewal terms determine how much tenancy growth reaches earnings. Exact results/renewal dates are unavailable. News retrieval ended at 27 July despite a 10 September upper bound; that gap is not confirmation of no August/September news. PPT is unavailable. The broker/data gaps prevent a fully corroborated five-development update.

---
Skill: latest-update
Why: INDUSTOWER; five recent developments across latest earnings/news/brokers; disclosures 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "latest-update"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~989 tokens
  3. discover_data '{"ticker": "INDUSTOWER", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~150 tokens
  4. get_earnings_data '{"ticker": "INDUSTOWER", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries, concall-themes
     buckets: not exposed in response
     returned: 7 result items / ~2378 tokens
  5. get_news_data '{"ticker": "INDUSTOWER", "mode": "filter", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}'
     intent: get news data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 6 result items / ~868 tokens
  6. get_broker_data '{"ticker": "INDUSTOWER", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~20 tokens
  7. get_broker_data '{"company_name": "Indus Towers Ltd", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~20 tokens
Total calls: 7
Estimated cost: ~$0.05 [input ~9.5k tokens × $3/1M + output ~1.2k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/INDUSTOWER_01.json).

---

## INDUSTOWER_02

INDUSTOWER: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: INDUSTOWER; detailed Q1FY27 financial/operating review with accounting reconciliation; publications 10 March–10 September 2026.

## Financial Analysis: INDUSTOWER | Q1FY27

PPT not available: raw tables failed with NoSuchBucket, the financial-slide query returned no rows and the operating-slide query timed out. The 3 August call summary is the usable primary evidence; a full reported/adjusted financial reconciliation is not possible from it.

| Metric | Q1FY27 | Comparison / qualification |
|---|---:|---|
| Gross revenue | ₹8,430 crore | ₹84.3 billion; +4.6% YoY |
| Core rental revenue growth | 5.2% YoY | Absolute rental revenue not supplied |
| Free cash flow | ₹1,440 crore | ₹14.4 billion; calculation definition unavailable |
| EBITDA / EBIT | Amount unavailable | Summary says EBITDA improved YoY |
| EBITDA margin | Not quantified | Softened sequentially and YoY |
| PAT | Amount unavailable | Summary says improved YoY |
| Operating cash flow / net debt | Not retrieved | FCF does not establish either |

All table observations: [INDUSTOWER | Q1FY27 | overall_summary | concall, 2026-08-03].

**Operating metrics:** network uptime 99.95%; solar access added to roughly 3,700 sites; diesel consumption down 13% despite higher loading. The summary describes tenancy gains and tower/colocation additions but supplies neither site/tenant totals nor tenancy ratio. The revenue implication is more network capacity and lower diesel intensity, subject to actual contract economics. [INDUSTOWER | Q1FY27 | overall_summary | concall, 2026-08-03]

**Management commentary and guidance:** customer network expansion and expired-portfolio migration supported tenancies. The order book provides three-to-four-quarter visibility, while management expects a stronger second half after monsoon-related energy pressure. These are current forward expectations, not a delivery beat/miss against a quantified prior target: guidance-history retrieval timed out. [INDUSTOWER | Q1FY27 | overall_summary | concall, 2026-08-03]

**Reported versus adjusted; consolidation:** the summary mentions prior-year settlement items affecting energy-margin comparability but provides no amount, tax effect or normalized profit bridge. Consolidated versus standalone scope is not explicit, and no independent accounting table returned. I therefore cannot label all figures as consolidated, quantify recurring PAT or compute EBITDA margin from missing EBITDA. The required bridge is revenue by accounting basis, reported EBITDA less/plus separately disclosed adjustments, and reported PAT less one-offs/tax effects.

**PPT/call/broker consistency:** no numeric disagreement can be tested because PPT and broker evidence did not return. The ticker broker request timed out; company-name semantic fallback returned no rows. No broker estimates, current rating, target or valuation multiple are asserted. Absence of successful evidence is not agreement.

**Institutional ownership:** the exact 10 September MF snapshot returned fund_count 0 and aggregate_weight 0; this is an empty dated query, not proof of zero holdings. [INDUSTOWER | 2026-09-10 | holdings | get_mf_holdings]

The usable conclusion is modest top-line growth with positive FCF and improving energy efficiency, alongside unresolved margin comparability. Missing statements prevent the detailed earnings-quality, net-debt and segment reconciliation requested.

---
Skill: financial-deep-dive
Why: INDUSTOWER; detailed Q1FY27 financial/operating review with accounting reconciliation; publications 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "financial-deep-dive"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1108 tokens
  3. discover_data '{"ticker": "INDUSTOWER", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~150 tokens
  4. get_raw_document '{"ticker": "INDUSTOWER", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}'
     intent: get raw document for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~39 tokens
  5. get_presentation_data '{"ticker": "INDUSTOWER", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  6. get_earnings_data '{"ticker": "INDUSTOWER", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries
     buckets: not exposed in response
     returned: 1 result items / ~444 tokens
  7. get_presentation_data '{"ticker": "INDUSTOWER", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  8. track_over_time '{"ticker": "INDUSTOWER", "query": "revenue margin guidance targets", "quarters_back": 2, "sources": ["concall"]}'
     intent: track over time for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  9. get_broker_data '{"ticker": "INDUSTOWER", "quarter": "Q1", "fy": "FY27"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  10. get_broker_data '{"company_name": "Indus Towers Ltd", "query": "Q1FY27 financial estimates earnings revenue EBITDA PAT", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  11. get_mf_holdings '{"mode": "by_stock", "ticker": "INDUSTOWER", "as_of": "2026-09-10"}'
     intent: get mf holdings for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~28 tokens
Total calls: 11
Estimated cost: ~$0.03 [input ~6.9k tokens × $3/1M + output ~0.8k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 76.25/100. [Full judgment](judgments/INDUSTOWER_02.json).

---

## INDUSTOWER_03

INDUSTOWER: Track tower and colocation expansion, including tenancy growth, energy costs and delivery visibility. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: INDUSTOWER; tower/colocation expansion, tenancy and energy delivery tracking; Q4FY26–Q1FY27 disclosures inside 10 March–10 September 2026.

## Entity Deep Dive: Tower and colocation expansion (INDUSTOWER)

Coverage: concall 2 quarters, Q4FY26–Q1FY27; PPT 0; 14 WTT rows returned in focused verification, all dated 8 May and tagged Insufficient Evidence; no independent news evidence retrieved. The timeline tool labels trajectory “resolving”, but its persistence list is empty and its Q1 WTT list exactly repeats Q4 entries, so that label is not a verified completion assessment.

**8 May 2026, Q4FY26:** management reports 6,192 colocation additions, approximately 5.6% YoY colocation growth and service revenue +5.3%. Portfolio tenancy ratio is 1.62. It expects a second customer's onboarding to support colocation, but declines numeric tenancy guidance. Gross additions include relocations/transfers; they are not synonymous with organic new network sites. Energy baseline is −3.6% margin versus −5.2% prior-year comparator quoted in the May disclosure, with plans to add renewables, batteries and monitoring. [INDUSTOWER | Q4FY26 | cluster/parent | concall, 2026-05-08 | p.9] [INDUSTOWER | Q4FY26 | wtt_action | WTT, 2026-05-08]

**3 August 2026, Q1FY27:** incremental tenancy ratio is around 1.37, within the recent 1.3–1.4 range; colocations continue to outpace tower additions. This incremental ratio is a different metric from May's 1.62 portfolio ratio, so subtracting them would falsely imply a portfolio deterioration. Order visibility extends three to four quarters, but no order quantity or binding delivery schedule is returned. Management expects weather-related energy recovery. [INDUSTOWER | Q1FY27 | exec/parent | concall, 2026-08-03 | p.14] [INDUSTOWER | Q1FY27 | parent | concall, 2026-08-03 | p.16]

Actual energy progress is quantified: about 3,700 additional solar-access sites, approximately 46,000 total solar-enabled sites, 259 MW renewable capacity and diesel consumption down 13% YoY despite higher loading. Battery supply constraints slowed the lithium-ion replacement program. Battery investment shifts diesel operating expenditure toward capital infrastructure for which management expects customer compensation; lower diesel use does not by itself prove higher free cash flow or energy margin. [INDUSTOWER | Q1FY27 | pos_theme/cluster | concall, 2026-08-03] [INDUSTOWER | Q1FY27 | parent/child | concall, 2026-08-03 | p.4] [INDUSTOWER | Q1FY27 | child | concall, 2026-08-03 | p.15]

**Commitment record, verbatim:**

“To optimize energy costs management plans to reduce diesel dependence via greater renewable adoption, augment battery capacity, pursue operational efficiencies and deploy technology‑led monitoring to improve energy margins (energy margins have improved to negative 3.6% from negative 5.2% a year earlier).”

WTT assessment: “The original Q4FY26 commitment lists concrete levers (greater renewable adoption, augmented battery capacity, operational efficiencies, technology‑led monitoring) and includes a baseline metric (energy margins improved to -3.6% from -5.2%), but it does not state numeric targets, timelines, or specific capacity/dispatch goals. No later updates (parentChunk evidence) are provided, so there are no follow‑up numbers, dates, milestones, or scope changes to evaluate. Qualitatively the plan reads as strategy/intent without verifiable deliverables, and therefore the available updates do not demonstrate verifiable progress.” [INDUSTOWER | Q4FY26 | wtt_action | WTT, 2026-05-08]

This WTT row explicitly used zero future calls. The independently retrieved August energy metrics supply subsequent evidence outside that row's matching record: directional execution is supported, while a quantified margin target/timetable was never established. It would be wrong to convert Insufficient Evidence into a miss or to let the stale WTT matching suppress later evidence.

**Tenancy commitment assessment, verbatim:** “Quantitative evidence: None — the original commitment declined to provide tenancy‑ratio numeric guidance and there are no later updates (no parentChunk) supplying numbers, dates, or measurable milestones. Qualitative narrative: The commitment is primarily qualitative, stating intentions to monitor/mitigate customer concentration, seek tenancy growth across other customers, and expect improvement conditional on a second customer onboarding. Missing disclosure: Specific onboarding timing, concrete tenancy or co‑location metrics, and any verifiable progress are not provided, so no verifiable progress can be confirmed from the available statements.” [INDUSTOWER | Q4FY26 | wtt_action | WTT, 2026-05-08]

August supports ongoing colocation growth, but does not isolate second-customer onboarding, customer concentration change or exact net additions in this retrieval. Thus the direction is supported, the named cause and complete delivery denominator are unverified. Guidance remains conditional on customer capital/onboarding; no numeric escalation or missed deadline is established. PPT is unavailable, and related parent child_count values of 2–3 are weak support. Watch net new tenants after relocations, incremental versus portfolio tenancy, delivered backlog units, energy margin and battery delivery milestones.

---
Skill: entity-tracker
Why: INDUSTOWER; tower/colocation expansion, tenancy and energy delivery tracking; Q4FY26–Q1FY27 disclosures inside 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "entity-tracker"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~997 tokens
  3. discover_data '{"ticker": "INDUSTOWER", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~150 tokens
  4. search_across_sources '{"ticker": "INDUSTOWER", "query": "tower colocation expansion tenancy growth energy costs delivery visibility", "quarters_back": 2, "top_k": 5}'
     intent: search across sources for the parsed question
     indexes: concall-chunks, concall-themes, concall-wtt
     buckets: not exposed in response
     returned: 2 result items / ~7312 tokens
  5. track_over_time '{"ticker": "INDUSTOWER", "query": "tower colocation expansion tenancy growth energy costs delivery visibility", "quarters_back": 2, "sources": ["concall", "wtt"], "top_k": 5}'
     intent: track over time for the parsed question
     indexes: concall-chunks, concall-themes, concall-wtt
     buckets: not exposed in response
     returned: 2 result items / ~7691 tokens
  6. get_credibility_data '{"ticker": "INDUSTOWER", "query": "tower colocation expansion tenancy growth energy costs delivery visibility", "content": ["commitments"], "top_k": 30}'
     intent: get credibility data for the parsed question
     indexes: concall-wtt
     buckets: not exposed in response
     returned: 14 result items / ~5607 tokens
  7. get_earnings_data '{"ticker": "INDUSTOWER", "quarter": "Q1", "fy": "FY27", "query": "energy costs solar sites diesel reduction tower colocation additions", "content": ["evidence"], "top_k": 5}'
     intent: get earnings data for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 5 result items / ~1535 tokens
Total calls: 7
Estimated cost: ~$0.10 [input ~28.4k tokens × $3/1M + output ~1.3k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 95.0/100. [Full judgment](judgments/INDUSTOWER_03.json).

---

## INDUSTOWER_04

INDUSTOWER: Has management walked the talk on its material financial and operating commitments? Give a delivery assessment with the denominator, distinguish pending commitments from misses, and quote the strongest supporting and contrary evidence. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: INDUSTOWER; management delivery audit with denominator and pending/missed distinction; Q4FY26–Q1FY27 disclosures 10 March–10 September 2026.

## Management Quality: INDUSTOWER | Recent commitments

**Verdict: delivery rate cannot be calculated reliably.** The scorecard reports total_tracked 0, met 0, missed 0 and delivery_rate null. Separately, combined full/focused retrieval contains 12 distinct planned_action rows, all tagged Insufficient Evidence and all dated 8 May with num_future_calls 0. These are different denominators: zero evaluated met/missed cases versus 12 retrieved statements. Neither 0% delivery nor 12 misses is justified. Some rows are general outlook or industry context, not contractual promises. [INDUSTOWER | Q4FY26 | scorecard/wtt_action | WTT, 2026-05-08]

**Strongest supporting evidence:** “Solar access was added to roughly 3,700 sites during the quarter.” The August call also reports diesel consumption down 13% YoY and renewable capacity 259 MW. That supports execution of May's renewable/diesel-reduction intent. It does not prove the margin objective was achieved: August energy margin was slightly weaker YoY, energy revenue rose 9.5% QoQ with seasonal/pass-through effects, and battery supply constraints slowed replacement. [INDUSTOWER | Q1FY27 | cluster/parent/neg_theme | concall, 2026-08-03 | p.4]

**Strongest contrary evidence:** “battery supply constraints from geopolitical disturbances slowed progress in the quarter.” This is evidence of friction, not a quantified deadline miss, since a binding battery deployment target was not retrieved. The 3,700-site and diesel metrics demonstrate some progress despite that friction. [INDUSTOWER | Q1FY27 | parent | concall, 2026-08-03 | p.4]

**Cross-reference — energy:** management's May intention is supported directionally by August operating quantities, while the financial payoff is still pending. The WTT assessment remains quoted exactly, with its zero-later-call limitation:

“The original Q4FY26 commitment lists concrete levers (greater renewable adoption, augmented battery capacity, operational efficiencies, technology‑led monitoring) and includes a baseline metric (energy margins improved to -3.6% from -5.2%), but it does not state numeric targets, timelines, or specific capacity/dispatch goals. No later updates (parentChunk evidence) are provided, so there are no follow‑up numbers, dates, milestones, or scope changes to evaluate. Qualitatively the plan reads as strategy/intent without verifiable deliverables, and therefore the available updates do not demonstrate verifiable progress.” [INDUSTOWER | Q4FY26 | wtt_action | WTT, 2026-05-08]

That assessment describes missing matches inside WTT; it must not override the separate August evidence or be relabelled as a delivery miss.

**Cross-reference — dividend:** “The Board has decided to distribute the company’s full free cash flow by FY26, has recommended a final dividend of INR 14 per share, and intends to pursue a steady, progressive distribution policy going forward subject to working‑capital, debt and other conditions (the company reported free cash flow of INR 11.1 billion in Q4 and INR 37.6 billion for FY26 as context for this policy).”

“The original commitment is relatively specific and measurable: it states a timing (by FY26), a final dividend amount (INR 14 per share), an intent to distribute full free cash flow, and even provides free cash flow figures (INR 11.1 billion in Q4 and INR 37.6 billion for FY26) as context. There are no later updates provided in the matches, so no quantitative follow‑up (no confirmation of dividend payment, payment dates, or updated cash‑flow figures) and no subsequent qualitative commentary on execution or conditions. Because no parentChunk evidence is available, there is no verifiable progress and key disclosures are missing (confirmation of distribution, adherence to the FY26 timing, and details on working‑capital/debt conditions).” [INDUSTOWER | Q4FY26 | wtt_action | WTT, 2026-05-08]

Recommendation of ₹14/share is not proof of payment. The WTT phrase “by FY26” appears in a May post-year-end disclosure and needs source-level timing validation; it is not a defensible overdue-payment verdict. August FCF ₹1,440 crore establishes cash generation, not disbursement of that dividend. [INDUSTOWER | Q1FY27 | parent | concall, 2026-08-03 | p.6]

**Other outstanding issues:** roughly 70% growth/~25% maintenance capex orientation lacks a later actual-spend bridge; tenancy diversification lacks a customer-specific delivery measure in this case; supply-chain mitigation and African expansion remain insufficiently evidenced. The historical industry 5G statistics and government incentive scheme in WTT should not enter a company-promises denominator as achieved or missed commitments. [INDUSTOWER | Q4FY26 | wtt_action | WTT, 2026-05-08]

**Behavioral patterns and final assessment:** no scored behavioral patterns returned; no consistency_score above 0.7 can be asserted. The evidence supports partial operational execution and a substantial verification gap, not a High/Medium/Low credibility grade. Raw Q1 concall failed with File not found; financial PPT cross-reference returned no rows. A full denominator, original promise dates and actual dividend/capex/customer-delivery evidence remain missing.

---
Skill: credibility-audit
Why: INDUSTOWER; management delivery audit with denominator and pending/missed distinction; Q4FY26–Q1FY27 disclosures 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "credibility-audit"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1044 tokens
  3. discover_data '{"ticker": "INDUSTOWER", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~150 tokens
  4. get_raw_document '{"ticker": "INDUSTOWER", "quarter": "Q1", "fy": "FY27", "source": "concall"}'
     intent: get raw document for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~28 tokens
  5. get_credibility_data '{"ticker": "INDUSTOWER", "content": ["scorecard", "patterns", "narrative", "commitments"], "top_k": 50}'
     intent: get credibility data for the parsed question
     indexes: concall-wtt
     buckets: not exposed in response
     returned: 11 result items / ~4440 tokens
  6. get_earnings_data '{"ticker": "INDUSTOWER", "quarter": "Q1", "fy": "FY27", "content": ["summary", "evidence"], "query": "energy diesel reduction tenancy additions dividend payout capex delivery", "top_k": 8}'
     intent: get earnings data for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 8 result items / ~2183 tokens
  7. get_presentation_data '{"ticker": "INDUSTOWER", "quarter": "Q1", "fy": "FY27", "query": "energy diesel reduction tenancy additions dividend payout capex", "slide_type": "financial_data"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  8. get_credibility_data '{"ticker": "INDUSTOWER", "query": "dividend payment distribution free cash flow", "content": ["commitments"], "top_k": 10}'
     intent: get credibility data for the parsed question
     indexes: concall-wtt
     buckets: not exposed in response
     returned: 10 result items / ~3986 tokens
Total calls: 8
Estimated cost: ~$0.07 [input ~16.9k tokens × $3/1M + output ~1.3k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 95.0/100. [Full judgment](judgments/INDUSTOWER_04.json).

---

## INDUSTOWER_05

INDUSTOWER: List every available news theme for this company from 2026-08-01 through 2026-09-10 with dates. State whether the list is exhaustive and identify the three most material developments. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: INDUSTOWER; exhaustive dated news-theme listing for 1 August–10 September 2026; factual enumeration.

The metadata-only news lookup for **1 August–10 September 2026** returned **total 0 and an empty results array**, so there are no returned themes or dates to list. [INDUSTOWER | 2026-08-01–2026-09-10 | news themes | filter_vectors]

The query used top_k 1,000 and no semantic ranking; no result-cap truncation is indicated, but this establishes only an empty indexed response, not exhaustive real-world news coverage. With no themes in the specified window, I cannot identify three material developments or substitute older July items.

---
Skill: quick-lookup
Why: INDUSTOWER; exhaustive dated news-theme listing for 1 August–10 September 2026; factual enumeration.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "quick-lookup"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1217 tokens
  3. discover_data '{"ticker": "INDUSTOWER", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~150 tokens
  4. filter_vectors '{"source": "news", "ticker": "INDUSTOWER", "date_from": "2026-08-01", "date_to": "2026-09-10", "top_k": 1000}'
     intent: filter vectors for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~14 tokens
Total calls: 4
Estimated cost: ~$0.02 [input ~6.4k tokens × $3/1M + output ~0.1k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **appropriate_abstention**; quality score 63.75/100. [Full judgment](judgments/INDUSTOWER_05.json).

---

## STYL_01

STYL: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: STYL; five recent earnings/news/broker developments; latest Q1FY27 call with disclosures 10 March–10 September 2026.

## STYL — Latest Update | 10 September 2026

Latest call: Q1FY27, broadcast 31 July. Operating growth is being led by IoT and improved earnings leverage, while material costs and uncertain utilization constrain margin guidance. News and broker retrieval returned no evidence for the requested window, so these five developments are call-led, not independently cross-source corroborated.

1. **Earnings outgrew revenue:** Q1 revenue grew 21.1% YoY, EBITDA margin reached 25.1%, and PAT was ₹60 crore. Material cost was 58.34% of sales with pressure from materials, FX, freight and logistics; margin expansion therefore should not be projected mechanically. Absolute revenue/EBITDA and adjustment/consolidation bridges were not returned. [STYL | Q1FY27 | overall_summary | concall, 2026-07-31]
2. **IoT became the principal growth engine:** revenue +145% YoY and 18% of total revenue. RFID's traceability use cases span retail, logistics, pharmaceuticals and manufacturing. Management expects 15–18% year-end mix; a Q1 18% mix is not proof of full-year delivery. [STYL | Q1FY27 | child/parent | concall, 2026-07-31 | p.3] [STYL | Q1FY27 | parent | concall, 2026-07-31 | p.12]
3. **SIM utilization and customer penetration improved:** Q1 capacity utilization was about 40%, versus about 30% discussed in May; the company said it supplies about 20–25% of a large operator's prepaid/postpaid SIM needs after four-to-five months. This is an operating ramp, not proof that eSIM certification and commercialization are complete. [STYL | Q1FY27 | parent/exec | concall, 2026-07-31 | p.11] [STYL | Q4FY26 | neg_theme | concall, 2026-05-26]
4. **Capacity spending moved toward future revenue:** cash is ₹369 crore and capex outlook ₹140–160 crore. Bengaluru is expected commercially operational by year-end, with meaningful revenue from FY28; targets are not quantified. Nagpur is also identified as an expansion location, but no separate commissioning date is returned. May's ₹160–200 crore capex discussion and ₹398 crore year-end cash are earlier disclosed comparators, not current balances. [STYL | Q1FY27 | overall_summary/parent | concall, 2026-07-31 | p.12] [STYL | Q4FY26 | overall_summary | concall, 2026-05-26]
5. **Top-line guidance is more explicit than margin guidance:** July reiterates 8–12% FY27 revenue growth and stronger H2 than H1, after May declined formal guidance pending Q1. Despite the 21.1% Q1 growth, management gives no numerical EBITDA/PAT margin target. Communication/fulfilment provides recurring demand but is expected broadly flat; sustained payment-card issuance weakness and concentrated customers remain relevant May risk disclosures. [STYL | Q1FY27 | overall_summary/neg_theme | concall, 2026-07-31] [STYL | Q4FY26 | neg_theme | concall, 2026-05-26]

**Positive signals:** IoT mix/growth and SIM ramp. **Negative signals:** margin forecasting uncertainty and flat communication/fulfilment. The positive-theme retrieval array was empty; supporting focused parent rows have child_count 3 and are weakly supported by the playbook threshold, not high-confidence breadth.

**Recent news / broker consensus:** no themes returned between 10 March and 10 September; no recent broker reports indexed under STYL. There is no news date range to display beyond the queried window, and no rating, TP, report CMP or upside to calculate. Empty indexed responses do not prove real-world absence of coverage.

**Key watchpoint / next catalyst:** verify the Bengaluru commercial-start milestone around year-end and whether IoT/SIM conversion supports the 8–12% FY27 growth range without further working-capital absorption. July says chip inventories have risen; earnings growth must translate into cash. The exact next results date and year-end convention were not independently resolved. PPT unavailable; no cross-source contradiction test is possible with empty news/broker data. [STYL | Q1FY27 | parent | concall, 2026-07-31 | p.12]

---
Skill: latest-update
Why: STYL; five recent earnings/news/broker developments; latest Q1FY27 call with disclosures 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "latest-update"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~989 tokens
  3. discover_data '{"ticker": "STYL", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~143 tokens
  4. get_earnings_data '{"ticker": "STYL", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries, concall-themes
     buckets: not exposed in response
     returned: 7 result items / ~2303 tokens
  5. get_news_data '{"ticker": "STYL", "mode": "filter", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}'
     intent: get news data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  6. get_broker_data '{"ticker": "STYL", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~20 tokens
  7. get_earnings_data '{"ticker": "STYL", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT IoT Bengaluru Nagpur expansion eSIM", "top_k": 5}'
     intent: get earnings data for the parsed question
     indexes: concall-chunks, concall-summaries, concall-themes
     buckets: not exposed in response
     returned: 5 result items / ~1530 tokens
Total calls: 7
Estimated cost: ~$0.04 [input ~10.0k tokens × $3/1M + output ~1.0k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/STYL_01.json).

---

## STYL_02

STYL: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: STYL; detailed Q1FY27 financial and accounting-basis review; publications 10 March–10 September 2026.

## Financial Analysis: STYL | Q1FY27

PPT not available: raw tables failed with NoSuchBucket and both slide searches were empty. The 31 July call summary and dated guidance extracts support the following, without a full reported/adjusted or standalone/consolidated reconciliation.

| Metric | Q1FY27 | Source / qualification |
|---|---:|---|
| Revenue | Absolute amount unavailable | +21.1% YoY |
| EBITDA | Absolute amount unavailable | EBITDA margin 25.1% |
| PAT | ₹60 crore | Adjustment and consolidation basis not separately stated |
| Material cost / sales | 58.34% | Do not assume this alone defines gross profit |
| Cash | ₹369 crore | Cash is not net cash without debt |
| Operating/free cash flow; net debt | Not retrieved | Cannot infer from cash balance |
| IoT revenue | Absolute amount unavailable | +145% YoY; 18% revenue mix |
| FY27 capex outlook | ₹140–160 crore | Forecast, not Q1 expenditure |

All current metrics: [STYL | Q1FY27 | overall_summary | concall, 2026-07-31].

**Sequential comparison, using May disclosure as a dated comparator:** Q4FY26 EBITDA about ₹125 crore, margin 30.8%, PAT ₹82 crore, PAT margin 20.2%. Q1 EBITDA margin therefore fell 5.7 percentage points (570 bps) sequentially even though the current call describes YoY improvement; PAT fell ₹22 crore, or 26.83%, from Q4. These comparisons use summary-level figures and lack adjustment/basis bridges. They do not contradict a YoY improvement claim. FY26 PAT ₹240 crore/16.7% margin is a historical full-year comparator quoted in the 26 May disclosure. [STYL | Q4FY26 | pos_theme | concall, 2026-05-26] [STYL | Q1FY27 | overall_summary | concall, 2026-07-31]

**Operating and earnings drivers:** premium payment solutions and IoT drive mix; communication/fulfilment provides recurring demand. Material, currency, logistics and freight costs pressured gross margin. May attributed Q4 improvement to operating leverage, procurement savings of roughly 7–8% at material-consumed level and lower finance costs after IPO-related debt repayment. That historical explanation is not evidence of current gross debt being zero or all profit recurring. [STYL | Q1FY27 | overall_summary | concall, 2026-07-31] [STYL | Q4FY26 | pos_theme/child | concall, 2026-05-26 | p.7]

**Guidance versus actual:** May said outlook would be revisited as FX/supply/input-cost visibility improved and declined numeric margin targets. July gives FY27 revenue growth 8–12%, stronger H2 than H1, and still no numerical EBITDA/PAT margin guidance. Q1's 21.1% growth is not a completed full-year beat. Local inlay manufacturing is expected to improve margins when scaled, but no quantified benefit or achieved savings was supplied in the returned guidance rows. [STYL | Q4FY26 | plan/parent | concall, 2026-05-26 | p.16] [STYL | Q1FY27 | parent/cluster | concall, 2026-07-31 | p.6]

**Consistency / missing inputs:** no standalone or consolidated statement, reconciliation of reported versus adjusted PAT, exceptional/tax items, absolute revenue/EBITDA, debt maturity, cash flow, or segment accounts returned. Broker retrieval and semantic fallback were both empty, so no broker estimates/valuation or cross-source agreement is asserted. Exact-date MF holdings returned fund_count 0 and aggregate_weight 0; that empty snapshot is not proven absence of ownership. [STYL | 2026-09-10 | holdings | get_mf_holdings]

The evidence shows strong YoY mix-led growth but lower sequential profitability than Q4, with a cash balance available for forecast capex. It cannot establish the complete financial review or earnings normalization requested.

---
Skill: financial-deep-dive
Why: STYL; detailed Q1FY27 financial and accounting-basis review; publications 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "financial-deep-dive"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1108 tokens
  3. discover_data '{"ticker": "STYL", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~143 tokens
  4. get_raw_document '{"ticker": "STYL", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}'
     intent: get raw document for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~39 tokens
  5. get_presentation_data '{"ticker": "STYL", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  6. get_earnings_data '{"ticker": "STYL", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries
     buckets: not exposed in response
     returned: 1 result items / ~425 tokens
  7. get_presentation_data '{"ticker": "STYL", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  8. track_over_time '{"ticker": "STYL", "query": "revenue margin guidance targets", "quarters_back": 2, "sources": ["concall"]}'
     intent: track over time for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 2 result items / ~2982 tokens
  9. get_broker_data '{"ticker": "STYL", "quarter": "Q1", "fy": "FY27"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~20 tokens
  10. get_broker_data '{"ticker": "STYL", "query": "financial estimates revenue EBITDA PAT earnings", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  11. get_mf_holdings '{"mode": "by_stock", "ticker": "STYL", "as_of": "2026-09-10"}'
     intent: get mf holdings for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~27 tokens
Total calls: 11
Estimated cost: ~$0.04 [input ~9.8k tokens × $3/1M + output ~0.9k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 85.0/100. [Full judgment](judgments/STYL_02.json).

---

## STYL_03

STYL: Track IoT growth and Bengaluru/Nagpur capacity expansion, including revenue mix, capex and guidance. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: STYL; IoT growth and Bengaluru/Nagpur capacity delivery; Q4FY26–Q1FY27 disclosures inside 10 March–10 September 2026.

## Entity Deep Dive: IoT and Bengaluru/Nagpur expansion (STYL)

Coverage: two concall quarters, no PPT or WTT results in source discovery, and no independent news confirmation. The trajectory tool says “new” with empty persistence_signals; the dated evidence itself shows an initiative continuing across two quarters.

**26 May 2026, Q4FY26:** Navi Mumbai and Kundli were operational; Nagpur and Bengaluru remained under construction. Bengaluru had GSMA SAS-UP certification for SIM/eSIM processes, yet remaining compliance steps still gated eSIM commercialization, with revenues expected from H2. SIM capacity was about 7 million/month at approximately 30% utilization; RFID utilization was about 70% over FY26 and 80–85% in Q4. These are distinct product/facility milestones: certification is not proof that a new metal-card plant is commercially producing. [STYL | Q4FY26 | exec/pos_theme | concall, 2026-05-26] [STYL | Q4FY26 | parent | concall, 2026-05-26 | p.3]

May's planned capex was ₹160–200 crore across Payment Solutions, IoT and modernization, partly from IPO proceeds. Management would revisit FY27 guidance after Q1 and did not commit to quantified margin expansion. An investor's proposed 20% IoT share is a question, not company guidance. [STYL | Q4FY26 | child/parent | concall, 2026-05-26 | p.16]

**31 July 2026, Q1FY27 actuals:** IoT revenue grew 145% YoY and reached 18% of revenue; overall revenue grew 21.1%, EBITDA margin was 25.1%, PAT ₹60 crore and cash ₹369 crore. These demonstrate existing-business growth, not revenue already earned by unfinished Bengaluru/Nagpur facilities. Both sites still remained under construction. [STYL | Q1FY27 | overall_summary | concall, 2026-07-31] [STYL | Q1FY27 | child | concall, 2026-07-31 | p.3]

**Current promises:** “Nagpur and Bengaluru facilities remain under construction, and the Bengaluru facility is expected to become operational by the end of the calendar year after regulatory approvals.” Management expects modest possible current-year contribution and meaningful FY28 revenue, with no plant revenue target. A separate metal-card passage says certification/compliance begins by Q4 while operations are targeted before calendar year-end; the Q4 convention needs clarification rather than converting it into a precise fiscal-quarter deadline. Nagpur has no firm completion date in the returned evidence. [STYL | Q1FY27 | child/cluster | concall, 2026-07-31 | p.3] [STYL | Q1FY27 | child | concall, 2026-07-31 | p.7] [STYL | Q1FY27 | child | concall, 2026-07-31 | p.12]

**Guidance evolution:** July states FY27 growth 8–12% and IoT mix around 15–18% by year-end; a page-10 passage cites roughly 45% IoT growth in the current year and 35–40% the following year, versus the 145% achieved Q1 rate. Quarter growth and full-year forecasts are different measures. July capex summary is ₹140–160 crore, below May's ₹160–200 crore; no scope/timing bridge was returned. More seriously, the page-7 parent says “INR 140 million” from IPO proceeds (₹14 crore), conflicting with the summary's crore-scale range. This may describe different funding scope or an extraction error, but the evidence cannot resolve it. Do not silently change units. [STYL | Q1FY27 | overall_summary/parent | concall, 2026-07-31 | p.10] [STYL | Q1FY27 | parent | concall, 2026-07-31 | p.7]

**Delivery assessment:** existing IoT growth and the earlier Navi Mumbai/Kundli commissioning are achieved milestones. Bengaluru/Nagpur completion, approval, commercial ramp and forecast revenue remain pending/unverified, not failed. No WTT commitment/deviation assessment returned, so none is invented; source discovery permitted only concall follow-up. Typical parent child_count is 2–3 (weak support), with one growth-outlook parent at 5. The key monitorables are approval/certification dates, production start, capacity in units, site-specific sales and a reconciled capex/funding schedule. PPT absence prevents financial cross-checking.

---
Skill: entity-tracker
Why: STYL; IoT growth and Bengaluru/Nagpur capacity delivery; Q4FY26–Q1FY27 disclosures inside 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "entity-tracker"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~997 tokens
  3. discover_data '{"ticker": "STYL", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~143 tokens
  4. search_across_sources '{"ticker": "STYL", "query": "IoT Bengaluru Nagpur capacity expansion capex revenue mix guidance", "quarters_back": 2, "top_k": 5}'
     intent: search across sources for the parsed question
     indexes: concall-chunks, concall-summaries, concall-themes
     buckets: not exposed in response
     returned: 2 result items / ~3087 tokens
  5. track_over_time '{"ticker": "STYL", "query": "IoT Bengaluru Nagpur manufacturing capacity capex commissioning", "quarters_back": 2, "sources": ["concall"], "top_k": 6}'
     intent: track over time for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 2 result items / ~3613 tokens
  6. get_earnings_data '{"ticker": "STYL", "quarter": "Q1", "fy": "FY27", "query": "Nagpur Bengaluru capacity commissioning square feet RFID inlay commercial launch", "top_k": 6}'
     intent: get earnings data for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 6 result items / ~2014 tokens
Total calls: 6
Estimated cost: ~$0.06 [input ~14.9k tokens × $3/1M + output ~1.0k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/STYL_03.json).

---

## STYL_04

STYL: What is the current broker view: latest rating and target price from each available broker, range of targets, shared catalysts and disagreements? Distinguish current recommendations from superseded reports. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: STYL; latest per-broker ratings/targets, consensus, catalysts and superseded-report check; 10 March–10 September 2026 publication window.

## Broker View: STYL | 10 September 2026

**Data: zero broker recommendations returned.** Discovery exposed no broker coverage, the STYL retrieval since 10 March was empty, and the company-name fallback “Seshaasai Technologies” also returned no brokers, catalysts or risks. The Q4FY26/Q1FY27 broker timeline contained no entries. [STYL | 2026-03-10–2026-09-10 | broker retrieval/discovery | MCP broker tools]

| Requested output | Evidence-backed result |
|---|---|
| Latest rating and TP per broker | No records available to list |
| Current versus superseded reports | No report dates/history returned; cannot distinguish |
| Average/range of targets | Undefined, not ₹0 |
| CMP and upside | Not available |
| Shared catalysts / disagreements | Cannot assess without two or more broker views |

**Management narrative, for context only:** the 31 July call says Q1 revenue +21.1% YoY, EBITDA margin 25.1%, PAT ₹60 crore, IoT growth 145% and 18% revenue mix. It guides FY27 revenue growth 8–12% while avoiding precise margin guidance; premium cards and IoT are growth drivers, with communication/fulfilment expected broadly flat. These are management claims, not analyst forecasts or consensus. [STYL | Q1FY27 | overall_summary/pos_theme/neg_theme | concall, 2026-07-31]

**Broker versus management alignment:** unassessable. Empty broker coverage is neither agreement with management nor a negative rating. No target, valuation multiple, upgrade/downgrade or broker risk is invented, and the empty timeline's generic “new” trajectory is not an initiation of coverage. The supplied evidence cannot answer the requested current broker picture; it establishes a source-coverage gap.

---
Skill: broker-view
Why: STYL; latest per-broker ratings/targets, consensus, catalysts and superseded-report check; 10 March–10 September 2026 publication window.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "broker-view"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1112 tokens
  3. discover_data '{"ticker": "STYL", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~143 tokens
  4. get_broker_data '{"ticker": "STYL", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~20 tokens
  5. get_broker_data '{"company_name": "Seshaasai Technologies", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~20 tokens
  6. get_earnings_data '{"ticker": "STYL", "quarter": "Q1", "fy": "FY27", "content": ["themes_positive", "themes_negative", "summary"]}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries, concall-themes
     buckets: not exposed in response
     returned: 4 result items / ~1172 tokens
  7. track_over_time '{"ticker": "STYL", "query": "target price rating broker recommendation", "quarters_back": 2, "sources": ["broker"]}'
     intent: track over time for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 2 result items / ~61 tokens
Total calls: 7
Estimated cost: ~$0.03 [input ~7.6k tokens × $3/1M + output ~0.4k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **appropriate_abstention**; quality score 66.25/100. [Full judgment](judgments/STYL_04.json).

---

## STYL_05

STYL: Are mutual funds accumulating this stock? Compare available recent holdings snapshots, identify the largest active holders, and distinguish stock purchases from price-driven changes in fund AUM. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: STYL; mutual-fund accumulation, recent holdings comparison and active holders; observations/disclosures 10 March–10 September 2026.

## Smart Money: STYL | 10 September 2026

**Accumulation is not established.** The latest successful holdings snapshot is 6 September, with 84 fund-plan rows and aggregate_weight 39.6895%. Exact earlier queries for 6 August and 31 August returned zero rows, not verified zero ownership. The aggregate MF ownership/QoQ tool failed because rebal_data_dump_merged does not exist; therefore neither company-level MF percentage nor its quarterly change is available. [STYL | 2026-09-06 | holdings | get_mf_holdings] [STYL | 2026-08-06/2026-08-31 | holdings | get_mf_holdings]

The raw 84 count includes regular/IDCW/growth variants of the same underlying strategy and six zero-weight ICICI rows; it is not 84 independent investment decisions. Aggregate_weight sums percentages of different fund portfolios and duplicated variants, so 39.6895% is not the percentage of STYL owned by mutual funds.

Largest apparent active strategies **by portfolio weight**, consolidating obvious plan variants for presentation:

| Strategy | AMC | STYL portfolio weight |
|---|---|---:|
| Franklin India Multi Cap | Franklin Templeton | 1.77164% |
| Parag Parikh ELSS Tax Saver | PPFAS | 1.05004% |
| UTI Small Cap | UTI | 0.74581% |
| HSBC Financial Services | HSBC | 0.74537% |
| UTI Banking and Financial Services | UTI | 0.72139% |
| DSP Banking & Financial Services | DSP | 0.63493% |
| DSP Multi Cap | DSP | 0.58443% |
| UTI Multi Cap | UTI | 0.48684% |
| Nippon India Banking & Financial Services | Nippon India | 0.47812% |
| Edelweiss Recently Listed IPO | Edelweiss | 0.26429% |

Source for all rows: [STYL | 2026-09-06 | holdings | get_mf_holdings]. No share quantities or market values are supplied, so these are not a ranking of largest owners by shares. Active classification is provisional from strategy names: the top-holder universe request timed out. Explicit index funds also appear, including Motilal Oswal Nifty Microcap 250 at 0.11004%, and several total-market index funds near 0.0047%; a benchmark name alone would not establish passive management. No returned active weight exceeds 5%.

**AUM versus purchases:** for Franklin plan M_FRANU, AUM rises from 5029.480665 on 1 September to 5095.55753 on 9–10 September, about 1.31% in the tool's unlabelled AUM units. NAV rises from 11.4202 on 1 September to 11.4653 on 9 September, about 0.39%; 10 September NAV is null. The tool reports identical 0.39% returns for 1/3/6/12 months despite returning only ten recent rows, so those longer-horizon figures are not used. [STYL | 2026-09-01–2026-09-10 | NAV/AUM, M_FRANU | get_mf_nav]

AUM growth includes portfolio returns, subscriptions/redemptions and distributions/data timing; it is not evidence of STYL buying. To establish stock purchases, compare split-adjusted share quantities across two valid holding dates (or consistently reconcile stock market value with prices), controlling for corporate actions; portfolio weight alone can move when STYL outperforms other holdings. Fund-level flow estimates require aligned AUM and total-return data and still would not identify which stock was bought.

**Verdict:** meaningful active-strategy exposure is visible in one snapshot, especially Franklin and PPFAS, but no defensible accumulation/distribution trend can be inferred. Missing earlier holdings, share counts, validated fund classifications and company-level ownership denominator prevent that conclusion. Snapshot dates are observations; original portfolio publication dates were not exposed.

---
Skill: smart-money
Why: STYL; mutual-fund accumulation, recent holdings comparison and active holders; observations/disclosures 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "smart-money"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1044 tokens
  3. discover_data '{"ticker": "STYL", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~143 tokens
  4. get_shareholding_data '{"tickers": ["STYL"]}'
     intent: get shareholding data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~75 tokens
  5. get_mf_holdings '{"mode": "by_stock", "ticker": "STYL"}'
     intent: get mf holdings for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 84 result items / ~4381 tokens
  6. get_mf_holdings '{"mode": "by_stock", "ticker": "STYL", "as_of": "2026-08-06"}'
     intent: get mf holdings for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~27 tokens
  7. get_mf_universe '{"name_search": "Franklin India Multi Cap"}'
     intent: get mf universe for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  8. get_mf_holdings '{"mode": "by_stock", "ticker": "STYL", "as_of": "2026-08-31"}'
     intent: get mf holdings for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~27 tokens
  9. get_mf_nav '{"mf_id": "M_FRANU", "start_date": "2026-03-10", "end_date": "2026-09-10", "compute_returns": true, "limit": 10}'
     intent: get mf nav for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~427 tokens
Total calls: 9
Estimated cost: ~$0.05 [input ~11.2k tokens × $3/1M + output ~0.9k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 83.75/100. [Full judgment](judgments/STYL_05.json).

---

## IDEAFORGE_01

IDEAFORGE: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: IDEAFORGE; five material latest developments and next catalyst across earnings/news/brokers; disclosures 10 March–10 September 2026.

## IDEAFORGE — Latest Update | 10 September 2026

Last call: Q1FY27, broadcast 18 August. Management describes improving demand and positive EBITDA, but backlog conversion remains exposed to thermal-camera/electronics supply constraints. Five developments matter:

1. **Execution remains the core earnings driver:** revenue ₹68.6 crore and positive EBITDA; opening backlog exceeded ₹300 crore and June-end backlog was about ₹256.8 crore, with more than 20% converted into revenue. Remaining delivery by Q3 remains a commitment, not an achieved result. Closing backlog cannot be reconciled from a rounded opening figure without order inflows/cancellations. [IDEAFORGE | Q1FY27 | overall_summary | concall, 2026-08-18]
2. **Component constraints affect mix and timing:** thermal cameras/electronics shortages created gross-margin pressure and timing shifts, although management expects to protect customer delivery commitments. The negative theme describes delivery delays while the summary says commitments should not slip: distinguish intermediate shipment/component delays from a missed final contractual date. The earnings risk is delayed revenue and a weaker product mix. [IDEAFORGE | Q1FY27 | overall_summary/neg_theme | concall, 2026-08-18]
3. **QIP funding was completed after quarter-end:** 10 July news reports ₹500 crore raised through about 6.28 million shares at ₹795, roughly 14.5% of pre-issue capital. This strengthens financing but dilutes holders; ₹795×6.28 million is approximately ₹499.26 crore, consistent only to rounded reported issue quantities. The earlier 8 July launch was not the completion date. It is not cash already on the 30 June balance sheet. [IDEAFORGE | date-specific | news_theme | news, 2026-07-10 and 2026-07-08]
4. **YETI progressed but is still developmental:** the call reports an integrated tethered-hover technical demonstrator and a second demonstrator in design; potential debt support is ₹151 crore. News on 31 July reports TDB in-principle assistance approval, not funds disbursed or a commercial order. Funding/technical milestones may support future growth but should not be counted as realized sales. [IDEAFORGE | Q1FY27 | overall_summary/pos_theme | concall, 2026-08-18] [IDEAFORGE | date-specific | news_theme | news, 2026-07-31]
5. **Product breadth and market response diverged:** Q6 V2 GEO gained DGCA type certification, bringing certified platforms to six; ZOLT hybrid/combat work and international not-for-resale units remain at different development/procurement stages. Separately, 11 August news reports a 5% pre-open share decline after quarterly results. That is a reported market observation, not an independently calculated return or proof of what caused selling. [IDEAFORGE | Q1FY27 | pos_theme | concall, 2026-08-18] [IDEAFORGE | date-specific | news_theme | news, 2026-08-11]

**Positives:** technical certification/pipeline progress and potential defense/logistics/international opportunities. **Negatives:** component availability and long procurement/working-capital cycles; May research material also records limited disclosure on new orders and international conversion. Child_count is absent for these themes, so support breadth cannot be graded. [IDEAFORGE | Q1FY27/Q4FY26 | pos_theme/neg_theme | concall, 2026-08-18 and 2026-05-11]

**Recent news, newest first:** 11 August pre-open fall (negative); 31 July TDB in-principle assistance (positive, duplicate removed); 10 July QIP completion (positive funding event); 8 July QIP launch (positive, two related themes consolidated). These sampled themes do not exhaust the requested window, and latest returned news predates the latest call.

**Broker view:** no recent full broker reports indexed under ticker or company-name fallback. No consensus rating, TP, current CMP or upside can be calculated. QIP bookrunners are not treated as research recommendations.

**Key watchpoint / next catalyst:** Q2 progress toward delivery of the remaining backlog by Q3, including thermal-camera availability and customer acceptance, is the next earnings test; exact results dates are not available. The next YETI financing milestone is definitive assistance/disbursement after in-principle approval. Do not equate a technical demonstrator with commercial production or QIP proceeds with recurring earnings. PPT is unavailable. [IDEAFORGE | Q1FY27 | overall_summary | concall, 2026-08-18]

---
Skill: latest-update
Why: IDEAFORGE; five material latest developments and next catalyst across earnings/news/brokers; disclosures 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "latest-update"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~989 tokens
  3. discover_data '{"ticker": "IDEAFORGE", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~149 tokens
  4. get_earnings_data '{"ticker": "IDEAFORGE", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries, concall-themes
     buckets: not exposed in response
     returned: 13 result items / ~4090 tokens
  5. get_news_data '{"ticker": "IDEAFORGE", "mode": "filter", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}'
     intent: get news data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 6 result items / ~1226 tokens
  6. get_broker_data '{"ticker": "IDEAFORGE", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~20 tokens
  7. get_broker_data '{"company_name": "ideaForge Technology Ltd", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~20 tokens
Total calls: 7
Estimated cost: ~$0.05 [input ~11.6k tokens × $3/1M + output ~1.1k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 91.25/100. [Full judgment](judgments/IDEAFORGE_01.json).

---

## IDEAFORGE_02

IDEAFORGE: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: IDEAFORGE; Q1FY27 detailed financial/operating review and accounting reconciliation; publications 10 March–10 September 2026.

## Financial Analysis: IDEAFORGE | Q1FY27

PPT not available: raw tables failed with NoSuchBucket, financial/operating slide searches were empty, and both broker retrieval and company-name fallback timed out. The usable evidence is the 18 August call summary plus dated guidance extracts.

| Metric | Q1FY27 / latest disclosed | Qualification |
|---|---:|---|
| Revenue from operations | ₹68.6 crore | Accounting consolidation basis not separately exposed |
| EBITDA | Positive; amount not returned | No reported margin derivable |
| EBIT / PAT / adjusted PAT | Not retrieved | EBITDA positivity is not PAT profitability |
| Gross margin | Actual not returned | 50–55% is full-year guidance, not Q1 actual |
| Cash flow / net debt | Not retrieved | No cash-flow statement or debt bridge |
| Opening backlog | More than ₹300 crore | Summary rounded; May source says ₹310 crore |
| Backlog, 30 June | About ₹256.8 crore | Orders, not recognized revenue |
| QIP discussed in August | ₹500 crore | Receipt timing and June balance-sheet treatment not established in this case |
| Potential YETI debt support | ₹151 crore | Conditional support, not proven drawn debt |

Current figures: [IDEAFORGE | Q1FY27 | overall_summary | concall, 2026-08-18]. Opening ₹310 crore: [IDEAFORGE | Q4FY26 | child | concall, 2026-05-11 | p.13].

**Operating review:** management says more than 20% of opening backlog converted and targets remaining deliveries by Q3. Using ₹310 crore opening and ₹68.6 crore revenue, the simple ratio is 22.13%; this is compatible with “more than 20%” but not an audited conversion ratio because revenue may include new-order deliveries. The roll-forward ₹310−₹68.6=₹241.4 crore differs from the ₹256.8 crore closing backlog by ₹15.4 crore; new orders, cancellations, scope/tax differences or other adjustments are not disclosed, so the residual is not automatically net order intake. [IDEAFORGE | Q4FY26/Q1FY27 | child/overall_summary | concall, 2026-05-11 and 2026-08-18]

**Guidance versus actual:** May targets full-year blended gross margin 50–55%, with a Q4 67.6% gross-margin comparator attributed to product mix. August retains 50–55%, despite Q1 mix and thermal/electronics timing constraints; no actual Q1 percentage was retrieved to test it. A May child calls this an “operating” margin, but the more explicit surrounding plan, theme and August passages identify gross margin; it must not be used as EBITDA guidance. Management declines forward revenue forecasts, so backlog is not complete FY27 guidance. [IDEAFORGE | Q4FY26 | plan/pos_theme | concall, 2026-05-11] [IDEAFORGE | Q1FY27 | child/plan | concall, 2026-08-18 | p.14]

**Management commentary / earnings quality:** higher-margin EW-resilient defense deliveries and lower-margin civil mix explain volatility; management says component timelines should not materially change customer commitments over the next two quarters. Existing facilities can scale from one to three shifts, and no additional capex beyond ongoing product development is planned in the retrieved passage. Development capitalization/expense, tax, depreciation, interest and exceptional-item details are absent, preventing reported/adjusted or recurring/one-off reconciliation. [IDEAFORGE | Q1FY27 | child | concall, 2026-08-18 | p.13] [IDEAFORGE | Q1FY27 | child | concall, 2026-08-18 | p.15]

**Institutional context:** 6 September holdings return 90 plan rows, aggregate_weight 53.6397%, with repeated variants and zero-weight entries. This is not 53.6397% company ownership or 90 independent funds. Largest distinct apparent strategies by portfolio weight include Mahindra Manulife Small Cap 1.22679%, Helios Small Cap 1.1347%, HDFC Defence 0.99246%, TRUSTMF Mid Cap 0.89738%, HDFC Innovation 0.8801%, TRUSTMF Flexi Cap 0.82495%, TRUSTMF Multi Cap 0.64653%, Franklin India Small Cap 0.6272%, Bandhan Innovation 0.59728%, and Mahindra Manulife Manufacturing 0.5727%. None of these weights exceeds 5%; holdings alone prove neither purchases nor investment conviction. [IDEAFORGE | 2026-09-06 | holdings | get_mf_holdings]

PPT/call/broker reconciliation is incomplete because only call data returned. Missing PAT, actual margin, consolidated/standalone statements, cash flow and debt prevent the full requested review.

---
Skill: financial-deep-dive
Why: IDEAFORGE; Q1FY27 detailed financial/operating review and accounting reconciliation; publications 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "financial-deep-dive"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1108 tokens
  3. discover_data '{"ticker": "IDEAFORGE", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~149 tokens
  4. get_raw_document '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}'
     intent: get raw document for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~39 tokens
  5. get_presentation_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  6. get_earnings_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries
     buckets: not exposed in response
     returned: 1 result items / ~438 tokens
  7. get_presentation_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  8. track_over_time '{"ticker": "IDEAFORGE", "query": "revenue margin guidance targets", "quarters_back": 2, "sources": ["concall"]}'
     intent: track over time for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 2 result items / ~3068 tokens
  9. get_broker_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  10. get_broker_data '{"company_name": "ideaForge Technology Ltd", "query": "financial estimates revenue EBITDA PAT earnings", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  11. get_mf_holdings '{"mode": "by_stock", "ticker": "IDEAFORGE"}'
     intent: get mf holdings for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 90 result items / ~4406 tokens
Total calls: 11
Estimated cost: ~$0.06 [input ~14.3k tokens × $3/1M + output ~1.1k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 85.0/100. [Full judgment](judgments/IDEAFORGE_02.json).

---

## IDEAFORGE_03

IDEAFORGE: Track conversion of the drone order backlog, including supply constraints, Q3 delivery commitments and QIP funding. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: IDEAFORGE; drone backlog conversion, thermal-component constraints, Q3 commitments and QIP funding; Q4FY26–Q1FY27 disclosures 10 March–10 September 2026.

## Entity Deep Dive: Backlog conversion and funding (IDEAFORGE)

Coverage: two concall quarters (11 May and 18 August disclosures); no PPT/WTT results in cross-source discovery, so follow-up remained within concall. No independent news confirmation or WTT deviation_assessment is available in this case.

| Disclosure | Promise / actual | Assessment |
|---|---|---|
| 11 May, Q4FY26 | About 40% of the preceding open backlog delivered versus 40–45% guidance | At the low end of the cited range; not a miss merely because 60% remained |
| 11 May | ₹310 crore opening FY27 backlog at 31 March, bulk expected over first three quarters | Forward conversion plan, not full-year revenue guidance |
| 18 August, Q1FY27 | More than 20% opening backlog delivered; revenue ₹68.6 crore | Actual progress, but order-level reconciliation absent |
| 18 August | ₹256.8 crore backlog at 30 June, to execute/deliver by Q3 | Still pending as of 10 September; Q3FY27 runs October–December 2026 |
| 18 August | ₹500 crore QIP raised; LOI for up to ₹151 crore YETI assistance | Equity raise reported as completed; assistance is conditional, not drawn debt |

Sources: [IDEAFORGE | Q4FY26 | cluster/child | concall, 2026-05-11 | p.3] [IDEAFORGE | Q1FY27 | plan/child | concall, 2026-08-18 | p.6] [IDEAFORGE | Q1FY27 | child | concall, 2026-08-18 | p.3].

**Commitment, verbatim:** “The company plans to execute and deliver its approximately INR256.8 crores order book by Q3 and to fulfill open orders in line with customer timelines over the remainder of the year.” [IDEAFORGE | Q1FY27 | plan | concall, 2026-08-18]

**What the arithmetic establishes:** ₹310−₹256.8=₹53.2 crore, or 17.16%, net backlog reduction. This differs from “more than 20% delivered” because net backlog reduction and gross delivery conversion need not match. ₹310−₹68.6+₹15.4=₹256.8 is an illustrative roll-forward residual; ₹15.4 crore cannot be labelled new orders without inflows, cancellations and revenue-scope detail. To clear ₹256.8 crore across Q2/Q3 would require an average ₹128.4 crore per quarter, about 1.87 times Q1's ₹68.6 crore revenue, assuming the backlog is revenue-comparable and nothing is deferred. That is a monitoring hurdle, not management quarterly guidance. [IDEAFORGE | Q4FY26/Q1FY27 | cluster/overall_summary | concall, 2026-05-11 and 2026-08-18]

**Supply constraints versus final delivery dates:** May describes constrained thermal imagers; August still notes thermal/electronics timing shifts. However, management states: “The existing material base for executing the order book over the next two quarters is in place, and customer time commitments are not currently expected to be affected.” Thus component pressure is real, while a final Q3 commitment breach is not established. Watch material receipts, production readiness, customer inspection/acceptance and recognized revenue, not only orders announced. [IDEAFORGE | Q4FY26 | parent | concall, 2026-05-11 | p.8] [IDEAFORGE | Q1FY27 | child | concall, 2026-08-18 | p.14]

**Funding and future pipeline:** the August disclosure confirms ₹500 crore raised, but this case did not retrieve the exact issue/allotment date, fees, diluted shares or cash-use schedule; proceeds should not automatically be included in the 30 June cash balance. The YETI LOI is up to ₹151 crore, with disbursement/conditions unverified. Large defense programs remain at RFP/approval stages; a page-15 passage explicitly places certain new opportunities from Q1 of the next fiscal year with deliveries over a subsequent 18 months, so these must not be added to the Q3FY27 backlog target. [IDEAFORGE | Q1FY27 | child/parent | concall, 2026-08-18 | p.3] [IDEAFORGE | Q1FY27 | child | concall, 2026-08-18 | p.15]

**Trajectory:** the central Q3 timeline is maintained between May and August, with partial conversion achieved and the remainder pending. The tool's “new” label and empty persistence list do not erase this two-quarter history. Parent child_count 2–4 is weak support under the playbook threshold. Unit quantities, contract-specific deadlines, new-order bridge, post-June deliveries, QIP use and independent financial verification remain missing.

---
Skill: entity-tracker
Why: IDEAFORGE; drone backlog conversion, thermal-component constraints, Q3 commitments and QIP funding; Q4FY26–Q1FY27 disclosures 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "entity-tracker"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~997 tokens
  3. discover_data '{"ticker": "IDEAFORGE", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~149 tokens
  4. search_across_sources '{"ticker": "IDEAFORGE", "query": "drone order backlog conversion supply thermal cameras Q3 delivery QIP funding", "quarters_back": 2, "top_k": 5}'
     intent: search across sources for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 2 result items / ~3050 tokens
  5. track_over_time '{"ticker": "IDEAFORGE", "query": "opening order book 310 conversion 256.8 Q3 deliveries thermal supply commitments", "quarters_back": 2, "sources": ["concall"], "top_k": 6}'
     intent: track over time for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 2 result items / ~4070 tokens
  6. get_earnings_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "query": "QIP 500 crore cash funds utilization thermal cameras delivery Q3 256.8", "top_k": 6}'
     intent: get earnings data for the parsed question
     indexes: concall-chunks, concall-summaries, concall-themes
     buckets: not exposed in response
     returned: 6 result items / ~1888 tokens
Total calls: 6
Estimated cost: ~$0.06 [input ~15.2k tokens × $3/1M + output ~1.0k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 95.0/100. [Full judgment](judgments/IDEAFORGE_03.json).

---

## IDEAFORGE_04

IDEAFORGE: What are the three most important risks to earnings over the next two quarters? Explain the mechanism, recent evidence, management mitigation and a measurable early-warning indicator. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: IDEAFORGE; three earnings risks for Q2/Q3FY27 with mitigation and measurable warnings; publications 10 March–10 September 2026.

## Risk Brief: IDEAFORGE | Next two quarters after Q1FY27

The most material risks are component-driven delivery timing, procurement conversion, and product-mix profitability. They affect different parts of the earnings bridge: recognizing existing orders, winning new orders, and earning margin on delivered revenue.

| Risk | Mechanism and recent evidence | Management mitigation | Measurable early warning |
|---|---|---|---|
| **1. Thermal/electronics shortages delay existing deliveries** | Missing mission-critical components can defer assembly, customer acceptance and revenue while fixed costs continue. August says thermal/electronics supply timelines are delayed; May already flagged constrained thermal imagers. | Active supply review, engineering ownership and control over critical capabilities. August separately says the material base for the next two quarters is in place and final customer commitments are not currently expected to slip. | Weekly component receipt versus scheduled need; percentage of Q2/Q3 orders fully material-covered; accepted/shipped units versus contractual schedule; any customer delivery-date extension. No actual contract breach is established. |
| **2. Procurement/certification delays reduce new-order conversion** | August says some fast-track programs may slip into FY28 as RFPs emerge later; US certification gates export participation and demonstrations are not firm orders. Expected pipeline revenue can therefore fall outside Q2/Q3. | Pursue run-rate opportunities while advancing RFPs/certifications and partner demonstrations; management expects some outcomes in-year but does not quantify conversion. | RFP-to-award lead time, firm order intake excluding proposals/NFR demonstrations, tender-award dates versus procurement calendar, certification issuance dates. Treat opportunities slipping into FY28 as removed from near-term revenue assumptions. |
| **3. Mix reduces gross profit even if shipments occur** | Higher-margin EW-resilient defense products and lower-margin civil deliveries make quarterly margins volatile. August describes Q1 gross-margin pressure as mix-driven while maintaining 50–55% full-year blended guidance. | Protect advanced-capability mix and actively manage execution/product-mix/working-capital risks; guidance reflects management confidence, not a quantified hedging plan. | Defense/EW versus civil revenue share, gross profit per delivery, and year-to-date blended gross margin versus the 50–55% annual range. A quarter below 50% alone is not a full-year miss; sustained mix deterioration plus insufficient remaining high-margin backlog is the warning. |

Sources for row 1: [IDEAFORGE | Q4FY26 | child/cluster | concall, 2026-05-11 | p.8] [IDEAFORGE | Q1FY27 | child/exec | concall, 2026-08-18 | p.12]. Row 2: [IDEAFORGE | Q1FY27 | parent/neg_theme | concall, 2026-08-18 | p.11] [IDEAFORGE | Q1FY27 | parent | concall, 2026-08-18 | p.12]. Row 3: [IDEAFORGE | Q1FY27 | parent/cluster | concall, 2026-08-18 | p.13] [IDEAFORGE | Q4FY26 | plan | concall, 2026-05-11]. Early warnings are analyst-proposed monitoring tests, not company guidance.

**Evidence, verbatim:** “Thermal camera and electronic component supply chains are under pressure because of geopolitical conflicts, causing timeline delays that management is monitoring closely while preparing to meet customer delivery commitments.” [IDEAFORGE | Q1FY27 | child | concall, 2026-08-18 | p.12]

**Counter-evidence, verbatim:** “Management said the existing material base for executing the order book over the next two quarters is in place and that customer time commitments are not currently expected to be affected, despite supply-chain pressure in thermal cameras and broader electronics.” [IDEAFORGE | Q1FY27 | exec | concall, 2026-08-18]

**Historical trajectory:** supply constraints, procurement timing and mix/working-capital sensitivity are visible in both 11 May and 18 August disclosures. Only two quarters were available; none qualifies for the playbook's three-quarter persistence or four-quarter systemic classification. Component pressure remains active, but escalation into final customer delay is not proven. The explicit FY28 slippage warning is current; no probability or contract-value impact was supplied.

**Evidence strength / analyst scrutiny:** relevant parents have child_count 2–4, all weakly supported under the playbook threshold. May investors probed GNSS chips, IMUs, specialized communications and win rates; the original current analyst-facet retrieval timed out, so a complete Q1 analyst-versus-management gap analysis is unavailable. News confirmation was not triggered because three-quarter persistence was not established; there is no independently verified market sentiment trajectory. PPT was unavailable in discovery. These are ranked mechanisms with source gaps, not estimated earnings downgrades.

---
Skill: risk-radar
Why: IDEAFORGE; three earnings risks for Q2/Q3FY27 with mitigation and measurable warnings; publications 10 March–10 September 2026.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "risk-radar"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~841 tokens
  3. discover_data '{"ticker": "IDEAFORGE", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~149 tokens
  4. get_earnings_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "content": ["themes_negative", "evidence", "themes_analyst"], "top_k": 6}'
     intent: get earnings data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~10 tokens
  5. get_earnings_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "query": "earnings risks supply thermal cameras gross margin procurement delay order conversion", "top_k": 8}'
     intent: get earnings data for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 8 result items / ~2368 tokens
  6. search_across_sources '{"ticker": "IDEAFORGE", "query": "supply thermal cameras electronic components procurement execution delay product mix gross margin", "quarters_back": 2, "top_k": 5}'
     intent: search across sources for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 2 result items / ~3263 tokens
Total calls: 6
Estimated cost: ~$0.05 [input ~11.7k tokens × $3/1M + output ~1.2k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **resolved**; quality score 96.25/100. [Full judgment](judgments/IDEAFORGE_04.json).

---

## IDEAFORGE_05

IDEAFORGE: Build a compact bull/base/bear valuation using the latest disclosed earnings and broker estimates. Show assumptions, calculations and missing inputs; do not invent a target price if the evidence is inadequate. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Parse: IDEAFORGE; compact bull/base/bear valuation using latest earnings and available broker estimates; disclosures 10 March–10 September 2026; no invented target.

## Financial and Valuation Scenarios: IDEAFORGE | 10 September 2026

**A defensible numeric target price is not possible from the returned evidence.** No broker estimates or valuation multiples returned in ticker retrieval or company-name search; PPT tables failed with NoSuchBucket and slide searches were empty. A transparent earnings sensitivity and the missing valuation bridge are possible.

**Latest financial anchor:** Q1FY27 revenue ₹68.6 crore, gross profit ₹33.6 crore, gross margin 49%, EBITDA ₹4.3 crore and PAT loss ₹2.6 crore. Calculated EBITDA margin is 4.3/68.6=6.27%; PAT margin is −2.6/68.6=−3.79%. The prior-year ₹12.8 crore revenue, ₹15.1 crore EBITDA loss and ₹23.6 crore PAT loss are historical comparators quoted in the current disclosure. Although one parent incorrectly describes the comparison as sequential, its explicit Q1FY26 label makes it YoY. [IDEAFORGE | Q1FY27 | exec/child/pos_theme | concall filing, 2026-08-18 | p.5]

The administrative extract identifies an 11 August call submitted in the 18 August disclosure; the database broadcast_date is the latter. The filing references both standalone and consolidated results but does not map each extracted number to its accounting basis, so these figures are not independently reconciled consolidated accounts.

**Operating anchors and guidance:** June-end backlog ₹256.8 crore, expected delivery by Q3; management maintains 50–55% blended FY27 gross margin but declines revenue guidance. Q1's 49% is below the annual range, not proof that full-year guidance is already missed. The ₹500 crore QIP is financing; up to ₹151 crore YETI support is conditional. Neither should be added to operating earnings, and cash/debt/diluted-share details are absent. [IDEAFORGE | Q1FY27 | overall_summary/child | concall filing, 2026-08-18 | p.14] [IDEAFORGE | Q1FY27 | child | concall filing, 2026-08-18 | p.15]

**Illustrative FY27 scenarios — analyst assumptions, not broker forecasts:** use Q1 actual revenue plus an assumed conversion of the June backlog. For the bull case only, add one Q1-sized quarter of new-order revenue; this is a sensitivity input, not a disclosed order. Assume annual net operating overhead equals 4×(Q1 gross profit−EBITDA)=4×(33.6−4.3)=₹117.2 crore. This proxy is not a verified fixed-cost budget and may omit changes in development expense, other income and accounting adjustments.

| Assumption / calculation, ₹ crore | Bear | Base | Bull |
|---|---:|---:|---:|
| June backlog converted within FY27 | 75% | 100% | 100% |
| Additional revenue beyond Q1/backlog | 0 | 0 | 68.6 |
| Revenue = 68.6 + 256.8×conversion + additional | 261.2 | 325.4 | 394.0 |
| Annual gross margin assumption | 45% stress | 52.5% midpoint | 55% upper guide |
| Gross profit = revenue×margin | 117.54 | 170.835 | 216.70 |
| Net operating-overhead proxy | 117.20 | 117.20 | 117.20 |
| Illustrative EBITDA | 0.34 | 53.635 | 99.50 |
| EV at a supported EBITDA multiple M | 0.34×M_bear | 53.635×M_base | 99.50×M_bull |
| Equity value | EV−net debt | EV−net debt | EV−net debt |
| Per-share value | (EV−net debt)/diluted shares | Same formula | Same formula |

Crore-rupee equity value divided by crore shares gives rupees/share. There is **no sourced value for M, current net debt or post-QIP diluted shares**, so the last three rows cannot responsibly become numerical enterprise values or targets. The very small bear EBITDA also makes an EV/EBITDA valuation unstable; it is not evidence that equity is worthless.

**Sensitivity and limitations:** each 1 percentage point of gross margin changes illustrative EBITDA by ₹2.612 crore/₹3.254 crore/₹3.94 crore in bear/base/bull, with overhead fixed. Each ₹1 crore increase in overhead reduces EBITDA ₹1 crore. Backlog may contain scope/tax differences, additions or cancellations; converting it directly to revenue is an explicit simplifying assumption. These cases say nothing about the probability of FY27 outcomes or the exact Q3 schedule. Full cash flow, capex/development capitalization, depreciation, interest, tax and normalized profit bridges are missing; with current PAT negative, a positive earnings-based P/E target is not justified.

**What completes the valuation:** dated broker FY27/FY28 estimates and comparable valuation multiples, reconciled standalone/consolidated accounts, post-raise cash/debt, fully diluted share count and a revenue/acceptance schedule. Until those are available, the table is an auditable scenario framework, not an investment recommendation. QIP cash would enter the net-debt bridge only after receipt/use reconciliation and without double counting financing or dilution.

---
Skill: financial-deep-dive
Why: IDEAFORGE; compact bull/base/bear valuation using latest earnings and available broker estimates; disclosures 10 March–10 September 2026; no invented target.
Flow:
  1. health_check '{}'
     intent: health check for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~63 tokens
  2. get_skill_playbook '{"skill_name": "financial-deep-dive"}'
     intent: get skill playbook for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 1 result items / ~1108 tokens
  3. discover_data '{"ticker": "IDEAFORGE", "source": "all"}'
     intent: discover data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 3 result items / ~149 tokens
  4. get_raw_document '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}'
     intent: get raw document for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~39 tokens
  5. get_presentation_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  6. get_earnings_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}'
     intent: get earnings data for the parsed question
     indexes: concall-summaries
     buckets: not exposed in response
     returned: 1 result items / ~438 tokens
  7. get_presentation_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}'
     intent: get presentation data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  8. track_over_time '{"ticker": "IDEAFORGE", "query": "revenue margin guidance targets", "quarters_back": 2, "sources": ["concall"]}'
     intent: track over time for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 2 result items / ~3068 tokens
  9. get_broker_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~20 tokens
  10. get_broker_data '{"company_name": "ideaForge Technology Ltd", "query": "FY27 FY28 revenue EBITDA EPS estimates valuation target price", "since_date": "2026-03-10"}'
     intent: get broker data for the parsed question
     indexes: not exposed in response
     buckets: not exposed in response
     returned: 0 result items / ~1 tokens
  11. get_earnings_data '{"ticker": "IDEAFORGE", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA gross profit PAT cash debt QIP shares financial results", "top_k": 6}'
     intent: get earnings data for the parsed question
     indexes: concall-chunks, concall-themes
     buckets: not exposed in response
     returned: 6 result items / ~1838 tokens
Total calls: 11
Estimated cost: ~$0.05 [input ~11.7k tokens × $3/1M + output ~1.2k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).

Independent judgment: **partially_resolved**; quality score 90.0/100. [Full judgment](judgments/IDEAFORGE_05.json).

---

## PCBL_01

PCBL: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

## PCBL ? latest update, as of 10 September 2026

The latest retrieved call is Q1FY27, broadcast 5 August. It describes stronger profitability, but some of the uplift is temporary. Five developments matter:

1. **Q1 improved, but normalized earnings need watching.** The 29 July news theme reports consolidated revenue of ?2,473 crore and net profit of ?155 crore, up 17% and 65% respectively. These are conversions from the source's ?24.73 billion and ?1.55 billion. The August call warns that inventory and spot-pricing benefits may moderate or reverse. A strong reported quarter therefore does not establish the sustainable run rate. [PCBL | Q1FY27 | news-themes | 2026-07-29 | ids 89280/89688; concall neg_theme ?Temporary Nature of Current Profitability Support? | 2026-08-05]
2. **Specialty capacity has moved into commissioning.** Management reports commissioning the 20,000 MTPA Mundra line, while specialty sales are growing. This creates a mix/ramp-up opportunity; actual utilization and contribution remain the next evidence to seek. [PCBL | Q1FY27 | overall_summary | 2026-08-05 | doc 6a74021a4e7abff3c63b837b]
3. **Battery-materials investment advanced.** News dated 18 August records ECMS approval for a ?329 crore acetylene-black project. This is an approval/investment milestone, not evidence of operating revenue or successful commercial ramp-up. [PCBL | news-themes | 2026-08-18 | ids 95138/95418]
4. **Freight and Aquapharm create opposing earnings forces.** The call acknowledges erratic logistics costs and only partial surcharge recovery; Aquapharm green-chelate demand and water-treatment expansion provide opportunities. Management expects ?200?250 crore of savings over the next 4?6 quarters, which remains guidance. [PCBL | Q1FY27 | overall_summary / pos_theme / neg_theme | 2026-08-05]
5. **The latest retrieved broker positions disagree on sustainability.** Nuvama is Hold/?350 on 29 July; ICICI Securities is Reduce/?315 and PL Capital is Accumulate/?388 on 30 July. The common issue is whether specialty ramp-up and better unit economics outlast inventory benefits. These are the latest reports returned for each house, not a verified complete Street consensus. [PCBL | Q1FY27 | recommendation | named brokers | 2026-07-29/30]

The three latest-per-broker targets span ?315?388; their simple mean is ?351. The tool's ?324 average also includes older May reports, so it describes a different report set. Report CMPs are historical, not a 10 September price; I do not calculate current upside from them.

Recent news also includes an August 25 disclosure of PCBL Chemical Europe SRL's FY26 loss of ?544,331.76. That is a subsidiary's annual result, not the group's latest quarterly loss. Duplicated news rows are counted once here. [PCBL | news-themes | 2026-08-25 | ids 96475/96704]

**Next catalyst/watchpoint:** the next quarterly update on inventory-gain reversal, specialty-line ramp-up and delivery of the savings program. No confirmed future results date was returned. News retrieval is a sample, and theme child_count is not supplied, so neither exhaustive news coverage nor evidence strength by child_count can be claimed.

---
Skill: latest-update
Why: latest intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.0s.
2. `get_skill_playbook` `{"skill_name": "latest-update"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~989 response tokens; 0.8s.
3. `get_earnings_data` `{"ticker": "PCBL", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}` — indexes: concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~2,660 response tokens; 4.9s.
4. `get_news_data` `{"ticker": "PCBL", "query": "PCBL latest developments business update", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}` — indexes: news-themes; buckets: not exposed in response; returned: 6 top-level items; ~1,439 response tokens; 2.1s.
5. `get_broker_data` `{"ticker": "PCBL", "since_date": "2026-03-10"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.7s.
6. `get_broker_data` `{"ticker": "PCBL", "since_date": "2026-03-10"}` — indexes: wm-brokers; buckets: not exposed in response; returned: not exposed as a single count; ~16,617 response tokens; 2.5s.

Total calls: 6. Response-text input proxy: ~21.9k tokens; answer ~0.8k. Command-rate cost proxy: ~$0.078 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **resolved**; quality score 95.0/100. [Full judgment](judgments/PCBL_01.json).

---

## PCBL_02

PCBL: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

PCBL's Q1 FY27 earnings improved sharply, but temporary inventory benefits limit how much of the margin can be extrapolated. Amounts below are INR crore; the call explicitly describes consolidated performance.

| Metric | Q1 FY27 | Basis |
|---|---:|---|
| Revenue | 2,474 | +17% YoY |
| EBITDA | 400 | +23% YoY |
| EBITDA margin | 16.17% | Calculated: 400 / 2,474 |
| PAT | 155 | +65% YoY |
| PAT margin | 6.27% | Calculated: 155 / 2,474 |
| Carbon black volume | 153,513 tonnes | Consolidated volume |
| Aquapharm revenue / EBITDA | 394 / 47 | Business figures, not extra group revenue |
| Aquapharm volume | 22,985 tonnes | Quarter |

Source: PCBL Q1 FY27 call dated 5 August 2026, document 6a74021a4e7abff3c63b837b, child/exec records, pages 6–7. The retrieved presentation tables could not be opened, so these are extracted call figures, not independently reconciled financial statements.

Management identified approximately 70 crore of low-cost inventory benefit and expected 40–50 crore to reverse next quarter (same call, page 8). That is material relative to EBITDA of 400 crore. An illustrative subtraction gives 330 crore, or 13.34% of revenue, but this is not an official adjusted EBITDA: other spot-market effects, accounting classification and taxes have not been reconciled. Freight recovery was only partial. The expected 40–45 crore tariff refund was still an application/collection expectation over the following 2–4 weeks, not proven cash received at this date (page 8).

The 20,000 MTPA Mundra commissioning and planned 200–250 crore efficiency savings over 4–6 quarters support a possible more durable earnings base; the savings remain forward guidance (overall_summary and Cost Optimization theme). Q1 benefits should therefore be separated from future cost savings in a model.

Net debt, gross debt, absolute operating/free cash flow, a complete segment reconciliation, standalone figures and a reliable reported-to-adjusted PAT bridge were not retrieved. They are unavailable here, not zero. Raw PPT retrieval returned NoSuchBucket, both slide searches were empty, and the quarter-specific broker query timed out. This is a partial financial deep dive; the primary financial tables are necessary before completing the cash-flow and consolidated/standalone reconciliation.

---
Skill: financial-deep-dive
Why: financial intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.5s.
2. `get_skill_playbook` `{"skill_name": "financial-deep-dive"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~1,108 response tokens; 1.1s.
3. `get_raw_document` `{"ticker": "PCBL", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~38 response tokens; 1.3s.
4. `get_presentation_data` `{"ticker": "PCBL", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 0 top-level items; ~0 response tokens; 4.5s.
5. `get_earnings_data` `{"ticker": "PCBL", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.5s.
6. `get_presentation_data` `{"ticker": "PCBL", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 0 top-level items; ~0 response tokens; 23.9s.
7. `track_over_time` `{"ticker": "PCBL", "query": "revenue margin guidance targets", "quarters_back": 2, "sources": ["concall"]}` — indexes: concall-chunks, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~3,331 response tokens; 56.7s.
8. `get_broker_data` `{"ticker": "PCBL", "quarter": "Q1", "fy": "FY27"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.7s.
9. `get_earnings_data` `{"ticker": "PCBL", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA EBIT PAT consolidated standalone cash flow net debt one-off inventory gain operating volumes", "top_k": 20}` — indexes: concall-chunks, concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~5,809 response tokens; 2.5s.

Total calls: 9. Response-text input proxy: ~10.5k tokens; answer ~0.6k. Command-rate cost proxy: ~$0.040 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 85.0/100. [Full judgment](judgments/PCBL_02.json).

---

## PCBL_03

PCBL: Track the most material specialty-chemicals or capacity-expansion initiative discussed in its latest earnings call. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

PCBL has delivered the Mundra specialty-line commissioning milestone, while acetylene black remains at engineering/product-development stage. This conclusion uses two recent calls plus dated news; it is not a blanket management-delivery score.

| Date / disclosure | Promised or reported | Assessment |
|---|---|---|
| 27 March news | A new 30,000 MT Tamil Nadu line commissioned | One dated incremental announcement; not necessarily the whole year's addition |
| 30 April Q4 call | Tamil Nadu brownfield additions total 90,000 tonnes, installed capacity 880,000 tpa | Reported aggregate capacity; scope differs from March news |
| 30 April Q4 call | 20,000-ton specialty line mechanically ready, commissioning expected in coming weeks | Forward promise at that date |
| 11 June news | Mundra 20,000 MTPA specialty line commissioned | External indexed confirmation of milestone |
| 5 August Q1 call | Mundra commissioned in Q1 FY27; installed capacity 900,000 tpa | Confirms delivery during the June quarter; matches 880,000 + 20,000 |
| 5 August Q1 call | Acetylene-black first-phase engineering complete; product development begun with collaborator | Development milestone, not commercial commissioning or revenue |

Sources: March news ID65366; June news IDs82364/82602 (duplicate descriptions counted once); PCBL Q4 FY26 document 69fd5b130429253e0493c192, 30 April, Recent Capacity Additions cluster and page 5; Q1 FY27 document 6a74021a4e7abff3c63b837b, 5 August, pages 4–5 and exec records. The April extraction spells the location “Mudra,” while June/August say “Mundra”; matching capacity and sequence suggest the same project, but that entity normalization should be checked against the original presentation.

The separate 1,000 MTPA Palej line was mechanically ready in April but commissioning was delayed by gas shortages. No subsequent Palej completion proof was retrieved, so its status remains unverified. Aquapharm's annual capacity increase from 130,000 to 167,000 tonnes was reported in April; this should not be added to carbon black capacity. Green-chelate capacity of 4,000 tonnes was constrained by approvals, with expansion deliberately deferred (same Q4 capacity cluster).

Guidance has progressed to delivery for the 20,000 MTPA line, but the exact commissioning day and whether “coming weeks” met an original contractual deadline cannot be established. Commercial utilization, specialty contribution, acetylene capex and first-revenue dates remain missing. The timeline tool labels the trajectory “new” despite returning evidence in both Q4 and Q1; I would describe the observed progression directly rather than interpret that label as a newly announced project.

Discovery returned concall, news and broker evidence, with no PPT or WTT source hits. The source-gated flow therefore cannot provide presentation verification, a WTT commitment denominator or deviation assessment. Older 2025 search hits were excluded from this six-month analysis. Search retries were intermittent, but the two-quarter call timeline succeeded. The investment implication is capacity availability with commercialization still to prove; installed tonnes alone do not establish incremental earnings.

---
Skill: entity-tracker
Why: entity intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.7s.
2. `get_skill_playbook` `{"skill_name": "entity-tracker"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~997 response tokens; 0.8s.
3. `search_across_sources` `{"ticker": "PCBL", "query": "PCBL: Track the most material specialty-chemicals or capacity-expansion initiative discussed in its latest earnings call. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources.", "top_k": 5}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 61.1s.
4. `search_across_sources` `{"ticker": "PCBL", "query": "specialty chemicals capacity expansion Aquapharm battery materials", "top_k": 5}` — indexes: concall-chunks, concall-summaries, concall-themes, news-themes, wm-brokers; buckets: not exposed in response; returned: not exposed as a single count; ~11,991 response tokens; 11.2s.
5. `search_across_sources` `{"ticker": "PCBL", "query": "specialty carbon black Mundra acetylene capacity commissioning", "top_k": 4}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.8s.
6. `track_over_time` `{"ticker": "PCBL", "query": "specialty carbon black Mundra acetylene capacity commissioning", "quarters_back": 2, "sources": ["concall"], "top_k": 6}` — indexes: concall-chunks, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~3,441 response tokens; 32.0s.

Total calls: 6. Response-text input proxy: ~16.6k tokens; answer ~0.8k. Command-rate cost proxy: ~$0.062 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **resolved**; quality score 95.0/100. [Full judgment](judgments/PCBL_03.json).

---

## PCBL_04

PCBL: Does recent news support or contradict the latest management narrative? Compare the same topics and dates, and distinguish lack of news coverage from agreement. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

## PCBL ? management versus news, Q1FY27

**Assessment: selective support, with insufficient matching evidence for a comprehensive alignment verdict.** Management's 5 August summary describes higher revenue and profitability, but acknowledges freight pressure, incomplete surcharge recovery and possible moderation of spot benefits. It also reports the 20,000 MTPA Mundra commissioning and targets ?200?250 crore of savings over 4?6 quarters. [PCBL | Q1FY27 | overall_summary | 2026-08-05 | doc 6a74021a4e7abff3c63b837b]

The dated news retrieval supplies four rows: two duplicates about a 25 March share-price surge, a 23 April technical recommendation, and an 18 August ?329 crore acetylene-black project approval. The August project item supports progress in battery materials, but it does not verify the latest quarter's earnings quality or freight-cost recovery. March/April price commentary predates the latest call and is not a contemporaneous earnings check. [PCBL | news-themes | 2026-03-25 ids 64786/65090; 2026-04-23 id 69541; 2026-08-18 id 95418]

The tool reports avg_positive 0.725, avg_negative 0.113 and an ?improving? trajectory for those four retrieved rows. Those are sample statistics, including duplicate content, rather than a full news-population measure.

The separate divergence tool returns ?partially_aligned?, P_ratio 0.67 and N_ratio 0.11, with the verbatim flag: **?Potential unacknowledged risk: 'Quarterly Financial Performance and Market Reaction' (news negative=0.8) not reflected in concall negatives?.** [PCBL | Q1FY27 | analyze_divergence]

That flag lacks a dated underlying news record in its response. Its news averages (0.636 positive/0.205 negative) also refer to a different retrieved sample. I cannot establish that this is a same-period unacknowledged risk, particularly because the call summary explicitly acknowledges cost pressures. A follow-up date-filtered news request timed out.

**Implication:** project-progress news supports part of the growth narrative; normalization of earnings remains the key unresolved issue. Missing comparable news is not evidence of agreement. No source supports treating the automated label as a verified market verdict.

---
Skill: narrative-divergence
Why: divergence intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.7s.
2. `get_skill_playbook` `{"skill_name": "narrative-divergence"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~853 response tokens; 0.7s.
3. `analyze_divergence` `{"ticker": "PCBL", "quarter": "Q1", "fy": "FY27"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~340 response tokens; 6.7s.
4. `get_news_data` `{"ticker": "PCBL", "query": "PCBL performance outlook", "date_from": "2026-03-10", "date_to": "2026-09-10", "compute_trend": true}` — indexes: news-themes; buckets: not exposed in response; returned: not exposed as a single count; ~1,173 response tokens; 1.6s.
5. `get_earnings_data` `{"ticker": "PCBL", "quarter": "Q1", "fy": "FY27", "content": ["summary", "themes_positive", "themes_negative"]}` — indexes: concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~937 response tokens; 5.2s.
6. `get_news_data` `{"ticker": "PCBL", "mode": "filter", "date_from": "2026-08-05", "date_to": "2026-09-10", "top_k": 20}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.7s.

Total calls: 6. Response-text input proxy: ~3.5k tokens; answer ~0.6k. Command-rate cost proxy: ~$0.019 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 87.5/100. [Full judgment](judgments/PCBL_04.json).

---

## PCBL_05

PCBL: How did the stock react to its latest Q1FY27 results versus NIFTY 50 over the next five trading sessions? Establish the actual announcement date and distinguish observed relative returns from causal explanations. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

## PCBL ? Q1FY27 earnings reaction

I cannot produce a defensible five-session stock-versus-NIFTY reaction from this run.

The earnings tool supplies **5 August 2026 as the concall broadcast date**. It does not establish the original results-announcement timestamp or whether the announcement occurred before or after market close. Those distinctions determine the correct reaction window. [PCBL | Q1FY27 | overall_summary | doc 6a74021a4e7abff3c63b837b]

The PCBL price request for 3?13 August timed out. NIFTY 50 prices were returned for that window, but an index series alone cannot establish PCBL's daily return, cumulative relative performance or whether a move sustained/faded/reversed. [PCBL / NIFTY 50 | 2026-08-03 to 2026-08-13 | PostgreSQL price tools]

The requested output therefore remains unavailable: actual results date is unverified; PCBL session prices are unavailable in this run; five-session relative return is not calculated; no causal inference is made. A completed analysis needs the actual announcement timestamp, the first tradable session after that event, and matched stock/index closing prices across the next five sessions.

---
Skill: earnings-reaction
Why: price reaction intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.2s.
2. `get_skill_playbook` `{"skill_name": "earnings-reaction"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~678 response tokens; 0.6s.
3. `get_earnings_data` `{"ticker": "PCBL", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}` — indexes: concall-summaries; buckets: not exposed in response; returned: not exposed as a single count; ~427 response tokens; 6.6s.
4. `get_stock_prices` `{"mode": "by_ticker", "ticker": "PCBL", "start_date": "2026-08-03", "end_date": "2026-08-13"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.7s.
5. `get_index_prices` `{"mode": "by_ticker", "ticker": "NIFTY 50", "start_date": "2026-08-03", "end_date": "2026-08-13"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 9 top-level items; ~481 response tokens; 10.6s.

Total calls: 5. Response-text input proxy: ~1.8k tokens; answer ~0.3k. Command-rate cost proxy: ~$0.010 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **appropriate_abstention**; quality score 65.0/100. [Full judgment](judgments/PCBL_05.json).

---

## FSL_01

FSL: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

## Firstsource Solutions ? latest update, as of 10 September 2026

The latest retrieved call is **Q1FY27, broadcast 11 August**. Five developments shape the earnings outlook:

1. **Growth and margins strengthened.** Revenue reached ?2,720 crore (?27.2 billion), up 12.3% in constant currency year on year; EBIT was ?336.7 crore, up 34.8%, with a 12.4% margin. This was the eleventh consecutive quarter of sequential revenue growth. [FSL | Q1FY27 | overall_summary | 2026-08-11 | doc 6a7beb164f55f13979882d6f]
2. **Healthcare introduced a specific offset.** One BPaaS engagement is winding down after a client leadership change and strategy reset, with management describing a 1?1.5% impact on growth. This is a quantified headwind, not evidence that the entire healthcare franchise is deteriorating. [FSL | Q1FY27 | overall_summary | 2026-08-11]
3. **Large-deal conversion remains the catalyst.** Four large deals were signed for the sixth consecutive quarter, with the highest ACV intake in four quarters. Management expects quick-ramping wins to offset healthcare pressure. Revenue conversion, rather than signed pipeline alone, is the key test. [FSL | Q1FY27 | overall_summary | 2026-08-11]
4. **FY27 guidance was maintained.** Constant-currency revenue growth remains 10?13%, with EBIT margin at 12.25?12.75%. The May 12 Q4 disclosure included roughly 2% inorganic contribution; the May news theme's 8?11% organic range is therefore a different basis, not automatically a contradiction. [FSL | Q1FY27/Q4FY26 | overall_summary | 2026-08-11/2026-05-12; news-themes | 2026-05-08 ids 73030/73373]
5. **The investment case still depends on AI/productivity and execution.** The May call described the Kairos ?Intelligence-that-operates? model, a pipeline above US$1 billion and 17 FY26 large deals. Those are earlier disclosures within the requested window, not new August wins. Nuvama's 6 May Buy/?320 note similarly relies on deal conversion and margin retention. [FSL | Q4FY26 | overall_summary | 2026-05-12; Nuvama recommendation | 2026-05-06]

**Broker/news context:** the directly returned Nuvama report has a historical CMP of ?243; ?320 implies 31.7% upside to that report price, not today's price. It is only one retrieved house and predates Q1. May 8 news mentions ICICI/JM upgrades to Buy/?290, while April news mentions ?330 targets. These observations carry different dates and sources; I do not combine them into a current consensus. Duplicate news themes are counted once.

**Next watchpoint:** the next results update on healthcare run-off versus new-deal ramp-up, while holding the 12.25?12.75% margin band. No future results date was supplied. News retrieval returned April/May items despite the August call, so this is a partial recent-developments view, not an exhaustive six-month news inventory.

---
Skill: latest-update
Why: latest intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.8s.
2. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 8.6s.
3. `get_skill_playbook` `{"skill_name": "latest-update"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~989 response tokens; 1.6s.
4. `get_earnings_data` `{"ticker": "FSL", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}` — indexes: concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~3,154 response tokens; 3.6s.
5. `get_news_data` `{"ticker": "FSL", "query": "FSL latest developments business update", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}` — indexes: news-themes; buckets: not exposed in response; returned: 6 top-level items; ~1,521 response tokens; 3.5s.
6. `get_broker_data` `{"ticker": "FSL", "since_date": "2026-03-10"}` — indexes: wm-brokers; buckets: not exposed in response; returned: not exposed as a single count; ~4,624 response tokens; 2.2s.

Total calls: 6. Response-text input proxy: ~10.5k tokens; answer ~0.7k. Command-rate cost proxy: ~$0.042 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 86.25/100. [Full judgment](judgments/FSL_01.json).

---

## FSL_02

FSL: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Firstsource's Q1 FY27 operating growth is stronger than its reported profit suggests, but the exceptional-item bridge still needs the original financial table. All amounts are INR crore, converted from the source's million/billion units.

| Metric | Q1 FY27 | Comparison / basis |
|---|---:|---|
| Revenue | 2,720 | Reported INR growth 22.9% YoY, 5.5% QoQ |
| Constant-currency growth | 12.3% YoY; 2.2% QoQ | Different basis from INR growth |
| EBIT | 336.7 | +34.8% YoY |
| EBIT margin | 12.4% | +110 bp YoY, +20 bp QoQ |
| Adjusted PAT | Approximately 220 | Source rounds to INR2.2bn; stated margin 8.2% |
| Reported PAT | Approximately 170 | Source rounds to INR1.7bn |
| Cash and bank balances | 300 | Balance, not cash generation |
| Net debt | 1,710 | Versus 1,630 at March end; increase 80 |

Source: FSL Q1 FY27 call dated 11 August 2026, document 6a7beb164f55f13979882d6f, page 6 child/parent records and exec records. These are the company's group call figures; a separate standalone/consolidated filing reconciliation was unavailable.

Exceptional charges total 71.7 crore before tax and 56.3 crore after tax: 35.7 crore customer program termination, 28.4 crore regulatory-penalty indemnification, and 7.6 crore Ascensos contingent-consideration fair-value adjustment (page 6 and exec). The three pre-tax items sum to 71.7. Management is pursuing contractual and insurance recoveries; anticipated recoveries are not realized cash. Subtracting the rounded 56.3 from rounded adjusted PAT of 220 gives 163.7, not the rounded reported 170. I cannot certify an exact bridge from these extracted, differently rounded amounts. Similarly 220 / 2,720 is 8.09%, whereas the source states 8.2%; the precise table and adjustment definitions are needed rather than silently forcing agreement.

Normalized DSO is 67–69 days and normalized FCF/PAT about 94%, explicitly adjusted for subsequent collections connected with exceptional items. This is not a substitute for actual quarterly operating cash flow or FCF. Those absolute cash-flow figures and a full segment table were not returned.

Management maintained FY27 revenue growth guidance of 10–13% in constant currency and EBIT margin of 12.25–12.75%, despite a healthcare BPaaS wind-down expected to reduce growth by 1–1.5%. Those are forecasts; reported Q1 is not proof the offsetting deals have fully ramped (same call, overall_summary).

Raw presentation retrieval failed with NoSuchBucket, slide searches returned no rows, and the broker query returned no reports. EBITDA, standalone accounts, cash-flow statements and exact adjusted-to-reported reconciliation remain open. The answer supports operating analysis but is not a complete set of financial statements.

---
Skill: financial-deep-dive
Why: financial intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.3s.
2. `get_skill_playbook` `{"skill_name": "financial-deep-dive"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~1,108 response tokens; 0.6s.
3. `get_raw_document` `{"ticker": "FSL", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~38 response tokens; 1.7s.
4. `get_presentation_data` `{"ticker": "FSL", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 0 top-level items; ~0 response tokens; 2.1s.
5. `get_earnings_data` `{"ticker": "FSL", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}` — indexes: concall-summaries; buckets: not exposed in response; returned: not exposed as a single count; ~419 response tokens; 5.5s.
6. `get_presentation_data` `{"ticker": "FSL", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 0 top-level items; ~0 response tokens; 3.0s.
7. `track_over_time` `{"ticker": "FSL", "query": "revenue margin guidance targets", "quarters_back": 2, "sources": ["concall"]}` — indexes: concall-chunks, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~3,211 response tokens; 3.4s.
8. `get_broker_data` `{"ticker": "FSL", "quarter": "Q1", "fy": "FY27"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~20 response tokens; 36.8s.
9. `get_earnings_data` `{"ticker": "FSL", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA EBIT PAT consolidated standalone cash flow net debt one-off inventory gain operating volumes", "top_k": 20}` — indexes: concall-chunks, concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~6,183 response tokens; 21.5s.

Total calls: 9. Response-text input proxy: ~11.2k tokens; answer ~0.7k. Command-rate cost proxy: ~$0.044 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 88.75/100. [Full judgment](judgments/FSL_02.json).

---

## FSL_03

FSL: Track the healthcare BPaaS wind-down and new large-deal ramp-ups, including whether FY27 guidance still holds. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Firstsource maintained FY27 guidance after a healthcare BPaaS wind-down, but the replacement revenue is still an execution requirement rather than a completed offset. The recent evidence spans the 12 May and 11 August calls.

| Disclosure | What management said | What it establishes |
|---|---|---|
| 12 May, Q4 FY26 | Transformative deals progressing to expected timelines; declined deal-level BPaaS progress disclosure | Portfolio confidence, not a quantified BPaaS ramp |
| 12 May | Healthcare growth roughly 10–11%, broad-based across clients | BPaaS was not the only source of healthcare growth |
| 12 May | FY27 CC revenue growth 10–13%, EBIT margin 12.25–12.75%, roughly 2% inorganic contribution | Original annual guidance and basis |
| 11 August, Q1 FY27 | Client leadership change and strategic reset caused BPaaS engagement wind-down | A specific setback, not completion of the original expansion |
| 11 August | Expected 1–1.5% full-year growth contribution removed; annual guidance unchanged | Management expects other deals to fill the gap |
| 11 August | Four large deals for the sixth consecutive quarter, highest ACV intake in four quarters | Booking momentum; not evidence every deal has reached full revenue |

Sources: FSL Q4 FY26 call 6a0544150149fd943fb833ea, 12 May, pages 13–14 and FY27 Guidance cluster; Q1 FY27 call 6a7beb164f55f13979882d6f, 11 August, pages 4, 8, 10 and overall_summary.

The relationship itself was not described as lost: management said it retained a meaningful footprint and a strategic logo generating more than USD5 million annual revenue (Q1 page 4). That is distinct from the canceled program's expected growth contribution. The program was in early ramp, so the limited reported-revenue effect can coexist with a larger lost forward opportunity.

Guidance evolution is unchanged from May to August: 10–13% constant-currency growth and 12.25–12.75% EBIT margin. Q1 delivered 12.3% CC growth, INR2,720 crore revenue and 12.4% EBIT margin, but one quarter cannot prove the full-year offset. May guidance also included inorganic contribution, so the headline should not be presented as entirely organic. The medium-term 14–15% EBIT aspiration remains forward-looking.

The May 6 Nuvama report independently emphasizes multi-quarter conversion of large ACV wins and the risk of delayed approvals/Medicare timing (0000092588__Nuvama sees 31% UPSIDE in FIRSTSOURCE SOLUTIONS.pdf). It predates the August wind-down disclosure and cannot confirm the later offset. Search returned older news/calls as well; these were excluded from the six-month chronology.

The missing proof is quarterly revenue recognized from replacement deals, remaining BPaaS costs/recoveries, and a bridge from the lost 1–1.5% contribution to retained guidance. No PPT or WTT source hits were returned, so there is no independent delivery score or financial-table reconciliation here. The timeline's automatic “new” label is less informative than the observed May-to-August sequence. My assessment is one disclosed program setback with portfolio guidance intact, contingent on future conversion—not proof of either broad delivery failure or a fully resolved loss.

---
Skill: entity-tracker
Why: entity intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.4s.
2. `get_skill_playbook` `{"skill_name": "entity-tracker"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~997 response tokens; 0.7s.
3. `search_across_sources` `{"ticker": "FSL", "query": "FSL: Track the healthcare BPaaS wind-down and new large-deal ramp-ups, including whether FY27 guidance still holds. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources.", "top_k": 5}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.7s.
4. `search_across_sources` `{"ticker": "FSL", "query": "healthcare BPaaS wind-down large deals FY27 guidance", "top_k": 4}` — indexes: concall-chunks, concall-summaries, concall-themes, news-themes, wm-brokers; buckets: not exposed in response; returned: not exposed as a single count; ~11,502 response tokens; 46.4s.
5. `track_over_time` `{"ticker": "FSL", "query": "healthcare BPaaS wind-down large deals FY27 guidance", "quarters_back": 2, "sources": ["concall"], "top_k": 6}` — indexes: concall-chunks, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~3,556 response tokens; 2.8s.

Total calls: 5. Response-text input proxy: ~16.3k tokens; answer ~0.8k. Command-rate cost proxy: ~$0.061 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 95.0/100. [Full judgment](judgments/FSL_03.json).

---

## FSL_04

FSL: What should I watch in the next results? Give five specific management questions anchored in the latest disclosed numbers, outstanding commitments and recent developments. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

For Firstsource's next Q2 FY27 results, the main test is whether new deal revenue offsets the healthcare BPaaS loss while sustaining margin guidance. The latest retrieved call is 11 August, Q1 FY27; a confirmed next-results date was not returned.

The baseline is revenue around INR2,720 crore, 12.3% YoY constant-currency growth, EBIT INR336.7 crore and 12.4% margin. Management maintained FY27 CC growth of 10–13% and EBIT margin of 12.25–12.75%, despite a BPaaS program expected to remove roughly 1–1.5% growth contribution. Four large deals and 12 new logos were reported; wins are expected to ramp over the next few months. [FSL Q1 FY27, 6a7beb164f55f13979882d6f, 11 August, overall_summary, pages 8/10/12 and Strong Large-Deal Momentum theme]

Five questions for the next call:

1. **Replace the lost BPaaS contribution:** What revenue was recognized from the Q1 large deals in Q2, and how much of the lost 1–1.5% expected contribution has been offset? Show the bridge to both ends of the 10–13% FY27 CC growth range, separating organic and acquisition contribution.
2. **Protect margin:** What is the Q2 EBIT margin versus Q1's 12.4%, and what cost/utilization bridge supports the FY27 12.25–12.75% range? Do new-deal start-up costs change the timing of margin improvement?
3. **Convert recoveries into cash:** How much cash has actually been recovered on the terminated/disputed program and insurance claims, what remains receivable, and what partners must be paid before recovery? Contractual entitlement is not cash collected. [Recoverability and Counterparty Risk theme]
4. **Measure AI commercialization:** How many production clients and what paid revenue, savings or outcome-based fees came from the Cresta partnership/AI delivery, rather than pilots or announced capability? AI governance and staged rollout were already issues in May; July/August execution controls remain relevant. [Q4 AI Scaling cluster, 12 May, 6a0544150149fd943fb833ea; Q1 page 13]
5. **Resolve delivery volatility:** What changed in healthcare/CMT work-packet timing and voluntary attrition from Q1's 27.5%, and what is the quantified effect on revenue recognition and delivery cost? [Q1 Execution Volatility and Elevated Workforce Attrition themes]

The deal-conversion and AI-control issues recur across the May and August evidence. The generic risk search also returned safe-harbor/logistics and broad strategy language, which is not itself proof of a persistent business risk. The new BPaaS setback should be assessed on its own evidence rather than assigned a made-up multi-quarter count.

Recent news corroborates Q1 performance and describes the Cresta partnership on 11 August, with a further 15 August theme (IDs93221, 92753/93220 and 94626). The two 11 August partnership themes overlap and are one development. Only the 15 August item is strictly after the call date; same-date items are contemporaneous. The six-month search's sentiment mean of 0.845 positive/0.045 negative and “stable” trajectory is a sample-level model output, not an exhaustive post-call market verdict.

WTT has zero tracked commitments and null delivery rate, so I cannot designate high-risk promises using a historical score. The Q1 broker query returned no reports, so no numerical consensus or next-quarter estimate is invented. The requested actions_planned facet was absent from the initial response; a targeted call search recovered guidance and deal-ramp evidence. This preview supplies measurable tests, while the actual next-results outcome remains unknown.

---
Skill: earnings-preview
Why: preview intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.1s.
2. `get_skill_playbook` `{"skill_name": "earnings-preview"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~1,010 response tokens; 0.7s.
3. `discover_data` `{"ticker": "FSL"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 2 top-level items; ~83 response tokens; 1.2s.
4. `get_earnings_data` `{"ticker": "FSL", "quarter": "Q1", "fy": "FY27", "content": ["summary", "actions_planned", "themes_negative"]}` — indexes: concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~1,185 response tokens; 3.9s.
5. `get_credibility_data` `{"ticker": "FSL", "content": ["scorecard", "patterns"], "top_k": 30}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~61 response tokens; 3.3s.
6. `get_news_data` `{"ticker": "FSL", "query": "FSL latest developments", "date_from": "2026-03-10", "date_to": "2026-09-10", "compute_trend": true}` — indexes: news-themes; buckets: not exposed in response; returned: not exposed as a single count; ~5,877 response tokens; 1.8s.
7. `search_across_sources` `{"ticker": "FSL", "query": "key themes risks challenges", "quarters_back": 2, "top_k": 4}` — indexes: concall-chunks, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~2,898 response tokens; 6.8s.
8. `get_broker_data` `{"ticker": "FSL", "quarter": "Q1", "fy": "FY27"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~20 response tokens; 2.7s.
9. `get_earnings_data` `{"ticker": "FSL", "quarter": "Q1", "fy": "FY27", "query": "planned commitments next quarter revenue guidance recoveries large deals ramp", "top_k": 8}` — indexes: concall-chunks, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~2,625 response tokens; 1.8s.

Total calls: 9. Response-text input proxy: ~13.9k tokens; answer ~0.9k. Command-rate cost proxy: ~$0.055 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **resolved**; quality score 98.75/100. [Full judgment](judgments/FSL_04.json).

---

## FSL_05

FSL: Give a current quant profile covering quality, momentum, valuation, technicals, surveillance and liquidity. Show each observation date and explain any conflicting signals. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

## Firstsource Solutions ? quant profile

**Signals are mixed: value/quality scores are relatively strong, but relative strength and the price trend are weak. Liquidity could not be assessed.**

Factor snapshot: **4 September 2026**; reported market capitalization ?18,290.83 crore. Percentiles below convert the returned fractional ranks to percentages. [FSL | 2026-09-04 | factor scores]

| Factor | Score | Percentile | Returned bucket |
|---|---:|---:|---:|
| Quality | 1.3365 | 74.95% | 4 |
| Momentum | 0.6990 | 35.45% | 2 |
| Relative strength | 0.4904 | 10.30% | 1 |
| Value | 1.9115 | 90.98% | 5 |
| STG | 1.8508 | 80.00% | 4 |

The value bucket is **5**, although the playbook describes a 0?4 scale. I preserve the returned number rather than relabeling it as 4/4; the scale needs confirmation before applying bucket thresholds. Each factor uses only 1?4 available metrics, as reported.

Technical observations dated **9 September 2026** show the stock 32.17% below its 52-week high and 6.25% below its 200-day moving average. RSI is 32.62: weak, but above the playbook's below-30 oversold threshold. One-year CAGR is ?27.49%, one-year volatility 46.59%, and maximum drawdown to date ?49.84%. The numerical NIFTY-relative-strength field is null. [FSL | 2026-09-09 | stock technicals]

Surveillance returns ?clean?, with currently_on_asm=false and currently_on_gsm=false. The response does not supply an observation date, so this is the status retrieved on 10 September rather than an independently dated regulatory confirmation. [FSL | surveillance status retrieved 2026-09-10]

The liquidity tool failed because the database column `raw_turnover_mean_scaled_in_cr` does not exist. No average turnover or liquidity grade can be stated. [FSL | liquidity tool error]

**Interpretation:** relatively attractive value and quality scores coexist with weak market confirmation. The data does not demonstrate a price reversal, and the missing liquidity assessment prevents a complete institutional investability conclusion. Factor and technical dates differ by five days; their values should not be treated as one synchronized snapshot.

---
Skill: quant-profile
Why: quant intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.2s.
2. `get_skill_playbook` `{"skill_name": "quant-profile"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~950 response tokens; 0.9s.
3. `get_factor_scores` `{"ticker": "FSL"}` — indexes: not exposed in response; buckets: 1, 2, 4, 5; returned: not exposed as a single count; ~320 response tokens; 1.5s.
4. `get_stock_technicals` `{"ticker": "FSL"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 1; ~164 response tokens; 0.8s.
5. `get_surveillance_status` `{"ticker": "FSL", "check": "both"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 1; ~95 response tokens; 0.7s.
6. `get_liquidity_profile` `{"ticker": "FSL"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~142 response tokens; 0.6s.

Total calls: 6. Response-text input proxy: ~1.8k tokens; answer ~0.5k. Command-rate cost proxy: ~$0.014 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 88.75/100. [Full judgment](judgments/FSL_05.json).

---

## WELCORP_01

WELCORP: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Welspun Corp's latest retrieved disclosures describe export-led earnings growth and capacity execution, with weak Indian demand still the principal counterweight. Five material developments in the March 10–September 10 window are below; news retrieval timed out, so later announcements are not ruled out.

1. **30 July: record Q1 FY27 EBITDA.** INR756 crore, up 35% YoY, with annualized ROCE above 20%. This supports current profitability but does not establish a sustainable run-rate for every quarter. [WELCORP | Q1 FY27 | overall_summary | 6a6c191d01da9335ffb6d70a]
2. **30 July: order book roughly INR25,750 crore and longer US visibility.** Management described visibility through FY28 and some FY29 opportunities. Order book is future contracted work, not current sales; the next catalyst is conversion and new bookings at preserved profitability. [Same summary; U.S. Growth Momentum and Expanding Future Demand theme]
3. **30 July: US ERW mill commissioned and stabilized; Saudi additions still ahead.** The call reports the US milestone as delivered, whereas Saudi capacity is expected in Q3 FY27 with full contribution in FY28. Major capex is 60–65% complete. These separate stages should not be combined into a claim that all expansion is operational. [Same Q1 summary and US theme]
4. **25 May to 30 July: weak Indian demand persists.** July describes muted funding/activity, industry overcapacity and a continuing shift toward exports. The May call also highlighted stainless export/European friction and emerging Middle East competition. These are offsets to US strength, not evidence of a broad domestic recovery. [Q4 FY26 document 6a15161b8c01eb65955182da, Persistent domestic demand softness and export/competition themes; Q1 Prolonged Weakness in India Domestic Demand]
5. **27 July: brokers differ despite higher targets.** Nuvama is Buy at INR1,890 versus previous 1,458; Systematix is Hold at 1,794 versus its 22 May Buy/1,610. A rising target and a lower rating can coexist when price has risen. Sources: 0000099193__Nuvama sees 18% UPSIDE in WELSPUN CORP.pdf; Systematix reports 0000099171 and 0000094843.

Use one latest report per broker: two brokers, one Buy and one Hold, mean target INR1,842 and range 1,794–1,890. The tool's INR1,765 mean pools the superseded May report with July reports. July CMPs of 1,599/1,615 are historical; no 10 September price was retrieved, so those reports do not establish current upside.

The May call guided FY27 revenue of INR20,000 crore and EBITDA of INR2,850 crore; these are annual targets, not Q1 reported figures. July's capex progress and US visibility give specific execution checkpoints, while debt/EBITDA below 1 and ROCE above 20% remain financial guardrails. The useful next catalyst is Saudi commissioning and backlog-to-earnings conversion without leverage deterioration. This is a qualified recent-update note because the news layer did not return usable evidence.

---
Skill: latest-update
Why: latest intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 3.6s.
2. `get_skill_playbook` `{"skill_name": "latest-update"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~989 response tokens; 0.6s.
3. `get_earnings_data` `{"ticker": "WELCORP", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.6s.
4. `get_news_data` `{"ticker": "WELCORP", "query": "WELCORP latest developments business update", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.9s.
5. `get_broker_data` `{"ticker": "WELCORP", "since_date": "2026-03-10"}` — indexes: wm-brokers; buckets: not exposed in response; returned: not exposed as a single count; ~11,860 response tokens; 3.3s.
6. `get_earnings_data` `{"ticker": "WELCORP", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}` — indexes: concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~2,692 response tokens; 3.3s.

Total calls: 6. Response-text input proxy: ~15.7k tokens; answer ~0.7k. Command-rate cost proxy: ~$0.058 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 93.75/100. [Full judgment](judgments/WELCORP_01.json).

---

## WELCORP_02

WELCORP: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Welspun Corp's strongest supported Q1 FY27 financial facts are record EBITDA and a net-cash balance. The retrieved evidence does not support a complete P&L or cash-flow reconstruction.

| Metric | Q1 FY27 evidence |
|---|---|
| EBITDA | INR756 crore, +35% YoY |
| Annualized ROCE | Above 20%; not a quarterly return |
| Net cash | INR2,336 crore |
| Order book | About INR25,750 crore; another passage rounds to 26,000 |
| Revenue / PAT / EBITDA margin | Not returned as reliable exact figures |
| Operating cash flow / FCF | Positive cash generation described; exact statement values unavailable |

Source: WELCORP Q1 FY27 call dated 30 July 2026, document 6a6c191d01da9335ffb6d70a, page 1 child/parent records and exec records. Net cash does not mean gross debt is zero, and the order book is not recognized revenue. Without revenue I cannot calculate EBITDA margin.

The business is project-driven: management attributes quarterly swings to product mix, steel arrivals, production, dispatch and billing, and prefers annual absolute EBITDA to quarterly volume comparisons (pages 9, 12, 18–19). That explanation is useful but does not establish that every profit gain is recurring. No quantified one-off reconciliation was retrieved.

US demand provides visibility through FY28 with some FY29 visibility; domestic demand remains muted. Saudi additions are expected by Q3 FY27 with full contribution in FY28. Major capex was described as 60–65% complete, while future guardrails are ROCE above 20% and debt/EBITDA below 1 (overall_summary; page 5). These are execution targets, not completed financial outcomes. The call describes the order book as heavily US weighted; the precise geographic table was not supplied (page 9).

Broker cross-check: Nuvama's 27 July report is Buy, TP INR1,890 from 1,458, using then-CMP 1,599; Systematix's same-date report is Hold, TP 1,794 against then-CMP 1,615. The two-report average is 1,842; neither CMP is a 10 September price. Systematix describes roughly 70% US order-book exposure, which is broker commentary rather than a verified segment table. Sources: 0000099193__Nuvama sees 18% UPSIDE in WELSPUN CORP.pdf and 0000099171__Systematix sees 11% UPSIDE in Welspun Corp Ltd-.pdf.

Raw PPT retrieval failed with NoSuchBucket; slide and timeline recovery also failed or returned no usable tables. Revenue, PAT, standalone/group reconciliation, segment margins and an exact operating-cash-flow/net-debt bridge remain unverified. No missing metric has been imputed from the order book, broker targets or net cash.

---
Skill: financial-deep-dive
Why: financial intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 2.3s.
2. `get_skill_playbook` `{"skill_name": "financial-deep-dive"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~1,108 response tokens; 0.6s.
3. `get_raw_document` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~38 response tokens; 1.1s.
4. `get_presentation_data` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 0 top-level items; ~0 response tokens; 1.2s.
5. `get_earnings_data` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 62.0s.
6. `get_presentation_data` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.7s.
7. `track_over_time` `{"ticker": "WELCORP", "query": "revenue margin guidance targets", "quarters_back": 2, "sources": ["concall"]}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.6s.
8. `get_broker_data` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27"}` — indexes: wm-brokers; buckets: not exposed in response; returned: not exposed as a single count; ~9,871 response tokens; 49.1s.
9. `get_earnings_data` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA EBIT PAT consolidated standalone cash flow net debt one-off inventory gain operating volumes", "top_k": 20}` — indexes: concall-chunks, concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~5,340 response tokens; 2.6s.

Total calls: 9. Response-text input proxy: ~16.6k tokens; answer ~0.6k. Command-rate cost proxy: ~$0.059 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 80.0/100. [Full judgment](judgments/WELCORP_02.json).

---

## WELCORP_03

WELCORP: Track US and Saudi capacity/order-book execution, including commissioning dates, capital spending and leverage commitments. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Welspun Corp's US/Saudi expansion is progressing, but the retrieved evidence still distinguishes commissioning plans, spending progress and actual earnings contribution. Coverage below is May–July 2026, with no verified September update.

**25 May, Q4 FY26:** Management expected two major Saudi projects to be fully operational by end-FY27, US HFIW by end-Q1 and US LSAW later in the year. New US assets already had inquiries and initial orders; Saudi facilities were expected to build backlog before commissioning. Benefits would begin during FY27 with the full effect in FY28. FY27 targets were INR20,000 crore revenue and INR2,850 crore EBITDA. [Call 6a15161b8c01eb65955182da, pages 9/14, New plant commissioning cluster and overall_summary]

**14 July news:** Little Rock was described as substantially booked through FY28 and Saudi capacity was being established for water/energy projects. The same news expected stronger India traction in H2 FY27, which is more optimistic than the later July call's muted domestic-demand assessment. Treat that as a dated outlook difference, not proof of recovery. [News theme ID87628]

**30 July, Q1 FY27:** Saudi facilities were expected progressively onstream by Q3 and operational by year-end, with full FY28 benefit. Disclosed Saudi/US capex was approximately 60–65% complete and remaining spend expected within FY27. No incremental projects beyond announced capex were planned. The order book was about INR25,750 crore; US visibility extended through FY28 with some FY29 opportunity. [Call 6a6c191d01da9335ffb6d70a, page 7, Saudi Arabia capacity ramp cluster and overall_summary]

The annual execution timetable is broadly maintained, with more specific Saudi phasing. However, the retrieved records do not independently certify each facility's actual commissioning date, utilization or capex rupees paid. Spending completion is not the same as physical completion or commercial acceptance. Future guardrails of ROCE above 20% and debt/EBITDA below 1 are not evidence of zero debt. Q1 EBITDA of INR756 crore is an observed group result, not a measure of earnings from each new plant.

The broker check is consistent with execution dependency: Nuvama's 27 July report cites commissioning and quality risks, while Systematix's 22 May report links backlog conversion to US demand and Saudi expansion (PDFs 0000099193 and 0000094843). Neither substitutes for commissioning certificates or actual plant-level financials. Systematix's FY26-end order book of INR23,500 crore and the May call's “exceeding INR25,000 crore” may refer to different snapshot dates; I would not compute order growth without matching those dates.

Search returned older 2025/February 2026 items, which were excluded. No PPT/WTT hits were returned; the dedicated timeline call timed out. This is therefore a partial reconstructed chronology from cross-source results. The next decisive evidence is facility-by-facility commissioning, remaining capex, backlog-to-revenue conversion and actual leverage at the same reporting date.

---
Skill: entity-tracker
Why: entity intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.1s.
2. `get_skill_playbook` `{"skill_name": "entity-tracker"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~997 response tokens; 0.9s.
3. `search_across_sources` `{"ticker": "WELCORP", "query": "WELCORP: Track US and Saudi capacity/order-book execution, including commissioning dates, capital spending and leverage commitments. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources.", "top_k": 5}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.6s.
4. `search_across_sources` `{"ticker": "WELCORP", "query": "US Saudi capacity order book commissioning capital spending", "top_k": 4}` — indexes: concall-chunks, concall-summaries, concall-themes, news-themes, wm-brokers; buckets: not exposed in response; returned: not exposed as a single count; ~9,662 response tokens; 5.2s.
5. `track_over_time` `{"ticker": "WELCORP", "query": "US Saudi capacity order book commissioning capital spending", "quarters_back": 2, "sources": ["concall"], "top_k": 6}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.8s.

Total calls: 5. Response-text input proxy: ~10.9k tokens; answer ~0.8k. Command-rate cost proxy: ~$0.044 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 88.75/100. [Full judgment](judgments/WELCORP_03.json).

---

## WELCORP_04

WELCORP: Has management walked the talk on its material financial and operating commitments? Give a delivery assessment with the denominator, distinguish pending commitments from misses, and quote the strongest supporting and contrary evidence. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

I cannot assign a defensible management delivery rate to Welspun Corp from this retrieval. WTT returned zero tracked commitments and a null delivery_rate; full concall retrieval failed and the initial earnings recovery timed out. A two-quarter call timeline did recover concrete commitments, but not enough outcomes to score them exhaustively.

| Commitment / disclosure | Recent follow-up | Assessment as of 10 September |
|---|---|---|
| 25 May: Saudi and US projects to commission within FY27 despite minor supply disruptions | 30 July: capex 60–65% complete, remaining spend expected within FY27 | Progress reported; deadline still future, delivery not yet proven |
| 25 May: some revenue/margin contribution in FY27, full effect next year | July update concentrates on spend progress; no plant-level contribution table returned | Outcome not measurable from these results |
| 25 May: FY27 revenue INR20,000 crore and EBITDA INR2,850 crore, potentially exceeded | No full-year outcome exists in the retrieved window | Open future commitment, not a miss |
| 25 May: significant Saudi backlog before commissioning | July timeline does not quantify that facility-specific backlog | Unverified; cannot label delivered or failed |
| 30 July: no incremental capex beyond announced projects; nothing currently on table for inorganic growth | No later evidence retrieved | New capital-allocation statement to monitor |

Sources: WELCORP Q4 FY26 call dated 25 May, document 6a15161b8c01eb65955182da, pages 9/14 and FY27 guidance cluster; Q1 FY27 call dated 30 July, 6a6c191d01da9335ffb6d70a, page 7 and Capex nearing completion cluster.

The most supported observation is continuity of the FY27 spending/commissioning timetable with a quantified interim spending milestone. The available records do not demonstrate a broken deadline. They also do not substantiate a historical success percentage or establish that spending progress equals project delivery. Repeated paraphrases of 60–65% completion are the same evidence, not several independent commitments.

For the next audit, the specific tests are actual commissioning date per facility, original versus final project cost, revenue/EBITDA attributable to new capacity, and the final FY27 guidance comparison. A commitment ledger must record the original promise, deadline, assessment date and outcome evidence. With no WTT denominator or raw/PPT verification, this answer remains a limited commitment review rather than a completed credibility audit.

---
Skill: credibility-audit
Why: credibility intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.0s.
2. `get_skill_playbook` `{"skill_name": "credibility-audit"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~1,044 response tokens; 0.6s.
3. `get_raw_document` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27", "source": "concall"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~27 response tokens; 2.4s.
4. `get_credibility_data` `{"ticker": "WELCORP", "content": ["scorecard", "patterns", "narrative", "commitments"], "top_k": 50}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~76 response tokens; 5.0s.
5. `get_earnings_data` `{"ticker": "WELCORP", "since_date": "2026-03-10", "content": ["summary", "actions_planned", "actions_executed"], "top_k": 20}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 61.0s.
6. `track_over_time` `{"ticker": "WELCORP", "query": "guidance commitments capex US Saudi commissioning revenue EBITDA net debt", "quarters_back": 2, "sources": ["concall"], "top_k": 6}` — indexes: concall-chunks, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~3,626 response tokens; 13.6s.

Total calls: 6. Response-text input proxy: ~5.0k tokens; answer ~0.6k. Command-rate cost proxy: ~$0.024 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 85.0/100. [Full judgment](judgments/WELCORP_04.json).

---

## WELCORP_05

WELCORP: Write a detailed single-company investment brief: business drivers, latest financials, catalysts, risks, management credibility, broker expectations and valuation context. End with what would invalidate the thesis. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Welspun Corp has a strong export execution narrative and exceptional market momentum, but the available evidence does not complete a valuation-backed investment decision as of 10 September.

**1. Key finding.** Q1 FY27 EBITDA reached INR756 crore, up 35% YoY, with annualized ROCE above 20% and order book around INR25,750 crore. The thesis rests on converting US and Saudi demand while India stays weak. [30 July call, WELCORP Q1 FY27, 6a6c191d01da9335ffb6d70a, overall_summary]

**2. Investment thesis.** The Industry-Leading Order Book and Revenue Visibility theme describes FY28 visibility and emerging FY29 opportunities. Major capex is 60–65% complete; Saudi additions are expected in Q3 FY27 and contribute fully in FY28. The Strong Track Record theme is management's account of delivery, not an independently measured score. These returned themes have no child_count, so their evidence strength cannot be graded from that field. [Same call, summary and named themes]

**3. Risks.** Domestic demand is muted, Jal Jeevan Mission activity constrained by funding, and industry overcapacity persists. Growth is consequently dependent on export conversion and commissioning. Quarterly profit also depends on mix, dispatch and billing timing, so the Q1 margin uplift should not be projected mechanically. [Prolonged Weakness in India Domestic Demand; child records page 12]

**4. Analyst scrutiny.** Available evidence centers on EBIT growth versus volumes, project timing and the reliability of annual guidance. The requested themes_analyst facet was not present in the response; these observations come from the returned page-12 evidence rather than a complete Q&A extraction.

**5. Financials and valuation.** EBITDA and ROCE above are supported. Exact Q1 revenue, PAT, a cash-flow bridge and a full balance sheet were not returned in this case. Raw PPT retrieval failed with NoSuchBucket; fundamentals failed because rebal_data_dump_merged does not exist. Nuvama's 27 July Buy/INR1,890 and Systematix's same-date Hold/1,794 imply a two-broker mean of 1,842. Their CMPs, 1,599 and 1,615, are historical. Systematix uses a SOTP EV/EBITDA framing, but the valuation components and current price necessary to reproduce it were not supplied. [Broker PDFs 0000099193 and 0000099171]

**6. Credibility.** WTT returned zero tracked commitments and null delivery_rate. That is missing coverage, not a 0% or 100% delivery score. The company says it has met or exceeded past guidance; the present evidence does not independently audit that claim.

**7. News alignment.** analyze_divergence reports aligned with no flags, news positive 0.94/negative 0.013 and management P_ratio 0.55. The result supplies no dated underlying news in this call and contains a duplicated theme name. I cannot certify that its alignment describes only the requested six-month window, nor use it as a probability of investment success.

**8. Outlook and monitorables.** On the 4 September factor snapshot, quality percentile is 55.31 (bucket 3), momentum 99.08 (bucket 5) and value 64.53 (bucket 4). Bucket 5 is preserved as returned, despite the command's narrower scale guidance. On 9 September the stock was 0.99% below its 52-week high and 113.22% above its 200-day average, with RSI 78.53 and one-year return 194.52%; relative strength versus Nifty was null. These indicate a strong but extended price trend, not undervaluation. [get_factor_scores; get_stock_technicals, dated snapshots]

The business case merits monitoring US order conversion, Saudi commissioning, domestic demand and the debt/EBITDA-below-1 guardrail. A bullish price trend and supportive call do not fill the missing valuation and cash-flow inputs. I cannot give a substantiated current buy/hold verdict or target price from this incomplete set; the broker targets remain attributed historical opinions.

---
Skill: company-brief
Why: full brief intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.2s.
2. `get_skill_playbook` `{"skill_name": "company-brief"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~1,163 response tokens; 1.0s.
3. `discover_data` `{"ticker": "WELCORP"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 2 top-level items; ~87 response tokens; 1.7s.
4. `get_earnings_data` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27", "content": ["summary", "themes_positive", "themes_negative", "themes_analyst", "evidence"]}` — indexes: concall-chunks, concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~5,014 response tokens; 6.5s.
5. `get_credibility_data` `{"ticker": "WELCORP", "content": ["scorecard", "patterns"]}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 38.3s.
6. `analyze_divergence` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~283 response tokens; 10.7s.
7. `get_factor_scores` `{"ticker": "WELCORP", "factors": ["quality", "momentum", "value"]}` — indexes: not exposed in response; buckets: 3, 4, 5; returned: not exposed as a single count; ~224 response tokens; 9.0s.
8. `get_stock_technicals` `{"ticker": "WELCORP", "fields": ["dist_52wk_high", "dist_200d_ma", "rsi_14d", "cagr_1yr", "rel_strength_nifty50"]}` — indexes: not exposed in response; buckets: not exposed in response; returned: 1; ~97 response tokens; 1.1s.
9. `get_broker_data` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27"}` — indexes: wm-brokers; buckets: not exposed in response; returned: not exposed as a single count; ~9,871 response tokens; 2.8s.
10. `get_fundamentals` `{"ticker": "WELCORP"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~532 response tokens; 1.2s.
11. `get_raw_document` `{"ticker": "WELCORP", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~38 response tokens; 1.2s.

Total calls: 11. Response-text input proxy: ~17.6k tokens; answer ~1.0k. Command-rate cost proxy: ~$0.067 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 82.5/100. [Full judgment](judgments/WELCORP_05.json).

---

## ACUTAAS_01

ACUTAAS: What has materially changed for this company recently? Give the five most important developments from its latest earnings call, news and broker research, explain their earnings implications and identify the next catalyst. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Acutaas's recent story is a strong earnings quarter plus commercialization of new businesses, with product-mix and execution risks still material. These are the five most important developments in the retrieved March 10–September 10 publication window; no indexed news rows were returned, so this is not a claim to cover every announcement through September 10.

1. **28 July: strong Q1 FY27 growth, cautious margin extrapolation.** Revenue rose 59.1% YoY to INR329.7 crore. Management maintained about 25% FY27 growth but guided EBITDA margins broadly in line with FY26, warning that Q1 margins may not persist. This supports earnings growth while arguing against annualizing peak quarterly profitability. [ACUTAAS | Q1 FY27 | overall_summary | 6a69761401da9335ffc5e7f6]
2. **28 July: battery plant validated and supply started.** This is a delivered operating milestone; the volume, utilization and revenue needed to prove a mature ramp were not returned. Lower-margin battery contribution can dilute the benefit of higher-margin businesses. Next catalyst: actual commercial revenue and margin after validation. [Same Q1 summary; Q4 Margin risk from shifting product mix theme, 6 May, 69fc09950429253e0469aa02]
3. **6 May to 28 July: CDMO expansion remains central.** May commentary retained the INR1,000 crore FY28 revenue target; July commentary described a healthy pipeline and confidence in that target. Approximately 30–40 molecules are developed annually according to the July pipeline theme, but development is not equivalent to commercial revenue. Next catalyst: molecule conversions and revenue contribution against the FY28 target. [Q4 overall_summary, 69fc09950429253e0469aa02; Q1 Healthy Commercial Pipeline and Diversification theme, 6a69761401da9335ffc5e7f6]
4. **6 May: Indichem and R&D capacity advance, with valuation risk.** The South Korean R&D center was operational and samples sent to customers; the facility was expected in H2 CY2026. July described progress ahead of schedule. The May call also described INR104 crore goodwill and roughly INR190 crore JV investment, making commercialization and recoverability monitorable risks. An R&D plan for 10x capacity is forward-looking. [Q4 Strategic R&D Expansion and Indichem JV Progress theme; Goodwill and JV impairment risk theme; Q1 summary]
5. **28 July: specialty chemicals transition depresses current sales.** Revenue fell 10.6% as commodity chemicals were phased down and BFC only partly recovered. Future higher-value products may improve the mix, but the current transition gap is already visible. Next catalyst: whether new-product growth offsets the planned decline without eroding consolidated margin guidance. [Q1 overall_summary, 6a69761401da9335ffc5e7f6]

The broker cross-check is limited to one retrieved IDBI Capital report dated 4 May: Buy, TP INR3,001 against then-CMP INR2,597, based on CDMO execution and high-margin commercialization (0000092223__IDBI Capital sees 16% UPSIDE in Acutaas Chemicals-.pdf). This is approximately 15.6% upside at that historical price, not current upside, a broad consensus or a post-Q1 endorsement. No later broker view was returned.

My synthesis: commercialization provides credible growth milestones, but earnings quality depends on the mix and cash returns of the new businesses. The next useful update is quantified battery/CDMO/Indichem revenue, margin and capital deployment—not another repetition of pipeline confidence. News coverage and the interval after the latest retrieved call remain gaps.

---
Skill: latest-update
Why: latest intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.0s.
2. `get_skill_playbook` `{"skill_name": "latest-update"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~989 response tokens; 0.8s.
3. `get_earnings_data` `{"ticker": "ACUTAAS", "since_date": "2026-03-10", "content": ["summary", "themes_positive", "themes_negative"]}` — indexes: concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~3,235 response tokens; 3.9s.
4. `get_news_data` `{"ticker": "ACUTAAS", "query": "ACUTAAS latest developments business update", "date_from": "2026-03-10", "date_to": "2026-09-10", "top_k": 6}` — indexes: not exposed in response; buckets: not exposed in response; returned: 0 top-level items; ~0 response tokens; 1.3s.
5. `get_broker_data` `{"ticker": "ACUTAAS", "since_date": "2026-03-10"}` — indexes: wm-brokers; buckets: not exposed in response; returned: not exposed as a single count; ~2,606 response tokens; 2.0s.

Total calls: 5. Response-text input proxy: ~7.0k tokens; answer ~0.9k. Command-rate cost proxy: ~$0.034 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 93.75/100. [Full judgment](judgments/ACUTAAS_01.json).

---

## ACUTAAS_02

ACUTAAS: Give a detailed Q1FY27 financial review: revenue, EBITDA or EBIT, margin, PAT, cash flow, net debt and key segment/operating metrics. Separate consolidated from standalone, reported from adjusted and recurring from one-off items. Reconcile any disagreement between presentation, call and broker figures. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Acutaas delivered strong Q1 FY27 growth and margin expansion, while inventory absorbed more working capital. INR crore unless specified; these are extracted company-call figures, with no independently retrieved standalone/group reconciliation.

| Metric | Q1 FY27 | Basis |
|---|---:|---|
| Revenue | 329.7 | +59.1% YoY |
| Gross profit | 190.9 | Derived gross margin 57.90% |
| EBITDA | 113.1 | Derived margin 34.30% |
| PAT | 74.9 | +70.4% YoY; derived margin 22.72% |
| Net cash | About 314 | At 30 June 2026 |
| Working-capital days | 99 | Versus 91 in Q4 FY26 |
| Specialty chemicals revenue | 37 | Down 10.6% YoY |

Source: ACUTAAS Q1 FY27 call dated 28 July 2026, document 6a69761401da9335ffc5e7f6, pages 3–4 and Strong Revenue and Profit Growth theme. Margins above are calculations from the stated rounded amounts.

Management attributes profitability to the richer Pharma Intermediates mix and operating efficiencies. Specialty chemicals declined as commodity products were deliberately phased down; BFC's recovery only partly offset that decline (page 3). This is a business-mix transition, not sufficient evidence to classify the whole decline as a one-off accounting adjustment. No separately quantified exceptional-item bridge was returned, so reported and adjusted PAT cannot be equated automatically.

Working capital increased by eight days, chiefly through inventory, partly offset by debtors and creditors improvements. Net cash is a balance-sheet stock and does not establish current-quarter operating cash generation (page 4 and exec). Absolute CFO, capex cash paid and FCF remain unavailable.

FY27 guidance is approximately 25% revenue growth, with EBITDA margin broadly comparable to FY26; management warns that current-quarter margin levels may not persist. Lower-margin battery business ramp-up can offset richer CDMO and specialty mix (pages 7 and 14). Battery validation and initial supply are milestones; the INR1,000 crore CDMO objective remains a target, not Q1 revenue. Planned capex includes around 50 crore electrolyte/pilot spillover and 40–45 crore maintenance, with later R&D/land expenditure not yet quantified (page 7).

Raw PPT retrieval failed with NoSuchBucket, financial-slide retrieval timed out, operating-slide retrieval was empty and the broker query returned no rows. Full segment totals, standalone/consolidated accounts, actual cash-flow statements and a complete reported-to-adjusted reconciliation are therefore still missing. A strong earnings narrative is supported; a complete financial-statement audit is not.

---
Skill: financial-deep-dive
Why: financial intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.3s.
2. `get_skill_playbook` `{"skill_name": "financial-deep-dive"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~1,108 response tokens; 0.6s.
3. `get_raw_document` `{"ticker": "ACUTAAS", "quarter": "Q1", "fy": "FY27", "source": "ppt", "section": "tables"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~38 response tokens; 0.8s.
4. `get_presentation_data` `{"ticker": "ACUTAAS", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA PAT margin financial metrics", "slide_type": "financial_data"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.9s.
5. `get_earnings_data` `{"ticker": "ACUTAAS", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}` — indexes: concall-summaries; buckets: not exposed in response; returned: not exposed as a single count; ~423 response tokens; 1.6s.
6. `get_presentation_data` `{"ticker": "ACUTAAS", "quarter": "Q1", "fy": "FY27", "query": "volumes utilization capacity operational KPIs", "slide_type": "operating_metrics"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 0 top-level items; ~0 response tokens; 1.1s.
7. `track_over_time` `{"ticker": "ACUTAAS", "query": "revenue margin guidance targets", "quarters_back": 2, "sources": ["concall"]}` — indexes: concall-chunks, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~3,211 response tokens; 3.3s.
8. `get_broker_data` `{"ticker": "ACUTAAS", "quarter": "Q1", "fy": "FY27"}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~20 response tokens; 10.8s.
9. `get_earnings_data` `{"ticker": "ACUTAAS", "quarter": "Q1", "fy": "FY27", "query": "revenue EBITDA EBIT PAT consolidated standalone cash flow net debt one-off inventory gain operating volumes", "top_k": 20}` — indexes: concall-chunks, concall-summaries, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~5,801 response tokens; 2.0s.

Total calls: 9. Response-text input proxy: ~10.8k tokens; answer ~0.6k. Command-rate cost proxy: ~$0.042 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 88.75/100. [Full judgment](judgments/ACUTAAS_02.json).

---

## ACUTAAS_03

ACUTAAS: Track battery chemicals, semiconductor chemicals and the CDMO ramp-up, separating validated production from future targets. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Acutaas has evidence of battery supply and some validated CDMO products, while Indichem commercial production and full-scale revenue remain forward milestones. The recent chronology is May–July 2026.

| Business | 6 May disclosure | 28 July disclosure | What remains unproven |
|---|---|---|---|
| Battery chemicals | Two products commercialized; long-term customer contracts; VC/FEC capacity described as 2,000 tonnes | New plant validated and supplying; sequential ramp expected Q2–Q4; theme describes 4,000-tonne capacity and full utilization within about three years | Reconcile 2,000 versus 4,000 capacity scope/date; actual output, utilization and revenue |
| Semiconductor / Indichem | Existing semiconductor shipments to Japan/Korea begun; Indichem R&D operational and samples sent; production to follow construction | R&D commissioned; Indichem plant still under construction, capex completion expected by quarter-end, project revenue next financial year; full capacity in 3–4 years | Plant completion, commercial acceptance and first project revenue |
| CDMO | Several products validated and supplied; first customer has 10-year contract | Management confident of achieving/exceeding INR1,000 crore target; broader product pipeline cited | Actual CDMO revenue and product-level conversion; timeline for this target was not returned in this case |

Sources: ACUTAAS Q4 FY26 call dated 6 May, document 69fc09950429253e0469aa02, pages 3, 10, 11 and 13; Q1 FY27 call dated 28 July, document 6a69761401da9335ffc5e7f6, pages 5, 9 and 11, Battery Chemicals Commercialization theme and exec records.

The capacity figures cannot safely be interpreted as a verified doubling without matching plant/product definitions. Similarly, already-started semiconductor shipments from existing operations are not proof that the new Indichem plant is producing: the July call explicitly keeps that plant under construction. Its R&D commissioning is a separate completed milestone. “End of the current quarter” is relative guidance in a July call, not a confirmed completion date.

July management declined to split CDMO versus non-CDMO Pharma Intermediates performance, while giving indicative segment margins of about 24% for specialty chemicals and 36% for Pharma. Those are not a CDMO margin or an exact new-project profitability forecast. The INR1,000 crore target must remain a target rather than current sales; the retrieved July statement does not establish its deadline.

Two broad cross-source requests timed out. The recovered two-quarter concall timeline and targeted Q1 search support management's stated progress, but provide no independent presentation, WTT or news confirmation. I cannot quantify a delivery rate or claim an exhaustive list of missed promises. The next analyst checks are a reconciled capacity schedule, actual battery sales/utilization, Indichem construction-to-commercial milestones and a separately disclosed CDMO revenue bridge.

---
Skill: entity-tracker
Why: entity intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.2s.
2. `get_skill_playbook` `{"skill_name": "entity-tracker"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~997 response tokens; 0.7s.
3. `search_across_sources` `{"ticker": "ACUTAAS", "query": "ACUTAAS: Track battery chemicals, semiconductor chemicals and the CDMO ramp-up, separating validated production from future targets. What was promised, what has actually happened, and what remains uncertain? Include dates, quantities and evidence across available recent sources.", "top_k": 5}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.7s.
4. `search_across_sources` `{"ticker": "ACUTAAS", "query": "battery semiconductor chemicals CDMO validation production", "top_k": 4}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.6s.
5. `track_over_time` `{"ticker": "ACUTAAS", "query": "battery semiconductor chemicals CDMO validation production", "quarters_back": 2, "sources": ["concall"], "top_k": 6}` — indexes: concall-chunks, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~4,045 response tokens; 6.4s.
6. `get_earnings_data` `{"ticker": "ACUTAAS", "quarter": "Q1", "fy": "FY27", "query": "CDMO revenue target semiconductor Indichem commissioning capacity 2000 4000", "top_k": 8}` — indexes: concall-chunks, concall-themes; buckets: not exposed in response; returned: not exposed as a single count; ~2,196 response tokens; 15.8s.

Total calls: 6. Response-text input proxy: ~7.5k tokens; answer ~0.7k. Command-rate cost proxy: ~$0.033 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **partially_resolved**; quality score 95.0/100. [Full judgment](judgments/ACUTAAS_03.json).

---

## ACUTAAS_04

ACUTAAS: What is the current broker view: latest rating and target price from each available broker, range of targets, shared catalysts and disagreements? Distinguish current recommendations from superseded reports. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

Only one broker report was returned for Acutaas in the requested six-month window. It is insufficient to establish a broad consensus, rating dispersion or a time series of revisions.

| Broker | Report date / period | Rating | Target | Then-CMP | Implied upside then |
|---|---|---|---:|---:|---:|
| IDBI Capital | 4 May 2026 / Q4 FY26 | Buy | INR3,001 | INR2,597 | 15.6%, approximately the report's 16% |

Source: 0000092223__IDBI Capital sees 16% UPSIDE in Acutaas Chemicals-.pdf, recommendation and catalyst chunks. No previous target is supplied. The tool returns broker_count=1, one Buy and average TP=3,001; these describe one retrieved report, not market-wide agreement. The upside is calculated as 3,001 / 2,597 - 1 and uses the May price, not a September quote.

The thesis depends on CDMO commercialization, particularly the Fermion contract and Ankleshwar ramp, plus new R&D capacity and higher-margin molecules. The report's capex-linked CDMO objective is INR10 billion, or INR1,000 crore, by FY28. These are catalysts and estimates rather than reported revenue. Although the hypothesis refers to upward estimates, exact old/new EPS numbers or valuation multiples were not returned, so I cannot quantify an earnings revision or decompose the target change.

The later 28 July Q1 FY27 call provides a useful operational check: revenue rose 59.1% YoY to INR329.7 crore; battery validation and initial supply were reported; CDMO pipeline confidence continued. However, specialty chemicals declined 10.6%, and management explicitly said current-quarter margins may not persist while maintaining roughly 25% FY27 growth and FY26-like EBITDA margins. [ACUTAAS | Q1 FY27 | overall_summary | 6a69761401da9335ffc5e7f6]

My inference is that July supports parts of the commercialization thesis but leaves the future mix/margin and conversion assumptions open. It is not evidence that IDBI reaffirmed its May target after Q1. No competing broker, later report or current share price was retrieved. A defensible comparison needs the latest distinct report per broker, its forecast table, valuation basis and timestamped price before giving a current consensus/upside conclusion.

---
Skill: broker-view
Why: broker intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.0s.
2. `get_skill_playbook` `{"skill_name": "broker-view"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~1,111 response tokens; 0.8s.
3. `get_broker_data` `{"ticker": "ACUTAAS", "since_date": "2026-03-10", "top_k": 30}` — indexes: wm-brokers; buckets: not exposed in response; returned: not exposed as a single count; ~2,606 response tokens; 35.5s.
4. `get_earnings_data` `{"ticker": "ACUTAAS", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.7s.
5. `get_earnings_data` `{"ticker": "ACUTAAS", "quarter": "Q1", "fy": "FY27", "content": ["summary"]}` — indexes: concall-summaries; buckets: not exposed in response; returned: not exposed as a single count; ~423 response tokens; 18.0s.

Total calls: 5. Response-text input proxy: ~4.3k tokens; answer ~0.5k. Command-rate cost proxy: ~$0.021 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **resolved**; quality score 98.75/100. [Full judgment](judgments/ACUTAAS_04.json).

---

## ACUTAAS_05

ACUTAAS: List every available news theme for this company from 2026-08-01 through 2026-09-10 with dates. State whether the list is exhaustive and identify the three most material developments. As of 10 September 2026, use source disclosures published from 10 March through 10 September 2026. Older figures quoted in those disclosures may be shown only as clearly labelled comparators. Cite evidence and state source gaps.

No ACUTAAS news rows were returned by filter_vectors for 1 August–10 September 2026. The response was total=0 and results=[]. A second, date-filtered SQL-mode get_news_data request timed out.

I therefore cannot provide a verified exhaustive list or certify that there were zero company announcements during that interval. The supported finding is only that this retrieval returned no indexed rows. It does not establish completeness of ingestion, coverage across company aliases, or a total number of real-world events. There are no returned news items here to date, cite or deduplicate.

To answer the exhaustive request, the system needs a successful deterministic dated listing with pagination/completeness information and a source-coverage watermark. This answer intentionally remains unresolved rather than presenting an empty search result as a complete announcement history.

---
Skill: quick-lookup
Why: exhaustive news intent.

Flow:

1. `health_check` `{}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~62 response tokens; 1.2s.
2. `get_skill_playbook` `{"skill_name": "quick-lookup"}` — indexes: not exposed in response; buckets: not exposed in response; returned: playbook text; ~1,216 response tokens; 0.6s.
3. `filter_vectors` `{"source": "news", "ticker": "ACUTAAS", "date_from": "2026-08-01", "date_to": "2026-09-10"}` — indexes: not exposed in response; buckets: not exposed in response; returned: 0; ~13 response tokens; 39.8s.
4. `get_news_data` `{"ticker": "ACUTAAS", "date_from": "2026-08-01", "date_to": "2026-09-10", "mode": "sql", "top_k": 100}` — indexes: not exposed in response; buckets: not exposed in response; returned: not exposed as a single count; ~10 response tokens; 60.6s.

Total calls: 4. Response-text input proxy: ~1.4k tokens; answer ~0.2k. Command-rate cost proxy: ~$0.008 (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).

Independent judgment: **appropriate_abstention**; quality score 63.75/100. [Full judgment](judgments/ACUTAAS_05.json).
