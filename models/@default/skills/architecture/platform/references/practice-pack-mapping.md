# Practice pack mapping

Each platform choice names the architecture practice packs that describe how software built on it is shaped. The packs name no language, store or provider, so the same pack applies on any platform. Map by the pack's `urn:` identifier.

| Practice pack | Fits choices such as |
|---|---|
| `urn:ordin:default:practice-packs:architecture:serverless` | Functions bound to events, with state kept outside. |
| `urn:ordin:default:practice-packs:architecture:request-response` | Managed containers or orchestration behind an API gateway, with synchronous calls between services. |
| `urn:ordin:default:practice-packs:architecture:event-driven` | Services joined by an event bus, a queue or publish and subscribe. |
| `urn:ordin:default:practice-packs:architecture:pipeline-stream` | An event stream feeding processing stages. |
| `urn:ordin:default:practice-packs:architecture:saga-orchestration` | A workflow running a multi-step process with compensation. |
| `urn:ordin:default:practice-packs:architecture:cqrs-event-sourcing` | A store of events as the record, with read models built from it, such as a ledger with a full history. |
| `urn:ordin:default:practice-packs:architecture:hexagonal` | Any choice where the domain must not depend on the provider's services, to keep the exit cost low. |
| `urn:ordin:default:practice-packs:architecture:modular-monolith` | One deployable on managed containers or virtual machines, with modules owning their own tables. |

## How to map

- Name every pack that applies; a choice often fits two, such as functions joined by an event bus (serverless and event-driven).
- Say which part of the option each pack covers.
- When no pack fits a choice, say so. The pack list is the person's to extend; the skill proposes no new pack.
- The packs are offered to the software engineer as a choice. The mapping says which fit; the person chooses.
