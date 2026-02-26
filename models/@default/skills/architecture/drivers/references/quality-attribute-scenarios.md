# Quality-attribute scenarios

Each significant quality need is written as a scenario in six parts, so that it can be tested and so that two people read it the same way.

| Part | Content |
|---|---|
| Source | Who or what causes the event: a customer, an operator, another system, an attacker, a failure. |
| Stimulus | What happens: a request, a burst of load, a failed component, a change to make. |
| Environment | The conditions at the time: normal running, peak season, one region lost, during a release. |
| Artefact | The part of the solution that receives the stimulus: a capability, a service, a data store, the whole system. |
| Response | What the solution does. |
| Response measure | How the response is measured, with a figure and a unit, or the identifier of the target that gives it. |

## Identifiers and trace

Each scenario has an identifier `QAS-<NNN>` and names the catalogue identifiers it comes from. When the measure is a target, the scenario names the target's identifier (`TGT-<NNN>`) and the figure lives in the target, so it is written once.

## Example

This scenario is for an invented booking system whose guests book through its web site, and it traces to two catalogue entries.

```yaml
- id: QAS-003
  sources: [BOOK-RES-004, BOOK-RES-011]
  source: Guests booking through the web site
  stimulus: Three times the usual number of booking requests in one hour
  environment: Peak season, all regions working
  artefact: Reservation capability
  response: Every request is accepted or refused with a reason, and every accepted booking is kept
  measure: TGT-002 (latency) and TGT-003 (throughput)
```
