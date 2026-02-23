# AI use case fields

The fields of one AI use case and the format of the set. A brief may add fields or name its own format; then the brief wins.

## Fields

| Field | Content |
|---|---|
| `id` | `AI-<CAP>-<NNN>`, using the capability code from the capability map, unless the brief names a scheme. |
| `title` | A short verb phrase: what the agent does for whom. |
| `capabilities` | The capabilities it serves, by their names in the map. |
| `actor` | Who benefits: a customer, an employee role, a partner. |
| `trigger` | What starts the agent: a request, an event, a schedule. |
| `agent-does` | The steps the agent takes, in order, each one a plain action. |
| `uses` | The capabilities, data and systems the agent reads or changes. Personal or regulated data is marked. |
| `person-approves` | What a person approves, which role, at which step, what they see before deciding, and what happens when they refuse. "Nothing" only with the reason. |
| `oversight` | `approves before` (a person approves before the agent acts) or `watches` (the agent acts and a person can stop or reverse it), with the reason from `approval-and-risk.md`. |
| `needs-explicit-approval` | `yes` with the trigger that applies, or `no`. |
| `regulatory-sensitivity` | The obligations it touches, as the brief or the architect names them, or `none named`. |
| `risks` | Each risk with its mitigation, or the mitigation left open. |
| `value-signal` | How a person would see that it works: a measure from the inputs, or a placeholder and a question. |
| `priority-fit` | A proposed priority and horizon with reasons; a person decides. |
| `sources` | Every input the use case came from. |

## Example

An invented online shop. The brief asks for an agent that handles return requests.

```yaml
- id: AI-RET-001
  title: Agent proposes a refund for a returned item
  capabilities: [Returns management, Payment collection]
  actor: A customer returning an item
  trigger: The customer submits a return request with a reason and photos
  agent-does:
    - Reads the order, the return policy and the photos
    - Checks the request against the return policy
    - Proposes a refund amount and a reason
  uses: [orders (personal data), return policy, payment records (personal data)]
  person-approves: >
    A returns agent approves every refund before it is paid. They see the order, the photos, the
    policy rule the agent applied and the proposed amount. When they refuse, the customer is told
    the request is under review and the case goes to the returns queue.
  oversight: approves before. The agent's proposal moves money.
  needs-explicit-approval: yes. It moves money and changes the customer's financial position.
  regulatory-sensitivity: consumer refund rights (named in the brief, section 2)
  risks:
    - risk: A refund proposed for an item outside the return window
      mitigation: The agent shows the policy rule it applied; the approver checks it
    - risk: Photos used for something other than the return
      mitigation: "[not in the inputs: question for the architect]"
  value-signal: "[measure: not in the inputs]"
  priority-fit: Should (proposed). Returns work today without it; it shortens the wait.
  sources: ["Wish list v2, section 6", "Returns workshop, 2026-02-11"]
```
