---
apiVersion: ai.enterprise/v1
kind: context-resource
metadata:
  id: "urn:ordin:default:context-resources:google-cloud-platform-reference"
  name: Google Cloud platform reference
  version: 1.0.0
  owner: gatblau
  description: "Google Cloud services mapped to the platform skill's provider-neutral service families, with when to choose each, when not to, its resilience scope and the questions to check against current Google Cloud documentation, plus Google Cloud's names for the disaster recovery strategies, security reference architecture, landing zone and well-architected framework. Load it only when the brief or the inputs name Google Cloud as the cloud provider."
---

# Google Cloud platform reference

Provider detail for the `platform` skill, used only when the brief names Google Cloud. The reasoning stays in the skill's provider-neutral families; this reference says which Google Cloud service fits each neutral kind. It is written in our own words.

## How to use this reference

- Quotas, prices, service levels and limits change, and this reference holds none of them. Every figure an option needs is checked against current Google Cloud documentation, the Quotas page of the console or the Google Cloud Pricing Calculator, and marked as such until it is.
- Service names and features change too. A name here is checked against current Google Cloud documentation before it goes into a decision.
- Resilience scope uses Google Cloud terms: a zone is one location within a region; a region holds several zones; dual-region and multi-region locations span more than one region. "Zonal" means one zone, "regional" means spread across the zones of one region, "global" means served from many regions.
- When the inputs name a service this reference does not cover, the inputs win, and the service is marked to check.

## Compute

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Functions | Cloud Run functions | Code run per event or request. | Short, stateless, event-driven work with uneven load. | Work runs longer than the request time limit, needs a steady process, or cold starts break a latency target. | Regional |
| Managed containers | Cloud Run | Containers with no servers or cluster to manage. | Long-running services with a custom runtime and little appetite for cluster work. | The workload needs host-level control or special hardware. | Regional |
| Managed container orchestration | Google Kubernetes Engine (GKE) | Kubernetes with a Google-run control plane; Autopilot mode also runs the nodes. | Many services needing Kubernetes features, and a team able to run it. | The team has no Kubernetes skills or the services are few. | Zonal or regional cluster, by choice |
| Virtual machines | Compute Engine | Whole machines, scaled with managed instance groups. | Software needs a full machine, special hardware or a machine-bound licence. | A managed kind meets the need with less operational work. | Zonal per instance; regional with a regional managed instance group |

Check against current documentation:
- What are the request time limit, memory range and instance quotas for Cloud Run and Cloud Run functions in the chosen region?
- How long are cold starts for the chosen runtime and size, and does a minimum instance setting suit the latency target?
- Is a GKE cluster created zonal or regional by default, and what does each mean for the control plane?

## Data

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Relational database | Cloud SQL, AlloyDB for PostgreSQL or Spanner | Relational data with transactions. Spanner adds strong consistency across regions. | Records with relations and invariants, such as a ledger or orders; Spanner when one consistent store must span regions. | Access is by key at very high volume with no relations. | Cloud SQL and AlloyDB regional with high availability set; Spanner regional or multi-region |
| Key-value or document store | Firestore or Bigtable | Documents by key (Firestore); wide rows at very high volume (Bigtable). | High volume reads and writes by key with a known access pattern. | Queries cross many fields, or a ledger needs relational invariants. | Regional or multi-region (Firestore); zonal, or replicated across zones and regions (Bigtable) |
| In-memory cache | Memorystore | Managed in-memory cache. | Repeated reads that may be slightly stale, and session data. | The data must survive as the record. | Zonal, or regional with replicas, by tier |
| Object storage | Cloud Storage | Objects and files with lifecycle rules. | Documents, media, exports, backups and archives. | Data needs transactions or low latency updates in place. | Regional, dual-region or multi-region, by bucket location |

Check against current documentation:
- What consistency does each store give for reads after writes, including across regions?
- Which Spanner instance configurations are offered in the permitted regions?
- Which Cloud Storage locations keep every copy inside the permitted area?

## Integration

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Event bus | Eventarc | Routing events by filter to subscribers. | Loosely joined services reacting to events. | Strict ordering or replay of a long history is needed. | Regional |
| Queue | Cloud Tasks | Work held until one handler takes it. | Smoothing peaks and decoupling a caller from a worker. | Several consumers need the same message. | Regional |
| Publish and subscribe | Pub/Sub | One message to many subscriptions, with optional ordering keys. | Fan out of notices, and decoupled delivery at high volume. | A consumer needs the full history of a stream from its start. | Global service; message storage can be limited to chosen regions |
| Event stream | Google Cloud Managed Service for Apache Kafka | Managed Apache Kafka. | Ordered, replayable streams at high volume, or an existing Kafka estate. | Volumes are low and a queue or bus is enough. | Regional |
| Workflow | Workflows | Multi-step processes with state, retries and compensation. | Sagas and long-running processes. | The process is one step. | Regional |
| API gateway | API Gateway or Apigee | Front door for synchronous APIs; Apigee adds full API management. | Public and partner APIs with throttling and authentication. | Traffic is internal between services only. | Regional (API Gateway); by deployment (Apigee) |

Check against current documentation:
- What delivery guarantee does each service give (at least once, exactly once, ordering), and where do failed messages go?
- Can Pub/Sub message storage be limited to the permitted regions, and how?
- What message size, retention and throughput quotas apply?

## Edge and protection

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Content delivery | Cloud CDN | Caching content near users, behind a global load balancer. | Users are far from the region or content is cacheable. | A residency constraint forbids caching data outside permitted locations. | Global |
| Web application firewall | Google Cloud Armor | Rule-based filtering of web requests at the load balancer. | Any public web endpoint. | No public endpoint exists. | Global or regional, by load balancer |
| Denial of service protection | Google Cloud Armor | Protection against traffic floods at the load balancer; the paid tier adds more. | Any public endpoint. | No public endpoint exists. | Global or regional, by load balancer |

Check against current documentation:
- Which edge locations could cache data, and can they be limited to permitted areas?
- What does Cloud Armor's standard tier include, and what does its paid tier add?

## Identity and security

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Workforce identity | Cloud Identity, or Workforce Identity Federation with the organisation's identity provider | Staff sign-in and access. | Every estate with staff access. | Always needed where staff have access. | Global |
| Customer identity | Identity Platform | Sign-up and sign-in for external users. | Solutions with external users and no other identity provider. | The organisation already runs a customer identity provider. | Global |
| Service and agent identity | Service accounts and Workload Identity Federation | Credentials for services and agents with no long-lived keys. | Every service and AI agent. | Always needed. | Global |
| Key management | Cloud KMS | Creating, storing and rotating keys. | Encryption at rest and signing. | Always needed where data is encrypted. | Regional, dual-region, multi-region or global, by key ring location |
| Secrets store | Secret Manager | Keeping and rotating secrets. | Every secret the system uses. | Always needed. | Replicated automatically, or to chosen regions |
| Threat detection and posture | Security Command Center | Threat detection, misconfiguration findings and one view of posture. | Every estate. | Always needed. | Organisation-wide |

Check against current documentation:
- Which Secret Manager replication setting keeps secrets inside the permitted regions?
- Which Security Command Center tier includes the detection the security architecture needs?

## Operations

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Monitoring and logging | Cloud Monitoring and Cloud Logging | Metrics, logs and alerts. | Every workload. | Always needed. | Global service; log storage location chosen per log bucket |
| Tracing | Cloud Trace | Following a request across services. | Call paths through more than one service. | The organisation already traces with another tool. | Global |
| Resilience assessment tooling | No single service covers this; the Well-Architected Framework's reliability guidance and the disaster recovery planning guide are used instead | Checking a workload against its recovery objectives. | Tiers with recovery targets. | No recovery target is set. | Not applicable |
| Backup | Backup and DR Service | Central backup plans and restores. | Every store whose loss would breach a recovery point. | Always needed where such a store exists. | Regional; vaults in chosen locations |
| Fault injection | No first-party service is described here; fault injection is run with the team's own tools | Injecting failures to test recovery. | Tiers whose recovery must be proven by test. | No safe place to run the test is set up. | Not applicable |

Check against current documentation:
- Can a backup vault be locked so the workload cannot delete its backups, and in which locations?
- Does Google Cloud now offer a managed service for resilience assessment or fault injection?

## Governance

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Account or project structure | Resource Manager: organisation, folders and projects | Projects grouped in folders under one organisation, one per environment, tenant or jurisdiction where needed. | Every estate with more than one workload or environment. | Always needed. | Global |
| Guard rails | Organization Policy Service | Constraints that limit what any project may do, such as resource locations; Assured Workloads adds residency controls. | Enforcing residency and security constraints. | Always needed where such constraints exist. | Global |
| Landing zone | A landing zone built from the enterprise foundations blueprint | Setting up a governed base of folders, projects, network, identity and logging. | A new estate, or one without a governed base. | The organisation already runs its own landing zone. | Global |

Check against current documentation:
- Which services are not covered by the resource locations constraint?
- What does Assured Workloads add for the permitted area, and which services does it support?

## AI services

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Managed model access | Vertex AI | Calling models through Google Cloud, within its access controls. | AI features must keep data inside the Google Cloud estate. | The requirements call for no AI feature. | Regional or global endpoint, by choice |
| Guardrails | Vertex AI safety settings and Model Armor | Filtering prompts and answers. | Every AI feature exposed to users or untrusted text. | Always needed where an AI feature exists. | Regional |

The model is the person's choice and is not named here.

Check against current documentation:
- Which models are offered at regional endpoints in the permitted regions, and does a global endpoint send data outside them?
- What does Google Cloud keep of prompts and answers, and for how long?

## Data residency

- Data placed in a region stays there unless a service replicates it, a location setting spans regions, or a person moves it. Name every dual-region or multi-region location, backup copy and global service.
- Some services are global by design (identity, Pub/Sub routing, Cloud Trace); say what data they hold and where it is stored.
- Enforce the permitted locations with the resource locations organisation policy, and Assured Workloads where the inputs need it.

## Disaster recovery strategies

Google Cloud's disaster recovery planning guide describes cold, warm and hot patterns:

| Neutral strategy | Google Cloud name | Services often used |
|---|---|---|
| Backup and restore | Cold pattern | Backup and DR Service, Cloud Storage in a second region |
| Pilot light | Cold pattern with data replicated, compute started at failover | Cross-region replicas of Cloud SQL or AlloyDB, instance templates |
| Warm standby | Warm pattern | A smaller running copy in a second region |
| Active/active | Hot pattern | Spanner multi-region, a global load balancer across regions |

## Security reference architecture and landing zone

| Neutral term | Google Cloud name |
|---|---|
| Security reference architecture | Enterprise foundations blueprint (formerly the security foundations blueprint) |
| Separate place for security tooling | Security projects in the blueprint's common folder |
| Separate place for logs | A logging project with aggregated log sinks and locked log buckets |
| Guard rails applied from above | Organisation policies set on the organisation and folders |
| Landing zone | Landing zone, the term Google Cloud also uses |

## Well-architected framework

Google Cloud publishes the Google Cloud Well-Architected Framework (formerly the Architecture Framework). Its pillars map to the well-architected lens:

| Lens concern | Google Cloud pillar |
|---|---|
| Operational excellence | Operational excellence |
| Security | Security, privacy, and compliance |
| Reliability | Reliability |
| Performance efficiency | Performance optimization |
| Cost optimisation | Cost optimization |
| Sustainability | Sustainability |

## Run cost

- Prices: the Google Cloud Pricing Calculator and the published price lists. Every price not in the inputs is marked to check there.
- Quotas: the Quotas page of the console.
- Cost allocation: labels on resources, billing export for reports, and budgets with alerts.
- Check against current documentation: which resources carry labels into billing data, and how network traffic between zones and regions is charged.
