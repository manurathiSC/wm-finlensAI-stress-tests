Ranked leaderboard of stocks by a single factor score within a sector or universe.

`$ARGUMENTS` = `<FACTOR> [SECTOR] [TOP_N]` (e.g. "quality Banking 15"). Factor required. Sector and top_n optional.

Valid factors: quality | momentum | rs | value | stg

---

## Step 1 — Factor Leaderboard (1 call)

**Option A — Single factor ranking** (use when query asks for top/bottom by ONE factor):

With sector filter:
```bash
python claudeSupport/call_tool.py get_factor_leaderboard '{"factor":"<FACTOR>","sector":"<SECTOR>","top_n":<TOP_N>,"direction":"top"}'
```

Without sector filter (full universe):
```bash
python claudeSupport/call_tool.py get_factor_leaderboard '{"factor":"<FACTOR>","top_n":<TOP_N>,"direction":"top"}'
```

For bottom performers (laggards):
```bash
python claudeSupport/call_tool.py get_factor_leaderboard '{"factor":"<FACTOR>","sector":"<SECTOR>","direction":"bottom","top_n":<TOP_N>}'
```

Use `broad_sector` instead of `sector` for financials vs non-financials split:
```bash
python claudeSupport/call_tool.py get_factor_leaderboard '{"factor":"<FACTOR>","broad_sector":"financials","top_n":<TOP_N>}'
```

Extract: rebal_date, ranked list with ticker, full_name, score, percentile rank, bucket, mcap_scaled_in_cr, gics_sector_name.

**Option B — Multi-factor screen** (use when query combines 2+ factor criteria, MF%, or mcap filters):

```bash
python claudeSupport/call_tool.py screen_stocks '{"sector":"<SECTOR>","min_quality_bucket":<N>,"min_momentum_bucket":<N>,"sort_factor":"<FACTOR>","top_n":<TOP_N>}'
```

Examples:
- "High quality + momentum IT stocks": `{"sector":"Information Technology","min_quality_bucket":3,"min_momentum_bucket":3,"sort_factor":"quality","top_n":10}`
- "MF-backed mid-caps with value ≥ 3": `{"min_value_bucket":3,"min_mf_shareholding_pct":5,"min_mcap_cr":500,"max_mcap_cr":30000,"sort_factor":"value"}`
- "Eligible names only in Financials": `{"sector":"Financials","eligibility_filter":"all","sort_factor":"quality"}`

Use `screen_stocks` when the query has ≥2 factor criteria OR includes MF ownership or eligibility filters. Otherwise prefer `get_factor_leaderboard` (richer score/percentile output).

## Step 2 — Liquidity Filter (optional, 1 call)

If the user wants investable stocks only (institutional-grade liquidity), check top results:
```bash
python claudeSupport/call_tool.py get_liquidity_profile '{"tickers":["<TICKER1>","<TICKER2>",...]}'
```

Annotate each result with liquidity_grade. Flag stocks with grade="low" as potentially uninvestable at scale.

---

## Output: Factor Leaderboard

```
## <FACTOR_LABEL> Leaderboard | <SECTOR or "All Sectors"> | <rebal_date>

Factor: <factor> | Direction: Top/Bottom <top_n> | Universe: <sector / all>

| Rank | Ticker | Company | Score | Percentile | Bucket | MCap (₹ Cr) | Sector |
|------|--------|---------|-------|------------|--------|-------------|--------|
| 1    | XXX    | ...     | X.XX  | XX%        | X/4    | X,XXX       | ...    |
| 2    | ...    |         |       |            |        |             |        |
...

[If liquidity check run:]
Liquidity flags: <TICKER> = LOW (avg ₹X Cr/day — institutional sizing constrained)

### Interpretation
[2–3 sentences on what the leaderboard reveals. Examples:]
- "IT sector quality leaders are dominated by large-cap names with high metrics availability (n_metrics ≥ 4), suggesting robust data."
- "Momentum leaders show bucket 4 concentrated in mid-cap industrials — sector rotation signal."
- "Bottom value stocks in Financials are mostly PSU banks — classic value-in-distress pattern."

Factor definitions:
- quality: ROE, gearing, accruals, earnings variability, PROE composited
- momentum: short-term (1M), intermediate (6M), long-term directional efficiency composited
- rs: 1-year relative strength vs NIFTY 500
- value: EV/EBITDA, EV/OCF, P/S, P/B, P/E, PEG composited
- stg: short-term earnings growth composite

Caveats: [Rebal date, sector name case-sensitivity, metrics availability gaps]
```

**Rules:**
- Bucket 4 = top decile (very strong signal) | Bucket 0 = bottom decile
- Always show rebal_date — factor scores are point-in-time, not real-time
- number_of_metrics_available < 2 = low confidence score — flag if prominent in results
- GICS sector names are case-sensitive: "Information Technology" not "IT", "Financials" not "Finance"
- Max 3 tool calls total (leaderboard OR screen_stocks + optional liquidity + optional eligibility)
