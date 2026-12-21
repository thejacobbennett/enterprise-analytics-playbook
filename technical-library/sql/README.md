# SQL validation patterns

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

[ledger-reconciliation.sql](ledger-reconciliation.sql) uses the synthetic CSV contract loaded into a database as Ledger and Account. The queries are ANSI-style and use simple joins/aggregations; adapt date and type syntax to your SQL engine. Validate uniqueness and orphaned mappings before reconciliation. These are read-only checks, not production ingestion.
