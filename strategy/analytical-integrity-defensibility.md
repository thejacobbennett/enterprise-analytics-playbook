# Analytical Integrity & Defensibility

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

The value of an analytical product is not its complexity. It is the quality of the decisions it supports and the confidence people can place in its results. Defensibility is a practical engineering and business discipline, not a claim of perfect data.

## Six questions every analytical product should answer

| Question | Required evidence (scaled to the risk of the decision) |
|---|---|
| **Purpose — What decision are we supporting?** | Business question, intended consumers, owner, measure of success and decision consequences. |
| **Provenance — Where did the data come from?** | Named source, authoritative owner, grain, refresh/cutoff, transformations, conformed keys and lineage to the published metric. Distinguish original observations, derived data, synthetic data and recorded query results. |
| **Assumptions — What interpretations did we make?** | Approved definition, formula, units, sign policy, fiscal calendar, scenario, exchange-rate policy, handling of nulls and zero denominators, and material business rules. |
| **Scope — What did we include or exclude?** | Entity, date, category and security scope; non-covered populations; missing/late data; adjustments, outliers or eliminations; reason for each exclusion. Never silently equate missing observations with zero. |
| **Validation — Can someone reproduce and independently verify it?** | Versioned input snapshot or generator, executable calculation, independent expected results, subtotal and edge-case checks, actual test status and limitations. A screenshot or successful build is not proof of numerical correctness. |
| **Sensitivity — What changes if an assumption changes?** | Preserved baseline, changed assumption and rationale, recalculated results and percentage-point/absolute impact, affected downstream products and tests, explicit uncertainty. |

## Apply this across the lifecycle

- **Discovery:** agree on the business question, scope, owner and definition with functional experts before encoding logic. Record disagreements and the chosen rule.
- **Data engineering:** preserve source records and timestamps; test keys, grains, transformations, missing members and reconciliation. Make data lineage and freshness readily available.
- **Semantic modeling:** centralize approved reusable metric definitions; document relationship paths, time and scenario logic, security and filters. Validate against independent totals, not another report using the same measure.
- **Reporting:** expose source, definition, units, selected context and limitations where people consume a number. Show when a result is not available; do not replace it with invented figures.
- **Planning:** freeze the baseline, make assumptions explicit and versioned, reconcile overrides and allocations, preserve the audit trail, and show impact when assumptions change.
- **AI and self-service:** provide the same approved semantics and authorized data scope. Evaluate accuracy, provenance, missing data and abstention; never allow a generated answer to silently invent or bypass authorization.
- **Release and support:** record the commit/input version, runtime, tests, meaning of pass/fail, reviewer and approved exceptions. Repeat regression tests when a definition changes; identify dependent products before release.

## Evidence, not decoration

Different types of evidence establish different things:

| Evidence | What it establishes | Does not establish |
|---|---|---|
| Source review and documentation | Intent and documented design | Correct engine execution |
| Independent arithmetic over committed fixture | Expected numerical results for the fixture | Production reconciliation, actual BI engine or RLS |
| Automated unit and integration tests | Specific contracts in tested environment | Universal correctness |
| Engine reconciliation and role tests | Results and authorization for the actual model and identities tested | Unobserved scenarios or future releases |
| Business review | Fit with the approved decision and interpretation | A substitute for technical tests |

Record the exact scope. Mark unexecuted tests as pending. If the result is not reproducible, state why (for example, data access, licensing, an unavailable engine or recorded demo results) and what is available instead.

## Minimum evidence for a significant metric

Use the [KPI definition and production readiness templates](../frameworks/reusable-implementation-frameworks.md) and the [semantic model development standard](../engineering-standards/semantic-model-development.md). Store the contract alongside its calculation and tested examples. A reviewer should be able to follow a link from the report to the definition, inputs, assumptions, tests and version.

## Worked implementation

The [gross margin case study](../reference-implementations/finance-model/defensibility-case.md) starts with a deterministic invented ledger. It traces revenue and cost through independently checked arithmetic, demonstrates how scope and percentage assumptions change the result, and shows a small governed answer contract that rejects unsupported or unauthorized questions.

The [portfolio project alignment](../frameworks/portfolio-project-alignment.md) maps these principles to the public applications and distinguishes built demonstrations from proposed integrations.

[Return to portfolio](../README.md)
