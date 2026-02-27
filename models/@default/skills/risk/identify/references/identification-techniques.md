# Identification techniques

Pick the techniques that fit the inputs the brief gives. A structured review of every named source is always done. The others run only when the brief asks for them or supplies their output, such as workshop notes; the risk manager never invents what a workshop said.

| Technique | What it is | Use it when | What to record as the source |
|---|---|---|---|
| Document review | Reading each input against the taxonomy's prompts. | Always. | The document, its version and the section. |
| Architecture review | Walking the design's context, components, sequences, interfaces and ADRs for single points of failure, unmet drivers and unproven technology. | An architecture is in the inputs. For security, hand the architecture to `threatmodel`. | The design, its version and the section or ADR. |
| Catalogue and estimate review | Reading the requirements catalogue for vague or untestable requirements and the estimate for wide ranges and missing lines. | The catalogue or estimate is in the inputs. | The requirement or estimate line identifier. |
| Obligations review | Taking each obligation in the obligations register and asking whether a control exists and is evidenced. | The obligations register is in the inputs. | The obligation identifier. |
| Incident and audit review | Reading incidents and audit findings for causes that could recur or spread. | Incident or audit reports are in the inputs. | The incident or finding identifier. |
| Scan finding review | Reading code-level findings from the software engineer's `secscan` as evidence of a cause. | Scan findings are in the inputs. | The finding identifier. |
| Checklist | Running the taxonomy's prompts, or the organisation's checklist, against the scope. | The brief asks for a checklist pass, or names its own checklist. | "Checklist", with its name and the item. |
| Assumption analysis | Listing every assumption in the plan and estimate, and asking for each what happens if it is false. | An estimate or plan is in the inputs. | The assumption and the document it came from. |
| Workshop | People who know the work name risks together, led by a facilitator. | The brief supplies the notes. The risk manager can propose an agenda and prompts, but never writes the outcome. | The workshop, its date and the person who raised the item. |
| Pre-mortem | People imagine the programme has failed and explain why. Good at drawing out risks people hesitate to raise. | The brief asks for one; the risk manager can supply the prompts, and the people supply the answers. | The session and its date. |

## Avoiding common gaps

- **Only the familiar.** A list made only of delivery risks, or only of security risks, usually means a category was skipped. Walk every category and say which produced nothing.
- **Effects written as causes.** "Low quality" is a consequence; ask what would cause it.
- **Risks no one owns.** Each risk has a proposed owner by role; if no role fits, that is an open question.
- **Recalled risks.** A risk recalled from memory or another programme is context. It enters the register only when an input supports it here or a person confirms it.
