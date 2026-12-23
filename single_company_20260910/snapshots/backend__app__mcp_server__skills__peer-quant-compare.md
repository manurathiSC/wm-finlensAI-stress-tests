Side-by-side comparison of 2–4 NSE stocks across quant factor scores, technicals, and earnings narrative.

`$ARGUMENTS` = `<TICKER1> <TICKER2> [TICKER3] [TICKER4] [QUARTER] [FY]` (e.g. "DLF PRESTIGE BRIGADE Q3 FY26")

---

## Step 1 — Factor Scores (1 call, all tickers)

```bash
python claudeSupport/call_tool.py get_factor_scores '{"tickers":["<TICKER1>","<TICKER2>","<TICKER3>"],"factors":["quality","momentum","value","stg"]}'
```

Extract per ticker: quality/momentum/value/stg bucket (0–4) and percentile rank. Note which ticker leads on each factor.

## Step 2 — Technical Indicators (1 call, all tickers)

```bash
python claudeSupport/call_tool.py get_stock_technicals '{"tickers":["<TICKER1>","<TICKER2>","<TICKER3>"],"fields":["dist_52wk_high","dist_200d_ma","rsi_14d","cagr_1yr","rel_strength_nifty50","volatility_1yr"]}'
```

Extract per ticker: 1Y CAGR, dist from 52wk high, above/below 200d MA, RSI, relative strength vs NIFTY 50.

## Step 3 — Earnings Narrative (1 call per ticker)

For each ticker:
```bash
python claudeSupport/call_tool.py get_earnings_data '{"query":"<TICKER> earnings outlook guidance","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","content":["summary","themes_positive","themes_negative"]}'
```

Extract: 1-line headline per ticker — what is management most focused on, any key concern raised?

---

## Output: Peer Quant Comparison

```
## Peer Comparison: <TICKERS> | <QUARTER FY>

### Factor Scorecard
| Factor   | <TICKER1> | <TICKER2> | <TICKER3> | Winner |
|----------|-----------|-----------|-----------|--------|
| Quality  | B4 (95%)  | B3 (72%)  | B2 (54%)  | TICKER1 |
| Momentum | B2 (48%)  | B4 (91%)  | B3 (66%)  | TICKER2 |
| Value    | B3 (71%)  | B2 (43%)  | B4 (88%)  | TICKER3 |
| STG      | B1 (22%)  | B3 (64%)  | B2 (51%)  | TICKER2 |

### Technical Setup
| Metric           | <TICKER1> | <TICKER2> | <TICKER3> |
|-----------------|-----------|-----------|-----------|
| 1Y CAGR         | X%        | X%        | X%        |
| vs 200d MA      | +X%       | -X%       | +X%       |
| RSI (14d)       | XX        | XX        | XX        |
| vs NIFTY 50 (1Y)| +X%       | -X%       | +X%       |
| Dist 52wk High  | -X%       | -X%       | -X%       |

### Earnings Narrative
- **<TICKER1>:** [1-line management headline]
- **<TICKER2>:** [1-line management headline]
- **<TICKER3>:** [1-line management headline]

### Verdict
**Best quant setup:** <TICKER> — [why: leads on quality + momentum / best value]
**Best price momentum:** <TICKER> — [above 200d MA, strong 1Y CAGR, positive RS]
**Best management narrative:** <TICKER> — [key positive themes, WTT delivery]

**Overall:** [2–3 sentences ranking the peers with reasoning. Examples:]
- "TICKER1 leads on quality (bucket 4) but momentum is lagging — a fundamentally superior business not yet in favour. TICKER2 is the momentum play — technically strong and earnings tone improving, though quality is lower. TICKER3 is the cheapest on value but fundamental quality concerns warrant caution."
- "All three pass the quality bar (buckets 3–4), but TICKER2 stands out on combined quality + momentum + positive RS — the best risk-adjusted setup at the current juncture."
```

**Rules:**
- Show bucket as "BX (YY%)" format — bucket number + percentile for quick scanning
- Highlight where tickers diverge most (one strong, others weak on a factor) — that's the key signal
- If a ticker has surveillance flag, call it out in Verdict section as a red flag
- Max 9 tool calls (1 factor + 1 technicals + up to 4 earnings + optional surveillance batch check)
