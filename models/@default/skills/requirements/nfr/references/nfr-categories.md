# Non-functional categories

The categories a non-functional need is placed in, what each one is measured with, and who sets the target. A brief may name its own categories; then the brief wins.

The **Target set by** column says whose figure counts. **Architect** means the analyst never sets the figure: it records the need, uses the architect's figure when there is one, and hands the target off when there is not. **Inputs** means the figure comes from the brief, a stakeholder, a contract or a regulation, cited; with none, the requirement is not measurable and becomes a question.

| Category | Covers | Typical measures and units | Target set by |
|---|---|---|---|
| Performance | How quickly the solution responds under a stated load. | Response time at a percentile in milliseconds or seconds; throughput in requests or items per second. | Inputs, within the architect's constraints |
| Scalability | How the solution copes as load or data grows. | Largest load or data volume served within the performance target; time to add capacity. | Architect |
| Availability | How much of the time the solution can be used. | Share of time available in a stated period, as a percentage; planned maintenance windows. | Architect |
| Recoverability | How the solution comes back after a failure. | Recovery time objective in minutes or hours; recovery point objective as the data loss allowed, in minutes. | Architect |
| Security | Protection of assets against threats. | Controls traced to threats in the risk manager's model; results of named security tests. | Risk manager, through the threat model |
| Privacy | Handling of personal data. | Data kept, purposes, retention periods in days, who may see it; the obligations the brief names. | Inputs and the architect's regulatory obligations |
| Compliance | Meeting laws, standards and contracts the brief names. | Each obligation with the evidence that shows it is met. | Architect |
| Operability | How easily people run the solution day to day. | Routine tasks done without specialist help; time to perform a named operation. | Inputs |
| Observability | How well people can see what the solution is doing. | Events and measures recorded; time to find the cause of a named failure. | Inputs, within the architect's constraints |
| Maintainability | How easily the solution can be changed. | Time to make a named kind of change; share of code covered by automated tests. | Inputs, within the architect's constraints |
| Portability | How easily the solution moves to another platform. | Platforms it must run on; effort to move, in days. | Architect |
| Usability | How easily people achieve their goals. | Share of a named group who complete a named task without help; time on task; errors per task. | Inputs |
| Accessibility | Use by people with disabilities. | Conformance level against the accessibility standard the brief names. | Inputs |
| Cost | What the solution costs to run. | Run cost per month or per transaction, in the currency the brief uses. | Inputs; the estimate skill shows run cost |

## Signs a need is not measurable

- It has no unit, or only a comparison ("faster than today") with no figure for today.
- It has no condition: a response time with no load, an availability with no period.
- It names a quality with no task or user ("easy to use").
- It cannot be tested in any environment the project has.

Each of these makes the requirement **not measurable**. It is flagged with a proposed scenario and a question, and it stays out of the accepted set until a person supplies the measure.
