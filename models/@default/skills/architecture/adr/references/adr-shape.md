# ADR shape

How a record is written. The shape is the one in the `designgen` skill's design template, `skills/quality/designgen/references/design-template.md`, in its *Architectural Decisions* section. Read it there; this file says how to fill it and adds nothing to it.

## The four fields

The template gives a heading with the record's number and title, and four fields:

| Field | What goes in it |
|---|---|
| Decision | One sentence. When a person has decided, the committed choice and who decided it, with the date. While the choice is open, the words "Open: for" followed by the person or role who decides, then the recommended option. |
| Context | What forced the decision: the constraint, deadline, incident, regulatory driver or requirement, each named by its identifier and source. |
| Consequences | What follows from the recommended or decided option, both what is gained and the trade-offs accepted, and how reversible it is. |
| Alternatives considered | Every other option, each with a one-line reason it was not recommended. At least one, always. |

## The options analysis

Below each record, under a heading that repeats the record's number and reads "options analysis", the skill writes the material the four fields summarise: the decision criteria with their identifiers, the options with their pros and cons, the reversibility of each, and the build, buy or reuse analysis when there is one. This is supporting analysis for the person who decides. It is not a second record format, and the design's owner can leave it out when adding the record to the design.

## Numbering

A record takes the next number after the highest the design's existing records use. When the inputs hold no design, numbering starts at 001 and the reply says so, because the design's owner may renumber when adding the record.

## Append only

A record is never edited once a person has decided it. A later decision that changes it is a new record whose Context names the record it supersedes and why. The earlier record stays as it was; the design's owner may add a line to it saying which record supersedes it.

## Where a record ends up

The architect writes records to its own file in the task's folder. The design's owner adds each decided record to the design: in a single file design, to its *Architectural Decisions* section; in a design held as a folder, to its decisions file, as the `designgen` skill's folder layout describes.
