# FAIR concepts, in our own words

FAIR (Factor Analysis of Information Risk) is a published model for putting money on information and security risk. This file describes its main ideas in our words, to help frame a security risk's ranges. Using these terms does not make a quantification conform to the FAIR standard, and the output never says it does.

## Risk as frequency and magnitude

FAIR treats risk as two things measured separately: how often a loss happens, and how much each one costs. The simulation in `monte-carlo.md` takes exactly these two ranges.

## How often: loss event frequency

A loss event is a threat that succeeds and causes harm. Its frequency breaks into two parts:

- **Threat event frequency:** how often a threat acts against the asset in a period, such as attempts to use stolen passwords against a login page.
- **Vulnerability:** the share of those attempts that succeed, given the controls in place. It depends on the attacker's capability against the strength of the controls.

Loss event frequency is roughly threat event frequency × vulnerability. Breaking it down helps when the parts are easier to estimate than the whole: monitoring data may count attempts, and a test may show how many get through.

## How much: loss magnitude

- **Primary loss:** what the organisation loses directly from the event, such as response work, lost sales, replacement or productivity.
- **Secondary loss:** what follows from others' reactions, such as fines, legal costs, compensation, lost customers or reputation damage. It does not happen every time, so it has its own frequency (the share of events that lead to it) as well as its own magnitude.

When secondary loss matters, model it as a second row in the input file with its own frequency range (loss event frequency × the share that leads to secondary loss) and its own magnitude range, with sources for both.

## Using it

1. Name the asset, the threat and the loss event, from the risk statement.
2. Decide at which level to estimate. Estimate loss event frequency directly when data exist for it; break it into threat event frequency and vulnerability only when the parts have better sources.
3. Give each range with its source, as `calibrated-estimation.md` describes.
4. Run the simulation, or show the method without python3.

Every factor needs a range from an input or a named estimator. When a factor has none, the risk is not quantified and the factor is an open question.
