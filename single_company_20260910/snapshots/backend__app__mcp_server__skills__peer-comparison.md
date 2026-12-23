---
name: peer-comparison
description: Head-to-head comparison of 2-3 companies with a direct verdict on which is best positioned.
---

Head-to-head comparison of 2-3 companies with a direct verdict on which is best positioned.

`$ARGUMENTS` = `<TICKER1> <TICKER2> [<TICKER3>] <QUARTER> <FY>` (e.g. "DLF PRESTIGE Q3 FY26"). Required.

---

## Step 1 — Confirm Availability (1 call)

```bash
python claudeSupport/call_tool.py discover_data '{}'
```

Confirm both tickers are indexed. Note which quarters are available for each.

## Step 2 — Peer Comparison (1 call)

```bash
python claudeSupport/call_tool.py compare_peers '{"tickers":["<TICKER1>","<TICKER2>"],"quarter":"<QUARTER>","fy":"<FY>","depth":"deep","include_wtt":true,"include_news":true}'
```

Read: per-company summary, top_risks, top_opportunities, wtt_scorecard (delivery_rate), management_tone (label, E_ratio), news_sentiment.
Read cross_company_signals: credibility_ranking (delivery_rate desc), common_risks, common_opportunities.

## Step 2b — Broker Snapshot Per Ticker (1 call per ticker)

```bash
python claudeSupport/call_tool.py get_broker_data '{"ticker":"<TICKER1>","since_date":"<3-months-before-today>","top_k":5}'
python claudeSupport/call_tool.py get_broker_data '{"ticker":"<TICKER2>","since_date":"<3-months-before-today>","top_k":5}'
```

Compute `since_date` from today's date — do not hardcode. Extract per ticker:
- consensus: ratings distribution, avg_target_price, tp_range, broker_count
- top 2 catalysts (≥2 brokers) and top risk

If no broker data for a ticker: note "No broker coverage" — do not skip.

## Step 3 — Divergence Per Company (1-2 calls)

```bash
python claudeSupport/call_tool.py analyze_divergence '{"ticker":"<TICKER1>","quarter":"<QUARTER>","fy":"<FY>"}'
python claudeSupport/call_tool.py analyze_divergence '{"ticker":"<TICKER2>","quarter":"<QUARTER>","fy":"<FY>"}'
```

## Step 4 — Shared vs Idiosyncratic News (1 call, optional)

```bash
python claudeSupport/call_tool.py get_news_data '{"query":"sector themes risks","tickers":["<TICKER1>","<TICKER2>"]}'
```

## Output: Peer Comparison

```
## <TICKER1> vs <TICKER2> — Peer Comparison | <Q><FY>

### Side-by-Side Summary

| Dimension | <TICKER1> | <TICKER2> |
|-----------|-----------|-----------|
| Summary | [2-3 sentences] | [2-3 sentences] |
| Top Opportunity | [theme_name, child_count] | [theme_name, child_count] |
| Top Risk | [theme_name, child_count] | [theme_name, child_count] |
| WTT delivery_rate | X.XX (N commitments) | X.XX (N commitments) |
| Management Tone | <label> (E_ratio X.XX) | <label> (E_ratio X.XX) |
| News avg_positive | X.XX | X.XX |
| Divergence Signal | <overall_signal> | <overall_signal> |
| Broker Consensus | Buy/Hold/Sell (N brokers) | Buy/Hold/Sell (N brokers) |
| Avg TP (Rs.) | Rs.X,XXX (Upside X%) | Rs.X,XXX (Upside X%) |
| Top Broker Catalyst | [catalyst, N brokers] | [catalyst, N brokers] |

### Key Differentiators
[What separates these companies — not just what each does, but HOW they differ]
[Format: "On [dimension], <TICKER1> [advantage/disadvantage] vs <TICKER2> because [evidence]"]

### Risk Comparison

Common risks (sector-wide): [from common_risks]

Company-specific:
- <TICKER1>: [risks not in <TICKER2>]
- <TICKER2>: [risks not in <TICKER1>]

### Credibility Comparison
Credibility ranking: [from credibility_ranking, e.g. "TICKER1 (0.72) > TICKER2 (0.58)"]
[Top divergence between them — different behavioral patterns, different delivery rates]

### News Sentiment Comparison
[Who does the market favor? — compare avg_positive, divergence flags]
[From cross-ticker analysis: shared themes vs company-specific news]

### Broker Alignment
[Compare broker consensus across tickers — does the street agree with the management/WTT signals?]
[Flag: if one ticker has stronger broker consensus (e.g. 4/5 Buy vs 2/5 Buy), call it out]
[Flag: if a broker catalyst bets on a commitment with delivery_rate < 0.65 — name the commitment]
[Flag: if broker TPs diverge significantly between tickers — implies unequal street conviction]

### Verdict
[2-3 sentences with a clear recommendation:]
"<TICKER1/TICKER2> is better positioned based on [X, Y, Z evidence].
The primary advantage is [specific differentiator with numbers].
Key risk to the thesis is [specific risk + from which source]."
[Add 1 sentence on broker alignment: which ticker has stronger street conviction and why]

Caveats: [Data gaps, quarter mismatches between tickers]
```

**Rules:**
- Always produce a verdict — this skill exists to help the analyst decide, not just describe
- Quantify everything: delivery_rate, E_ratio, avg_positive — not qualitative labels only
- Flag if tickers have different quarter coverage (e.g. TATASTEEL only through Q2FY26)
- Max 9 tool calls total (discover + compare_peers + 1 broker per ticker + divergence per ticker + optional news)
