---
name: narrative-divergence
description: Management vs market gap analysis — identify where management narrative diverges from news, news trends, and broker views.
---

Management vs market gap analysis — identify where management narrative diverges from news, news trends, and broker views.

`$ARGUMENTS` = `<TICKER> <QUARTER> <FY>` (e.g. "DLF Q3 FY26"). Required.

---

## Step 1 — Divergence Analysis (1 call)

```bash
python claudeSupport/call_tool.py analyze_divergence '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>"}'
```

Read: overall_signal, divergence.flags verbatim, management_tone (label, P_ratio, N_ratio), news_sentiment (avg_positive, avg_negative).

## Step 2 — News Trajectory (1 call)

```bash
python claudeSupport/call_tool.py get_news_data '{"query":"<TICKER> performance outlook","ticker":"<TICKER>","compute_trend":true}'
```

Read: trajectory (improving/deteriorating/stable), count, date_range.

## Step 3 — Management Narrative Context (1 call)

```bash
python claudeSupport/call_tool.py get_earnings_data '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","content":["summary","themes_positive","themes_negative"]}'
```

## Step 4 — Additional Context (0-2 calls, optional)

If sector context needed (multi-company query):
```bash
python claudeSupport/call_tool.py get_news_data '{"query":"<SECTOR_THEME>","tickers":["<TICKER>","<PEER1>","<PEER2>"]}'
```

If broker view available:
```bash
python claudeSupport/call_tool.py get_broker_data '{"query":"<TICKER> investment thesis risk","ticker":"<TICKER>"}'
```

## Output: Divergence Analysis

```
## Narrative Divergence: <TICKER> | <Q><FY>

**Signal:** <overall_signal> — ALIGNED / PARTIALLY ALIGNED / DIVERGENT

### Management Tone
Label: <bullish / cautious / neutral>
P_ratio: X.XX (planning/forward) | N_ratio: X.XX (neutral/factual)
Top positive themes: [from pos_themes list]
Top negative themes: [from neg_themes list]
Excerpt: "[summary_excerpt from management narrative]"

### News Sentiment
avg_positive: X.XX | avg_negative: X.XX
Trajectory: <improving / stable / deteriorating>
Date range: [from] to [to] (N themes)
Top news themes: [top 3-5 from news]

### Divergence Flags
[flags verbatim from analyze_divergence — MOST ACTIONABLE SECTION]
[If empty: "No divergence detected — management and market are aligned"]

### Broker View (if available)
Rating: [Buy/Sell/Hold] | Target: ₹X | Thesis: [1 sentence]
[Broker alignment with management: aligned / divergent]

### Sector Context (if cross-ticker queried)
[Shared themes (sector-wide signals) vs company-specific themes]
[Format: "Sector-wide: X, Y | <TICKER>-specific: Z"]

### Implication
[2-3 sentences: what does this divergence mean for the investment thesis?]
[If divergent: "The market's concern about [X] is not reflected in management's narrative,
creating a [risk/opportunity] for investors who [believe/doubt] management."]
[If aligned: "Management tone and market coverage are aligned, supporting the [bull/bear] thesis."]

Caveats: [News data freshness, ticker coverage gaps]
```

**Rules:**
- divergence.flags are the most actionable output — always cite verbatim
- overall_signal = "divergent" requires at least 2 flags
- "Market scepticism" flag = management bullish but news negative → high priority risk signal
- "Unacknowledged risk" flag = news negative on topic not in concall negatives → also high priority
- Max 6 tool calls total
