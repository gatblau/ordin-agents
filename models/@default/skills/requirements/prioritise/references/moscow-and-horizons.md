# MoSCoW and horizons

The default method. A brief may name another scale or its own releases; then the brief wins, and these rules apply only where the brief is silent.

## MoSCoW rules

| Code | Test | Typical reason |
|---|---|---|
| **Must** | Without it, the horizon cannot launch: it is illegal, unsafe, or a main journey cannot be completed. | "Required by <regulation> for launch"; "Customers cannot complete checkout without it." |
| **Should** | Important, and painful to leave out, but the horizon still works without it, perhaps with a manual workaround. | "Staff can do this by hand for the first months." |
| **Could** | Wanted, and included only if time allows after the Musts and Shoulds. | "Asked for by one stakeholder; nothing depends on it." |
| **Won't this time** | Agreed to be left out of this horizon. It stays in the catalogue for a later one. | "Out of scope for the first release by the brief, section 2." |

Rules to apply:

- **Ask the launch question for every Must.** "If this were missing on launch day, would we still launch?" If the answer is yes, it is not a Must.
- **Keep Musts to a stated share of effort.** The brief sets the share; a common choice is no more than about 60% of the horizon's effort, which leaves room for Shoulds and Coulds to absorb a late surprise. With no share in the brief, propose one as an open question and report the share the proposed Musts take.
- **A priority belongs to a horizon.** An entry can be Won't this time in H1 and Must in H2. Write the horizon beside the priority.
- **Preserved behaviour is not automatically Must.** A Must preserve behaviour from an as-built design is Must only when its reason (a test, a contract, a regulation, a person) makes it a launch blocker.
- **Observed behaviour is at most Should** until a person confirms it is required.
- **Gaps items have no priority.** They are open questions.

## Horizons

With no horizons in the brief, use three:

- **H1, minimum viable product:** the smallest release in which real users complete the main journeys end to end.
- **H2, target product:** the release that meets the brief's stated goals.
- **H3, enhanced product:** what improves on the goals, once H2 is in use.

When the brief names releases with dates or themes, use them in place of these, in the brief's order, and say so.

## Thin end to end slices

H1 is built from slices, each a narrow path through every part of the solution that a real user can complete:

1. List the main journeys the inputs describe ("find a product, buy it, track it").
2. For each journey, pick the simplest version that still gets a user from start to finish: one payment method, one delivery option, one user type.
3. The entries that slice needs are proposed Must for H1. Everything that widens the slice (more methods, more options, more user types) is proposed for a later horizon unless a regulation or the brief requires it at launch.
4. A slice that needs an entry the catalogue lacks is a gap: record it as an open question, never as a new entry.

A first horizon built as complete layers one at a time (every screen, then every service) is not a minimum viable product. Flag a brief that asks for that as a decision for a person.

## Dependencies

- An entry depends on another when it cannot be used or tested without it.
- Record each dependency in the horizon plan.
- An entry goes in the same horizon as, or a later horizon than, everything it depends on. When a proposed priority breaks this, record a conflict with both entries and propose either raising the dependency or lowering the dependent entry, with reasons.
