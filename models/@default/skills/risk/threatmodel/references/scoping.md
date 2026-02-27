# Scoping a threat model

A threat model covers one version of one architecture. Scoping writes down what that is, what is worth protecting, who could act against it, and what the model takes as given. Everything later in the model points back to these lines.

## The architecture and its version

- Name the architecture document by its title and file, and the version it carries. When the document has no version, the model cannot start: ask the architect to give it one.
- Name the ADRs the model read, each by identifier. A decision recorded after the version modelled is outside the model until it is re-run.
- Write the date the model was made.

## What is in and out of scope

- List the elements in scope, by the names the design uses.
- List what is out of scope and why: a shared platform modelled elsewhere, a supplier's internal systems, a part the design has not reached yet. An out-of-scope element that exchanges data with an in-scope one still appears in the diagram as an external entity, because the flow between them can be threatened.

## Assets

An asset is something of value that a threat could harm. List each with the property that matters most for it:

| Asset | What matters | Where it lives |
|---|---|---|
| Customer records | Confidentiality, integrity | Customer database |
| Payment authorisation | Integrity, non-repudiation | Payment flow to the provider |
| Order service | Availability | Application zone |

The rows use an invented online shop. Assets include data, functions, credentials and keys, and the trust of the people who use the service.

## Actors

List who interacts with the solution, legitimate and hostile:

- **Legitimate:** customers, staff, administrators, partner systems, AI agents acting for any of them.
- **Hostile:** an outsider on the internet, a customer acting beyond their rights, an insider with access, a compromised partner, a person who plants instructions in content an AI agent will read.

For each hostile actor, note what access they start with. A threat is only as wide as the access its actor can reach.

## Assumptions

Write each assumption the model rests on, such as "the hosting platform isolates one tenant from another" or "staff sign in through the organisation's identity provider". Each one names who can confirm it. An assumption nobody confirms is an open question, and every threat that depends on it says so.
