# Lifecycle and status

These statuses and moves are a default. The brief's own statuses replace them; map each one below to one of them.

## Statuses

| Status | Meaning |
|---|---|
| Proposed | Written by `identify`; the owner has not agreed to it yet. |
| Open | The owner has agreed it is a risk and owns it. No treatment is decided yet, or the treatment is still being carried out. |
| Treated | The planned treatment is in place and the residual rating has been assessed again with evidence. The risk is still monitored. |
| Accepted | A named person decided to carry the risk as it stands, with a date and an end date. |
| Closed | The risk no longer applies, with the reason and the person who decided. |

A merged entry and an entry that became an issue are closed, with the reason "merged into" or "became issue" and the identifier it went to.

## Moves and the evidence each needs

| From | To | Evidence needed in the inputs |
|---|---|---|
| Proposed | Open | The proposed owner agreed to own it. |
| Proposed | Closed | A named person decided it is no risk, with the date and reason. |
| Open | Treated | The treatment's actions are done, and `assess` has rated the residual risk again with evidence that the controls work. |
| Open or Treated | Accepted | A named person decided to accept it, with the date and an end date (see `escalation-and-acceptance.md`). |
| Accepted | Open | The acceptance's end date has passed, or the residual rating has risen since it was accepted. |
| Any | Closed | A named person decided to close it, with the date and the reason: the cause is gone, the activity has ended, the risk merged into another, or it became an issue. |

When the evidence is missing, the entry keeps its status and the missing piece becomes an open question for the person who can supply it. A move is never made because it was asked for alone.

A transfer (insurance, contract or a third party taking the consequence) is a treatment, recorded in the entry's treatment field with the named person who decided and the date. The entry stays open or treated, because the organisation still carries what the transfer does not cover.

## Review cadence

The next review date follows from the residual rating and the cadence the risk policy gives. With none given, use the default in the scales resource and say so:

| Residual rating | Default review |
|---|---|
| Very high | Escalated now; reviewed at least monthly until within appetite. |
| High | Monthly. |
| Medium | Quarterly. |
| Low | At least twice a year. |

An accepted entry is also reviewed by its acceptance's end date. A review date that has passed is marked overdue in the register and listed in the reply. A review records its date, who took part, and what changed; an entry reviewed with no change says so.
