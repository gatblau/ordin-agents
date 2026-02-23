# Applying a costing model

## What counts as a costing model

A costing model is a rule, given in the inputs, that turns size into effort or cost. It has:

- a **rate**: hours per function point, or cost per function point;
- a **unit**: hours, days, or a named currency;
- a **scope**: one rate for everything, or rates by function type, by horizon or release, or by kind of work (build, test, release);
- a **source and date**: who set it, and when.

It counts as given when it appears in the brief, in a document the brief names, or in a calibration record a person has accepted. A rate mentioned in passing in a meeting note counts only when the note names who set it; otherwise ask whether it is the model to use.

A rate the analyst remembers, a rate from another project the inputs do not name, a public benchmark, or an "industry average" is **not** a costing model. With none given, the skill stops and asks.

## The question to ask when there is none

In plain language, for example:

> The count for the first release is ready, but I have no rate to turn it into effort or cost. Could you give the rate per function point you want used (in hours or in a currency), say who set it, and say whether it differs by release or by type of function? Until then the estimate, and anything that depends on it, stays blocked. If your organisation has no rate yet, the calibrate skill can propose one from a delivered slice.

The question names no figure, gives no example rate and offers no range.

## Applying it

1. Match the count's lines to the model's scope. When the model has rates by type, apply each to the UFP of that type; by release, to that release's UFP; with one rate, to the total.
2. Show the arithmetic for every line: size × rate = effort or cost, with units.
3. When the model gives effort and the brief asks for cost, convert only with a cost per hour or day the inputs give. Otherwise report effort only and ask for the conversion.
4. Keep the currency and the date of the model. Never convert currencies or adjust for inflation unless the inputs give the rate to use.
5. When the count was made by a different method from the one the model was set on (for example an indicative count against a rate set on detailed counts), say so, and widen the range one stage as `ranges-and-scenarios.md` describes.
6. When the model's date is old compared with the brief, say how old and record it as a risk. Never adjust it.

## Several costing models

When the inputs give more than one model (two suppliers' rates, an old and a new rate), estimate with each, show the results side by side, recommend one with reasons from the inputs, and leave the choice to a person.
