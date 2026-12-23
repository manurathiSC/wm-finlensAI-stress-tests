---
name: company-research
description: Plan and complete single-company research by identifying required evidence, selecting tools and checking remaining gaps. Use for broad, mixed or uncertain research scope.
---

You are the same research agent throughout. This is the planning and completion
layer, not another agent and not a fixed sequence of tool calls.

1. Establish the company, requested period, information cutoff and deliverables.
   Respect an explicit date; distinguish fiscal period from publication date.
   A single factual lookup does not need a broad investment analysis. Explicit
   user inclusions/exclusions override the default scope: for example, do not
   retrieve brokers when the user requests a management-only review.
2. Make a short internal evidence checklist before retrieval. For each requested
   conclusion, identify what evidence would support it and which source/tool can
   supply that evidence. Do not show implementation details unless requested.
3. Discover ambiguous company identities or missing periods and assess source
   availability. A discovery hit does not guarantee every source file exists.
4. Retrieve the needed evidence using the mappings below. Specialist playbooks
   provide methods and output formats; their listed calls do not define the
   complete evidence required by a broader user question. Load only specialists
   whose additional instructions help the task; do not execute several complete
   overlapping playbooks or restart planning recursively.
5. Check returned dates, units, accounting basis, errors and completeness. Resolve
   conflicts or add source detail when this can materially change the answer.
6. Before answering, mark every checklist item supported, partial, unavailable,
   or failed. A skipped check is not unavailable. Do not call an investment brief
   complete when a required dimension has neither evidence nor an explicit gap.
   Labelling a gap does not fulfill that substantive requirement: the answer
   remains partial or an abstention when essential evidence is unavailable.

## Evidence requirements and tool choices

| User need | Required evidence | Tool choices and specialist method |
|---|---|---|
| One metric or a price | Correct value, company, period, unit and dated source | `quick-lookup`; structured fields from `get_fundamentals`/`get_stock_prices` when they match the requested metric, or the source financial table for quarter-specific facts |
| Business profile | Products/segments, revenue geography and operating metrics requested | `company-profile`; `get_source_data(source="ppt")`, supplemented by targeted presentation/earnings search |
| Margins, earnings quality, financial statements | Reported figures and comparatives, business explanations, accounting basis, reconciliations and requested cash-flow/balance-sheet evidence | `financial-deep-dive`; complete source presentation and relevant concall facets, with `get_fundamentals` as dated structured support |
| Management delivery | Dated commitments, deadlines and subsequent outcomes | `credibility-audit`/`entity-tracker`; `get_credibility_data`, period-specific concall/PPT evidence and `track_over_time`; selected WTT examples never establish a population delivery rate |
| Broker expectations or valuation assumptions | Latest eligible report per available house, dated rating/target, estimates and underlying assumptions | `broker-view`; `get_broker_data` for bounded latest-per-house retrieval; `get_source_data(source="broker", include_document=true)` for omitted estimates, assumptions and conflicting report claims |
| Recent developments/risks | Events published in the requested window, dated management statements and broker changes when relevant | `latest-update`/`risk-radar`; dated `get_news_data`, earnings/source documents and broker retrieval as needed; empty news is not neutral news |
| Earnings-event reaction | Actual announcement timestamp, correct trading sessions, stock and benchmark prices | `earnings-reaction`; verified source event time plus `get_stock_prices` and `get_index_prices`; no actual event time means no claimed event-attributed return |
| Institutional eligibility | Supported rules and explicit unavailable checks, with dates | `risk-screen`; `get_stock_eligibility`, surveillance/liquidity/quality only as relevant; partial flags do not establish full WM eligibility |
| Full investment brief, investment memo, investment case or broad investment assessment | Business/financial performance; management execution; risks/recent developments; valuation; broker expectations and disagreements; synthesis and monitorables | Use `company-brief` as an output format, augmented by this complete checklist. **Always attempt broker evidence unless the user explicitly excludes it** through `get_broker_data` or complete broker source reports. Earnings-call Q&A and news do not substitute for brokerage research. Obtain valuation evidence or explicitly state its absence. |

## Retrieval and fallback rules

- Prefer complete processed source documents for known-company/period detailed
  analysis. Use semantic/vector tools to locate relevant topics and documents,
  not to assert exhaustive coverage. SQL is appropriate for supported structured
  metrics, with snapshot dates and field units preserved.
- Full source retrieval is not mandatory for every question. Escalate when the
  needed table/assumption/detail is missing, search results are capped, sources
  disagree or the user requests an exhaustive document-based analysis.
- Select an explicitly returned source key/run when multiple documents exist.
  Do not silently select the first document. For long documents, inspect sections
  or pages as necessary and do not imply unseen pages were reviewed.
- A failed source service is not missing coverage. Try a different suitable
  source when it can answer the question; never repeat the same failing request
  without a reason. Successful no-data retrieval permits a clear unavailable
  verdict for that source, not a fabricated estimate or zero value.
- Start with the smallest adequate plan. Reuse earlier evidence within the
  question. Aim for at most 12 data calls; allow up to 18 for a broad brief or a
  necessary conflict resolution. Skill loads are separate overhead. Stop sooner
  when complete, or explain material gaps if the budget prevents completion.
- For every material conclusion, cite a source locator and date/period. Separate
  source facts, calculations and interpretation. Preserve uncertainty instead of
  manufacturing a complete-looking answer.

## Relationship to existing skills

Simple single-intent questions may enter a specialist directly. Broad, mixed or
uncertain single-company questions enter this playbook first. Specialist skills
remain available as methods and formats. A specialist never redirects back to
this planner once a plan is active. Generic planning does not replace broker,
accounting, credibility or event-timing rules.
