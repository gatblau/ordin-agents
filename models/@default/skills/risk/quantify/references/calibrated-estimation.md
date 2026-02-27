# Ranges from data and from people

Every range the simulation uses comes from one of two places: a dataset someone can check, or a person who gave it and is named. The risk manager asks for ranges and records where they came from; it never supplies them.

## From data

Incident logs, loss records, monitoring counts, claims history, delivery records from similar work. Cite the dataset, its period and its owner. Say how well the data fit: three years of outage records give a rate; they say little about an event that has never happened. When data cover only part of a range, a named estimator fills the rest, and both are cited.

## From people

When data are thin, people who know the area give ranges. Ask for each range as a minimum, most likely and maximum, and record the estimator's name, role and the date.

Ask for a **90 per cent range**: a minimum and maximum the estimator is 90 per cent sure the true value falls between. Explain it in those words. When the estimator gives a range on that basis, a lognormal loss fitted to it (`monte-carlo.md`) matches what they meant.

### Calibration

People are usually overconfident: their 90 per cent ranges contain the true value far less often than nine times in ten. Calibration training, where estimators answer trial questions with known answers and see how often their ranges hit, narrows the gap. When the brief says an estimator is calibrated, say so beside their ranges; when it does not, say the ranges are from an uncalibrated estimator.

### Biases to guard against

- **Anchoring:** the first figure mentioned pulls the estimate towards it. Ask for the range before showing any figure.
- **Overconfidence:** ranges too narrow. Ask what would make the value fall outside the range, and widen it if the answer comes easily.
- **Availability:** a recent or vivid event looks more likely than it is. Ask for the record over a longer period.
- **Optimism:** delivery estimates come out too low. Compare with delivered results from similar work where the inputs have them.
- **Motivated reasoning:** an owner may lowball a risk they own. Where it matters, ask a second estimator and show both.

## Asking for a range

When a range is missing, the open question names the risk, the figure missing (frequency or loss per event), the unit and period, who could give it, and that the risk stays unquantified until they do. It offers the options: a dataset to cite, a named estimator, or keeping the matrix rating from `assess` as the best available. It recommends one with a reason. It never offers a figure as a starting point, because that anchors the estimator.
