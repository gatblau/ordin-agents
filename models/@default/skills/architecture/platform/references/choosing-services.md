# Choosing services

The criteria each option is judged on, per family. An option is written with the criteria that decide it, the target or constraint behind each, and what it costs in work and money.

## Compute

| Criterion | The question to ask |
|---|---|
| Operational load | Who patches, scales and upgrades it, and does the team want that work? |
| Latency | What response time does the target set, and does the option add start-up delay? |
| Cold start | After a quiet spell, how long does the first request wait, and does any target forbid that wait? |
| State | Does the work keep state between requests? Functions and managed containers suit stateless work best. |
| Long-running work | Does a task run longer than the option allows? Check the limit in the provider reference, never from memory. |
| Team skills | What can the team run today, and what would it need to learn? |
| Cost shape | Does cost follow use, or is it paid whether used or not? Uneven load favours paying per use; steady high load can favour reserved capacity. |

A rule of thumb, which the inputs override: prefer the kind with the least operational load that still meets the targets.

## Data

| Criterion | The question to ask |
|---|---|
| Consistency | Must every reader see the latest write, or may it see an older one for a time? |
| Transactions | Must several records change together or not at all? |
| Ledger needs | Must records never be changed or lost once written, with a full history? A ledger needs transactions, append-only records and an audit trail, and usually a relational store with one owner per record. |
| Access pattern | Are reads by key, by query across fields, or by range? |
| Volume and growth | How much data, how fast it grows, and how long it is kept under the retention constraint. |
| Recovery | What recovery point the tier needs, and whether the store replicates across zones or regions to meet it. |

## Integration

| Need | Kind to prefer |
|---|---|
| React to something that happened, with several consumers | Event bus, or publish and subscribe |
| Hand work to one worker at its own pace | Queue |
| Keep order per key, replay history, or process high volumes | Event stream |
| Run several steps with retries and compensation | Workflow |
| Expose a synchronous API to users or partners | API gateway |

Each option says how a message that cannot be processed is kept and replayed, and whether a consumer may receive one message twice, so consumers are written to be idempotent.

## Edge and protection

Any public endpoint gets a web application firewall and denial of service protection, unless a constraint says otherwise. Content delivery is offered when users are far from the region or content is cacheable; a residency constraint can limit where cached content may sit.

## Identity and security

The choices here follow the security architecture. The platform options name which kind carries each control the security architecture gives (by `CTL-` identifier), and design no control of their own.

## Operations

Every option says what it reports, where backups go and how they are restored, and how recovery is tested. A tier whose recovery must be proven needs backup and fault injection named.

## Governance

The account or project structure follows the isolation model and the residency constraints (`residency-and-tenancy.md`). Guard rails enforce the allowed regions.

## AI services

Offer managed model access only when the requirements call for an AI feature. Name the guardrails and the human approval steps the security architecture gives. Never name a model; the person chooses it, and the reply says so.

## Managed or self-run

For any family, a managed service moves work from the team to the provider and ties the solution more closely to that provider. Say both sides, and raise lock-in as a risk when the exit cost is high.
