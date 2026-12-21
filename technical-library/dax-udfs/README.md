# DAX user-defined function library

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

UDFs are model objects in supported Power BI versions. Microsoft's documentation identifies compatibility level 1702 or higher. Functions can be authored in DAX Query View and TMDL view and maintained in PBIP `functions.tmdl`. This library deliberately ships **TMDL view scripts**, not a replacement for any model definition file. See [official UDF documentation](https://learn.microsoft.com/en-us/dax/best-practices/dax-user-defined-functions) and [FUNCTION parameter types](https://learn.microsoft.com/en-us/dax/function-statement-dax).

## Architecture and portability

```mermaid
flowchart TD
    A["Portable Math functions"] --> B["Portable Display helpers"]
    C["Date table contract"] --> D["Date-bound Time functions"]
    E["Account category and scenario contracts"] --> F["Model-bound Finance functions"]
    G["Ordered fiscal period contract"] --> H["Separate Fiscal adapter"]
    A -.-> T["Test on isolated compatible model"]
    B -.-> T
    D -.-> T
    F -.-> T
    H -.-> T
    T --> R["Review and version approved components"]
```

The contract arrows show prerequisites, not a claim that every function depends on every other function. Install only families required by the target model; the fiscal adapter is separate from the daily-date lab.

| Family | Contract | Install scope |
|---|---|---|
| Portfolio.Math | Numeric inputs, explicit blank and denominator policy | Portable; no model object references |
| Portfolio.Display | Direction, tolerance, text or color; no numeric calculation changes | Portable, depends on Math and status helper |
| Portfolio.Time | Deferred expression and explicit date boundaries | Requires a model date table named Date with a Date column and appropriate active relationships |
| Portfolio.Finance | A scenario expression with a governed account category contract | Model-bound; sample adapter for generic Revenue/Cost categories |
| Portfolio.Fiscal | Explicit fiscal year, quarter, ordered period and adjustment policy | Model-bound; separate fiscal-period adapter, not installed in the daily-date fixture |
| Portfolio.Format | Numeric format strings, currency/unit labels and scaling | Portable; no conversion or model references |
| Portfolio.Select | Stable keys and deferred expressions | Portable |
| Portfolio.Aging | Explicit inclusive bounds, column reference | Model-bound column passed by caller |
| Portfolio.FilterSummary | Direct column selections and month ranges | Model objects passed by caller |
| Portfolio.Calendar | Classic calendar time intelligence | Complete date table; separate from fiscal mapping |

`VAL` (default for scalars) captures a value from the call context. `EXPR` defers evaluation to the function context; time functions need this semantics so CALCULATE can re-evaluate the supplied measure, rather than receiving a frozen aggregate. Pass `[Revenue]`, not an already evaluated variable, where re-evaluation is required. The date functions supplied here use inclusive calendar windows and an explicit Date contract; fiscal period indexes, adjustment periods and 53-week calendars need a separate adapter. Month-based comparisons must use comparable fiscal definitions.



## Additional components

- [Presentation, selection and filtering functions](presentation-and-selection.md)
- [Explicit fiscal window mapping](fiscal-window-mapping.md)

## Install and validate

1. Open a disposable compatible Power BI model. Review current compatibility, naming collisions and dependencies. Save/commit a backup.
2. Run [test-portable-functions.dax](test-portable-functions.dax) as a query-local definition in DAX Query View; compare Actual and Expected (including blanks) and text outputs. No installation required for this query.
3. Paste [portable-functions.tmdl](portable-functions.tmdl) into TMDL View. Review all named replacements and apply only if the namespace is reserved for this library. It includes Math and Display functions in dependency order. Inspect generated changes in the project; preserve unrelated functions.
4. Only if the Date contract matches, install [date-contract-functions.tmdl](date-contract-functions.tmdl). Run [test-date-functions.dax](test-date-functions.dax) on the synthetic fixture after loading both scripts. Validate context reevaluation and compare with equivalent non-UDF queries.
5. Optional: for the synthetic model, review [finance-contract-functions.tmdl](finance-contract-functions.tmdl) and run [test-finance-functions.dax](test-finance-functions.dax). The category-total function deliberately removes Account filters, unlike the category-within-selection function. Use the appropriate one for statement totals vs account-row analysis.
6. Optional: install [fiscal-period-contract-functions.tmdl](fiscal-period-contract-functions.tmdl) only in a model with the stated contract. See [fiscal adapter contract](fiscal-adapter-contract.md). This adapter does not run in the included daily calendar model.
7. Install the format, selection, filter-context or calendar-reference scripts as needed using the [presentation and selection guide](presentation-and-selection.md). For mapped fiscal comparisons, install the fiscal map functions after the fiscal-period module using the [map contract](fiscal-window-mapping.md).
8. Save project, run engine validation and commit definitions. Deploy through existing change control. Do not replace the model's complete `functions.tmdl` file or overwrite a newer component without review.

## Examples

```dax
Revenue vs Budget % = Portfolio.Math.VariancePct ( [Actual Revenue], [Budget Revenue] )
Revenue YTD = Portfolio.Time.CalendarYTD ( [Actual Revenue], MAX ( 'Date'[Date] ) )
Closing Cash = Portfolio.Time.AtDate ( [Cash Amount], MAX ( 'Date'[Date] ) )
Cost Variance Status = Portfolio.Display.VarianceStatus ( [Cost Variance], FALSE () )
```

For dynamic time selection, define one approved window selector and pass its explicit start/end to `Portfolio.Time.Window`. Opening/closing use boundary functions and approved snapshot rules; never add adjustment snapshots blindly. Financial statement display and zero suppression remain separate helpers. Forecast accuracy here uses one-minus-absolute-relative-error, may be negative, and is blank for zero actual; use a separately approved aggregation policy.

The supplied scripts have been authored against documented syntax, but have not been executed in a Power BI engine. Verify your target runtime. The fiscal-index mapping and statement layout adapters are supplied as model-bound examples. Future components include tested scenario calculation groups, production restatement adapters, and specialized finance ratios.
