# Calibration record

## When a sample is too small to trust

Say plainly that the sample cannot be trusted, and propose no change to the model, when any of these holds:

- The slice delivered too few function points for the rate to mean much. The brief or the costing model may set a minimum; with none, say that a single small slice is a weak basis, and ask a person what minimum to use and whether to wait for more slices.
- Only one slice has been measured and the model was set on many.
- A large part of the effort or cost was not recorded, or was recorded in a way that cannot be split by slice.
- The slice was unusual for the work ahead: a different kind of software, a different team, a one-off problem that took much of the time.
- The measured rate depends mostly on one assumption the records cannot confirm.

When the sample is weak, still record the figures. Several weak samples together may later support a change; say how many more would help, when the inputs allow a view.

## Proposing an updated model

When the sample can be trusted:

- Propose the new rate with a range, built from the measured rate and the records' gaps.
- Say how it was combined with the old model: replaced, or weighted with earlier samples, and with what weight and why.
- Keep the unit, the currency and the scope of work the same as the old model unless the brief asks for a change.
- State what would change in the current estimate if the proposal were accepted, as a figure from the `estimate` skill.
- Mark the proposal "for acceptance". The old model stays in use until a person accepts the new one, and the record names who accepted it and when, once they do.

## Record format

```markdown
# Calibration record: <slice>

- Period: <start date> to <end date>
- Costing model calibrated: <model, its source and date>
- Estimate compared: <file and date>

## Measured

| Measure | Figure | Source | Leaves out |
|---|---|---|---|

## Delivered size

| Method | Planned UFP | Delivered UFP | Difference | Notes |
|---|---|---|---|---|

## Productivity

| Scope | Model rate | Measured rate | Difference |
|---|---|---|---|

## Difference explained

| Part | Effect | Evidence |
|---|---|---|
| Scope change | | |
| Rework | | |
| Assumptions that proved wrong | | |
| Rate | | |

## Can the sample be trusted?

<yes or no, with each test from this reference and its result>

## Proposed model

<the proposed rate and range, how it was combined, and its effect on the current estimate; or "None proposed" with the reason>

Status: for acceptance

## Gaps in the records

1. <one per line>
```

The record stays in the task's folder. Its rates and productivity figures are never kept in memory.
