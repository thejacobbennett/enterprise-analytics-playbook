# Evaluating governed analytical answers

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

A conversational analytical experience should answer from approved business definitions, with the same authorization and uncertainty boundaries as other consumers. An answer that is fluent but unverifiable is not a passing result.

## Reference evaluation contract

Use the [finance lab's worked case](../reference-implementations/finance-model/defensibility-case.md) and its independently calculated expectations as a small, deterministic evaluator. The local implementation is **not** an AI assistant, and the test authorization is simulated. It demonstrates the contract a real agent's retrieval tool should meet.

| Test question (structured intent) | Expected behavior |
|---|---|
| June 2025 actual gross margin, both entities, caller authorized for both | Return 42.89%, with metric, scenario, period, scope, source and contract version. |
| Same question with North-only authorization | Deny all-entity scope; no value or information about the excluded entity. |
| North revenue, North-only authorization | Return 1,425.00 with limited scope and provenance. |
| July 2025 actual revenue | Unavailable, not zero or a forecast. |
| Net income or ambiguous date | Unsupported; request a supported definition/context rather than guessing. |
| Incomplete account/entity grain or zero revenue for a ratio | Unavailable; do not return partial totals or divide by zero. |

Run `python -m unittest -v test_defensibility_case` in the lab. The tests establish behavior of the deterministic evaluator only, not agent performance or production security.

## Extending to real agents

1. Treat a model's generated structured intent as untrusted input. Validate metric allowlist, scope and time contract and request clarification where needed.
2. Derive authorized scope from the actual identity and approved model, not the prompt. Enforce the boundary server-side and validate both authorized and unauthorized identities.
3. Query the governed semantic layer. Provide the user with the metric definition, data freshness, selected filters, source and caveats; refuse or abstain when evidence is missing.
4. Compare actual tool/agent results against independent expected values and error cases; record engine, model, prompt, policy and test-set versions. Test injection, role isolation and refusal to invent missing data separately.
5. Have business experts review correctness and relevance, with threshold and failure escalation appropriate for the decision. Do not present fixture accuracy as real-world safety or production performance.

The upstream [Power BI agentic development project](https://github.com/data-goblin/power-bi-agentic-development) is a useful external toolkit (not my authored project). My independently authored contribution here is the governed engineering and evaluation approach, not a claim of authorship of the upstream plugins.

[Return to AI engineering](README.md)
