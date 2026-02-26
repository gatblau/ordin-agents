---
apiVersion: ai.enterprise/v1
kind: context-resource
metadata:
  id: "urn:ordin:default:context-resources:azure-platform-reference"
  name: Azure platform reference
  version: 1.0.0
  owner: gatblau
  description: "Microsoft Azure services mapped to the platform skill's provider-neutral service families, with when to choose each, when not to, its resilience scope and the questions to check against current Azure documentation, plus Azure's names for the disaster recovery strategies, security reference architecture, landing zone and well-architected framework. Load it only when the brief or the inputs name Azure as the cloud provider."
---

# Azure platform reference

Provider detail for the `platform` skill, used only when the brief names Microsoft Azure. The reasoning stays in the skill's provider-neutral families; this reference says which Azure service fits each neutral kind. It is written in our own words.

## How to use this reference

- Quotas, prices, service levels and limits change, and this reference holds none of them. Every figure an option needs is checked against current Azure documentation, the Quotas page of the portal or the Azure pricing calculator, and marked as such until it is.
- Service names and features change too. A name here is checked against current Azure documentation before it goes into a decision.
- Resilience scope uses Azure terms: an availability zone is one location within a region; many regions hold several zones, and many are paired with another region. "Zonal" means one zone, "zone-redundant" or "regional" means spread across the zones of one region, "global" means served from many regions.
- When the inputs name a service this reference does not cover, the inputs win, and the service is marked to check.

## Compute

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Functions | Azure Functions | Code run per event or request. | Short, stateless, event-driven work with uneven load. | Work runs longer than the plan's time limit, needs a steady process, or cold starts break a latency target. | Regional; zone-redundant on plans that support it |
| Managed containers | Azure Container Apps | Containers with no servers or cluster to manage. | Long-running services with a custom runtime and little appetite for cluster work. | The workload needs host-level control or special hardware. | Regional; zone-redundant when set |
| Managed container orchestration | Azure Kubernetes Service (AKS) | Kubernetes with an Azure-run control plane. | Many services needing Kubernetes features, and a team able to run it. | The team has no Kubernetes skills or the services are few. | Regional when node pools span zones |
| Virtual machines | Azure Virtual Machines | Whole machines, scaled with virtual machine scale sets. | Software needs a full machine, special hardware or a machine-bound licence. | A managed kind meets the need with less operational work. | Zonal per machine; regional with a scale set across zones |

Check against current documentation:
- What are the time limits, memory range and scale limits for the chosen Functions hosting plan and Container Apps plan?
- How long are cold starts for the chosen plan, and does a plan with always-ready instances suit the latency target?
- Which machine sizes are offered in the chosen region and zones?

## Data

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Relational database | Azure SQL Database or Azure Database for PostgreSQL flexible server | Relational data with transactions. | Records with relations and invariants, such as a ledger or orders. | Access is by key at very high volume with no relations. | Regional when zone-redundant; geo-replicas or failover groups for a second region |
| Key-value or document store | Azure Cosmos DB | Items and documents by key, with a choice of consistency levels. | High volume reads and writes by key with a known access pattern, or several write regions. | Queries cross many fields, or a ledger needs relational invariants. | Regional; several regions, with writes in one or many |
| In-memory cache | Azure Managed Redis or Azure Cache for Redis | Managed in-memory cache. | Repeated reads that may be slightly stale, and session data. | The data must survive as the record. | Zonal, or zone-redundant by tier; geo-replication by tier |
| Object storage | Azure Blob Storage | Objects and files with lifecycle rules. | Documents, media, exports, backups and archives. | Data needs transactions or low latency updates in place. | By redundancy setting: one zone, zone-redundant, or copied to the paired region |

Check against current documentation:
- What does each Cosmos DB consistency level guarantee, and which suits the target?
- Is the chosen region's paired region inside the permitted area, for storage redundancy that copies there?
- Which Azure SQL Database or PostgreSQL tiers support zone redundancy in the chosen region?

## Integration

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Event bus | Azure Event Grid | Routing events by filter to subscribers. | Loosely joined services reacting to events. | Strict ordering or replay of a long history is needed. | Regional |
| Queue | Azure Service Bus queues | Work held until one consumer takes it, with sessions for ordering. | Smoothing peaks and decoupling a caller from a worker. | Several consumers need the same message. | Regional; zone-redundant by tier |
| Publish and subscribe | Azure Service Bus topics | One message to many subscriptions. | Fan out of notices. | Consumers need to replay past messages. | Regional; zone-redundant by tier |
| Event stream | Azure Event Hubs | Ordered, replayable streams, with an Apache Kafka compatible endpoint. | Ordered, replayable streams at high volume, or Kafka clients. | Volumes are low and a queue or bus is enough. | Regional; zone-redundant by tier |
| Workflow | Azure Logic Apps or Durable Functions | Multi-step processes with state, retries and compensation. | Sagas and long-running processes. | The process is one step. | Regional |
| API gateway | Azure API Management | Front door for synchronous APIs with policies. | Public and partner APIs with throttling and authentication. | Traffic is internal between services only. | Regional; several regions by tier |

Check against current documentation:
- What delivery guarantee does each service give (at least once, ordering, duplicate detection), and where do failed messages go?
- Which tiers of Service Bus, Event Hubs and API Management give zone redundancy and geo-disaster recovery?

## Edge and protection

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Content delivery | Azure Front Door | Global entry point that caches content near users and routes to the healthiest region. | Users are far from the region, content is cacheable, or traffic must fail over between regions. | A residency constraint forbids caching data outside permitted locations. | Global |
| Web application firewall | Azure Web Application Firewall | Rule-based filtering of web requests, on Front Door or Application Gateway. | Any public web endpoint. | No public endpoint exists. | Global on Front Door; regional on Application Gateway |
| Denial of service protection | Azure DDoS Protection | Protection against traffic floods on public addresses. | Any public endpoint whose loss would breach a target. | No public endpoint exists. | Regional, per protected network |

Check against current documentation:
- Which edge locations could cache data, and can they be limited to permitted areas?
- What protection applies by default, and what does Azure DDoS Protection add?

## Identity and security

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Workforce identity | Microsoft Entra ID | Staff sign-in and access. | Every estate with staff access. | Always needed where staff have access. | Global |
| Customer identity | Microsoft Entra External ID | Sign-up and sign-in for external users. | Solutions with external users and no other identity provider. | The organisation already runs a customer identity provider. | Global |
| Service and agent identity | Managed identities | Credentials for services and agents with no secrets to keep. | Every service and AI agent. | Always needed. | Global |
| Key management | Azure Key Vault keys, or Azure Key Vault Managed HSM | Creating, storing and rotating keys. | Encryption at rest and signing. | Always needed where data is encrypted. | Regional, replicated within the region and to the paired region |
| Secrets store | Azure Key Vault secrets | Keeping secrets. | Every secret the system uses. | Always needed. | Regional, replicated within the region and to the paired region |
| Threat detection and posture | Microsoft Defender for Cloud, with Microsoft Sentinel for detection and response | Threat detection, posture findings and one view of incidents. | Every estate. | Always needed. | By workspace location |

Check against current documentation:
- Does Key Vault's copy to the paired region stay inside the permitted area?
- In which region does Entra ID keep the tenant's data, and which data may leave it?

## Operations

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Monitoring and logging | Azure Monitor, with Log Analytics workspaces | Metrics, logs and alerts. | Every workload. | Always needed. | Regional, by workspace location |
| Tracing | Application Insights | Following a request across services. | Call paths through more than one service. | The organisation already traces with another tool. | Regional, by workspace location |
| Resilience assessment tooling | Reliability guidance in the Well-Architected Framework and Azure Advisor reliability recommendations | Checking a workload against its recovery objectives. | Tiers with recovery targets. | No recovery target is set. | Not applicable |
| Backup | Azure Backup, and Azure Site Recovery for machine replication | Backup plans and restores; replication of machines to a second region. | Every store whose loss would breach a recovery point. | Always needed where such a store exists. | Regional vaults; copies to the paired region by setting |
| Fault injection | Azure Chaos Studio | Injecting failures to test recovery. | Tiers whose recovery must be proven by test. | No safe place to run the test is set up. | Regional |

Check against current documentation:
- Can a backup vault be made immutable so the workload cannot delete its backups?
- Which faults does Chaos Studio support for the chosen services?

## Governance

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Account or project structure | Management groups and subscriptions | Subscriptions grouped under management groups, one per environment, tenant or jurisdiction where needed. | Every estate with more than one workload or environment. | Always needed. | Global |
| Guard rails | Azure Policy | Policies that limit what any subscription may do, such as allowed locations. | Enforcing residency and security constraints. | Always needed where such constraints exist. | Global |
| Landing zone | Azure landing zones, from the Cloud Adoption Framework | Setting up a governed base of management groups, subscriptions, network, identity and logging. | A new estate, or one without a governed base. | The organisation already runs its own landing zone. | Global |

Check against current documentation:
- Which services are not limited by an allowed locations policy?
- Which policies does the landing zone apply by default?

## AI services

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Managed model access | Azure AI Foundry | Calling models through Azure, within Azure access controls. | AI features must keep data inside the Azure estate. | The requirements call for no AI feature. | Regional, or a global or data zone deployment by choice |
| Guardrails | Azure AI Content Safety and Foundry content filters | Filtering prompts and answers. | Every AI feature exposed to users or untrusted text. | Always needed where an AI feature exists. | Regional |

The model is the person's choice and is not named here.

Check against current documentation:
- Which models are offered in the permitted regions, and does a global or data zone deployment send data outside them?
- What does Azure keep of prompts and answers, and for how long?

## Data residency

- Data placed in a region stays there unless a service replicates it, a redundancy setting copies it to the paired region, or a person moves it. Name every replication, backup copy and global service.
- Some services are global by design (Entra ID, Front Door, Azure Policy); say what data they hold and where it is stored.
- Enforce the permitted locations with an allowed locations policy at the management group.

## Disaster recovery strategies

Azure's reliability guidance describes active-passive designs with cold, warm or hot standby, and active-active designs:

| Neutral strategy | Azure name | Services often used |
|---|---|---|
| Backup and restore | Backup and restore, or active-passive with cold standby | Azure Backup, storage copied to the paired region |
| Pilot light | Active-passive with cold standby, data replicated | Geo-replicas or failover groups, compute started at failover |
| Warm standby | Active-passive with warm standby | A smaller running copy in a second region; Azure Site Recovery for machines |
| Active/active | Active-active | Cosmos DB with several write regions, Front Door routing across regions |

## Security reference architecture and landing zone

| Neutral term | Azure name |
|---|---|
| Security reference architecture | Microsoft Cybersecurity Reference Architectures (MCRA), with the security design area of Azure landing zones |
| Separate place for security tooling | The management subscription in the platform landing zone |
| Separate place for logs | A central Log Analytics workspace in the management subscription, with locked storage for audit logs |
| Guard rails applied from above | Azure Policy assigned at management groups |
| Landing zone | Azure landing zone: a platform landing zone and application landing zones |

## Well-architected framework

Microsoft publishes the Azure Well-Architected Framework, with the Azure Well-Architected Review for assessments. It has five pillars, and treats sustainability as separate workload guidance:

| Lens concern | Azure pillar |
|---|---|
| Operational excellence | Operational excellence |
| Security | Security |
| Reliability | Reliability |
| Performance efficiency | Performance efficiency |
| Cost optimisation | Cost optimization |
| Sustainability | Sustainable workload guidance, outside the five pillars |

## Run cost

- Prices: the Azure pricing calculator and the published price lists. Every price not in the inputs is marked to check there.
- Quotas: the Quotas page of the portal.
- Cost allocation: tags on resources, Microsoft Cost Management for reports, and budgets with alerts.
- Check against current documentation: which resources pass their tags into cost data, and how traffic between zones and regions is charged.
