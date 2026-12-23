---
name: sector-report
description: Comprehensive sector comparison report — all companies, all dimensions, 6-section output.
---

Comprehensive sector comparison report — all companies, all dimensions, 6-section output.

`$ARGUMENTS` = `"<SECTOR_NAME>" <QUARTER> <FY>` (e.g. '"Wires and Cables" Q3 FY26'). Required.

---

## Step 0 — Data Universe (1 call)

```bash
python claudeSupport/call_tool.py discover_data '{}'
```

Identify which tickers in this sector are indexed. Note any with limited coverage
(e.g. RRKABEL only through Q2FY26 — flag in report). Build `tickers_list`.

## Step 1 — Full Sector Comparison (1 call)

```bash
python claudeSupport/call_tool.py compare_peers '{"tickers":<tickers_list>,"quarter":"<QUARTER>","fy":"<FY>","depth":"deep","include_wtt":true,"include_news":true}'
```

This is the data backbone. Extracts:
- Per-company: summary, top_opportunities (pos_themes), top_risks (neg_themes), analyst_focus
- Per-company: wtt_scorecard (delivery_rate), management_tone (E/P/N ratio + label)
- Per-company: news_sentiment (avg_positive, avg_negative)
- Cross-company: common_risks, common_opportunities, credibility_ranking, tone_ranking

## Step 1b — Fundamentals & Forward Estimates (1 call, all tickers)

```bash
python claudeSupport/call_tool.py get_fundamentals '{"tickers":<tickers_list>}'
```

Extract per ticker: pe_ttm, pe_fwd, fwd_pe_1y_via_smart_estimate, roe, revenue_ttm_cr, ebitda_ttm_cr, debt_to_equity, buy_pct/hold_pct/sell_pct + buy_pct_delta_3m (consensus shift), mf_count, eps_smart_estimate_2027/2028. Powers Section 0 Financial Snapshot Table.

## Step 1c — MF Ownership & Eligibility (1 call, all tickers)

```bash
python claudeSupport/call_tool.py get_shareholding_data '{"tickers":<tickers_list>}'
```

Extract per ticker: mf_shareholding_pct_t (total MF%), mf_shareholding_qoq (QoQ change — accumulation signal), dii_shareholding_pct, fii_shareholding_pct, promoter_pledge_pct, mf_sdp_check_all_cap, ptt_fail. Add MF% and QoQ to scorecards.

## Step 1d — Factor Scores (1 call, all tickers)

```bash
python claudeSupport/call_tool.py get_factor_scores '{"tickers":<tickers_list>,"factors":["quality","momentum","value"]}'
```

Extract per ticker: quality/momentum/value buckets (0–4) and percentile ranks. Include in Section 6 Forward Outlook to confirm or contradict the earnings narrative.

## Step 2 — Sector News (1 call)

```bash
python claudeSupport/call_tool.py get_news_data '{"query":"<SECTOR> sector themes macro risks opportunities","tickers":<tickers_list>}'
```

Read: shared_themes (sector-wide signals), company_specific_themes (idiosyncratic).

## Step 3 — Broker Consensus (1 call per ticker)

For each ticker in the sector:
```bash
python claudeSupport/call_tool.py get_broker_data '{"ticker":"<TICKER>","since_date":"<3-months-before-today>","top_k":5}'
```

Compute `since_date` from today's date — do not hardcode. Extract per ticker:
- `consensus`: broker_count, ratings_distribution (Buy/Hold/Sell), avg_target_price, tp_range
- `brokers`: per-broker rating + investment_hypothesis (1-liner)
- `catalysts`: top 2 shared catalysts (cited by ≥2 brokers)
- `risk_factors`: top broker-cited risk

If no broker data exists for a ticker: note "No broker coverage" in the report — do not skip silently.

## Step 4 — Financial Snapshot (1 call, optional — only if PPT available)

```bash
python claudeSupport/call_tool.py get_raw_document '{"ticker":"<KEY_TICKER>","quarter":"<QUARTER>","fy":"<FY>","source":"ppt","section":"tables"}'
```

## Output: 6-Section Sector Report

```
## Sector Report: <SECTOR> | <Q><FY>
[Tickers covered: X, Y, Z | Data gaps: A only through Q2FY26]

### 0. Financial Snapshot Table
| Company | Revenue TTM (₹ Cr) | EBITDA Margin | ROE | Fwd PE (1Y SE) | MF% (QoQ) | Q Bucket | M Bucket | WTT Rate | Consensus | Avg TP (Rs.) |
|---------|-------------------|---------------|-----|----------------|-----------|----------|----------|----------|-----------|--------------|
[Revenue/EBITDA from get_fundamentals (TTM) or PPT where available — cite source]
[Fwd PE from fwd_pe_1y_via_smart_estimate; ROE from get_fundamentals]
[MF% = mf_shareholding_pct_t; QoQ = mf_shareholding_qoq (+ve = accumulation)]
[Q Bucket = quality_bucket/4; M Bucket = momentum_bucket/4 from get_factor_scores]
[Broker consensus + avg TP from Step 3; write "No coverage" if absent]

### 1. Sector Overview
[Shared macro themes from compare_peers.common_risks + common_opportunities]
[Demand environment, pricing dynamics, input costs, policy tailwinds/headwinds]
[Format: "The sector faces [macro theme 1] (in N/M companies) and benefits from [macro theme 2] (N/M companies)."]

### 2. Company Scorecards
[For each company:]
**<TICKER>:**
- Performance: [summary excerpt, 2 sentences]
- Top 3 Opportunities: [pos_theme names with child_count]
- Top 3 Risks: [neg_theme names with child_count]
- Management Tone: <label> (E_ratio X.XX) | Strategic agenda: [inferred from P/E mix]
- News: avg+ X.XX | avg- X.XX | [top news theme]
- Credibility: delivery_rate X.XX | [top behavioral pattern if any]
- Quant: Quality B<N> | Momentum B<N> | Value B<N> | MF% X.XX% (QoQ ±X%) | Fwd PE X.Xx

### 3. Credibility Ranking
[From credibility_ranking list, delivery_rate desc:]
1. <TICKER> (X.XX) — [key met commitment + key behavioral strength]
2. <TICKER> (X.XX) — [key met commitment]
...
N. <TICKER> (X.XX) — [top miss or concern]

[Common_risks across sector: X, Y]
[Common_opportunities: A, B]

### 3b. Broker Consensus
| Company | Brokers | Rating | Avg TP (Rs.) | Upside | Top Shared Catalyst | Key Risk |
|---------|---------|--------|--------------|--------|---------------------|----------|
[From Step 3; one row per ticker; "No coverage" if absent]

**Rating divergence:** Flag any ticker where Buy/Hold/Sell is not unanimous — this is the most valuable signal.
**Broker vs Management:** For each ticker, note if brokers' top catalyst aligns with or contradicts management's stated positive themes (from compare_peers summary).
**Credibility cross-check:** If delivery_rate < 0.65 for a ticker, flag whether brokers are betting on commitments management has historically missed.

### 4. Capex & Strategy
[Investment intensity: aggressive (high P_ratio, capex themes) vs conservative (high E_ratio)]
[Per company: investment thesis + funding approach + execution track record]
[Flag: planning >> execution (delivery_rate gap) or execution-focused (high E_ratio)]

### 5. Management vs Market
[Per company: management tone vs news sentiment]
| Company | Mgmt Tone | News Avg- | Divergence |
|---------|-----------|-----------|------------|
[Flag "Market scepticism" (mgmt bullish + news negative >0.55)]
[Company-specific news risks from Step 2: shared_themes vs company_specific_themes]

### 6. Forward Outlook
**Best positioned:** <TICKER>
Rationale: [delivery_rate + top opportunity + favorable macro + market alignment]
Quant confirmation: quality bucket X, momentum bucket Y, MF% trend [accumulating/trimming], fwd PE X.X vs sector avg

**Highest risk:** <TICKER>
Rationale: [persistent risks + low delivery_rate + market scepticism + specific concerns]
Quant flag: [low quality/momentum bucket | high pledge | MF-SDP fail | consensus downgrade signal]

**Sector quant snapshot:**
- Highest quality bucket: <TICKER> (B<N>/4) | Highest momentum: <TICKER> (B<N>/4)
- Most MF-accumulated (QoQ): <TICKER> (+X%) | Most trimmed: <TICKER> (-X%)
- Consensus upgrades (buy_pct_delta_3m > 0): <TICKER list>

**Top 2 sector risks:**
1. [Shared risk from common_risks — N of M companies affected]
2. [Second shared risk]

Caveats: [Quarter coverage gaps, PPT availability, data universe completeness; quant data as of latest rebal_date]
```

**Rules:**
- Always confirm ticker coverage with discover_data first
- Flag tickers with limited quarter coverage explicitly
- Sector overview uses ONLY shared themes (≥2 companies) — company-specific goes in scorecards
- Credibility ranking is sorted by delivery_rate descending — always quantify
- Max 11 tool calls total (discover + compare_peers + 3 quant batch calls + news + 1 broker call per ticker + optional PPT)
