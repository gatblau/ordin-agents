# Inputs from the risk manager

The security architecture starts from what the risk manager produced. This file says what each input is, what to take from it, and what to do when it is missing or out of date.

## What arrives

| Input | What to take from it |
|---|---|
| Threat model | The architecture document and version it models; each threat's identifier, the element or boundary it sits on, its category and its proposed treatment. |
| Zone model | Each security zone, its trust level, the flows allowed and denied between zones, and where each element sits. |
| Trust boundaries | Each place where trust, privilege or ownership changes, and the flows that cross it. |
| Security requirements | Each requirement's identifier, its statement, the threat or threats it treats, its acceptance criteria and its verification method. Requirements usually arrive in the requirements catalogue's entry form, with catalogue identifiers. |

Keep every identifier exactly as the risk manager's documents give it. The architect never renumbers a threat or a requirement, and never writes its own.

## When something is missing or stale

- **No requirements and no threat model:** stop and ask for them, naming the risk manager. Design nothing.
- **Requirements without a threat model:** design against the requirements, record each requirement's threat as "not given", and ask the risk manager for the model.
- **A threat model without requirements:** design no control. Ask the risk manager to derive the requirements; a threat's proposed treatment is not yet a requirement.
- **A threat model for an older architecture version:** say which version it covers and which the design is, and ask whether to proceed against the modelled version or wait for a new model. Controls designed against a stale model are marked as such.
- **A component the zone model does not place:** list it with a question for the risk manager. Do not place it.

## Concerns the architect notices

While designing, the architect may see something that looks like a threat the model does not hold, such as a new flow across a boundary in a later design version. Record it in the hand-offs for the risk manager, with the design section that shows it. It is not a threat until the risk manager models it, and no control is designed for it until a requirement follows.
