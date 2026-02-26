# Targets

How each measurable target is set, what it must state, and where its figure comes from.

## Target format

| Field | Content |
|---|---|
| Identifier | `TGT-<NNN>`, never reused. |
| Kind | One of the kinds below. |
| Statement | The target in one sentence, with every condition the kind requires. |
| Figure and unit | The number and its unit, in the brief's currency for cost. |
| Applies to | The capability or tier it covers. |
| Traces to | The catalogue identifiers it serves, and any scenario, constraint or principle. Never empty. |
| Figure source | The input and section the figure comes from, or "Assumption" with the reasoning behind the proposed figure. |
| Status | `Draft`, `Assumption` (the figure is proposed and waits for a person), `Agreed` (a person has set it). Only a person moves a target to Agreed. |

## Kinds and what each must state

| Kind | Must state |
|---|---|
| Availability | The share of time, the window it is measured over, how an outage is counted, and the error budget that follows. 99.9 per cent over 30 days allows about 43 minutes of failure in that window. |
| Latency | The percentile (such as the 95th and the 99th), the time, the operation, and the load it holds under. A latency with no percentile or no load is not a target. |
| Throughput and peak load | The rate the solution sustains, the peak it must absorb, and the shape of the peak: how high, how fast it arrives, how long it lasts, and when in the day or year it comes. |
| Recovery | The recovery time objective and recovery point objective for each capability tier. |
| Data retention | How long each kind of data is kept and how it is disposed of, with the constraint or obligation identifier that sets it. |
| Cost | Run cost per user, per transaction or per month, in the brief's currency, at a stated load. |

## Capability tiers

Tiers group capabilities that share recovery and availability targets because losing them causes similar harm. The default is three tiers, which a brief can change:

| Tier | Meaning | Typical figures to propose, as assumptions, when the inputs give none |
|---|---|---|
| Tier 1 | Losing it stops the business or breaks a legal duty within hours. | Recovery time under one hour, recovery point under five minutes. |
| Tier 2 | Losing it hurts customers or staff but has a workaround for a day. | Recovery time under eight hours, recovery point under one hour. |
| Tier 3 | Losing it for a few days causes inconvenience only. | Recovery time under three days, recovery point under one day. |

A business impact analysis in the inputs sets each capability's tier. With none, the tier is an assumption with its reason and a question.

## When the inputs give no figure

1. Propose a figure, mark the target Assumption, and give the reasoning: the tier, a comparable figure in the inputs, or the catalogue entry's priority.
2. Write a question naming who can set the figure and what changes in the design if it is set higher or lower.
3. Leave the target at Assumption until a person sets it. The requirements analyst uses an Assumption figure only with that mark.

A cost figure, a price or a provider limit is never proposed from memory. When the inputs give none, the target states the measure and leaves the figure as an open question.
