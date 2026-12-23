---
name: adaptive-sector-report
description: Dynamic sector report for any sector — derives KPIs from LLM knowledge, discovers the stock universe, builds a query plan, seeks user approval, then executes. Use for emerging, thematic, or cross-GICS sectors where sector-report's fixed template doesn't fit.
---

# Skill: Adaptive Sector Report

Use this skill when:
- The sector is **thematic or cross-GICS** (e.g., Data Centre, EV Supply Chain, Defence Manufacturing, PLI beneficiaries)
- You need **sector-specific KPIs** that a generic template wouldn't derive (MW capacity, pre-sales/sqft, TCV, ANDA filings)
- The **stock universe isn't pre-defined** — it must be assembled from thematic fit, not GICS membership
- You want to **validate the research plan before consuming tool calls** — approval gate before execution

`$ARGUMENTS` = `"<SECTOR_NAME>"` with optional modifiers:
- `[tickers: T1,T2,T3]` — override or seed the universe
- `[period: Q3 FY26]` — override to a specific quarter
- `[skip-approval]` — bypass Phase 3 gate and execute immediately (use only when user has already confirmed)

---

## PHASE 0 — SECTOR INTELLIGENCE ACTIVATION

**Before any tool calls**, activate your training knowledge to build the sector framework.

### 0A. Sector Classification

Identify:
- **Sector type:** Infrastructure operator / Capital goods manufacturer / Real estate developer / Tech services / Financial services / Consumer / Diversified thematic
- **Revenue model:** What drives topline? (volume × realization / contracted pipeline / AUM × fee / occupancy × rate / spread-based / project milestone)
- **Growth cycle:** Early-cycle, mature, or secular? Demand-led, supply-led, or policy-led?
- **Cross-GICS flag:** Does this theme span multiple GICS sectors? (Data Centre = Real Estate + Industrials + IT + Utilities. EV = Auto + Chemicals + Capital Goods + Mining.) If yes, list the component GICS sectors — this governs which tickers to include in Phase 1.

### 0B. Sector KPI Framework (6–10 metrics)

For each KPI derive:
1. **Metric name** — as management states it in concalls (not analyst shorthand)
2. **2–3 search synonyms** — phrases to use as vector store queries
3. **Where it appears:** PPT financial tables / concall narrative / guidance statements / analyst Q&A
4. **Signal type:** Leading indicator (order inflows, guidance, pipeline) vs Lagging (reported revenue, margin)

**Reference examples — use as a template, not as a copy:**

| Sector | Primary KPIs | Search Queries |
|--------|-------------|---------------|
| Data Centre | MW capacity, PUE, occupancy rate, hyperscale contracts, DC colocation revenue | "MW capacity commissioned hyperscale live", "colocation occupancy data centre expansion" |
| Real Estate | Pre-sales bookings, collections, realization per sqft, net debt, launch pipeline | "pre-sales bookings quarterly value", "average realization per square foot" |
| Power Equipment / Capital Goods | Order inflows, order book, book-to-bill, execution pace, L1 win rate | "order inflow additions backlog quarterly", "book to bill execution quarterly" |
| IT Services | Constant-currency growth, deal TCV, utilization, attrition, EBIT margin | "constant currency revenue growth deal TCV", "headcount utilization attrition quarterly" |
| Pharma / Specialty Chemicals | ANDA filings, US revenue, API margin, capacity utilization, R&D pipeline | "ANDA approvals US generics revenue", "API segment margin capacity utilization" |
| Infrastructure / EPC | Backlog, bid pipeline, execution pace, working capital days, debt serviceability | "order backlog executable pipeline", "working capital days receivables collections" |

### 0C. Sector Risk Vocabulary

List 4–6 risk themes that management in this sector typically discusses. For each risk:
- **Risk name**
- **Trigger condition:** when this risk escalates (e.g., "execution delay > 2 quarters")
- **Management language:** exact phrases managers use when flagging it (for semantic search)

### 0D. Management Vocabulary — Search Anchors

List 8–12 phrases that management in this sector uses when discussing the business:
- **Positive/momentum:** signals growth, confidence, pipeline, demand
- **Cautious/hedged:** signals concern without explicit risk disclosure (read between the lines)
- **Strategic:** language around investment, partnerships, capacity, technology

These become the semantic query anchors for `search_across_sources` and `get_earnings_data` calls in Phase 4.

---

## PHASE 1 — UNIVERSE DISCOVERY

```bash
python claudeSupport/call_tool.py discover_data '{}'
```

From the output:
1. **Map tickers to sector relevance** — which indexed tickers are relevant to the sector query? Use your Phase 0A cross-GICS mapping to cast wide. A Data Centre sector report should include Real Estate (ANANTRAJ), Telecom (BHARTIARTL), Capital Goods (CUMMINSIND, SCHNEIDER), and IT infra players — not just GICS "Telecom" tickers.
2. **Score coverage depth** — quarters available per ticker. Tickers with <2 quarters get flagged but are still included.
3. **Identify gaps** — relevant companies NOT in the index. List these separately in the plan.
4. **Build `universe` list** — ordered by coverage depth (most quarters first). If user provided explicit tickers via `$ARGUMENTS`, merge and flag any not found in index.

**Optional — screen_stocks for universe seeding** (use when sector maps cleanly to a GICS sector name):

```bash
python claudeSupport/call_tool.py screen_stocks '{"sector":"<GICS_SECTOR>","min_quality_bucket":2,"sort_factor":"quality","top_n":20}'
```

Use this to identify high-quality names within the GICS sector that may not be in the vector store yet — flag them as "in quant universe, not in concall index." For cross-GICS sectors, run one call per component GICS sector from Phase 0A.

---

## PHASE 2 — RESEARCH PLAN CONSTRUCTION

Build a structured, numbered plan with **8–16 tool calls**. Each step must have:
- `step_number`
- `tool_name`
- `args` (exact JSON — write it out)
- `what_it_retrieves`
- `which_kpi_or_phase_it_serves`

**Standard backbone — always include:**

| Step | Tool | Purpose |
|------|------|---------|
| 1 | `compare_peers(tickers=[universe], depth="deep", include_wtt=true, include_news=true)` | Sector backbone: summaries, pos/neg themes, credibility, management tone, news |
| 2 | `get_news_data(query="[SECTOR] sector themes macro demand outlook risk", tickers=[universe])` | Sector macro + company-specific news signals |
| 3 | `get_fundamentals(tickers=[universe])` | PE, ROE, margins, fwd PE (SmartEstimate), EPS FY27/28, consensus direction (1 batch call) |
| 4 | `get_shareholding_data(tickers=[universe])` | MF ownership %, QoQ accumulation/distribution, DII/FII, pledge, eligibility flags (1 batch call) |
| 5 | `get_factor_scores(tickers=[universe], factors=["quality","momentum","value"])` | Factor buckets for ranking and confirmation (1 batch call) |
| 6–N | `get_broker_data(ticker=T)` per ticker with coverage | Broker consensus, TP, catalysts, risks |
| N+1 | `search_across_sources(query="[KPI QUERY FROM 0D]", top_k=10)` | Sector-specific KPI signals |

**KPI-specific additions:**

For each KPI from Phase 0B that appears in PPT financial tables → add `get_presentation_data(ticker=T, query="[KPI QUERY]", top_k=5)`

For each KPI that appears primarily in concall narrative → it will be captured by `compare_peers`; if you need more depth, add `get_earnings_data(ticker=T, content=["summary","themes_positive","themes_negative"])` for the 2–3 highest-fit tickers.

For thematic sectors with sparse vector store coverage → add up to 3 `search_across_sources` calls using Phase 0D vocabulary. Use broad semantic queries, not exact metric lookups.

**Scaling rule:**
- ≤6 tickers: max 17 tool calls (backbone 5 + news + up to 6 broker + up to 5 KPI search)
- 7–12 tickers: max 21 tool calls (drop per-ticker broker calls for tickers with lowest coverage; use compare_peers as primary)
- >12 tickers: `compare_peers` as primary; broker calls only for top-8 by coverage depth; max 24 calls
- The 3 quant batch calls (get_fundamentals, get_shareholding_data, get_factor_scores) are ALWAYS single calls regardless of universe size — do not scale them per ticker

---

## PHASE 3 — APPROVAL GATE

**Present the research plan before executing any further tool calls.** The only exception is `skip-approval` modifier in `$ARGUMENTS`.

Format the plan exactly as follows:

```
═══════════════════════════════════════════════════════════
ADAPTIVE SECTOR REPORT — RESEARCH PLAN
Sector: [SECTOR_NAME]  |  Date: [today's date]
═══════════════════════════════════════════════════════════

SECTOR INTERPRETATION
[2–3 sentences: sector type, what drives revenue, growth cycle phase, cross-GICS scope if applicable]

STOCK UNIVERSE — [N] tickers found in index
[TICKER1] | [Company Name] | [N quarters] | [DC Fit / sector role]
[TICKER2] | ...
[Tickers not in index but relevant: TICKER_X, TICKER_Y — flag as "no vector store data"]

KPIs TO TRACK
1. [KPI name] — [why it matters for this sector] — [Leading/Lagging]
2. [KPI name] — ...
[6–10 KPIs]

SECTOR RISKS TO MONITOR
1. [Risk name] — [trigger condition]
2. ...

QUERY PLAN — [N] tool calls
Step 1  compare_peers([tickers]) — sector backbone: summaries, credibility, themes, tone
Step 2  get_news_data(query="...") — macro + company-specific signals
Step 3  get_fundamentals([tickers]) — PE, ROE, margins, fwd PE, EPS FY27/28, consensus direction
Step 4  get_shareholding_data([tickers]) — MF ownership %, QoQ, DII/FII, pledge, eligibility
Step 5  get_factor_scores([tickers]) — quality/momentum/value buckets
Step 6  get_broker_data(TICKER1) — broker consensus, TP, catalysts
Step 7  get_broker_data(TICKER2) — ...
Step N  search_across_sources("[KPI query]") — [which KPI this serves]
[Continue for all steps]

DATA COVERAGE ESTIMATE
Concall data: [X] / [N] tickers  |  PPT: [Y] / [N]  |  Broker: [Z] / [N]  |  News: [W] / [N]
Quant data: get_fundamentals ✓ | get_shareholding_data ✓ | get_factor_scores ✓ (all tickers, single batch each)

═══════════════════════════════════════════════════════════
Proceed?
  YES — execute this plan
  MODIFY — add/remove tickers, add/remove KPIs, adjust scope (state changes)
  REPHRASE — different sector focus or angle
═══════════════════════════════════════════════════════════
```

**Wait for user response before executing Phase 4.**

If user modifies:
- Update universe, KPIs, and query plan accordingly
- Re-present the updated plan once
- Execute on second confirmation without asking again

---

## PHASE 4 — ADAPTIVE EXECUTION

Execute the approved plan in step order.

**Adaptive rules:**
- `compare_peers` returns empty for a ticker → note as "No concall data" in report; don't skip the ticker
- `get_broker_data` retrieval mode returns empty → retry with search mode (`query="investment thesis target price rating"`) before logging "No coverage"
- `search_across_sources` for a KPI returns 0 results → try one alternative query from Phase 0B synonyms; if still empty, log as "KPI data not found in index"
- PPT unavailable for a ticker → note "PPT not indexed" and use concall narrative
- Any tool call errors → log error and continue

**Track per-ticker inventory as you execute:**
```
TICKER | Concall ✓/✗ | PPT ✓/✗ | News ✓/✗ | Broker ✓/✗ | KPI data found
```

This inventory becomes the data coverage table in Section 0.

---

## PHASE 5 — SECTOR SYNTHESIS

Generate a sector report with the following sections. **Section 0 uses the sector-specific KPIs from Phase 0B** — not a generic revenue/EBITDA template. The report should read like a sector specialist wrote it, using the vocabulary from Phase 0D.

---

### SECTION 0: Sector KPI Snapshot Table

Build a table where **columns = your Phase 0B KPIs** (sector-specific) and **rows = one per ticker**.

For Data Centre: MW Capacity (Operational), MW Pipeline, Hyperscale Anchor, DC Revenue, Occupancy / Utilisation, WTT Rate, News Avg+, Broker Consensus
For Real Estate: Pre-Sales (Quarter), Collections, Realization/sqft, Net Debt, Launch Pipeline, WTT Rate, News Avg+, Broker Consensus
For Power Equipment: Order Inflows (Quarter), Order Book, Book-to-Bill, Execution (Revenue), EBITDA Margin, WTT Rate, Broker Consensus

**Always append these quant columns to Section 0 (right side of table, all sectors):**

| ... | Fwd PE (1Y SE) | ROE | MF% (QoQ) | Q Bkt | M Bkt | V Bkt |
[From get_fundamentals: fwd_pe_1y_via_smart_estimate, roe]
[From get_shareholding_data: mf_shareholding_pct_t, mf_shareholding_qoq]
[From get_factor_scores: quality_bucket/4, momentum_bucket/4, value_bucket/4]
[Write "—" if ticker not in quant DB]

Cite source per cell: `[PPT pN]`, `[Concall QnFYxx]`, `[Broker]`, `[Quant]`, `[News]`. Write `—` where data is genuinely unavailable. Do NOT extrapolate numbers — only cite confirmed data.

---

### SECTION 1: Sector Overview

[3–4 paragraphs]
1. **Demand thesis:** What is the structural driver? TAM framing, demand growth rate if mentioned in any source.
2. **Supply dynamics:** Competitive intensity, capacity addition cycle, pricing power across the supply chain.
3. **Policy/regulatory backdrop:** Any tailwinds (PLI, govt spending, regulation) or headwinds.
4. **Cross-sector linkages:** How this sector's fortunes link to broader market themes (capex cycle, AI spend, real estate cycle, etc.)

Use ONLY shared themes (≥2 companies) here. Company-specific signals go in scorecards.

---

### SECTION 2: Company Scorecards

For each ticker in the universe:

```
[TICKER] — [Company Name]
Sector relevance: [1 sentence on how this company fits the theme — be specific to the supply chain layer]
KPI profile:
  [KPI 1]: [value or "not disclosed" — cite source]
  [KPI 2]: [value or "not disclosed"]
  [KPI 3]: [value or "not disclosed"]
Top 3 Opportunities: [from pos_themes with child_count as evidence strength]
Top 3 Risks: [from neg_themes]
Management Tone: [E/P/N label + descriptor] | Credibility: [delivery_rate or "No WTT data"]
News: avg+ [X.XX] | avg- [Y.YY] | Dominant: [positive/negative/mixed]
Broker: [Avg TP Rs.X | Upside X% | Rating dist | "No coverage"]
Quant: Quality B<N>/4 | Momentum B<N>/4 | Value B<N>/4 | Fwd PE X.Xx | ROE X.X%
Ownership: MF% X.X% (QoQ ±X%) | DII X.X% | FII X.X% | Pledge X.X% | MF-SDP [pass/fail]
Data inventory: Concall [✓/✗ QnFYxx] | PPT [✓/✗] | News [✓/✗] | Broker [✓/✗] | Quant [✓/✗]
```

If a ticker has no concall data: write a brief note based on available PPT/news/broker data, explicitly flagging the source limitation.

---

### SECTION 3: Credibility Ranking

[Sorted by delivery_rate descending. Include only tickers with WTT data. Note separately which tickers have no WTT coverage.]

For each ranked ticker:
- **[N]. [TICKER]** (delivery_rate X.XX) — [1 key met commitment + 1 behavioral pattern if any]
- Flag: delivery_rate < 0.60 = "credibility concern — verify thesis assumptions"
- Flag: consistently high E_ratio (>0.5) = "execution-focused management — lower planning risk"

Cross-sector note: if delivery_rate diverges significantly from broker consensus rating, flag explicitly (e.g., "TICKER has delivery_rate 0.45 but 4/5 brokers have Buy — credibility risk embedded in buy thesis").

---

### SECTION 4: Broker Consensus

| Company | Brokers | Rating | Avg TP (Rs.) | Upside | Top Shared Catalyst | Key Risk |
|---------|---------|--------|--------------|--------|---------------------|----------|

Flags:
- **Rating divergence:** any ticker where Buy/Hold/Sell is split (most valuable signal — flag these prominently)
- **Broker vs management alignment:** for each ticker, does the broker's top catalyst match management's stated opportunity themes?
- **Credibility cross-check:** if delivery_rate < 0.65 AND broker has Buy — flag this as "buy thesis assumes commitments management has historically missed"

---

### SECTION 5: Sector-Specific Deep Dive

Choose the module(s) most relevant to the sector type identified in Phase 0A:

**Module A — Pipeline & Execution** (use for capital goods / infra / real estate)
- Which companies have strongest forward visibility? (order book / launch pipeline by value)
- Execution track record: WTT delivery rate vs guided timelines — which companies have a credibility gap?
- Identify companies where planning >> execution (high P_ratio, low delivery_rate) — risk for investors betting on guidance

**Module B — Business Quality & Margin Trajectory** (use for services / IT / financials / consumer)
- Where are margins structurally expanding vs compressing? Cite concall evidence.
- Pricing power: which companies have it vs being commoditised? (look for volume growth vs realization divergence in themes)
- Business quality score: use WTT E_ratio + news sentiment + delivery_rate together

**Module C — Supply Chain Positioning** (use for thematic / cross-GICS sectors like Data Centre, EV, Defence)
- Map each company to its supply chain layer (e.g., for DC: Operators → Electrical Infra → Cooling → IT Hardware → Connectivity)
- For each layer: which company has the highest pricing power? Least substitutable? Most exposed to competition?
- Thematic confirmation: does the concall/PPT data confirm the DC/EV/theme narrative, or is it speculative?
- Data Centre specific: for each company, classify DC data found as: **Quantified** (specific MW/revenue numbers) / **Mentioned** (qualitative discussion) / **Not found** (thematic inference only)

---

### SECTION 6: Forward Outlook

**Best positioned:** [TICKER]
Rationale: [delivery_rate + KPI momentum + favorable macro alignment + market confirmation]
Quant confirmation: quality B<N>/4, momentum B<N>/4, MF% [accumulating/trimming], fwd PE vs sector avg
Catalysts to watch: [2 specific upcoming events or metrics]

**Most to prove:** [TICKER]
Rationale: [credibility gap + specific unmet commitment + persistent risk]
Quant flag: [quality bucket ≤1 / high pledge / MF-SDP fail / consensus downgrade delta_3m < 0]
De-risking triggers: [what would upgrade this name]

**Sector quant rankings:**
- Highest quality: [TICKER] (B<N>/4) | Highest momentum: [TICKER] | Best value: [TICKER]
- Most MF-accumulated (QoQ): [TICKER] (+X%) | Most trimmed: [TICKER] (-X%)
- Consensus upgrades (buy_pct_delta_3m > 0): [TICKER list] | Downgrades: [TICKER list]
- Eligibility flags: [any ticker with mf_sdp_check_all_cap=0 or promoter_pledge_flag=0 — flag prominently]

**Top 2 sector risks:**
1. [Shared risk affecting N/M companies — name the companies affected]
2. [Second shared risk]

**Data gaps that would improve this report:**
- [Ticker not indexed — which index/concall would need to be added]
- [KPI not disclosed — e.g., "No company explicitly discloses DC revenue as a segment"]
- [Coverage gap — e.g., "Only Q3FY26 available for 3 companies — multi-quarter trend analysis not possible"]

---

## Output Rules

- **Always cite:** `[TICKER | QnFYxx | doc_type | source | pN]` per key claim
- **Quantify:** delivery_rate 0.68 not "strong delivery"; ₹2,500 cr not "~₹2,500 cr"
- **Sector vocabulary:** use Phase 0D phrases — write as a sector specialist, not generically
- **child_count ≥ 10** = well-supported theme; **< 5** = flag as weakly evidenced
- **No silent gaps:** if a ticker has no data, say so explicitly — do not omit it from the report
- **Flag sparse data:** distinguish between "data confirms" vs "no data found to confirm or deny"
- Save report to: `scripts/eval/results/adaptive_sector_report_<SECTOR_SLUG>_<DATE>.md`
- Append raw results to: `scripts/eval/results/adaptive_sector_raw_<SECTOR_SLUG>.json`

When complete, print:
```
✓ Adaptive Sector Report complete.
  Sector: [SECTOR_NAME]
  Universe: [N] tickers ([X] with concall | [Y] with PPT | [Z] with broker)
  KPIs tracked: [N]
  Report: scripts/eval/results/adaptive_sector_report_<SECTOR_SLUG>_<DATE>.md
```
