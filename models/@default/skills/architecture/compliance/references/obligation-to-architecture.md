# From obligation to architecture

How each obligation reaches the design and how the trace is kept.

## What an obligation turns into

| Derived item | When | Where it goes |
|---|---|---|
| Constraint | The obligation limits design choices: where data lives, what must be recorded, who may approve. | The `constraints` skill, keeping the obligation ID as its source. |
| Control | A measure in the design, a process or a check meets the obligation. | `compliance-traceability.md`, with the design element or process that holds it. |
| Requirement | The solution must do something it does not yet do: produce a report, keep a record, ask for consent. | Recorded as a need for the requirements analyst, with the obligation ID. |
| ADR | Meeting the obligation forces a choice between options. | Raised as a need for an ADR in the shape `design-template.md` in the `designgen` skill's references gives. |

One obligation often yields several items. Each item keeps the obligation ID.

## Compliance by design

When the brief asks for direction on a new design, these are the usual controls to consider. Each one is proposed only when an obligation in the register calls for it, and names that obligation:

- audit trails of who did what and when
- records that cannot be altered once written, with a stated retention
- consent captured, stored and withdrawable, where consent is the legal basis
- separation of duties for approvals the rules name
- keeping only the data each purpose needs, for as long as the rules allow
- reporting interfaces that produce each required report from kept data
- configuration parameters for every value that differs between jurisdictions

## The trace

`compliance-traceability.md` holds one row per obligation:

| Obligation | Constraint | Requirement | Design element or ADR | Control | Evidence | State |
|---|---|---|---|---|---|---|

The **Evidence** column names what would show the control works: a test result, a log extract, a report, an audit finding. The **State** column reads Addressed, Partly addressed, Not addressed or Open question. Addressed means a control is in place that addresses the obligation; it never means compliant. Every row that is not Addressed is a gap and appears in the reply.
