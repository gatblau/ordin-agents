---
apiVersion: ai.enterprise/v1
kind: context-resource
metadata:
  id: "urn:ordin:default:context-resources:requirements-glossary"
  name: Requirements glossary
  version: 1.0.0
  owner: gatblau
  description: "Reference glossary for requirements work: capabilities, features and requirements, priorities and horizons, function point terms, estimation and calibration, and the four requirement buckets of an as-built design. Load it when one of these terms appears in a brief, an input or a request and its meaning in this catalogue is not already clear."
---

# Requirements glossary

Plain definitions of the terms the requirements analyst uses. This is knowledge to consult, not a procedure: the procedures live in the skills, and the entry format lives in the catalogue schema (`urn:ordin:default:context-resources:catalogue-schema`). When a brief defines a term differently, the brief wins, and the analyst says which definition it used.

## Capabilities, features and requirements

- **Capability.** Something the business is able to do, named as a noun phrase ("Order management", "Customer onboarding"). A capability says what, not how, who or with which system. Capabilities sit in levels: L1 is the broadest area, L2 splits it, L3 splits again.
- **Feature.** A piece of product behaviour a person would recognise and ask for by name, larger than one requirement and smaller than a capability. A feature belongs to one capability.
- **Epic.** A body of work too large for one delivery slice, broken into stories before it is built.
- **User story.** A requirement written from one person's point of view: who they are, what they want, and why. A good story is independent, negotiable, valuable, estimable, small and testable (INVEST).
- **Requirement.** One statement of what the solution must do or how well it must do it, written so it can be tested. A good requirement is needed, has one meaning, is complete, says one thing, can be built, can be checked, is right, and follows the agreed format.
- **Functional requirement.** A requirement about behaviour: what the solution does in response to an input or an event.
- **Non-functional requirement (NFR).** A requirement about a quality of the solution, such as speed, availability, security or ease of use. An NFR is accepted only when it has a measure, a unit and a way to test it.
- **Constraint.** A limit the solution must work within that nobody in the project chose, such as a law, a contract or an existing platform. A constraint is not a requirement to build something.
- **Assumption.** Something taken as true without proof so the work can go on. Every assumption is written down and checked later.
- **Acceptance criterion.** A testable condition an entry must meet to count as done, written as Given, When, Then or as a plain statement a tester can check.
- **Open question.** Something the inputs do not settle and a person must answer. It names who can answer it and what stays blocked until they do.

## Priority and horizon

- **MoSCoW.** The default priority scale: **Must** (a legal, safety or launch blocker; without it the release is not usable), **Should** (important but the release still works without it), **Could** (wanted if time allows), **Won't this time** (agreed to be left out of this horizon). A brief may name a different scale.
- **Horizon.** The delivery stage an entry is planned for. When the brief names no horizons, the default is three: **H1** minimum viable product, **H2** target product, **H3** enhanced product.
- **Minimum viable product.** The smallest release that lets real users complete the main journeys end to end, built as thin slices through every layer rather than as complete layers one at a time.

## Function point terms

Function points measure software size from what a user sees it do, independent of the language or the technology. The counting rules follow IFPUG function point analysis (ISO/IEC 20926); the terms below are summaries, not the standard's text.

- **Boundary.** The line between the software being counted and the users and other systems around it. Every count states it.
- **ILF (internal logical file).** A group of related data the software itself keeps and changes, as the user would describe it.
- **EIF (external interface file).** A group of related data the software reads but another system keeps.
- **EI (external input).** A process that takes data or control information from outside the boundary, usually to change an ILF.
- **EO (external output).** A process that sends data outside the boundary and does more than retrieve it: it calculates, derives or changes something on the way.
- **EQ (external inquiry).** A process that sends data outside the boundary by retrieving it, with no calculation and no change.
- **DET (data element type).** One field a user would recognise, counted once per function however often it repeats.
- **RET (record element type).** A user recognisable subgroup of fields inside an ILF or EIF.
- **FTR (file type referenced).** An ILF or EIF that a transaction reads or keeps.
- **UFP (unadjusted function points).** The total of every counted function's weight. Counts made to the ISO standard are unadjusted.
- **Indicative and estimated counts.** Early counting methods (NESMA) that size a feature list before the detail exists: indicative counts only the data, estimated counts every function at an assumed complexity.

## Estimation and calibration

- **Costing model.** The rule that turns size into effort or cost, such as hours or cost per function point by type or by horizon. The analyst only ever uses a costing model it is given.
- **Cone of uncertainty.** The way an estimate's possible error shrinks as the work gets more detailed. An estimate from a feature list carries a wide range; one from a design carries a narrower one.
- **Accuracy range.** The low and high bounds stated with every estimate, matched to how detailed its inputs were.
- **Run cost.** What the solution costs to keep running once built: hosting, AI usage and the people who operate it. It is shown as a separate line from build cost.
- **Accepted outcome.** One finished piece of work from an AI-native feature that its consumer accepted. AI usage in run cost is priced per accepted outcome, not per call.
- **Acceptance rate.** The share of attempts the consumer of the output accepts, judged by whoever uses the output. Model cost is divided by it, so failed attempts and retries are counted.
- **Escape rate.** The share of accepted outcomes later found to be wrong. Each escape adds the cost of putting it right.
- **Loaded cost per minute.** Pay plus employer overheads, divided by working minutes. It prices the time people spend reviewing outcomes.
- **Calibration.** Comparing what a delivered slice actually cost and how many function points it delivered with what the costing model predicted, and proposing an updated model for a person to accept.
- **Productivity.** Effort or cost per function point actually delivered. It is a measured figure, never an assumed one.

## The four buckets of an as-built design

When an as-built design recovered from code is an input, each behaviour in its Requirements section sits in one of four buckets, and each carries an evidence tag such as `[evidence: path:line]`.

- **Must preserve.** A behaviour a test, a contract, a person or a regulation requires. It becomes a catalogue entry that keeps its evidence tag.
- **Observed but not required.** A behaviour found in the code with nothing requiring it. It becomes a candidate entry that needs a person's decision.
- **Drop candidates.** A behaviour a person has said should not be kept. It is listed and not catalogued unless a person says otherwise.
- **Gaps.** A behaviour suspected but not confirmed. It becomes an open question, never an entry with priority Must.
