---
name: entity-tracker
description: Track a specific named entity (project, product, segment, initiative) across all data sources and quarters.
---

Track a specific named entity (project, product, segment, initiative) across all data sources and quarters.

`$ARGUMENTS` = `"<ENTITY_NAME>" <TICKER>` (e.g. '"Dahlias" DLF'). Both required.

---

## Phase 1 — Discovery (1 call)

Find which sources have data on this entity.

```bash
python claudeSupport/call_tool.py search_across_sources '{"query":"<ENTITY_NAME>","ticker":"<TICKER>"}'
```

Read `sources_with_results` before proceeding. Only call tools for sources that returned results.

## Phase 2 — Full Timeline (2 calls)

```bash
python claudeSupport/call_tool.py track_over_time '{"query":"<ENTITY_NAME>","ticker":"<TICKER>","quarters_back":6,"sources":["concall","wtt","ppt"]}'
python claudeSupport/call_tool.py get_credibility_data '{"query":"<ENTITY_NAME>","ticker":"<TICKER>","content":["commitments"],"top_k":30}'
```

From track_over_time: by_quarter timeline (oldest first), trajectory label, persistence_signals.
From get_credibility_data verify mode: deviation_assessment for entity-specific commitments.

## Phase 3 — PPT Cross-Reference (1-2 calls, only if ppt in sources_with_results)

```bash
python claudeSupport/call_tool.py get_presentation_data '{"query":"<ENTITY_NAME> financial metrics revenue","ticker":"<TICKER>","slide_type":"financial_data"}'
python claudeSupport/call_tool.py get_raw_document '{"ticker":"<TICKER>","quarter":"<LATEST_Q>","fy":"<LATEST_FY>","source":"ppt","section":"tables"}'
```

Use **semantic query** (not `headings` filter) for entity cross-referencing in PPT. The `headings` field stores the full heading string (e.g., "Projects Summary [as on 31.12.2025] > All figures in Rs crore") and uses EXACT match — you need to know the exact string. Semantic query on entity name works reliably (e.g., "Dahlias" returns page 15 Projects Summary table).
`get_raw_document` with section="tables" gives ALL financial tables including exact numbers (no top_k limit).

## Output: Entity Timeline Narrative

```
## Entity Deep Dive: <ENTITY_NAME> (<TICKER>)

**Coverage:** Q[X]FY[XX] – Q[X]FY[XX]
Concall: N quarters | PPT: Y quarters | WTT: W commitments tracked | News: Z themes

**Trajectory:** escalating / stable / resolving / new

### Timeline (oldest → newest)

**[QnFYxx]:**
Management: "[key quote from concall]" [source: doc_type]
Plan: "[specific forward commitment]"
PPT data: [exact metrics if available, e.g. "Revenue: ₹X cr (PPT page N)"]
WTT: [deviation_assessment if tracked]

[Repeat per quarter]

### Commitment Track Record

**Commitments Made:**
- [QnFYxx]: "[planned_action verbatim]"

**Delivery Assessment:**
- [planned_action] → [deviation_assessment verbatim]
[Flag: "RERA metrics unverified" / "PPT claim vs WTT missed" contradictions]

### PPT Financial Data
[Only if ppt_data > 0]
[Exact metrics from slides — page reference, heading, table values]
[These are ground truth — prioritize over concall narrative]

### Guidance Evolution
[Was guidance escalated (ambitious → more ambitious)?]
[Was it maintained (consistent targets)?]
[Was it quietly dropped (no mention after QnFYxx)?]
[Was scope narrowed (large project → pilot)?]

### Synthesis
[3-4 sentences quantified:]
"<ENTITY_NAME> has been tracked across N quarters. Management has [escalated/maintained/narrowed]
their guidance from [initial claim] to [current claim]. PPT data [confirms/contradicts] this narrative.
The primary credibility concern is [specific deviation_assessment excerpt]."

Caveats: [low-score results flagged, PPT data gaps, coverage period]
```

**Rules:**
- PPT metrics are GROUND TRUTH — prefer over concall narrative for financial claims
- Recurring entity mentions without quantified progress = "Metric Free Update" red flag
- deviation_assessment is primary credibility signal — cite verbatim
- headings= filter gives exact PPT section match (not semantic)
- Max 8 tool calls total
