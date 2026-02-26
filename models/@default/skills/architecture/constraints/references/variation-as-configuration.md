# Variation as configuration

How a constraint that differs between markets, tenants or jurisdictions is recorded so the design handles the difference with configuration and policy.

## The rule

A constraint that applies everywhere with different values is recorded once. The difference becomes a named configuration or policy value with one entry per market, tenant or jurisdiction. The design reads the value; it never tests which market it runs in.

## Writing the value

| Field | Content |
|---|---|
| Name | Lower case words joined by `_`, such as `record_retention_years`. |
| Meaning | What the value controls, in one sentence. |
| Entries | One entry per market, tenant or jurisdiction, each with its value and its source. |
| Default | The value for a market not yet listed, or "none: a new market cannot start until its entry is set". The safer choice is no default. |
| Kind | Configuration, when it is a number, a list or a setting; policy, when it is a rule a person approves, such as who may sign off a change. |

## When one value for all is offered

Using the strictest value everywhere is sometimes simpler, and sometimes wrong: a longer retention in one market can break a shorter maximum in another. When the inputs or a person propose one value for all, record the per-market entries anyway, show whether the strictest value breaks any market's limit, and put the choice to a person with a recommendation.

## Conflicts

When two markets' limits cannot both be met by any value, such as one market requiring a shared record to be deleted after two years and another requiring the same record to be kept for five, record both, mark the conflict, and put it to a person. A conflict is never settled by choosing one market's rule.
