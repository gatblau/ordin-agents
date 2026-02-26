# The last responsible moment

When to take each architecture decision the runway depends on.

## The idea

Deciding too early commits to a choice before the facts are in. Deciding too late lets the choice be made by default, when features have already been built on an assumption. The last responsible moment is the point after which not deciding closes off a good option. Decisions should be taken then, or earlier when the facts are already clear.

## For each open decision

1. Name the decision and the ADR it will become, if one is drafted.
2. Name the enablers and catalogue entries that depend on it.
3. Set the release or date by which it must be taken: the start of the release whose enablers depend on it, less the time any exploration enabler needs.
4. Say what is lost if it slips: which option closes, or which work must be redone.
5. Say whether an exploration enabler should come first, and what it must find out.

## In the plan

Each decision appears in the release section where its last responsible moment falls, and in the reply's list of decisions. The decision itself is the person's; the plan proposes the moment and the reason.
