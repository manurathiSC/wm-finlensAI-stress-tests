Multi-dimensional risk assessment for one or more NSE stocks — regulatory flags, liquidity, quality, and news sentiment.

`$ARGUMENTS` = `<TICKER>` or `<TICKER1> <TICKER2> ...` (e.g. "ADANIENT" or "IREDA NHPC NTPC")

---

## Step 1 — Surveillance Check (1 call)

```bash
python claudeSupport/call_tool.py get_surveillance_status '{"tickers":["<TICKER1>","<TICKER2>",...],"check":"both"}'
```

Extract: surveillance_flag per ticker. Any "asm_only" / "gsm_only" / "both" → RED flag immediately. Note stage (I–IV) and description if present.

## Step 2 — Liquidity Check (1 call)

```bash
python claudeSupport/call_tool.py get_liquidity_profile '{"tickers":["<TICKER1>","<TICKER2>",...]}'
```

Extract: liquidity_grade, avg_liq_in_cr per ticker.
- grade="low" (<₹1 Cr avg) → RED: uninvestable at institutional scale
- grade="medium" (₹1–10 Cr) → AMBER: limited institutional sizing
- grade="high" (>₹10 Cr) → GREEN

## Step 3 — Quality Factor (1 call)

```bash
python claudeSupport/call_tool.py get_factor_scores '{"tickers":["<TICKER1>","<TICKER2>",...],"factors":["quality"]}'
```

Extract: quality bucket (0–4) per ticker.
- bucket ≤ 1 → RED: low-quality business (poor ROE, high debt, accruals issues)
- bucket 2 → AMBER: average quality
- bucket ≥ 3 → GREEN

## Step 4 — News Sentiment (1 call per ticker, only for RED/AMBER names)

For any ticker flagged RED or AMBER in steps 1–3:
```bash
python claudeSupport/call_tool.py get_news_data '{"query":"<TICKER> regulatory risk fraud governance","ticker":"<TICKER>","compute_trend":true}'
```

Extract: dominant sentiment (positive/negative/neutral), any negative themes related to governance, regulation, or financial distress.

## Step 5 — Institutional Eligibility (1 call, optional)

When user asks "is this investable?" or "does it pass WM criteria?":
```bash
python claudeSupport/call_tool.py get_stock_eligibility '{"tickers":["<TICKER1>","<TICKER2>",...]}'
```

Extract: ptt_fail, mf_sdp_check_all_cap, promoter_pledge_flag, roe_bottom_10_perc_flag, sdp_fail_flag, fail_comments. Any flag = 0 → flag as ineligible for that criterion.

---

## Output: Risk Screen

```
## Risk Screen | <TICKERS> | <date>

| Ticker | Surveillance | Liquidity | Quality | Eligibility | News | Overall |
|--------|-------------|-----------|---------|-------------|------|---------|
| XXX    | 🟢 Clean    | 🟢 High ₹XXX Cr | 🟢 Bucket 3 | 🟢 All pass | 🟢 Neutral | LOW RISK |
| YYY    | 🔴 ASM Stage I | 🟡 Medium ₹X Cr | 🔴 Bucket 1 | 🔴 MF-SDP fail | 🔴 Negative | HIGH RISK |
...

### Detailed Flags

[For each RED/AMBER ticker:]

**<TICKER>**
- Surveillance: <flag> [ASM Stage I — effective 20-Apr-2026 / GSM Stage II — <desc>]
- Liquidity: <grade> | ₹X Cr avg daily turnover | lookback: <start> to <end>
- Quality: Bucket <n>/4 | Score: X.XX | Percentile: XX%
- News: [key negative themes if found]

### Risk Summary
[2–3 sentences. Examples:]
- "IREDA is clean on surveillance and highly liquid, but quality bucket 1 suggests weak fundamentals — watch receivables."
- "ADANIENT has no current regulatory flags but low quality score in the context of known group-level concerns warrants caution."
- "All three names pass the risk screen — no ASM/GSM flags, high liquidity, and quality ≥ bucket 3."
```

**Rules:**
- Surveillance flag ≠ "clean" → always RED, always mention prominently
- liquidity_grade = "low" → RED for institutional investors; flag explicitly
- quality bucket ≤ 1 → RED (combined with other flags, elevates overall risk)
- quality bucket alone ≤ 1 without other flags → AMBER (not a hard blocker)
- Overall risk = worst single dimension (one RED → HIGH RISK, all AMBER → MODERATE RISK)
- Max 7 tool calls total (3 batch calls + 1 eligibility call + up to 3 news calls for flagged tickers)
- Always show the as_on_date for surveillance and lookback period for liquidity
