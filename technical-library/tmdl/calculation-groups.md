# Calendar calculation group reference

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

[calendar-calculation-group.tmdl](calendar-calculation-group.tmdl) is a standalone TMDL view script for the synthetic finance model. It adds an allowlisted calendar-time group (Current, MTD, QTD, YTD, Full Year, Trailing 12 Full Months, Prior Year and PYTD). It does not replace an existing model definition. Review every named object before applying it. Confirm the model supports calculation groups and explicit measures.

The example is scoped only to the fixture's Actual Revenue and Budget Revenue measures. The other explicit measures are passed through unchanged. Extend the allowlist only after checking that the transformation is appropriate for each measure. Snapshots, balance ratios, weighted averages, already cumulative measures and bespoke fiscal measures should not be automatically transformed. Test them with a separate applicable calculation item or keep them outside the group. Use the [fiscal window adapter](../dax-udfs/fiscal-window-mapping.md) for noncalendar accounting windows.

Use a continuous marked calendar and a governed report cutoff. Classic date functions follow the current calendar context. Full Year requires one selected year. Trailing 12 Full Months requires a month-end anchor; it does not certify financial close or actual availability. Verify the full history exists. If the report requires closed periods, enforce an approved close-calendar cutoff before using the item. Never infer close solely from dates.

Perform a direct-measure vs calculated-item comparison, including subtotals, leap days, missing history, future periods, no selection and multiple selections. Test calculation-group precedence against scenario, format and currency groups; review dynamic format-string inheritance and intentional overrides. Test visual totals, report-level filters, drillthrough, and excluded measures; record target version and model changes. The supplied precedence value is illustrative, not a platform-wide mandate.

[Microsoft: calculation groups](https://learn.microsoft.com/en-us/analysis-services/tabular-models/calculation-groups)
