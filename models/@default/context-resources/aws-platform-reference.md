---
apiVersion: ai.enterprise/v1
kind: context-resource
metadata:
  id: "urn:ordin:default:context-resources:aws-platform-reference"
  name: AWS platform reference
  version: 1.0.0
  owner: gatblau
  description: "Amazon Web Services (AWS) services mapped to the platform skill's provider-neutral service families, with when to choose each, when not to, its resilience scope and the questions to check against current AWS documentation, plus AWS's names for the disaster recovery strategies, security reference architecture, landing zone and well-architected framework. Load it only when the brief or the inputs name AWS as the cloud provider."
---

# AWS platform reference

Provider detail for the `platform` skill, used only when the brief names Amazon Web Services (AWS). The reasoning stays in the skill's provider-neutral families; this reference says which AWS service fits each neutral kind. It is written in our own words.

## How to use this reference

- Quotas, prices, service levels and limits change, and this reference holds none of them. Every figure an option needs is checked against current AWS documentation, the Service Quotas console or the AWS Pricing Calculator, and marked as such until it is.
- Service names and features change too. A name here is checked against current AWS documentation before it goes into a decision.
- Resilience scope uses AWS terms: an Availability Zone (AZ) is one location within a Region; a Region holds several AZs. "Zonal" means one AZ, "regional" means spread across the AZs of one Region, "global" means served from many Regions.
- When the inputs name a service this reference does not cover, the inputs win, and the service is marked to check.

## Compute

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Functions | AWS Lambda | Code run per event or request. | Short, stateless, event-driven work with uneven load. | Work runs longer than the function time limit, needs a steady process, or cold starts break a latency target. | Regional |
| Managed containers | Amazon ECS on AWS Fargate | Containers with no servers or cluster nodes to manage. | Long-running services with a custom runtime and little appetite for cluster work. | The workload needs host-level control or special hardware. | Regional when tasks are spread across AZs |
| Managed container orchestration | Amazon EKS | Kubernetes with an AWS-run control plane. | Many services needing Kubernetes features, and a team able to run it. | The team has no Kubernetes skills or the services are few. | Control plane regional; nodes as placed |
| Virtual machines | Amazon EC2 | Whole machines, scaled with Auto Scaling groups. | Software needs a full machine, special hardware or a machine-bound licence. | A managed kind meets the need with less operational work. | Zonal per instance; regional with an Auto Scaling group across AZs |

Check against current documentation:
- What are the function time limit, memory range and concurrency quota in the chosen Region?
- How long are cold starts for the chosen runtime and size, and does provisioned concurrency suit the latency target?
- Which instance types and Fargate sizes are offered in the chosen Region?

## Data

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Relational database | Amazon Aurora | Relational data with transactions, compatible with MySQL or PostgreSQL. | Records with relations and invariants, such as a ledger or orders. | Access is by key at very high volume with no relations. | Regional storage across AZs; Aurora Global Database for several Regions |
| Key-value or document store | Amazon DynamoDB | Items by key, scaled by partition. | High volume reads and writes by key with a known access pattern. | Queries cross many fields, or a ledger needs relational invariants. | Regional; global tables for several Regions |
| In-memory cache | Amazon ElastiCache | Managed in-memory cache. | Repeated reads that may be slightly stale, and session data. | The data must survive as the record. | Zonal per node; regional with replicas across AZs |
| Object storage | Amazon S3 | Objects and files with lifecycle rules. | Documents, media, exports, backups and archives. | Data needs transactions or low latency updates in place. | Regional for most storage classes; cross-Region replication for several Regions |

Check against current documentation:
- What consistency does each store give for reads after writes, including across Regions?
- How does Aurora Global Database or a DynamoDB global table handle writes in more than one Region, and what replication lag is documented?
- Which S3 storage classes keep data in one AZ only?

## Integration

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Event bus | Amazon EventBridge | Routing events by rule to subscribers. | Loosely joined services reacting to events. | Strict ordering or replay of a long history is needed. | Regional |
| Queue | Amazon SQS | Work held until one consumer takes it. | Smoothing peaks and decoupling a caller from a worker. | Several consumers need the same message. | Regional |
| Publish and subscribe | Amazon SNS | One message to many subscribers. | Fan out of notices. | Consumers need to replay past messages. | Regional |
| Event stream | Amazon MSK | Managed Apache Kafka. | Ordered, replayable streams at high volume, or an existing Kafka estate. | Volumes are low and a queue or bus is enough. | Regional when brokers span AZs |
| Workflow | AWS Step Functions | Multi-step processes with state, retries and compensation. | Sagas and long-running processes. | The process is one step. | Regional |
| API gateway | Amazon API Gateway | Front door for synchronous APIs. | Public and partner APIs with throttling and authentication. | Traffic is internal between services only. | Regional |

Check against current documentation:
- What delivery guarantee does each service give (at least once, exactly once, ordering), and where do failed messages go?
- What message size, retention and throughput quotas apply in the chosen Region?

## Edge and protection

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Content delivery | Amazon CloudFront | Caching content near users. | Users are far from the Region or content is cacheable. | A residency constraint forbids caching data outside permitted locations. | Global |
| Web application firewall | AWS WAF | Rule-based filtering of web requests. | Any public web endpoint. | No public endpoint exists. | Regional or global, by where it is attached |
| Denial of service protection | AWS Shield | Protection against traffic floods. | Any public endpoint; Shield Advanced where losing it would breach a target. | No public endpoint exists. | Global |

Check against current documentation:
- Which edge locations could cache data, and can they be limited to permitted areas?
- What does Shield Standard include, and what does Shield Advanced add?

## Identity and security

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Workforce identity | AWS IAM Identity Center | Staff sign-in and access across accounts. | Every estate with staff access. | Always needed where staff have access. | Regional, with a home Region |
| Customer identity | Amazon Cognito | Sign-up and sign-in for external users. | Solutions with external users and no other identity provider. | The organisation already runs a customer identity provider. | Regional |
| Service and agent identity | AWS IAM roles | Short-lived credentials for services and agents. | Every service and AI agent. | Always needed. | Global |
| Key management | AWS KMS | Creating, storing and rotating keys. | Encryption at rest and signing. | Always needed where data is encrypted. | Regional; multi-Region keys exist |
| Secrets store | AWS Secrets Manager | Keeping and rotating secrets. | Every secret the system uses. | Always needed. | Regional, with replication to other Regions |
| Threat detection and posture | Amazon GuardDuty and AWS Security Hub | Threat detection, and one view of findings and posture. | Every estate. | Always needed. | Regional, aggregated to one Region |

Check against current documentation:
- In which Region does IAM Identity Center keep its data, and what happens to sign-in if that Region fails?
- Which findings does Security Hub collect from GuardDuty and other services, and across which accounts?

## Operations

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Monitoring and logging | Amazon CloudWatch | Metrics, logs and alarms. | Every workload. | Always needed. | Regional |
| Tracing | AWS X-Ray | Following a request across services. | Call paths through more than one service. | The organisation already traces with another tool. | Regional |
| Resilience assessment tooling | AWS Resilience Hub | Checking a workload against its recovery objectives. | Tiers with recovery targets. | No recovery target is set. | Regional |
| Backup | AWS Backup | Central backup plans and restores. | Every store whose loss would breach a recovery point. | Always needed where such a store exists. | Regional; copies to other Regions or accounts |
| Fault injection | AWS Fault Injection Service | Injecting failures to test recovery. | Tiers whose recovery must be proven by test. | No safe place to run the test is set up. | Regional |

Check against current documentation:
- Can AWS Backup copy to an account the workload cannot change, and to which Regions?
- Which actions does Fault Injection Service support for the chosen services?

## Governance

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Account or project structure | AWS Organizations | Accounts grouped under one organisation, one per environment, tenant or jurisdiction where needed. | Every estate with more than one workload or environment. | Always needed. | Global |
| Guard rails | Service control policies | Policies that limit what any account may do, such as the allowed Regions. | Enforcing residency and security constraints. | Always needed where such constraints exist. | Global |
| Landing zone | AWS Control Tower | Setting up and governing a multi-account landing zone. | A new estate, or one without a governed base. | The organisation already runs its own landing zone. | Home Region, governing chosen Regions |

Check against current documentation:
- Which Regions does Control Tower govern, and can it deny the rest?
- Which global services are not limited by a Region deny policy?

## AI services

| Kind | Service | For | Choose when | Not when | Resilience scope |
|---|---|---|---|---|---|
| Managed model access | Amazon Bedrock | Calling models through AWS, within AWS access controls. | AI features must keep data inside the AWS estate. | The requirements call for no AI feature. | Regional; cross-Region inference may move requests |
| Guardrails | Amazon Bedrock Guardrails | Filtering prompts and answers. | Every AI feature exposed to users or untrusted text. | Always needed where an AI feature exists. | Regional |

The model is the person's choice and is not named here.

Check against current documentation:
- Which models are offered in the permitted Regions, and does cross-Region inference send data outside them?
- What does AWS keep of prompts and answers, and for how long?

## Data residency

- Data placed in a Region stays there unless a service replicates it or a person moves it. Name every replication, backup copy and global service.
- Global services (IAM, Organizations, CloudFront, Route 53) are not bound to one Region; say what data they hold.
- Enforce the permitted Regions with a service control policy or Control Tower's Region deny control.

## Disaster recovery strategies

AWS uses the same four strategy names as the architecture glossary:

| Neutral strategy | AWS name | Services often used |
|---|---|---|
| Backup and restore | Backup and restore | AWS Backup, S3 cross-Region replication |
| Pilot light | Pilot light | Aurora Global Database or DynamoDB global tables, with compute started at failover |
| Warm standby | Warm standby | A smaller running copy in a second Region; AWS Elastic Disaster Recovery for machines |
| Active/active | Multi-site active/active | DynamoDB global tables, Route 53 routing across Regions |

## Security reference architecture and landing zone

| Neutral term | AWS name |
|---|---|
| Security reference architecture | AWS Security Reference Architecture (AWS SRA) |
| Separate place for security tooling | Security Tooling account, in a Security organisational unit |
| Separate place for logs | Log Archive account |
| Guard rails applied from above | Service control policies and Control Tower controls |
| Landing zone | A Control Tower landing zone, or a multi-account landing zone the organisation builds |

## Well-architected framework

AWS publishes the AWS Well-Architected Framework, with the AWS Well-Architected Tool for reviews. Its six pillars map one to one to the well-architected lens:

| Lens concern | AWS pillar |
|---|---|
| Operational excellence | Operational excellence |
| Security | Security |
| Reliability | Reliability |
| Performance efficiency | Performance efficiency |
| Cost optimisation | Cost optimization |
| Sustainability | Sustainability |

## Run cost

- Prices: the AWS Pricing Calculator and the AWS price list. Every price not in the inputs is marked to check there.
- Quotas: the Service Quotas console.
- Cost allocation: cost allocation tags, activated in the billing console; AWS Cost Explorer for reports; AWS Budgets for alerts.
- Check against current documentation: which tags must be activated before they appear in cost reports, and how data transfer between AZs and Regions is charged.
