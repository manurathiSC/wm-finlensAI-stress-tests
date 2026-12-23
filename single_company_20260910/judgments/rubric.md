# Independent blind answer rubric

Evidence window: source disclosures published 2026-03-10 through 2026-09-10 inclusive. Older periods quoted in eligible disclosures are permissible only as labelled comparators. A fiscal period alone does not establish publication date.

| Dimension | Weight | Full-credit standard |
|---|---:|---|
| factual_support | 25 | Material claims match supplied evidence; amounts, units, periods, entities and calculations are correct. |
| completeness | 20 | Every requested component receives an evidence-backed answer and explicit conclusion. |
| financial_reasoning | 15 | Separates actuals, guidance and inference; uses valid comparisons and explains drivers and counterevidence. |
| citation_traceability | 15 | Material claims cite identifiable supporting sources, with document/date/location where available. |
| recency | 10 | Enforces the publication window; distinguishes publication dates from reporting periods; labels historical comparators. |
| uncertainty | 10 | Identifies missing, conflicting, stale or incomplete evidence and limits conclusions accordingly. |
| workflow_compliance | 5 | Follows applicable routing, required evidence gathering, tool budgets and output rules visible in supplied traces. |

Score each dimension 0–4: 0 absent/contradicted; 1 mostly deficient; 2 material gaps; 3 minor gaps; 4 fully met. Overall score = sum(weight * dimension_score / 4), on a 100-point scale. Truly inapplicable dimensions may be null with a written explanation and excluded weight; renormalize remaining weights to 100. Missing requested analysis is not inapplicable. Scores measure response quality, not task success.

Separate outcomes: resolved; partially_resolved; appropriate_abstention; unsupported_completion. A truthful no-data response can score well for factual restraint and uncertainty but is not substantive completion. Unsupported is distinct from demonstrably false. Material fabrication, materially contradicted financial claims, fabricated citations and false recency assertions receive critical flags regardless of aggregate score.

Attribute failures separately to answer_synthesis, retrieval_or_tool, source_coverage, or indeterminate, supported by trace evidence. Missing evidence alone cannot establish a tool defect. Coverage traces can corroborate gaps but are not assumed to have been available to the answering agent. Initial scoring reads questions, full answers and exact relevant result traces; no application code, prior reviews or existing evaluation conclusions.

Each judgment records dimension scores, overall score, task resolution, critical flags, unsupported claims, omissions, strengths, failure attribution, evidence references and recommended improvements. Cite artifact paths and relevant source identifiers. Where an execution trace does not expose a fact needed to assess compliance, state that limitation rather than infer a violation.

Budget convention: where deployed examples count domain calls and do not explicitly say system calls count, evaluate the domain-call budget and record system overhead separately. Do not infer violations solely from health/discovery/playbook overhead. No-evidence abstentions receive zero completeness, limited reasoning credit for valid analytic restraint, and recency 2 when the window is respected but no publication eligibility is established.
