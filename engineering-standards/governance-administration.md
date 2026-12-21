# Governance, security and Power BI administration

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

This is the technical administration companion to [Enterprise Data Governance & Stewardship](../strategy/data-governance.md), which defines the enterprise-level decision rights, roles, standards and controls this runbook helps implement.

## Ownership and workspaces

Create named owners for platform, data domain, semantic model and reports. Workspaces are collaboration and lifecycle boundaries, not substitutes for model security. Production assets should have durable team ownership, defined support and appropriate capacity allocation rather than dependence on a personal workspace.

| Need | Preferred control |
|---|---|
| Development collaboration | Scoped workspace roles and development environment |
| Broad report consumption | App or approved distribution with appropriate audience |
| Reusable model development | Deliberately granted Build permission |
| Restrict rows | RLS model roles and tested identity mappings |
| Restrict sensitive objects | OLS or separate appropriately secured model |
| Protect backend data | Source and platform permissions, service identity governance |

Prefer managed identity groups and documented ownership over individual grants where feasible. Evaluate guest users, service principals, sharing links, export and reshare permissions according to organizational policy. Avoid blanket assertions that all sharing links are unsafe; the allowed link types, identities and conditions determine exposure. Hiding objects is not a security boundary. RLS does not constrain workspace Admin, Member or Contributor roles in the same way as Viewer users; test using a representative consumer identity, not just an administrator.

## Administration runbook

1. Provision workspace by owner, environment, capacity and intended domain; record lifecycle and security classifications.
2. Configure identity, gateway/cloud connection, credentials lifecycle and source permissions. Test model and source authorization independently.
3. Define refresh and data freshness expectations. Track upstream freshness, model processing and report availability separately. A pure thin report does not import a separate dataset, but local composite models may require processing or refresh.
4. Publish through release approval; review artifact permissions, app audiences, Build, export, reshare and subscription behavior. Verify consumer access and support link.
5. Monitor incidents, refresh failures, capacity pressure, performance and usage. Assign owners and prioritization. Maintain a known-issue list; communicate stale data and avoid silent failures.
6. Review group membership, role mappings, inactive content and access periodically. Retire after impact analysis, owner approval and notification.

Do not store sensitive role memberships, connection strings, exported user-level activity, or underlying proprietary expressions in public assets. Keep technical diagnostics restricted. For AI-assisted access, enforce the same underlying authorization and evaluate leakage through generated responses and metadata.

References: [Row-level security](https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security), [Object-level security](https://learn.microsoft.com/en-us/power-bi/enterprise/service-admin-ols), [Power BI implementation planning](https://learn.microsoft.com/en-us/power-bi/guidance/powerbi-implementation-planning-introduction).


[Return to portfolio](../README.md)
