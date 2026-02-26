# Jurisdiction profile

How to fill the jurisdiction profile template in the compliance method (`urn:ordin:default:context-resources:compliance-method`). One profile per jurisdiction in scope, all in one file, in the order the scope statement lists them.

## Filling each field

| Field | What to record | Watch for |
|---|---|---|
| Regulators and their remits | Each regulator from the regulatory map, with its remit. | A regulator that covers only some activities in scope. |
| Licence or authorisation types | The type per activity, who grants it, and its conditions when the licence is provided. | Conditions that go further than the law. |
| Key instruments | Each instrument with its reference and version or date. | An instrument cited from memory: mark it Unverified. |
| Supranational layers and their transposition | The group instrument and the national law that brings it into force. | A country that has not yet transposed, or transposed late. |
| Data residency and localisation | Where data must be stored or processed, which data, and any copy that must stay local. | A rule that allows processing abroad only with a local copy. |
| Record retention | Each record type with its retention period and the event that starts it. | Two instruments setting different periods for the same record. |
| Reporting duties and frequencies | Each report, its recipient, its frequency or trigger, and its format. | Reports that need data the design does not yet keep. |
| Certification or testing of systems | Systems that need certification or testing, by whom, and how often. | Recertification after change. |
| Approval needed before change | Changes that need the regulator's approval or notice before they go live. | Lead times that limit release dates. |
| Local presence requirements | A local entity, office, officer, server or bank account. | Presence rules tied to licence type. |
| Incident notification deadlines | Each type of incident, who is told, and the deadline from detection. | Several regulators each wanting notice of one incident. |
| Sanctions | The range of penalties the source states. | Leave it as the source words it; do not estimate. |
| Last reviewed | The date this profile was checked against its sources. | |

## Rules for every cell

- Each cell cites the input or official source it comes from.
- A cell with no source reads "Open question" and adds a question to the Open questions list, naming the source to check and who can answer.
- A figure such as a period, a deadline or a frequency is copied as the source gives it, with its unit. It is never rounded, converted or filled from a similar jurisdiction.
- A cell based on the agent's own knowledge carries the mark Unverified and names the source to check.
