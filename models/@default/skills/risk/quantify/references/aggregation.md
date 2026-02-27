# Aggregating risks

## How the script aggregates

In each trial the script adds the losses of every risk in that trial. Percentiles of the aggregate come from those trial totals. This is the right way to combine risks: the aggregate P90 is the P90 of the summed losses, which is usually less than the sum of each risk's P90, because the risks rarely all have a bad period at once.

Never add the percentiles of separate risks to get a portfolio percentile. Means can be added; percentiles cannot.

## The independence assumption

The script treats risks as independent. That holds when the risks have different causes. It fails when one cause drives several risks, such as a single supplier behind three delivery risks, or one shared platform behind several outages. Then bad periods cluster, and the true aggregate tail is heavier than the script shows.

When the inputs show a shared cause:

1. Say so beside the aggregate, naming the risks and the cause.
2. Where the risks' events are the same events, model the shared cause as one row with the combined loss, from its source, in place of separate rows.
3. Otherwise report the aggregate with the caveat that its tail is likely understated, and raise an open question for the risk owners on whether to model the dependency.

## What to aggregate

Aggregate only risks over the same period and in the same unit. Group as the brief asks: by programme, by category, by owner, or for the whole register. A risk that was not quantified is listed beside the aggregate as left out, so nobody reads the aggregate as covering it.
