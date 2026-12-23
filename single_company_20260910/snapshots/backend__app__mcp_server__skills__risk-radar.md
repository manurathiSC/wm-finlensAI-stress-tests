---
name: risk-radar
description: Risk analysis with historical persistence tracking and market confirmation.
---

Risk analysis with historical persistence tracking and market confirmation.

`$ARGUMENTS` = `<TICKER> <QUARTER> <FY>` (e.g. "TATASTEEL Q3 FY26"). Required.

---

## Step 1 — Current Risk Profile (1 call)

```bash
python claudeSupport/call_tool.py get_earnings_data '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","content":["themes_negative","evidence","themes_analyst"]}'
```

From this: named risk themes (with child_count), verbatim evidence quotes, analyst Q&A focus.
child_count ≥ 10 = well-supported risk; < 5 = weakly supported.

## Step 2 — Historical Persistence (1 call)

Take top 2 risk themes by child_count. Search across 4 quarters to check persistence.

```bash
python claudeSupport/call_tool.py search_across_sources '{"query":"<TOP_RISK_THEME_1> <TOP_RISK_THEME_2>","ticker":"<TICKER>","quarters_back":4}'
```

Read: presence_summary (quarters_with_concall), by-quarter results. Flag if present in ≥3 quarters.

## Step 3 — Market Confirmation (1 call, only if escalating trajectory)

If a risk appears in 3+ quarters (escalating/persistent), check news sentiment:

```bash
python claudeSupport/call_tool.py get_news_data '{"query":"<ESCALATING_RISK_TOPIC>","ticker":"<TICKER>","compute_trend":true}'
```

## Step 4 — Analyst Focus Cross-Check (optional, 0 calls)

From Step 1 themes_analyst: what were analysts probing in Q&A vs what management volunteered in negatives?
Discrepancy = market probing something management isn't highlighting = elevated risk signal.

## Output: Risk Brief

```
## Risk Brief: <TICKER> | <Q><FY>

### Top Risks (with evidence)

**1. [Risk Theme Name]** — child_count: N (strong/moderate/weak evidence)
Evidence: "[verbatim supporting chunk]" [TICKER | QnFYxx | neg_theme]
Trajectory: [escalating/stable/resolving/new]
Analyst attention: [mentioned in Q&A? yes/no]

**2. [Risk Theme Name]** — child_count: N
Evidence: "[verbatim supporting chunk]"
Trajectory: [from search_across_sources]

[Continue for top 3-5 risks]

### Historical Trajectory

| Risk Theme | Q4FY25 | Q1FY26 | Q2FY26 | Q3FY26 | Classification |
|------------|--------|--------|--------|--------|----------------|
| [Theme 1] | ✓ | ✓ | ✓ | ✓ | SYSTEMIC (4 qtrs) |
| [Theme 2] | ✗ | ✗ | ✓ | ✓ | ESCALATING |
| [Theme 3] | ✓ | ✓ | ✗ | ✗ | RESOLVING |

Persistence signals: [themes present in ≥3 quarters — from search_across_sources]
[Flag: if any risk in 4/4 quarters = systemic risk requiring explicit mention in any recommendation]

### Market View (for escalating risks only)
[From get_news_data if called]
avg_negative: X.XX | trajectory: deteriorating/stable/improving
Top negative news themes: [list]
[Is market confirming this risk? or is it company-specific?]

### Analyst Scrutiny
[From themes_analyst — what Q&A topics were raised]
[Flag: risks mentioned in analyst Q&A but NOT in neg_themes = market seeing something management isn't flagging]

Caveats: [low child_count risks flagged as weakly supported; news coverage gaps]
```

**Rules:**
- child_count is evidence strength: ≥10 = use with confidence; 1-4 = flag as "weakly supported"
- 4+ quarter persistence = SYSTEMIC risk — always highlight explicitly
- Analyst Q&A discrepancy (probed but not in neg_themes) = elevated risk signal
- Max 5 tool calls total
