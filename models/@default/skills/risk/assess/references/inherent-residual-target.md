# Inherent, residual and target risk

| Rating | What it measures | Where it comes from |
|---|---|---|
| Inherent | The risk if none of the current controls existed. | The cause, event and consequence, and the inputs on exposure. |
| Residual | The risk today, with the controls that exist and work. | Inherent, reduced only by controls with evidence of design and operating effectiveness. |
| Target | The risk once the planned treatment is in place. | Residual, reduced by the planned actions the inputs give, each with an owner and a date. |

## Rules

- **Residual never exceeds inherent; target never exceeds residual.** If the inputs suggest otherwise, the inherent rating or the control list is wrong; say so.
- **A residual rating lower than inherent names its controls and their evidence.** Each named control says whether it lowers likelihood (a preventive control) or impact (a mitigating control), and the evidence that it works: a test result, an audit finding, monitoring data, an incident record, or a named owner's attestation labelled as such. With no evidence, the residual rating stays at the inherent rating, and the missing evidence is an open question for the control owner.
- **A target rating lower than residual names its planned actions.** An action with no owner or no date does not lower the target; it is an open question.
- **Controls lower the score on one axis at a time.** A preventive control moves likelihood; a mitigating control moves impact. A control that claims to move both says how.
- **How far a control moves a score** depends on its effectiveness, as `control-effectiveness.md` describes. Partly effective controls move a score by at most one step on the default scales; ineffective or unevidenced controls move it by none.

## Example, an invented payments service

| | Likelihood | Impact | Rating |
|---|---|---|---|
| Inherent | 4 Likely | 4 Major (customer) | Very high |
| Residual | 4 Likely | 4 Major (customer) | Very high: the rate limiter on the payment API is said to exist, but no test or monitoring shows it working, so it is not counted. Question for the API owner: is there a load test or alert record? |
| Target | 2 Unlikely | 4 Major (customer) | High: once the rate limiter is load tested (action ACT-07, API owner, due 30 June). |
