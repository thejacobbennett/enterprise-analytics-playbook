# Semantic model development standard

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

**Purpose:** design domain-oriented, trusted models that support multiple consumers rather than one report. The standard applies to enterprise-certified assets and is scaled proportionately for departmental solutions.

## Decide where logic belongs

| Layer | Typical responsibility |
|---|---|
| Source/warehouse/lakehouse | Persisted transaction detail, historical changes, conformance, reusable row-level transformation |
| Power Query | Source-specific shaping, typing, folding-compatible transformations, parameters |
| Semantic model | Relationships, analytical grain, measures, display metadata, security, analytical time logic |
| Thin report | Layout, visual-specific calculations and context-specific measures |

Use shared models where common meaning and security matter. A model can span adjacent domains if its fact grains, conformed dimensions and ownership are explicit. Prefer a thin report on a shared model; live-connected reports can still define certain local report measures. A composite model with a local layer allows broader extensions but introduces additional security, dependency and performance considerations. Direct Lake is a storage/access mode for semantic models, not a substitute for good modeling. Evaluate source eligibility, model features and capacity behavior in the target environment.

## Model design procedure

```mermaid
flowchart TD
    A["Decisions, users and security boundaries"] --> B["Define fact grain and dimensions"]
    B --> C["Confirm keys, relationships and filtering"]
    C --> D["Choose storage and connectivity"]
    D --> E["Build reusable measures and metadata"]
    E --> F["Reconcile totals and test exceptional context"]
    F --> G["Security and performance review"]
    G --> H{"Ready for consumers?"}
    H -->|Revise| B
    H -->|Yes| I["Publish and steward model"]
```

See the [hub-and-spoke and inverted-L examples](../architecture/semantic-model-architecture.md#star-schema-layouts) for alternate ways to organize model diagrams. For complex multi-fact model views, prefer the inverted-L convention: facts down the left, non-date dimensions across the top and date dimensions across the bottom. Arrange the view for readability; choose the actual relationship design according to business grain, semantics and tested filtering.

1. Identify primary decisions, intended consumers, source owner, data freshness expectations and authorization boundaries.
2. Document every fact grain in one sentence: one row represents what, at which date/time, and for which entity? Identify additive, semi-additive and non-additive fields.
3. Create dimensions with tested uniqueness and stable identifiers; preserve source crosswalks and historical attributes where needed. Resolve or explicitly surface unknown members; do not silently discard orphaned transactions.
4. Prefer one-to-many relationships from dimensions to facts with single-direction filtering. Validate active paths, role-playing dates, bridges for many-to-many attributes and hierarchy behavior. Document exceptions and confirm totals.
5. Select Import, DirectQuery, Direct Lake or a composite strategy by source capability, performance, freshness, security, compatibility and administration. Test realistic concurrency and query paths. Import can reduce source query pressure; DirectQuery shifts query work to the source; Direct Lake has its own compatibility and fallback behavior.
6. Use an explicit calendar where calendar-based analysis is required. Disable implicit local auto date/time for curated models if the dedicated calendar covers date needs. Distinguish calendar, fiscal, operational and posting dates, including special adjustments.
7. Establish reusable base measures, then domain measures, then time/scenario comparisons, then presentation helpers. Preserve correct numbers and use formatting separately.
8. Validate authorized access, reconciliation, model metadata, query performance and consumer reuse; obtain business and technical review before publication.

## Metadata and naming

| Object | Preferred convention | Examples |
|---|---|---|
| Dimension | Singular business noun; technical layer prefix optional | Customer, Product, Date |
| Fact | Business process or snapshot name | Sales, Ledger, BalanceSnapshot |
| Column | Business-readable name, units when relevant | Quantity, Posting Date, Net Amount |
| Measure | Meaning and unit; avoid unnecessary scenario duplication | Revenue, Gross Margin %, Revenue YTD |
| Technical object | Explicit internal designation | _ModelDiagnostics |
| Function | Stable namespace, business-independent contract | Portfolio.Math.VariancePct |

Distinguish technical names from business display names. Keep stable object identities when changing display metadata. Apply descriptions, display folders, appropriate numeric format and summarization behavior. Hide technical keys when they are not intended for authors; hiding is usability, not security. Do not overwrite descriptions containing approved business definitions with raw DAX expressions. Store formula and metadata in source control; expose them only when appropriate.

## Quality requirements and exceptions

| Control | Classification | Validation |
|---|---|---|
| Explicit grain, ownership, approved definitions | Required for certified products | Grain check and business sign-off |
| Least-privilege security and correct role behavior | Required | Test authorized and unauthorized identities |
| Reconciliation including unknown mapping and adjustments | Required | Compare approved totals by independent slice |
| Star schema and directional filters | Recommended default | Document alternative and test paths |
| Explicit base measures and readable metadata | Recommended default | Inspect with BPA plus manual review |
| Upstream row logic | Recommended where reusable | Assess folding, cost and refresh implications |
| Partition, relationship or storage-mode changes | Controlled exception | Baseline, dependency review, benchmark and rollback |

## Production review

Run model inventory and missing metadata checks; reconcile at total and detail levels; inspect query plan, model size and refresh cost; test totals, empty periods, high cardinality and cross-filtering; test RLS/OLS; document known limitations. Keep a model owner, support contact and source of truth for definitions.

References: [Star schema guidance](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema), [Storage modes](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-storage-mode), [Composite models](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-composite-models).


[Return to portfolio](../README.md)
