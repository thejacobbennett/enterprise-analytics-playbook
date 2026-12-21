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

| Table or visible business column lacks description | Tables / columns | Review | Approved dictionary or documentation |
| Calendar used for classic time intelligence lacks validated date contract | Dates | Required review | Marked calendar, unique continuous days, active relationship |
| Relationship key types differ or grain is mismatched | Relationships | Block release | Compatible types and verified cardinality |
| Raw technical key visible to consumers | Columns | Review | Hide if unnecessary; hiding is not security |
| Numeric nonadditive field has default Sum | Columns | Review | Intentional aggregation or explicit measure |
| Currency or quantity display lacks governed format / unit | Measures | Review | Explicit reporting currency and units |
| Measures lack organized display folders | Measures | Review | Consistent documented navigation or small-model exception |
| Required source observation / optional-feed status absent | Data | Required review | Document source freshness meaning and diagnostics |
| Access map has invalid principals or scope keys | Data / roles | Block release | Reject invalid rows; test unknown identity and additive role behavior |
| Reusable source lacks compatibility and test evidence | Release | Block production adoption | Target tool/engine version, test result and rollback |

Only metadata-presence checks are automated by the starter scripts. Data, security and behavior require actual engine and consumer tests.
