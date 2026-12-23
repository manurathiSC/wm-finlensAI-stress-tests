Complete quantitative profile for a single NSE stock — factor scores, technical setup, surveillance status, and liquidity grade.

`$ARGUMENTS` = `<TICKER>` (e.g. "HDFCBANK"). Required.

---

## Step 1 — Factor Scores (1 call)

```bash
python claudeSupport/call_tool.py get_factor_scores '{"ticker":"<TICKER>"}'
```

Extract: all 5 factor scores (quality, momentum, rs, value, stg), their buckets (0–4), percentile ranks, and rebal_date. Note any factor where bucket ≥ 3 (strong) or ≤ 1 (weak).

## Step 2 — Technical Indicators (1 call)

```bash
python claudeSupport/call_tool.py get_stock_technicals '{"ticker":"<TICKER>"}'
```

Extract: dist_52wk_high (how far from peak), dist_200d_ma (above/below long-term MA), rsi_14d (overbought >70 / oversold <30), volatility_1yr, cagr_1yr, rel_strength_nifty50, max_drawdown_to_date.

## Step 3 — Surveillance & Liquidity (1 call each)

```bash
python claudeSupport/call_tool.py get_surveillance_status '{"ticker":"<TICKER>","check":"both"}'
python claudeSupport/call_tool.py get_liquidity_profile '{"ticker":"<TICKER>"}'
```

Extract: surveillance_flag ("clean" / "asm_only" / "gsm_only" / "both"), liquidity_grade ("high" / "medium" / "low"), avg_liq_in_cr.

## Step 4 — MF Ownership Snapshot (1 call, optional)

For conviction queries or when user asks about institutional interest:
```bash
python claudeSupport/call_tool.py get_shareholding_data '{"tickers":["<TICKER>"]}'
```

Extract: mf_shareholding_pct_t, mf_shareholding_qoq (accumulation signal), mf_sdp_check_all_cap (eligibility), ptt_fail, raw_sdp.

---

## Output: Quant Profile

```
## Quant Profile: <TICKER> | <rebal_date>

### Factor Scorecard
| Factor   | Score | Percentile | Bucket | Signal |
|----------|-------|------------|--------|--------|
| Quality  | X.XX  | XX%        | X/4    | ▲ Strong / ▼ Weak / — Neutral |
| Momentum | X.XX  | XX%        | X/4    | |
| RS       | X.XX  | XX%        | X/4    | |
| Value    | X.XX  | XX%        | X/4    | |
| STG      | X.XX  | XX%        | X/4    | |

Sector: <gics_sector_name> | MCap: ₹<mcap_scaled_in_cr> Cr

### Technical Setup
- Distance from 52-week high: X% [above/below peak]
- vs 200-day MA: X% [above = bullish / below = bearish]
- RSI (14d): XX [overbought >70 / oversold <30 / neutral]
- 1Y CAGR: X% | Volatility (1yr): X%
- Relative strength vs NIFTY 50: X% [outperforming/underperforming]
- Max drawdown to date: -X%

### Risk Flags
- Surveillance: <surveillance_flag> [RED if asm/gsm, GREEN if clean]
  [If on ASM: stage, horizon, description]
  [If on GSM: stage, description]
- Liquidity: <liquidity_grade> | Avg daily turnover: ₹<avg_liq_in_cr> Cr
  [RED if low (<₹1 Cr), AMBER if medium, GREEN if high]

[If Step 4 run:]
### Ownership Signal
- MF ownership: <mf_shareholding_pct_t>% | QoQ: <mf_shareholding_qoq>% [Accumulating / Trimming / Flat]
- Eligibility: MF-SDP <pass/fail> | PTT <tradeable/restricted> | raw_sdp: <value>

### Quant Summary
[2–3 sentences synthesising the above. Examples:]
- "Strong quality (bucket 4) and value (bucket 3) setup, but momentum is weak (bucket 1) — typical value trap or turnaround candidate."
- "Top-decile momentum and RS with clean surveillance and high liquidity — technically strong setup."
- "Mixed signals: high quality but expensive on value. Technical indicators show stock extended above 200d MA."

Caveats: [Rebal date lag, metrics availability, liquidity lookback period]
```

**Rules:**
- Bucket 4 = top decile (very strong) | Bucket 0 = bottom decile (very weak)
- Flag RED if surveillance_flag ≠ "clean" — always mention this prominently
- Flag RED if liquidity_grade = "low" — stock may be uninvestable at institutional scale
- RSI >70 = overbought (caution), RSI <30 = oversold (potential opportunity)
- Max 5 tool calls total (4 core + 1 optional shareholding)
