Institutional mutual fund ownership analysis for an NSE stock — which funds hold it, at what weight, and what that implies.

`$ARGUMENTS` = `<TICKER>` (e.g. "DLF"). Required.

---

## Step 0 — Quantitative Ownership Summary (1 call)

```bash
python claudeSupport/call_tool.py get_shareholding_data '{"tickers":["<TICKER>"]}'
```

Extract: mf_shareholding_pct_t (total MF %), mf_shareholding_qoq (QoQ change — key accumulation/distribution signal), dii_shareholding_pct, fii_shareholding_pct, promoter_pledge_pct, mf_sdp_check_all_cap (institutional eligibility flag), ptt_fail, raw_sdp.

Use this to set context: "Aggregate MF% = X%, QoQ +/-Y% — [accumulating/trimming/stable]."

## Step 1 — MF Ownership Lookup (1 call)

```bash
python claudeSupport/call_tool.py get_mf_holdings '{"mode":"by_stock","ticker":"<TICKER>"}'
```

Extract: fund_count, aggregate_weight, top 15 funds by weight (mf_id, fund_name, amc, weight).
Note: aggregate_weight is the sum of all fund weights — not directly comparable across stocks without normalisation, but useful for concentration signal.

## Step 2 — Fund Profile for Top Holders (1 call)

Get sector/risk/expense details for the top AMCs holding the stock:
```bash
python claudeSupport/call_tool.py get_mf_universe '{"name_search":"<FUND_NAME_PARTIAL>"}'
```

Or search by AMC:
```bash
python claudeSupport/call_tool.py get_mf_universe '{"amc":"<AMC_NAME>","sector":"Equity"}'
```

Extract: sector (Equity/Hybrid), risk_classification, benchmark_idx for top holders. Identify if concentrated among active large-cap / mid-cap / sectoral funds or passive index funds.

## Step 3 — AUM Trend for Top 2–3 Holders (1 call per fund, optional)

For the top 2–3 active (non-index) funds by weight:
```bash
python claudeSupport/call_tool.py get_mf_nav '{"mf_id":"<MF_ID>","compute_returns":true}'
```

Extract: AUM trend (latest_aum vs earlier in series). Growing AUM = net inflows = institutional conviction. Shrinking AUM = outflows / redemptions.

---

## Output: Smart Money Analysis

```
## Smart Money: <TICKER> | <as_of>

### MF Ownership Summary
- Total MF%: <mf_shareholding_pct_t>% | QoQ: <mf_shareholding_qoq>% → [Accumulating / Trimming / Stable]
- DII: <dii_shareholding_pct>% | FII: <fii_shareholding_pct>% | Promoter pledge: <promoter_pledge_pct>%
- Institutional eligibility: MF-SDP <pass/fail> | PTT <tradeable/restricted>
- Funds holding (by_stock): <fund_count> | Aggregate weight: <aggregate_weight>%
- Top holders:

| Rank | Fund | AMC | Weight | Type |
|------|------|-----|--------|------|
| 1    | ...  | ... | X.XX%  | Equity / Sectoral |
| 2    | ...  |     |        |                   |
...

### Holder Concentration
[Observe pattern — index funds vs active, sectoral vs diversified, large-cap vs mid-cap focused]
- "Predominantly held by <sector/style> funds — suggests [interpretation]"
- "Top holder <fund> has X% weight — high conviction position" / "broad distribution suggests passive index exposure"

[If AUM trend checked:]
### Conviction Signals
- <Fund1>: AUM ₹X Cr | 1M change [+/-X%] → [Accumulating / Trimming / Stable]
- <Fund2>: AUM ₹X Cr | ...

### Smart Money Verdict
[2–3 sentences. Examples:]
- "HDFC Bank is held by 4,000+ funds with high concentration in active large-cap and Banking sector funds, consistent with its blue-chip status. No clear accumulation signal — broad index exposure dominates."
- "DLF shows concentrated ownership among real-estate sectoral and flexi-cap active funds. AUM growth in top 3 holders suggests active managers are adding, not trimming."
- "IREDA's MF ownership is thin (few active large-cap funds hold it) — ownership dominated by thematic/sectoral PSU funds, indicating limited mainstream institutional conviction."
```

**Rules:**
- fund_count alone is not a conviction signal — large caps are held by 4,000+ funds by default
- Focus on: top 10 holder concentration, presence of high-conviction active funds vs passive index, AUM trend in active holders
- Max 7 tool calls total (1 shareholding_data + 1 by_stock + 1–2 universe lookups + up to 3 NAV calls)
- Index fund heavy ownership (benchmark_idx matches NIFTY 50/100/500) = passive, not active conviction
