# Requirements theory

Rules for sorting, writing and checking requirements. The standards are named so a reader can look them up; the wording here is our own summary, not the standards' text.

## Four levels

The levels follow the classification in the BABOK guide. Sort every statement into one of them before writing it up.

| Level | What it says | Example from an invented booking system |
|---|---|---|
| Business | A goal or need of the organisation as a whole. | Cut the share of bookings made by phone. |
| Stakeholder | What one group of people needs in order to meet the business goal. | Guests need to change a booking without calling. |
| Solution | What the solution must do (functional) or how well (non-functional). | A guest can move a booking to another date up to 24 hours before it starts. |
| Transition | What is needed only to move from today to the new solution, and is dropped afterwards. | Open bookings in the old system are moved across before launch. |

A business or stakeholder need with no solution requirement under it is a gap. A solution requirement with no need above it is either missing its reason or not needed; ask which.

## Requirement, constraint or assumption

- **Requirement.** Something the solution must do or how well. The project can choose how to meet it.
- **Constraint.** A limit nobody in the project chose: a law, a contract, a platform the solution must run on, a date fixed from outside. It is recorded with its source and not prioritised, because it is not optional.
- **Assumption.** Something taken as true so the work can go on. Each one is written down with who can confirm it, and checked later.

When a statement could be any of the three, ask whether the project could decide otherwise. If it could, it is a requirement; if it could not, a constraint; if nobody knows yet, an assumption with an open question.

## Functional or non-functional

A functional requirement describes behaviour: a response to an input or an event. A non-functional requirement describes a quality: how fast, how available, how secure, how easy to use. Many inputs mix the two in one sentence ("customers search the catalogue quickly"); split it into a functional requirement (search) and a non-functional one (how quickly), and send the second to `nfr`.

Use the quality model of ISO/IEC 25010 as a checklist for non-functional needs hidden in prose. Its top level characteristics are: functional suitability, performance efficiency, compatibility, usability (named interaction capability in the 2023 revision), reliability, security, maintainability, portability (named flexibility in the 2023 revision) and, from the 2023 revision, safety. For each one, ask whether any input says or implies something about it. Record a characteristic no input mentions only when the brief asks for full coverage, as an open question.

## A good requirement

Check every requirement against these attributes, which follow ISO/IEC/IEEE 29148. A requirement that fails one is rewritten or turned into a question.

| Attribute | Check |
|---|---|
| Necessary | Removing it would leave a need above it unmet. |
| Appropriate | It says what is needed at its level, with no design choice slipped in. |
| Unambiguous | Two readers would build and test the same thing. No vague words. |
| Complete | It says everything needed to build and test it, or names what is missing. |
| Singular | It states one need. An "and" joining two needs means two requirements. |
| Feasible | Nothing in the inputs says it cannot be built within the constraints. |
| Verifiable | A tester could show it is met, by test, inspection, analysis or demonstration. |
| Correct | It says what the source said, without adding to it. |
| Conforming | It follows the brief's format and vocabulary, or the default. |

## A good set

Check the whole list too:

- **Complete.** Every need above has requirements under it, and every gap is a question.
- **Consistent.** No two requirements contradict each other. A contradiction is recorded with both sources and handed to a person.
- **Feasible as a whole.** The set fits the constraints together, not only one at a time.
- **Understandable.** A stakeholder can read it and recognise their needs.
- **Able to be validated.** Each stakeholder can be shown the requirements that serve them.

## Default requirement form

With no format in the brief, write each solution requirement as:

`<actor or the solution> <must or can> <do what> <to what or whom> <under what condition>`

For example: "A signed-in guest can move a booking to another date up to 24 hours before it starts." Keep the source beside it.
