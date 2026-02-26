# Constraint, requirement or assumption

Every limit in the inputs is sorted into one of three kinds before it is recorded. Each kind goes to a different place.

| Kind | Test | Where it goes |
|---|---|---|
| Constraint | Someone outside the project set it, the project cannot change it, and the solution must work within it. It names a source. | The constraint list in `constraints.md`. |
| Requirement | It says what the solution must do or how well, and the project could negotiate it with whoever asked. | A need for the requirements analyst, with its source. It is not recorded as a constraint. |
| Assumption | The work goes on as if it were true, but no one has confirmed it and no document states it. | The assumptions section of `constraints.md`, with who can confirm it. |

## Telling them apart

- "The solution must keep booking records for five years, as the retention policy (section 4) requires" is a constraint: the policy sets it and the project cannot change it.
- "Guests must be able to change a booking online" is a requirement: it says what the solution does, and the business could agree to change it.
- "The partner's interface will still accept the current message format next year" is an assumption until the partner confirms it in writing.

A limit can move between kinds. An assumption that a person confirms in a document becomes a constraint with that document as its source. A requirement that a regulation makes binding becomes a constraint once the obligation is in the register.

## Assumptions

Each assumption is written with an identifier `ASM-<NNN>`, the statement, why the work needs it, who can confirm it, and what changes if it turns out false. An assumption never becomes a constraint until someone confirms it, and it stays in the open questions until then.
