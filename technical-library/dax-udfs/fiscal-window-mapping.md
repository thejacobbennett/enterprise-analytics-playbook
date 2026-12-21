# Explicit fiscal window mapping

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Fiscal reporting must distinguish movement measures from snapshots, calendar dates from accounting periods, and a comparable prior window from a fixed arithmetic offset. This adapter builds on the [fiscal period contract](fiscal-adapter-contract.md); it is not installed in the daily-calendar reference model.

## Mapping design

Create a disconnected FiscalWindowMap table with exactly one row per (AnchorIndex, WindowKey, ComparisonOffset). Maintain the map centrally with Finance and the calendar owner. ComparisonOffset 0 represents the current window; positive offsets represent approved prior comparable years. Keys are illustrative, not company-specific.

| Column | Contract |
|---|---|
| AnchorIndex | Approved period at which the requested window ends or is anchored |
| WindowKey | Explicit window key, e.g. PTD, QTD, YTD, FULL, ROLLING |
| ComparisonOffset | Nonnegative comparison index, not a number of fiscal periods |
| FirstRegularIndex / LastRegularIndex | Inclusive regular-movement window |
| OpeningSnapshotIndex / ClosingSnapshotIndex | Exact approved snapshot boundaries, including any approved adjustment versions |

Validate uniqueness, period-index coverage, order of boundaries, absence of invalid references and agreement with the signed-off close calendar. Distinguish unavailable snapshots from zero balances. The map can represent leap weeks, adjustment periods and alternate restatements without assuming a fixed number of periods each year.

Install [fiscal-window-map-functions.tmdl](fiscal-window-map-functions.tmdl) after the period-contract functions. MappedWindow re-evaluates a movement expression over the approved regular window; MappedOpening and MappedClosing use one boundary snapshot. PriorWindowAverage permits either complete-history-only or explicitly partial lookbacks. Missing or duplicate mapping rows return blank; add a separate data quality test to identify invalid map rows.

## Selection and subtotals

Use a single stable window key. Resolve the anchor explicitly: a period row may use its period index, while a year or grand total must either use a governed cutoff or return blank. Do not blindly use MAX of all future periods at every total level. A single period selection can use SELECTEDVALUE; for hierarchy-aware reports, use ISINSCOPE and a documented period-end policy. Do not add monthly YTD values to compute the annual total. Re-evaluate the original movement measure for the total's window. Compute ratios from the corresponding mapped numerator and denominator, not an average of displayed percentages.

Verify current vs prior, fiscal rollover, adjustment periods, year subtotals, comparison year missing, duplicate mapping, zero vs blank and opening/closing reconciliation. Review comparable 53-week windows as a business decision. Do not infer adjustment-period treatment from labels.
