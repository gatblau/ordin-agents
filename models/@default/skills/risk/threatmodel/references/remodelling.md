# Re-modelling when the architecture changes

A threat model is true for the version it names. When the architecture changes, the model may be wrong in either direction: it may miss threats the change adds, and it may hold threats the change removed.

## Marking a model stale

When the brief, the architect or a person says the architecture has a new version, or the skill reads a newer version than the model names:

1. Change the model's status line to `Stale`, naming the version it covers and the newer version, with the date. This status line is the only edit ever made to an existing model.
2. Say in the reply that the model is stale and that a re-run against the new version is needed.
3. Until the re-run, every threat, requirement and rating drawn from the stale model is reported as resting on the old version.

## Running the model again

A re-run writes a new model for the new version and leaves the old one as it is.

1. Read both versions of the architecture and list what changed: elements added, removed or moved between zones, flows added or removed, boundaries moved, ADRs added.
2. Carry forward each threat whose element, boundary and preconditions are unchanged, with its identifier.
3. For each changed element or flow, apply STRIDE again and update the record. A changed threat keeps its identifier and says what changed and why.
4. A threat whose element or flow no longer exists is marked `Retired`, with the version that removed it. It is never deleted, because requirements and register entries may still point at it.
5. New threats get new identifiers, numbering on from the highest identifier ever given.

## Telling others

List in the hand-offs the requirements whose threats changed or retired, for `secreqs`, and the controls designed against the stale model, for the architect.
