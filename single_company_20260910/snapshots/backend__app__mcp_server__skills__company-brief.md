---
name: company-brief
description: Full investment note on a single company — narrative, themes, credibility, financials, market view.
---

Full investment note on a single company — narrative, themes, credibility, financials, market view.

`$ARGUMENTS` = `<TICKER> <QUARTER> <FY>` (e.g. "DLF Q3 FY26"). Required.

---

## Step 1 — Discover & Load (2 calls)

```bash
python claudeSupport/call_tool.py discover_data '{"ticker": "<TICKER>"}'
python claudeSupport/call_tool.py get_earnings_data '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","content":["summary","themes_positive","themes_negative","themes_analyst","evidence"]}'
```

Extract from Step 1: latest available quarter/fy, top 3 pos_themes (with child_count), top 3 neg_themes, analyst cluster themes, key named entities mentioned.

## Step 2 — Credibility & Market (2 calls)

```bash
python claudeSupport/call_tool.py get_credibility_data '{"ticker":"<TICKER>","content":["scorecard","patterns"]}'
python claudeSupport/call_tool.py analyze_divergence '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>"}'
```

Extract: delivery_rate, top behavioral pattern (flag if consistency_score > 0.7), overall_signal, divergence.flags verbatim.

## Step 3 — Quant Snapshot (2–3 calls)

```bash
python claudeSupport/call_tool.py get_factor_scores '{"ticker":"<TICKER>","factors":["quality","momentum","value"]}'
python claudeSupport/call_tool.py get_stock_technicals '{"ticker":"<TICKER>","fields":["dist_52wk_high","dist_200d_ma","rsi_14d","cagr_1yr","rel_strength_nifty50"]}'
```

Extract: quality/momentum/value buckets and percentile ranks, distance from 200d MA, 1Y CAGR vs NIFTY 50. Use in Section 8 Outlook to confirm or contradict the earnings narrative.

Optionally, for institutional ownership context:
```bash
python claudeSupport/call_tool.py get_shareholding_data '{"tickers":["<TICKER>"]}'
```

Extract: mf_shareholding_pct_t, mf_shareholding_qoq (accumulation/distribution trend), promoter_pledge_pct. Include in Section 8 if ownership trend is notable (large QoQ move or high pledge).

## Step 4 — Dynamic Cross-Reference (0-2 calls, only if needed)

From Step 1, identify any named entities or financial claims.

If PPT data available for this ticker (check discover_data output):
```bash
python claudeSupport/call_tool.py get_raw_document '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","source":"ppt","section":"tables"}'
```

If a specific entity was found in themes/evidence (e.g. "Dahlias"):
```bash
python claudeSupport/call_tool.py get_presentation_data '{"query":"<ENTITY> financial metrics","ticker":"<TICKER>","headings":"<ENTITY>"}'
```


## Output: 8-Section Investment Brief

```
## Investment Brief: <TICKER> | <Q><FY>

### 1. Key Finding
[1-2 sentences: most critical analyst takeaway from this quarter]

### 2. Investment Thesis
[Top 3 pos_themes — name, child_count (evidence strength), 1-sentence summary]
[child_count ≥10 = well-supported; <5 = weakly supported]

### 3. Risk Factors
[Top 3-5 neg_themes — name, child_count, supporting evidence verbatim]
[Flag if theme appears in persistence_signals across quarters]

### 4. Analyst Scrutiny
[cluster themes — what the market was probing in Q&A]
[Format: "Analysts focused on: X, Y, Z"]

### 5. Financials
[Exact numbers from PPT tables or concall narrative. Always cite source: [PPT page N] or [Concall]]
[Format: Revenue ₹X cr | EBITDA ₹X cr (margin Y%) | PAT ₹X cr | Key metric: X]
[If no PPT data: "PPT not available — using concall narrative"]

### 6. Credibility
[delivery_rate X.XX across N tracked commitments — High ≥0.70 / Medium 0.50-0.69 / Low <0.50]
[Top missed commitment with deviation_assessment verbatim]
[Behavioral pattern: "<Pattern Name>" (consistency_score X.XX) — flag RED if >0.7]

### 7. News Alignment
[overall_signal: aligned / partially_aligned / divergent]
[divergence.flags verbatim — empty = aligned]
[Management P_ratio vs news avg_positive]

### 8. Outlook
[2-3 sentences: synthesis for investment committee. Quantify everything.]
[Include quant confirmation or contradiction: "Factor scores confirm / contradict the narrative — quality bucket X, momentum bucket Y, stock [above/below] 200d MA."]
[Format: "Based on X evidence, [verdict]. Key monitorable: Y. Primary risk: Z."]

Caveats: [Data gaps, PPT availability, low-score results, quarter mismatches]
```

**Rules:**
- Quantify always: delivery_rate 0.68, not "strong delivery"
- Cite: [TICKER | QnFYxx | doc_type | theme_name]
- Flag deviation_assessment verbatim (primary credibility signal)
- Note PPT vs concall contradictions explicitly
- Max 15 tool calls total (includes 2–3 quant calls in Step 3)
