# Treatment options

Four treatments are the default set. The brief's own names replace them.

| Treatment | What it does | What the entry records |
|---|---|---|
| Avoid | Stops or changes the activity so the event cannot happen. | The change to the activity, who decided it, and the date. The entry closes once the change is made. |
| Reduce | Lowers the likelihood, the impact or both with controls. | The planned controls, their owners, the actions that put them in place, and the target rating. |
| Transfer | Moves some of the consequence to another party by insurance, contract or outsourcing. | The party, the instrument, what it covers and what it does not, who decided it and the date. |
| Accept | Carries the risk as it stands. | The named person who accepted it, the date and the end date. See `escalation-and-acceptance.md`. |

A risk can take more than one treatment, for example reducing the likelihood and transferring part of the loss. Each is recorded.

## Who decides

The risk manager proposes a treatment with its reasons. The risk owner decides it, and the person the risk policy names decides when the residual or target rating is above appetite. Until a person decides, the treatment is written as proposed, with the person who must decide it.

## Tests for a proposed treatment

- It acts on the cause (to lower likelihood) or on the consequence (to lower impact), and says which.
- Its target rating follows from what it changes, using the scales in use.
- Its cost is set beside the reduction it buys where the inputs allow, using `quantify`'s control value method. Without figures, say so; do not guess a cost.
- A reduction that needs a new control goes to the architect, who owns control design. A reduction that needs a new requirement goes to the requirements analyst.
- A transfer names what stays with the organisation. Insurance seldom covers regulatory sanctions or reputational harm in full.
