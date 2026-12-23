"""Synchronize current playbooks with the corrected tool contracts."""
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
skills=ROOT/'backend/app/mcp_server/skills'
for path in skills.glob('*.md'):
    text=path.read_text(encoding='utf-8')
    for old,new in {
        'Bucket 4/4 (95th pct)':'Bucket 5/5 (95th pct)',
        'Bucket 3/4 (78th pct)':'Bucket 4/5 (78th pct)',
        'X/4':'X/5','<n>/4':'<n>/5','B<N>/4':'B<N>/5',
        'mf_shareholding_qoq':'mf_shareholding_pct_abs_change',
        'promoter_pledge_pct':'promoter_pledged_shareholding_pct_t',
        'delivery_rate X.XX':'delivery_rate unavailable (selected examples)',
        'delivery_rate: X.XX':'delivery_rate: unavailable (selected examples)',
        'delivery_rate 0.68':'consistency_score 6/10',
        'different delivery rates':'different documented delivery outcomes',
        'delivery_rate desc':'qualitative evidence (no numerical delivery-rate ranking)',
    }.items():text=text.replace(old,new)
    text=re.sub(r'\bdii_shareholding_pct\b','dii_shareholding_pct_t',text)
    text=re.sub(r'\bfii_shareholding_pct\b','fii_shareholding_pct_t',text)
    text=text.replace('<mf_shareholding_pct_abs_change>%','<mf_shareholding_pct_abs_change> percentage points')
    text=text.replace(', ptt_fail, raw_sdp',', raw_sdp (PTT is unavailable)')
    text=text.replace(', ptt_fail. Add', '. PTT is unavailable. Add')
    # A risk rule needs commitment evidence, never a threshold over selected examples.
    text=re.sub(r'delivery_rate\s*<\s*0\.\d+', 'documented missed or delayed commitments', text)
    text=text.replace('management delivery < 0.6','documented missed or delayed commitments')
    path.write_text(text,encoding='utf-8')

def edit(name,old,new):
    path=skills/(name+'.md');text=path.read_text(encoding='utf-8')
    if old not in text:raise RuntimeError(f'Missing expected text in {name}: {old[:65]}')
    path.write_text(text.replace(old,new),encoding='utf-8')

edit('_output_standards', '- **Quantify.**', '''- **Use the available evidence contract.** `delivery_rate` is currently null because
  met/missed lists contain selected examples. Never compute or rank by their ratio;
  label example counts as examples and cite individual commitments and assessments.
- **Preserve units and dates.** `get_fundamentals` monetary fields are raw INR;
  divide by 10,000,000 for crore. EPS is INR/share and must not use that conversion.
  Use returned `field_units`, source dates and accounting-basis caveats. Ownership
  changes are percentage points, not fund flows.
- **Unavailable checks remain unavailable.** Partial MF/SDP eligibility cannot
  establish complete WM investability. Missing news cannot establish alignment.
- **Read source status.** `get_source_data` reads processed JSON/text, not original
  PDFs. Check `status`, `source_complete` and per-file `availability`; resolve
  multiple files/runs explicitly and never treat failed retrieval as no coverage.
- **Quantify.**''')

edit('credibility-audit', '''**Read the scorecard exactly as it is reported.** `total_tracked` is every
commitment on record; `met_count` + `missed_count` is only the subset that has
been assessed. `delivery_rate` is `null` whenever retrieval was capped or nothing
was assessed — in that case say so and quote `delivery_rate_basis`. Never divide
the two counts yourself, and never present zero coverage as zero delivery.''', '''**Read the scorecard exactly as it is reported.** `total_tracked` counts indexed
action records (possibly capped and not a deduplicated promise ledger).
`met_count` and `missed_count` count selected editorial examples, not the assessed
population. `delivery_rate` is null even when every example was retrieved. Quote
`delivery_rate_basis`; never compute the ratio or raise top_k to infer a rate.''')
edit('credibility-audit', '''**Verdict:** delivery_rate unavailable (selected examples) — N_met met of N_assessed assessed, out of
total_tracked commitments on record
[HIGH ≥0.70 | MEDIUM 0.50-0.69 | LOW <0.50]''', '''**Verdict:** Population delivery rate unavailable; give an evidence-based
assessment of dated promises, subsequent outcomes and consistency scores.
Indexed action records: total_tracked [state if a floor]. Selected examples:
N_met met / N_missed missed. These are not a population denominator.''')
edit('credibility-audit','**Met (N):**','**Selected met examples (N):**')
edit('credibility-audit','**Missed (N):**','**Selected missed examples (N):**')
edit('credibility-audit','"<TICKER> management has a delivery_rate of X.XX across N commitments.',
     '"A population delivery rate is unavailable. The dated commitment evidence shows [outcomes].')

edit('company-brief','[delivery_rate unavailable (selected examples) — N_met of N_assessed assessed, out of total_tracked on record — High ≥0.70 / Medium 0.50-0.69 / Low <0.50]',
     '[Population delivery rate unavailable. Show selected met/missed examples and dated assessments; do not assign a rate-based rating.]')
edit('company-brief','[Management P_ratio vs news avg_positive]',
     '[Management positive_ratio/negative_ratio versus news scores in comparison_window; report insufficient_data when either side lacks evidence.]')

edit('narrative-divergence','management_tone (label, P_ratio, N_ratio)',
     'management_tone (label, positive_ratio, negative_ratio, action_mix), comparison_window, as_of')
edit('narrative-divergence','P_ratio: X.XX (planning/forward) | N_ratio: X.XX (neutral/factual)',
     'Positive sentiment: X.XX | Negative sentiment: X.XX\nAction mix E/P/N: executed/planned/neutral; these are not sentiment scores.')
edit('narrative-divergence','ALIGNED / PARTIALLY ALIGNED / DIVERGENT',
     'ALIGNED / PARTIALLY ALIGNED / DIVERGENT / INSUFFICIENT DATA')
edit('narrative-divergence','<bullish / cautious / neutral>','<bullish / cautious / balanced / unknown>')
edit('narrative-divergence','[If empty: "No divergence detected — management and market are aligned"]',
     '[Follow overall_signal. If insufficient_data, quote the reason; empty flags alone never prove alignment.]')
edit('narrative-divergence','Read: trajectory (improving/deteriorating/stable), count, date_range.',
     'Use the comparison_window from Step 1 for follow-up news date_from/date_to. Read trajectory, count and date_range; preserve missing-data caveats. If the question specifies an as-of or six-month window, pass those dates explicitly to Step 1 too.')

edit('risk-screen','Extract: ptt_fail, mf_sdp_check_all_cap, promoter_pledge_flag, roe_bottom_10_perc_flag, sdp_fail_flag, fail_comments. Any flag = 0 → flag as ineligible for that criterion.',
     'Extract mf_sdp_check_all_cap, mf_sdp_check_smallcap, sdp_fail_flag, raw_sdp, promoter_pledged_shareholding_pct_t, quality_bucket and their dates. Supported flags: 1=pass, 0=fail, null=unknown/not applicable. Read eligibility_complete and unavailable_checks. PTT, pledge-percentile and ROE-decile checks are unavailable: report full WM eligibility as undetermined even when every supported check passes.')
edit('risk-screen','🟢 Bucket 3 | 🟢 All pass','🟢 Bucket 4/5 | Incomplete checks')
edit('risk-screen','- quality bucket ≤ 2 → RED (combined with other flags, elevates overall risk)',
     '- quality bucket ≤ 2 alone → AMBER; corroborating adverse evidence can elevate risk to RED')
edit('quant-profile','MF-SDP <pass/fail> | PTT <tradeable/restricted>',
     'MF-SDP <pass/fail/unknown> | PTT unavailable; full eligibility undetermined')

edit('broker-view','''  the **latest report per broker** — `superseded` lists the older notes that were
  excluded. Quote the consensus as returned; never re-average the `brokers` array,
  which still contains every vintage.''', '''  the **latest eligible retrieved report per named broker** — `superseded` lists
  older retrieved notes. Check coverage, candidate limits, as_of and errors.
  Quote consensus as returned; the displayed `brokers` array is latest-per-house
  and may be display-limited, so never re-average it as the complete consensus.''')
edit('broker-view','This bypasses vector retrieval, so nothing is dropped by a top_k cap.',
     'This bypasses vector top_k limits. Check per-file availability and company matching. Set include_document=true for complete processed report JSON when estimates or tables are needed.')
edit('broker-view','- Always compute avg TP and upside range -- don\'t just list individual TPs',
     '- Report TP statistics only for available, comparable reports. Compute current upside only with a separately retrieved dated price; otherwise mark it unavailable.')
edit('broker-view','From this: delivery_rate. Cross-check:',
     'From this: selected examples and patterns; population delivery_rate is unavailable. Cross-check:')
edit('peer-comparison','| WTT delivery_rate | X.XX (N commitments) | X.XX (N commitments) |',
     '| WTT evidence | Selected examples; population rate unavailable | Selected examples; population rate unavailable |')

edit('adaptive-sector-report','[Sorted by qualitative evidence (no numerical delivery-rate ranking)ending. Include only tickers with WTT data. Note separately which tickers have no WTT coverage.]',
     '[Compare dated commitment evidence without a numerical delivery-rate ranking. Note missing WTT coverage separately.]')
edit('adaptive-sector-report','Cross-sector note: if delivery_rate diverges significantly from broker consensus rating, flag explicitly (e.g., "TICKER has delivery_rate 0.45 but 4/5 brokers have Buy — credibility risk embedded in buy thesis").',
     'Cross-sector note: identify specific missed commitments that a broker Buy thesis still assumes will be delivered; do not compare a fabricated population rate with broker ratings.')
edit('adaptive-sector-report','mf_sdp_check_all_cap=0 or promoter_pledge_flag=0',
     'mf_sdp_check_all_cap=0; explicitly mark unavailable pledge-percentile/PTT checks')
edit('sector-report','- Credibility ranking is sorted by qualitative evidence (no numerical delivery-rate ranking)ending — always quantify',
     '- Population delivery-rate ranking is unavailable. Compare dated outcomes and consistency scores with source-coverage caveats.')

edit('company-profile','Note which quarters have PPT data. If no PPT listed, skip Step 2–3 and go to the fallback in Step 3.',
     'Discovery lists concall runs and does not establish PPT coverage. Attempt get_source_data(source="ppt") for the requested quarter; inspect status. Only use the fallback after establishing that the requested presentation is unavailable.')
edit('company-profile','get_presentation_data {"query":"product portfolio business segments revenue breakdown geography mix","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>"}',
     'get_source_data {"source":"ppt","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>"}')

edit('financial-deep-dive','get_source_data {"source":"broker","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>"}',
     'get_source_data {"source":"broker","ticker":"<TICKER>","quarter":"<QUARTER>","fy":"<FY>","include_document":true}')
edit('financial-deep-dive','If PPT is not available (`get_source_data` returns `"No PPT found"`), fall back to',
     'If PPT status is not_available, fall back to the concall files below. If status is ambiguous, select an available source_key; if partial/error, disclose the retrieval failure and inspect available files. The fallback uses')

path=skills/'earnings-reaction.md';text=path.read_text(encoding='utf-8')
start=text.index('The event is the **results announcement**')
end=text.index('\n---',start)
text=text[:start]+'''The event is the **results announcement**, with timestamp and source verified
from the filing or dated document evidence. `broadcast_date` may be a later call
or transcript filing and is not sufficient to establish the results event.
If the announcement date cannot be verified, state that an earnings-reaction
answer is unavailable. Offer a separately labelled price-context window around
the known broadcast date; never present that as reaction to the results.

For a verified announcement, T is the first session able to react: an after-close
announcement moves T to the next trading session. If timing is unknown, disclose
the ambiguity instead of assuming a same-day reaction. Request a wider calendar
range and select T-2 through T+5 using actual trading rows for stock and benchmark.
Missing observations are data gaps, not permission to shift the event silently.
''' +text[end:]
text=text.replace('**Broadcast date:** YYYY-MM-DD','**Verified announcement timestamp and source:** <timestamp/source>\n**First reacting session T:** YYYY-MM-DD')
text=text.replace('- Max 3 tool calls','- Up to 5 tool calls, including verification of the announcement evidence')
text=text.replace('- If stock data is missing for T (exchange holiday or data gap), use T+1 as the reaction day and note it',
                  '- Derive T from announcement timing and the exchange calendar; disclose data gaps without relabelling a later filing as the event')
path.write_text(text,encoding='utf-8')
print('Updated playbook contracts and shared output rules.')
