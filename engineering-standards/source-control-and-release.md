# Source control, automated validation and release procedures

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

PBIP is a project structure; TMDL represents the semantic model and PBIR represents report artifacts. Treat metadata, source code, documentation and test queries as maintainable engineering assets. Prefer text-based diff and review; exclude caches, private data, credentials and generated diagnostics. Confirm current format and product support before editing.

## Development flow

```mermaid
flowchart TD
    A["Versioned baseline"] --> B["Feature branch / isolated development"]
    B --> C["Review TMDL or PBIR diff"]
    C --> D["Static checks and development engine tests"]
    D --> E{"Technical and business review"}
    E -->|Revise| B
    E -->|Approved| F["Test deployment and security / UAT"]
    F --> G{"Release gate passed?"}
    G -->|No| B
    G -->|Yes| H["Authorized production deployment"]
    H --> I["Verify freshness, monitor and record version"]
    I -->|Incident requiring recovery| J["Approved rollback / recovery"]
```

A merge alone is not a production deployment. Environment bindings, security, test outcomes and authorization remain explicit gates.

1. Start from a versioned baseline. Create a scoped branch and identify the business requirement, model/report dependencies and acceptance checks.
2. Work against an isolated development copy with synthetic or authorized data. For metadata automation, run dry-run and review the exact objects targeted. Preserve stable identifiers; avoid replacing an existing model wholesale merely to add a shared component.
3. Inspect TMDL/PBIR changes. Ensure file structure, relationships, labels, expression dependencies, object references and formats remain valid. Check secrets and private identifiers.
4. Run local checks: structured file parse, link checks, naming/metadata rules, DAX invariant tests and model opening in the supported engine. Where available run BPA and targeted automated query reconciliation. Static checks do not establish engine correctness.
5. Review with another technical contributor and relevant business owner. Validate exact deployment scope, source/environment bindings, credentials, role assignments and upstream refresh dependencies.
6. Deploy to test, execute engine tests and authorized-user acceptance, then release to production using supported deployment services or approved XMLA tools. Recheck data freshness and monitor. Record version, changes, known issues and recovery path.

## Library lifecycle

Treat UDFs and C# automation as components: stable interface, semantic version policy, model compatibility, dependency list, expected test results, non-destructive updates and approved breaking change migration. Shared functions replicated across models do not automatically receive updates. Use a manifest and tested installation process; do not overwrite unrelated functions. Assign an owner, review cadence, changelog and model adoption inventory.

## Deployment guardrails

A source-control merge is not itself an engine deployment. Separate build, static validation, security review and production authorization. Keep environment-specific settings outside general code; require environment-approved identities with only the privileges needed. Backup/recover definitions and data per asset requirements. Verify rollback does not inadvertently replay destructive operations or restore outdated security.

References: [TMDL view](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tmdl-view), [PBIR project format](https://learn.microsoft.com/en-us/power-bi/developer/embedded/projects-enhanced-report-format).


[Return to portfolio](../README.md)
