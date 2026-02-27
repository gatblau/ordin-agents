# STRIDE per element and per interaction

STRIDE names six kinds of threat. Each one breaks a security property, and the property tells you what a treatment has to restore.

| Category | What the attacker does | Property broken |
|---|---|---|
| Spoofing | Pretends to be another person, system or agent | Authentication |
| Tampering | Changes data or code without the right to | Integrity |
| Repudiation | Denies having done something, and nothing can prove otherwise | Non-repudiation |
| Information disclosure | Reads data they should not see | Confidentiality |
| Denial of service | Stops others from using the service | Availability |
| Elevation of privilege | Gains rights they were not given | Authorisation |

## Per element

Not every category applies to every element type. Work through the ones that do:

| Element type | Categories that apply |
|---|---|
| External entity | Spoofing, repudiation |
| Process | All six |
| Data store | Tampering, information disclosure, denial of service; repudiation when the store holds logs or audit records |
| Data flow | Tampering, information disclosure, denial of service |

For each element and each category that applies, ask what would have to be true for the threat to happen. If the inputs show it cannot happen, write one line saying why and cite the design. Otherwise write a threat record.

## Per interaction

Every flow that crosses a trust boundary is examined as an interaction: the sender, the flow and the receiver together. For each one ask:

- Can the receiver tell who sent it? (spoofing)
- Can the content be changed on the way or before it is sent? (tampering)
- Is there a record that it was sent and received? (repudiation)
- Can someone outside read it on the way? (information disclosure)
- Can the sender flood the receiver, or the flow be cut? (denial of service)
- Can content sent across the boundary make the receiver act with more rights than the sender has? (elevation of privilege)

A boundary crossing with no threat records at all is checked a second time. It is rare for a crossing to have none.

## Writing the threat itself

A threat names an actor, what they do and what it harms: "A customer changes the order identifier in the request and reads another customer's order." A missing control on its own, such as "no rate limit", is a precondition, and goes in the record's preconditions.
