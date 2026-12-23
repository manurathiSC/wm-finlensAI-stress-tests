# Skill: DC Theme Portfolio Report

Generate a comprehensive portfolio analysis report for the 47-stock Data Centre theme universe. Each stock is evaluated on its **entire business** (not just DC exposure), with DC-specific data extracted where available. Output includes per-stock briefs combining qualitative + quantitative data, two ranking axes (whole-business quality and DC conviction), and a final portfolio construction recommendation.

---

## Universe

47 stocks from `support/DataCentre Theme/Data centre stocks FINAL.xlsx`:

RELIANCE, BHARTIARTL, LT, ADANIENT, CUMMINSIND, POWERINDIA, POLYCAB, ABB, TATAPOWER, SIEMENS, GVT&D, WAAREEENER, LODHA, SUZLON, APARINDS, KEI, TATACOMM, VOLTAS, LTTS, BLUESTARCO, SCHNEIDER, KIRLOSENG, HFCL, NETWEB, STLTECH, TDPOWERSYS, ANANTRAJ, INOXWIND, BBOX, TECHNOE, RAILTEL, WAAREERTL, TEJASNET, POWERMECH, KRN, INOXGREEN, E2E, SAATVIKGL, TIIL, AEROFLEX, SWSOLAR, SHILCTECH, OSWALPUMPS, AURIONPRO, EIEL, MARINE, INTERARCH

**DC Fit (from NewStocks.xlsx):** Pure Play / High / Medium / Low — used for DC Conviction scoring.

**Broker ticker aliases** (use when querying broker data):
- GVT&D → ticker=`GVTD`, company_name=`GE T&D India`
- BLUESTARCO → ticker=`BLUESTAR`, company_name=`Blue Star`
- WAAREEENER → ticker=`WAAREE`, company_name=`Waaree Energies`

**Coverage known:**
- Concall available: 40 tickers (latest Q3FY26 or Q4FY26)
- No concall: GVT&D, VOLTAS, ANANTRAJ, KRN, E2E, MARINE, INTERARCH
- PPT available: 44 tickers
- No PPT: LODHA, NETWEB, SHILCTECH
- Broker data: 15+ tickers and growing — always attempt, log "No coverage" only if empty
- News: 39 tickers (compute `since_date` = 3 months before latest `rebal_date`)

---

## PHASE 1 — Quantitative Batch

Run these **6 calls** for all 47 tickers. These are batch calls — pass all tickers at once.

```
get_factor_scores(tickers=[all 47], factors=["quality","momentum","value","stg"])
get_stock_technicals(tickers=[all 47])
get_liquidity_profile(tickers=[all 47])
get_surveillance_status(tickers=[all 47], check="both")
get_fundamentals(tickers=[all 47])
```

Then per-ticker (47 calls):
```
get_mf_holdings(mode="by_stock", ticker=T)   # for each of the 47 tickers
```

**Build the Quant Snapshot Table** after all calls complete (one row per ticker):

Ticker | MCap (cr) | Sector | Quality %ile | Mom %ile | Value %ile | STG %ile | Rev FY24A (cr) | Rev FY25E (cr) | 3yr Rev CAGR | FY1 Rev Growth | Op Margin FY24 | ROE FY24 | ROCE FY24 | D/E FY24 | FCF FY24 (cr) | FY1 EPS Growth | PE (TTM) | Fwd PE | Buy% | Δ Buy | #Analysts | #MF Funds | Liq Grade | Avg Liq (cr) | RS vs NIFTY | RSI | Dist 52wkH | CAGR 1yr | ASM/GSM

**Immediate flag:** Any ticker with ASM or GSM flag = mark as **EXCLUDE** — skip qualitative analysis, note exclusion reason in final output.

---

## PHASE 2 — Qualitative Per-Ticker

For each ticker, run the appropriate call set based on coverage.

### Tickers WITH concall data (~40 tickers)

**Call 1 — Earnings narrative + themes:**
```
get_earnings_data(
    ticker=T,
    content=["summary", "themes_positive", "themes_negative", "themes_analyst"],
    quarter=<latest available quarter>
)
```
Extract: `overall_summary`, top 3 pos_themes (with `child_count`), top 3 neg_themes, analyst cluster themes.

**Call 2 — PPT financial data (if PPT available):**
```
get_presentation_data(
    ticker=T,
    query="revenue EBITDA margin segment performance financial highlights",
    top_k=5
)
```
Extract: revenue figures, EBITDA margins, segment breakdown, key operating metrics. Note PPT quarter.

**Call 3 — News (past 3 months):**
```
get_news_data(
    ticker=T,
    query="business growth revenue outlook risk headwinds",
    top_k=8,
    since_date=<3 months before latest rebal_date, format YYYY-MM-DD>
)
```
Extract from results:
- `theme_name` — keyword/label for each theme (collect all as unique list = **keywords**)
- `theme_details` — content text for each theme
- `positive`, `negative`, `neutral` — sentiment floats
- `date` — YYYY-MM-DD

Compute:
- `avg_positive` = mean of positive scores
- `avg_negative` = mean of negative scores
- `keywords` = deduplicated list of all theme_names
- `dominant_signal` = "positive" if avg_positive > avg_negative + 0.1, "negative" if reverse, else "mixed"
- `top_3_themes` = the 3 results with highest semantic score from the query

**Call 4 — Broker data (RETRIEVAL MODE — no query):**
```
get_broker_data(
    ticker=<alias if needed>,
    company_name=<full name if needed>,
    quarter=<latest>,
    fy=<latest>
)
```
This returns: `brokers[]` (each with `investment_hypothesis`, `rating`, `target_price`, `date_of_recommendation`), `consensus{}` (broker_count, ratings_dist, avg_tp, tp_range), `catalysts[]`, `risk_factors[]`.

If retrieval mode returns empty (no results), fall back to SEARCH MODE:
```
get_broker_data(
    ticker=<alias>,
    company_name=<full name>,
    query="investment thesis target price rating",
    top_k=10
)
```

### Tickers WITHOUT concall but WITH PPT (4 tickers: VOLTAS, ANANTRAJ, KRN, INTERARCH)

```
get_presentation_data(ticker=T, query="revenue financial performance overview highlights", top_k=5)
get_news_data(ticker=T, query="business", top_k=5, since_date=<3 months ago>)
get_broker_data(ticker=T, company_name=<if alias needed>)
```

### Tickers with NO concall AND NO PPT (MARINE, E2E — data primarily from quant + news + broker)

```
get_news_data(ticker=T, query="business", top_k=5, since_date=<3 months ago>)
get_broker_data(ticker=T)
```

**Note: WTT / `get_credibility_data` is NOT called** — Walk-The-Talk analysis has not been run for any of these companies.

---

## PHASE 3 — DC Extraction (targeted, ~1–2 calls per high-fit ticker)

For tickers with DC Fit = **Pure Play** or **High**, AND for any ticker where Phase 2 pos_themes contain keywords: "data centre", "DC", "hyperscale", "colocation", "AI infrastructure", "data center":

```
get_presentation_data(
    ticker=T,
    query="data centre DC colocation hyperscale capacity revenue AI infrastructure",
    top_k=3
)
search_across_sources(
    query="data centre revenue order book capacity hyperscale colocation",
    ticker=T,
    top_k=3
)
```

Classify DC data found:
- **Quantified** — DC revenue, order book, or capacity cited with specific INR/MW/sqft numbers
- **Mentioned** — DC discussed qualitatively (e.g., "we are seeing strong demand from data centre customers") but no specific numbers
- **Not found** — no DC reference found in any data source

---

## PHASE 4 — Per-Stock Analysis Block

For each stock, produce the following structured brief. Write as a professional sell-side analyst note.

```
### [TICKER] — [Company Name]
**Sector:** [GICS Sector] | **MCap:** ₹X,XXX cr | **DC Fit:** [Pure Play / High / Medium / Low]
**DC Exposure Type:** [from NewStocks.xlsx taxonomy — e.g., "Power & Thermal Management", "Cabling & Connectivity"]
**DC Data Found:** [Quantified / Mentioned / Not found] — [1-line DC finding, or "No DC data extracted"]

---
**FINANCIAL SNAPSHOT** *(Source: rebal_data_bank, rebal_date YYYY-MM-DD)*

| Metric | Value |
|--------|-------|
| Revenue FY24A | ₹X cr |
| Revenue FY25E | ₹X cr |
| 3yr Rev CAGR | X% |
| FY1 Rev Growth Est | X% |
| Op Margin FY24 | X% |
| Op Margin FY25 | X% |
| ROE FY24 | X% |
| ROCE FY24 | X% |
| D/E FY24 | X.Xx |
| FCF FY24 | ₹X cr |
| FY1 EPS Growth | X% |
| FY2 EPS Growth (Smart) | X% |
| PE (TTM) | Xx |
| Fwd PE | Xx |

---
**FACTOR PROFILE** *(Source: Postgres quant tables)*

| Factor | Percentile | Bucket |
|--------|-----------|--------|
| Quality | Xth %ile | X/4 |
| Momentum | Xth %ile | X/4 |
| Value | Xth %ile | X/4 |
| STG | Xth %ile | X/4 |

Technicals: RSI X | Dist 52wk High: -X% | RS vs NIFTY50: X.Xx | CAGR 1yr: X%
Liquidity: [high/medium/low] | Avg Daily Liq: ₹X cr
Surveillance: [✓ Clean / ⚠ ASM / ⚠ GSM]

---
**OWNERSHIP**
MF Funds Holding: N | Fund Count change: [increasing/stable/decreasing if trend visible]
Analyst Consensus: X buy / Y hold / Z sell (N analysts) | Δ Buy vs 3M: ±X pp
[If broker data:] Broker TP: Avg ₹X | Range ₹Y–₹Z | Upside vs CMP: X%

---
**BUSINESS OVERVIEW** *(Source: concall QXFYXX)*
[2–3 sentences from overall_summary — what the company does, what drove the quarter, management's priorities. If no concall: note "No concall data; based on PPT/news only."]

---
**POSITIVE THEMES** *(Source: concall)*
1. **[theme_name]** — [1 sentence elaboration] *(N evidence points)*
2. **[theme_name]** — [1 sentence] *(N evidence points)*
3. **[theme_name]** — [1 sentence] *(N evidence points)*

---
**RISK FACTORS**
*From concall:*
1. **[theme_name]** — [1 sentence]
2. **[theme_name]** — [1 sentence]
[If broker risk_factors exist:]
*Broker-cited risks:*
- [risk verbatim from broker report]
- [risk verbatim]
[If broker catalysts exist:]
*Broker-cited catalysts:*
- [catalyst verbatim]

---
**BROKER INVESTMENT THESIS** *(Source: broker report)*
[If broker data: 3–4 sentence condensed investment_hypothesis. Cite: "— [Broker Name], [date_of_recommendation], Rating: [rating], TP: ₹[target_price]"]
[If no broker data in index: "No broker coverage in index for this ticker."]

---
**NEWS SUMMARY (past 3 months)**
Coverage: [start_date] to [end_date] | N themes retrieved
Avg Sentiment: +X.XX | -Y.YY | Dominant: [positive/negative/mixed]
Keywords: [theme_name_1], [theme_name_2], [theme_name_3], ...

Top themes by relevance:
1. **[theme_name]** — [1-sentence excerpt from theme_details] *(Pos: X.XX, Neg: Y.YY, Date: YYYY-MM-DD)*
2. **[theme_name]** — [excerpt] *(Pos: X.XX, Neg: Y.YY, Date: YYYY-MM-DD)*
3. **[theme_name]** — [excerpt] *(Pos: X.XX, Neg: Y.YY, Date: YYYY-MM-DD)*

News vs Management: [Aligned / Mildly cautious / Divergent — negative bias / Divergent — positive bias]

---
**ANALYST COMMENTARY**
[5–8 sentences written as a professional sell-side analyst note. Must address ALL dimensions below — skip any dimension only if truly no data exists for it:]

*Business quality:* Is this a structurally strong business? Use ROE trend (FY23→FY24→FY25), FCF generation (FCF/Net Income ratio), ROCE vs D/E trajectory, and operating margin trend (3yr vs latest). Flag if margins are structurally compressing or expanding.

*Growth trajectory:* Is revenue/EPS growth accelerating or decelerating? Compare FY1/FY2 forward estimates vs the 3yr historical CAGR. Cross-reference with management guidance in concall summary. Flag if analyst estimates diverge sharply from management tone.

*Valuation & market positioning:* Interpret Quality %ile, Momentum %ile, Value %ile together. E.g., "high quality but expensive" (high quality, low value percentile), "value trap risk" (cheap + low momentum + low quality), "momentum play" (high momentum + average quality). Flag contradictions.

*Ownership signals:* MF holding count and buy-ratio delta are leading conviction signals. Accumulation (delta_buy > +5pp or MF count rising) = positive signal. Distribution = caution.

*News vs management alignment:* If divergent, state what the market is worried about that management hasn't addressed.

*Broker view:* If coverage exists, cite average TP upside and key thesis point. If no coverage, note this limits price discovery.

*DC angle:* State concisely how material the DC exposure is. If quantified: cite the number. If mentioned: note the opportunity but flag lack of disclosure. If not found: flag as thematic/speculative exposure only.

*Key risk:* The single most important risk (from themes + broker risks).

---
**JUDGMENT**
Whole Business: **[STRONG BUY / BUY / HOLD / WEAK / AVOID]** — [1-line rationale]
DC Conviction: **[A / B / C / D]**
  A = Quantified DC revenue, order book, or capacity with specific numbers
  B = DC specifically discussed in concall/PPT with business context
  C = DC thematic fit but no specific disclosure found in data
  D = Low fit or inferred only; DC angle speculative

Portfolio Tier: **[Tier 1 — High Conviction / Tier 2 — Medium / Tier 3 — Watch / Exclude]**
```

---

## PHASE 5 — Report Sections

After completing all per-stock briefs, produce these five sections.

---

### SECTION 1: Universe Coverage Table

| Ticker | DC Fit | Sector | Concall | PPT | News | Broker | Fundamentals | Quant | ASM/GSM |
|--------|--------|--------|---------|-----|------|--------|--------------|-------|---------|
[One row per ticker. ✓/✗ for each source. Flag ASM/GSM.]

---

### SECTION 2: Per-Stock Briefs

Group by DC Fit tier: **Pure Play → High → Medium → Low**. Use the full Phase 4 template for each stock.

---

### SECTION 3: Composite Ranking Tables

**Whole Business Score** (max 100):
- Quant sub-score (60 pts): `(quality_pct + momentum_pct + value_pct + stg_pct) / 4` scaled to 60. If STG missing, use available factors.
- Qualitative sub-score (40 pts): `(news_positive_score × 10) + (buy_ratio × 20) + (MF_signal × 10)` where MF_signal = 1 if delta_buy > 0.05, 0.5 if flat, 0 if negative.
- Penalty: ASM/GSM → score = 0; D/E FY24 > 2.0 AND ROCE < 10% → -10 pts.

**DC Conviction Score** (max 10):
- DC Fit: Pure Play=4, High=3, Medium=2, Low=1
- DC Data Quality: Quantified=3, Mentioned=2, Not found=0
- Broker coverage of DC thesis: mentioned in investment_hypothesis=1, not mentioned=0
- News DC keywords (data centre / hyperscale / colocation in theme_names): yes=2, no=0

Present two ranked tables side by side, top 20 for each axis.

---

### SECTION 4: Portfolio Recommendation

```
═══════════════════════════════════════════════════════════
DC THEME PORTFOLIO — CONSTRUCTION RECOMMENDATION
═══════════════════════════════════════════════════════════

TIER 1 — HIGH CONVICTION (recommend include, ~8–12 stocks)
[Ticker] | WB Score: X | DC Score: Y | [1-line rationale: why this stock, what confirms the thesis]

TIER 2 — MEDIUM CONVICTION (include with monitoring trigger, ~6–10 stocks)
[Ticker] | WB Score: X | DC Score: Y | [1-line + what to monitor]

TIER 3 — WATCH (interesting but insufficient data or mixed signals)
[Ticker] | Reason: [missing concall / poor quant / broker absent / data too thin]

EXCLUDE
[Ticker] | Reason: [ASM/GSM flag / bottom quality quartile / no data across all sources / weak DC thesis + poor business quality]

═══════════════════════════════════════════════════════════
PORTFOLIO CONSTRUCTION NOTES
- Total recommended Tier 1+2: X stocks
- Sector concentration flags: [any sector with >3 Tier 1 stocks]
- Liquidity flag: [any Tier 1 stock with "low" liquidity grade]
- Data gap flag: [any Tier 1 stock missing a major source]
═══════════════════════════════════════════════════════════
```

---

### SECTION 5: DC-Only Portfolio View

Tickers with DC Assessment **A or B only**, ranked purely on DC Conviction Score.

For each: 1-line on why it makes the DC-only cut, what data would upgrade or downgrade the DC assessment, and whether it makes Tier 1/2 on the whole-business axis as well.

This section is useful for constructing a "pure DC conviction overlay" — e.g., a concentrated 8–10 stock portfolio betting specifically on the data centre build-out theme.

---

## Output Format

Save full report to `scripts/eval/results/dc_theme_portfolio_report.md`.
Append raw tool outputs to `scripts/eval/results/dc_theme_raw.json`.

When all sections complete, print:
```
✓ DC Theme Portfolio Report complete.
  Per-stock briefs: N
  Tier 1: N stocks | Tier 2: N stocks | Watch: N | Exclude: N
  DC-only portfolio: N stocks (Assessment A/B)
  Report: scripts/eval/results/dc_theme_portfolio_report.md
```
