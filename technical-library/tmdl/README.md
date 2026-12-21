# TMDL model components

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

Treat TMDL as versioned model metadata. The [UDF scripts](../dax-udfs/README.md) are standalone TMDL view components. For measures, use query-local patterns and save approved definitions in the target PBIP project. Do not copy a full table definition over an existing table with partitions, security or downstream dependencies. The [source-control standards](../../engineering-standards/source-control-and-release.md) describe review and validation. A calculation group containing common calendar transformations is a planned extension; validate precedence, dynamic formats, explicit measures and exclusions for balance or ratio measures.
