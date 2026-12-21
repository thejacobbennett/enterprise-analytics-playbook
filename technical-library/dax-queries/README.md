# Read-only metadata and validation queries

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Run [metadata-inventory.dax](metadata-inventory.dax) in an authorized development model with supported INFO.VIEW functions. This returns technical metadata; avoid exporting it publicly. Run [measure-definition-gaps.dax](measure-definition-gaps.dax) to identify visible measures missing descriptions. Neither query modifies the model. The [documentation toolkit](../../reference-implementations/model-documentation-toolkit/README.md) explains how to consume a restricted inventory.

## Additional components

- [Data quality, security and release evidence](validation-and-security.md)
- [Model integrity tests](model-integrity-tests.dax)
- [Freshness observation tests](freshness-observation-tests.dax)
