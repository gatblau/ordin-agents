# The fix and re-check loop

A conformance check reports, and the design's owner fixes. The loop between them runs until nothing blocks approval or a person accepts what remains.

## The loop

1. The check reports its findings, as `report-format.md` describes.
2. The architect hands each fix to the owner of the design, through Ordin, in the reply's hand-offs. The architect never makes the fix, even when asked to and even when it looks small, because the check stays read only and the owner answers for the design.
3. The owner revises the design, asks for a waiver, or records an ADR that explains the choice.
4. The revised design comes back with the earlier report, and the check runs again.

## A re-check

- Check the whole revised design again, including sections that did not change, because a fix in one section can break a rule in another.
- For each earlier finding, say whether it is resolved, still open, or changed, with the evidence for each.
- List each new finding as new.
- A finding resolved by a waiver is marked waived and names the waiver.
- A finding is resolved only when the design shows it, never because the owner says it is.

## When asked to fix the design

When a brief or a person asks the architect to fix the design itself, the reply says that the check stays read only, that the fixes are listed for the design's owner, and that the design can come back for a re-check once they are made. It suggests no rewritten section. The request goes in the hand-offs as work for the owner of the design or the software engineer who maintains it.
