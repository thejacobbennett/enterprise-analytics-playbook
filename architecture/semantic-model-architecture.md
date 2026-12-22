# Analytics Engineering & Semantic Architecture

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

## The role of analytics engineering

Analytics engineering bridges enterprise data integration and business-facing analytical experiences. Its purpose is to transform technically available data into understandable, reusable, governed analytical capabilities.

| Discipline | Primary focus |
|---|---|
| Data engineering | Extraction, integration, transformation, storage and orchestration |
| Analytics engineering | Dimensional structures, semantic models, metrics and business context |
| Analytics development | Reporting, applications, planning and user experience |
| Data science and AI | Predictive analytics, intelligent systems and automated decision support |

These disciplines should collaborate closely, particularly around dimensional design, business definitions, data quality, and validation.

## The semantic layer

The semantic layer establishes how an organization's data is interpreted, aggregated, secured, and consumed.

**Integrated enterprise data → Governed semantic layer → Reports, Excel, applications, and AI agents.**

Relationships, measures, KPIs, hierarchies, metadata, security, and financial and operational business logic establish context for multiple consumption experiences through appropriate supported integrations.

Without an established semantic strategy, each report, application, spreadsheet, or AI consumer may independently recreate important business logic.

## Domain-based analytical architecture

Reusable analytical models should generally be organized around business domains and subject areas rather than individual reports. Examples include finance, sales and commercial performance, purchasing, accounts receivable, accounts payable, inventory, operations, supply chain, and human resources.

Shared dimensions, reference data, and business definitions should establish consistency across related models where appropriate. The objective is a coherent analytical ecosystem, not necessarily a single physical model containing every aspect of the organization.

## Semantic modeling standards

| Practice | Purpose |
|---|---|
| Clearly defined fact-table granularity | Prevent incorrect aggregation and analytical interpretation |
| Appropriate dimensional structures, including star schemas where suitable | Improve usability, reliability and maintainability |
| Predictable relationship behavior | Establish consistent analytical filtering |
| Explicit reusable measures | Reduce duplicated business calculations |
| Meaningful field names and descriptions | Improve business accessibility |
| Documented hierarchies | Support appropriate drilldown and aggregation |
| Standardized time intelligence | Establish consistent period-based analysis |
| Hidden technical fields | Reduce unnecessary complexity for consumers |
| Security implementation | Enforce authorized analytical access |
| Performance optimization | Maintain efficient analytical experiences |
| Metadata engineering | Improve documentation, automation and AI readiness |

Source-system and functional experts must explain how transactions are generated, record grain, underlying business processes, configurations, exceptions, historical changes, and financial and operational implications.

### Star schema layouts

A star schema is a logical modeling pattern: a fact table at a documented grain, related to dimensions with unique keys. Several facts can share conformed dimensions as appropriate (a collection of related stars). The following diagrams use the same inverted-L layout for single-fact and multi-fact models. PK denotes a unique dimension key; corresponding fact keys define the relationships. Both examples prefer one-to-many, single-direction filters from dimensions to facts. Visual organization does not change DAX filter behavior.

#### Single-fact inverted-L

![Single-fact inverted-L Sales star schema with business dimensions above and Date below](../visuals/star-schema-hub-spoke.svg)

Each relationship follows a horizontal run from the fact's right edge and a vertical run to the applicable dimension's inward-facing edge.

#### Inverted-L

![Inverted-L multi-fact dimensional model with facts stacked along the left, business dimensions across the top, and date dimensions across the bottom](../visuals/star-schema-inverted-l.svg)

The standard layout for all semantic-model diagrams is an inverted-L arrangement: **facts down the left, business dimensions across the top, and date dimensions across the bottom.** Keep shared dimensions aligned, order tables by analytical relevance, and route relationships with distinct horizontal and vertical segments and right-angle elbows into the applicable fact without joining facts directly. Show cardinality and filter direction, and dash inactive relationships. The separated date row makes time-filtering paths and role-specific date relationships easier to locate during model review.

In this generic example, Sales, Purchase Receipts and Inventory Snapshot have distinct grains. Product and Location are conformed dimensions shared by all three facts; Customer filters Sales, and Supplier filters Purchase Receipts. Order Date, Receipt Date and Snapshot Date are separate role-specific calendar dimensions. That separation is illustrative: a shared conformed date table may be preferable for cross-fact reporting where the intended filter context is consistent, or multiple roles can be implemented through appropriate active/inactive relationships. Choose date architecture based on business meaning, comparison requirements and filter behavior—not the drawing convention.

The layout allows new facts to extend vertically and new dimensions to extend horizontally, while keeping temporal relationships visually distinct. As complexity increases, group related facts into additional subject-area views rather than forcing every relationship into one canvas.

The important decisions are grain, unique dimension keys, relationship cardinality, direction, role-playing dimensions, and the semantics of any exceptional paths—not which visual arrangement is used. See [Microsoft's star schema guidance](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema) and the [synthetic finance lab](../reference-implementations/finance-model/README.md#schema-contract) for a practical two-fact example.

## Governed business logic

Enterprise definitions should be centrally coordinated where consistency is necessary. However, organizations must preserve legitimate distinctions between business concepts.

Gross profit, contribution margin, operating income, customer profitability, supplier spend, and cost to serve are not interchangeable.

> One governed definition for each distinct business concept, with legitimate variations explicitly documented.

Local measures are valuable where they serve legitimate business needs. They should be distinguishable from enterprise-certified measures when definitions differ.

## Reusable calculation libraries

Organizations should identify commonly implemented analytical logic that can be standardized and reused. Examples include time intelligence, financial variance analysis, currency handling, dynamic number formatting, scenario comparisons, fiscal-period calculations, aging logic, calculation groups and reusable functions where supported, and standard reporting and application components.

Reusable libraries reduce repeated implementation effort while improving consistency.

## Semantic model quality assurance

Strategically important models should undergo appropriate validation of source reconciliation, relationship behavior, aggregation accuracy, calculations, security, performance, historical consistency, downstream dependencies, and regression behavior.

Automated best-practice checks should supplement, rather than replace, developer expertise and business validation.

## Semantic model lifecycle

Semantic models should be maintained as enterprise analytical products. Changes should consider existing report and application dependencies, compatibility with downstream consumers, business definition changes, performance implications, security, testing, release management, documentation, and communication.

A model that supports multiple business experiences requires greater stewardship than an isolated reporting dataset.

## Microsoft Fabric reference implementation

Microsoft Fabric and Power BI are reference technologies for implementing these principles.

| Capability | Reference technologies |
|---|---|
| Analytical storage | OneLake, lakehouses and warehouses |
| Data integration | Pipelines, notebooks and dataflows |
| Transformation | SQL, Python and Power Query |
| Semantic modeling | Power BI semantic models, DAX and TMDL |
| Development operations | Git, PBIP and deployment workflows |
| Analytical consumption | Power BI, Excel and supported application integrations |
| AI experiences | Copilot, data agents and governed analytical integrations |

The architectural principles are transferable to other analytical platforms. Product-specific features, connection modes, licensing, deployment support, and integration patterns should be validated for each implementation. Prefer standard capabilities where they meet business needs, using complementary technologies when their value and maintainability justify them.

---
## Practical reference

Apply the [semantic model development standard](../engineering-standards/semantic-model-development.md), [financial semantic architecture](financial-semantic-architecture.md), [DAX library](../technical-library/dax-patterns/README.md), and [UDF library](../technical-library/dax-udfs/README.md).

[Return to portfolio](../README.md)
