# Ranges, scenarios and sensitivity

## The cone of uncertainty

An estimate's likely error shrinks as the inputs get more detailed. Every estimate states its range, matched to the stage of its inputs. Default ranges, which the brief may replace with its own:

| Stage of the inputs | Count method | Default range around the likely figure |
|---|---|---|
| Wish list or capability map | NESMA indicative | plus or minus 50% or wider; say the figure is an order of magnitude |
| Feature list or catalogue | NESMA estimated | about plus or minus 50% |
| Detailed design | IFPUG detailed | about plus or minus 20 to 25% |
| Delivered slices with calibration | IFPUG detailed, calibrated rate | narrower, as the calibration record supports |

Rules:

- Use the brief's ranges when it gives them, and say so.
- When areas of the count were made by different methods, give each area its own range and say how the total range was combined.
- A count with a large share of functions resting on assumptions takes the next wider range. Say why.
- Present every total as low, likely and high. Never present the likely figure alone, in the narrative or in a table.

## Three-point estimates

When the inputs give an optimistic (O), a most likely (M) and a pessimistic (P) figure for something, such as the rate or the size of an uncertain area:

- **PERT expected value:** (O + 4M + P) / 6.
- **Spread:** (P-O) / 6, as a rough standard deviation.
- Show all three inputs and their sources. The analyst never makes up O or P to fill the formula.

## Reference classes

When the inputs give delivered results from similar work (earlier releases, other teams' projects the brief names), compare the estimate with them: list each, its size, its actual effort or cost, and its rate. Say where the estimate sits among them and whether it is an outlier. A reference class is evidence for a person to weigh; it never replaces the costing model given.

## Sensitivity

Show what moves the estimate most. For each of the top assumptions:

| Assumption | Base | Moved to | Total becomes | Source of the movement |
|---|---|---|---|---|

- The movement comes from the inputs: an alternative in the brief, the range a person gave, the other side of an open question. With no movement in the inputs, name the assumption and ask what range to test.
- Typical top assumptions: the size of areas counted on assumptions, the rate, the share of Musts, for run cost the acceptance rate and the escape rate.

## Scenarios

- **Base case:** the inputs as given, unit prices as they are today.
- **Favourable:** improvements the inputs suggest, such as a falling price for compute or AI usage. A falling unit price is only ever a favourable scenario: cheaper units are often spent on more units, and the base case must work without it.
- **Stress:** the conditions a person should plan for, when the brief asks: for example the main provider raising its price or capping capacity, by an amount the brief or the architect gives. Name who would need to approve a move and how long it would take, when the inputs say; otherwise record it as an open question for the architect.
