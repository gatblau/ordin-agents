# Monte Carlo simulation: the method `simulate.py` runs

This file describes the method the bundled script runs, step by step and with its parameters. When the script changes, this file changes in the same edit, and the other way round.

## Why simulate

A single expected loss hides the spread. Two risks with the same expected loss can differ greatly: one loses a little most years, the other loses nothing most years and a great deal in a rare one. A simulation draws many possible periods from the ranges people gave and shows how losses spread across them, so a person can ask how bad a bad year is and how often it comes.

## What goes in

For each risk, two ranges, each a minimum, a most likely value and a maximum:

- **Frequency:** how many loss events happen per period. The period is a year unless the inputs say otherwise.
- **Loss per event:** what one event costs, in the unit of the inputs.

Each range comes from a cited dataset or a named estimator (`calibrated-estimation.md`). The input file's form is in `simulate-input.md`.

## The distributions

**PERT.** A smooth curve between a minimum and a maximum that peaks at the most likely value. It is a beta distribution rescaled to the range, with shape parameters

- `α = 1 + 4 × (most likely − minimum) ÷ (maximum − minimum)`
- `β = 1 + 4 × (maximum − most likely) ÷ (maximum − minimum)`

and its mean is (minimum + 4 × most likely + maximum) ÷ 6. The weight of 4 on the most likely value is the usual PERT weight. When the minimum equals the maximum, every draw is that value. The script draws it with the standard library's `random.betavariate`.

PERT suits a range people can bound on both sides, where the most likely value matters. It is the default for both frequency and loss.

**Lognormal, fitted to a 90 per cent range.** For a loss with a long right tail, where a few events cost far more than most, the minimum and maximum are read as the 5th and 95th percentiles of a lognormal distribution, so one event in twenty is expected to fall outside the range. The parameters are

- `μ = (ln minimum + ln maximum) ÷ 2`
- `σ = (ln maximum − ln minimum) ÷ (2 × 1.6449)`

where 1.6449 is the standard normal quantile at 0.95. The most likely value is shown with the inputs and is not used. The mean is exp(μ + σ² ÷ 2). The minimum must be above zero. The script draws it with `random.lognormvariate`. Choose it with `loss_shape` set to `lognormal`, and only when the estimator gave the range as a 90 per cent range or the data show a long tail.

**Poisson.** The number of loss events in a period, given a rate. A rate of 0.1 means about one event in ten periods; a rate of 3 means about three a period, sometimes more, sometimes none. The script draws it by Knuth's multiplication method, splitting a rate above 30 into parts of at most 30 and adding their counts, which keeps the arithmetic exact for large rates.

## One trial

For each trial, and for each risk in turn:

1. Draw a rate from the frequency's PERT distribution.
2. Draw the number of events in the period from a Poisson distribution with that rate.
3. For each event, draw a loss from the loss distribution (PERT, or lognormal when chosen), and add them up. No event means no loss that period.

The aggregate for the trial is the sum of the risks' losses in that trial. This treats the risks as independent: one risk's event makes another's no more and no less likely. When the inputs say two risks share a cause, say so beside the aggregate, as `aggregation.md` describes.

## Trials and seed

The default is 10,000 trials with the seed 20260227, so the same input always gives the same output. `--trials` and `--seed` change them. A run with more trials narrows the sampling noise; a run with another seed shows how much of a figure is noise. When a decision turns on a figure that moves by more than a few per cent between seeds, run more trials.

## What comes out

- The inputs, echoed with their source.
- Per risk and in aggregate: the mean loss per period, P50, P90 and P95, and the share of periods with any loss.
- A loss exceedance table for the aggregate: for each threshold, the share of trials whose aggregate loss was above it.

Percentiles use the **nearest-rank** definition: P90 is the smallest simulated loss with at least 90 per cent of trials at or below it. The default thresholds are the 1, 2, 5 series of powers of ten (100, 200, 500, 1,000 and onward) from the aggregate P10 up to the largest simulated loss; `--thresholds` replaces them with the figures the brief gives, such as an appetite stated as an amount.

## The self-test

`python3 -I <skill>/simulate.py --selftest` checks that PERT draws have the mean the formula gives and stay inside the range, that the fitted lognormal's 5th and 95th percentiles land on the range's ends, that Poisson draws have the right mean at small and large rates, that nearest-rank percentiles are right on a known list, that a known seed gives known percentiles, that the same seed gives the same output, that JSON input gives the CSV figures, and that a row without a source is refused.
