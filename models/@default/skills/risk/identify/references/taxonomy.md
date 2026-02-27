# Default risk taxonomy

This is a default taxonomy. When the brief or the organisation's risk policy gives its own categories, use those instead, map nothing across silently, and say in the output which taxonomy was used. A risk carries one primary category; a second category may be noted where the consequence clearly falls in two.

Each category lists typical sources to read and prompts to ask of them. The prompts are a starting point; they never replace reading the inputs.

| Category | Typical sources | Prompts |
|---|---|---|
| Delivery | Estimate, plan, dependency list, team plan, supplier contracts | Which estimate lines have the widest range? What sits on the critical path? Which dependency has no date or no owner? Who is the only person who knows a part? |
| Technical | Architecture and its version, ADRs, drivers and targets, technical debt list | Which driver or target does the design not yet meet? What has one instance and no fallback? Which technology has the team not run in production? |
| Cyber security | Threat model, security requirements, scan findings, penetration test reports | Which threat has no treatment? Which finding is still open? Which boundary has no authentication? Security risks are written from the threat model; `threatmodel` finds the threats. |
| Compliance and regulatory | Obligations register, audit findings, regulator correspondence | Which obligation has no control or no evidence? What would a breach lead to: a finding, a penalty, conditions on a licence? |
| Privacy and data | Data classification, data flows, retention rules, privacy findings | Which personal data leaves its zone? What is kept longer than needed? Who can read it who should not? |
| Third party and supplier | Supplier list, contracts, exit plans, supplier assurance reports | Which supplier would stop the service if it failed? Is there an exit plan? What data does the supplier hold? |
| AI and model | AI use case records, model cards, evaluation results, human approval rules | What can the AI do without a person approving it? How is its output checked? What happens when its input is hostile or its data drifts? |
| Operational | Run books, incident history, service levels, recovery tests | What failed before? Has recovery been tested? What depends on a manual step? |
| Financial | Budget, business case, contract terms, currency and price exposure | What would overrun the budget? Which benefit in the business case is least certain? |
| Reputational | Customer commitments, public statements, complaint history | What would customers or the press notice? What has the organisation promised publicly? |
| Strategic | Strategy, market assumptions, sponsor objectives | Which assumption about the market or the organisation's direction is the programme betting on? |

Reputational consequences often follow from risks in other categories. Where the cause sits in another category, the risk takes that category and names the reputational consequence in its consequence part.
