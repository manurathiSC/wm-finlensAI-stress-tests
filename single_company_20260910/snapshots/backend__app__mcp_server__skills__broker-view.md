---
name: broker-view
description: Broker analyst perspective on a company — consensus rating, TP range, upside, catalysts, risks, thesis comparison across brokers, and alignment check against management narrative.
---

Broker analyst perspective on a company -- consensus rating, TP range, upside, catalysts, risks, thesis comparison across brokers, and alignment check against management narrative.

`$ARGUMENTS` = `<TICKER> [<QUARTER>] [<FY>]` (e.g. "CENTURYPLY Q3 FY26"). Required.

---

## Step 1 -- Discover & Full Broker Snapshot (1-2 calls)

```bash
python claudeSupport/call_tool.py discover_data '{"ticker":"<TICKER>","source":"broker"}'
python claudeSupport/call_tool.py get_broker_data '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>"}'
```

If a specific quarter/fy is mentioned → pass `quarter` + `fy`. If NO period is mentioned → omit quarter/fy and set `since_date` to 3 months before today (e.g. today 2026-04-01 → `since_date="2026-01-01"`). Never fetch all-time history for a current-view request.

From discover_data: confirm available periods and brokers for this ticker.
From get_broker_data (retrieval mode): extract:
- **consensus block**: broker_count, ratings distribution, avg_target_price, tp_range
- **brokers array**: per-broker investment_hypothesis, rating, target_price, current_market_price, price_movement_potential, analyst_names
- **catalysts array**: full list of broker-cited catalysts
- **risk_factors array**: full list of broker-cited risks

## Step 2 -- Management Narrative Check (1 call)

```bash
python claudeSupport/call_tool.py get_earnings_data '{"ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","content":["themes_positive","themes_negative","summary"]}'
```

From this: extract management's stated positive themes and risks. Compare with broker catalysts and risks to find alignment or divergence.

## Step 3 -- TP Evolution (1 call, when multi-quarter context needed)

```bash
python claudeSupport/call_tool.py track_over_time '{"query":"target price rating broker recommendation","ticker":"<TICKER>","quarters_back":4,"sources":["broker"]}'
```

From this: how has TP and rating moved across quarters. Flag upgrades/downgrades.

## Step 4 -- WTT Cross-Check (1 call, optional -- only for credibility cross-reference)

```bash
python claudeSupport/call_tool.py get_credibility_data '{"ticker":"<TICKER>","content":["scorecard","patterns"],"top_k":20}'
```

From this: delivery_rate. Cross-check: are broker catalysts betting on commitments management has historically missed?

## Output: Broker View Note

```
## Broker View: <TICKER> | <PERIOD>
**Data:** <N> brokers | <date range>

### Consensus
**Rating:** Buy: N | Hold: N | Sell: N -- Consensus: <majority rating>
**Target Price:** Avg Rs.<avg_tp> | Range Rs.<min_tp>-Rs.<max_tp> | CMP Rs.<cmp>
**Upside:** Avg <avg_upside>% (Bear: <bear>% | Bull: <bull>%)

### Per-Broker Positions
| Broker | Rating | TP (Rs.) | Upside | Key Thesis (1 line) |
|--------|--------|---------|--------|---------------------|
| <broker> | Buy/Hold | <tp> | <upside> | <thesis 1-liner> |

### Shared Catalysts (<N>/<M> brokers agree)
1. [Catalyst] -- cited by: [Broker A, Broker B]
2. [Catalyst] -- cited by: [Broker A]

### Risk Factors
1. [Risk] -- flagged by: [Broker A, Broker B]
2. [Risk] -- flagged by: [Broker C]

### Broker vs Management Alignment
ALIGNED: [Broker catalysts that match management's positive themes]
DIVERGENT: [Broker risks management hasn't acknowledged -- or vice versa]
WATCH: [Management claims brokers are implicitly betting on -- check WTT delivery rate]

### TP Evolution (if multi-quarter)
| Quarter | Broker | Rating | TP (Rs.) | CMP at Report | Move |
|---------|--------|--------|---------|---------------|------|

### WTT Cross-Check (if credibility data available)
delivery_rate: X.XX | Catalysts at risk: [catalyst names if management delivery < 0.6]
```

**Rules:**
- Always compute avg TP and upside range -- don't just list individual TPs
- Flag when brokers disagree on rating (split consensus) -- this is the most valuable insight
- Cite broker name for every catalyst and risk: `[CENTURYPLY | Q3FY26 | broker: ICICI Securities]`
- Cross-reference broker catalysts against WTT delivery when delivery_rate < 0.65
- "Shared catalysts" = mentioned by >=2 brokers. Unique catalysts = mentioned by only 1
- If broker thesis conflicts with management narrative, call it out explicitly
- Max 6 tool calls total
