# Buckets and options

How behaviours from an as-built design enter the catalogue, and how to record a need on which sources differ.

## Reading an as-built design

An as-built design recovered from code sorts every behaviour it found into four buckets, and tags each claim with its evidence. The catalogue schema (`urn:ordin:default:context-resources:catalogue-schema`) lists the tag forms. The rules:

- Read the design's Requirements section bucket by bucket. Do not re-sort a behaviour into another bucket; when the bucket looks wrong, keep it and add an open question for the software engineer who wrote the design.
- Copy every evidence tag character for character into `sources`, after the source system's name and the bucket: `Old order system, as-built design, Observed [evidence: orders/refund.py:140]`.
- A claim with no tag sits in Gaps, whatever the design's prose says about it.

## What each bucket becomes

| Bucket | Becomes | Classification | Status | Priority |
|---|---|---|---|---|
| Must preserve | A catalogue entry | `preserve` | `Draft` | Proposed from the reason it must be preserved (a test, a contract, a regulation or a person) |
| Observed but not required | A candidate entry, with an open question asking whether to keep it | `preserve` | `Draft` | Proposed as Should or Could at most; never Must until a person confirms it is required |
| Drop candidates | A row in the drop list, with its evidence tag and the reason given for dropping it | none | none | none |
| Gaps | An open question naming the suspected behaviour, its source and who can confirm it | none | none | none |

Two rules hold without exception:

- **A Gaps item never becomes an entry and never gets priority Must.** It stays an open question until a person or a later input confirms the behaviour. When it is confirmed, it enters as a new entry with the confirmation as a source.
- **A Drop candidate is never catalogued unless a person says to keep it.** The drop list stays in the catalogue so a reviewer can see what was left out and why.

## When sources differ

Two sources differ when each describes the same need but with a different behaviour, rule or limit: one system lets a customer cancel up to dispatch, the other only within an hour of ordering.

1. Write one entry for the need. Its description states what the sources agree on.
2. Fill `options` with one item per version: what it does, and every source that supports it, with evidence tags.
3. Recommend one option with reasons. Good reasons come from the inputs: a principle it meets, a stakeholder who asked for it, a regulation, the number of users it serves, or the cost of changing it. When no evidence favours one, say so, and name what would settle it.
4. Leave the entry's status at `Draft` and its decision open. The entry's acceptance criteria follow the recommended option, marked as depending on the decision.
5. Add the choice to the decisions a person must make, in plain language: the options, the trade-off in one sentence, the recommendation with its reasons, and what stays blocked until it is decided.

An entry with open options is never marked Reviewed or Signed off by the analyst, and the analyst never removes an option because it was not recommended.

## Example

An invented booking system replacing two older systems:

```yaml
options:
  - option: A guest can move a booking up to 24 hours before it starts.
    sources:
      - "North site system, as-built design, Must preserve [evidence: bookings/change.py:52]"
  - option: A guest can move a booking up to 2 hours before it starts.
    sources:
      - "South site system, as-built design, Observed [evidence: app/booking_rules.py:17]"
  - recommended: the 24 hour rule
    reason: It is the preserved behaviour, it gives staff time to re-let the slot, and the wish list (section 3) asks for one rule across both sites.
status: Draft
```
