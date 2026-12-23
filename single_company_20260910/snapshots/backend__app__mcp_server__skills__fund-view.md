Fund profile for a named mutual fund — performance, AUM trend, and top holdings.

`$ARGUMENTS` = `<FUND_NAME or AMC>` (e.g. "HDFC Flexi Cap" or "Mirae Large Cap"). Required.

---

## Step 1 — Find Fund ID (1 call)

```bash
python claudeSupport/call_tool.py get_mf_universe '{"name_search":"<FUND_NAME_PARTIAL>","sector":"Equity","active":true}'
```

Or by AMC:
```bash
python claudeSupport/call_tool.py get_mf_universe '{"amc":"<AMC_NAME>","name_search":"<FUND_TYPE>","sector":"Equity"}'
```

Extract: mf_id, name, amc, risk_classification, expense_ratio, benchmark_idx, fund_start_date_derived.
If multiple matches, pick the one that best matches (prefer Regular Plan over Direct for comparison, unless user asked for Direct).

## Step 2 — NAV Performance + AUM (1 call)

```bash
python claudeSupport/call_tool.py get_mf_nav '{"mf_id":"<MF_ID>","compute_returns":true}'
```

Extract: latest_nav, latest_nav_date, latest_aum, return_1m, return_3m, return_6m, return_1y.

## Step 3 — Top Holdings (1 call)

```bash
python claudeSupport/call_tool.py get_mf_holdings '{"mode":"by_fund","mf_id":"<MF_ID>","min_weight":1.0}'
```

Extract: as_of, top 10 holdings by weight (ticker, title, weight, type). Note any high-conviction positions (weight >5%), sector concentration.

---

## Output: Fund Profile

```
## Fund Profile: <FUND_NAME> | <as_of>

### Fund Metadata
- AMC: <amc>
- Category: <sector> | <risk_classification>
- Benchmark: <benchmark_idx>
- Expense Ratio: <expense_ratio>% | Inception: <fund_start_date>

### Performance
| Horizon | Return |
|---------|--------|
| 1 Month | X.XX%  |
| 3 Month | X.XX%  |
| 6 Month | X.XX%  |
| 1 Year  | X.XX%  |

AUM: ₹<latest_aum> Cr (as of <latest_aum_date>)
[NAV available as of <latest_nav_date>]

### Top Holdings (as of <as_of>)
| Rank | Ticker | Company | Weight | Type |
|------|--------|---------|--------|------|
| 1    | XXX    | ...     | X.XX%  | Equity |
...

Top sector concentration: [e.g. "Financials (35%), IT (20%), Consumer (12%)"]

### Fund Summary
[2–3 sentences. Examples:]
- "HDFC Flexi Cap is a high-conviction active fund (₹40,000 Cr AUM) with a 1Y return of X% vs NIFTY 500. Top holdings are concentrated in large-cap Financials and IT, with HDFC Bank at 8% — a significant overweight."
- "Mirae Asset Large Cap has delivered X% over 1Y against the NIFTY 100 benchmark. Portfolio is broadly diversified across 60+ stocks; no single name above 5%."
- "Axis Small Cap Fund (₹X Cr AUM) shows heavy exposure to mid/small IT and healthcare. 1Y return of X% in a difficult small-cap environment."
```

**Rules:**
- If multiple fund share plans (Direct/Regular/IDCW) exist, use Regular Growth Plan as default unless user specified
- Returns are approximate — computed from NAV series, may differ slightly from official factsheets
- Max 3 tool calls total (universe + nav + holdings)
- Always show the as_of date for holdings — they may lag by 2–4 weeks from fund disclosure cycle
