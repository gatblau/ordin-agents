# Disaster recovery

How to choose a recovery strategy for each tier, keep its data consistent, and prove it works.

## The four strategies

The names are the glossary's and are common across cloud providers. The recovery figures below are the usual order of magnitude for each strategy, for comparing them; they are not a promise for any platform, and the design must show its own.

| Strategy | What runs in the second location | Usual recovery time | Usual data loss | Relative cost |
|---|---|---|---|---|
| Backup and restore | Backups only. Everything is rebuilt after the disaster. | Hours to days | Everything since the last backup, usually hours | Lowest |
| Pilot light | Replicated data and a minimal core; the rest is started at failover. | Tens of minutes to hours | Minutes, from replication lag | Low |
| Warm standby | A smaller but working copy, scaled up at failover. | Minutes | Seconds to minutes, from replication lag | Medium to high |
| Active/active | Full copies serving traffic in two or more locations. | Seconds to minutes | Near zero with synchronous replication; seconds with asynchronous | Highest |

## Choosing a strategy

1. Take the tier's recovery time objective and recovery point objective, with their target identifiers.
2. Remove every strategy whose usual recovery time exceeds the recovery time objective, and every strategy whose usual data loss exceeds the recovery point objective.
3. From what is left, propose the one with the lowest cost and complexity, and say why each cheaper strategy was removed.
4. Check the residency constraints and the budget. When the strategy needs a second location the constraints forbid, or costs more than the budget allows, record both sides and put the choice to a person.
5. When no strategy is left, say so, and put to a person whether to relax the objective, spend more, or accept the risk.

A recovery point near zero rules out backup and restore and pilot light, because both lose the data written since the last backup or the replication lag. A recovery time of minutes rules out backup and restore.

## Replication and consistency

- **Synchronous replication** writes to both locations before confirming. Data loss is near zero, but every write waits for the further location, which adds latency and can stop writes when the link fails.
- **Asynchronous replication** confirms first and copies after. Writes stay fast, and the lag at the moment of failure is the data lost.
- **Conflicts in active/active.** When two locations accept writes to the same record, the design needs a rule: one location owns each record, writes are merged, or the last write wins. A ledger or balance usually needs one owner per record, so that no update is lost.
- **Backups still matter** under every strategy: replication copies a corruption or a deletion as faithfully as good data. Keep backups that cannot be changed, and say how far back they reach.

## Failover and failback

Say who decides to fail over and how: automatically on a health signal, or by a person following a runbook. Automatic failover is faster and can fire on a false alarm; manual failover is slower and depends on someone being reachable. Say how the tier returns to its first location once that location is healthy.

## Testing

- **Restore test:** restore a backup into a clean environment and check the data, at least for every tier that relies on backups.
- **Failover exercise:** move a tier to its second location under real conditions, measure the actual recovery time and data loss, and compare them with the objectives.
- **Game day:** a planned exercise in which a team handles a simulated disaster end to end, including communication.

Propose a test and a frequency per tier, Tier 1 most often. A strategy with no test result is reported as unproven, and the gap goes to the risk manager.
