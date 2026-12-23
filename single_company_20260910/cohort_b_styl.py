from cohort_b import read,save

save('STYL_05',['smart-money'],'STYL; mutual-fund accumulation, recent holdings comparison and active holders; observations/disclosures 10 March–10 September 2026.', '''## Smart Money: STYL | 10 September 2026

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

**Verdict:** meaningful active-strategy exposure is visible in one snapshot, especially Franklin and PPFAS, but no defensible accumulation/distribution trend can be inferred. Missing earlier holdings, share counts, validated fund classifications and company-level ownership denominator prevent that conclusion. Snapshot dates are observations; original portfolio publication dates were not exposed.''', ['Shareholding table missing; earlier holdings snapshots empty; universe timed out; plan duplication/zero weights; no stock quantities; AUM units/publication dates absent.'], 'partial')

save('STYL_04',['broker-view'],'STYL; latest per-broker ratings/targets, consensus, catalysts and superseded-report check; 10 March–10 September 2026 publication window.', '''## Broker View: STYL | 10 September 2026

**Data: zero broker recommendations returned.** Discovery exposed no broker coverage, the STYL retrieval since 10 March was empty, and the company-name fallback “Seshaasai Technologies” also returned no brokers, catalysts or risks. The Q4FY26/Q1FY27 broker timeline contained no entries. [STYL | 2026-03-10–2026-09-10 | broker retrieval/discovery | MCP broker tools]

| Requested output | Evidence-backed result |
|---|---|
| Latest rating and TP per broker | No records available to list |
| Current versus superseded reports | No report dates/history returned; cannot distinguish |
| Average/range of targets | Undefined, not ₹0 |
| CMP and upside | Not available |
| Shared catalysts / disagreements | Cannot assess without two or more broker views |

**Management narrative, for context only:** the 31 July call says Q1 revenue +21.1% YoY, EBITDA margin 25.1%, PAT ₹60 crore, IoT growth 145% and 18% revenue mix. It guides FY27 revenue growth 8–12% while avoiding precise margin guidance; premium cards and IoT are growth drivers, with communication/fulfilment expected broadly flat. These are management claims, not analyst forecasts or consensus. [STYL | Q1FY27 | overall_summary/pos_theme/neg_theme | concall, 2026-07-31]

**Broker versus management alignment:** unassessable. Empty broker coverage is neither agreement with management nor a negative rating. No target, valuation multiple, upgrade/downgrade or broker risk is invented, and the empty timeline's generic “new” trajectory is not an initiation of coverage. The supplied evidence cannot answer the requested current broker picture; it establishes a source-coverage gap.''', ['Broker discovery empty; ticker/company-name retrieval empty; broker timeline empty; no consensus denominator.'], 'partial')

save('STYL_03',['entity-tracker'],'STYL; IoT growth and Bengaluru/Nagpur capacity delivery; Q4FY26–Q1FY27 disclosures inside 10 March–10 September 2026.', '''## Entity Deep Dive: IoT and Bengaluru/Nagpur expansion (STYL)

Coverage: two concall quarters, no PPT or WTT results in source discovery, and no independent news confirmation. The trajectory tool says “new” with empty persistence_signals; the dated evidence itself shows an initiative continuing across two quarters.

**26 May 2026, Q4FY26:** Navi Mumbai and Kundli were operational; Nagpur and Bengaluru remained under construction. Bengaluru had GSMA SAS-UP certification for SIM/eSIM processes, yet remaining compliance steps still gated eSIM commercialization, with revenues expected from H2. SIM capacity was about 7 million/month at approximately 30% utilization; RFID utilization was about 70% over FY26 and 80–85% in Q4. These are distinct product/facility milestones: certification is not proof that a new metal-card plant is commercially producing. [STYL | Q4FY26 | exec/pos_theme | concall, 2026-05-26] [STYL | Q4FY26 | parent | concall, 2026-05-26 | p.3]

May's planned capex was ₹160–200 crore across Payment Solutions, IoT and modernization, partly from IPO proceeds. Management would revisit FY27 guidance after Q1 and did not commit to quantified margin expansion. An investor's proposed 20% IoT share is a question, not company guidance. [STYL | Q4FY26 | child/parent | concall, 2026-05-26 | p.16]

**31 July 2026, Q1FY27 actuals:** IoT revenue grew 145% YoY and reached 18% of revenue; overall revenue grew 21.1%, EBITDA margin was 25.1%, PAT ₹60 crore and cash ₹369 crore. These demonstrate existing-business growth, not revenue already earned by unfinished Bengaluru/Nagpur facilities. Both sites still remained under construction. [STYL | Q1FY27 | overall_summary | concall, 2026-07-31] [STYL | Q1FY27 | child | concall, 2026-07-31 | p.3]

**Current promises:** “Nagpur and Bengaluru facilities remain under construction, and the Bengaluru facility is expected to become operational by the end of the calendar year after regulatory approvals.” Management expects modest possible current-year contribution and meaningful FY28 revenue, with no plant revenue target. A separate metal-card passage says certification/compliance begins by Q4 while operations are targeted before calendar year-end; the Q4 convention needs clarification rather than converting it into a precise fiscal-quarter deadline. Nagpur has no firm completion date in the returned evidence. [STYL | Q1FY27 | child/cluster | concall, 2026-07-31 | p.3] [STYL | Q1FY27 | child | concall, 2026-07-31 | p.7] [STYL | Q1FY27 | child | concall, 2026-07-31 | p.12]

**Guidance evolution:** July states FY27 growth 8–12% and IoT mix around 15–18% by year-end; a page-10 passage cites roughly 45% IoT growth in the current year and 35–40% the following year, versus the 145% achieved Q1 rate. Quarter growth and full-year forecasts are different measures. July capex summary is ₹140–160 crore, below May's ₹160–200 crore; no scope/timing bridge was returned. More seriously, the page-7 parent says “INR 140 million” from IPO proceeds (₹14 crore), conflicting with the summary's crore-scale range. This may describe different funding scope or an extraction error, but the evidence cannot resolve it. Do not silently change units. [STYL | Q1FY27 | overall_summary/parent | concall, 2026-07-31 | p.10] [STYL | Q1FY27 | parent | concall, 2026-07-31 | p.7]

**Delivery assessment:** existing IoT growth and the earlier Navi Mumbai/Kundli commissioning are achieved milestones. Bengaluru/Nagpur completion, approval, commercial ramp and forecast revenue remain pending/unverified, not failed. No WTT commitment/deviation assessment returned, so none is invented; source discovery permitted only concall follow-up. Typical parent child_count is 2–3 (weak support), with one growth-outlook parent at 5. The key monitorables are approval/certification dates, production start, capacity in units, site-specific sales and a reconciled capex/funding schedule. PPT absence prevents financial cross-checking.''', ['Concall-only evidence; no WTT/PPT; capex unit/scope conflict; Bengaluru Q4/calendar-year wording; Nagpur date missing.'], 'partial')

save('STYL_02',['financial-deep-dive'],'STYL; detailed Q1FY27 financial and accounting-basis review; publications 10 March–10 September 2026.', '''## Financial Analysis: STYL | Q1FY27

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

The evidence shows strong YoY mix-led growth but lower sequential profitability than Q4, with a cash balance available for forecast capex. It cannot establish the complete financial review or earnings normalization requested.''', ['Missing PPT bucket; empty slides/broker/fallback; insufficient absolute financial metrics and accounting basis; exact-date MF empty.'], 'partial')

save('STYL_01',['latest-update'],'STYL; five recent earnings/news/broker developments; latest Q1FY27 call with disclosures 10 March–10 September 2026.', '''## STYL — Latest Update | 10 September 2026

Latest call: Q1FY27, broadcast 31 July. Operating growth is being led by IoT and improved earnings leverage, while material costs and uncertain utilization constrain margin guidance. News and broker retrieval returned no evidence for the requested window, so these five developments are call-led, not independently cross-source corroborated.

1. **Earnings outgrew revenue:** Q1 revenue grew 21.1% YoY, EBITDA margin reached 25.1%, and PAT was ₹60 crore. Material cost was 58.34% of sales with pressure from materials, FX, freight and logistics; margin expansion therefore should not be projected mechanically. Absolute revenue/EBITDA and adjustment/consolidation bridges were not returned. [STYL | Q1FY27 | overall_summary | concall, 2026-07-31]
2. **IoT became the principal growth engine:** revenue +145% YoY and 18% of total revenue. RFID's traceability use cases span retail, logistics, pharmaceuticals and manufacturing. Management expects 15–18% year-end mix; a Q1 18% mix is not proof of full-year delivery. [STYL | Q1FY27 | child/parent | concall, 2026-07-31 | p.3] [STYL | Q1FY27 | parent | concall, 2026-07-31 | p.12]
3. **SIM utilization and customer penetration improved:** Q1 capacity utilization was about 40%, versus about 30% discussed in May; the company said it supplies about 20–25% of a large operator's prepaid/postpaid SIM needs after four-to-five months. This is an operating ramp, not proof that eSIM certification and commercialization are complete. [STYL | Q1FY27 | parent/exec | concall, 2026-07-31 | p.11] [STYL | Q4FY26 | neg_theme | concall, 2026-05-26]
4. **Capacity spending moved toward future revenue:** cash is ₹369 crore and capex outlook ₹140–160 crore. Bengaluru is expected commercially operational by year-end, with meaningful revenue from FY28; targets are not quantified. Nagpur is also identified as an expansion location, but no separate commissioning date is returned. May's ₹160–200 crore capex discussion and ₹398 crore year-end cash are earlier disclosed comparators, not current balances. [STYL | Q1FY27 | overall_summary/parent | concall, 2026-07-31 | p.12] [STYL | Q4FY26 | overall_summary | concall, 2026-05-26]
5. **Top-line guidance is more explicit than margin guidance:** July reiterates 8–12% FY27 revenue growth and stronger H2 than H1, after May declined formal guidance pending Q1. Despite the 21.1% Q1 growth, management gives no numerical EBITDA/PAT margin target. Communication/fulfilment provides recurring demand but is expected broadly flat; sustained payment-card issuance weakness and concentrated customers remain relevant May risk disclosures. [STYL | Q1FY27 | overall_summary/neg_theme | concall, 2026-07-31] [STYL | Q4FY26 | neg_theme | concall, 2026-05-26]

**Positive signals:** IoT mix/growth and SIM ramp. **Negative signals:** margin forecasting uncertainty and flat communication/fulfilment. The positive-theme retrieval array was empty; supporting focused parent rows have child_count 3 and are weakly supported by the playbook threshold, not high-confidence breadth.

**Recent news / broker consensus:** no themes returned between 10 March and 10 September; no recent broker reports indexed under STYL. There is no news date range to display beyond the queried window, and no rating, TP, report CMP or upside to calculate. Empty indexed responses do not prove real-world absence of coverage.

**Key watchpoint / next catalyst:** verify the Bengaluru commercial-start milestone around year-end and whether IoT/SIM conversion supports the 8–12% FY27 growth range without further working-capital absorption. July says chip inventories have risen; earnings growth must translate into cash. The exact next results date and year-end convention were not independently resolved. PPT unavailable; no cross-source contradiction test is possible with empty news/broker data. [STYL | Q1FY27 | parent | concall, 2026-07-31 | p.12]''', ['No news/broker evidence under ticker; no PPT; sparse positive-theme retrieval; future milestones not confirmed.'], 'partial')
