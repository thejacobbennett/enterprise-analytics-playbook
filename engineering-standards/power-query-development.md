# Power Query and source preparation

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Use transformation logic at the most appropriate reusable layer. Persist commonly used business transformations upstream when multiple consumers require exactly the same interpretation. Use Power Query for source-specific shaping and model preparation.

## Procedure

1. Document source, connector, credentials ownership, refresh and gateway requirements; never commit secrets or connection endpoints from production.
2. Establish expected field names and type contract. Profile sample and representative historical data; inspect nulls, duplicates, key changes and invalid values.
3. Apply projection, filtering and transformations early where folding is supported; inspect folding rather than assuming every connector or step folds.
4. Use named parameters for environment-specific endpoints and date boundaries. Validate incremental refresh predicates and time-zone semantics.
5. Preserve source business keys and stable reconciliation fields. Do not collapse records with distinct business meaning merely to deduplicate.
6. Separate reusable functions from model-specific invocations. Provide explicit input types, descriptions and behavior for unknown or invalid data. Avoid locale-dependent parsing without specifying culture.
7. Confirm output grain, data types, row counts and reconciliation. Capture UTC refresh/source timestamps as distinct metadata and do not imply that model refresh time means every upstream source is fresh.

## Reuse patterns

- Calendar dimension with explicit fiscal attributes and localized labels.
- Stable field-name normalization with a collision check rather than silent renaming.
- Schema contract validation with actionable missing-column errors.
- Source refresh metadata sourced from pipeline evidence; a model refresh timestamp is a different observation.
- Standard typed staging query and connection parameters.

See [Power Query examples](../technical-library/power-query-m/README.md) and [query folding guidance](https://learn.microsoft.com/en-us/power-query/power-query-folding).


[Return to portfolio](../README.md)
