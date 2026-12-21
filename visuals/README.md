# Visual guide

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Use this guide to explore the architecture, operating model, design patterns, and engineering procedures visually. The illustrations are original, generic references; they contain no employer branding, production data, or company metrics. SVGs can be viewed independently, while Mermaid diagrams are maintained as editable Markdown in the corresponding documents.

## Architecture and design illustrations

| Illustration | Related reading |
|---|---|
| [Enterprise analytics overview](playbook-overview.svg) | [Playbook overview](../README.md) |
| [Star schema: hub-and-spoke](star-schema-hub-spoke.svg) | [Semantic architecture](../architecture/semantic-model-architecture.md#star-schema-layouts) |
| [Multi-fact dimensional model: inverted-L](star-schema-inverted-l.svg) | [Alternate model layouts](../architecture/semantic-model-architecture.md#inverted-l) |
| [Synthetic finance: two facts, conformed dimensions](finance-lab-schema.svg) | [Finance lab schema](../reference-implementations/finance-model/README.md#schema-contract) |
| [Federated analytics operating model](coe-hub-spoke.svg) | [Center of Excellence](../strategy/center-of-excellence.md#federated-delivery-in-practice) |
| [Data governance operating model](data-governance-operating-model.svg) | [Enterprise data governance](../strategy/data-governance.md#federated-operating-model-and-decision-rights) |
| [Shared report layout blueprint](report-layout-blueprint.svg) | [Report development standard](../engineering-standards/report-development.md#example-shared-report-layout) |

## Workflow and decision diagrams

| Diagram | Read in context |
|---|---|
| Analytics value cycle | [Enterprise analytics philosophy](../strategy/analytics-philosophy.md#the-enterprise-analytics-value-cycle) |
| Enterprise data flow | [Enterprise data strategy](../strategy/enterprise-data-strategy.md#enterprise-architecture) |
| Technical ownership decision | [Center of Excellence](../strategy/center-of-excellence.md#determining-technical-ownership) |
| Data product onboarding and certification | [Governance operational workflows](../strategy/data-governance.md#product-onboarding-and-certification) |
| Data quality and definition issue resolution | [Governance issue resolution](../strategy/data-governance.md#quality-and-definition-issue-resolution) |
| AI governance readiness gate | [AI governance and readiness](../strategy/data-governance.md#ai-governance-and-readiness) |
| Managed self-service routing | [Managed self-service](../strategy/managed-self-service.md#routing-analytical-requests) |
| Directional maturity progression | [Organizational maturity](../strategy/organizational-maturity.md#directional-maturity-model) |
| Reference implementation gate | [Implementation readiness](../strategy/implementation-readiness.md#reference-implementation-strategy) |
| Cross-system identity resolution | [Data integration](../architecture/data-integration-modernization.md#master-data-management) |
| Application read/write boundaries | [Analytical application architecture](../architecture/analytical-applications.md#design) |
| Finance measure layers | [Financial semantic architecture](../architecture/financial-semantic-architecture.md#measure-architecture) |
| Semantic model workflow | [Model development standard](../engineering-standards/semantic-model-development.md#model-design-procedure) |
| Measure dependency graph and reuse decisions | [DAX development](../engineering-standards/dax-development.md) |
| Analytics product lifecycle | [Product development and DevOps](../engineering-standards/product-development-devops.md#development-lifecycle) |
| Source control and release gates | [Source control](../engineering-standards/source-control-and-release.md#development-flow) |
| Governed AI | [Enterprise AI](../ai-engineering/enterprise-ai-agentic-development.md#governed-ai-architecture) |
| Human-reviewed agentic engineering | [AI-assisted workflow](../ai-engineering/governed-engineering-workflow.md#suggested-workflow) |
| UDF library contracts and validation | [DAX UDFs](../technical-library/dax-udfs/README.md#architecture-and-portability) |
| Safe C# automation | [Tabular Editor scripts](../technical-library/tabular-editor-csharp/README.md#usage-principles) |
| Analytical asset lifecycle | [Implementation frameworks](../frameworks/reusable-implementation-frameworks.md#analytical-asset-lifecycle) |

## Preview: two approaches to dimensional model layout

![Hub-and-spoke Sales star schema](star-schema-hub-spoke.svg)

![Inverted-L multi-fact model: facts left, business dimensions top, dates bottom](star-schema-inverted-l.svg)

[Return to playbook](../README.md)
