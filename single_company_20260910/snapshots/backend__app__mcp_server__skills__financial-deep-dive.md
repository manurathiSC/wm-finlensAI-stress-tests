---
name: financial-deep-dive
description: Numbers-first financial analysis from PPT tables, concall narrative, and broker estimates.
---

Numbers-first financial analysis from PPT tables, concall narrative, and broker estimates.

`$ARGUMENTS` = `<TICKER> <QUARTER> <FY>` (e.g. "DLF Q3 FY26"). Required.

---

## Step 1 — Exact Financial Data (2 calls)

PPT raw JSON gives complete structured tables without top_k limits.

```bash
python claudeSupport/call_tool.py get_raw_document '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","source":"ppt","section":"tables"}'
python claudeSupport/call_tool.py get_presentation_data '{"query":"revenue EBITDA PAT margin financial metrics","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","slide_type":"financial_data"}'
```

If PPT not available (get_raw_document returns error):
```bash
python claudeSupport/call_tool.py get_earnings_data '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","content":["summary"]}'
```

## Step 2 — Operational Data (1 call)

```bash
python claudeSupport/call_tool.py get_presentation_data '{"query":"volumes utilization capacity operational KPIs","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","slide_type":"operating_metrics"}'
```

## Step 3 — Guidance History (1 call)

```bash
python claudeSupport/call_tool.py track_over_time '{"query":"revenue margin guidance targets","ticker":"<TICKER>","quarters_back":4,"sources":["concall"]}'
```

## Step 4 — Broker Consensus & Estimates (1 call, optional)

```bash
python claudeSupport/call_tool.py get_broker_data '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>"}'
```

Returns structured consensus block (ratings distribution, avg TP, TP range) + per-broker hypotheses + catalysts + risks.
If no quarter/fy data available for this period, fall back to search mode:
```bash
python claudeSupport/call_tool.py get_broker_data '{"query":"<TICKER> financial estimates target price earnings","ticker":"<TICKER>"}'
```

## Step 5 — Smart Money Context (1 call, optional — include when doing a full deep-dive)

```bash
python claudeSupport/call_tool.py get_mf_holdings '{"mode":"by_stock","ticker":"<TICKER>"}'
```

Extract: fund_count, aggregate_weight, top 10 holders (fund_name, amc, weight). Note any high-conviction active fund positions (weight >5%), or absence thereof (passive index dominated).
Add to the output under a "Institutional Ownership" section.

## Output: Financial Analysis Note

```
## Financial Analysis: <TICKER> | <Q><FY>
[Data sources: PPT page X / Concall / Broker: <broker_name>]

### Key Financial Metrics
[ALWAYS cite source and page reference]

| Metric | Q<n>FY<xx> | Q<n-1>FY<xx> | YoY % | Source |
|--------|-----------|-------------|-------|--------|
| Revenue (₹ cr) | X | X | X% | PPT p.N |
| EBITDA (₹ cr) | X | X | X% | PPT p.N |
| EBITDA Margin | X% | X% | Xbps | PPT p.N |
| PAT (₹ cr) | X | X | X% | PPT p.N |
| Net Debt (₹ cr) | X | X | — | PPT p.N |
| [Key sector metric] | X | X | X% | PPT p.N |

### Operating Metrics
[Volumes, utilization, per-unit economics — exact numbers from operating_metrics slides]
[Format: "X metric: Y units | Z% YoY | Source: [PPT page N]"]

### Management Commentary
[From concall summary — narrative context around the numbers]
[Flag any claims that contradict PPT data]

### Guidance vs Actuals
[From track_over_time — what was guided vs what was delivered]
| Quarter | Guidance Given | Actual | Beat/Miss |
|---------|---------------|--------|-----------|
[Only for quantified guidance items]

### PPT vs Concall Consistency Check
[Flag discrepancies: e.g. "Management claimed Gross Debt Zero but PPT shows Net Debt ₹81,834 cr"]
[Sources: [Concall: claim] vs [PPT page N: actual number]]

### Broker View (if available)
[Rating: Buy/Sell/Hold | Target Price: ₹X | Key thesis: 1 sentence]
[Estimates: FY27E Revenue ₹X cr | EBITDA ₹X cr | EPS ₹X]
[Valuation: X.Xx EV/EBITDA on FY27E]

Caveats: [PPT availability, data source gaps, broker data availability]
```

**Rules:**
- PPT tables are ground truth — use exact numbers, not approximations
- Always cite source and page number for every metric
- Flag PPT vs concall contradictions explicitly — these are high-value analyst insights
- If no PPT data: clearly state "PPT not available" and fall back to concall numbers
- Exact numbers over narrative: ₹81,834 cr, not "approximately ₹80,000 cr"
- Max 8 tool calls total (includes optional MF holdings in Step 5)
