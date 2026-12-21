# Reusable library component contract

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

For each proposed reusable asset, capture:

- Name, category, version, owner, review date and support scope.
- Purpose and sample business question; state what it deliberately does not do.
- Required platform, model compatibility level, tool edition and storage mode constraints.
- Inputs (type, grain, units, sign convention, valid values, blank semantics); outputs and side effects.
- Required dependencies: dimensions, columns, relationships, other functions or measures.
- Filter/context behavior, total behavior, boundary conditions and security implications.
- Reference implementation, synthetic inputs, independently computed expected outputs and engine test steps.
- Deployment method: read-only, query-local, install, migration or destructive operation. Dry-run default for mutations; release with review, backup, and rollback.
- Version and deprecation policy, compatibility changes and migration instructions.

A source-level example is not a production-certified component. Advance from draft to engine-validated to reviewed to released only with evidence. Never label a component as production-ready based on code inspection alone.


[Return to portfolio](../README.md)
