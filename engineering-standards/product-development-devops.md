# Analytics Product Development & DevOps

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

## Analytics as a product discipline

Analytical solutions should be treated as maintained business products rather than disposable reports or one-time technical deliverables. A product-oriented approach establishes defined business purpose, intended users, appropriate architecture, clear ownership, reliability expectations, feedback mechanisms, and continuous improvement.

## Development lifecycle

```mermaid
flowchart TD
    A["Engage and discover"] --> B["Design and build"]
    B --> C["Reconcile and validate"]
    C -->|Changes needed| B
    C -->|Accepted| D["Release and enable users"]
    D --> E["Monitor and support"]
    E -->|Enhance| A
    E -->|Retire when justified| F["Controlled retirement"]
```

| Stage | Primary activities |
|---|---|
| Engagement and discovery | Business needs, source discovery, requirements, ownership and success criteria |
| Build and validation | Engineering, modeling, UX, reconciliation, iterative reviews and user acceptance testing (UAT) |
| Deployment and adoption | Controlled releases, documentation, training and change management |
| Production stewardship | Monitoring, support, optimization, enhancements and retirement |

The lifecycle is iterative. Collaborative sessions can serve as both delivery and technical enablement.

## Understanding the true scope of analytical requests

The scope of a request is determined by its required analytical foundation rather than its final presentation.

| Request classification | Required work |
|---|---|
| Consumption-only | Develop or modify an experience using existing analytical assets |
| Semantic enhancement | Extend calculations, relationships, dimensions or business context |
| Foundation expansion | Integrate additional data or improve analytical structures |
| Net-new analytical capability | Develop necessary integration, modeling, security and consumption layers |

This distinction enables more realistic resource planning and business expectations.

## Engineering standards

Analytics development should incorporate appropriate software engineering practices: source control, modular architecture, peer review, automated quality checks, development and test environments, controlled production deployment, regression testing, data reconciliation, documentation, monitoring, and rollback procedures.

These practices should be proportional to the importance and risk of the analytical asset.

## Development operations

**Version-controlled repository → Development → Test → Production → Monitoring and feedback.**

Repositories can contain code, model definitions, reports, configuration, and documentation where supported. DevOps should improve delivery speed and consistency while reducing the risks associated with production changes. Appropriate quality, business, security, and release checks should precede production promotion.

## Modern analytical applications

Enterprise analytics increasingly extends beyond presenting information.

| Capability | Question addressed |
|---|---|
| Reporting | What happened? |
| Diagnostic analytics | What contributed to the outcome? |
| Predictive analytics | What is likely to happen? |
| Planning and simulation | What could happen under different assumptions? |
| Analytical applications | How can people act on this information within business processes? |

## Analytical application architecture

| Component | Responsibility |
|---|---|
| Enterprise data foundation | Governed historical and operational information |
| Semantic layer | Reusable analytical logic and approved metrics |
| Application interface | Purpose-built business workflows |
| Application database | User inputs, scenarios, approvals and application state |
| Business services | Validation, calculations and authorized actions |
| Authentication and authorization | Identity, data access and permissions |
| Operations | Deployment, auditability, monitoring and support |

Traditional BI tools should be preferred where their established capabilities adequately meet business needs. Custom applications should extend analytical capabilities where specialized interaction, writeback, planning, or workflow integration is required.

For a financial planning application, governed actuals should retain their source traceability. Writable scenarios, budgets, forecasts, overrides and allocations require appropriate validation, versioning, access controls, and business ownership. Separating actual data from writable planning data preserves financial integrity and auditability.

## Production stewardship

Ongoing responsibilities should distinguish between:

- **Planned operational stewardship:** Monitoring, access management, capacity, documentation, and content lifecycle.
- **Business-driven change:** New requirements, organizational changes, source-system updates, and evolving business definitions.
- **Unplanned incidents:** Failures, regressions, unexpected data quality issues, and service disruptions.

These categories provide a more accurate understanding of operational demand than treating all maintenance as an indication of platform instability.

---
## Practical reference

See [source control and release procedures](source-control-and-release.md), [Tabular Editor automation](../technical-library/tabular-editor-csharp/README.md), and [component contracts](../frameworks/library-component-contract.md).

[Return to portfolio](../README.md)
