# Severity

Each conflict and each not addressed gets one severity. The brief's own scale wins over this one.

| Severity | Meaning | Typical cases |
|---|---|---|
| Blocking | The design cannot be approved as it stands. | A conflict with a constraint, because a constraint is a limit the project did not choose. A conflict with a Tier 1 target. A conflict with a regulatory constraint, always. |
| Major | The design should not be approved until the finding is fixed, waived or explained by an ADR. | A conflict with a principle. A conflict with a target below Tier 1. A constraint not addressed. |
| Minor | The design can go ahead, and the finding is fixed in a later revision. | A principle or target not addressed where the design gives enough to judge that it is probably kept. |

## Rules for grading

- Grade the finding by the rule it breaks and the harm that follows, never by how hard it is to fix.
- A conflict with a regulatory constraint is always blocking. Only a person can say otherwise, through a waiver.
- When the same rule is broken in several places, each place is its own finding with its own severity. They are listed together, never merged into one.
- When a severity depends on a fact the inputs do not give, such as which tier a capability is in, grade it as the higher one, say why, and ask.
- Lens findings carry no severity. They are advice unless a principle, constraint or target makes them a conflict, and then they are graded as that conflict.
