# Mitigation patterns per STRIDE category

Each STRIDE category breaks one security property, so the requirements that treat it restore that property. The patterns below are starting points for writing a requirement. Each states an outcome; none is a control design or a product. Pick the patterns the threat's preconditions call for, and write each as its own requirement.

## Spoofing (authentication)

- Every caller of an interface across a trust boundary is authenticated before the request is acted on.
- People authenticate with a strength that matches what they can do; an action that moves money or changes access needs a stronger proof than reading.
- Services authenticate each other, as people authenticate to services.
- Credentials are never sent or stored in a form that lets them be reused by whoever reads them.
- An AI agent acts under its own identity, separate from the people it serves.

## Tampering (integrity)

- Data in transit across a boundary is protected against change, and a changed message is rejected.
- Input is checked against what the receiver expects before it is used, and rejected otherwise.
- Stored data that matters is protected against change by anyone without the right, and changes are detectable.
- Code and configuration that reach production come only from the approved build and release path.

## Repudiation (non-repudiation)

- Every action with legal, financial or security weight is recorded with who did it, what, when and from where.
- The records cannot be changed or deleted by the people whose actions they record.
- Records are kept for the period the obligations register or the brief names.

## Information disclosure (confidentiality)

- Each caller receives only the data they are entitled to, checked on every request as well as at sign-in.
- Data classed as confidential is protected in transit and at rest.
- Error messages, logs and responses reveal no data or internal detail beyond what the caller needs.
- An AI agent's context holds only the data the current user may see.

## Denial of service (availability)

- Each interface limits how much one caller can ask of it in a period.
- A failure or overload in one part does not take down parts that do not depend on it.
- The service returns to normal within the recovery time the brief or the architect sets.

## Elevation of privilege (authorisation)

- Every action is checked against the caller's rights at the point it is carried out.
- Each person, service and agent holds only the rights its task needs.
- Content received across a boundary is never run as code or instruction with the receiver's rights.
- An AI agent's actions with financial, legal or external effect need a named person's approval before they take effect.

## Privacy threats (LINDDUN)

- Personal data is collected only for the stated purpose and kept no longer than it needs.
- Data sets that could be linked to identify a person are kept apart or reduced so they cannot.
- People are told what is collected and can exercise the rights the obligations register lists.

## Threats to AI agents

- Prompt injection: content the agent reads from users, documents or tools is treated as data; an instruction found in it is not followed.
- Excessive agency: the agent's tools and rights are limited to its task, and the actions the requirements name need a person's approval.
- Data poisoning: sources the agent learns or retrieves from can be written only by people with the right, and changes to them are recorded.
- Model theft: the model's files are protected as confidential data, and its interface limits the volume of queries.
