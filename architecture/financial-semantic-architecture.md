# Enterprise finance semantic architecture

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

The illustrative finance architecture separates raw accounting facts, financial classification and business measures from period, scenario, comparison and display layers. The examples in this portfolio are synthetic and intentionally omit organizational account mappings, transaction identifiers and source rules.

## Conceptual model

| Entity | Grain and responsibility |
|---|---|
| Ledger fact | One posting or defined period/account/entity/scenario/currency aggregate; never assume identical grain across sources |
| Account dimension | Governed classification, hierarchy and sign policy; historical mapping and unmapped-account handling |
| Date or fiscal period dimension | Calendar/fiscal ordering, closing dates, comparable periods and special adjustment handling |
| Scenario dimension | Actual, budget, forecast and version metadata; distinguish scenario from reporting period |
| Entity dimension | Organizational hierarchy and legal entity mapping |
| Currency and unit policy | Reporting currency, rate type, exchange-date basis; unit conversion and denominator alignment |
| Balance snapshot | One account/entity/currency snapshot per authorized closing boundary; snapshot and transaction facts kept distinct |

## Measure architecture

```mermaid
flowchart TD
    L["Ledger facts at defined grain"] --> B["Base scenario measures"]
    B --> M["Governed account classifications"]
    M --> T["Period or scenario transformation"]
    T --> C["Numeric comparisons and ratios"]
    S["Balance snapshots at closing boundary"] --> Q["Opening and closing balance logic"]
    Q --> C
    C --> P["Statement presentation and formatting"]
```

Transaction flows and semi-additive snapshots remain separate until a calculation explicitly combines compatible outcomes. Presentation does not alter the numeric results.

A base measure aggregates a homogeneous amount for the chosen scenario. Account classification creates approved revenue, cost and operating metrics; use domain-specific functions or measures backed by a mapping contract. Time functions reevaluate expression parameters under fiscal context. Scenario comparisons use identical classification and comparable time windows. Ratios use matched numerator and denominator scopes. Presentation handles statement lines, sorting, row visibility, labels, and favorable/unfavorable indicators without changing accounting totals.

## Balance sheet, cash flow and adjustments

A balance is semi-additive across time. Define opening boundary as the preceding period close and the closing boundary as the last date in the requested window; distinguish an absent snapshot from zero. If a special closing snapshot supersedes an earlier snapshot, select the approved version rather than adding both. For transaction adjustments, define inclusion under posted/closed-period policy separately. Reconciliation of beginning cash, cash-flow categories, FX and ending cash should be explicit. Do not universally infer cash-flow categories from net balance changes; noncash movements, reclassifications, acquisition and currency effects require functional input.

## Documentation and validation

Record sign conventions, mapping owner, effective dates, unmapped accounts, elimination handling, currency policy, closed-period rules and snapshot completeness. Reconcile with authorized financial statements by entity, period, scenario and account. Review full-year vs YTD and prior-year comparisons, ratio denominator logic, variance favorability, cash movement and zero/blank display. Use synthetic fixture [finance model](../reference-implementations/finance-model/README.md) for portable examples only.


[Return to portfolio](../README.md)
