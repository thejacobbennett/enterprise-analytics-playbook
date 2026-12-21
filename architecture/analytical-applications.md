# Analytical application reference architecture

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

A report is appropriate when users primarily consume, explore and communicate insight. A purpose-built analytical application can be appropriate when users must submit plans, validate transactions, manage workflows, annotate decisions or perform controlled writeback.

## Design

```mermaid
flowchart TD
    U["Authorized user"] --> A["Analytical application"]
    A --> R["Read via governed model or API"]
    R --> D["Approved actuals and business measures"]
    A --> W["Identity-aware write service"]
    W --> V{"Validate input and authorization"}
    V -->|Rejected| A
    V -->|Accepted| P["Versioned planning or scenario store"]
    P --> G["Approval and audit"]
    G --> O["Approved plan or forecast"]
    O --> R
```

The write service changes controlled planning state, not the historical actuals underneath the model. Integrate approved planning outputs through supported interfaces; enforce permissions for both read and write.

- Keep governed read semantics in reusable models and curate the writeback boundary separately. Avoid embedding write credentials or code that bypasses authorization in reports or clients.
- Use identity-aware backend services, input validation, server-side authorization, auditing and versioned scenario state. Explicitly distinguish draft, submitted, approved and published status.
- For planning, preserve baseline version, business-level overrides, allocation rules, currency and units. Validate balancing, concurrency and approval rules; calculate forecast outputs against a documented cutoff.
- Offer consistent business navigation, accessibility and discoverability across reports and applications. Integrate with approved distribution rather than scattering links without ownership.
- Evaluate performance, offline behavior, support, security and data lineage before choosing client frameworks or platform-native application capabilities.

The reference application portfolio is an opportunity to demonstrate this approach with synthetic data rather than publish production implementations.


[Return to portfolio](../README.md)
