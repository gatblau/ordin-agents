# Acceptance criteria and traceability

## Acceptance criteria

Every entry has at least one acceptance criterion. A criterion is a condition a tester can check with a yes or a no.

**Forms.** Use the brief's form when it names one. Otherwise:

- **Given, When, Then** for behaviour: the starting state, the action or event, and the result a person can observe. One Given, one When and one Then per criterion; add `And` only for a second part of the same state or result.
- **A plain testable statement** for a rule or a quality: "Every receipt shows the order number and the total paid."

**Checks for each criterion.**

- It names an observable result, something a tester can see, read or measure.
- It uses the entry's own terms and the capability map's names.
- It holds a figure only when an input gives one, cited in the entry's sources.
- It has no vague word from the list the `elicit` skill points to.
- It covers the unhappy path as well as the happy one: what happens when the input is wrong, the user is not allowed, or the step fails.

**How many.** Enough to cover each rule in the description once. An entry that needs more than six criteria usually says more than one thing; split it.

**When the entry has open options**, write the criteria for the recommended option and mark them "depends on the decision on <entry id>".

## Traceability

Traceability lets a person follow any requirement back to why it exists and forward to where it was built.

**Backwards, in `sources`.** Every entry names every input it came from, in the form the input allows:

- a document: its name, version if it has one, and section;
- an interview or workshop: who or which group, and the date;
- a source system: its name, the as-built design, the bucket, and the evidence tag copied exactly;
- a person's confirmation: who confirmed, and when;
- a recalled fact: only when a person or an input has confirmed it, and then the confirmation is the source, with the recalled fact's own source named beside it.

An entry with an empty `sources` field is not an entry. Remove it and turn its text into an open question asking where the need came from.

**Forwards, in `trace`.** Filled as the work moves on, never guessed:

- `release`: the horizon or release a person confirmed;
- `design`: the design section that realises the entry, once the architect or software engineer names it;
- `spec`: the specification and the identifier inside it, once one exists.

Leave a `trace` field empty until the later artefact exists. A guessed trace is an invented source.

**Checks over the whole catalogue.**

- Every requirement in every input appears in an entry's `sources`, the drop list, or an open question. A requirement that appears in none was lost in the merge.
- Every entry appears in exactly one capability.
- Every evidence tag in the as-built designs appears in the catalogue exactly once, in an entry, the drop list or an open question.
