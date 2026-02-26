---
apiVersion: ai.enterprise/v1
kind: context-resource
metadata:
  id: "urn:ordin:default:context-resources:architecture-glossary"
  name: Architecture glossary
  version: 1.0.0
  owner: gatblau
  description: "Reference glossary for architecture work: principles, constraints and drivers, quality-attribute scenarios and utility trees, decision records and conformance, runway and enablers, recovery and service targets, resilience patterns, disaster recovery strategies, and security zones and landing zones. Load it when one of these terms appears in a brief, an input or a request and its meaning in this catalogue is not already clear."
---

# Architecture glossary

Plain definitions of the terms the architect uses. This is knowledge to consult, not a procedure: the procedures live in the skills. When a brief defines a term differently, the brief wins, and the architect says which definition it used.

## Direction

- **Principle.** A short statement of how the organisation chooses to build, written so a design can be checked against it. A principle carries an identifier, a rationale, its implications, a test for conformance and a way to ask for an exception. A slogan that cannot be tested is not yet a principle.
- **Constraint.** A limit the solution must work within that the project did not choose, such as a law, a licence condition, a contract, a hosting rule or a budget. Every constraint names the document it comes from and says how to check it is met.
- **Assumption.** Something taken as true without proof so the work can go on. It is written down with who can confirm it, and it never becomes a constraint until someone does.
- **Architecture driver.** A requirement, constraint or quality need that shapes the architecture enough that getting it wrong is expensive to undo. Drivers are a small subset of the catalogue.
- **Architecturally significant requirement.** A requirement that is an architecture driver: it changes the structure, the platform or the cost of the solution.
- **Quality-attribute scenario.** A testable statement of a quality need in six parts: the source of a stimulus, the stimulus, the environment it arrives in, the part of the system it reaches, the response, and the measure of that response.
- **Utility tree.** A tree that breaks overall quality into attributes, then refinements, then scenarios at the leaves. Each scenario is rated for business value and for technical risk, so the high and high scenarios get attention first. The idea comes from ATAM, described here in our own words.

## Decisions and checks

- **Architecture decision record (ADR).** A short record of one decision: what was decided, what forced it, what follows from it and which alternatives were rejected. ADRs are append-only: a later decision supersedes an earlier one by a new record, never by editing it. This catalogue uses the ADR shape in the `designgen` skill's design template and no other.
- **One-way door.** A decision that is costly or impossible to reverse once built on. It deserves more evidence and a wider review than a two-way door.
- **Two-way door.** A decision that can be reversed cheaply if it turns out wrong. It can be taken quickly and revisited.
- **Conformance.** Whether a design, and the ADRs behind it, keeps to the principles, constraints and targets. Each pair is marked conforms, conflicts, not addressed or waived, with the section of the design as evidence.
- **Waiver.** A recorded, approved exception to a principle or constraint for one design, with its reason, its owner and when it will be reviewed.

## Runway and horizons

- **Architectural runway.** The enablers already built that let planned features be delivered without a large redesign first. Features use runway up; enablers add to it.
- **Enabler.** Work that delivers no feature by itself but is needed before features can be built. Kinds: architecture, infrastructure, compliance and exploration.
- **Extension point.** A place in the design named and kept open for a need a later horizon will bring, without building that need now.
- **Horizon.** A planning period further out than the next release, used to group what the target architecture must allow. The common default is three horizons, which a brief can change.
- **Last responsible moment.** The latest point at which a decision can be taken before not taking it closes off a good option.

## Service and recovery targets

- **Service level objective (SLO).** A target for how well a service behaves, such as the share of requests that succeed or finish within a time, over a stated window.
- **Error budget.** The amount of failure an SLO allows over its window. While budget remains, the team can take risks; when it is spent, reliability work comes first.
- **Recovery time objective (RTO).** The longest a capability may stay unavailable after a disruption before the harm is unacceptable.
- **Recovery point objective (RPO).** The most data, measured as time before the disruption, that may be lost.
- **Capability tier.** A group of capabilities that share recovery and availability targets because the harm of losing them is similar. Tier 1 is the most critical.
- **Business impact analysis (BIA).** A study of what losing each capability costs over time, used to set its tier, RTO and RPO.

## Resilience

- **Blast radius.** How much of the system, and how many users, one failure can reach.
- **Cell.** A full, independent copy of a service that serves only a share of users or tenants, so a failure in one cell leaves the others working.
- **Bulkhead.** A separation that stops one part's failure or load from using up resources another part needs.
- **Static stability.** The property of a system that keeps working in its current state when a dependency it needs only for change, such as a control plane, is unavailable.
- **Graceful degradation.** Keeping the most important behaviour working, at reduced quality, when part of the system fails.
- **Idempotency.** The property of an operation that has the same effect when run once or many times, so retries are safe.

## Disaster recovery strategies

These four names are common across cloud providers; each provider reference maps them to its own services.

- **Backup and restore.** Data is backed up and the system is rebuilt from it after a disaster. Lowest cost, longest recovery, and data since the last backup is lost.
- **Pilot light.** The data is replicated to a second location and a minimal core runs there; the rest is started on failover. Recovery in tens of minutes to hours.
- **Warm standby.** A scaled down but working copy runs in a second location and takes traffic once scaled up. Recovery in minutes.
- **Active/active.** Two or more locations serve traffic at the same time, so losing one moves its share to the others. Recovery in seconds to minutes and data loss near zero, at the highest cost and complexity.

## Security architecture

- **Zero trust.** A stance in which no request is trusted for where it comes from. Every request is authenticated, authorised and checked each time, with the least access it needs.
- **Security zone.** A part of the system whose components share a level of trust and the same controls.
- **Trust boundary.** The line between two security zones. Data or a call that crosses it is checked.
- **Landing zone.** The prepared base of a cloud estate: the account or project structure, identity, network, logging and guard rails that every workload is placed into.
- **Least privilege.** Giving each person, service or AI agent only the access its task needs, for only as long as it needs it.
