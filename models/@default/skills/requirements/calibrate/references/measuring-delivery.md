# Measuring delivery

What to measure for a delivered slice, where it comes from, and how to explain the difference from the estimate.

## Records to ask for

| Measure | Usual record | Notes |
|---|---|---|
| People time | Time records, by person or role and by week | Include analysis, design, build, test, release and support during the slice. Say what is left out. |
| People cost | Time multiplied by the loaded cost the inputs give | Use loaded cost (pay plus employer overheads). Never derive pay from a role name. |
| AI compute | Usage reports for the period, per feature when the report allows | Count failed attempts and retries; they were paid for. |
| Hosting during delivery | Bills for development and test environments | Kept apart from run cost. |
| Rework | Defect and change records, with the time spent on each | Split rework from defects found by testing from rework after release. |
| Review and escapes (AI-native features) | Review logs, the share of outcomes accepted by their consumers, wrong outcomes found later and the cost to put them right | These are the terms `estimate`'s run cost uses; measure them in the same form. |
| Scope delivered | The catalogue entries released, and the design | The basis of the re-count. |

When a record is missing, name it in the calibration record as a gap. Never fill it.

## Counting what was delivered

- Count what was released, not what was planned. Entries dropped or deferred during the slice are left out and listed.
- Use the detailed IFPUG method when the design or the built product shows the fields and files; otherwise the method the original count used, and say so.
- Compare the delivered count with the original count line by line: functions added, removed, reclassified or re-rated.

## Productivity

- **Measured productivity** = total effort (or cost) ÷ function points delivered.
- Work it out by type or release when the model splits that way and the records allow it.
- Report it with the period, the scope of work it covers (build only, or build and test and release), and what it leaves out. A productivity figure means nothing without its scope.

## Explaining the difference

Split the gap between estimate and actual into parts, each with its evidence:

1. **Scope change:** function points added or removed since the estimate, at the model's rate.
2. **Rework:** time spent on defects and changes beyond what the model allowed for.
3. **Assumptions that proved wrong:** each of the estimate's assumptions that the delivery contradicted, and its effect.
4. **Rate:** what remains after the three above, which is the evidence about the rate itself.

Only the fourth part is evidence for changing the model. A gap explained by scope change says the scope moved, and the rate may be sound.
