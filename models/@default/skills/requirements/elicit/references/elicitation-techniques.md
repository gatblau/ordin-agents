# Stakeholders and elicitation techniques

How to find the people whose needs count, and which way of gathering requirements fits which situation. The analyst works from the inputs it is given; it uses this guide to read those inputs well and to say which technique should gather what is still missing.

## Stakeholder analysis

1. List every person or group the inputs name, quote or imply: users, customers, operators, support staff, owners of systems being replaced, regulators, finance, partners.
2. For each, note what they need from the solution, how much the solution affects them, and how much say they have over it.
3. Mark each one as heard (an input records their views) or not heard. A group the solution affects strongly that is not heard is a gap, and the reply says so.
4. Note where two groups' needs pull against each other. These become conflicts in the feature list, never a silent choice.

| Stakeholder | Needs | Affected | Say over it | Heard in |
|---|---|---|---|---|

## Techniques and when each fits

| Technique | Fits when | Gives | Watch for |
|---|---|---|---|
| Interview | One person or role holds knowledge others lack; the topic is sensitive. | Depth, reasons, the vocabulary people use. | One view taken as everyone's. |
| Workshop | Several groups must agree; boundaries between areas are unclear. | Shared terms, agreed priorities, conflicts surfaced early. | Loud voices; decisions recorded without who made them. |
| Document analysis | Policies, contracts, manuals or old specifications exist. | Rules and constraints with a clear source. | Documents out of date with how work is done today. |
| Observation | Work is routine and people find it hard to describe. | What people actually do, including workarounds. | Watching changes behaviour; a small sample. |
| Prototyping | Needs are about how a screen or flow feels; people react better than they describe. | Concrete reactions and missing steps. | A prototype read as a promise of design. |
| Reverse engineering | A system being replaced has behaviour nobody wrote down. | Behaviour with evidence tags, through an as-built design. | Behaviour that exists only by accident, read as required. |
| Questionnaire | Many people, a few clear questions, numbers needed. | Breadth and rough proportions. | Shallow answers; leading questions. |

When the inputs come from only one technique, say which others would close the main gaps, and why.

## Reading each kind of input

- **Wish lists and roadmaps.** Each item is a stakeholder need, not a requirement yet. Ask what problem it solves and for whom.
- **Market or customer profiles.** Source of stakeholders and their goals. A figure in a profile is quoted with its source and date, never extended.
- **Interview and workshop notes.** Each point carries the session and date. Where notes record a decision, note who made it.
- **Existing documentation.** Check its date. A rule in an old document is a candidate until someone confirms it still holds.
- **As-built designs.** Read the four buckets as the catalogue schema describes. Behaviour in *Observed but not required* needs a person to decide whether to keep it.
