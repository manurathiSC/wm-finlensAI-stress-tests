---
name: earnings-preview
description: Forward-looking preparation note for upcoming earnings — what to watch, what commitments to verify, suggested analyst questions.
---

Forward-looking preparation note for upcoming earnings — what to watch, what commitments to verify, suggested analyst questions.

`$ARGUMENTS` = `<TICKER>` (e.g. "TATASTEEL"). Required.

---

## Step 1 — Establish Baseline (2 calls)

```bash
python claudeSupport/call_tool.py discover_data '{"ticker":"<TICKER>"}'
python claudeSupport/call_tool.py get_earnings_data '{"ticker":"<TICKER>","quarter":"<LATEST_Q>","fy":"<LATEST_FY>","content":["summary","actions_planned","themes_negative"]}'
```

From discover_data: confirm latest available quarter (= last reported quarter).
From get_earnings_data: extract all plan/exec chunks (outstanding commitments) and current negative themes.

## Step 2 — Credibility Context (1 call)

```bash
python claudeSupport/call_tool.py get_credibility_data '{"ticker":"<TICKER>","content":["scorecard","patterns"],"top_k":30}'
```

From this: delivery_rate, behavioral patterns. High-risk commitments = items with "Timeline Softening" or "Scope Narrowing" patterns.

## Step 3 — Persistent Themes & Recent News (2 calls)

```bash
python claudeSupport/call_tool.py search_across_sources '{"query":"key themes risks challenges","ticker":"<TICKER>","quarters_back":3}'
python claudeSupport/call_tool.py get_news_data '{"query":"<TICKER> latest developments","ticker":"<TICKER>","compute_trend":true}'
```

From search_across_sources: themes appearing in 2+ quarters = persistent, needs update.
From get_news_data: news trajectory since last call (improving/deteriorating/stable).

## Step 4 — Broker Expectations (1 call, optional)

```bash
python claudeSupport/call_tool.py get_broker_data '{"ticker":"<TICKER>","quarter":"<LATEST_Q>","fy":"<LATEST_FY>"}'
```

Returns consensus block (ratings, avg TP) + catalysts brokers are betting on for next quarter.
These broker catalysts = the "analyst expectations" the upcoming call must address.

## Output: Earnings Preview Note

```
## Earnings Preview: <TICKER> — Upcoming Q[X]FY[XX]

**Context:** Last reported [QnFYxx] | Next call expected: [date if known]

### Last Quarter Recap (1 paragraph)
[Key narrative from get_earnings_data summary — 3-4 sentences]
[Highlight: what went well, what disappointed, key management tone]

### Outstanding Commitments to Verify
[From actions_planned and WTT data — what management explicitly promised:]

HIGH RISK (delivery_rate < 0.6 or behavioral pattern flagged):
- [Commitment] → [Why high risk: pattern name or prior miss]

TRACK:
- [Commitment] → [Status: on track / at risk / unclear]

### Persistent Themes Requiring Update
[Themes from 2+ prior quarters:]
- [Theme Name]: [How long persisting] | [Last mentioned: QnFYxx] | Watch: [specific metric]

### Recent News Signals
[From get_news_data: avg_positive X.XX | avg_negative X.XX | trajectory: improving/stable/deteriorating]
[Top 3 news themes since last call]
[Flag: any news negative not acknowledged in last concall]

### Management Credibility Context
delivery_rate X.XX | Key pattern: "<Pattern>" | Risk: [if any commitment likely to slip]

### Suggested Analyst Questions
[Synthesized from above — specific, quantifiable, tough:]
1. [Question about top outstanding commitment]
2. [Question about persistent risk/theme]
3. [Question about PPT vs concall discrepancy if any]
4. [Question about news vs management divergence if flagged]
5. [Question about broker consensus if available]

### Key Metrics to Watch
[Specific numbers to track: financial metric, operational KPI, guidance range]
[Source: [PPT page N] or [prior guidance QnFYxx]]

Caveats: [Latest data as of QnFYxx — upcoming call data not yet available]
```

**Rules:**
- Focus on forward-looking: what SHOULD happen, not what DID happen
- Flag high-risk commitments (pattern + delivery history)
- Questions must be specific and quantified ("what is the exact debt level?" not "what about debt?")
- Max 8 tool calls total
