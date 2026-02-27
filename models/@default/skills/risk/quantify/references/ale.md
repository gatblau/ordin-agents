# Annualised loss expectancy

The simplest money figure for a risk. It suits a risk whose events are alike in cost and whose rate is known from data.

## The arithmetic

- **Single loss expectancy (SLE)** = asset value × exposure factor. The asset value is what the asset is worth to the organisation, from an input. The exposure factor is the share of that value one event destroys, from 0 to 1, also from an input or a named estimator.
- **Annual rate of occurrence (ARO)**: how many events are expected in a year. 0.25 means one event in four years.
- **Annualised loss expectancy (ALE)** = SLE × ARO.

Example, for an invented booking system: a booking database valued at 400,000 by the finance lead, an exposure factor of 0.15 from the operations lead's estimate, and a rate of 0.5 from three years of incident records. SLE = 400,000 × 0.15 = 60,000. ALE = 60,000 × 0.5 = 30,000 a year.

Show every factor with its source, and the arithmetic, so a person can check it.

## What it leaves out

ALE is a single mean. It says nothing about spread: a risk that costs 30,000 every year and one that costs 300,000 once a decade have the same ALE. It hides uncertainty in each factor, and it does not fit losses that vary widely from one event to the next.

When a decision turns on how bad a bad year is, or the factors are uncertain enough that people give ranges, move to the simulation in `monte-carlo.md`. With ranges, the simulation's mean loss per period plays the part of ALE, and the percentiles add the spread.
