# DAX pattern library

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Run these independent DAX queries in DAX Query View against the [synthetic finance model](../../reference-implementations/finance-model/README.md). Each uses DEFINE MEASURE for query-local experiments; only save desired definitions after review. Base definitions are not a production accounting policy. The fixture uses a complete daily calendar, monthly ledger and balance snapshots, a simple scenario dimension, and a calendar-year fiscal contract. Use a different calendar and approved mapping for other models.

| File | Pattern | Key validation |
|---|---|---|
| [01-scenario-and-financial-measures.dax](01-scenario-and-financial-measures.dax) | Scenario layer, revenue, costs, gross profit | Actual/budget use the same classification; cost positive; reconcile totals |
| [02-fiscal-time-windows.dax](02-fiscal-time-windows.dax) | YTD, QTD, rolling, prior period | Recompute date filters; verify anchor, quarter and prior period |
| [03-scenario-variance-and-forecast.dax](03-scenario-variance-and-forecast.dax) | Variance amount/percent, actual plus forecast | Blank-aware; comparator magnitude; explicit close cutoff |
| [04-snapshot-opening-closing.dax](04-snapshot-opening-closing.dax) | Opening/closing balance | One boundary date, no summing snapshots across time |
| [05-ratios-unit-economics.dax](05-ratios-unit-economics.dax) | Margin, weighted ratio, per-unit calculations | Recompute ratios at totals; denominator grain |
| [06-report-presentation.dax](06-report-presentation.dax) | Filter summaries, favorable/unfavorable color, labels | Numeric remains numeric; no assumption positive means favorable |
| [07-financial-reconciliation.dax](07-financial-reconciliation.dax) | Unmapped amount, cash movement reconciliation | Unknown mapping and unmatched movements surfaced |
| [08-ranking-and-percent-share.dax](08-ranking-and-percent-share.dax) | Entity share and ranking | Explicit ALLSELECTED scope; ties and empty selection |

Each query includes purpose, assumptions and a representative output shape. Test the values against the fixture's expected results; additional behavioral tests are described in the [test plan](../../reference-implementations/finance-model/TESTS.md). Time windows intentionally require a single calendar selection where documented. At business deployment, consider closed-period policy, fiscal calendars, snapshot availability, sign conventions, scenario mapping, currency and units. Currency conversion, customer Pareto, AR/AP aging, price-volume-mix and inventory turn patterns are future domain modules; do not imply they are solved by this toy finance model.
