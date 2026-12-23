from cohort_b import save

save('INDUSTOWER_02',['financial-deep-dive'],'INDUSTOWER; detailed Q1FY27 financial/operating review with accounting reconciliation; publications 10 March–10 September 2026.', '''## Financial Analysis: INDUSTOWER | Q1FY27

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

The usable conclusion is modest top-line growth with positive FCF and improving energy efficiency, alongside unresolved margin comparability. Missing statements prevent the detailed earnings-quality, net-debt and segment reconciliation requested.''', ['Nonexistent PPT bucket; operating-slide, guidance-history and broker timeouts; broker fallback empty; insufficient financial detail.'], 'partial')

save('SHILPAMED_05',['company-brief'],'SHILPAMED; detailed single-company investment brief and invalidation conditions; Q1FY27 baseline with disclosures 10 March–10 September 2026.', '''## Investment Brief: SHILPAMED | Q1FY27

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

**What would invalidate the thesis:** persistent failure of formulation/biologics launches to convert into sales; utilization failing to improve despite existing capacity; sustained erosion below the approximately 30% EBITDA margin baseline without a funded recovery path; or capital needs materially exceeding the three-year biologics/albumin statement while recurring earnings and cash generation fail to improve. These are analyst-defined tests, not predictions. An investment recommendation is withheld: financial reconciliation, news alignment and surveillance checks are incomplete within the 12-call limit.''', ['Multiple prerequisite/data timeouts; failed divergence; absent PPT/WTT; 12-call limit reached; no surveillance/recommendation; broker rating conflict.'], 'partial')

save('INDUSTOWER_01',['latest-update'],'INDUSTOWER; five recent developments across latest earnings/news/brokers; disclosures 10 March–10 September 2026.', '''## INDUSTOWER — Latest Update | 10 September 2026

Last concall: Q1FY27, broadcast 3 August 2026. Management describes rising rental revenue, healthy cash generation and a strong order pipeline, with energy and renewal/equalization pressure limiting margins. Five developments matter:

1. **Growth and cash generation remained positive:** call gross revenue ₹8,430 crore (+4.6% YoY), core rental revenue +5.2%, free cash flow ₹1,440 crore. The 27 July news summary gives consolidated revenue from operations ₹8,431 crore and profit ₹1,746 crore. The ₹1 crore revenue difference is consistent with the call's rounded ₹84.3 billion versus news ₹84.31 billion, though accounting scope is not independently verified. [INDUSTOWER | Q1FY27 | overall_summary | concall, 2026-08-03] [INDUSTOWER | Q1FY27 | news_theme | news, 2026-07-27]
2. **Delivery visibility strengthened:** management cites tenancy gains, customer network expansion, expired-portfolio migration and tower/colocation additions; the order book supports the next three to four quarters. No order quantity or exact delivery schedule was returned. The earnings implication is more rental capacity if deliveries convert, not guaranteed booked revenue. Network uptime is 99.95%. [INDUSTOWER | Q1FY27 | overall_summary | concall, 2026-08-03]
3. **Energy efficiency improved but margins remained vulnerable:** solar access was added to roughly 3,700 sites and diesel consumption fell 13% despite higher loading. Monsoons and prior-year settlements pressured energy margins; management expects a stronger second half. Cost improvements and actual profitability must be measured separately. [INDUSTOWER | Q1FY27 | overall_summary | concall, 2026-08-03]
4. **Renewals dilute the operating growth:** renewal discounts and equalization on older FY21/FY22 bulk renewals offset new towers, colocations, escalators and 5G loading. This is a current earnings mechanism, not merely negative sentiment. July news relays Nomura's sensitivity: losing all Jio tenancies would cut FY28F EBITDA 9.2%/TP about ₹50, while a 20% renewal discount would cut EBITDA at most 7.8%/TP ₹45. These are broker scenarios, not outcomes. [INDUSTOWER | Q1FY27 | neg_theme | concall, 2026-08-03] [INDUSTOWER | FY28F scenario | news_theme | news citing Nomura, 2026-07-09]
5. **Capital allocation and financial leadership remain watchpoints:** 10 July news announces Abhishek Maheshwari as CFO. May's call announced ₹14/share final dividend within an approximately ₹3,700–3,800 crore distribution and gave no guaranteed minimum payout. July news relays Nomura's expectation of rising dividends and a 6.3% FY28F yield; it is not a board commitment. [INDUSTOWER | date-specific | news_theme | news, 2026-07-10 and 2026-07-09] [INDUSTOWER | Q4FY26 | overall_summary/neg_theme | concall, 2026-05-08]

**Positives:** rental/order-book growth and energy-efficiency progress come from the summary; the positive-theme array was empty, so no positive child_count is invented. **Negatives:** current renewal/equalization pressure; May's persistent negative energy margin (−3.6%, versus −5.2% prior-year comparator quoted in that disclosure) and capital-allocation uncertainty. Child counts absent; cannot grade evidence depth. [INDUSTOWER | Q1FY27/Q4FY26 | overall_summary/neg_theme | concall, 2026-08-03 and 2026-05-08]

**Recent news, newest first:** 27 July results (neutral); 10 July CFO appointment (neutral, duplicate removed); 9 July Nomura Buy/valuation (positive); 9 July Jio renewal sensitivity (positive framing of downside scenarios); 9 July expected shareholder/dividend changes (positive forecasts). The last item says Nomura expected Bharti to add 4.8% after July's blackout, on an existing 51.26% stake; no completion evidence was retrieved, so accumulation is not asserted. [INDUSTOWER | date-specific | news_theme | news]

**Broker consensus:** no recent full broker reports indexed in ticker or company-name retrieval. A news relay says Nomura Buy, TP ₹505, claimed 30% upside, trading 6.1× FY28F EV/EBITDA versus target 7.5×; this is a 9 July single-broker news quote, not current consensus or a verified current-price upside calculation. [INDUSTOWER | FY28F | news_theme | news citing Nomura, 2026-07-09]

**Key watchpoint / next catalyst:** next results should show order-book conversion and whether energy margins improve toward management's second-half expectation, while Jio renewal terms determine how much tenancy growth reaches earnings. Exact results/renewal dates are unavailable. News retrieval ended at 27 July despite a 10 September upper bound; that gap is not confirmation of no August/September news. PPT is unavailable. The broker/data gaps prevent a fully corroborated five-development update.''', ['No full broker reports under ticker or company-name fallback; news sample latest 27 July; absent child_count/PPT; no exact catalyst date.'], 'partial')

save('SHILPAMED_04',['earnings-preview'],'SHILPAMED; next results after Q1FY27; five quantified management questions from latest commitments and recent news; disclosure window 10 March–10 September 2026.', '''## Earnings Preview: SHILPAMED — Q2FY27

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

PPT is unavailable in discovery. The earnings request initially timed out, then recovered; actions retrieval returned only one plan, so the commitment list is not exhaustive. The broker step was optional and not used. Most theme child_count values are absent; the returned generic introductory parent has count 3 and is weak support, not evidence for a material risk.''', ['Initial earnings/playbook timeouts recovered; no WTT denominator; sparse post-call news; presentation unavailable; outstanding plans retrieval incomplete.'], 'partial')

save('SHILPAMED_03',['entity-tracker'],'SHILPAMED; identify and track the latest call\'s most material expansion/product launch; recent multi-quarter commitment evidence; publications 10 March–10 September 2026.', '''## Entity Deep Dive: SHILPAMED — initiative not established

I cannot identify the latest call's most material initiative from the evidence returned in this run. Health passed, but company discovery, cross-source search and a direct Q1FY27 earnings fallback all timed out. No company-specific financial or operating evidence was successfully returned for this question.

**Coverage:** no successfully retrieved concall quarters, PPT pages, WTT commitments or news themes. This is an access failure, not a finding that the company lacks expansion projects or delivery evidence.

**Timeline and commitment track record:** unavailable. It would be misleading to supply promised quantities, commissioning dates, launch status or a delivery score without the underlying disclosures. No pending commitment is classified as a miss.

**PPT cross-reference:** could not be attempted on an evidence-selected initiative because the source-discovery response failed. **Guidance evolution and trajectory:** not assessable.

The necessary next evidence is the latest call's dated initiative-specific plan, a dated realization/launch update, and a presentation or WTT cross-reference. Without those, neither completion nor slippage is established. No outside evidence or another answer's results were substituted.''', ['Company discovery, cross-source search and direct earnings fallback timed out; no financial evidence returned.'], 'blocked')

save('SHILPAMED_01',['latest-update'],'Single ticker SHILPAMED; latest multi-source developments; five-item analytical snapshot; publications 10 March–10 September 2026.', '''## SHILPAMED — Latest Update | 10 September 2026

Latest call: Q1FY27, broadcast 10 August 2026. Management describes record revenue and improving utilization as past investment monetizes. Five developments matter:

1. **Growth accelerated:** call revenue ₹469 crore, +43% YoY, gross margin 71%, EBITDA margin 30%. API revenue ₹260 crore (+15%), formulations ₹198 crore (more than doubled), biologics ₹52 crore (+42%). These total ₹510 crore; without an elimination/scope bridge they are not an additive consolidated breakdown. Earnings implication: richer mix and fixed-cost absorption support operating profit. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10]
2. **Nor-UDCA and specialty formulations support the pipeline:** management cites FY27 orders and planned Phase II studies, while Abraxane, Enzalutamide, Abiraterone and Rotigotine extend launches into FY28 and beyond. Future studies/launches are not delivered sales. [SHILPAMED | Q1FY27 | pos_theme | concall, 2026-08-10]
3. **European biologics opportunity widened:** 6 July news describes Orion's nivolumab biosimilar development/supply partnership: Shilpa develops and exclusively manufactures, Orion registers and sells. Milestone and supply revenue remain prospective and unquantified. A new biologics CEO took office 3 August, reported 8 August. [SHILPAMED | date-specific | news_theme | news, 2026-07-06 and 2026-08-08]
4. **Regulatory risk crystallized:** 18 August news reports a 29 July recall of 27,923 pemetrexed vials, four batches, for discoloration. The company reports no adverse events and expects no material financial effect; that assessment is not independent verification. Separately, the call reports Unicycive's complete response letter and planned third-quarter refiling. Different products, different risks. [SHILPAMED | date-specific | news_theme | news, 2026-08-18] [SHILPAMED | Q1FY27 | neg_theme | concall, 2026-08-10]
5. **Cash deployment and profit quality need scrutiny:** capex about ₹114 crore was mainly internally funded; management expects no major new biologics/albumin spending cycle for at least three years. Systematix says deferred-tax reversal materially boosted PAT, so reported profit growth cannot all be capitalized as recurring. [SHILPAMED | Q1FY27 | overall_summary | concall, 2026-08-10] [SHILPAMED | Q1FY27 | recommendation/risk_factor | Systematix, 2026-08-05]

**Recent news, newest first:** 18 August recall (negative/neutral); 8 August leadership (positive); 6 August share price +5.5% (positive market move; cause unverified); 5 August June-quarter results (neutral); 6 July partnership (positive). Six returned rows contain a duplicate recall theme, leaving five unique themes. This is a sample, not exhaustive coverage. [SHILPAMED | date-specific | news_theme | news]

**Broker view:** Latest retrieved Systematix is labelled Buy, TP ₹635, report CMP ₹722: (635/722−1)×100 = −12.05%. The rating conflicts with downside arithmetic and the source filename; the extraction cannot be resolved here. Its 24 May Hold/₹481 is superseded. InCred's latest retrieved report is 6 April Buy/₹665, predating Q1. Latest-per-broker mean TP ₹650 and range ₹635–665 mix different dates, not a synchronized current consensus. The tool's ₹594 average mixes the superseded report and is not used. Report CMPs are not current prices. [SHILPAMED | Q1FY27/Q4FY26 | recommendation | Systematix, 2026-08-05; InCred, 2026-04-06]

**Key watchpoint / next catalyst:** Unicycive's planned third-quarter refiling is the next stated regulatory event; quarter convention and exact date are unspecified. Watch submission acceptance, recurring earnings and cash conversion after capex. The call's ₹469 crore revenue conflicts with 5 August news consolidated net sales ₹390 crore (₹3.9 billion); no basis bridge is available. News gives consolidated PAT ₹101 crore. Do not silently reconcile these. [SHILPAMED | Q1FY27 | overall_summary/neg_theme | concall, 2026-08-10] [SHILPAMED | Q1FY27 | news_theme | news, 2026-08-05]

PPT unavailable in discovery. Theme child_count absent, so support depth cannot be scored. Latest returned news is 18 August; absence of newer sampled themes does not prove nothing happened.''', ['Unresolved revenue and broker-rating conflicts; absent child_count; news sample not exhaustive.'], 'partial')

save('SHILPAMED_02',['financial-deep-dive'],'SHILPAMED; Q1FY27 detailed financial review; reported/adjusted and consolidation reconciliation; publications 10 March–10 September 2026.', '''## Financial Analysis: SHILPAMED | Q1FY27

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

The most useful next disclosure is the consolidated results statement with segment eliminations, tax bridge, cash-flow statement and net-debt reconciliation. No broker target or estimates are asserted from the failed request.''', ['Raw PPT bucket does not exist; PPT searches empty; broker timeout; exact-date MF response empty; incomplete accounting basis.'], 'partial')
