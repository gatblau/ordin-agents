# Complementary methods

STRIDE finds threats element by element. The methods below add what it misses. Use the ones that fit the solution and the brief, and say in the model which were used. Each is described here in our own words; none of their text is copied.

## Attack trees

An attack tree puts an attacker's goal at the root and breaks it into the ways of reaching it, each branch an alternative or a set of steps that must all succeed. Use one when the brief names a goal worth tracing in depth, such as "issue a refund to an account the attacker controls". Draw it in Mermaid. The leaves become preconditions in the threat records; a branch with no leaf the design allows can be closed with the reason.

## PASTA

PASTA (Process for Attack Simulation and Threat Analysis) is a risk-centred method in seven stages. It starts from business objectives and works through the technical scope, decomposition, threat and weakness analysis, attack modelling, and the impact on those objectives. Use its framing when the brief wants threats ranked by their business impact. Its later stages overlap with `assess` and `quantify`, which do that work here.

## LINDDUN

LINDDUN is a privacy threat method. Its categories are linking, identifying, non-repudiation (here a privacy harm: a person cannot deny an action they would want to keep private), detecting, data disclosure, unawareness and non-compliance. Apply it to every flow and store that carries personal data, as STRIDE is applied. Privacy threats get the category `LINDDUN` and their LINDDUN kind in the record.

## MITRE ATT&CK

ATT&CK is a public knowledge base of the techniques adversaries are seen to use, grouped by the tactic they serve. Use it when the brief asks for an adversary's view, or to check that the threats at a boundary cover the techniques a real attacker would try. Name a technique by its identifier; never copy its description.

## Threats to AI agents

For every element that is an AI agent or a model, add the threats below, drawing on the OWASP Top 10 for LLM applications and MITRE ATLAS (a knowledge base of attacks on AI systems, organised as ATT&CK is). Name entries from either list by identifier only.

| Threat | What happens | Usual precondition |
|---|---|---|
| Prompt injection | Text the agent reads, directly from a user or hidden in a document, web page or tool result, steers it to act against its instructions | The agent treats content it reads as instructions |
| Excessive agency | The agent takes an action with more effect than its task needs, or with no person approving it | The agent holds tools or rights beyond the task, or acts without an approval step |
| Data poisoning | Data used to train, tune or ground the model is altered so its answers or actions change | The agent's knowledge or retrieval source can be written by someone untrusted |
| Model theft | The model or its weights are copied, or its behaviour reproduced by querying it at scale | The model's files or interface are reachable without limits |
| Sensitive data disclosure | The agent reveals data from its context, memory or tools to someone not entitled to it | The agent's context holds data beyond what the current user may see |

An AI agent that can move money, change records or send messages outside the organisation always gets an excessive agency threat, with a proposed treatment that a person approves each such action before it takes effect.
