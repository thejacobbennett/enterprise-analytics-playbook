# Validation and release scope

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

This is an independent professional playbook and engineering reference by Jacob Bennett. The code examples are independently authored source assets inspired by common enterprise patterns. They do not contain source-model artifacts or employer-specific metrics. The reference data are invented. The public repository contains generalized examples only. No employer-specific documentation, raw source files, or proprietary production data are included. No open-source license is granted at this time.

## What was validated locally

- Repository Markdown paths resolve to included files; JSON files parse.
- The synthetic finance generator runs without external packages. Python validation verifies dimension uniqueness, fact grains, foreign keys, cutoff, snapshot reconciliation and exact expected fixture outputs.
- Source-level review against documented DAX function syntax, TMDL view structure and Tabular Editor scripting API. Mutation scripts default to dry-run, with explicit apply and no automatic SaveChanges/deployment. The catalog installer requires audience approval.
- Public-release scan for source-specific identifiers; raw TMDL files, source procedures, production data and screenshots are not included.

- The finance-lab gross margin case and four independent Python unit tests have been executed on regenerated invented fixtures; see [the worked case](reference-implementations/finance-model/defensibility-case.md), [case results](reference-implementations/finance-model/defensibility_results.json), and [CI checks](.github/workflows/analysis-evidence.yml). These validate arithmetic, explicit scope, sensitivities and simulated question-access/error behavior only.

## What has not been validated

There is no Power BI/Analysis Services engine or Tabular Editor runtime in this workspace. No DAX or UDF expression, TMDL import, Power Query function, Tabular Editor script, role behavior or report has been executed in those environments. These are implementation candidates, not certified production code. Follow the fixture's [engine test checklist](reference-implementations/finance-model/TESTS.md) and individual library contracts; confirm the actual version, model features and permissions. Expanded query, UDF, M and TMDL examples include synthetic tests and explicit model contracts; source-level checks do not establish engine execution or visual behavior. The fiscal adapter is intentionally separate from the included calendar-date fixture and needs its own tests. SQL examples need a target SQL database and loaded fixture tables. The separate public applications have documented scope and their own test evidence; see [current portfolio roadmap](reference-implementations/project-roadmap.md). Their existence does not establish end-to-end integration or production validation of this lab.

## Suggested progression

1. Confirm documentation positioning and rights review.
2. Build the synthetic Power BI model, run all query and UDF tests, and record engine/tool versions and evidence.
3. Test C# scripts on disposable models, review dry-run and after-state, check reruns/no duplication, verify authorization and validate rollback.
4. Build a sample documentation report, test consumer roles and package a non-confidential PBIP reference. Add actual report layout and planning demos when complete.
5. Validate and extend the calendar calculation group component, add a supported importable BPA ruleset, and implement CI engine validation when the target environment is available. Adopt semantic versioning and release process after compatibility results.
