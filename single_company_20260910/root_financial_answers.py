from save_answer import save

save('PCBL_02','financial-deep-dive', '''PCBL's Q1 FY27 earnings improved sharply, but temporary inventory benefits limit how much of the margin can be extrapolated. Amounts below are INR crore; the call explicitly describes consolidated performance.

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

Net debt, gross debt, absolute operating/free cash flow, a complete segment reconciliation, standalone figures and a reliable reported-to-adjusted PAT bridge were not retrieved. They are unavailable here, not zero. Raw PPT retrieval returned NoSuchBucket, both slide searches were empty, and the quarter-specific broker query timed out. This is a partial financial deep dive; the primary financial tables are necessary before completing the cash-flow and consolidated/standalone reconciliation.''')

save('FSL_02','financial-deep-dive', '''Firstsource's Q1 FY27 operating growth is stronger than its reported profit suggests, but the exceptional-item bridge still needs the original financial table. All amounts are INR crore, converted from the source's million/billion units.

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

Raw presentation retrieval failed with NoSuchBucket, slide searches returned no rows, and the broker query returned no reports. EBITDA, standalone accounts, cash-flow statements and exact adjusted-to-reported reconciliation remain open. The answer supports operating analysis but is not a complete set of financial statements.''')

save('WELCORP_02','financial-deep-dive', '''Welspun Corp's strongest supported Q1 FY27 financial facts are record EBITDA and a net-cash balance. The retrieved evidence does not support a complete P&L or cash-flow reconstruction.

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

Raw PPT retrieval failed with NoSuchBucket; slide and timeline recovery also failed or returned no usable tables. Revenue, PAT, standalone/group reconciliation, segment margins and an exact operating-cash-flow/net-debt bridge remain unverified. No missing metric has been imputed from the order book, broker targets or net cash.''')

save('ACUTAAS_02','financial-deep-dive', '''Acutaas delivered strong Q1 FY27 growth and margin expansion, while inventory absorbed more working capital. INR crore unless specified; these are extracted company-call figures, with no independently retrieved standalone/group reconciliation.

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

Raw PPT retrieval failed with NoSuchBucket, financial-slide retrieval timed out, operating-slide retrieval was empty and the broker query returned no rows. Full segment totals, standalone/consolidated accounts, actual cash-flow statements and a complete reported-to-adjusted reconciliation are therefore still missing. A strong earnings narrative is supported; a complete financial-statement audit is not.''')
