# Residency and tenancy

How region choice carries data residency, and how tenants are kept apart.

## Data residency through region choice

1. List every residency constraint and obligation (`CON-`, `OBL-`) with the data it covers and where that data may be stored and processed.
2. Offer only regions inside the permitted area for that data. When a constraint covers backups, logs or copies as well, the recovery region must be permitted too.
3. Name the services that may hold or move data outside the chosen region, such as global services, content delivery caches, support access or managed AI services. For each, say what data reaches it, and mark the provider's current behaviour to check.
4. Enforce the allowed regions with a guard rail on the account or project structure, so a workload cannot be placed outside them.
5. When two markets or jurisdictions need different regions, keep one design and set the region per deployment as configuration, as the `constraints` skill's variation as configuration describes. A code branch per market is never proposed.

## Tenant isolation

| Model | What it is | Suits | Costs |
|---|---|---|---|
| Shared | All tenants share the same services and stores, kept apart by a tenant key in every record and every call. | Many small tenants, low cost per tenant. | A missing tenant check exposes one tenant's data to another; noisy tenants affect the rest. |
| Partly shared | Shared compute; a separate store, schema or key per tenant. | Tenants whose data needs stronger separation than a key. | More stores to run and migrate. |
| Per deployment | A separate copy of the solution per tenant, often in its own account or project. | Tenants with their own residency, certification or contract terms, or very large tenants. | Highest cost per tenant and most operational work; changes roll out per copy. |

When the inputs show different tenant classes, choose the model for each class. The choice is costly to reverse, so it is drafted as an ADR with the decision left open.

## Account or project structure

A default the brief can override: one account or project per environment (production apart from the rest), and one per tenant or jurisdiction where residency or isolation requires it, under one organisation, with central identity, logging and guard rails. Each provider reference names the provider's terms for this.
