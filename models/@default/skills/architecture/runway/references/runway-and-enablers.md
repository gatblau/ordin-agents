# Runway and enablers

What architectural runway is, the kinds of enabler that build it, and the balance it strikes. The concepts follow SAFe, described here in our own words.

## Intentional architecture and emergent design

Some structure is decided ahead because changing it later is expensive: the data model's core, the identity approach, how services talk to each other, where data may live. This is intentional architecture. The rest is left to emerge as teams build features and learn. A runway plan names the intentional part, and only that part, release by release. Planning everything ahead wastes work on needs that change; planning nothing leaves teams to rebuild foundations under live features.

## Runway

Runway is the set of enablers already in place that lets the next features be built without a redesign first. Each feature uses some of it up. Each enabler adds to it. A healthy plan keeps enough runway for the next release or two, and no more, because runway built far ahead of need is built on guesses.

## Enabler types

| Type | What it delivers | Example |
|---|---|---|
| Architecture | Structure that features build on: a service boundary, an integration approach, a data model's core, an extension point. | An event stream that later order features publish to. |
| Infrastructure | The platform and environments features run on: environments, pipelines, observability, recovery. | A second location for the warm standby a Tier 1 capability needs. |
| Compliance | What a constraint or obligation requires before a feature may go live: audit trails, retention, consent, evidence. | An audit log that cannot be changed, required before payments go live. Names its constraint or obligation identifier. |
| Exploration | Learning that reduces uncertainty before a decision: a spike, a prototype, a proof of concept. | A one week test of whether the chosen store meets the latency target at peak load. |

An exploration enabler ends in a decision or a finding by a stated release, never in production code.

## Where enablers come from

- Features in the catalogue that cannot be built on what exists.
- Targets the current design cannot meet, from the `drivers` skill and the resilience assessment.
- Constraints and obligations that must be met before a capability goes live.
- Controls in the security architecture.
- ADRs whose consequences need building.
- Open decisions that need exploration first.

Each source is cited by identifier in the enabler record.
