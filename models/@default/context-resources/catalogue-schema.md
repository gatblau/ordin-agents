---
apiVersion: ai.enterprise/v1
kind: context-resource
metadata:
  id: "urn:ordin:default:context-resources:catalogue-schema"
  name: Requirements catalogue schema
  version: 1.0.0
  owner: gatblau
  description: "The default shape of a requirements catalogue entry: its fields, the identifier scheme, the type, classification, priority, horizon and status codes, how the four buckets of an as-built design and their evidence tags carry into the catalogue, and one complete example entry. Load it before writing, merging, prioritising or sizing catalogue entries, unless the brief supplies its own schema."
---

# Requirements catalogue schema

The default format for one entry in a requirements catalogue. A brief may extend this schema with its own fields or replace it entirely; when it does, the brief wins, and the catalogue says which schema it follows. Terms are defined in the requirements glossary (`urn:ordin:default:context-resources:requirements-glossary`).

## Identifier

Each entry has an identifier `<PREFIX>-<CAP>-<NNN>`:

- `<PREFIX>` names the catalogue, in two to six capital letters. The brief names it; when it does not, the analyst proposes one and records it as an open question.
- `<CAP>` names the entry's L1 or L2 capability, in two to four capital letters, taken from the capability map.
- `<NNN>` is a three digit number, unique within the capability, never reused once given out.

An identifier never changes after an entry reaches Reviewed. When two entries are merged, the one that stays keeps the sources of both, and the other's identifier is not given out again.

## Fields

| Field | Required | Content |
|---|---|---|
| `id` | yes | The identifier above. |
| `capability` | yes | The capability's name exactly as the capability map gives it. |
| `title` | yes | A short verb phrase of at most ten words. |
| `description` | yes | What the solution must do or how well, in one to three sentences that pass the checks for a good requirement. |
| `type` | yes | `functional` or `non-functional`. |
| `sources` | yes | Every input the entry came from: document and section, interview or workshop and date, or source system with its evidence tag. Never empty. |
| `classification` | yes | `preserve` (kept from an existing system), `new`, or `ai-native` (an AI agent acts in the product). |
| `regulatory-tags` | no | The regulations or obligations the entry touches, as the brief or the architect names them. Empty when none apply. |
| `ai-native-angle` | no | For `ai-native` entries: what the agent does and what a person approves. |
| `principles-check` | yes | For each principle or constraint the brief supplies that the entry touches: its identifier and `consistent` or `conflicts`, with a reason for a conflict. |
| `priority` | yes | A proposed MoSCoW code with a reason, until a person decides. |
| `horizon` | yes | A proposed horizon code with a reason, until a person decides. |
| `acceptance-criteria` | yes | One or more Given, When, Then statements or plain testable statements. |
| `function-point-type` | yes | `ILF`, `EIF`, `EI`, `EO`, `EQ`, or `none` with a reason (a non-functional entry is usually `none`). |
| `options` | no | When sources differ: each option with its source, the recommended option and the reason. The decision stays open. |
| `status` | yes | A status code below. |
| `trace` | no | Where the entry went next: the release, the design section and the spec it appears in. |

## Codes

- **Priority:** `Must`, `Should`, `Could`, `Won't this time`. A Must is a legal, safety or launch blocker. A priority stays a proposal, marked "proposed", until a person confirms it.
- **Horizon:** the brief's own horizons or releases when it names them. Otherwise `H1` (minimum viable product), `H2` (target product), `H3` (enhanced product).
- **Status:** `Draft` (written by the analyst), `Reviewed` (a person has read it and asked for no change), `Signed off` (a person with the authority the brief names has accepted it). Only a person moves an entry past Draft.

## From an as-built design

When an input is an as-built design recovered from code, each behaviour in its Requirements section sits in one of four buckets and carries an evidence tag. The tag forms are:

- `[evidence: path:line]` for a claim read from one file;
- `[evidence: pattern across <dir> (n=<count>)]` for a pattern across several files;
- `[evidence: vendor:<contract>]` or `[evidence: trace: <file>]` for a claim resting on a contract or document outside the code.

A claim with no evidence sits in Gaps. The buckets carry into the catalogue as follows:

| Bucket | In the catalogue |
|---|---|
| Must preserve | An entry with classification `preserve`, keeping the evidence tag and the source system in `sources`. |
| Observed but not required | A candidate entry with classification `preserve`, status `Draft`, and an open question asking a person whether to keep it. |
| Drop candidates | Listed in the catalogue's drop list with its evidence tag, not catalogued as an entry unless a person says so. |
| Gaps | An open question, never an entry, and never priority Must. |

The analyst copies the evidence tag exactly as the design gives it and never adds a tag the design does not have.

## Example entry

An invented online shop that is replacing an older order system. The brief gives the prefix `SHOP`, principle `P-03` ("customers can serve themselves without calling support"), and no horizons of its own.

```yaml
- id: SHOP-ORD-001
  capability: Order management
  title: Customer cancels an order before it ships
  description: >
    A signed-in customer can cancel their own order from the order page at any time
    before the order is handed to the carrier. The solution confirms the cancellation
    on screen and by email, and starts the refund.
  type: functional
  sources:
    - "Wish list v2, section 4.1"
    - "Customer service workshop, 2026-02-10"
    - "Old order system, as-built design, Must preserve [evidence: orders/cancel.py:88]"
  classification: preserve
  regulatory-tags:
    - consumer cancellation rights
  ai-native-angle: ""
  principles-check:
    - principle: P-03
      result: consistent
  priority: Must (proposed). Customers can already do this, and removing it would block launch.
  horizon: H1 (proposed). The main order journey is not complete without it.
  acceptance-criteria:
    - Given an order that has not been handed to the carrier, when its customer chooses Cancel, then the order shows as cancelled and a confirmation email is sent.
    - Given an order that has been handed to the carrier, when its customer opens the order page, then Cancel is not offered.
  function-point-type: EI
  options: []
  status: Draft
  trace: []
```
