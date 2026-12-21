# Semantic model documentation toolkit

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Generate reusable developer/admin inventories while providing a curated business-facing dictionary. Do not indiscriminately publish underlying expressions, connection strings, roles, hidden objects, or confidential definitions. Hiding a calculated documentation table does not secure it. Treat self-documentation as data with an audience and owner.

## Included components

| Component | Location |
|---|---|
| Metadata queries | [INFO.VIEW queries](../../technical-library/dax-queries/README.md) |
| Metadata auditor | [Tabular Editor scripts](../../technical-library/tabular-editor-csharp/README.md) |
| Narrow catalog installer | [08-documentation-installer.cs](../../technical-library/tabular-editor-csharp/08-documentation-installer.cs) |
| Reviewed descriptions worksheet format | [example TSV](../../technical-library/tabular-editor-csharp/reviewed-descriptions.example.tsv) |
| Field exploration | [09-emit-field-parameter.cs](../../technical-library/tabular-editor-csharp/09-emit-field-parameter.cs) |

## Implementation procedure

1. In a disposable model, run INFO.VIEW inventory queries with appropriate permissions. Inventory tables, columns, measures and relationships. INFO.VIEW supports self-documenting calculated tables in compatible environments; use the model's supported functions and permissions.
2. Determine which descriptions are approved for general authors, which need contextual review, and which must remain restricted. Project only reviewed business metadata into a consumer-facing dictionary. Avoid storing sensitive expressions or schema names in an audience that should not see them.
3. Export reviewed descriptions using a table-qualified mapping. Use a text-safe TSV or stronger structured format; review proposed changes with domain experts. Do not flatten multi-line expressions through spreadsheet string substitution. Run the dry-run description import and preserve existing reviewed descriptions.
4. If audience and model compatibility permit, install the narrow catalog without replacing existing calculated tables. Review migration manually if upgrading. Save model and validate calculated table refresh and actual access; keep technical inventories in a separate restricted model or export if needed.
5. Build a simple documentation report with searchable measure names, purpose, home table, approved business definition, model owner and data freshness observation. For technical users add relationships, cardinality, storage mode, object metadata and diagnostics in a restricted experience. Use stable keys for joins and check duplicates.
6. For dynamic field exploration, create a native Power BI field parameter in the model and inspect the supported three-element DAX tuples. Use the read-only generator for approved fields; paste reviewed expression. Do not add unsupported extra columns or delete/rebuild an existing parameter with consumer dependencies.
7. Run a second installation dry-run, test with representative consumer identity, and record bundle version/compatibility. Verify catalog does not leak prohibited metadata or alter existing report calculations.

## Validation status

This is a portable implementation guide and starter scripts, not a deployed dashboard. The flagship project can later ship a synthetic PBIP report demonstrating data dictionary, relationship visibility and dynamic exploration after actual Power BI testing.

Reference: [INFO functions](https://learn.microsoft.com/en-us/dax/info-functions-dax), [Field Parameters](https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-field-parameters).
