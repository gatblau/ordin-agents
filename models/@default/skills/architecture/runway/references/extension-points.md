# Extension points and the target architecture

How to make sure the first releases do not block what later horizons need, without building those needs now.

## Reading the target

Read the target architecture, the ADRs and the catalogue entries in later horizons. For each later need, ask whether a choice in the first release would make it expensive: a data model with no room for a second currency, a single-tenant database where tenants are coming, an identity scheme with no room for partners, a service that assumes one jurisdiction.

## Extension points

An extension point is a place in the design kept open for a later need. Name it, say which later catalogue identifiers will use it, and say what the first release must do or avoid to keep it open. Do not design it: the software engineer decides how, and builds it when its horizon comes.

| Field | Content |
|---|---|
| Identifier | `EXT-<NN>`. |
| Name | A short noun phrase. |
| Where | The design element it sits on, with the section. |
| Later needs | The catalogue identifiers in later horizons that will use it, with their horizon. |
| Keep open by | What the early releases must do or avoid, in one or two sentences. |
| Cost now | What keeping it open costs in the early releases, if anything. |

## Not blocking without overbuilding

Keeping a door open usually costs little: a field that allows more than one value, an interface between two services where a direct call would tie them together, a tenant identifier on every record. Building the later need now costs a lot and is often wrong by the time it is needed. Prefer the cheap opening, and record the choice with the reasoning when it is not obvious.
