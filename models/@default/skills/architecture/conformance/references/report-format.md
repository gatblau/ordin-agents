# Report format

The conformance report is written for the architects who approve the design. They read the summary first and may read nothing else, so the summary carries the result on its own.

## Sections, in order

1. **What was checked.** The design and its version or date, the ADRs by number, the principles, constraints and targets by file and version, any waivers, and the earlier report when this is a re-check.
2. **Summary.** The counts of pairs by mark and of findings by severity; one sentence on whether anything blocks approval; and the blocking findings by identifier. Plain language, no more than one short paragraph.
3. **Findings.** One entry per conflict and per not addressed, blocking first, then major, then minor. Each entry gives:
   - a finding number, `CF-<NNN>`;
   - the rule it concerns, by identifier and its statement in a few words;
   - the section or ADR, by heading or number;
   - the mark and the severity;
   - the evidence, quoting the line;
   - what would resolve it, as a description of the outcome needed, never as a rewritten section;
   - who can resolve it or grant a waiver.
4. **Waivers.** Each waiver relied on, with its owner, reason and review date, and any that has expired.
5. **Well-architected lens.** Findings from the second lens, by concern, as advice. Each says what the lens asks, what the design says or leaves out, and the section. A lens finding that a rule makes a conflict appears under Findings instead, and is cross referenced here.
6. **Conformance matrix.** The full matrix, as `conformance-matrix.md` describes.
7. **Open questions.** Each in plain language with the options, the trade-off, a recommendation with its reasons, who can answer, and what stays blocked until it is decided.

## Rules

- Every conflict in the matrix appears under Findings. The counts in the summary match the findings listed.
- The report never contains a changed version of the design or of any section. What would resolve a finding is described, and the design's owner writes it.
- The report does not say the design is approved or rejected. It says what blocks approval, and the approvers decide.
