---
name: price-context
description: Point-in-time stock and index price lookup — prices for one or more stocks and indices on a specific date.
---

Point-in-time stock and index price lookup — prices for one or more stocks and indices on a specific date.

`$ARGUMENTS` = `<DATE> [<TICKER_LIST>]`. DATE required (YYYY-MM-DD). TICKER_LIST optional.

---

## Step 1 — Fetch stock prices on date (1 call)

If specific tickers requested:
```
python claudeSupport/call_tool.py get_stock_prices \
  '{"mode":"by_date","trade_date":"<DATE>","tickers":["TICKER1","TICKER2",...]}'
```

If no tickers specified (full market snapshot — use sparingly):
```
python claudeSupport/call_tool.py get_stock_prices \
  '{"mode":"by_date","trade_date":"<DATE>","limit":200}'
```

---

## Step 2 — Fetch index levels on same date (1 call)

```
python claudeSupport/call_tool.py get_index_prices \
  '{"mode":"by_date","trade_date":"<DATE>"}'
```

Returns all available indices (NIFTY 50, NIFTY BANK, NIFTY IT, sector indices, etc.).

---

## Step 3 — Assemble output

### Price Snapshot — DATE

**Stocks:**

| Ticker | Open | High | Low | Close | Volume |
|--------|------|------|-----|-------|--------|
| ...    | ...  | ...  | ... | ...   | ...    |

**Indices:**

| Index | Close | Change (if prev available) |
|-------|-------|---------------------------|
| NIFTY 50 | ... | — |
| NIFTY BANK | ... | — |
| ...      | ... | — |

**Note:** If `[]` returned for the date (exchange holiday / weekend), state that clearly and suggest the nearest trading day.

---

## Rules

- Max 2 tool calls
- If date falls on a weekend or holiday, inform the user and suggest checking the prior Friday or next Monday
- For peer group comparisons: always include NIFTY 50 close as market reference
- Cite: `[TICKER | DATE | PostgreSQL price data]`
