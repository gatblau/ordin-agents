# Features, epics and stories

How requirements are grouped and written for the people who will build them. A brief that names its own format wins.

## The layers

| Layer | Size | Belongs to |
|---|---|---|
| Capability | What the business is able to do. Stable over years. | The capability map. |
| Feature | Behaviour a person would recognise and ask for by name. | One capability. |
| Epic | A body of work too large for one delivery slice. | One feature, or spans a few in one capability. |
| Story | One need from one person's point of view, small enough to build in one slice. | One epic or feature. |
| Requirement | One testable statement of what or how well. | One story, or a feature directly. |

A feature that belongs to two capabilities is two features, or the map has an overlap; record which.

## Default story form

`As a <role>, I want <what>, so that <why>.`

Each story carries its acceptance criteria and its sources. A story with no "so that" is missing its reason; write the question that would find it.

## INVEST

Check each story against these six properties. A story that fails one is split, merged or rewritten, and the change is noted.

| Property | Check | When it fails |
|---|---|---|
| Independent | It can be built and released without waiting for another story. | Combine the two, or record the dependency. |
| Negotiable | It states the need, not the design. | Move the design detail to a note for the architect. |
| Valuable | A user or the business gains something when it is done. | Merge it into the story that gives the value. |
| Estimable | Someone could size it from what it says. | Write the question that would make it sizable. |
| Small | It fits in one delivery slice. | Split it along the workflow, the data or the rule. |
| Testable | It has acceptance criteria a tester could check. | Write the criteria, or the question that would give them. |

## Acceptance criteria

Write them as Given, When, Then, or as plain statements a tester can check:

- Given a booking that starts in more than 24 hours, when its guest chooses a new date, then the booking shows the new date and a confirmation is sent.
- A booking that starts in 24 hours or less offers no change of date.

Every criterion uses only figures and rules the inputs give. A figure the inputs do not give becomes a placeholder in square brackets and an open question: `[cut-off before start: not in the inputs]`.

## Ways to split a large story

- **By workflow step:** each step of the journey as its own story.
- **By rule:** the simple case first, each extra rule as its own story.
- **By data:** one kind of item first, other kinds after.
- **By user:** the main role first, other roles after.
- **By path:** the success path first, each failure path as its own story.

Prefer the split that gives a thin slice a user could complete end to end.
