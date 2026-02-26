---
apiVersion: ai.enterprise/v1
kind: context-resource
metadata:
  id: "urn:ordin:default:context-resources:well-architected-lens"
  name: Well-architected lens
  version: 1.0.0
  owner: gatblau
  description: "Six provider-neutral concerns (operational excellence, security, reliability, performance efficiency, cost optimisation and sustainability), each with its design principles and the questions a conformance check asks. Load it when checking a design for conformance, as the second lens after the principles, constraints and targets, or when a brief asks for a well-architected review."
---

# Well-architected lens

A second lens for the `conformance` skill. The first lens is always the organisation's own principles, constraints and targets; this one catches what they do not cover. It is written in our own words and names no provider. The major cloud providers each publish a framework of this kind; each provider reference in this catalogue names its own framework and maps its pillars to the six concerns below, so a design for a named provider can also be read against that provider's framework.

A finding from this lens is advice, not a conflict, unless a principle, constraint or target makes it one. The conformance report keeps the two apart.

## 1. Operational excellence

Running the system well day to day, and improving how it is run.

Design principles:
- Changes are small, frequent and reversible, and are made through automation rather than by hand.
- Operations are defined as code and kept with the system.
- The system tells its operators what it is doing, so problems are seen before users report them.
- Failures are expected and rehearsed, and each one leads to a written improvement.

Questions:
- How is a change released, and how is it rolled back?
- What does the team see when a capability degrades, and who is told?
- Which runbooks exist for the failure modes the resilience assessment names?

## 2. Security

Protecting data, systems and identities.

Design principles:
- Every person, service and AI agent has its own identity and the least access its task needs.
- Every layer is protected, not only the edge.
- Data is classified, and protection follows the classification, in transit and at rest.
- Actions are traced, and detection and response are planned before they are needed.
- People are kept away from data and production systems where automation can do the work.

Questions:
- Which control meets each security requirement, and where is it in the design?
- Where are the trust boundaries, and what is checked at each crossing?
- How are secrets and keys created, stored, rotated and revoked?
- What can an AI agent do without a person's approval, and how is that limited?

## 3. Reliability

Doing the right thing, every time it is asked, and recovering when it cannot.

Design principles:
- Recovery is automatic where it can be, and tested where it cannot.
- Capacity follows demand instead of being guessed.
- Failures are contained to a small blast radius.
- Changes to the system are managed, because most outages follow a change.

Questions:
- What are the RTO and RPO per capability tier, and does the recovery strategy meet them?
- What happens to each capability when a dependency fails?
- How often is recovery tested, and when was it last tested?

## 4. Performance efficiency

Using resources well as demand and technology change.

Design principles:
- Choose the kind of resource that fits the workload, and revisit the choice.
- Prefer managed services where they remove work the team does not need to own.
- Measure before tuning, against the targets the drivers set.
- Place work and data close to the users who need them, within residency constraints.

Questions:
- Which targets for latency and throughput apply, and how is each measured?
- What is the load shape at peak, and how does the design scale to it?
- Which part of the design is the first to saturate?

## 5. Cost optimisation

Delivering the outcome at the lowest cost that still meets the targets.

Design principles:
- Cost is owned: every resource is tagged to a team, a capability and an environment.
- Pay for what is used, and switch off what is not.
- Measure cost per unit of value, such as per transaction, user or tenant.
- Prefer the option whose cost grows with use over one that must be bought up front, unless the inputs show otherwise.

Questions:
- What does one transaction, user or tenant cost to run, and where do the figures come from?
- Which costs are fixed and which grow with use?
- Which figures still need checking against the provider's current pricing?

## 6. Sustainability

Reducing the environmental effect of running the system.

Design principles:
- Know the effect: measure resource use and, where the provider reports it, energy or emissions.
- Use no more than the targets need: right size, scale in, and keep only the data needed.
- Prefer shared managed services, which run at higher use than dedicated ones.
- Move flexible work to times or places with lower effect, where constraints allow.

Questions:
- Which resources run idle, and could they scale to zero?
- How long is data kept, and does the retention constraint require it?
- Does the provider report the effect of the chosen region and services?
