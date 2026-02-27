# The threat record

Each threat is written as one record. The fields below are the ones the architect's security skill reads, so every one is filled or marked empty with a reason. Names are kept as written here, so the record can be read without a mapping.

## Fields

| Field | Content |
|---|---|
| Identifier | `THR-<NNN>` by default, or the brief's scheme. Never reused. |
| Element or boundary | The element identifier (`P2`, `F4`) or the boundary identifier (`TB1`) the threat sits on. |
| Category | The STRIDE category, or `LINDDUN` with its kind, or the AI threat name. |
| Property broken | Authentication, integrity, non-repudiation, confidentiality, availability or authorisation, or the privacy property. |
| Description | Who does what, and what it harms, in one or two sentences. |
| Preconditions | What must be true for the threat to happen, each cited to the design or the inputs. |
| Existing controls | Controls the design or inputs say are present, by name and source. No claim is made that they work; that is `assess`'s question. |
| Likelihood and impact | Proposed ratings on the scales in use, marked "proposed", each with its reason from the inputs. Empty, with "for assess", when the inputs give no basis. |
| Proposed treatment | Reduce, avoid, transfer or accept, and for reduce, the outcome a requirement must secure. |
| Status | `Open`, or `Retired` with the version that removed it. |

## The proposed treatment

A proposed treatment states the outcome that must become true and leaves the means to the architect. "Each order request is tied to the signed-in customer, and the service returns only that customer's orders" is a treatment. "Add an API gateway policy" is a control design and belongs to the architect. `secreqs` turns each reduce treatment into one or more testable requirements.

A treatment of accept or transfer is only ever proposed. A person decides it, through the register.

## Example

An invented online shop.

```markdown
### THR-007
- Element or boundary: F1 (crosses TB1, internet to edge)
- Category: Information disclosure
- Property broken: confidentiality
- Description: A signed-in customer changes the order number in an order request and reads another customer's order, including their address.
- Preconditions: The public API takes the order number from the request (architecture v3, section 6.2). The design does not say the API checks that the order belongs to the caller.
- Existing controls: Customers sign in before calling the API (architecture v3, section 7).
- Likelihood and impact: empty, for assess.
- Proposed treatment: Reduce. The API returns an order only to the customer it belongs to.
- Status: Open
```
