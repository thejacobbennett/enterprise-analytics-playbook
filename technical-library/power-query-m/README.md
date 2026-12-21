# Power Query functions

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Create each as a blank query with the indicated name; the files are function definitions, not loadable facts. Examples are model-independent. Do not assume folding after a custom function. `FxRequireColumns` is a fail-fast shape validation, not typing or grain verification. `FxRefreshUtc` is a model-query evaluation observation, not proof of source freshness. `FxCalendar` is a calendar-year dimension; extend only with approved fiscal definitions.

- [FxRequireColumns.pq](FxRequireColumns.pq): call `FxRequireColumns(Source, {"Date", "Amount"})`.
- [FxCalendar.pq](FxCalendar.pq): call `FxCalendar(#date(2024,1,1), #date(2025,12,31))`.
- [FxRefreshUtc.pq](FxRefreshUtc.pq): call `FxRefreshUtc("Model query evaluation")`.

See [Power Query engineering standard](../../engineering-standards/power-query-development.md).

## Additional components

- [Resilient ingestion and model preparation](ingestion-and-governance.md)
- [Synthetic function checks](test-functions.pq)
