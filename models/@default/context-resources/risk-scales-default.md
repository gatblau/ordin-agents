---
apiVersion: ai.enterprise/v1
kind: context-resource
metadata:
  id: "urn:ordin:default:context-resources:risk-scales-default"
  name: Default risk scales
  version: 1.0.0
  owner: gatblau
  description: "The default 5 by 5 likelihood and impact scales and rating matrix: likelihood as probability bands or as frequency, impact scales for financial, regulatory, customer, operational, reputational and safety consequences, and the matrix that turns the two into a rating. Load it when rating a risk and the brief, the organisation's risk policy or a recalled confirmed decision gives no scales of its own."
---

# Default risk scales

These are default scales. The organisation's own scales replace them whenever the brief, the organisation's risk policy or a decision a person has confirmed provides them, and the risk manager uses those instead without mixing the two. When these defaults are used, every output that carries a rating says so.

The scales name no currency, amount, industry or regulation. Where a band needs a size, it is stated relative to a reference figure that the organisation sets (for example a share of the programme's budget, or of annual revenue). If the brief gives no reference figure, the financial bands are used in their worded form only, and the output says the reference figure is an open question.

## Likelihood

Rate likelihood over a stated horizon: the life of the programme, or one year for an ongoing service. Use either the probability bands or the frequency, not both, and use the same one across a register.

| Score | Level | Probability within the horizon | Frequency for a recurring event |
|---|---|---|---|
| 1 | Rare | Less than 5 per cent | Less than once in ten years |
| 2 | Unlikely | 5 to 20 per cent | Once in five to ten years |
| 3 | Possible | 20 to 50 per cent | Once in one to five years |
| 4 | Likely | 50 to 80 per cent | About once a year |
| 5 | Almost certain | More than 80 per cent | Several times a year or more |

## Impact

Rate impact on each consequence type that applies, and take the highest as the risk's impact. Say which type set it.

| Score | Level | Financial | Regulatory | Customer | Operational | Reputational | Safety |
|---|---|---|---|---|---|---|---|
| 1 | Minimal | Under 0.1 per cent of the reference figure | A question from a regulator, answered in the normal course | A few customers mildly inconvenienced | A disruption absorbed within the working day | Noticed by no one outside the team | No injury |
| 2 | Minor | 0.1 to 1 per cent of the reference figure | A formal finding needing a remediation plan | A small group of customers affected for a short time | A service or delivery milestone slips by days | Local or limited comment | Minor injury needing first aid |
| 3 | Moderate | 1 to 5 per cent of the reference figure | A formal investigation or a reportable breach | Many customers affected, or some harmed | A key service unavailable for a day, or a milestone slips by weeks | Sustained comment in trade or social media | Injury needing medical treatment |
| 4 | Major | 5 to 20 per cent of the reference figure | Enforcement action, a penalty or conditions placed on the business | A large share of customers affected or harmed; complaints escalate | A key service unavailable for several days, or the programme misses its main date | National coverage; trust visibly damaged | Serious injury or long-term harm |
| 5 | Severe | More than 20 per cent of the reference figure | Loss of a licence or authorisation, or a ban on an activity | Customers leave in numbers; lasting harm to many | The business cannot operate a core activity, or the programme fails | Lasting damage to the brand; leadership changes | Loss of life |

## Matrix

Find the rating by looking it up in this grid, not by multiplying the scores. The scores are ranks, not measurements, so arithmetic on them adds false precision.

| Likelihood \ Impact | 1 Minimal | 2 Minor | 3 Moderate | 4 Major | 5 Severe |
|---|---|---|---|---|---|
| 5 Almost certain | Medium | High | High | Very high | Very high |
| 4 Likely | Low | Medium | High | Very high | Very high |
| 3 Possible | Low | Medium | Medium | High | Very high |
| 2 Unlikely | Low | Low | Medium | High | High |
| 1 Rare | Low | Low | Low | Medium | High |

What each rating calls for, until the organisation's appetite says otherwise:

- **Very high.** Escalate to the risk owner's sponsor now; treatment is needed before the activity continues, unless a named person accepts the risk in writing with a date.
- **High.** Treatment plan with an owner and due date; reviewed monthly.
- **Medium.** Treatment or a recorded decision to accept; reviewed quarterly.
- **Low.** Accept and monitor; reviewed at least twice a year.

These scales are coarse on purpose. When two risks in the same cell need ranking, or when a decision turns on the size of a loss, move to quantification with the `quantify` skill rather than refining the matrix.
