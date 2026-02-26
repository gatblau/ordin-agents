# Conformance matrix

The table at the centre of a conformance check: what the design is checked against, down the side, and where in the design it is checked, across the top.

## Rows and columns

- **Rows:** every principle (`P-<NN>`), constraint (`CON-<NNN>`) and target (`TGT-<NNN>`) the inputs give, by identifier, in that order. None is left out, including those that turn out not to bear on the design; they are listed once at the end with the reason.
- **Columns:** every section of the design that makes a choice, by the heading the design template gives it, and every ADR, by its number. A section that makes no choice, such as a glossary, is left out and named once.

When the matrix is too wide to read, split it by part of the design, and keep the row list the same in each part.

## Marks

| Mark | Meaning | Evidence it needs |
|---|---|---|
| Conforms | The section or record keeps to the rule. | The section or record, and what in it shows the rule is kept. |
| Conflicts | The section or record breaks the rule. | The section or record, and the line that breaks it, quoted. |
| Not addressed | The section or record should say how it keeps the rule and does not. | The section or record, and why the rule bears on it. |
| Waived | A recorded waiver allows this design to break the rule. | The waiver: who granted it, when, the reason and the review date. |

A cell where the rule does not bear on the section stays empty. Each row needs at least one mark: a rule that bears on nothing in the design is itself a not addressed, against the design as a whole.

## Reading a design for a mark

- Read only what the section commits to. A line such as "data may be replicated for performance" does not conform to a residency constraint unless it also says where the copies stay.
- A diagram counts as evidence when the text around it agrees. When they disagree, quote both and mark the pair conflicts, with a question.
- An ADR conforms only when its Decision does. Rejected alternatives that would have broken a rule are not conflicts.
- A choice that varies by market, tenant or deployment is checked for each one the design names.

## Example

An invented booking service, with two rules and two parts of its design.

| Rule | Architecture overview | ADR-004 |
|---|---|---|
| CON-003 guest records stay in their market's region | Conflicts: "the booking API in each region calls the profile service in the primary region on every request" | |
| P-02 variation by market is configuration | Conforms: "market settings are read from the configuration store" | Conflicts: "the cancellation window is 24 hours in Northmark and 48 in Southmark, set in the booking code" |
