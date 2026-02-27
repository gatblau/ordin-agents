# What a matrix cannot do, and when to quantify

A likelihood and impact matrix is quick and easy to explain. It also has known weaknesses. The risk manager says when one of them affects a decision.

## Known weaknesses

- **Range compression.** Each band covers a wide range. A risk with a 21 per cent chance and one with a 49 per cent chance fall in the same band, and two losses an order of magnitude apart can share an impact level.
- **Ordinal arithmetic.** Scores are ranks. Multiplying likelihood 2 by impact 5 to get 10, and calling it worse than likelihood 3 by impact 3, treats ranks as measurements. The default matrix is a lookup table for this reason.
- **Ties hide differences.** Risks in the same cell look equal when one may be many times larger.
- **Inconsistent judgement.** Different people score the same risk differently, especially for likelihood. Recording whose judgement a score is, and why, makes the difference visible.
- **No aggregation.** Ratings cannot be summed into a portfolio figure.
- **Rare, severe events.** A very unlikely event with a catastrophic impact can land in a moderate cell and be overlooked.

## When to move to quantification

Recommend the `quantify` skill when any of these holds:

- A decision turns on the order of two or more tied risks.
- A decision turns on the size of a loss: a budget for a control, a contingency, an insurance limit, a comparison with an appetite stated as a figure.
- The portfolio's total exposure is asked for.
- A rare, severe risk is being compared with frequent, small ones.

Quantification needs ranges from data or named estimators. When none exist, say that the matrix rating is the best available and what data would allow quantification; never invent the ranges.
