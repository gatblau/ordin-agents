# Cross-jurisdiction comparison

How to compare obligations across the jurisdictions in scope, and how each difference reaches the design as configuration or policy.

## The matrix

Rows are obligation topics (for example record retention for booking changes, or incident notice to the regulator). Columns are the jurisdictions. Each cell holds the obligation ID, the value the source sets (period, deadline, threshold, format) and its Verified state. Below the matrix, each topic is classed:

| Class | Meaning |
|---|---|
| Common baseline | Every jurisdiction sets the same obligation and value. |
| Stricter variant | Every jurisdiction sets the obligation, and one or more sets a stricter value. |
| Local only | Only some jurisdictions set the obligation. |
| Conflict | Meeting one jurisdiction's obligation breaks another's. |

## Highest common denominator or per-jurisdiction values

For each stricter variant, state the two options and their trade-off:

- **Highest common denominator.** Apply the strictest value everywhere. One behaviour to build and test; the cost is applying a stricter rule where it is not required, which can itself break a rule (data kept longer than a jurisdiction allows is a common case) or cost money.
- **Per-jurisdiction values.** Apply each jurisdiction's own value. Each market gets exactly what its rules ask; the cost is a parameter to maintain and test per jurisdiction.

Recommend one with reasons, and leave the choice to a person. When the strictest value would break another jurisdiction's rule, the highest common denominator is not an option and the comparison says why.

## Differences become parameters

Each difference is named as a configuration or policy parameter: a name, its meaning, its unit, one value per jurisdiction with the obligation ID behind each value, and who may change it. For example:

| Parameter | Unit | Jurisdiction A | Jurisdiction B |
|---|---|---|---|
| `booking_change_retention` | years from the change | 5 (OBL-A-007) | 7 (OBL-B-012) |

A rule written into the code once per jurisdiction is never proposed: adding a market or a rule change would then need a code change and a release. The parameter list passes to the `constraints` skill as a variation-as-configuration constraint.

## Conflicts

A conflict is recorded with both obligation IDs and their sources, and goes to Open questions for a qualified person. The comparison may list ways out (separate deployments, separate legal entities, withdrawing an activity from one place) as options with trade-offs. It does not choose between them.
