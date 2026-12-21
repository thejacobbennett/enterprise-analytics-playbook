# Governed AI-assisted development workflow

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Use AI to accelerate discovery, explanation, implementation, test generation and documentation. Do not treat generated expressions or architecture recommendations as verified business definitions. Human developers remain accountable for correctness, security and deployment.

## Suggested workflow

```mermaid
flowchart TD
    A["Approved minimized context"] --> B["Agent proposes plan and assumptions"]
    B --> C{"Human approves scope?"}
    C -->|Clarify| B
    C -->|Yes| D["Generate scoped patch and tests"]
    D --> E["Human diff review and engine validation"]
    E --> F{"Business and security checks passed?"}
    F -->|No| D
    F -->|Yes| G["Authorize release through normal controls"]
    G --> H["Monitor and record limitations"]
```

1. Provide a minimized, approved context package: desired business outcome, authorized schema contract, conventions and constraints. Use synthetic data in public examples; do not upload sensitive metadata or credentials to unapproved services.
2. Ask for a plan, dependencies, assumptions and proposed changes before implementation. Require clarification for unknown accounting, security or business logic.
3. Generate scoped code, preferably reviewed in source control. Request test cases covering edge conditions and a migration/rollback path. For agent tools, grant least-privilege scoped access; prevent unreviewed production writes.
4. Review exact code diffs, DAX filter context, relationship and security changes. Run static checks and actual engine tests in a controlled development environment. Compare independently calculated expected results.
5. Have domain experts approve business definitions; preserve human-authored adjudication. Capture sources and limitations in metadata or changelog. Ensure deployment approval and monitor outcomes.

A safe metadata-enrichment use case is drafting descriptions from approved schema and expressions. Review them against official definitions and save by stable table/object name; avoid overwriting reviewed metadata. Use separate restricted technical metadata for expression details. Do not assume fluent generated descriptions are correct.

## Example agent instruction

> Read only the provided synthetic contract. Identify every assumption. Suggest a minimal patch and targeted tests. Do not create or modify credentials, roles, workspaces, production resources, or source data. No deploy or save until a human approves an engine-validated diff. Report uncertainty and unsatisfied prerequisites.


[Return to portfolio](../README.md)
