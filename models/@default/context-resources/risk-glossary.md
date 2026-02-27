---
apiVersion: ai.enterprise/v1
kind: context-resource
metadata:
  id: "urn:ordin:default:context-resources:risk-glossary"
  name: Risk glossary
  version: 1.0.0
  owner: gatblau
  description: "Reference glossary for risk work: risk and issue, cause, event and consequence, inherent, residual and target risk, appetite and tolerance, treatment and control effectiveness, key risk indicators, bow-tie analysis, assets, threats and vulnerabilities, security zones, trust boundaries and data-flow diagrams, the STRIDE and LINDDUN categories, and the quantification terms SLE, ARO, ALE, FAIR, loss exceedance curve and EMV. Load it when one of these terms appears in a brief, an input or a request and its meaning in this catalogue is not already clear."
---

# Risk glossary

Plain definitions of the terms the risk manager uses. This is knowledge to consult, not a procedure: the procedures live in the skills, and the default rating scales live in `urn:ordin:default:context-resources:risk-scales-default`. When a brief or the organisation's risk policy defines a term differently, that definition wins, and the risk manager says which definition it used.

## Risk and its parts

- **Risk.** An uncertain event that, if it happens, affects an objective. A risk is written in three parts: the cause that could bring it about, the event itself, and the consequence for the objective. A risk has not happened yet; it carries a likelihood as well as an impact.
- **Issue.** Something that has already happened, or is certain to, and now needs action. An issue has no likelihood. When a risk occurs it becomes an issue and leaves the risk register for the issue log, with a link back.
- **Cause.** The condition or source that could set the event off, such as a single supplier, an untested recovery plan or an unpatched component. A cause is a fact about now; naming it is what makes a risk something people can act on.
- **Event.** The thing that might happen: the supplier stops trading, the recovery fails, the component is exploited. One risk has one event.
- **Consequence.** The effect on an objective if the event happens, stated in the terms of the impact scales in use: money, regulatory standing, customers, operations, reputation or safety.

## Ratings

- **Inherent risk.** The rating of a risk before any control is taken into account, as if nothing were in place to stop it or soften it.
- **Residual risk.** The rating after the controls that exist today, weighted by how well they work. A residual rating lower than the inherent one names the controls that lower it and the evidence that they work.
- **Target risk.** The rating the owner aims for once the planned treatment is done. The gap between residual and target is what the treatment plan has to close.
- **Risk appetite.** The amount and kind of risk the organisation is willing to pursue or keep in order to meet its objectives, set by its leadership. Appetite is the organisation's decision, never the risk manager's.
- **Risk tolerance.** The acceptable variation around the appetite for one objective or one category, often stated as a threshold. A residual risk outside tolerance is escalated.

## Response

- **Treatment.** What is done about a risk. The usual options are to avoid it (stop the activity), reduce it (add or improve controls), transfer or share it (insurance, contract terms, a partner) and accept it (keep it, with a named person's decision and a date). A treatment has an owner, actions and a due date.
- **Control.** A measure that changes a risk by lowering its likelihood, its impact or both, such as a review step, a technical safeguard, a policy or a fallback.
- **Control effectiveness.** How much a control actually reduces a risk, judged on two counts: its design (would it reduce the risk if it ran as intended) and its operation (does it run as intended, and is there evidence it does). A control with a sound design and no evidence of operation does not lower the residual rating.
- **Key risk indicator (KRI).** A measure watched over time that signals a risk is growing more or less likely, or more or less severe, before the event happens. A KRI has a threshold and a person who acts when it is crossed.
- **Bow-tie.** A diagram with the event in the middle, the causes fanning in on the left with the preventive controls that stop each one, and the consequences fanning out on the right with the controls that limit each one. It shows which controls guard which path and where a path has none.

## Security terms

- **Asset.** Anything of value the system holds or depends on that a threat could harm: data, a service, a credential, a model, a device, a process or the trust people place in the product.
- **Threat.** A potential cause of harm to an asset: who or what could act (a person, a group, a faulty component, a natural event) and what they could do. A threat becomes a risk once it is paired with a vulnerability and rated.
- **Vulnerability.** A weakness that a threat could use: a flaw in design, code, configuration or process. Detail of a specific vulnerability is sensitive and stays in the threat model and register files.
- **Security zone.** A part of the system whose elements share one trust level and one set of rules for what may flow in and out. Zones are drawn as nested or adjacent areas with the allowed and denied flows between them.
- **Trust boundary.** A line on a diagram where data or control passes between parts that trust each other differently, such as from the internet into a service, or from a service into a database. Most threats are found at trust boundaries.
- **Data-flow diagram (DFD).** A diagram of the system as external entities, processes, data stores and the flows between them, with the trust boundaries drawn across the flows. It is the usual starting point for a threat model.
- **STRIDE categories.** Six kinds of threat, each named for the property it breaks. Spoofing breaks authenticity (pretending to be someone or something else). Tampering breaks integrity (changing data or code without permission). Repudiation breaks non-repudiation (denying an action with no way to prove it happened). Information disclosure breaks confidentiality (exposing data to someone not allowed to see it). Denial of service breaks availability (stopping people from using the system). Elevation of privilege breaks authorisation (gaining rights one should not have).
- **LINDDUN.** Seven kinds of privacy threat, used beside STRIDE when personal data is involved: linking (tying data items or actions to the same person), identifying (learning who a person is), non-repudiation (a person being unable to deny an action when they should be able to), detecting (learning that data about a person exists), data disclosure (exposing personal data), unawareness (people not knowing or controlling what happens to their data) and non-compliance (processing that breaks the rules the organisation must follow).

## Quantification

- **Single loss expectancy (SLE).** The expected loss from one occurrence of an event, in the organisation's currency.
- **Annualised rate of occurrence (ARO).** How many times the event is expected to happen in a year. A value below one means less than once a year: 0.2 is once in five years.
- **Annualised loss expectancy (ALE).** The expected loss per year from one risk: SLE multiplied by ARO. It is a single average and hides how bad a bad year can be, which is why ranges and simulation are often better.
- **FAIR.** Factor Analysis of Information Risk, a method that breaks risk into loss event frequency and loss magnitude, and each of those into smaller factors that can be estimated as ranges. Here it is used as a way of structuring estimates, in our own words; the risk manager does not claim conformance to it.
- **Loss exceedance curve.** A chart of the chance that losses in a year will exceed each amount. It is read as "there is a 10 per cent chance that losses exceed this figure", and it shows the tail that a single average hides. The percentiles P50, P90 and P95 are points on it.
- **Expected monetary value (EMV).** For one risk, the probability that it happens multiplied by its impact in money. Summed over a set of delivery risks, it is a common basis for a cost or schedule contingency.
