# Enterprise Analytics Playbook

<img src="site/brand/bulldog-mark.png" alt="Bulldog Analytics" width="88" align="right">

*Enterprise strategy, architecture and analytics engineering*

**Jacob Bennett** · [Bulldog Analytics](https://bulldog-analytics.com/) · [GitHub profile](https://github.com/thejacobbennett)

**[Open the live playbook](https://thejacobbennett.github.io/enterprise-analytics-playbook/)** — Browse the chapters, search the library, and explore diagrams in a dedicated reading experience.

A professional strategy, engineering standards and reusable technical resource library for trusted enterprise analytics, scalable semantic models, business autonomy and governed AI.

My approach is grounded in experience across finance, business operations, analytics engineering, development, platform administration and technical leadership. I believe organizations should centralize capabilities that benefit from enterprise scale while distributing development where business proximity and demonstrated technical expertise create greater value.

![Enterprise analytics from data foundations through governed semantics to decision experiences](visuals/playbook-overview.svg)

## Analytical integrity and defensibility

How do we know the numbers are trustworthy? My [analytical defensibility framework](strategy/analytical-integrity-defensibility.md) connects purpose, provenance, assumptions, scope, validation and sensitivity. Explore the [worked reproducible finance case](reference-implementations/finance-model/defensibility-case.md) and [current portfolio roadmap](reference-implementations/project-roadmap.md) for practical evidence and clear limitations.

## Explore the playbook

| Area | What you will find |
|---|---|
| [Strategy and leadership](strategy/README.md) | Operating philosophy, enterprise data strategy, data governance, centers of excellence, self-service and execution readiness |
| [Architecture](architecture/README.md) | Semantic architecture, cross-system integration, master data and analytical applications |
| [Engineering standards](engineering-standards/README.md) | Development standards, model quality, DAX, reporting, governance, DevOps and operational procedures |
| [Technical library](technical-library/README.md) | DAX patterns, UDFs, C# automation, Power Query, SQL, TMDL and validation examples |
| [AI engineering](ai-engineering/README.md) | Governed AI, semantic context and responsible agentic development |
| [Reference implementations](reference-implementations/README.md) | Synthetic finance model, worked case, documentation toolkit and current portfolio roadmap |
| [Implementation frameworks](frameworks/README.md) | Reusable discovery, readiness, data-product and portfolio templates |

## Start here

- **Analytics leaders:** [Analytics philosophy](strategy/analytics-philosophy.md), [Enterprise data governance](strategy/data-governance.md), [Center of excellence](strategy/center-of-excellence.md), [Managed self-service](strategy/managed-self-service.md).
- **Technical architects:** [Semantic model architecture](architecture/semantic-model-architecture.md), [Semantic model development](engineering-standards/semantic-model-development.md), [Development operations](engineering-standards/product-development-devops.md).
- **Developers:** [DAX library](technical-library/dax-patterns/README.md), [DAX UDFs](technical-library/dax-udfs/README.md), [Tabular Editor automation](technical-library/tabular-editor-csharp/README.md), [Synthetic finance lab](reference-implementations/finance-model/README.md).

## How to use the technical assets

Start with the synthetic finance lab, then run read-only diagnostics and small query tests before using any mutation scripts. Some technologies are version-dependent. The repository includes source-level examples and expected results; it is not a claim that all snippets have been executed against Power BI/Fabric. See [validation and scope](VALIDATION.md).

All examples use synthetic or generic business scenarios. This is an independent professional reference, not a description of any employer's systems, performance, or proprietary business rules. Technical examples require adaptation and approval before use in production. This is my independent professional reference. Product and tool references are included for technical context and do not imply affiliation or endorsement. No open-source license is granted at this time; third-party reference materials retain their own attribution and terms.
