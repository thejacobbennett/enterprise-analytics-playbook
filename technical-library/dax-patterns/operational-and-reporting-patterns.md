# Operational analytics and reporting patterns

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Use these examples to expand the reusable library beyond a finance-only model. They are model-bound reference queries, not an imported production model. Build small synthetic test tables matching the comments in each query before running them.

| Pattern | Source | Critical contract |
|---|---|---|
| Operational flow and backlog | [09-operational-flow.dax](09-operational-flow.dax) | Item grain, created/completed dates, single as-of anchor; explicit membership for tags |
| Concentration and aging | [10-concentration-and-aging.dax](10-concentration-and-aging.dax) | One as-of snapshot, eligible balance, deterministic ranking and known-age denominator |
| Trend annotations | [11-report-experience.dax](11-report-experience.dax) | Numeric measure unchanged; tied extrema are intentional |
| Configurable financial statements | [12-statement-layout.dax](12-statement-layout.dax) | Approved line/account/sign/component mapping |
| Credit exposure table | [13-credit-exposure-table.dax](13-credit-exposure-table.dax) | Authorized customer scope and dated balances/limits; no implied credit decision |

## Operational windows

Keep interval membership and stock/flow measures separate. Define whether completion on the as-of date counts as closed and whether reopened items create separate episodes. An open-item count at a point in time cannot generally be computed by summing historic backlog snapshots; a currently open flag cannot reconstruct past backlog. Establish a complete date table covering the full requested window. For throughput, aging or percentile measures, validate eligibility, elapsed units, completed dates, exclusions and count grain. Compare a hand-calculated sample with the query. Show missing completion/date data separately.

For tag filters, pass selected keys through a deduplicated membership table and explicit TREATAS, preserving facts' underlying grain. Avoid relationship changes merely to make a particular slicer work. Apply separately approved authorization rules before relying on this approach.

## Concentration, aging and finance

Define the population for top-N and percentage share. Use the approved ranking key to break ties when exactly N rows are required; use ALLSELECTED deliberately and test additional dimension attributes/visual axes. Weighted age is calculated from eligible amounts with known age, not an average of invoice ages or displayed buckets. Show unknown ages separately; use an explicit credit/negative-balance policy. Preserve dated snapshots in credit summaries: clearing an age filter must not clear security or the selected date. Different sources may have different limit effective dates; validate as-of relationships. These are decision-support calculations, not credit recommendations.

For multi-line statements, store approved line identifiers, display order, weights/signs and numerator/denominator components in governed metadata. Define revenue, gross profit, operating income and EBITDA with Finance; no universally safe category list exists. Validate mapping coverage, no accidental duplicates, correct effective dates and entities, nonadditive ratios and totals. A line total and an account detail view may deliberately use different filter behavior. Extend scope detection for your actual drill hierarchy. Do not replace financial consolidation and elimination logic with a visual layout mapping.

## Field parameter and status design

Build field parameters in Power BI using the supported UI so the necessary metadata is retained. Use the generated NAMEOF references and ordinal for stable ordering rather than building a plain text field name. In a separate, disconnected configuration table, enforce exactly one choice for each matrix slot (row levels and column/value slots), with deliberate duplicate/gap behavior. Two hierarchy slots selecting the same field or a lower level without its required parent should surface a message or disable the configuration. For a genuine optional level, use an explicitly designed placeholder or separate visual layout; an empty field-parameter selection does not mean “no field.” Test ISINSCOPE at each supported drill depth. Review totals, exports, drillthrough and accessibility when swapping fields.

For operational scorecards, use governed metric definitions with threshold direction, effective date, unit, warning/critical boundaries and an explicit unknown state. Compute status independently from format strings. Check inverted thresholds, missing metadata, boundary equality and a metric where lower is better. Use the same threshold definition for label, color and tooltip; do not arbitrarily rank or score every metric.

[Microsoft: field parameters](https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-field-parameters) · [TOPN behavior](https://learn.microsoft.com/en-us/dax/topn-function-dax)
