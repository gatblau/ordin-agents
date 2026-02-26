# Service families

The provider-neutral families every platform option is placed in. The skill reasons in these families and their kinds. Each provider reference in this catalogue has one section per family, under the same heading, so a provider's services are always read against this list. A further provider is added as one more reference written against the same headings.

A brief may give its own list of approved services; it wins, and each of its services is placed in one of these families.

## Compute

Where code runs.

| Kind | What it is | Suits |
|---|---|---|
| Functions | Code run once per event or request, with no server to manage, scaled by the provider and often to zero. | Short, stateless work driven by events, with uneven load. |
| Managed containers | Containers run by the provider with no cluster to manage. | Services that run for longer, need a steady process or a custom runtime, without the work of a cluster. |
| Managed container orchestration | A cluster the team configures, with the control plane run by the provider. | Many services that need fine control of scheduling, networking or placement, with a team able to run a cluster. |
| Virtual machines | Whole machines the team manages, from the operating system up. | Software that needs a full machine, special hardware, or a licence tied to one. |

## Data

Where data is stored and read.

| Kind | What it is | Suits |
|---|---|---|
| Relational database | Tables with transactions across rows and a query language. | Records with relations and invariants, such as a ledger, an order or a balance. |
| Key-value or document store | Items read and written by key, scaled by partition. | High volumes of simple reads and writes by key, with a known access pattern. |
| In-memory cache | Data held in memory in front of a slower store. | Repeated reads that may be slightly stale, and short-lived session data. |
| Object storage | Files and blobs kept by key, with lifecycle rules. | Documents, media, exports, backups and archives. |

## Integration

How parts of the system talk to each other and to others.

| Kind | What it is | Suits |
|---|---|---|
| Event bus | Routes events from producers to the consumers that subscribe by rule. | Loosely joined services reacting to things that happened. |
| Queue | Holds work until one consumer takes it. | Smoothing peaks, retrying work, and decoupling a caller from a slower worker. |
| Publish and subscribe | Sends one message to many subscribers. | Fan out of a notice to several consumers. |
| Event stream | An ordered, replayable log of events, read by many consumers at their own pace. | High volumes, ordering by key, replay, and stream processing. |
| Workflow | Runs a multi-step process with state, retries and compensation. | Long-running processes and sagas. |
| API gateway | The front door for synchronous calls, with routing, throttling and authentication. | Public and partner APIs. |

## Edge and protection

What sits between users and the system.

| Kind | What it is | Suits |
|---|---|---|
| Content delivery | Caches content close to users. | Static content, media and cacheable responses for users far from the region. |
| Web application firewall | Filters requests by rule before they reach the system. | Any public web endpoint. |
| Denial of service protection | Absorbs floods of traffic aimed at the system. | Any public endpoint whose loss would breach a target. |

## Identity and security

Who and what may act, and how secrets and threats are handled.

| Kind | What it is | Suits |
|---|---|---|
| Workforce identity | Sign-in and access for staff. | Every solution with staff access. |
| Customer identity | Sign-up and sign-in for the solution's own users. | Solutions with external users. |
| Service and agent identity | Identities for services and AI agents, with no long-lived secrets. | Every call from one part to another. |
| Key management | Creates, stores and rotates encryption keys. | Encryption at rest, signing. |
| Secrets store | Keeps passwords, tokens and connection strings out of code. | Every secret the system uses. |
| Threat detection and posture | Watches the estate for threats and misconfiguration and reports them in one place. | Every estate. |

## Operations

How the system is watched, backed up and tested.

| Kind | What it is | Suits |
|---|---|---|
| Monitoring and logging | Metrics, logs and alerts. | Every workload. |
| Tracing | Follows one request across services. | Any call path through more than one service. |
| Resilience assessment tooling | Checks a workload's setup against recovery objectives. | Tiers with recovery targets. |
| Backup | Takes, keeps and restores copies of data on a schedule. | Every store whose loss would breach a recovery point. |
| Fault injection | Injects failures on purpose to test recovery. | Tiers whose recovery must be proven by test. |

## Governance

How the estate is divided and kept within its rules.

| Kind | What it is | Suits |
|---|---|---|
| Account or project structure | Separate accounts or projects for environments, tenants or jurisdictions, under one organisation. | Isolation, residency and clear cost ownership. |
| Guard rails | Policies applied from above that a workload cannot remove, such as allowed regions. | Enforcing residency and security constraints across the estate. |
| Landing zone | The prepared base of identity, network, logging and guard rails each workload is placed into. | Every estate with more than one workload or team. |

## AI services

Managed access to AI models and the controls around them. This catalogue names the family and leaves the choice of model to the person.

| Kind | What it is | Suits |
|---|---|---|
| Managed model access | Calls a model through the provider, inside the provider's region and access controls. | AI features and agents that must keep data within the estate's controls. |
| Guardrails | Filters on prompts and answers, such as blocked topics and sensitive data masking. | Every AI feature exposed to users or to untrusted text. |
