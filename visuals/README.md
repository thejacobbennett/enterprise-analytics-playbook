# Visual guide

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

This guide highlights architecture, operating models, design patterns and workflows where diagrams clarify relationships, decision points or boundaries. The illustrations are original, generic references; they contain no employer branding, production data, or company metrics. SVGs can be viewed independently, while Mermaid diagrams are maintained as editable Markdown in the corresponding documents.

## Architecture and design illustrations

| Illustration | Related reading |
|---|---|
| [Enterprise analytics overview](playbook-overview.svg) | [Playbook overview](../README.md) |
| [Star schema: single-fact inverted-L](star-schema-hub-spoke.svg) | [Semantic architecture](../architecture/semantic-model-architecture.md#star-schema-layouts) |
| [Multi-fact dimensional model: inverted-L](star-schema-inverted-l.svg) | [Multi-fact model layout](../architecture/semantic-model-architecture.md#inverted-l) |
| [Synthetic finance: two facts, conformed dimensions](finance-lab-schema.svg) | [Finance lab schema](../reference-implementations/finance-model/README.md#schema-contract) |
| [Federated analytics operating model](coe-hub-spoke.svg) | [Center of Excellence](../strategy/center-of-excellence.md#federated-delivery-in-practice) |
| [Data governance operating model](data-governance-operating-model.svg) | [Enterprise data governance](../strategy/data-governance.md#federated-operating-model-and-decision-rights) |
| [Shared report layout blueprint](report-layout-blueprint.svg) | [Report development standard](../engineering-standards/report-development.md#example-shared-report-layout) |

## Workflow and decision diagrams

| Diagram | Read in context |
|---|---|
| Enterprise data flow | [Enterprise data strategy](../strategy/enterprise-data-strategy.md#enterprise-architecture) |
| Technical ownership decision | [Center of Excellence](../strategy/center-of-excellence.md#determining-technical-ownership) |
| Data product onboarding and certification | [Governance operational workflows](../strategy/data-governance.md#product-onboarding-and-certification) |
| Data quality and definition issue resolution | [Governance issue resolution](../strategy/data-governance.md#quality-and-definition-issue-resolution) |
| AI governance readiness gate | [AI governance and readiness](../strategy/data-governance.md#ai-governance-and-readiness) |
| Managed self-service routing | [Managed self-service](../strategy/managed-self-service.md#routing-analytical-requests) |
| Cross-system identity resolution | [Data integration](../architecture/data-integration-modernization.md#master-data-management) |
| Application read/write boundaries | [Analytical application architecture](../architecture/analytical-applications.md#design) |
| Source control and release gates | [Source control](../engineering-standards/source-control-and-release.md#development-flow) |
| Governed AI | [Enterprise AI](../ai-engineering/enterprise-ai-agentic-development.md#governed-ai-architecture) |
| Safe C# automation | [Tabular Editor scripts](../technical-library/tabular-editor-csharp/README.md#usage-principles) |

## Preview: consistent inverted-L dimensional model layout

![Single-fact inverted-L Sales star schema](star-schema-hub-spoke.svg)

![Inverted-L multi-fact model: facts left, business dimensions top, dates bottom](star-schema-inverted-l.svg)

[Return to playbook](../README.md)
