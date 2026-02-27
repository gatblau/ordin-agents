# Traceability and the catalogue entry

Each requirement is written so the requirements analyst can enter it into the catalogue unchanged and the architect can design against it without asking where it came from.

## The entry

The entry follows the catalogue schema (`urn:ordin:default:context-resources:catalogue-schema`) field by field, with these values for a security requirement:

| Field | Value |
|---|---|
| `id` | The catalogue's form when the prefix and capability map are given; otherwise `SR-<NNN>`, for the analyst to replace |
| `capability` | The capability the protected element serves, as the capability map names it, or an open question |
| `type` | `non-functional` |
| `sources` | The threat model file and the architecture version, and any finding or obligation it rests on |
| `classification` | `new`, or `ai-native` for a requirement on an AI agent |
| `regulatory-tags` | The obligations it helps to meet, by the identifiers the obligations register gives |
| `priority`, `horizon` | Proposed, with a reason |
| `acceptance-criteria` | As `testable-requirement.md` describes |
| `function-point-type` | `none`, with the reason that it is a quality the solution must have |
| `status` | `Draft` |

The schema allows a brief to extend it. This skill adds three fields, and the output says so:

| Field | Content |
|---|---|
| `threats-treated` | The identifier of every threat the requirement treats, exactly as the threat model gives it |
| `verification-method` | One or more of test, review, scan and penetration test, as `testable-requirement.md` describes |
| `control-references` | The control catalogue identifiers it maps to, with the edition; empty when none is named |

## The traceability table

| Threat | Requirement | Control | Test |
|---|---|---|---|
| `THR-007` | `SR-012` | (architect) | (to be written) |

One row per threat and requirement pair. The control column stays empty until the architect designs it; the test column until the verification exists. A threat to treat with no row is a gap and is listed with its reason. The identifiers in the example are invented.

## Requirements that cannot be met

When the inputs show a requirement cannot be met as the design stands, the requirement is still written, so the need is on record. Its conflict is marked, and a risk is proposed for the register in cause, event and consequence form, citing the requirement and the threat.
