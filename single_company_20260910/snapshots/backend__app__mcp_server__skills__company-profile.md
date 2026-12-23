---
name: company-profile
description: Structured company profile from PPT — business segments, product mix, revenue by geography, management team, subsidiaries.
---

Structured company profile from PPT — business segments, product mix, revenue by geography, management team, subsidiaries. Use as Step 0 before product-based peer comparisons, or when the user asks "what does X company sell / what are the products / who is the management / what are the subsidiaries".

`$ARGUMENTS` = `<TICKER> [<QUARTER>] [<FY>]` (e.g. "CENTURYPLY Q3 FY26"). Ticker required; quarter/FY default to latest.

---

## Step 1 — Confirm Availability (1 call)

```bash
python claudeSupport/call_tool.py discover_data '{"ticker": "<TICKER>"}'
```

Note which quarters have PPT data. If no PPT listed, skip Step 2–3 and go to the fallback in Step 3.

## Step 2 — Product & Geography Breakdown (1 call)

```bash
python claudeSupport/call_tool.py get_presentation_data '{"query":"product portfolio business segments revenue breakdown geography mix","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>"}'
```

Extract: segment names, revenue per segment (₹ cr and % of total), YoY change, geography split (domestic / export / by region), product categories, key KPIs per segment.

## Step 3 — Corporate Structure (1 call)

```bash
python claudeSupport/call_tool.py get_presentation_data '{"query":"management team board directors subsidiaries joint venture associated companies corporate structure","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>"}'
```

Extract: management names + designations, subsidiary names + ownership %, JV names + revenue contribution.

**PPT not available fallback** (use instead of Steps 2–3):
```bash
python claudeSupport/call_tool.py get_earnings_data '{"query":"product segment revenue geography breakdown subsidiaries management","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","content":["summary","evidence"]}'
```

## Step 4 — Multi-Quarter Mix Trend (1 call, only if user asks for 2+ quarters)

```bash
python claudeSupport/call_tool.py track_over_time '{"query":"product segment revenue breakdown geography split","ticker":"<TICKER>","quarters_back":<N>,"sources":["ppt","concall"]}'
```

Use the number of quarters from the user's question. Skip this step entirely for single-quarter queries.

---

## Output: Company Profile

```
## Company Profile: <TICKER> | <Q><FY>
[Data sources: PPT page X–Y / Concall | Quarter: <Q><FY>]

### Business Overview
[1-2 sentences: what the company makes/sells and its primary market]

### Segment / Product Revenue
| Segment / Product | Revenue (₹ cr) | % of Total | YoY % | Source |
|-------------------|---------------|------------|-------|--------|
| <Segment 1>       | X             | X%         | X%    | PPT p.N |
| <Segment 2>       | X             | X%         | X%    | PPT p.N |

If PPT unavailable: state "PPT not available — using concall narrative" and list segments with any numbers mentioned.

### Geography / Market Split
| Region         | Revenue (₹ cr) | % of Total | Source |
|----------------|---------------|------------|--------|
| Domestic       | X             | X%         | PPT p.N |
| Export / Intl  | X             | X%         | PPT p.N |
| [Other regions if broken out] |   |            |         |

### Key Subsidiaries & JVs
| Entity | Ownership % | Revenue / Contribution | Source |
|--------|-------------|----------------------|--------|
| <Sub 1> | X%         | ₹X cr                | PPT p.N |

If none found: "No subsidiary/JV data in available PPT or concall."

### Management Team
| Name | Designation | Source |
|------|-------------|--------|
| <Name> | MD / CEO / CFO | PPT p.N |

### Key Operational KPIs
[Capacity, utilisation, volumes, realisations — segment-specific KPIs from PPT]
[Format: "Metric: Value | Source: [PPT page N]"]

### Segment Mix Trend (if multi-quarter requested)
[Only if Step 4 was called]
[Show how segment / geography contribution shifted across quarters — 2–3 key observations]
```

**Rules:**
- PPT is ground truth — always cite page number
- Explicitly flag "PPT not available" when falling back to concall
- Max 4 tool calls total (discover + up to 2 PPT + optional track_over_time)
- Do NOT include credibility, WTT, divergence, risk, or analyst themes — factual profile only
- If the user asked about only one segment/product, answer that directly from Step 2 results — do not produce the full profile
- For product-based peer comparisons: run this skill once per ticker before calling compare_peers
