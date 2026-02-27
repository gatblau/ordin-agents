# Security zones and trust boundaries

A security zone groups elements that share a level of trust and the same rules for what may reach them. A trust boundary is a line where trust, privilege or ownership changes. Threats gather at boundaries, so every flow that crosses one is examined on its own.

## The default zone model

The zones below are a default. When the brief or the organisation gives its own zone model, that model replaces this one entirely, and the threat model says which was used.

| Zone | Trust level | What sits in it |
|---|---|---|
| Internet | None | Anything on the public internet, including customers' devices |
| Edge | Low | What accepts traffic from the internet: gateways, load balancers, content filters |
| Presentation | Low to medium | What renders or serves the user interface |
| Application | Medium | Services that carry the business logic |
| Data | High | Databases, file stores, queues and caches holding business data |
| Management | Highest | Administration, deployment, monitoring and the stores of keys and secrets |
| Partner or third party | Set per partner | Systems another organisation runs and the solution exchanges data with |
| AI agent | Set per agent, never higher than the people it acts for | AI agents, the tools they call and the models behind them |

## Placing an element

- Place each element by its exposure. The team that runs it does not decide its zone. A service reachable from the internet belongs at the edge or behind it, whatever it is called.
- An element that holds data of two trust levels is placed in the higher zone, or flagged for the architect to split.
- An AI agent gets its own zone, because it reads content it cannot trust and may act on it. Its trust level is no higher than that of the people it acts for, and its tools sit where the data they touch sits.
- An element the design does not let you place is listed with a question for the architect, never placed by guess.

## Allowed and denied flows

Write a table of the flows between zones that the design shows, and mark each allowed or denied. A flow the design shows that the zone rules would deny is a finding: record it as a threat at that boundary and as a question for the architect. The default rules:

- Traffic from the internet reaches the edge only.
- Each zone talks to the zones next to it in trust, through a defined interface. A flow that skips a zone, such as the internet reaching the data zone, is denied.
- The management zone reaches into every zone; no other zone starts a flow into it.
- Partner and AI agent zones reach only the interfaces named for them.

## Trust boundaries

Draw a boundary wherever trust, privilege or ownership changes: between zones, between two tenants in one zone, between a process running with a person's rights and one running with a service's rights, and between the organisation and a partner. List each boundary with an identifier, such as `TB1`, and the flows that cross it. In the Mermaid diagram each boundary is a subgraph.
