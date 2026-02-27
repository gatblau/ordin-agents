# Using scales and the matrix

## Which scales

1. The scales in the brief.
2. The scales in the organisation's risk policy, when the brief names it.
3. Scales a person confirmed earlier and memory recalls, cited with their source.
4. The default scales in `urn:ordin:default:context-resources:risk-scales-default`, which are a default the brief replaces.

Use the first that exists, whole, and never mix two. An organisation's 4 by 4 or 3 by 3 scale is used at its own size, with its own level names and its own matrix; the risk manager never converts it to five levels. When the defaults are used, the output says so at the top and beside the heat map.

## Rating one risk

1. Fix the horizon: the life of the programme, or one year for an ongoing service, unless the scales say otherwise.
2. Score likelihood on the one likelihood scale the register uses, probability bands or frequency.
3. Score impact on every impact type that applies, and take the highest. Name the type that set it.
4. Read the rating from the matrix cell. Never multiply or add the scores.
5. Write one line of reason for each score, citing the input that supports it. A score a person gave is labelled with their name: "Likelihood 3, from the delivery lead's judgement in the 12 March review".

## Writing a rating

Write a rating as `<rating> (L<likelihood>, I<impact>, <impact type>)`, for example "High (L4, I3, operational)". This keeps the cell visible, so a reader can see why two risks with the same rating differ.

A likelihood or impact score is an ordinal rank. It says one risk is more likely than another, not by how much. A score is never a probability, and is never presented as one.
