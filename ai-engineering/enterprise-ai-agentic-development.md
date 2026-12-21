# Enterprise AI & Agentic Development

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

## AI strategy philosophy

Artificial intelligence should extend an organization's ability to leverage its data, analytical capabilities, and business knowledge. AI adoption should not be treated as a replacement for sound architecture, business expertise, security, or data governance.

Organizations can pursue appropriate AI initiatives while continuing to develop their underlying enterprise data maturity.

## AI capability portfolio

| Capability | Examples |
|---|---|
| Individual productivity | Drafting, summarization, research and assisted analysis |
| AI-assisted engineering | Development, testing, documentation and technical automation |
| Conversational analytics | Natural-language questions against governed analytical assets |
| Augmented analytics | Variance explanations, anomaly detection and analytical narratives |
| Predictive analytics | Forecasting, classification and optimization |
| Organizational knowledge | Governed search and interpretation of documents and business knowledge |
| Agentic workflows | Multi-step analytical, technical and operational tasks |

Each capability has distinct prerequisites, evaluation requirements, and risk considerations.

## Contextual enterprise intelligence

Enterprise AI requires more than access to data. Useful context may include business definitions, semantic relationships, approved calculations, organizational hierarchies, historical information, business rules, domain terminology, governed documents, and authorized operational systems.

Different AI experiences should consume the appropriate sources of business context for their intended use cases. Not every AI experience should rely on a BI semantic model.

## Governed AI architecture

**Business question or workflow → AI assistant or agent → Authorized analytical data, business context, and knowledge → Validated insight or authorized action.**

```mermaid
flowchart TD
    U["User question or workflow request"] --> I["Identity and risk check"]
    I --> A["Assistant or scoped agent"]
    A --> M["Authorized models and measures"]
    A --> K["Authorized knowledge and context"]
    M --> V["Check grounding, context and permissions"]
    K --> V
    V --> Q{"Evidence sufficient and authorized?"}
    Q -->|No| C["Clarify, disclose limitations or stop"]
    Q -->|Yes| R{"External or consequential action?"}
    R -->|No| S["Return supported insight"]
    R -->|Yes| G["Apply required approval and access checks"]
    G -->|Approved| X["Execute permitted action and audit"]
    G -->|Not approved| C
```

The architecture is conceptual. Access checks, evaluation, monitoring and audit are cross-cutting requirements; not every question requires a semantic model or action.

Identity, permissions, evaluation, auditability, and appropriate human oversight apply throughout.

## Semantic models and business ontologies

Semantic models establish analytical meaning through relationships, measures, dimensions, and approved calculations. Business ontologies can complement semantic models by representing broader business concepts and relationships, including connections between domains, processes, organizational entities, and operational systems.

For example, an ontology may establish how customers, contracts, products, locations, orders, shipments, and financial transactions relate to one another. These capabilities should complement each other rather than introduce competing definitions.

## AI-ready analytical foundations

Analytical models intended for AI consumption should emphasize meaningful field names, clear business descriptions, synonyms and terminology, governed calculations, explicit relationships, appropriate time context, hierarchy definitions, documented limitations, security, representative business questions, and expected answers.

These practices improve both traditional analytical consumption and AI interpretability.

## Cross-consumer analytical consistency

Enterprise business logic should remain consistent regardless of whether an authorized user consumes it through a dashboard, spreadsheet, analytical application, conversational assistant, or another supported analytical integration.

AI evaluation should compare results against approved analytical calculations using equivalent context, filters, permissions, and business definitions. An AI assistant should not independently invent enterprise calculations when approved business logic already exists.

## AI evaluation framework

| Evaluation area | Consideration |
|---|---|
| Accuracy | Does the result match approved business calculations? |
| Context | Does the solution understand relevant business definitions? |
| Security | Does access respect the user's authorization? |
| Grounding | Is the answer supported by appropriate data and knowledge? |
| Ambiguity | Does the solution clarify unclear questions? |
| Freshness | Does the response account for data availability and timing? |
| Consistency | Are equivalent analytical questions answered consistently? |
| Uncertainty | Does the solution distinguish evidence from inference? |
| Reliability | Does behavior remain acceptable as data and systems evolve? |

Evaluation should occur before and after production deployment.

## Risk-based AI governance

See [AI governance and readiness within the enterprise governance framework](../strategy/data-governance.md#ai-governance-and-readiness) for use-case accountability, data authorization, evaluation, monitoring and action boundaries.

| Risk profile | Appropriate considerations |
|---|---|
| Lower-risk productivity | Approved tools, usage guidance and data protection |
| Analytical decision support | Grounding, representative evaluations, monitoring and human review |
| High-impact decisions or automated actions | Formal risk assessment, explicit permissions, audits, appropriate approval and human oversight |

AI should not provide unauthorized information or exercise unrestricted operational permissions. Controls should be proportional to the sensitivity, reach, potential consequences, and degree of automation.

## Agentic development

AI-assisted engineering should be integrated into disciplined development workflows. Uses include generating and refactoring code, data transformation, semantic metadata development, DAX and SQL development, test generation, documentation, application prototyping, automation, and architecture exploration.

| Interaction pattern | Purpose |
|---|---|
| Local development | Work directly with application code, repositories and local analytical artifacts |
| Platform development | Interact with approved analytical platform capabilities |
| API and service integration | Automate supported operations and access |
| Tool-connected agents | Coordinate multi-step technical tasks through authorized integrations |

The choice should reflect functionality, security, reproducibility, and maintainability.

## Human accountability

AI-assisted development does not remove human responsibility for business requirements, architecture, technical understanding, business logic, security, code quality, testing, and production reliability.

The objective is not simply faster code generation. It is more efficient delivery of reliable, useful, maintainable solutions.

---
## Practical reference

See [governed engineering workflow](governed-engineering-workflow.md) for a scoped human-reviewed development process.

[Return to portfolio](../README.md)
