# Enterprise Data Governance & Stewardship

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

> **Governance should make trustworthy data easier to find, understand, use and extend. It should not make the creation of value an exception to the rules.**

## Executive perspective

Data governance is the organizational discipline that establishes how decisions about data are made, who is accountable for them, how data is protected and interpreted, and how trust is maintained as data flows across systems, business functions and consumption channels.

It is a guiding discipline for scalable analytics and AI because reusable data only creates enterprise value when its meaning, ownership, quality, permitted usage and limitations are understood. An organization can modernize every pipeline and still reproduce fragmented reporting, inconsistent metrics or unreliable AI if these foundations are missing.

My approach is to establish enterprise-wide guardrails and common definitions, while allowing qualified business technical teams to build and operate solutions within those boundaries. Governance must enable action, not just produce policies. Operational execution requires domain experts, capable data and analytics engineers, platform administrators, product owners and organizational investment.

## Contents

- [Governance principles and scope](#governance-principles-and-scope)
- [Federated operating model and decision rights](#federated-operating-model-and-decision-rights)
- [Domains, data products and critical data](#domains-data-products-and-critical-data)
- [The governance control framework](#the-governance-control-framework)
- [Master data and business conformity](#master-data-and-business-conformity)
- [Business glossary, catalog and lineage](#business-glossary-catalog-and-lineage)
- [Trustworthy semantic models and metrics](#trustworthy-semantic-models-and-metrics)
- [Risk-based access, publication and certification](#risk-based-access-publication-and-certification)
- [AI governance and readiness](#ai-governance-and-readiness)
- [Operational workflows](#operational-workflows)
- [Pragmatic implementation roadmap](#pragmatic-implementation-roadmap)
- [Measuring governance effectiveness](#measuring-governance-effectiveness)
- [Worked example: enterprise customer visibility](#worked-example-enterprise-customer-visibility)
- [Reusable governance artifacts](#reusable-governance-artifacts)
- [Microsoft Fabric and Purview reference implementation](#microsoft-fabric-and-purview-reference-implementation)

## Governance principles and scope

| Principle | Applied meaning |
|---|---|
| Business accountability | Functional owners decide what data represents, how it should be interpreted and how it may appropriately be used. |
| Federated ownership | Shared enterprise requirements are coordinated centrally; domain teams retain appropriate authority over their data products and specialized solutions. |
| Governance by design | Incorporate standards, access controls, reconciliation, metadata and lifecycle requirements into delivery workflows. |
| Proportionality | Apply controls according to sensitivity, intended use, business impact, audience and dependency risk. |
| Transparency | Make definitions, ownership, quality, lineage, known limitations and access pathways discoverable to authorized users. |
| Reuse over duplication | Promote trusted data products, measures, dimensions and components instead of independently reconstructing business logic. |
| Evidence over assertion | Establish confidence through operating controls, validation and observable outcomes, not merely documentation or certification labels. |
| Responsible innovation | Enable experimentation, self-service and AI within explicit boundaries; increase controls before promoting solutions to broader or higher-impact use. |

**Governance is not the same as data management.** Governance sets decision rights, expectations and accountability. Data management performs the work of acquiring, integrating, organizing, protecting and operating data. Data stewardship coordinates the day-to-day care of business meaning and quality. Architecture defines how capabilities fit together; engineering implements and sustains them. Security and privacy specialists establish and assess protection requirements. The COE drives technical standards, reusable patterns, training and review.

For professional context, the [DAMA Data Management Body of Knowledge](https://dama.org/learning-resources/dama-data-management-body-of-knowledge-dmbok/) provides a broader reference for data management disciplines; the [Data Management Capability Assessment Model (DCAM)](https://edmcouncil.org/frameworks/dcam/) is a capability-assessment reference. This playbook offers an independent, practical operating perspective rather than reproducing either framework or claiming compliance.

These disciplines overlap and should collaborate, but assigning an owner does not resolve master data defects, reconcile accounting treatments, engineer a semantic model, or establish a tested security boundary. A catalog is not governance by itself. A governance council is not an engineering delivery team.

## Federated operating model and decision rights

![Enterprise governance operating model: enterprise policy and domain decision rights become embedded engineering controls, evidence and continuous improvement](../visuals/data-governance-operating-model.svg)

A central governance function is responsible for enterprise policy, coordinated decision rights, standards, escalation and visibility into systemic risk. It should work closely with security, privacy, architecture, the analytics COE and executive leadership. Domain-level ownership makes governance relevant to actual business processes.

This arrangement is compatible with centrally developed enterprise products, shared enterprise/domain products, and independently delivered departmental solutions. It does not require every governance activity or developer to report into one organization.

| Responsibility | Primary accountability |
|---|---|
| Executive sponsor / governance council | Enterprise policy, priorities, funding, resolution of cross-domain conflicts and escalation of material risk. |
| Governance lead | Framework, standards coordination, decision register, domain onboarding, exception routing and assurance. |
| Business data owner | Meaning, business rules, criticality, acceptable quality, permitted business purposes and approval of material definition changes. |
| Data steward | Day-to-day definition maintenance, issue triage, quality interpretation, exception follow-up and coordination with source experts. |
| Data product owner | Product purpose, audience, roadmap, dependencies, service expectations and lifecycle. |
| Source-system / functional expert | Transaction generation, source grain, configuration, workflow, exceptions, historical behavior and source remediation. |
| Data and analytics engineering | Integration, identity resolution, data quality implementation, semantic logic, technical testing, performance and reliability. |
| Architecture / COE | Shared technical guardrails, review of significant designs, reference implementations, mentoring and reusable libraries. |
| Security, privacy and appropriate risk functions | Classification and protection standards, access requirements, risk assessment and oversight consistent with organizational obligations. |
| AI product / use-case owner | Intended AI use, impacts, evaluation criteria, approved data and tools, oversight, operating monitoring and retirement. |
| Platform administrator | Platform configuration, identities, access enforcement, capacity, audit availability and service operations. |
| Consumer or business developer | Responsible use within approved boundaries, local validation and support for owned content, reporting errors and respecting permitted use. |

One person may hold several responsibilities in a lean organization; document the responsibilities and provide independent review where risk warrants it.

### Example decision rights

The following is an illustrative decision matrix, not a prescribed organizational hierarchy. The accountable role makes or coordinates the named decision; responsible teams implement it. Required security, privacy, legal, finance or risk approvals are additional decision gates where applicable.

| Decision | Accountable role | Responsible contributors | Consulted / escalation |
|---|---|---|---|
| Approve a domain definition or quality expectation | Business data owner | Steward, source expert | Product owner, engineering |
| Resolve a conflicting enterprise metric | Designated enterprise business owner | Functional experts, analytics engineering | Affected domain owners; council if unresolved |
| Approve enterprise governance policy | Executive sponsor / governance council | Governance lead | Domain owners, COE, security and risk |
| Approve architecture or standard exception | Designated architecture authority | Technical owner, COE | Governance and relevant control owners |
| Establish or change shared model logic | Data product owner | Analytics engineering | Business definition owner, dependent teams |
| Authorize a new business purpose for sensitive data | Business data owner, within policy | Steward, access administrator | Mandatory security/privacy/risk review where required |
| Certify a reusable data product | Designated certification authority | Business and technical owners | COE, control owners, consuming teams |
| Release a governed AI experience | AI use-case owner within delegated authority | AI and data engineers | Data owners, risk/security and affected domain experts |
| Retire a shared asset | Data product owner | Technical owner, steward | Consumers, governance, records and security specialists |

For material decisions, keep a record of what changed, why, who approved it, the effective date, impacted products, evidence and review date. Do not delegate accountability to a tool, AI assistant or committee with no named decision owner.

### Operating cadence

- **At delivery time:** use a lightweight intake, risk classification, approved architecture patterns, owner assignment and release checks.
- **At domain stewardship reviews:** resolve definition questions, quality exceptions, master data issues, access requests and changes affecting consumers.
- **At COE and platform reviews:** address recurring engineering problems, standard exceptions, capacity and security patterns, reusable assets and training needs.
- **At enterprise governance reviews:** prioritize cross-domain remediation, settle conflicting definitions, accept or escalate residual risk, and review progress against business outcomes.

Use existing planning and support forums where possible. Avoid parallel councils that discuss the same issues without funding or assigning work.

## Domains, data products and critical data

Organize governance around meaningful business domains such as finance, commercial, procurement, supply chain, operations and people. Domains should reflect business accountability and use—not simply where data happens to be stored. Cross-domain products may have a designated enterprise owner and shared decision mechanisms.

A **data asset** is an identifiable dataset, model, report, API or other managed artifact. A **data product** is a maintained set of assets and interfaces intended to serve defined consumers, with documented meaning, ownership, quality, access and service expectations. Not every file or table needs product-level investment.

Prioritize critical data elements: information essential to an important decision, obligation, process, identity or shared calculation. Attach stewardship, quality rules and issue escalation to those elements first. The same business element may appear in many physical columns; document these relationships without treating similarly named columns as automatically equivalent.

### Minimum viable product contract

| Field | What needs to be understood |
|---|---|
| Product identity and purpose | Domain, description, consumers and decisions supported |
| Accountability | Business owner, technical owner, steward and support channel |
| Data contract | Source dependencies, interface/schema, grain, keys, business definitions and permitted usage |
| Service expectation | Freshness, coverage, availability and known limitations |
| Quality and controls | Material rules, reconciliation basis, acceptance criteria and validation evidence |
| Security and classification | Authorized audience, sensitivity, access path, restrictions and applicable protection requirements |
| Discoverability | Catalog entry, glossary links, lineage, certification status and owner contact |
| Lifecycle | Change notification, version, dependency impacts, support and retirement plan |

The contract is a working agreement between producers and consumers, not necessarily a standardized machine-readable format. Automate contract checks when interfaces and technology permit. A schema match alone does not prove business equivalence.

## The governance control framework

| Control area | Policy objective | Operational implementation | Evidence |
|---|---|---|---|
| Ownership and stewardship | Named accountability and decisions | Domain assignments, product owners, decisions and escalation | Owner registry; decision records |
| Business meaning | Consistent interpretation of shared concepts | Glossary, metric definitions, source-to-business mappings | Approved definitions, version history |
| Master and reference data | Reliable enterprise identities and classifications | Persistent IDs, crosswalks, hierarchy and exception handling | Mapping coverage, reviewed exceptions, historical records |
| Quality and reconciliation | Data fit for its intended use | Tests at ingestion, transformation and semantic layers | Rule results, reconciliation and remediation records |
| Metadata and lineage | Discovery, traceability and impact assessment | Catalog, technical lineage, documentation and dependency mapping | Current metadata, lineage coverage and impact review |
| Protection and access | Authorized and appropriate use | Identity-based permissions, classification, least privilege, monitoring | Access reviews, role tests, approved provisioning |
| Lifecycle and change | Predictable changes, maintenance and retirement | Contracts, versioning, release gates and consumer notification | Release records, compatibility tests, retirement approval |
| Responsible AI | Grounded, authorized and evaluated use | AI inventory, intended-use restrictions, evaluation, approval and monitoring | Evaluation cases, access tests, risk decisions, incident logs |
| Adoption and enablement | Trusted assets are accessible and useful | Training, discoverability, templates, champions and support | Feedback, reuse and independent consumer success |

### Data quality as an engineering responsibility

Define rules against the intended use with functional owners. A useful quality framework separates the following dimensions:

| Dimension | Example control |
|---|---|
| Accuracy | Reconcile a reported amount with an authoritative and comparable approved total. |
| Completeness | Required elements, expected periods and authorized records are present; explicitly flag missing data. |
| Validity | Values conform to accepted types, formats, codes and business constraints. |
| Consistency | Entity attributes, measures and definitions agree where intended; explain genuine differences. |
| Uniqueness | Dimension keys and combinations defining fact grain are unique when the model requires it. |
| Referential integrity | Facts resolve to valid dimensions or documented unresolved members. |
| Timeliness | Data-as-of and refresh behavior meet the use case's service expectation. |

Put controls at the most effective layer: source prevention for transaction-entry defects; staging validation for ingestion completeness; integration checks for key matching and conformance; dimensional tests for grain and referential integrity; semantic checks for measures, filtering and authorization; consumption checks for freshness, presentation and correct context.

A quality score without defined rule applicability, lineage, exception treatment and impact is not an indicator that a product is safe for every use. Distinguish structural failures, source anomalies and expected business exceptions. Record the affected grain, period, population, consumers and reconciliation basis. Quarantine, flag, delay publication or permit a documented limited use according to impact. Never silently manufacture missing values or discard unmatched records to make quality checks pass.

## Master data and business conformity

Enterprise integration begins when disparate source records can be connected to the same governed business concept—customer, supplier, product, legal entity, location, employee or other important entity—without losing local meaning or history.

Master data stewardship should decide identity definitions, relationship and hierarchy policy, attribute authority, effective dates, merge/split rules and disputed matches. Engineering then implements persistent enterprise identifiers, source-to-enterprise crosswalks, matching, deduplication, exception workflows and historical mappings. Source owners address recurring defects at their point of origin.

Reconciliation of different businesses additionally requires functional understanding of transaction granularity, configurations, accounting policies, units, currencies, organizational structures and changes over time. A common customer identifier alone cannot make revenue comparable across businesses. An agreed definition is not operational until mapping, transformation and validation exist.

See [integration and modernization](../architecture/data-integration-modernization.md) for the cross-system identity resolution flow and historical continuity principles.

## Business glossary, catalog and lineage

Separate business meaning from physical implementation, while connect them through metadata:

- **Business glossary:** approved vocabulary, definitions, synonyms, distinctions, owners, effective dates and examples. A term such as Customer can represent different roles (sold-to, ship-to, billing party or parent relationship); do not collapse them without agreement.
- **Data catalog:** searchable inventory of assets and products, owners, description, quality status, access process and classifications. Collect technical metadata automatically where possible and curate business meaning deliberately.
- **Lineage:** trace source dependencies, transformations, mappings, semantic objects, measures and consumers to support impact analysis and investigation. Document important dependencies the platform cannot discover, including external transformations or business rules. Restrict sensitive lineage and metadata to appropriate audiences.
- **Metadata engineering:** generate consistent inventory, descriptions, object references and documentation from source-controlled model definitions; have business owners or stewards validate meaning and preserve approved descriptions. AI-generated metadata is a draft, not authoritative merely because it is fluent.

A catalog should reduce time spent asking where data is, whether it is trusted, and how to access it. Catalog entries can show that an asset exists without granting access to the underlying data; metadata discoverability itself must respect sensitivity and access policy. Give consumers a clear alternative when the first product they find is unsuitable. Establish maintenance and retirement procedures so the catalog does not become a stale inventory.

## Trustworthy semantic models and metrics

The semantic layer connects governance to business decisions. Governed data engineering can establish reliable fact and dimension structures, but analytical interpretation additionally requires explicit relationships, calculation definitions, grain, time logic, scenario comparison, security and usable metadata.

### Govern the business concept, not just the formula

Each enterprise metric should have a named business definition owner and a technical implementation owner. Include:

- Meaning, business question and appropriate audience.
- Scope, applicable dimensions and grain, units, currency, period context and scenario.
- Inclusions, exclusions, signs, aggregation, total behavior, zero/blank behavior and valid comparisons.
- Authoritative source and mapping dependencies, approved calculation or semantic reference, known limitations and effective dates.
- Reconciliation method, representative edge cases and approved changes.

A legitimate local measure may serve a different purpose than an enterprise metric; distinguish its name, definition, scope and endorsement. Enterprise governance should not conflate operating income, contribution margin and a local profitability calculation. Likewise, identical metric labels should not conceal materially different business rules.

Prefer to implement approved common measures in maintained semantic models. Use shared dimensions and business definitions across related domain models instead of assuming a single enterprise-wide physical model is required. Reusable DAX libraries, calculation groups, C# scripts and semantic metadata standards help implement repeatable contracts, but business approval, engine validation and release management are still required.

**Consistency must extend across authorized consumption channels:** reports, Excel, planning apps and AI should answer equivalent questions consistently when context, periods, filters, permissions and definitions match. A certified model does not certify every report or AI result that consumes it.

See [semantic architecture](../architecture/semantic-model-architecture.md), [DAX engineering](../engineering-standards/dax-development.md) and [model quality rules](../technical-library/best-practice-rules/model-quality-checklist.md).

## Risk-based access, publication and certification

Governance must distinguish experimentation from production and local scope from enterprise reliance. The control tier should reflect the asset's sensitivity, criticality, audience, dependencies, permitted use and potential impact—not just whether it is centrally or locally developed.

| Illustrative tier | Intended use | Minimum governance expectations |
|---|---|---|
| Personal exploration | Individual questions using authorized data | Approved access, safe environment, permitted handling, no implied production reliance |
| Departmental product | Business-specific published content | Named owner, basic contract and validation, shared design/distribution standards, tested access, support |
| Reusable domain product | Multiple teams and dependent assets | Documented interface and grain, lineage, quality/service expectations, security tests, dependency review and lifecycle |
| Enterprise-authoritative product | Cross-functional decisions or strategic reporting | Business-approved definitions, formal reconciliation, certification review, independent security/quality evidence, monitored operation, change control |
| Elevated-risk use | Sensitive data, consequential decisions, broader external exposure or automated actions | Additional risk, privacy and security assessment, tighter access and auditing, required approvals, evaluation and oversight |

Elevated risk is an overlay that can apply at any tier. Certification and access are separate decisions. Publish to appropriate audiences; certification indicates an organization-approved level of trust for an intended scope, not universal suitability or permission to view, export or redistribute. Sandbox experimentation remains subject to classification and handling requirements.

### Data protection and access lifecycle

Classify information by sensitivity, permitted purposes and handling constraints. Use least privilege, group-based or otherwise managed identities, approved service identities, appropriate separation of development and production, and data minimization. Apply the controls at the appropriate source, platform, model, report, export and application boundaries.

For example, row-level security (RLS) and object-level security (OLS) in analytics models address different types of model access. Neither replaces protection of the underlying source or all other access paths. Evaluate privileged workspace roles, Build permissions, downstream datasets, export, sharing and AI tool identities; test with representative permitted and prohibited users. Hiding a field does not secure it.

Access requests should identify the product, intended use, audience, duration and approvals. Provision through managed mechanisms, verify authorization, record ownership and review grants on role or purpose changes. Revoke unnecessary access. Align retention, deletion, records obligations, external data sharing, non-production use and audit expectations with approved organizational policy and applicable requirements; escalate to qualified security, privacy, legal and risk specialists where appropriate.

## AI governance and readiness

AI governance overlaps data governance but is not a synonym. Data governance asks whether the underlying information is fit, authorized and understood. AI governance also addresses the behavior, decisions, tools, outputs, impacts and operational risks of a system using that information.

A natural-language interface does not bypass ambiguity or business context. The AI may need trusted semantic models, approved knowledge, terminology, ontology relationships and time context; a general document assistant may instead need appropriately governed unstructured sources. Give each use case only the sources and tools needed for its authorized purpose.

```mermaid
flowchart TD
    A["Proposed AI use case and accountable owner"] --> B{"Purpose, impact and prohibited uses defined?"}
    B -->|No| C["Clarify or stop"]
    B -->|Yes| D["Identify authorized data, context and tools"]
    D --> E{"Data meaning, freshness and access validated?"}
    E -->|No| F["Remediate foundations or narrow scope"]
    F --> D
    E -->|Yes| G["Evaluate accuracy, grounding and access boundaries"]
    G --> H{"Risk and evaluation gates passed?"}
    H -->|No| I["Mitigate, restrict or defer"]
    I --> G
    H -->|Yes| J["Approved deployment with monitoring and oversight"]
    J -->|Model, data, tool or purpose change| G
```

| Governance requirement | Practical application |
|---|---|
| Use-case inventory | Owner, intended users, objective, affected parties, risk classification, boundaries and prohibited uses |
| Authorized grounding | Approved sources, validated definitions, provenance, appropriate data freshness and limited retrieval |
| Identity and tool authorization | Enforce access at retrieval and action time using supported identities; prevent unauthorized privilege escalation |
| Evaluation | Representative and adversarial cases, comparison to approved analytical results, authorization-negative tests, ambiguity, ungrounded output, inappropriate disclosures and unsafe tool requests |
| Human accountability | Clarify who reviews high-impact outputs, approves changes/actions and handles escalations |
| Monitoring and response | Track reliability, unexpected behavior, drift or dependency changes, feedback, incidents and ability to suspend or roll back |
| Change control | Reassess when AI model, prompt, knowledge source, semantics, tool permissions, purpose or affected audience changes |

For analytical AI, test equivalent questions against the semantic model using the same filter context and identity, including edge cases, reconciliation and periods. For agentic AI, treat retrieved content as untrusted input; separate read entitlement from permission to trigger writes or external actions. Constrain tool scope, verify action targets, require appropriate approval and record outcomes. Even correct data can lead to an incorrect AI interpretation.

The [NIST AI Risk Management Framework](https://doi.org/10.6028/NIST.AI.100-1) and its [Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1) are useful external references for organizing ongoing governance, risk identification, evaluation and risk response. They complement rather than replace enterprise analytics controls and use-case-specific requirements.

See [enterprise AI and agentic development](../ai-engineering/enterprise-ai-agentic-development.md) and [human-reviewed AI engineering](../ai-engineering/governed-engineering-workflow.md).

## Operational workflows

### Product onboarding and certification

```mermaid
flowchart TD
    A["Propose product and intended consumers"] --> B["Check existing products, assign owners and classify risk"]
    B --> C["Define meaning, grain, source and quality contract"]
    C --> D["Implement data, semantic and access controls"]
    D --> E["Reconcile, test, document and assess dependencies"]
    E --> F{"Required business, technical and risk approvals?"}
    F -->|Not ready| C
    F -->|Approved| G["Publish to authorized audience and catalog"]
    G --> H["Monitor freshness, quality, access and support"]
    H -->|Material change| C
    H -->|End of useful life| I["Assess dependencies, notify and retire"]
```

A low-risk departmental product may use a streamlined review with pre-approved patterns; an enterprise product requires stronger evidence. Use automated checks for repeatable standards, with human review for judgment, disputed meaning, security exceptions and consequential changes. Communicate certification scope and known limitations to consumers.

### Quality and definition issue resolution

```mermaid
flowchart TD
    A["Automated check or consumer reports issue"] --> B["Steward records impact, scope and evidence"]
    B --> C{"Material risk to decision or sensitive data?"}
    C -->|Yes| D["Contain, communicate and escalate per incident policy"]
    C -->|No| E["Prioritize with product owner"]
    D --> F["Assign functional and technical resolution"]
    E --> F
    F --> G["Identify source cause or definition conflict"]
    G --> H["Approve correction and implement control"]
    H --> I{"Reconciliation and affected consumers validated?"}
    I -->|No| F
    I -->|Yes| J["Close, communicate and prevent recurrence"]
```

Distinguish a data quality defect from a disputed business definition, a source configuration change, or a report calculation error. Determine the right owner and fix at the source where practical. Where a rule changes historical interpretation, agree effective dates, restatement policy and consumer impacts. Do not hide issues by correcting only the final visualization.

### Exception and change management

An exception request should identify the requirement, why compliance is impractical, intended scope, risk, affected products, compensating controls, owner and expiry or review date. Approval must come from the appropriate authority, including control owners where relevant. Record the approved outcome and revisit before expiry. Exceptions should not silently become standards.

For planned changes, review dependencies, contract compatibility, semantic meaning, history, access and consumers. Version or migrate breaking changes, reconcile against independent expectations, communicate in advance where practical, and establish rollback or recovery. Record acceptance evidence and the trade-off. Use [source control and release procedures](../engineering-standards/source-control-and-release.md) for technical implementation.

## Pragmatic implementation roadmap

Governance maturity should be built alongside valuable initiatives. Avoid spending years defining policy for hypothetical future products while active business needs remain unresolved. Equally, do not deploy shared production products without minimum accountability and controls.

| Stage | Priority | Observable deliverable |
|---|---|---|
| Establish a mandate | Clarify leadership intent, decision rights, domain ownership and minimum protection requirements | Governance charter, named decision owners, initial standards and escalation path |
| Select a high-value initiative | Identify a business decision and associated critical elements, sources, current pain and risks | Bounded use case, product contract and baseline of known issues |
| Prove the operating model | Pair functional owners, stewards and engineers to deliver a governed product | Reconciled data, approved definitions, catalog entry, access tests, support and release evidence |
| Standardize what works | Capture reusable data contracts, quality checks, semantic patterns, training and procedures | Reference implementation, onboarding path, owner registry, component library |
| Expand by domain and use case | Enable qualified teams using shared controls; prioritize cross-domain products and governed AI | Reusable models and products, defined support, local autonomy and evidence of adoption |
| Continuous improvement | Review quality, use, risks, exceptions and capabilities; address recurring causes | Maintained roadmap, ownership decisions, remediation and monitored outcomes |

These are directional stages, not an enterprise-wide waterfall. Product delivery, governance development and skills enablement should progress together. Prioritize critical business data and systemic issues that prevent reuse, not blanket inventory or catalog completeness.

## Measuring governance effectiveness

Governance should be assessed by business and operating outcomes, not the number of policies written or assets scanned. Establish definitions, a current baseline, appropriate review cadence and accountable owners before setting targets.

| Outcome area | Example measure or question |
|---|---|
| Accountability | Are critical products and elements assigned active business and technical owners? |
| Discovery | Can authorized consumers identify the right asset and request access without manual detective work? |
| Quality | Are material validation failures identified, resolved and prevented from recurring? |
| Trust | Are authoritative products reconciled, documented and used for the decisions they serve? |
| Reuse | Are new reports, apps and AI experiences leveraging governed analytical models and definitions instead of rebuilding them? |
| Security and lifecycle | Are access reviews, material exceptions, breaking changes and retirements handled appropriately? |
| Delivery and adoption | Does governance shorten the path to a trusted outcome while maintaining required controls? |
| AI effectiveness | Do approved AI experiences reliably answer evaluated use cases, respect permissions and appropriately handle uncertainty? |

These are proposed evaluation categories only; no historical organizational measures, adoption figures, targets or benchmarks are included. Use indicators as evidence for remediation and investment, not incentive to hide problems. Assess trends and qualitative feedback with context; a rising issue count can reflect better detection, for example.

## Worked example: enterprise customer visibility

**Illustrative business objective:** understand customer relationships across independently operated businesses and provide consistent enterprise commercial analysis. No real entities, identifiers, revenue values or source-system schemas are used.

1. The commercial data owner and affected business owners agree what a customer and parent relationship mean for the intended analysis.
2. Source experts identify account roles, transaction grain, legal entity relationships, configuration and historical changes.
3. The steward records critical customer identity attributes, unresolved or disputed mappings, and ownership of exceptions.
4. Data engineers construct a traceable enterprise customer dimension and source crosswalks, preserving historical keys and unmatched members.
5. Finance and commercial owners approve comparable revenue definitions, exclusions, currency and intercompany treatment.
6. Analytics engineers implement a reusable semantic model, test identities, totals, filters, time context and approved security behavior.
7. The product owner publishes documented, appropriately endorsed enterprise commercial data, with trained business developers creating specialist extensions.
8. Approved reports, applications and authorized AI query the appropriate semantic data under consistent definitions and access controls. AI tests include ambiguous customer roles and cross-domain security boundaries.
9. Ongoing stewardship reviews source changes, new customers, mapping exceptions, quality, consumer feedback and model dependencies.

The governance function coordinates decision rights and escalation; stewardship resolves and tracks business issues; engineering delivers conformed data and semantic logic; consumers gain a trusted foundation. No single function can achieve the outcome independently.

## Reusable governance artifacts

Keep the initial set of working artifacts small and operational. Include these in source control or designated governance systems as appropriate; restrict sensitive records rather than publishing them alongside public documentation.

| Artifact | Minimum contents |
|---|---|
| Governance charter | Mission, scope, decision authority, domain structure, escalation, operating cadence |
| Domain and owner register | Domain, scope, critical concepts, business owner, steward, technical and product owners, contact |
| Critical data element register | Concept, business purpose, owner, related source fields, rules, exceptions |
| Product and metric contracts | Purpose, grain, semantics, owner, quality/service expectations, authorization, dependencies and change policy |
| Data quality rule register | Rule ID, applicable data and grain, condition, expected behavior, impact, owner and remediation |
| Issue and exception register | Issue/evidence, affected products, decision, owner, compensating controls, review date and closure evidence |
| Access and classification record | Classification, access path, approved purpose, identity/group, approvals, review and revocation criteria |
| Certification evidence | Business and technical approval, validation results, security review, dependencies and known limitations |
| AI use-case and evaluation record | Owner, purpose, approved sources/tools, risk, test cases, approvals, monitoring and mitigation |
| Change and retirement record | Affected products, compatibility, decision, migration plan, communication, rollback and sign-off |

For starter templates, see [reusable implementation frameworks](../frameworks/reusable-implementation-frameworks.md).

### Governance readiness checklist for a shared product

- [ ] Named business, technical and product accountability; agreed scope and intended uses.
- [ ] Critical terms, grain, identity mapping and calculation definitions documented and reviewed.
- [ ] Source and downstream dependencies traceable; unresolved issues and limitations visible.
- [ ] Applicable data quality, reconciliation and semantic behavior validated.
- [ ] Classification, authorization, consumption and redistribution controls established and tested.
- [ ] Catalog and access pathway documented; certification scope justified by evidence if applicable.
- [ ] Lifecycle, support, monitored freshness, change notification and recovery arrangements established.
- [ ] AI consumption or agentic actions separately assessed and evaluated where applicable.
- [ ] Training, discoverability and escalation paths support independent, appropriate use.

## Microsoft Fabric and Purview reference implementation

The governance strategy is platform-independent; specific enforcement and discovery tools should serve the operating model. Microsoft Fabric, Power BI and Microsoft Purview provide implementation capabilities that can be evaluated in a Microsoft-oriented environment.

| Governance need | Candidate implementation |
|---|---|
| Domain-aligned organization | Fabric domains/workspaces and Purview governance domains, aligned to business ownership with explicit mapping |
| Discovery and stewardship | Purview Unified Catalog, data products, glossary concepts, asset discovery, critical elements where supported |
| Data quality and lineage | Source/transformation tests, reconciliation, platform lineage, Purview data quality capabilities and supplemental dependency records |
| Classification and protection | Approved sensitivity labels, source/platform permissions and supported protection/DLP policies where available |
| Governed model access | Managed identities/groups, workspace and item permissions, Build controls, appropriate RLS/OLS, access tests |
| Trusted products | Approved promotion/certification process, discoverable semantic models and governed analytical distribution |
| Engineering controls | Source-controlled definitions, review, automated tests, deployment and operational monitoring |
| AI readiness | Approved semantic model metadata, permissions, context and evaluation for supported agents and AI integration patterns |

Fabric domains and Purview governance domains have different platform purposes; they need not be identical, and neither establishes accountability automatically. Verify tenant configuration, licensing, supported data sources, lineage coverage, security behavior, availability and feature status in the actual environment. Product features do not replace functional approval, reconciliation, technical enforcement or lifecycle ownership.

### Selected external references

- [DAMA Data Management Body of Knowledge (DMBOK)](https://dama.org/learning-resources/dama-data-management-body-of-knowledge-dmbok/)
- [Data Management Capability Assessment Model (DCAM)](https://edmcouncil.org/frameworks/dcam/)
- [Microsoft Fabric adoption roadmap: Governance](https://learn.microsoft.com/en-us/power-bi/guidance/fabric-adoption-roadmap-governance)
- [Governance and compliance in Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/governance/governance-compliance-overview)
- [Microsoft Purview Unified Catalog overview](https://learn.microsoft.com/en-us/purview/unified-catalog)
- [Governance domains in Unified Catalog](https://learn.microsoft.com/en-us/purview/concept-governance-domain)
- [Fabric endorsement overview](https://learn.microsoft.com/en-us/fabric/governance/endorsement-overview)
- [NIST AI Risk Management Framework](https://doi.org/10.6028/NIST.AI.100-1)
- [NIST AI RMF: Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1)

These are external implementation and risk-management references, not endorsements of this independent playbook or claims of conformance.

---

**The goal of data governance is not merely control. It is sustained, accountable value from data: trustworthy foundations, clearer business decisions, qualified autonomy, and responsible AI.**

[Return to portfolio](../README.md)
