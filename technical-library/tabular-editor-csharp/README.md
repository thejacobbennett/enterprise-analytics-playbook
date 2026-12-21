# Tabular Editor C# automation library

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Each `.cs` is an independent advanced script intended for Tabular Editor 2/3 with the TOM Wrapper scripting API. Check version and permission first; the files are source examples, not compiled or engine-tested in this environment. Read-only scripts output locally; mutation scripts default to `apply = false` and do not save or deploy. Use a disposable model, review the exact output, set `apply = true` only when approved, rerun, inspect diff, validate and save manually. Keep backups/version control. Explicit selection or configured names avoids hardcoded business models.

| Script | Purpose and scope |
|---|---|
| [01-model-inventory.cs](01-model-inventory.cs) | Read-only inventory of table, column, measure and metadata completeness; does not print expressions |
| [02-audit-metadata.cs](02-audit-metadata.cs) | Read-only missing descriptions, formatting and visible key candidates; does not label all matches violations |
| [03-selected-key-hygiene.cs](03-selected-key-hygiene.cs) | Selected columns only; hide and disable implicit summarization after human classification |
| [04-selected-format.cs](04-selected-format.cs) | Selected measures or date-only columns; exact configured format; no type inference by name |
| [05-date-sort-map.cs](05-date-sort-map.cs) | Configurable same-table sort-by pairs; skips missing/existing different mappings; validate unique mapping in engine |
| [06-import-descriptions.cs](06-import-descriptions.cs) | Explicit table/object/type mapping from reviewed TSV; validates full batch before edits; preserves existing descriptions by default |
| [07-generate-variance-measures.cs](07-generate-variance-measures.cs) | Curated measure pair scaffolding; skip collisions; no deletion; independent of UDF version |
| [08-documentation-installer.cs](08-documentation-installer.cs) | Add a narrow metadata calculated table only if absent; explicit authorization; never delete/recreate |
| [09-emit-field-parameter.cs](09-emit-field-parameter.cs) | Read-only supported three-value DAX rows for selected fields; no direct metadata patch |
| [10-mdx-candidates.cs](10-mdx-candidates.cs) | Read-only hidden column candidates for a separate approved performance review; no automatic disabling |

## Usage principles

```mermaid
flowchart TD
    A["Select compatible disposable model and script"] --> B{"Read-only or mutation?"}
    B -->|Read-only| C["Run diagnostics locally"]
    B -->|Mutation| D["Run with apply = false"]
    D --> E["Review exact proposed object changes"]
    E --> F{"Approved and backed up?"}
    F -->|No| G["Stop or revise configuration"]
    F -->|Yes| H["Set apply = true and rerun"]
    H --> I["Inspect diff and engine validate"]
    I --> J{"Validation passed?"}
    J -->|No| G
    J -->|Yes| K["Save manually, commit and use release process"]
```

This is a safe execution pattern, not an automated deployment system; scripts do not save or deploy on your behalf.

Selection is an explicit choice, not proof a change is appropriate. Review report/Excel/semantic dependency impacts. On changes to relationships, security, partitions, hidden status, sort and names, thoroughly validate the actual model. A model can have downstream consumers not visible to the script. Preserve actual business descriptions; never use unrestricted generated text as approved business metadata. Diagnostics may contain confidential object names; keep them local and approved.

References: [Tabular Editor scripting API](https://docs.tabulareditor.com/en/api/index.html), [C# scripts](https://docs.tabulareditor.com/en/features/csharp-scripts.html), [column properties](https://docs.tabulareditor.com/en/references/object-properties/columns.html).
