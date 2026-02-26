# Failure mode analysis

How to find what can fail in each capability tier, and how far each failure reaches.

## Walking the design

Take each tier in turn, highest first. For each component and each dependency the design names for that tier, ask:

1. What can fail: the component itself, the host it runs on, the zone or region, a dependency it calls, the network between them, the data it holds, a deployment or configuration change, or a load it was not sized for.
2. How the failure shows: an error, a slow answer, no answer, a wrong answer, or lost data.
3. What notices it, and how long that takes.
4. What it reaches: the callers that wait on it, the capabilities that stop, and the users or tenants who see it. This is the blast radius.
5. What contains it today, if the design says.

Name the design section each answer comes from. A dependency the design does not describe is a question for the design's owner, never a guess.

## Failure mode record

| Field | Content |
|---|---|
| Identifier | `FM-<NNN>`, never reused. |
| Tier and capability | Where the failure sits. |
| Failure | What fails, in one sentence. |
| Effect | How it shows and what stops. |
| Blast radius | The callers, capabilities and share of users it reaches. |
| Detection | What notices it and how fast, or "not described". |
| Current containment | What the design already does about it, with the section reference, or "none described". |
| Targets at stake | The target identifiers the failure would break. |

## What to look for first

- **Single points of failure:** one instance, one zone, one region, one database writer, one supplier or one person whose loss stops a tier.
- **Shared fate:** components in different tiers that share a database, a queue, a network path or a control plane, so a Tier 3 failure stops a Tier 1 capability.
- **Synchronous chains:** a request that waits on several services in a row, so the slowest or least available sets the whole chain's behaviour.
- **Correlated change:** a deployment or configuration change applied everywhere at once.
- **Dependencies on a control plane** for normal running, which break static stability.

Each of these found in a Tier 1 or Tier 2 capability is also a risk for the risk manager.
