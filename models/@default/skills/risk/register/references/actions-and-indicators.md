# Actions and key risk indicators

## Actions

An action is a piece of work that carries out a treatment. Each action has:

- an identifier within its entry, for example `RSK-007-A1`, unless the brief gives a scheme;
- a description that says what will be done, in one sentence;
- one owner, a named person (two owners means two actions);
- a due date;
- a status: Planned, In progress, Done or Cancelled, with the date of the last change and its source.

An action with no owner or no due date is written as incomplete, and the missing piece becomes an open question for the risk owner. An action is marked Done only when the inputs say so; a done action does not lower a rating until `assess` rates the risk again with evidence.

An action is **overdue** when its due date has passed and it is not Done or Cancelled. Overdue actions are listed in the reply and in the overdue actions report. A new due date is recorded only from the owner, with the old date kept beside it.

## Key risk indicators

A key risk indicator is a measure that moves before the event happens, so the owner sees the risk rising. Each indicator has:

- the measure, stated so two people would take the same reading;
- a threshold (and an early warning level where the brief uses two), with its source;
- the current value, its date and its source;
- the person who reads it, and how often.

Prefer indicators that track the cause, such as the share of servers past their patch date, over indicators that count the event after it has happened. A threshold comes from the risk policy, the risk owner or a named person's judgement, labelled as such. The register never sets a threshold of its own.

When a current value crosses its threshold, mark the entry for review now, list it in the reply, and propose to the owner that `assess` rates it again.
