# Data quality, security and release evidence

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Read-only queries complement metadata rules, review and identity-based acceptance tests. They are not a substitute for authorization or production observability.

## Query suite

- [Model integrity query](model-integrity-tests.dax) checks the synthetic finance fixture's key coverage and date integrity.
- [Freshness observation query](freshness-observation-tests.dax) requires the model-bound RefreshObservation and FactLoad schema in its comments. It separates observed source timestamps, load timestamps and model observations. Chronology anomalies are review signals, including where parallel or incremental refresh could cause legitimate differences; define meaningful source-specific policies.
- [Quality rule specification](../best-practice-rules/model-quality-checklist.md) defines metadata checks, severity, accountable reviewer and exceptions. The starter checks are not a complete executable BPA ruleset.

## Row and object security

A common Import-mode design uses one mapped role and a curated access table with normalized UPN/scope-key pairs. Filter the access map to the current authenticated identity; define a restrictive filter on the secured scope dimension. For example, a dimension role filter may use:

```dax
VAR Identity = LOWER ( TRIM ( USERPRINCIPALNAME () ) )
RETURN
    Identity <> ""
        && CONTAINS (
            AccessMap,
            AccessMap[UPN], Identity,
            AccessMap[ScopeKey], DimScope[ScopeKey]
        )
```

This is an illustrative Import-mode expression, not a universal deployment script. Validate distinct keys, authorized identities and propagation to every relevant fact. No mapped identity must mean no rows; missing keys must not grant unexpected access. Review DirectQuery limitations separately. Restrict access to the mapping itself; hiding a table or column is not authorization. Apply approved object-level security for sensitive detail that should not be exposed at all. Test any summary/detail design with actual identities, including exports, external tools, downstream consumers and inference through totals. Multiple RLS roles are additive; a restrictive role does not subtract access granted by another role. Verify users are in roles that enforce security for their actual service/workspace access. A filter-summary or UDF must not imply broader visibility than the identity possesses.

## Release gates

| Gate | Example evidence |
|---|---|
| Structural | Unique dimension keys, referential integrity, compatible types, complete calendar, documented grains |
| Semantic | Independent reconciliations at detail and subtotal, blank vs zero, window boundaries, unit/currency and ratio behavior |
| Security | Permitted and denied identities, unassigned principal, role combinations, OLS and deployment permissions |
| Operational | Folding, partition coverage, source observation vs evaluation time, expected data availability and failure escalation |
| Experience | Numeric formatting, dynamic selection, field parameter drill paths, accessibility and consistent distribution |

Record model/tool versions, commit, evidence, reviewer, approved exception, rollback and next review. Run the tests in a disposable model first; do not export real authorizations or production inventory into a public repository.

[Microsoft: Power BI row-level security](https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security) · [DAX UDF security considerations](https://learn.microsoft.com/en-us/dax/best-practices/dax-user-defined-functions)
