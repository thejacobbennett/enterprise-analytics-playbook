# Synthetic finance semantic model lab

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

This reproducible reference fixture demonstrates the relationship between scenario measures, fiscal/time transformations, comparison logic, snapshot logic and a governed report experience. It is not an export of an employer model, a complete PBIP project or an accounting system. All data are deterministic invented values in a single illustrative currency. The lab deliberately uses a calendar year, not a company's actual fiscal calendar.

## Build the model in Power BI Desktop

1. Use the included `data/` CSVs or regenerate them with `python generate_fixture.py` (standard library only). Expected results are independently computed by `python validate_fixture.py`. Load CSVs via Text/CSV; set table names exactly as listed below. Confirm column types, especially dates, amount, quantity and key text.
2. Mark `Date` as your date table using `Date[Date]`. Sort MonthName by MonthNumber, YearMonth by MonthIndex. Disable auto date/time for this lab if using the explicit calendar.
3. Create one-to-many, active, single-direction relationships from the dimensions to the facts, as described below. Do not relate the two facts. Set data-type and identifier summarization appropriately. Hide technical keys when the consumer experience warrants it; do not assume hidden is security.
4. Run the [DAX pattern queries](../../technical-library/dax-patterns/README.md) using DAX Query View; query-local measure definitions are non-persistent unless saved. Compare results to `expected_results.json`. Save approved base measures separately if using visual reports or the C# measure generator. Run UDF and C# tests on a disposable copy; ensure compatibility and review side effects.
5. Construct an optional sample report with: revenue and gross margin trend; actual/budget/forecast comparison; cost variance label and color; closing/opening cash; reconciliation status; clear data-as-of context and entity filter. Import the [theme](../../technical-library/report-templates/README.md). Do not expose technical metadata to unapproved consumers.

## Schema contract

![Schema of the lab: Date and Entity are shared dimensions; Account and Scenario filter Ledger only; no fact-to-fact relationship](../../visuals/finance-lab-schema.svg)

This diagram matches the included CSV schema. In the simplified lab, balances are actual-only and a scenario selection does not filter the `BalanceSnapshot` fact. In a production model, scenario applicability and account classification for balances require explicit business rules.

| Table/file | Grain | Columns |
|---|---|---|
| Date.csv | Daily row, 2024–2025 | Date (date), Year, MonthNumber, MonthName, MonthEnd (date), MonthIndex, YearMonth |
| Account.csv | One row per synthetic account | AccountKey (text), Category (text) |
| Entity.csv | One row per fictional entity | Entity (text) |
| Scenario.csv | One row per scenario | Scenario (text) |
| Ledger.csv | One row per month/entity/scenario/account | Date, Entity, Scenario, AccountKey, Amount (decimal), Quantity (whole number) |
| BalanceSnapshot.csv | One row per month/entity actual cash snapshot | Date, Entity, Cash (decimal), CashMovement (decimal) |

Relationships: Date[Date] → Ledger[Date] and BalanceSnapshot[Date]; Entity[Entity] → both facts; Account[AccountKey] → Ledger[AccountKey]; Scenario[Scenario] → Ledger[Scenario]. Dimension name uniqueness is verified by the included validator.

The ledger contains complete Actual data through June 2025, Budget for all months, Forecast for all 2025 months. Costs and revenue use positive magnitudes. Quantity exists only for revenue rows. Cash snapshots exist through the last actual month; cash movement is a simplified synthetic field included for reconciliation (not a real cash-flow accounting rule). The first month has no opening snapshot within the observed history. Date filters preserve entity, account and scenario context unless the measure intentionally changes scenario or classification. Distinguish missing data from 0.

## Worked case and sensitivity

The [gross margin case](defensibility-case.md) traces a specific metric from the included ledger, reconciles scope, changes assumptions while preserving its baseline, and tests a deterministic analytical-answer contract. It is separate from the Summit Ridge demo and its July–June fiscal calendar.

## Checks

Run `python validate_fixture.py` from this folder. It validates dimension uniqueness, fact grain, foreign keys, cutoff, snapshot reconciliation and independent arithmetic. `expected_results.json` contains fixture-specific expected values for June 2025 and boundary tests. [Manual engine test checklist](TESTS.md) specifies tests that still require Power BI. Use synthetic values only; no organizational metrics are included.
