# Resilient ingestion and model preparation

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Reusable Power Query functions should make source contracts and failure modes more explicit, not hide them. Use separate staging, validation and presentation queries. Keep secrets in approved credential stores and connections, not M or source control.

## Installable helpers

Create blank queries named exactly as their files (without extension). Disable load for helper functions, then run [test-functions.pq](test-functions.pq) in a separate query and inspect all outcomes. Install FxCalendar first for calendar-dependent helpers.

| Component | Use | Required review |
|---|---|---|
| [FxUsLocalTime](FxUsLocalTime.pq) | Deterministic UTC-to-local conversion using explicit US DST rules | Post-2007 rules, observing zones only; verify DST boundaries, UTC and target zone |
| [FxCalendarAttributes](FxCalendarAttributes.pq) | ISO week/year, calendar labels and anchor-relative offsets | ISO year boundaries; explicit as-of date, not developer clock |
| [FxRoleDateRange](FxRoleDateRange.pq) | Date-role coverage based on observed date values | Date-only or intentionally timezone-normalized inputs; valid, continuous calendar |
| [FxRelativePeriods](FxRelativePeriods.pq) | Overlapping disconnected date-window membership | Explicit anchor, overlapping sets; use TREATAS in measures |
| [FxAlignOptionalColumns](FxAlignOptionalColumns.pq) | Stable names with optional numeric-suffix drift and diagnostics | Required exact fields fail; ambiguity fails; optional nulls approved |
| [FxResolveFeedName](FxResolveFeedName.pq) | Exact or uniquely ID-matched source navigation | Review the returned status across the entire catalog; never reuse an alias ambiguously |
| [FxEnvironmentConnection](FxEnvironmentConnection.pq) | Approved environment selection | Nonsecret server/database metadata only; validate each target's credentials and deployment |
| [FxRefreshDiagnostics](FxRefreshDiagnostics.pq) | Distinguish model evaluation and source observations | Source timestamps must represent documented events; retain UTC |
| [FxNormalizeAccessMap](FxNormalizeAccessMap.pq) | Validate, normalize and deduplicate authorized UPN/scope rows | Invalid rows fail; authorization, role behavior and principal identity separately tested |

## Calendar and shared lookup design

Build a complete calendar at date grain, explicit years and approved business attributes. For multiple date roles, select the appropriate active relationship or implement a controlled inactive-relationship measure. Separate fiscal period indexes and adjustment rules from a daily date dimension. A period membership table can contain multiple rows per date; do not treat overlapping period values as mutually exclusive. Filter an existing measure with selected membership dates using TREATAS and KEEPFILTERS where intersection is intended. Maintain distinct period keys and approved display order. For small static dimensional lookups, use typed #table values under source control; for business-maintained rules, prefer a governed reference source with owner, effective date and version.

## Source contracts and drift

Use exact name/identity for required entities and fields. Similar names are not proof of equivalent semantics. Only optional fields explicitly classified as safe to omit may be filled with null; distinguish not provided from known zero. Validate type, grain, completeness and source identity separately. Surface alias adaptations and missing optional columns in a diagnostic table. Fail on required schema loss, authorization failure, bad credentials, ambiguous matches and connector errors. Avoid blanket try/otherwise-empty-table masking. When a business-approved optional feed is absent, expose that fact visibly instead of silently presenting incomplete data as complete.

## Incremental loading and time

Implement incremental refresh with typed RangeStart and RangeEnd parameters and one inclusive/exclusive interval (>= RangeStart and < RangeEnd) at the source-filter boundary. Verify query folding or equivalent source-side pruning using the actual connector and service configuration; confirm late-arriving changes, deletes and partition coverage. Historical snapshots should live in appropriately governed immutable/archive storage. Do not use a sentinel date or a fake empty source result to make a historical partition appear valid. Check overlap, gaps and counts independently. A UTC model query evaluation stamp is not proof of upstream or semantic-model refresh completion. Convert datetimezone values explicitly to UTC before storing timezone-less model datetimes; compare like-for-like timestamps and surface missing observations.

## Security and deployment

Normalize identity once using an approved principal format; keep exact scope keys, reject unknown keys, and validate membership before RLS deployment. Missing roles or source credentials must never translate to broader access. Do not infer permission from a successful refresh. Keep the access mapping restricted, test actual service identities, and verify environments with the appropriate credentials without exporting them.

[Microsoft: incremental refresh](https://learn.microsoft.com/en-us/power-bi/connect-data/incremental-refresh-overview) · [DateTimeZone fixed UTC now](https://learn.microsoft.com/en-us/powerquery-m/datetimezone-fixedutcnow)
