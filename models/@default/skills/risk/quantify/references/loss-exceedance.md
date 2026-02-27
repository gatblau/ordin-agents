# Loss exceedance and percentiles

## Percentiles

A percentile of the simulated loss per period answers "how bad a period should we plan for?". The script reports three, by the nearest-rank definition (`monte-carlo.md`):

- **P50:** half the simulated periods lose this much or less. For a rare risk, P50 is often zero, which means most periods have no event; that is a correct reading.
- **P90:** nine periods in ten lose this much or less; one in ten loses more.
- **P95:** nineteen in twenty lose this much or less.

The mean sits beside them. For a risk with a long tail the mean is well above P50, because a few very bad periods pull it up. When the mean and P50 differ widely, say so and say why.

The share of periods with any loss is also reported. It is the plainest figure for a rare risk: "about one period in eight has a loss" says more to most readers than a P50 of zero.

## The loss exceedance table

For each threshold, the share of simulated periods whose aggregate loss was above it. Read down the table: the probability falls as the threshold rises. Plotted, the thresholds on a logarithmic scale against the probability, it is the loss exceedance curve.

Reading it:

- **Against an appetite stated as an amount.** Run with `--thresholds` set to the appetite and tolerance figures, and read off the probability of passing each. A person compares that probability with the policy.
- **Comparing treatments.** Run once with the current ranges and once with the ranges after a treatment, each from its source, and compare the two tables at the same thresholds.
- **Rare and severe against frequent and small.** The curve shows both at once: a frequent risk raises the left end, a severe rare one stretches the right end.

## Caution in reporting

Every percentile restates the ranges people gave. Report each with its inputs and their sources beside it, the trial count and the seed, and the sentence the script prints that the figures are no forecast. Round only when reporting in prose, and keep the script's figures in its table. Do not report more precision than the ranges carry: a range given to the nearest 10,000 does not support a P90 given to the unit.
