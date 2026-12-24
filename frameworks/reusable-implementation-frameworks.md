# Reusable Implementation Frameworks

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

## Project discovery

- Business problem, decision context, and current process
- Intended users and business owner
- Desired capabilities and success criteria
- Data sources, granularity, historical coverage, and freshness
- Important calculations, assumptions, and business definitions
- Security requirements
- Existing analytical foundations and proposed technical ownership
- Validation, testing, production support, and adoption

## Data product definition

The [enterprise governance framework](../strategy/data-governance.md#reusable-governance-artifacts) provides a fuller list of reusable governance records, product contracts and readiness checks.

- Business purpose and consumer audience
- Business owner, technical owner, and support arrangements
- Source dependencies and data granularity
- Business definitions and data contract
- Quality, refresh, and availability requirements
- Security classification, lineage, and documentation
- Change and retirement policies

## KPI definition

- Metric name and business definition
- Business and technical owners
- Calculation and applicable granularity
- Inclusion and exclusion rules
- Time context and dependencies
- Validation approach, known limitations, and change history

## Analytical evidence record

For a material result, record decision, source and grain, definition and assumptions, inclusion/exclusion rules, versioned input and expected result, observed test status/environment, and expected change under an alternate assumption. Identify affected downstream assets and record owner/reviewer and unresolved limitations. See the [analytical defensibility framework](../strategy/analytical-integrity-defensibility.md) and [worked example](../reference-implementations/finance-model/defensibility-case.md).

## Architecture decision record

- Business and technical context
- Decision required and available alternatives
- Selected approach and supporting rationale
- Technical constraints, security, cost, and performance implications
- Known tradeoffs and validation requirements
- Conditions for reevaluation

## Production readiness

- [ ] Business owner, intended users, and expected outcomes identified.
- [ ] Business definitions approved and analytical results reconciled.
- [ ] Security, architecture, dependencies, and performance validated.
- [ ] Appropriate code review, testing, source control, and deployment controls established.
- [ ] Recovery, monitoring, ownership, support, documentation, and adoption arrangements defined.

## Analytical asset lifecycle

Maintain assets from discovery and delivery through ongoing support, controlled enhancement and retirement; revalidate material changes. Keep an inventory of significant analytical assets with their owners, purpose, source and downstream dependencies, security classification, criticality, refresh expectations, certification status, usage, support, lifecycle status, and known limitations.

---

[Return to portfolio](../README.md)
