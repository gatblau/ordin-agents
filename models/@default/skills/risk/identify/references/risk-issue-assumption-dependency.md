# Risk, issue, assumption and dependency

Inputs and workshops mix four kinds of item. Only risks go to the risk register. Sort each item with these tests, in this order:

| Kind | Test | Where it goes |
|---|---|---|
| Issue | It has happened, or it is certain to happen. There is no likelihood left to rate. | The issue log, owned by the delivery lead. List it apart with a proposed owner. |
| Dependency | The programme needs something from someone outside its control: a supplier delivery, another team's release, a decision by a board. | The dependency list. The chance that the dependency is late or wrong is a risk, written separately with the dependency as its cause. |
| Assumption | Something the plan treats as true without proof: a volume, a rate, a date, a behaviour. | The assumption list, with who could confirm it. The chance that the assumption is false is a risk, written separately with the assumption as its cause. |
| Risk | An uncertain event that would affect an objective. | The register, in the three-part form. |

Examples, from an invented booking system:

- "The hotel feed has been down since Tuesday." Issue.
- "We need the payments team's new refund interface by June." Dependency; the risk is "Because the refund interface is owned by another team with no agreed date, it may arrive after June, which would delay the launch."
- "We assume 40 bookings a second at peak." Assumption; the risk is "Because the peak load figure comes from one estimate and no measurement, real peak load may be higher, which would slow confirmations beyond the target."

## When a risk becomes an issue

When the event happens, the risk becomes an issue. The register entry is not deleted: `register` closes it with the reason "occurred", and links it to the issue. The `identify` skill only notes, when an input shows a risk has occurred, that the entry should move, and hands that to `register`.
