# Managed Self-Service BI & Business Enablement

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

## Defining self-service

Self-service analytics is the degree to which a business user can independently progress from a question to a trusted answer. Self-service does not necessarily require report development, semantic modeling, or access to raw data.

## Self-service modes

| Mode | Description |
|---|---|
| Interact | Explore existing reports through filters, drillthrough, and personalization. |
| Analyze | Independently investigate governed data through analytical tools. |
| Create | Develop new reports and views on reusable analytical foundations. |
| Develop | Build and maintain departmental models, applications, and analytical solutions. |
| Converse | Ask natural-language questions through governed AI experiences. |
| Act | Execute business workflows supported by analytical information. |

These modes represent different organizational needs rather than a required maturity progression for every employee.

## Maturity-based business autonomy

| Mode | Appropriate approach |
|---|---|
| Central-led development | Central teams lead engineering while establishing trusted foundations and business capability. |
| Collaborative development | Business analysts participate in implementation, validation, and technical learning. |
| Managed business development | Qualified business developers independently deliver departmental solutions within enterprise standards. |
| Mature business autonomy | Established business technical teams maintain their own domain solutions with shared enterprise alignment. |

Greater autonomy should reflect demonstrated technical and operational maturity, not simply access to development tools. Different business functions may need different degrees of central support.

## Four pillars of managed self-service

| Pillar | Capabilities |
|---|---|
| Trusted foundation | Shared data products, semantic models, approved measures, dimensions and security |
| Enablement | Onboarding, training, templates, documentation, examples and AI literacy |
| Guardrails | Engineering, quality, security, publishing, support and design standards |
| Support | Office hours, help desk, internal consulting, communities and collaborative engineering |

## Enterprise consistency without unnecessary uniformity

| Standardize across the enterprise | Allow appropriate business flexibility |
|---|---|
| Security and access practices | Departmental analytical priorities |
| Shared enterprise definitions | Additional domain-specific measures |
| Core architectural patterns | Implementation approaches within those patterns |
| Basic visual identity | Individual report and application presentation |
| Distribution and discoverability | Business-specific content |
| Quality and testing expectations | Iteration and delivery schedules |
| Documentation and support requirements | Local development processes |

## Unified analytical experiences

Organizations should develop consistent approaches to how employees discover, access, and use analytical content, regardless of which team develops it.

Recommended capabilities include business-aligned reporting spaces, consistent navigation and design patterns, role-based content distribution, shared themes and templates, appropriate mobile accessibility, searchable analytical catalogs, visible owners, certification and freshness information, and clearly defined support channels.

A unified enterprise analytics experience does not require a unified development team.

## Technical onboarding and enablement

Business-aligned developers should receive appropriate onboarding in enterprise architecture, available shared data products, semantic modeling, business definitions, security and access management, development standards, Git and deployment practices, report design, testing, documentation, and production ownership.

Consumers, explorers, power users, business developers, advanced analysts, and enterprise engineers need different learning paths and appropriate access aligned with their expertise and responsibilities.

Ongoing enablement can be supported through internal consulting, paired development, office hours, a community of practice, reusable learning materials, and technical champions.

## Content lifecycle

Use the [risk-based governance and certification framework](data-governance.md#risk-based-access-publication-and-certification) to establish proportional controls, business/technical accountability and appropriate publication requirements.

| Content classification | Typical expectation |
|---|---|
| Personal exploration | Limited audience and basic controls |
| Departmental solution | Defined ownership, appropriate validation and support |
| Reusable domain product | Documented interfaces, quality, dependencies and technical accountability |
| Enterprise-certified product | Formal review, reconciliation, security, monitoring and lifecycle management |

A successful business-developed solution can be promoted into an enterprise capability when broader reuse is justified. Encourage local innovation while establishing mechanisms to identify, improve, and share solutions with wider organizational value. Certification does not automatically authorize external distribution.

## Routing analytical requests

```mermaid
flowchart TD
    A["Business question or desired capability"] --> B{"Trusted answer already available?"}
    B -->|Yes| C["Discover, access and explore"]
    B -->|No| D{"Can a governed model answer it?"}
    D -->|Yes| E["New analysis or thin report"]
    D -->|No| F{"Qualified team and local scope?"}
    F -->|Yes| G["Business-led domain extension"]
    F -->|No| H["Collaborative or enterprise-led foundation"]
    E --> I["Publish according to audience and risk"]
    G --> I
    H --> I
    I --> J["Review ownership, quality and support"]
```

A conversational or application-based experience can also be appropriate when authorized and fit for purpose. Route advanced AI, predictive and high-risk use cases to suitable experts.

| Business need | Appropriate delivery path |
|---|---|
| Answer available in existing content | Improve discovery, authorized access, or user education. |
| New view of an existing model | Business-led or assisted development. |
| Specialized departmental analysis | Qualified domain developers with appropriate guidance. |
| New data or complex semantic logic | Collaborative analytics or data engineering. |
| Strategic enterprise capability | Enterprise-led development with business partnership. |
| Advanced predictive or AI capability | Appropriate analytics, AI, or data science expertise. |

---

[Return to portfolio](../README.md)
