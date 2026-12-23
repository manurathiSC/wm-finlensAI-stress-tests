---
name: earnings-reaction
description: Analyse stock price reaction around an earnings call — T-2 to T+5 window vs NIFTY 50.
---

Analyse stock price reaction around an earnings call — T-2 to T+5 window vs NIFTY 50.

`$ARGUMENTS` = `<TICKER> <QUARTER> <FY>`. All three required.

---

## Step 1 — Get broadcast date (1 call)

```
python claudeSupport/call_tool.py get_earnings_data \
  '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","content":["summary"]}'
```

Extract `broadcast_date` from the summary metadata (field: `broadcast_date` or `broadcast_date_ts`).
Convert to YYYY-MM-DD. Call this date **T**.

Compute:
- `start_date` = T − 2 calendar days
- `end_date`   = T + 5 calendar days

If `broadcast_date` is unavailable, skip to Step 2 with the approximate quarter-end date.

---

## Step 2 — Fetch stock OHLCV window (1 call)

```
python claudeSupport/call_tool.py get_stock_prices \
  '{"mode":"by_ticker","ticker":"<TICKER>","start_date":"<start_date>","end_date":"<end_date>"}'
```

---

## Step 3 — Fetch NIFTY 50 same window (1 call)

```
python claudeSupport/call_tool.py get_index_prices \
  '{"mode":"by_ticker","ticker":"NIFTY 50","start_date":"<start_date>","end_date":"<end_date>"}'
```

---

## Step 4 — Assemble output

### Earnings Reaction — TICKER Q{n}FY{xx}

**Broadcast date:** YYYY-MM-DD

| Date | Open | Close | Change % | NIFTY Close | NIFTY Chg % | Relative |
|------|------|-------|----------|-------------|-------------|----------|
| T-2  | ...  | ...   | ...      | ...         | ...         | ...      |
| T-1  | ...  | ...   | ...      | ...         | ...         | ...      |
| T    | ...  | ...   | ...      | ...         | ...         | ...      |
| T+1  | ...  | ...   | ...      | ...         | ...         | ...      |
| T+2  | ...  | ...   | ...      | ...         | ...         | ...      |
| T+3  | ...  | ...   | ...      | ...         | ...         | ...      |
| T+5  | ...  | ...   | ...      | ...         | ...         | ...      |

**T+1 move:** +X% (gap up / gap down / flat)
**5-day cumulative:** +X% stock vs +Y% NIFTY → relative outperformance / underperformance of Z%
**Pattern:** sustained / faded / reversed

**Key observation:** 1-2 sentences on what the market reaction implies (e.g. "results beat expectations → sustained rally" or "guidance disappointed → gap down, faded further").

---

## Rules

- Max 3 tool calls
- If stock data is missing for T (exchange holiday or data gap), use T+1 as the reaction day and note it
- Relative = stock change % − NIFTY change % on each day
- Do not infer causality beyond what the data shows; flag if another macro event coincides with T
- Always cite: `[TICKER | QnFYxx | PostgreSQL price data]`
