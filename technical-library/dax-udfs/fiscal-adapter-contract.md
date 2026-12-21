# Fiscal period and scenario adapter

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

The model-bound `Portfolio.Fiscal` functions are separate from the calendar-date example. Use a fiscal period dimension with one row per period, unique ordered `PeriodIndex` (including adjustments), integer `FiscalYear` and `FiscalQuarter`, `IsAdjustment` Boolean, and approved opening/closing period mapping. A regular transaction fact should be related by its period identifier; an approved snapshot fact must retain distinct period versions and use the selected version only. Document exactly what the period index represents; do not calculate prior-year comparable periods by subtracting an assumed number of periods.

A caller captures selection context before invoking the function, for example:

```dax
Fiscal Revenue YTD =
VAR FiscalYearValue = SELECTEDVALUE ( FiscalPeriod[FiscalYear] )
VAR Anchor = SELECTEDVALUE ( FiscalPeriod[PeriodIndex] )
RETURN Portfolio.Fiscal.YTD ( [Actual Revenue], FiscalYearValue, Anchor )
```

This single-period wrapper returns blank when the caller cannot identify one anchor. A different wrapper may intentionally use MAX for a contiguous selected window, but it must document that behavior. Year-to-date and quarter-to-date deliberately exclude adjustment periods in this generic adapter. If reporting policy includes them, implement and validate a distinct policy; avoid assuming adjustment periods are universally additive. `AtPeriod` permits selecting the explicit approved snapshot period, including an adjustment snapshot only when the caller's mapping authorizes it.

For prior-year windows, a governed calendar mapping provides first/last comparable period indices; pass those boundaries to `RegularWindow`. For opening/closing, map selected time windows to approved period indices and call `AtPeriod` at each boundary. Review 53-week years, period 13/adjustment behavior, fiscal-year rollover, report totals, gaps, duplicate snapshot versions and missing balances. Verify that other date relationships do not unintentionally intersect the fiscal filter. This adapter is a source-level template; the repository does not include a fiscal-period engine fixture or claim fiscal execution validation.

## Related component

For governed comparable periods, explicit opening/closing snapshot boundaries and multi-year averages, use the [fiscal window mapping extension](fiscal-window-mapping.md). Validate coverage and subtotal anchors separately.
