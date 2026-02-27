# Register fields

These are the default fields. The brief, the risk policy or an existing register replaces them; when it does, keep its fields and names as given, and map each default field below to one of them or say it has no counterpart.

## Default fields

| Field | Content | Filled by |
|---|---|---|
| Identifier | `RSK-<NNN>`, unique in the register, never reused, unless the brief gives its own scheme. | `identify` |
| Title | A few words naming the event. | `identify` |
| Category | One category from the taxonomy in use (the default taxonomy in `identify`, or the brief's). | `identify` |
| Cause | The condition that exists now, from the inputs. | `identify` |
| Event | The uncertain thing that might happen. | `identify` |
| Consequence | The effect on a named objective. | `identify` |
| Source | The input the risk came from: document, section or row, workshop, incident, audit finding, threat identifier. | `identify` |
| Owner | The named person accountable for the risk. Proposed until the person agrees. | A person |
| Inherent rating | Likelihood, impact and rating before controls, with the scales in use and the date. | `assess` |
| Controls | Each existing control, with its identifier where the architect gave one (`CTL-<NNN>`) and its control owner. | `assess`, from the inputs |
| Control effectiveness | Design and operating effectiveness of each control, with the evidence. | `assess` |
| Residual rating | Likelihood, impact and rating after existing controls, with the date. | `assess` |
| Target rating | The rating the planned treatment aims for. | `assess` |
| Treatment | Avoid, reduce, transfer or accept, as `treatment.md` describes, with who decided it and when. | A person |
| Actions | Each action with one owner, a due date and its status. | Risk owner |
| Key risk indicators | Each indicator with its measure, threshold, current value, date and source. | Risk owner |
| Status | One lifecycle status, as `lifecycle.md` describes. | `register` |
| Review date | The date of the next review, from the cadence in use. | `register` |
| Links | Threat identifiers, obligation identifiers, catalogue identifiers, ADR numbers and estimate lines (see below). | `register`, from the inputs |
| Quantified exposure | The P50, P90 and P95 from `quantify`, with the run's date, file and seed. Empty when the risk was not quantified. | `quantify` |
| Acceptance | Who accepted, when, and until when, with the record that holds the decision. Empty unless accepted. | A person |

"Filled by" says where the value comes from. The register copies a value from its source and never makes one up. A value whose source is not in the inputs stays empty and becomes an open question for the person or step named.

## Links

A link is written only when the linked item is in the inputs. Each link keeps the identifier exactly as its source writes it, so the trace survives every later artefact.

| Link | Form | Source |
|---|---|---|
| Threat | `THR-<NNN>`, or the threat model's own scheme, with the threat model's architecture version. | The threat model from `threatmodel`. |
| Obligation | `OBL-<JUR>-<NNN>`, or the register's own scheme. | The architect's obligations register (`obligations-register`). |
| Catalogue entry | `<PREFIX>-<CAP>-<NNN>`, or `SR-<NNN>` for a security requirement not yet in the catalogue. | The analyst's requirements catalogue (`requirements-catalogue`), or `secreqs`. |
| ADR | `ADR-<NNN>` with the design document it sits in. | The architecture's decision records. |
| Estimate line | The estimate file and the line's name, as the estimate writes it. | The analyst's estimate (`estimate`). |

A link that points at an item no longer in its source (a retired threat, a withdrawn obligation, a removed estimate line) is kept and marked as such, and the entry is listed for review.

## Format

The register is a Markdown table or a YAML file, as the brief chooses. In a Markdown table, fields that hold lists (controls, actions, indicators, links) go in a section per entry below the summary table, keyed by identifier. In YAML, each entry is one item in a list, with the field names in lower case joined by hyphens. Both forms hold the same fields.
