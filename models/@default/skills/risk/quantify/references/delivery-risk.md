# Delivery risk: expected value, simulation and contingency

Delivery risks threaten a programme's cost and its dates. The same ideas apply, measured over the life of the programme.

## Expected monetary value

For a delivery risk that either happens or does not:

- **Expected monetary value (EMV)** = probability the risk occurs × its cost impact if it does.

Both from an input or a named estimator. Example, for an invented online shop's replatforming: the head of delivery gives a 30 per cent chance that the payment provider's new interface is late, with a cost of 45,000 in extra work if it is. EMV = 0.3 × 45,000 = 13,500.

An opportunity has a positive EMV of the same form and is shown separately. The sum of EMVs across a programme's risks is the expected cost of its risks. It is a mean, and like ALE it hides the spread.

## Schedule and cost simulation

When the cost or delay of a risk is a range, or several risks combine, simulate. `simulate.py` models a count of events with a rate, which fits a risk that can recur during the programme. For a risk that happens at most once, the rate equals the probability: set `freq_min`, `freq_likely` and `freq_max` from the estimator's probability range, and say that the script allows a small chance of two events, so its figures are slightly high for a single-occurrence risk. The loss fields take the cost impact, or the delay in days, with the unit stated.

The script does not model the order of tasks or the critical path. A delay to a task with slack may not delay the programme. When the brief asks for a schedule forecast on a task network, say that this needs the plan's network and a schedule tool, and hand the question to the person who owns the plan.

## Risk-adjusted contingency on the analyst's estimate

The requirements analyst's `estimate` gives a build estimate as low, likely and high with its assumptions. The risk manager does not change those figures. It proposes a contingency for the identified delivery risks, to sit beside the estimate:

1. Take the delivery risks that affect the estimated work, each with its probability and cost range and their sources.
2. Simulate their combined cost, or sum their EMVs when python3 is missing.
3. Propose a contingency at the percentile the brief or the risk policy names. With none named, show P50 and P90 and ask the sponsor to choose, as an open question with the trade-off: a P50 contingency is used up in half of outcomes, a P90 one in one of ten, at a higher cost.
4. Keep the estimate's own accuracy range and the risk contingency apart. The range covers uncertainty in the work as described; the contingency covers named risks. Adding a percentage to the estimate for risk in general double counts and is never proposed.

Hand the proposed contingency to the analyst, who owns the estimate.
