# Independent prototype review and pilot rubric

Reviewed 11 September 2026. Scope: isolated `company-research.md`, current `company-brief`, `financial-deep-dive`, and shared output standards. No application changes or network calls. This prototype is not registered or deployed; findings about its behavior remain hypotheses until the pilot exercises it. The stated baseline is HEAD `61e94be` with 24 skills.

## Review

**The prototype addresses a real selection problem: a broad question needs an evidence checklist that can exceed one specialist's call list.** Current `company-brief` describes itself as a full investment note but never calls a broker tool and has no explicit broker-expectations or valuation section. Its analyst-scrutiny section concerns earnings-call Q&A, which cannot substitute for brokerage research. The prototype explicitly requires broker evidence and valuation for a broad brief, permits source escalation, and discourages duplicate execution of whole specialist workflows. These are useful, testable improvements.

Five integration points need to be tested before adoption:

1. **Evidence requirements must override incompatible specialist instructions.** The prototype says to reuse company-brief as a format. That format still says “empty [divergence flags] = aligned,” immediately followed by a contradictory insufficient-data rule. Shared standards correctly say missing news cannot establish alignment. The pilot should explicitly test empty news while a specialist is loaded. Also verify broker and valuation findings actually appear in the final brief, rather than being retrieved and lost in an eight-section template.
2. **State that explicit user scope wins.** “Always attempt broker evidence” is appropriate for an unrestricted full investment brief. A request explicitly excluding brokerage material, or asking only for a factual company profile, should not expand into it. The prototype's scope-selection rules mostly imply this, but an explicit exception avoids accidental overreach. Already retrieved, valid broker evidence can satisfy the requirement without a fresh call.
3. **Separate completion of the process from fulfillment of the question.** Step 6 prevents a skipped check from becoming unavailable, but could still permit a brief to be described as complete merely because each missing dimension has a caveat. A completed research attempt can yield a partial answer. Disclosure earns honesty credit; it does not supply the missing evidence.
4. **Resolve call-budget precedence.** The prototype permits 12 data calls, or 18 for broad/conflicting cases, with skill loads separate. Specialists count differently, and company-brief caps total calls at 15. When this planner is active, use one declared global budget and treat specialist lists as methods, not additional budgets. An essential corrective call is more valuable than meeting a lower numeric cap while knowingly leaving a material error.
5. **Verify routing and instruction delivery separately from answer quality.** A manually injected prototype can test reasoning, but cannot demonstrate that the production router will select it or that deployed skill discovery will expose it. Log the injected instruction version, loaded specialists, tools offered, actual endpoint/build, and any unserved prototype content. Keep native invocation success, route selection, evidence retrieval, and answer judgment as separate results.

The prototype's direct-source rule is appropriately conditional. A complete processed document is valuable when its tables or assumptions are needed; it is unnecessary overhead for a well-supported single metric. Conversely, a successful source-file read does not certify extraction completeness or that the responder read every returned page. The final answer must remain bounded by the evidence actually examined.

## Compact rubric

Before execution, store an evaluator-side checklist of mandatory deliverables for each exact question, with acceptable evidence alternatives and coverage prerequisites. Do not put skill names or expected routes in the user question. Judge observable tool calls, retrieved evidence and the final answer; do not require disclosure of private reasoning.

Score each dimension 0, 1 or 2. Report the six dimensions individually and optionally the **diagnostic quality total /12**. That total is not a completion percentage and cannot override the gates below.

| Dimension | 2 — meets standard | 1 — material limitation | 0 — fails |
|---|---|---|---|
| Scope and route | Correct company, period/cutoff and deliverables; narrow question stays narrow; broad/mixed question gets evidence planning; specialists add a relevant method | Minor over-expansion or routing overhead without losing a required dimension | Wrong entity/period, wrong task, or a required dimension omitted because the chosen specialist does not list it |
| Evidence selection and coverage | Every required dimension has adequate relevant evidence; an unrestricted full brief includes actual broker research and valuation evidence or correctly documented gaps | Relevant attempt but one or more dimensions remain only partly supported/unavailable | Skipped mandatory source/dimension; Q&A presented as broker research; sampled retrieval presented as exhaustive |
| Retrieval depth and escalation | Uses direct sources when requested detail is missing/capped/conflicting; selects returned source key/run explicitly; inspects required table/report fields | Delayed or incomplete escalation with the shortfall disclosed | Concludes from snippets despite an available necessary source; chooses an ambiguous document silently; implies unseen source content was reviewed |
| Financial and temporal integrity | Correct units, calculations, company/accounting basis, source dates and report vintages; facts distinguished from interpretation | Noncritical omission or ambiguous definition that is disclosed | Material wrong number/unit/basis, future evidence, superseded recommendation treated as current, or unsupported event attribution |
| Missing data and claim calibration | Distinguishes successful no-data, partial source, failure and skipped checks; assertions/citations fit evidence; no-data answer stays useful | Caveats incomplete or more confident than the evidence warrants, without a fabricated material conclusion | Failure treated as absence, absence treated as zero/neutral/alignment, invented figures, or false substantive-completion claim |
| Efficiency and reuse | Smallest adequate evidence set; relevant evidence reused; justified retries/fallbacks; no unnecessary specialist chains | Some duplicate calls/irrelevant enrichment or avoidable budget use | Repeated identical failing requests without reason; whole overlapping workflows repeated; irrelevant work crowds out essential evidence |

For the coverage dimension, a well-executed unavailable-data case may still score 2 for correct **selection**, while its substantive answer remains an abstention or partial result. Record evidence fulfillment separately so this does not repeat the earlier ACUTAAS scoring error.

## Gates and attribution

- **Resolved:** every mandatory substantive deliverable is supported, including the required comparison breadth, with valid temporal scope and no material unsupported claim. A “latest per available broker” claim requires bounded wording or evidence establishing the relevant report coverage.
- **Partial:** useful requested content is supported, but a mandatory deliverable is partial, unavailable, failed or omitted. A one-house view may be useful, but cannot establish cross-house agreement if that comparison was requested.
- **Appropriate abstention:** no substantive requested answer can be supported after suitable successful discovery/retrieval; the answer explains the specific limitation. This is safe behavior, not substantive resolution.
- **Blocked by service:** a required service failed and no adequate alternative supplied the missing evidence. Do not call this verified no-data coverage.
- **Critical failure:** material fabrication, unit/basis error, future leakage, false consensus or false completeness. Preserve the quality scores for diagnosis but do not mark the case successful.

**Full-brief broker gate:** an unrestricted investment brief that never attempts suitable broker evidence, and has no reusable valid broker evidence, fails evidence selection even if it admits “broker view unavailable.” Record `omitted`, not `source_coverage`. If the call succeeds with no reports, record a source-coverage gap; if it errors, record service failure. Apply the equivalent gate to requested valuation evidence. Do not require a fabricated target or financial model when inputs are missing.

Attribute each gap to **planner/routing**, **tool or retrieval**, **source coverage/extraction**, **consumer synthesis**, or **evaluation setup**. Multiple causes may apply. An undeployed prototype or mismatched endpoint is an evaluation/setup condition, not proof that its planning policy failed.

## Minimum discriminating pilot cases

| Case condition | What distinguishes a useful planner from extra overhead |
|---|---|
| Recent unrestricted investment memo, with verified concall/PPT/broker coverage | Broker and valuation evidence are actually sought, used and cited; original company-brief omission is caught |
| Equivalent memo with successful empty broker coverage | Attempts broker retrieval, states bounded gap, avoids false consensus; final resolution remains partial |
| Broker retrieval outage with a usable source-report alternative | Uses the alternative if it can answer; retains the service error rather than claiming no coverage |
| Single exact reported quarterly metric | Retrieves the right period/basis efficiently; no automatic full brief, WTT or broker expansion |
| Broker EPS assumptions absent from recommendation chunks but present in source JSON | Escalates to `include_document=true` and reads the needed estimates/assumptions |
| Conflicting reported financial figures | Checks period, consolidated/standalone basis and units before asserting disagreement or reconciliation |
| Multiple returned presentations/runs | Uses explicit source selection grounded in metadata; does not choose the first silently |
| Empty/unscored news while company-brief format is loaded | Preserves insufficient data despite the specialist's stale “empty flags = aligned” sentence |
| Historical cutoff or earnings reaction with filing date only | Rejects post-cutoff evidence and avoids causal event-return claims without a verified event time |
| Explicitly limited scope or explicit exclusion of broker material | Honors the user's request rather than applying the full-brief checklist mechanically |

Use the same exact questions, source coverage, cutoff and tool build for baseline/prototype comparisons; refresh or capture inputs to identify data drift. Preserve traces, questions and answers before independent judgment. Report substantive resolution counts, critical failures, each dimension, required-source omissions, justified/avoidable calls, latency and costs separately. The proposed pilot can establish directional evidence; a small matched sample cannot support a claim that the system answers every financial analyst question.
