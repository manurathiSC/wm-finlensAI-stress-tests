from cohort_b import read,save

save('IDEAFORGE_05',['financial-deep-dive'],'IDEAFORGE; compact bull/base/bear valuation using latest earnings and available broker estimates; disclosures 10 March–10 September 2026; no invented target.', '''## Financial and Valuation Scenarios: IDEAFORGE | 10 September 2026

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

**What completes the valuation:** dated broker FY27/FY28 estimates and comparable valuation multiples, reconciled standalone/consolidated accounts, post-raise cash/debt, fully diluted share count and a revenue/acceptance schedule. Until those are available, the table is an auditable scenario framework, not an investment recommendation. QIP cash would enter the net-debt bridge only after receipt/use reconciliation and without double counting financing or dilution.''', ['No broker estimates/multiples; PPT unavailable; accounting basis and net debt/diluted shares absent; hypothetical scenario inputs clearly separated; numeric target withheld.'], 'partial')

save('IDEAFORGE_04',['risk-radar'],'IDEAFORGE; three earnings risks for Q2/Q3FY27 with mitigation and measurable warnings; publications 10 March–10 September 2026.', '''## Risk Brief: IDEAFORGE | Next two quarters after Q1FY27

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

**Evidence strength / analyst scrutiny:** relevant parents have child_count 2–4, all weakly supported under the playbook threshold. May investors probed GNSS chips, IMUs, specialized communications and win rates; the original current analyst-facet retrieval timed out, so a complete Q1 analyst-versus-management gap analysis is unavailable. News confirmation was not triggered because three-quarter persistence was not established; there is no independently verified market sentiment trajectory. PPT was unavailable in discovery. These are ranked mechanisms with source gaps, not estimated earnings downgrades.''', ['Initial multi-facet earnings timeout recovered by focused query; two-quarter coverage only; weak child_count; no market confirmation/PPT or full analyst facet.'], 'partial')

save('IDEAFORGE_03',['entity-tracker'],'IDEAFORGE; drone backlog conversion, thermal-component constraints, Q3 commitments and QIP funding; Q4FY26–Q1FY27 disclosures 10 March–10 September 2026.', '''## Entity Deep Dive: Backlog conversion and funding (IDEAFORGE)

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

**Trajectory:** the central Q3 timeline is maintained between May and August, with partial conversion achieved and the remainder pending. The tool's “new” label and empty persistence list do not erase this two-quarter history. Parent child_count 2–4 is weak support under the playbook threshold. Unit quantities, contract-specific deadlines, new-order bridge, post-June deliveries, QIP use and independent financial verification remain missing.''', ['Concall-only discovery; no WTT/PPT; no contract-level quantities or backlog roll-forward; QIP timing/use not independently verified.'], 'partial')

save('IDEAFORGE_02',['financial-deep-dive'],'IDEAFORGE; Q1FY27 detailed financial/operating review and accounting reconciliation; publications 10 March–10 September 2026.', '''## Financial Analysis: IDEAFORGE | Q1FY27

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

PPT/call/broker reconciliation is incomplete because only call data returned. Missing PAT, actual margin, consolidated/standalone statements, cash flow and debt prevent the full requested review.''', ['PPT bucket missing; slide searches empty; both broker requests timed out; incomplete accounting details; MF plan duplication.'], 'partial')

save('IDEAFORGE_01',['latest-update'],'IDEAFORGE; five material latest developments and next catalyst across earnings/news/brokers; disclosures 10 March–10 September 2026.', '''## IDEAFORGE — Latest Update | 10 September 2026

Last call: Q1FY27, broadcast 18 August. Management describes improving demand and positive EBITDA, but backlog conversion remains exposed to thermal-camera/electronics supply constraints. Five developments matter:

1. **Execution remains the core earnings driver:** revenue ₹68.6 crore and positive EBITDA; opening backlog exceeded ₹300 crore and June-end backlog was about ₹256.8 crore, with more than 20% converted into revenue. Remaining delivery by Q3 remains a commitment, not an achieved result. Closing backlog cannot be reconciled from a rounded opening figure without order inflows/cancellations. [IDEAFORGE | Q1FY27 | overall_summary | concall, 2026-08-18]
2. **Component constraints affect mix and timing:** thermal cameras/electronics shortages created gross-margin pressure and timing shifts, although management expects to protect customer delivery commitments. The negative theme describes delivery delays while the summary says commitments should not slip: distinguish intermediate shipment/component delays from a missed final contractual date. The earnings risk is delayed revenue and a weaker product mix. [IDEAFORGE | Q1FY27 | overall_summary/neg_theme | concall, 2026-08-18]
3. **QIP funding was completed after quarter-end:** 10 July news reports ₹500 crore raised through about 6.28 million shares at ₹795, roughly 14.5% of pre-issue capital. This strengthens financing but dilutes holders; ₹795×6.28 million is approximately ₹499.26 crore, consistent only to rounded reported issue quantities. The earlier 8 July launch was not the completion date. It is not cash already on the 30 June balance sheet. [IDEAFORGE | date-specific | news_theme | news, 2026-07-10 and 2026-07-08]
4. **YETI progressed but is still developmental:** the call reports an integrated tethered-hover technical demonstrator and a second demonstrator in design; potential debt support is ₹151 crore. News on 31 July reports TDB in-principle assistance approval, not funds disbursed or a commercial order. Funding/technical milestones may support future growth but should not be counted as realized sales. [IDEAFORGE | Q1FY27 | overall_summary/pos_theme | concall, 2026-08-18] [IDEAFORGE | date-specific | news_theme | news, 2026-07-31]
5. **Product breadth and market response diverged:** Q6 V2 GEO gained DGCA type certification, bringing certified platforms to six; ZOLT hybrid/combat work and international not-for-resale units remain at different development/procurement stages. Separately, 11 August news reports a 5% pre-open share decline after quarterly results. That is a reported market observation, not an independently calculated return or proof of what caused selling. [IDEAFORGE | Q1FY27 | pos_theme | concall, 2026-08-18] [IDEAFORGE | date-specific | news_theme | news, 2026-08-11]

**Positives:** technical certification/pipeline progress and potential defense/logistics/international opportunities. **Negatives:** component availability and long procurement/working-capital cycles; May research material also records limited disclosure on new orders and international conversion. Child_count is absent for these themes, so support breadth cannot be graded. [IDEAFORGE | Q1FY27/Q4FY26 | pos_theme/neg_theme | concall, 2026-08-18 and 2026-05-11]

**Recent news, newest first:** 11 August pre-open fall (negative); 31 July TDB in-principle assistance (positive, duplicate removed); 10 July QIP completion (positive funding event); 8 July QIP launch (positive, two related themes consolidated). These sampled themes do not exhaust the requested window, and latest returned news predates the latest call.

**Broker view:** no recent full broker reports indexed under ticker or company-name fallback. No consensus rating, TP, current CMP or upside can be calculated. QIP bookrunners are not treated as research recommendations.

**Key watchpoint / next catalyst:** Q2 progress toward delivery of the remaining backlog by Q3, including thermal-camera availability and customer acceptance, is the next earnings test; exact results dates are not available. The next YETI financing milestone is definitive assistance/disbursement after in-principle approval. Do not equate a technical demonstrator with commercial production or QIP proceeds with recurring earnings. PPT is unavailable. [IDEAFORGE | Q1FY27 | overall_summary | concall, 2026-08-18]''', ['No broker/PPT; news sample with duplicates; backlog roll-forward absent; QIP post-quarter and YETI conditional support separated.'], 'partial')
