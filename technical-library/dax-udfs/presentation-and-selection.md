# Presentation, selection and filtering functions

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

A semantic measure should retain its value, type and business meaning regardless of how it is presented. Centralize approved display rules, not the business decisions behind the displayed numbers.

## Function families

| Component | Purpose | Contract |
|---|---|---|
| [Format functions](format-functions.tmdl) | Numeric formats for currency, quantity, currency per unit, cards and percentages | Portable; amount, currency and unit are caller-provided |
| [Selection and presentation](selection-and-presentation-functions.tmdl) | Two/three-way selectors, variance labels, titles and aging ranges | Math/Display library required; column reference for aging |
| [Filter context](filter-context-functions.tmdl) | Bounded direct-filter summaries and contiguous month ranges | Caller supplies dimension columns and date-table references |
| [Calendar reference functions](calendar-reference-functions.tmdl) | Classic calendar comparisons and shifts | Complete date table with the correct active relationship; separate from fiscal mappings |

## Dynamic numeric formats

Install the format functions in dependency order. Use a **dynamic format string expression**, not a text-returning measure, for numeric visuals. For example, the following goes in the format string expression of an already converted reporting-currency measure:

```dax
VAR Code = SELECTEDVALUE ( 'Currency Choice'[Code] )
VAR Decimals = SELECTEDVALUE ( 'Display Precision'[Decimals], 2 )
RETURN
    IF (
        NOT ISBLANK ( Code ),
        Portfolio.Format.Currency ( SELECTEDMEASURE (), Code, Decimals, TRUE (), TRUE (), FALSE () ),
        "#,##0.00"
    )
```

For a measure-specific format expression, referencing the numeric measure directly is also an option. Specify visual display units as None when applying scaling here; review rounding at scale boundaries. The currency symbol is not an exchange-rate calculation. Unit conversion, time-valid FX rates, currency mixing, rounding, and the choice of report totals remain model responsibilities. Unknown currency codes receive no symbol; enforce an approved code list upstream. Do not put a currency symbol on mixed, unconverted totals.

Use the literal and number-body helpers to compose additional formats. Use only approved unit labels and report locales. Confirm the target engine renders quoted suffixes, scaling, parentheses, explicit signs, zero and blank values correctly. Text labels such as DeltaText are appropriate for titles or annotations, not charts requiring numeric values.

## Slicer and report behavior

Use single-selection disconnected tables with a stable key, user-facing label, and sort index. Preserve ambiguity: an unrecognized or multi-selected key should be blank unless a documented default is intentional. Expose a helpful selection message separately.

```dax
Selected Scenario Amount =
    Portfolio.Select.Two (
        SELECTEDVALUE ( 'Scenario Choice'[Key] ),
        "Actual", [Actual Revenue],
        "Budget", [Budget Revenue]
    )
```

Defer expression inputs where re-evaluation is needed; do not claim that a selector guarantees a particular engine execution plan. A title can combine approved metric, period, unit and currency labels using Portfolio.Display.MetricTitle. Portfolio.FilterSummary.Column summarizes direct column filters, not the entire effective security or cross-filter context. MonthRanges uses selected month starts; a displayed range does not imply that every individual day in it is selected. Do not use these summaries as evidence of authorized data access.

The aging helper excludes missing ages and retains existing filters with KEEPFILTERS. Define mutually exclusive, inclusive bucket bounds and an explicit unknown-age category. Avoid double-counted boundaries.

## Verification

Run [the format-string assertions](test-format-functions.dax) in DAX Query View first, then inspect actual visuals for positive/negative/zero/blank, K/M/B transitions and currency/unit combinations. Install the portable functions and selectors before running [selection assertions](test-selection-functions.dax). For column and table references, create a disposable model with known selections, gaps, blanks and restricted identities. Check no selection, one selection, duplicate/invalid keys, ties, cross-filters, date gaps and OLS-protected columns. Use these tests as a release gate rather than treating the source files as proven engine artifacts.

[Microsoft: dynamic format strings](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-dynamic-format-strings) · [DAX function statement](https://learn.microsoft.com/en-us/dax/function-statement-dax)
