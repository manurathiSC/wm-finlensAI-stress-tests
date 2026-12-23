---
name: price-momentum
description: 52-week performance analysis for a stock vs NIFTY 50 benchmark — absolute return, relative return, and key inflection points.
---

52-week performance analysis for a stock vs NIFTY 50 benchmark — absolute return, relative return, and key inflection points.

`$ARGUMENTS` = `<TICKER> [<PERIOD_LABEL>]`. TICKER required. PERIOD_LABEL optional (e.g. "FY26", "last 6 months").

---

## Period resolution

**If period specified:** compute start_date / end_date from the label.
**If no period:** default to 52-week lookback — `start_date` = today − 365 days, `end_date` = today.
Use `limit=252` to cap at one trading year of daily data.

---

## Step 1 — Fetch stock time-series (1 call)

```
python claudeSupport/call_tool.py get_stock_prices \
  '{"mode":"by_ticker","ticker":"<TICKER>","start_date":"<start_date>","end_date":"<end_date>","limit":252}'
```

---

## Step 2 — Fetch NIFTY 50 same window (1 call)

```
python claudeSupport/call_tool.py get_index_prices \
  '{"mode":"by_ticker","ticker":"NIFTY 50","start_date":"<start_date>","end_date":"<end_date>","limit":252}'
```

---

## Step 3 (optional) — Narrative context (1 call)

If the user asks "why did the stock move" or wants inflection context:

```
python claudeSupport/call_tool.py get_earnings_data \
  '{"ticker":"<TICKER>","query":"guidance revenue growth outlook","content":["summary"]}'
```

Use the summary to annotate inflection dates in the chart narrative.

---

## Step 4 — Compute and assemble

Compute from the OHLCV arrays (use `close` prices):

- **Absolute return** = (last close − first close) / first close × 100
- **NIFTY return** = same formula on NIFTY 50
- **Relative return** = absolute − NIFTY (alpha)
- **52-week high/low** = max/min of `high` / `low` columns
- **Current vs 52w high** = (last close − 52w high) / 52w high × 100

### Price Momentum — TICKER

**Period:** start_date to end_date

| Metric | TICKER | NIFTY 50 |
|--------|--------|----------|
| Return | X% | Y% |
| Relative alpha | Z% | — |
| 52-week high | ₹H | — |
| 52-week low | ₹L | — |
| Current vs 52w high | −X% | — |

**Key inflection points** (identify 2-3 dates where close moved >3% in a day):
- YYYY-MM-DD: +X% — [reason if known from concall context]

**Momentum characterisation:** Outperformer / Underperformer / In-line. 1 sentence on trend direction.

---

## Rules

- Max 3 tool calls
- Always include NIFTY 50 as benchmark
- Flag data gaps (weekends, holidays) — do not interpolate
- Cite: `[TICKER | PostgreSQL price data | NIFTY 50 index data]`
