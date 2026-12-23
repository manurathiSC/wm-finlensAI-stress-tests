Multi-signal conviction assessment for an NSE stock — quant, management narrative, credibility, and technical setup all in one view.

`$ARGUMENTS` = `<TICKER> [QUARTER] [FY]` (e.g. "DLF Q3 FY26" or just "DLF"). Quarter/FY optional — defaults to latest available.

---

## Step 1 — Quant Signal (1 call)

```bash
python claudeSupport/call_tool.py get_factor_scores '{"ticker":"<TICKER>","factors":["quality","momentum"]}'
```

Extract: quality bucket (0–4), momentum bucket, percentile ranks.
- quality bucket ≥ 3 AND momentum bucket ≥ 3 → strong quant setup
- quality bucket ≤ 1 OR momentum bucket ≤ 1 → weak quant / caution flag

## Step 2 — Management Narrative (1 call)

```bash
python claudeSupport/call_tool.py get_earnings_data '{"query":"<TICKER> outlook guidance business performance","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","content":["summary","themes_positive","themes_negative"]}'
```

Extract: headline sentiment, key positive themes (what management is highlighting), key negative themes (risks mentioned or pressed by analysts), guidance tone.

## Step 3 — Credibility Check (1 call)

```bash
python claudeSupport/call_tool.py get_credibility_data '{"ticker":"<TICKER>","content":["scorecard"]}'
```

Extract: WTT delivery score, hit/miss ratio on commitments. Low score = management says one thing and does another.

## Step 4 — Technical Setup (1 call)

```bash
python claudeSupport/call_tool.py get_stock_technicals '{"ticker":"<TICKER>","fields":["dist_52wk_high","dist_200d_ma","rsi_14d","cagr_1yr","rel_strength_nifty50"]}'
```

Extract: above/below 200d MA, RSI level, 1Y price performance vs NIFTY 50. Does price action confirm the narrative?

## Step 5 — News Sentiment (1 call)

```bash
python claudeSupport/call_tool.py get_news_data '{"query":"<TICKER>","ticker":"<TICKER>","compute_trend":true}'
```

Extract: dominant news sentiment, any negative themes (regulatory, governance, earnings miss).

---

## Output: Conviction Check

```
## Conviction Check: <TICKER> | <QUARTER FY>

### Signal Dashboard
| Dimension       | Signal | Detail |
|----------------|--------|--------|
| Quant — Quality   | ▲ Bucket 4/4 (95th pct) | Strong fundamentals |
| Quant — Momentum  | ▲ Bucket 3/4 (78th pct) | Positive price momentum |
| Management Tone   | ▲ Bullish / ▼ Cautious / — Mixed | [1-line key message] |
| Credibility (WTT) | ▲ High / — Medium / ▼ Low | [hit rate vs commitments] |
| Technical Setup   | ▲ Above 200d MA, RSI 58 | [+X% vs NIFTY 50, dist -5% from 52wk high] |
| News Sentiment    | ▲ Positive / ▼ Negative / — Neutral | [key theme] |

### Three-Signal Synthesis

**Quant says:** [1–2 sentences on factor score summary — is the business high quality, is momentum with it or against it?]

**Management says:** [1–2 sentences on earnings call narrative — what are they guiding on, any red flags?]

**Market says:** [1–2 sentences on price action + news — is the market agreeing with or fighting the narrative?]

### Conviction Rating: [STRONG / MODERATE / MIXED / WEAK / NEGATIVE]

**Reasoning:** [2–3 sentences synthesising all signals. Examples:]
- STRONG: "Quality bucket 4 + momentum bucket 3 confirm a fundamentally strong, improving business. Management is guiding confidently with high WTT delivery, and price is above 200d MA with positive relative strength. All signals aligned."
- MODERATE: "High quality (bucket 4) but momentum is weak (bucket 1) — value trap or early turnaround candidate. Management tone is cautious but WTT delivery is consistent. Wait for momentum confirmation."
- NEGATIVE: "ASM surveillance flag + low quality score (bucket 1) + recent earnings call showing negative themes. Price below 200d MA. Do not invest without significant due diligence."
```

**Rules:**
- Conviction = STRONG only if quality ≥ 3, momentum ≥ 2, WTT ≥ medium, and no surveillance flag
- Conviction = NEGATIVE if any of: surveillance flag, quality ≤ 1 + negative news, very negative earnings tone
- Always mention the WTT credibility signal — it is the most distinctive FinLensAI edge
- Max 5 tool calls
