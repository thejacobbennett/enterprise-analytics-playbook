# Engine validation checklist

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

The included Python validator checks synthetic data and expected mathematical results only. DAX, TMDL, M and Tabular Editor scripts must be tested in the actual target engine/editor; this workspace cannot run them.

| Test | Procedure | Expected |
|---|---|---|
| Scenario classification | Pattern 01, June 2025 | Match expected_results.json revenue, cost and gross profit |
| Time-window context | Pattern 02 and installed UDF query, June 2025 | Match YTD/QTD/rolling/prior values; UDF YTD equals conventional reference |
| Historical boundary | January 2024 and first available prior year | Earlier missing data stays blank; rolling windows may be partial until full history exists |
| Forecast boundary | June and July 2025; year total via separate query or visual | June uses actual, July forecast, year total matches full outlook; actual after cutoff remains blank |
| Snapshot | Pattern 04, June, first month, July | Opening/closing reconcile; missing boundary returns blank; do not combine balance totals across periods |
| Ratio behavior | Pattern 05, entity and total | Recompute totals from sums; no averages of individual ratios |
| Display | Pattern 06 | Positive cost variance is unfavorable; label remains text, number remains numeric |
| Reconciliation | Pattern 07 | Cash gap zero for complete consecutive months; blank when opening or closing missing |
| Ranking | Pattern 08 | Share across selected accessible entities; confirm ranking and ties |
| UDF scalar | Query-local test | Values equal expected including blanks, text direction, zero suppression |
| UDF date | Date functions installed, fixture | EXPR result updates when date context changes; compare numeric output to reference |
| C# scripts | New versioned copy; dry-run then explicit apply | Log matches target objects; second run does not duplicate or overwrite unrelated objects; no implicit save |
| Security | Disposable restricted consumer role | Only approved rows/objects visible; metadata disclosure reviewed separately |
| M/schema | Missing named column, reversed dates | Fail with useful error; calendar date and sort contracts valid |

For real deployments add fiscal boundary, adjustment-period and restatement fixtures, currency and quantity conversion tests, negative or zero denominator cases, missing entity snapshot, noncontiguous selections, RLS/OLS checks, engine performance and client regression. Record model version, tool version, runtime, date, result and reviewer. Never interpret a static check as an engine pass.

## Expanded library tests

The fixture can exercise the [format](../../technical-library/dax-udfs/test-format-functions.dax) and [selection](../../technical-library/dax-udfs/test-selection-functions.dax) test queries (install noted dependencies first), [trend annotations](../../technical-library/dax-patterns/11-report-experience.dax), [model integrity query](../../technical-library/dax-queries/model-integrity-tests.dax), and [calendar calculation group](../../technical-library/tmdl/calculation-groups.md). Review numeric format rendering in actual visuals, selections, tied extrema, dimension integrity and calendar transformations. Run the [Power Query function checks](../../technical-library/power-query-m/test-functions.pq) with all named functions installed as blank queries.

The fiscal window map, operational flow, aging, credit exposure, statement mapping and freshness observation patterns require independent synthetic tables and contracts; the finance lab does not automatically supply them. Follow the linked library guides for acceptance cases and record engine results separately. Tests are not reported as passed merely because the source is available.
