# The risk statement and the bow-tie view

## Cause, event and consequence

Every risk is written in three parts, in one or two sentences:

> Because of **cause**, **event** may happen, which would lead to **consequence**.

- **Cause:** a condition that exists now, stated as a fact from the inputs. "The order database runs as one instance with no replica" is a cause; "bad design" is not.
- **Event:** the uncertain thing that might happen. It has not happened yet. "The order database becomes unavailable for more than an hour."
- **Consequence:** the effect on a named objective, in terms the objective's owner uses. "Customers cannot place orders, and the service misses its availability target."

Tests for a good statement:

- The cause is something someone could act on today.
- The event is uncertain. If it is certain or has happened, it is an issue.
- The consequence names the objective and, where the inputs allow, its size in the inputs' own terms. A size not in the inputs is left for `assess` and `quantify`.
- One event per risk. Two events joined by "and" are two risks.

### Rewriting a vague concern

| Vague concern | Written as a risk |
|---|---|
| "The database might fail." | Because the order database runs as one instance with no replica (architecture version 3, section 5), the database may become unavailable for more than an hour, which would stop customers placing orders and breach the 99.9 per cent availability target (TGT-004). Category: technical. |
| "The supplier is slow." | Because the payment provider has delivered two of its last three interface changes late (supplier review, March), the refund interface may arrive after integration testing starts, which would delay the launch by the length of the slip. Category: third party and supplier. |

These examples use an invented online shop.

When a part cannot be stated from the inputs, write the parts that can be, and put a question in place of the missing one: "Consequence: [not in the inputs: which objective does a slow refund affect? Ask the product owner]". Never fill the gap with a plausible guess.

## The bow-tie view

A bow-tie draws one event in the middle, its causes on the left and its consequences on the right:

- **Causes** on the left, each a line into the event.
- **Preventive controls** sit on those lines and stop a cause from producing the event. They reduce likelihood.
- **The event** in the centre.
- **Mitigating controls** sit on the lines to the right and limit the damage once the event happens. They reduce impact.
- **Consequences** on the right.

Use a bow-tie when a risk has several causes or several consequences, or when the question is which controls exist and where the gaps are. Draw it in Mermaid, left to right:

```mermaid
flowchart LR
  C1[Cause: one database instance] --> P1[Preventive: replica, not yet built]
  C2[Cause: untested restore] --> P2[Preventive: monthly restore test]
  P1 --> E((Event: database unavailable over an hour))
  P2 --> E
  E --> M1[Mitigating: order queue holds orders]
  M1 --> K1[Consequence: orders delayed]
  E --> M2[Mitigating: none]
  M2 --> K2[Consequence: availability target missed]
```

A control drawn on the bow-tie is a claim about the design. Mark a control as existing only when an input shows it; a planned control is labelled as planned.
