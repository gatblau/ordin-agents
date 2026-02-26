# Resiliency patterns

The patterns that contain a failure, what each one costs, and when to use it. Propose a pattern only against a failure mode it contains.

| Pattern | Contains | Use when | Costs |
|---|---|---|---|
| Timeout | A caller waiting for ever on a slow or silent dependency. | Every call across a network. Set it from the latency target, never left at a library default. | A timed out call may still have succeeded; the caller must cope with not knowing. |
| Retry with backoff and jitter | A brief fault in a dependency. | The fault is likely to pass and the operation is idempotent. Back off between attempts and add random spread so many callers do not retry together. | Extra load on a dependency that is already struggling; cap the attempts. |
| Circuit breaker | A caller hammering a dependency that is down. | A dependency fails often enough that waiting on it harms the caller. After repeated failures the breaker stops calls for a while, then lets a few through to test. | The caller needs a fallback while the breaker is open. |
| Bulkhead | One part using up resources another part needs. | Callers of different importance share a pool of threads, connections or capacity. Give each its own share. | Some capacity sits idle. |
| Idempotency | Duplicates from retries and redelivery. | Any operation that can be retried or delivered more than once, above all one that moves money or changes a record. Use a key the caller supplies and remember it. | A store of keys and a window for keeping them. |
| Graceful degradation | Total loss of a capability when a part fails. | Some behaviour matters more than the rest. Keep the core working at lower quality, such as serving cached data or turning off recommendations. | Each degraded mode must be designed and tested. |
| Static stability | Loss of a control plane or a dependency needed only for change. | A tier must keep running in its current state during an outage elsewhere. Provision the capacity ahead of time, so failover needs no new resources. | Capacity paid for before it is needed. |
| Cells | One failure reaching every user. | A large user or tenant base where a fault in one copy should reach only a share. Route each user to one full, independent cell. | More copies to run and a routing layer to keep simple. |
| Redundancy across zones | Loss of one data centre zone. | Every Tier 1 and Tier 2 capability. Run copies in at least two zones of a region. | Cross-zone traffic and capacity for the loss of one zone. |
| Redundancy across regions | Loss of a whole region. | A tier whose recovery objectives a single region cannot meet, or a constraint that requires it. Check residency constraints first: a second region may be in another jurisdiction. | The highest cost and the hardest data consistency choices; see `disaster-recovery.md`. |
| Chaos experiments | Failures nobody has seen. | The patterns above are in place and the team can watch the result. Inject a known fault in a controlled way and check the tier behaves as designed. | Planned time and a way to stop the experiment at once. |

## Notes

- Timeouts, retries and circuit breakers work as a set. A retry with no timeout waits for ever; a retry with no breaker amplifies an outage.
- A pattern the design already has is recorded as current containment, with its section, and is left off the proposals.
- Patterns are named here without a product or a provider's service. The `platform` skill maps them to services.
