# Ranking and aggregation

## Ranking

Rank by residual rating, then within a rating by:

1. Distance above appetite: a risk above appetite ranks before one within it.
2. Impact score before likelihood score: of two risks in different cells with the same rating, the one with the higher impact ranks first, because a rare severe loss is harder to recover from than a frequent small one. The brief's own rule wins.
3. Proximity: a risk whose event could happen sooner ranks first, when the inputs give a date.

Ties left after these are shown as ties. The risk manager never breaks a tie by inventing precision; when a decision turns on the order of tied risks, it recommends `quantify`.

## Aggregation

Ratings are ranks, so they cannot be added. Aggregate in one of these ways, and say which:

- **By objective:** list the risks that threaten each objective, with their ratings. Several High risks on one objective are reported together, because the chance that at least one happens is higher than for any of them alone.
- **By category or owner:** count the risks per rating in each category or for each owner.
- **By shared cause:** group risks with the same cause, because treating that cause treats them all. A bow-tie with several events can show the group.
- **By quantity:** only through `quantify`, which can sum simulated losses across risks. A total loss figure is never built from matrix scores.

The heat map in the output shows counts per cell for inherent and residual side by side, so the reader can see how far controls move the portfolio.
