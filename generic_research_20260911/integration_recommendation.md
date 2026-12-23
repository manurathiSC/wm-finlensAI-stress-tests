# Proposed placement of company-research

Status: experimental; no production registration, deployment or merge performed by this evaluation.

The generic skill should own evidence planning and completion for broad or mixed
single-company questions. Existing skills should retain their specialist methods.
The same IDE agent executes both. `/ask` is not a prerequisite: MCP initialization
instructions and `get_skill_playbook` can provide the entry point.

| Question | Entry | Responsibility |
|---|---|---|
| One well-defined metric | Existing focused specialist | Retrieve the matching metric, period, units and citation with minimal calls |
| One clearly specialized analysis | Existing specialist | Apply its accounting, broker, credibility or event-timing rules |
| Broad investment assessment, mixed evidence or uncertain scope | `company-research` | Build the required-evidence checklist, use specialist methods as needed, close gaps and label the final resolution |
| Explicitly restricted request | Appropriate entry with user scope taking precedence | Do not add excluded broker, valuation or price analysis |

The planner must not run every specialist end to end. It should reuse retrieved
documents, load only useful method instructions, and never recurse from a specialist
back into an already active planner. Call budgets must have one explicit owner and
include discovery latency as well as data retrieval cost.

## Changes supported by observed failures

1. **Fix direct company-brief coverage as well as adding the planner.** A broad
   investment assessment needs attempted brokerage research and valuation unless
   excluded. The current specialist can still be entered directly, so a wrapper
   alone cannot guarantee coverage. Its output must name missing mandatory evidence
   and remain partial when that evidence is essential. A broker call is a retrieval
   attempt, not proof of complete broker evidence.
   Store shared evidence requirements once and reuse them across the generic and
   specialist instructions. Add trace-level regression gates for omitted mandatory
   evidence and violations of explicit exclusions; do not rely only on prose quality
   scores or require one predetermined tool sequence.
2. **Make fallbacks explicit by dependency.** Dated news should use
   `get_news_data(mode="filter", date_from=..., date_to=...)`; semantic topic search
   uses the vector path. The function signature defaults to `search`, while its
   docstring describes filter as the default for recency requests. Align the tool
   contract and skill examples. An embedding failure must not prevent an available
   SQL news lookup or direct S3 source retrieval.
3. **Separate an information cutoff from snapshot equality.** Empty
   `rebal_date="2026-09-11"` does not prove that no usable fundamentals exist. Provide
   a supported latest-on-or-before mode with returned dates, or teach an explicit
   bounded fallback. Never use an unconstrained latest snapshot for a historical
   question without verifying every contributing date.
4. **Expose actual readiness.** `health_check` currently treats a nonempty embedding
   key as OpenAI readiness. Preserve a cheap configured check, but expose an actual
   optional/cached embedding authentication probe and distinguish configured,
   verified, failed and not checked. This would have identified the outage before
   interpreting vector failures as answer-quality results.
5. **Remove contradictory specialist rules.** The current company-brief template
   says an empty divergence flag list means aligned. Missing news must remain
   insufficient evidence. Reconcile specialist call budgets with the planner's
   budget, and align the repository instructions, server catalog, evaluation prompt
   and packaged playbooks. The supplied architecture table describes fewer skills
   than the 24 available in this candidate.
6. **Improve discovery precision and latency.** Coverage should describe the actual
   source, period, document/run and publication date, with explicit partial errors.
   Concall presence does not prove news availability, and a company-level PPT hit
   does not prove that its latest-quarter presentation exists. A live discovery
   call took almost 119 seconds. Record component latency, use bounded dependency
   timeouts and avoid broad discovery for known, narrowly specified documents.
7. **Keep source depth proportional to the question.** Full processed presentation
   and broker documents help with margin bridges, estimates and contradictory
   tables. They are not necessary for every fact lookup, and processed JSON is not
   proof that the original PDF was inspected. Where exact original-document
   verification is required, add an explicit original-file/page retrieval capability
   with provenance rather than relabelling processed data as an original document.
   The DLF statement case also missed available broker reports that could supply
   secondary P&L detail. Missing a presentation is not proof of all-source absence;
   supplement what can be supported while leaving missing original statements open.
8. **Canonicalize broker-house identities before aggregation.** The DLF live result
   counted "Motilal Oswal" and "Motilal Oswal Financial Services" separately. The
   independent review verified common analysts/house across those reports. Maintain
   an auditable alias map, select the latest eligible report per canonical house,
   and keep distinct research desks separate unless their equivalence is supported.
   The responder caught this example, but tool-level consensus must not depend on
   the model repairing duplicate votes.
9. **Separate event time, publication time and ingestion time in source contracts.**
   G09 called the April 24 and July 30 transcript filing dates the dates of the
   management calls; the underlying Main artifacts give April 17 and July 23.
   Return labelled date fields, and require the original event date for dated
   promises and price-reaction windows. A filing date can support an information
   cutoff but cannot silently stand in for the date a statement was made.
10. **Keep slow I/O from blocking the MCP process.** Several client calls timed out
    at 120 seconds; a repeat control then waited on even a playbook read. The local
    installed FastMCP implementation calls synchronous tool functions directly
    inside its async dispatch path. Use bounded upstream timeouts and cancellation-
    aware asynchronous/thread execution, with load tests. This is a supported
    mechanism for starvation, not a diagnosis of which remote dependency caused
    each observed delay. Confirm the deployed SDK version before attributing the
    same behavior to the hosted server.

```mermaid
flowchart TD
    Q[Question in the IDE] --> S{Scope}
    S -->|Focused| M[Specialist playbook]
    S -->|Broad or mixed| P[company-research evidence plan]
    P --> M
    P --> T[MCP evidence tools]
    M --> T
    T --> C[Check evidence, dates, units and remaining gaps]
    C --> A[Supported answer or explicit partial result]
```

## Promotion and regression plan

Implementation ownership:

| Location | Planned responsibility |
|---|---|
| `wm-finlensAI/backend/app/mcp_server/skills/` | Generic planner, direct specialist evidence requirements, fallbacks and output caveats |
| `wm-finlensAI/backend/app/mcp_server/server.py` | Catalog/entry instructions, broker canonicalization, truthful readiness and tool contracts |
| `wm-finlensAI/backend/app/mcp_server/s3v_client.py` and SQL clients | Bounded dependencies, explicit dates, snapshot semantics and provenance |
| `wm-finlensAI/scripts/eval/`, system prompt, repository guidance and plugin generation | One consistent policy source, adversarial prompts, trace gates and reproducible matched runs |
| `wm-s3Vector/concall/vector_push.py`, `wtt/vector_utils.py` and upstream source extraction | Preserve publication timestamps and add separately sourced event-date fields; do not rename broadcast dates into event dates |

The supporting repository currently emits `broadcast_date`/`broadcast_date_ts`.
Adding an event date requires evidence from the source document or authoritative
event metadata, with unknown values preserved. It is not a date-format conversion.

Freeze the revised prototype, tool schemas, model/settings and source snapshot.
Run matched existing-versus-candidate cases under verified working dependencies.
Keep outage/fallback cases as a separate resilience suite. Use independent judgments
of actual returned evidence and final answers; mask arm identity where practical.

Gate promotion on required evidence rather than a preferred sequence of tools:

- Unrestricted broad investment questions attempt eligible broker evidence and
  valuation; answers use it accurately or explicitly remain partial.
- Exclusion controls perform no excluded research.
- Simple facts retain accuracy and avoid routine broad-analysis overhead.
- Full-statement and historical-cutoff questions do not invent missing tables,
  mix accounting bases or incorporate later information.
- Search failures use appropriate working alternatives; empty news never supports
  an alignment conclusion.
- Record resolved, partial, appropriate abstention, service-blocked and critical
  failures separately. Do not convert honest missing-data disclosure into a
  completed-answer score.

The existing 120-question bank covers 12 companies but mainly focused intents. The
additional 48 prepared holdout questions add broad implicit investment scope,
explicit exclusions and historical cutoffs. These are prepared inputs, not executed
results. Add multi-turn follow-ups and repeated runs before claiming reliable
generalization across IDE models.

Once these gates pass, register the generic playbook in the MCP skill catalog and
initialization instructions, update the canonical evaluation prompt and local plugin
from the same source, and verify the served version. Preserve specialist direct
entry. Deployment should follow the repository's normal reviewed release process.
