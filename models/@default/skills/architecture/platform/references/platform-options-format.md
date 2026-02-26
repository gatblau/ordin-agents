# Platform options format

The option record and the default layout of `platform-options.md`. A brief can replace either.

## Option record

| Field | Content |
|---|---|
| Identifier | `PLT-<NNN>-<letter>`: the choice number and the option letter, such as `PLT-002-B`, never reused, unless the brief gives its own scheme. |
| Workload | The workload or capability placed, by catalogue identifier where one exists. |
| Family and kind | The family and kind from `service-families.md`. |
| Service | The provider's service as the loaded reference names it, or "Neutral" when no reference is loaded. |
| Meets | The targets, constraints, obligations and principles it meets, by identifier. |
| Strains | The ones it strains or conflicts with, by identifier, with the reason. |
| Resilience scope | One zone, one region, several regions or global, and whether it carries the tier's recovery strategy. |
| Residency | The regions it may use, and any data that may leave them. |
| Practice packs | The packs it fits, by `urn:` identifier. |
| Cost shape | Fixed or growing, and its main cost drivers, with no price. |
| Checks | The questions to check against the provider's current documentation, copied from the reference. |
| Status | `Proposed` until the person who owns the platform decision chooses. A ruled-out option is `Ruled out` with the reason. |

## Layout of the file

1. **Scope and sources.** The inputs read, the provider reference loaded or the reason none was, and what was recalled with its source.
2. **Summary.** A table of choices against their options, with the recommended option for each and the reason in one line.
3. **One section per choice,** such as the compute for the booking service or the main data store: the options as records, the ones ruled out, and the recommendation.
4. **Residency and tenancy.** The regions, the guard rails, the isolation model and the account or project structure.
5. **ADRs drafted,** by number, each with its decision left open.
6. **Open questions,** each in plain language with the options, the trade-off, a recommendation with its reasons, and what stays blocked until it is decided.

## Diagram

When a picture helps, show the workloads placed in their families as a Mermaid diagram inside the Markdown, for example:

```mermaid
flowchart LR
  U[Guests] --> G[API gateway]
  G --> B[Booking service: managed containers]
  B --> D[(Bookings: relational database)]
  B --> Q[Queue]
  Q --> N[Notification worker: functions]
```

The example is an invented hotel booking service, in neutral kinds. Offer a draw.io file only when the brief asks for one.
