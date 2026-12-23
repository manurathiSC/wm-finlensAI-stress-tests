---
name: credibility-audit
description: WTT delivery scorecard, behavioral patterns, and cross-referenced credibility assessment.
---

WTT delivery scorecard, behavioral patterns, and cross-referenced credibility assessment.

`$ARGUMENTS` = `<TICKER> [<FY>]` (e.g. "DLF FY26"). Ticker required, FY optional.

---

## Phase 1 — Full Context Load (2 calls)

Load ALL data without top_k limits to ensure no commitments are missed.

```bash
python claudeSupport/call_tool.py get_raw_document '{"ticker":"<TICKER>","quarter":"<LATEST_QUARTER>","fy":"<LATEST_FY>","source":"concall"}'
python claudeSupport/call_tool.py get_credibility_data '{"ticker":"<TICKER>","fy":"<FY>","content":["scorecard","patterns","narrative","commitments"],"top_k":50}'
```

If FY not specified, omit "fy" param to get all-time data.

**From Phase 1 data, identify (no tool call — reasoning only):**
- Named entities with commitments: projects (e.g. "Dahlias"), segments (e.g. "DCCDL"), initiatives
- Specific financial claims to verify (e.g. "Gross Debt Zero achieved")
- content_tag values from WTT results (e.g. "Debt Reduction", "New Launches", "Capital Expenditure")
- Top 2-3 missed commitments by deviation_assessment severity

## Phase 2 — Cross-Reference Key Entities (1-3 calls, dynamic)

For each key claim or entity found in Phase 1:

If financial claim (e.g. "Gross Debt Zero"):
```bash
python claudeSupport/call_tool.py get_presentation_data '{"query":"<FINANCIAL_CLAIM>","ticker":"<TICKER>","slide_type":"financial_data"}'
```

If named entity found (e.g. "Dahlias"):
```bash
python claudeSupport/call_tool.py get_presentation_data '{"query":"<ENTITY> financial metrics status","ticker":"<TICKER>","slide_type":"financial_data"}'
```
NOTE: Use semantic query, not `headings` filter. The `headings` field stores the full string (e.g., "Projects Summary [as on 31.12.2025] > All figures in Rs crore") and uses exact equality match. Semantic query on entity name reliably finds the entity in PPT table data.

For WTT topic filter on specific category:
```bash
python claudeSupport/call_tool.py get_credibility_data '{"query":"<SPECIFIC_COMMITMENT>","ticker":"<TICKER>","content":["commitments"],"content_tag":"<TAG>"}'
```

## Output: Credibility Scorecard

```
## Management Quality: <TICKER> | <FY or "All-Time">

**Verdict:** delivery_rate X.XX across N commitments
[HIGH ≥0.70 | MEDIUM 0.50-0.69 | LOW <0.50]

### Delivery Scorecard

**Met (N):**
[For each top met commitment:]
- <planned_action verbatim> → deviation_assessment verbatim [QnFYxx]

**Missed (N):**
[For each missed commitment — MOST CRITICAL SECTION:]
- <planned_action verbatim> → deviation_assessment verbatim [QnFYxx]
[Rank by severity: explicit misses > scope narrowing > metric-free updates]

### Behavioral Patterns
[Pattern Name | consistency_score X.XX | RED FLAG if >0.7]
Key patterns to call out: "Timeline Softening", "Metric Free Update", "Scope Narrowing",
"Approval Gating", "Topic Avoidance", "Quantified Progress"

### Cross-Referenced Evidence
[For each entity from Phase 2 cross-referencing:]
- Claim: "<management claim from concall>" [Concall]
- PPT Data: "<exact number from PPT slide/table>" [PPT page N]
- WTT Assessment: "<deviation_assessment verbatim>"
- Verdict: confirmed / contradicted / partially delivered

### Key Misses Deep Dive
[For top 2 missed commitments: full deviation_assessment verbatim]
[Do NOT summarise — quote exactly]

### Credibility Verdict
[3-4 sentences, quantified:]
"<TICKER> management has a delivery_rate of X.XX across N commitments.
The [behavioral pattern] pattern (consistency_score X.XX) suggests [implication].
The most significant miss is [commitment] — [deviation_assessment excerpt].
Overall assessment: [High/Medium/Low credibility] with [key concern]."

Caveats: [WTT FY coverage, sample size, quarter gaps]
```

**Rules:**
- deviation_assessment is the PRIMARY signal — always cite verbatim, never paraphrase
- consistency_score > 0.7 = RED FLAG — explicitly flag
- Cross-reference PPT data against management claims — flag contradictions
- headings= filter on get_presentation_data for entity-specific PPT slides (exact match)
- Max 8 tool calls total
