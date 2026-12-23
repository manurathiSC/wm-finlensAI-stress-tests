---
name: latest-update
description: Recency-first cross-source snapshot — what's new with a stock in the last 60–90 days across concall, news, and broker sources.
---

Recency-first cross-source snapshot — what's new with a stock in the last 60–90 days across concall, news, and broker sources.

`$ARGUMENTS` = `<TICKER>` (e.g. "DLF"). Required.

---

## Overview

Use this skill when the query signals recency and breadth, not depth:
- "what's happening with X"
- "what's new / latest update / catch me up on X"
- "recent developments for X"
- "news on X / what's going on with X"

Uses `since_date` and `date_from` server-side filters to restrict ANN search to recent documents only — not post-filtering. Set lookback to 90 days from today's date.

Max 4 tool calls.

---

## Step 1 — Latest Concall (1 call)

```bash
python claudeSupport/call_tool.py get_earnings_data '{"ticker":"<TICKER>","since_date":"<DATE_90_DAYS_AGO>","content":["summary","themes_positive","themes_negative"]}'
```

If no results (no concall in last 90 days), retry with `since_date` set to 180 days ago.
Extract: quarter, fy, broadcast_date, top 2 positive themes (by child_count), top 2 negative themes (by child_count), 2-sentence narrative from summary text.

## Step 2 — Recent News (1 call)

```bash
python claudeSupport/call_tool.py get_news_data '{"query":"<TICKER> latest developments business update","ticker":"<TICKER>","date_from":"<DATE_90_DAYS_AGO>","top_k":6}'
```

Extract: top 4 themes sorted by date (most recent first), sentiment flag per theme (positive/negative/neutral), latest news date.

## Step 3 — Latest Broker View (1 call)

```bash
python claudeSupport/call_tool.py get_broker_data '{"ticker":"<TICKER>","since_date":"<DATE_90_DAYS_AGO>"}'
```

If no results, omit broker section and note "No recent broker reports indexed."
Extract: consensus rating, avg TP, upside from CMP, top catalyst, top risk.

## Step 4 — Cross-source flag (optional, only if contradiction detected)

If news is strongly negative (avg negative > 0.5) but concall summary is bullish, or broker TP implies large upside but news flags regulatory/legal risk — note the divergence explicitly. No additional tool call needed; synthesize from Steps 1–3.

---

## Output Format

```
## <TICKER> — Latest Update  [as of <today's date>]

### Last Concall: <QnFYxx> | Broadcast: <date>
<2-sentence narrative from summary — key financial result + management tone>

**Positives** (child_count in brackets):
- [Theme name] [child_count] — <one-line detail>
- [Theme name] [child_count] — <one-line detail>

**Negatives** (child_count in brackets):
- [Theme name] [child_count] — <one-line detail>
- [Theme name] [child_count] — <one-line detail>

[TICKER | QnFYxx | overall_summary / pos_theme / neg_theme]

---

### Recent News  [<earliest date> – <latest date>]
1. [date] **[Theme name]** — <one-line detail>  [positive/negative/neutral]
2. [date] **[Theme name]** — <one-line detail>  [positive/negative/neutral]
3. [date] **[Theme name]** — <one-line detail>  [positive/negative/neutral]
4. [date] **[Theme name]** — <one-line detail>  [positive/negative/neutral]

[TICKER | news-themes]

---

### Broker Consensus  [report date: <date>]
Rating: <consensus> | Avg TP: ₹<X> | CMP: ₹<X> | Upside: <X>%
Top catalyst: <one line>
Top risk: <one line>

[TICKER | QnFYxx | broker]

---

### Key Watchpoint
⚠ <One synthesized signal — flag contradiction if present, otherwise name the single most important thing to monitor>
```

**Rules:**
- Always show broadcast_date for the concall and date range for news — recency is the point
- Sort news by date descending (most recent first)
- If a news theme contradicts a concall positive theme, flag it explicitly in Key Watchpoint
- child_count ≥ 10 = well-supported; < 5 = flag as weakly supported
- Never skip the Key Watchpoint — it is the synthesis
- If broker data unavailable: write "No recent broker reports indexed" and omit that section