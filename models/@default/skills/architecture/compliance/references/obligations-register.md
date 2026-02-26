# Obligations register

How to write the obligations register from the template in the compliance method (`urn:ordin:default:context-resources:compliance-method`).

## One obligation per row

Read each instrument article by article. Each article can hold several obligations; each one becomes its own row. An article that only defines terms or states a purpose holds none.

A row passes when:

- the statement holds one obligation, in plain language, readable without the source beside it
- the source names the instrument, the article or section, and the version or date
- the type is one of prohibition, requirement, reporting, record keeping or certification
- the affected capabilities are catalogue capability IDs, in the form the catalogue schema (`urn:ordin:default:context-resources:catalogue-schema`) gives, or an open question when no catalogue exists yet
- the verification method says how meeting it is shown: a record, a report, a test, an audit, a certificate

## Identifiers

Identifiers take the form `OBL-<JUR>-<NNN>`, with the jurisdiction code from the scope statement and a number that is never reused. A brief's own scheme wins. Constraints, controls and requirements derived from a row keep its identifier, so the trace survives every later artefact.

## Verified and Unverified

| Where the obligation came from | Verified field | What else the row carries |
|---|---|---|
| An input the person provided, read in full in this task | Yes, naming the input | The article quoted or paraphrased closely |
| An official source the agent read and cites in this task | Yes, naming the source | The article and the date the source was read |
| The agent's own knowledge, or a recalled fact | Unverified | The official source to check, and an open question |

An Unverified row stays in the register so the gap is visible. It never becomes a constraint or a requirement until it is verified or a qualified person confirms it.

## Status

Every row starts as Draft. Only a qualified person moves a row to Confirmed; the agent records who confirmed it and when, from the person's own statement. A row replaced by a newer instrument becomes Superseded and names the row that replaces it. Rows are never deleted.

## Reading example

An invented instrument, for an invented booking system:

> Article 4(2): A provider shall keep a record of every booking change for five years from the date of the change.

| ID | Source and article | Statement | Type | Verified |
|---|---|---|---|---|
| OBL-A-007 | Invented Bookings Act, art. 4(2), version of the input | Keep a record of every booking change for five years from the change. | record keeping | Yes, input `bookings-act.md` |
