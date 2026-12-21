# Performance engineering and tool selection

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Troubleshoot the bottleneck before optimizing. A slow report may be dominated by visual rendering, DAX, source query latency, relationship design, capacity pressure or data volume. Measure representative behavior independently and preserve correctness.

## Diagnostic procedure

1. Reproduce the user question with the same filters, model version, role, storage mode and capacity conditions. Record whether the issue is refresh, metadata, rendering or query latency.
2. Use Performance Analyzer to identify expensive visuals and capture queries. Test in DAX Query View or DAX Studio with representative cold/warm behavior where meaningful.
3. Examine server timings/query plan, cardinality, storage footprint and relationship/filter paths. Consider source query performance for DirectQuery and relevant capacity metrics for Fabric workloads.
4. Evaluate simplification: remove unneeded columns after dependency and external consumer review; improve grain or dimensions; reduce unnecessary cross-filter paths; rewrite calculations where semantics are preserved; move justified row transformations upstream.
5. Optimize targeted objects only. Do not disable MDX availability across all columns: assess Excel, hierarchies, sort columns, calendars and calculated objects. A hidden column may still have dependencies. Compare before/after and verify customer-facing behavior.
6. Reconcile calculations and retest consumer roles, exports, refresh and performance. Document the evidence, decision and rollback path.

## Tool selection

| Tool | Best use | Caveat |
|---|---|---|
| Power BI Desktop Performance Analyzer | Locate slow visual/query | Rendering and model query times differ |
| DAX Query View | Prototype, validate and run DAX queries | Not a substitute for full engine diagnostics |
| DAX Studio | Server timings, query plans, DMV queries, model statistics | Access and feature support depend on model connection |
| Tabular Editor | Metadata editing, C# automation, BPA, TMDL | Use version-appropriate APIs; review changes before save |
| ALM Toolkit | Model metadata comparison and controlled deployment | Confirm target dependencies, partitions, roles and environment |
| Bravo | Date/calendar, model inspection, time-intelligence helpers | Validate generated business assumptions |
| SSMS | Authorized XMLA model inspection/processing | Requires appropriate permissions and compatibility |
| Fabric Capacity Metrics | Capacity workload diagnosis | Interpret workload/time context, not simplistic utilization thresholds |
| Measure Killer or equivalent | Dependency and candidate-unused inventory | Absence in scan does not prove safe deletion; consider downstream reports, Excel and APIs |

References: [Power BI optimization guidance](https://learn.microsoft.com/en-us/power-bi/guidance/power-bi-optimization), [Tabular Editor scripting](https://docs.tabulareditor.com/en/features/csharp-scripts.html), [Column properties](https://docs.tabulareditor.com/en/references/object-properties/columns.html).


[Return to portfolio](../README.md)
