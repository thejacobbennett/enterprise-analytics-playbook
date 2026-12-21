# Model quality rule specification

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

| Rule | Scope | Severity | Exception or required evidence |
|---|---|---|---|
| Visible measure lacks business description | Measures | Review | Approved documentation elsewhere or add description |
| Measure lacks intentional format | Measures | Review | Dynamic format or deliberate text output |
| Key candidate has automatic summarization | Columns | Review | Confirm technical role; no automatic fix |
| Bidirectional relationship | Relationships | Review | Justify bridge/security behavior and test ambiguity |
| Fact grain undocumented | Tables | Required review | Owner-approved grain statement |
| Unmapped source transaction | Data | Block release when material | Reconcile and approve handling |
| RLS/OLS test absent for sensitive asset | Model | Block release | Authorized identity test evidence |
| DAX function incompatible with target engine | Functions | Block release | Supported version and execution test |

Only metadata-presence checks are automated by the starter scripts. Data, security and behavior require actual engine and consumer tests.
