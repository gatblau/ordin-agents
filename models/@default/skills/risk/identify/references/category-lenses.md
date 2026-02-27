# Lenses per category

Five categories need a closer look than the taxonomy's prompts give. Each lens says what to read, what to look for and how the risk is usually written. Examples use invented domains.

## Delivery

Read the analyst's `estimate`, the plan and the dependency list.

- **Estimate ranges.** A line whose high figure is far above its likely figure is uncertain. The risk is that the work costs or takes near the high figure. Cite the estimate line; leave the size for `quantify`.
- **Critical path.** Work on the critical path has no slack, so any slip moves the end date. List the critical-path items whose own risks are open.
- **Dependencies.** Each dependency with no agreed date, no owner or a history of slipping is a cause.
- **Key people.** Knowledge or authority held by one person is a cause; the event is that person being unavailable.
- **Supplier delivery.** A supplier's late or faulty delivery, judged from its record and contract, not from reputation.

## Technical

Read the architecture and its version, the ADRs, and the drivers and targets.

- **Drivers not met.** A quality target the design does not yet show how to meet, such as an availability or response time target, is a cause.
- **Single points of failure.** A component, link, person or supplier with no alternative.
- **Unproven technology.** A technology the team has not run in production, or one at an early version.
- **Technical debt.** Known shortcuts, unsupported versions and deferred work, each with the date it becomes a problem where the inputs give one.

## Compliance

Read the architect's `obligations-register`.

- Take each obligation in turn. When it has no control, or a control with no evidence, raise a compliance risk and put the obligation's identifier in the source and in the links.
- The event is a breach of that obligation. The consequence names what the register or its source says follows a breach: a finding, a penalty, conditions on a licence, the loss of a licence. When the register is silent on the consequence, the consequence is an open question for the compliance owner.
- The risk manager never decides that something is compliant or that an obligation applies. The obligation's applicability is the architect's and the compliance owner's.

## AI and model

Read the AI use case records, model documentation, evaluation results and the rules for human approval. This lens draws on the NIST AI RMF and ISO/IEC 23894, described here in our own words.

- **Purpose and context.** What the system is for, who it affects, and what decisions it makes or supports. A system that acts on its own needs a closer look than one that drafts for a person.
- **Measurement.** How accuracy, bias, robustness and drift are measured, and what happens when a measure falls below its threshold. No measure is a cause.
- **Human oversight.** Which actions need a person's approval, and whether the system can act without one. Excessive agency is a cause.
- **Hostile input and data.** Prompt injection, poisoned training or reference data, and leaks of data the system can see. These go to `threatmodel` for the threat detail.
- **Regulatory class.** Where a jurisdiction's AI law sorts systems into risk classes (for example banned, high, limited and minimal risk), note the class the brief or the obligations register gives. The risk manager never assigns the class itself; an unassigned class is an open question for the compliance owner.

## Third party

Read the supplier list, contracts, exit plans and supplier assurance reports.

- **Concentration.** Several services, or a large share of one, depending on one supplier.
- **Exit.** No tested way to leave the supplier, or a contract that makes leaving slow or costly.
- **Data access.** What data the supplier can see or keep, where, and for how long.
- **The supplier's own suppliers.** A risk hidden one step down the chain, when the inputs show it.
