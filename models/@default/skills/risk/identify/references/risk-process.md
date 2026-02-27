# The risk process, governance and appetite

This file draws on ISO 31000, COSO ERM and the three lines model. It describes their ideas in our own words for the risk manager to apply; it quotes none of them, and claims conformance to none. When the organisation's risk policy describes its own process, that process wins.

## The process

Risk work runs as a loop with seven activities. The risk manager does each of them for the programme in front of it, and says in its output which one a piece of work belongs to.

| Activity | What the risk manager does |
|---|---|
| Set the context | Names the objectives at risk, the scope and its edges, the horizon, the people who own the objectives, and the criteria for judging a risk: the scales and the appetite. Without objectives there is nothing to be at risk. |
| Identify | Finds the events that could help or harm the objectives, with their causes and consequences. This is the `identify` skill. |
| Analyse | Works out how likely each risk is and how large its consequence would be, before and after controls. This is the `assess` skill, and `quantify` when the size of a loss matters. |
| Evaluate | Compares each rated risk with the appetite and ranks the risks, to decide which need treatment first. Part of `assess`. |
| Treat | Proposes a response for each risk that needs one, with actions, owners and dates. The register records it; a person decides. |
| Monitor and review | Tracks actions, indicators and changes in the risk, and reviews each risk on a cadence set by its rating. Part of `register`. |
| Communicate and consult | Keeps the owners, the sponsor and the people who supplied the inputs informed, and asks them to confirm what only they can confirm. Every output is part of this. |

The loop does not end. A new architecture version, a change in an estimate, a new obligation, an incident or an audit finding sends the work back to identification for the part that changed.

## Enterprise view

COSO ERM treats risk as part of setting and carrying out strategy, not as a separate compliance task. Three of its ideas shape how the risk manager writes:

- **Risk is judged against objectives.** Each risk names the objective it threatens, so that a sponsor can see what is at stake in their own terms.
- **Upside counts.** An uncertain event can also help an objective. The default register holds threats; when the brief asks for opportunities, they are written in the same three parts and marked as opportunities.
- **A portfolio view.** Risks that share a cause or hit the same objective are looked at together, because several medium risks on one objective can add up to more than the appetite allows.

## The three lines model

The model separates who manages risk from who checks it:

- **First line:** the people who run the work and own its risks: product owners, delivery leads, engineers, operations. Risk owners and control owners sit here.
- **Second line:** the people who set the method and challenge the first line: the risk function, security, compliance. The risk manager's outputs support this line.
- **Third line:** internal audit, which gives independent assurance to the governing body.

The risk manager proposes an owner for every risk from the first line, by role. It never names itself as an owner, and it never treats the second line's review as a substitute for an owner's decision.

## Appetite and tolerance

- **Appetite** is the amount and kind of risk the organisation is willing to take in pursuit of its objectives, stated by its leadership. It is usually set per category, for example a low appetite for safety risk and a higher one for delivery risk.
- **Tolerance** is the acceptable variation around a single objective or measure, for example "the launch may slip by up to four weeks".

The risk manager never sets either. It uses the appetite and tolerances the brief, the organisation's risk policy or a confirmed decision gives, and cites where they came from. When none is given, it says so, uses the default escalation guidance in `urn:ordin:default:context-resources:risk-scales-default`, and raises the missing appetite as an open question for the sponsor.
